"""Erzeugt mathewelt/backend/mathewelt/packs/wirtschaft_recht.json (Wirtschaft und Recht Gymnasium Thüringen, Klasse 9/10).

Aufruf: python tools/gen_wirtschaft_recht.py mathewelt/backend/mathewelt/packs/wirtschaft_recht.json

Grundlage: Lehrplan Wirtschaft und Recht Gymnasium Thüringen (Erprobungsfassung 2026). Das Fach beginnt in Klasse 9,
darum gibt es keine Wiederholungsthemen aus Klasse 7/8. Rechtsangaben nach BGB, StGB, JGG und JArbSchG (Stand 2026).
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"wr-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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
    """Rechenaufgabe: answer wie „250 €“, die Zahl allein gilt auch."""
    answers = [answer]
    num = answer.rsplit(" ", 1)[0]
    if answer.endswith(" €"):
        answers += [num + " Euro", num + " EUR"]
    elif answer.endswith(" %"):
        answers += [num + " Prozent"]
    add("short", q, explain, hint, answers=answers, strict=True)


def cloze(q, gaps, explain, hint=""):
    add("cloze", q, explain, hint, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def free(q, model, criteria):
    add("free", q, "", model=model, criteria=criteria)


TOPICS = [
    {"id": "konsum", "name": "Bedürfnisse, Güter, Nachhaltigkeit und Werbung", "grade": "9"},
    {"id": "geld", "name": "Geld, Konto und Haushaltsplan", "grade": "9"},
    {"id": "unternehmen", "name": "Unternehmen, Wirtschaftskreislauf und Arbeitsteilung", "grade": "9"},
    {"id": "markt", "name": "Markt und Preisbildung", "grade": "9"},
    {"id": "beruf", "name": "Berufswahl und Arbeitswelt", "grade": "9"},
    {"id": "rechtsordnung", "name": "Rechtsordnung und Gerichte", "grade": "9"},
    {"id": "minderjaehrige", "name": "Rechtliche Stellung Minderjähriger und Taschengeld", "grade": "9"},
    {"id": "kaufvertrag", "name": "Kaufvertrag und Verbraucherschutz", "grade": "9"},
    {"id": "marktwirtschaft", "name": "Wirtschaftsordnungen und soziale Marktwirtschaft", "grade": "10"},
    {"id": "global", "name": "Konjunktur, EU und Globalisierung", "grade": "10"},
]

TOPICS += [
    {"id": "sozmw_ziele", "name": "Soziale Marktwirtschaft, Wirtschaftsziele und Zielbeziehungen", "grade": "11/12"},
    {"id": "marktversagen", "name": "Strukturwandel, Marktversagen und Nachhaltigkeit", "grade": "11/12"},
    {"id": "kreislauf_bip", "name": "Kreislaufmodell, Bruttoinlandsprodukt und Multiplikator", "grade": "11/12"},
    {"id": "konjunkturpolitik", "name": "Konjunktur, Wirtschaftspolitik und Staatshaushalt", "grade": "11/12"},
    {"id": "betrieb_kosten", "name": "Unternehmen, Rechtsformen, Kosten und Gewinnschwelle", "grade": "11/12"},
    {"id": "marketing_markt", "name": "Marketing, Marktformen und Preisbildung", "grade": "11/12"},
    {"id": "finanz_bilanz", "name": "Investition, Finanzierung, Bilanz und Erfolg", "grade": "11/12"},
    {"id": "vertrag_kauf_q", "name": "Vertragslehre und Pflichtverletzungen beim Kauf", "grade": "11/12"},
]

# ------------------------------------------------------------------ Bedürfnisse, Güter, Nachhaltigkeit, Werbung
topic("konsum")
mc("Was ist ein Bedürfnis?", ["das Gefühl eines Mangels, verbunden mit dem Wunsch, ihn zu beseitigen",
   "die Menge an Waren in einem Geschäft", "ein Vertrag zwischen Käufer und Verkäufer", "das Geld, das man im Monat verdient"], 0,
   "Ein Bedürfnis ist ein Mangelgefühl: Man spürt, dass etwas fehlt, und möchte das ändern, z. B. Hunger oder der Wunsch nach Musik.")
mc("Welches Bedürfnis ist ein Existenzbedürfnis (Grundbedürfnis)?", ["Essen und Trinken", "ein neues Smartphone",
   "ein Konzertbesuch", "eine Luxusuhr"], 0, "Existenzbedürfnisse muss man befriedigen, um zu überleben: Nahrung, Kleidung, Wohnung.",
   "Ohne was kann man nicht überleben?")
match("Ordne jedem Beispiel die Art des Bedürfnisses zu.",
      [["Trinkwasser", "Existenzbedürfnis"], ["Kinobesuch mit Freunden", "Kulturbedürfnis"], ["Sportwagen", "Luxusbedürfnis"]],
      "Existenzbedürfnisse sichern das Überleben. Kulturbedürfnisse kommen aus dem Leben in der Gesellschaft. Luxusbedürfnisse gehen weit darüber hinaus.")
tf("Was für einen Menschen Luxus ist, kann für einen anderen ein ganz normales Bedürfnis sein.", True,
   "Richtig. Welche Bedürfnisse als Luxus gelten, hängt von Einkommen, Zeit und Land ab. Früher war ein Fernseher Luxus, heute ist er normal.")
mc("Was ist ein Kollektivbedürfnis?", ["ein Bedürfnis, das die Gemeinschaft gemeinsam befriedigt, z. B. Straßen oder Schulen",
   "ein Bedürfnis, das nur eine Person hat", "der Wunsch nach einem eigenen Fahrrad", "ein Bedürfnis, das man nie befriedigen kann"], 0,
   "Kollektivbedürfnisse betreffen viele Menschen zugleich. Sie werden meist vom Staat erfüllt, z. B. Sicherheit, Straßen, Schulen.")
match("Ordne zu: Individual- oder Kollektivbedürfnis?",
      [["eigene Kopfhörer", "Individualbedürfnis"], ["öffentliche Sicherheit durch die Polizei", "Kollektivbedürfnis"]],
      "Kopfhörer kauft sich jeder selbst. Für Sicherheit sorgt der Staat für alle.")
cloze("Ein Bedürfnis, das man mit Kaufkraft (Geld) befriedigen kann, nennt man ___. Wird er am Markt wirklich gekauft, spricht man von ___.",
      [["Bedarf"], ["Nachfrage"]],
      "Bedürfnis → Bedarf (mit Kaufkraft) → Nachfrage (tatsächlich am Markt).")
order("Bring die Begriffe in die richtige Reihenfolge, vom Wunsch bis zum Kauf.", ["Bedürfnis", "Bedarf", "Nachfrage"],
      "Erst entsteht das Mangelgefühl, dann wird es mit Geld zu Bedarf, und wer kauft, wird zur Nachfrage am Markt.")
mc("Lea hat Lust auf ein Eis und 2 € in der Tasche. Sie kauft sich eins am Kiosk. Was ist der Kauf?", ["Nachfrage",
   "nur ein Bedürfnis", "ein freies Gut", "ein Kollektivbedürfnis"], 0, "Lea tritt mit Geld am Markt auf und kauft. Damit ist ihr Bedürfnis zur Nachfrage geworden.")
mc("Was versteht man unter Gütern?", ["Mittel, mit denen Bedürfnisse befriedigt werden", "nur teure Waren",
   "nur Lebensmittel", "Gesetze des Staates"], 0, "Güter sind alle Mittel, die Bedürfnisse befriedigen: Sachen, Dienstleistungen und Rechte.")
mc("Welches Gut ist ein freies Gut?", ["die Luft zum Atmen", "ein Brot", "eine Busfahrkarte", "ein Haarschnitt"], 0,
   "Freie Güter gibt es (meist) im Überfluss, sie kosten nichts. Brot, Fahrkarte und Haarschnitt sind knappe, wirtschaftliche Güter.")
tf("Wirtschaftliche Güter sind knapp und haben deshalb einen Preis.", True,
   "Richtig. Weil sie nicht in beliebiger Menge vorhanden sind, muss man für sie bezahlen.")
match("Ordne jedem Beispiel die Güterart zu.",
      [["Fahrrad", "Sachgut"], ["Haarschnitt beim Friseur", "Dienstleistung"], ["Nutzungsrecht an einem Song", "Recht"]],
      "Sachgüter kann man anfassen, Dienstleistungen sind Tätigkeiten für andere, Rechte erlauben eine bestimmte Nutzung.")
match("Ordne zu: Konsumgut oder Produktionsgut?",
      [["Bäckerofen in der Backstube", "Produktionsgut"], ["Brötchen zum Frühstück", "Konsumgut"]],
      "Produktionsgüter werden zur Herstellung anderer Güter gebraucht. Konsumgüter nutzt der Verbraucher selbst.")
match("Ordne zu: Gebrauchsgut oder Verbrauchsgut?",
      [["Fahrrad", "Gebrauchsgut"], ["Zahnpasta", "Verbrauchsgut"]],
      "Gebrauchsgüter nutzt man lange und oft. Verbrauchsgüter sind nach der Nutzung weg.")
mc("Ein Computer steht in einem Büro und wird zum Schreiben von Rechnungen genutzt. Was für ein Gut ist er dort?",
   ["Produktionsgut", "Konsumgut", "freies Gut", "Verbrauchsgut"], 0,
   "Entscheidend ist die Verwendung: Im Unternehmen hilft der Computer bei der Produktion, also ist er ein Produktionsgut.",
   "Wer nutzt ihn wofür?")
mc("Welche Güter ergänzen sich gegenseitig (Komplementärgüter)?", ["Drucker und Druckerpatronen", "Butter und Margarine",
   "Bus und Straßenbahn", "Tee und Kaffee"], 0,
   "Ein Drucker ist ohne Patronen nutzlos. Butter und Margarine, Tee und Kaffee usw. ersetzen sich eher (Substitutionsgüter).")
mc("Welche Güter können sich gegenseitig ersetzen (Substitutionsgüter)?", ["Butter und Margarine", "Auto und Benzin",
   "Smartphone und Ladekabel", "Schuhe und Schnürsenkel"], 0, "Statt Butter kann man Margarine aufs Brot schmieren. Die anderen Paare ergänzen sich.")
cloze("Die Bedürfnisse der Menschen sind fast ___, die Güter dagegen sind ___.", [["unbegrenzt", "unendlich", "grenzenlos"], ["knapp", "begrenzt"]],
      "Dieses Spannungsverhältnis heißt Knappheit. Darum muss man wirtschaften, also gut überlegen, wie man die Mittel einsetzt.")
short("Wie nennt man das Grundproblem, dass unbegrenzte Bedürfnisse auf begrenzte Güter treffen?", ["Knappheit", "Güterknappheit", "Ressourcenknappheit"],
      "Knappheit zwingt Menschen und Unternehmen dazu, zu wirtschaften und Entscheidungen zu treffen.")
tf("Wirtschaften bedeutet, planvoll mit knappen Mitteln umzugehen, um Bedürfnisse möglichst gut zu befriedigen.", True,
   "Richtig. Wäre alles im Überfluss da, müsste man nicht wirtschaften.")
mc("Was besagt das Maximalprinzip?", ["Mit gegebenen Mitteln soll ein möglichst großer Erfolg erreicht werden.",
   "Ein festes Ziel soll mit möglichst wenig Mitteln erreicht werden.", "Man soll möglichst viel Geld ausgeben.",
   "Man kauft immer das teuerste Produkt."], 0,
   "Beim Maximalprinzip sind die Mittel fest (z. B. 20 €), und man holt das Beste heraus.")
mc("Was besagt das Minimalprinzip?", ["Ein festgelegtes Ziel soll mit möglichst geringem Mitteleinsatz erreicht werden.",
   "Mit festen Mitteln soll möglichst viel erreicht werden.", "Man soll möglichst wenig arbeiten.", "Man soll nie etwas kaufen."], 0,
   "Beim Minimalprinzip steht das Ziel fest (z. B. ein bestimmtes Buch), und man sucht den günstigsten Weg.")
match("Ordne jedem Fall das passende ökonomische Prinzip zu.",
      [["Ben will ein bestimmtes Paar Fußballschuhe und sucht den günstigsten Händler.", "Minimalprinzip"],
       ["Mia hat 30 € und will dafür möglichst viele gute Bücher kaufen.", "Maximalprinzip"]],
      "Fester Wunsch, wenig Geld ausgeben: Minimalprinzip. Festes Geld, möglichst viel bekommen: Maximalprinzip.",
      "Was steht jeweils fest: das Ziel oder das Geld?")
short("Wie nennt man das ökonomische Prinzip auch noch? (Ein Wort mit „Wirtschaftlichkeit“)", ["Wirtschaftlichkeitsprinzip", "Rationalprinzip"],
      "Das ökonomische Prinzip heißt auch Wirtschaftlichkeitsprinzip. Es beschreibt vernünftiges, sparsames Handeln.")
tf("Nach dem ökonomischen Prinzip ist es sinnvoll, mit wenig Mitteln möglichst viel und zugleich mit möglichst wenig Mitteln ein festes Ziel zu erreichen – beides gleichzeitig maximal.", False,
   "Falsch. Man kann nicht gleichzeitig die Mittel auf null senken und den Erfolg unendlich steigern. Entweder Mittel oder Ziel stehen fest.")
multi("Welche Kriterien können neben dem Preis beim Einkauf eine Rolle spielen?", ["Umweltverträglichkeit",
   "faire Arbeitsbedingungen", "Gesundheit", "Haltbarkeit", "die Farbe der Kassiererin-Schürze"], [0, 1, 2, 3],
   "Ökologische, soziale und gesundheitliche Kriterien gehören zu einem verantwortungsvollen Konsum.")
mc("Welche drei Bereiche bilden das Nachhaltigkeitsdreieck?", ["Ökologie, Ökonomie, Soziales", "Politik, Sport, Kultur",
   "Angebot, Nachfrage, Preis", "Arbeit, Boden, Kapital"], 0,
   "Nachhaltig ist, was Umwelt (Ökologie), Wirtschaft (Ökonomie) und Gesellschaft (Soziales) gleichermaßen berücksichtigt.")
match("Ordne jedes Beispiel einer Seite des Nachhaltigkeitsdreiecks zu.",
      [["Weniger CO₂-Ausstoß bei der Herstellung", "Ökologie"], ["Faire Löhne für Arbeiterinnen", "Soziales"],
       ["Das Unternehmen bleibt dauerhaft wettbewerbsfähig", "Ökonomie"]],
      "Umwelt = Ökologie, Menschen = Soziales, wirtschaftlicher Erfolg = Ökonomie.")
tf("Nachhaltiger Konsum bedeutet, so zu leben, dass auch spätere Generationen ihre Bedürfnisse noch befriedigen können.", True,
   "Richtig. Das ist der Kern des Nachhaltigkeitsgedankens.")
multi("Welche Verhaltensweisen sind nachhaltiger Konsum?", ["Kleidung länger tragen und reparieren",
   "regionale und saisonale Lebensmittel kaufen", "Second-Hand kaufen", "jedes Jahr das neueste Handy kaufen",
   "Einwegbecher bei jedem Kaffee"], [0, 1, 2],
   "Langes Nutzen, Reparieren, Gebrauchtkaufen und regionale Ware sparen Rohstoffe und Transportwege.")
mc("Wofür steht die Werbeformel AIDA?", ["Attention, Interest, Desire, Action", "Angebot, Information, Datum, Adresse",
   "Aktion, Idee, Druck, Absatz", "Achtung, Interesse, Daten, Abo"], 0,
   "AIDA: Aufmerksamkeit erregen, Interesse wecken, Wunsch (Desire) erzeugen, zum Kauf (Action) bringen.")
order("Bring die Stufen der AIDA-Formel in die richtige Reihenfolge.",
      ["Aufmerksamkeit erregen", "Interesse wecken", "Kaufwunsch erzeugen", "zum Kauf auffordern"],
      "Werbung will zuerst auffallen, dann neugierig machen, dann Verlangen wecken und schließlich zum Kauf führen.")
mc("Was ist „Quengelware“?", ["Süßigkeiten und Kleinkram an der Kasse, auf Augenhöhe von Kindern",
   "Ware, die sich schlecht verkauft", "Lebensmittel mit abgelaufenem Datum", "Ware im obersten Regal"], 0,
   "An der Kasse muss man warten. Kinder sehen die Süßigkeiten und quengeln, bis die Eltern kaufen.")
mc("Wo platzieren Supermärkte teure Markenprodukte besonders oft?", ["in Augenhöhe (Sichtzone)", "ganz unten am Boden",
   "im Lager", "ganz oben, kaum erreichbar"], 0,
   "Was in Augenhöhe steht, greift man am häufigsten. Günstigere Produkte stehen oft unten (Bückzone) oder oben (Reckzone).")
mc("Warum kostet ein Artikel oft 9,99 € statt 10 €?", ["Der Preis wirkt günstiger, weil man vor allem die erste Ziffer wahrnimmt.",
   "Das ist gesetzlich vorgeschrieben.", "Der Händler verdient so mehr Steuern zurück.", "Weil es keine 10-Euro-Scheine gibt."], 0,
   "Solche Schwellenpreise sollen einen günstigen Eindruck machen. Fast 10 € fühlen sich an wie „9 Euro irgendwas“.")
multi("Welche sind typische Verkaufsstrategien im Supermarkt?", ["Obst und Gemüse am Eingang", "Grundnahrungsmittel wie Milch weit hinten",
   "angenehme Musik und Duft", "Quengelware an der Kasse", "alle Preise doppelt so hoch wie online"], [0, 1, 2, 3],
   "Frische am Eingang wirkt einladend. Milch hinten zwingt zum Durchlaufen. Musik und Duft sorgen für Kauflaune.")
mc("Was ist Influencer-Marketing?", ["Werbung durch bekannte Personen in sozialen Medien, die Produkte zeigen oder empfehlen",
   "Werbung nur im Radio", "Werbung auf Plakaten am Bahnhof", "eine staatliche Verbraucherberatung"], 0,
   "Influencer haben viele Follower. Unternehmen bezahlen sie oder schenken ihnen Produkte, damit sie diese zeigen.")
tf("Bezahlte Werbung in sozialen Medien muss als Werbung (z. B. „Anzeige“ oder „Werbung“) gekennzeichnet sein.", True,
   "Richtig. Schleichwerbung ist verboten. Man soll erkennen, dass es sich um Werbung handelt.")
mc("Was ist „personalisierte Werbung“ im Internet?", ["Werbung, die auf deine gespeicherten Daten und dein Surfverhalten zugeschnitten ist",
   "Werbung, die alle Menschen gleich sehen", "Werbung, die man selbst gestaltet", "Werbung nur im Fernsehen"], 0,
   "Über Cookies und Profile wissen Anbieter, was dich interessiert, und zeigen dir passende Anzeigen.")
mc("Ein Spiel ist kostenlos, bietet aber Edelsteine für echtes Geld an. Wie heißt das?", ["In-App-Kauf", "Kaufvertrag auf Raten",
   "Dauerauftrag", "Leihvertrag"], 0, "Viele „kostenlose“ Apps verdienen ihr Geld mit In-App-Käufen. Hier sollte man genau auf die Kosten achten.")
mc("„Nur noch 2 Stück verfügbar! Angebot endet in 10 Minuten!“ – Welche Verkaufsstrategie ist das?", ["künstliche Verknappung und Zeitdruck",
   "Quengelware", "Schwellenpreis", "Gewährleistung"], 0, "Zeitdruck und Knappheit sollen dich zu einem schnellen Kauf ohne Nachdenken bringen.")
match("Ordne jede Werbefunktion richtig zu.",
      [["Kunden erfahren, dass es ein neues Produkt gibt", "Informationsfunktion"],
       ["Kunden sollen zum Kauf verleitet werden", "Beeinflussungsfunktion"],
       ["Ein Werbespot bringt die Zuschauer zum Lachen", "Unterhaltungsfunktion"]],
      "Werbung informiert, beeinflusst und unterhält, oft alles zugleich.")
tf("Werbung zeigt immer alle Nachteile eines Produkts offen auf.", False,
   "Falsch. Werbung stellt das Produkt möglichst positiv dar. Nachteile verschweigt sie meist.")
multi("Wie kannst du dich vor Werbefallen schützen?", ["Preise vergleichen", "eine Einkaufsliste schreiben",
   "eine Nacht über teure Käufe schlafen", "Testberichte unabhängiger Stellen lesen", "immer sofort zuschlagen"], [0, 1, 2, 3],
   "Mit Plan, Vergleich und etwas Abstand entscheidet man bewusster.")
cloze("Wer kauft, weil er etwas wirklich braucht, handelt ___. Wer kauft, weil er sich gerade belohnen will, ohne nachzudenken, macht einen ___.",
      [["überlegt", "rational", "vernünftig", "bedacht"], ["Impulskauf", "Spontankauf"]],
      "Impulskäufe entstehen aus dem Moment heraus. Werbung und Ladengestaltung fördern sie gezielt.")
mc("Welcher Begriff bezeichnet das Gut, auf das man verzichtet, wenn man sich für etwas anderes entscheidet?", ["Opportunitätskosten",
   "Mehrwertsteuer", "Gewinn", "Kaufkraft"], 0,
   "Wer sein Geld fürs Kino ausgibt, kann es nicht mehr für ein Buch ausgeben. Der entgangene Nutzen sind die Opportunitätskosten.",
   "Jede Entscheidung hat einen „Preis“ in Form eines Verzichts.")
mc("Welche Aussage über Bedürfnisse ist richtig?", ["Bedürfnisse verändern sich mit Alter, Einkommen und Zeit.",
   "Alle Menschen haben genau dieselben Bedürfnisse.", "Bedürfnisse kann man vollständig befriedigen, dann entstehen keine neuen.",
   "Bedürfnisse gibt es erst seit der Erfindung des Geldes."], 0,
   "Ein Kleinkind wünscht sich anderes als eine Jugendliche. Ist ein Wunsch erfüllt, entsteht meist schon der nächste.")
short("Wie nennt man ein Bedürfnis, das man nur hat, weil man in einer bestimmten Gesellschaft lebt, z. B. ein Theaterbesuch?", ["Kulturbedürfnis", "Kulturbedürfnisse"],
      "Kulturbedürfnisse sind nicht lebensnotwendig, gehören aber zum gesellschaftlichen Leben.")
free("Erkläre am Beispiel eines T-Shirts, warum der günstigste Preis nicht immer die nachhaltigste Wahl ist.",
     "Ein sehr billiges T-Shirt ist oft unter schlechten Arbeitsbedingungen und mit viel Chemie hergestellt worden. Es hält vielleicht nicht lange, sodass man bald ein neues braucht. "
     "Ein etwas teureres, fair hergestelltes T-Shirt schont Umwelt und Menschen und kann länger getragen werden.",
     ["ökologischer oder sozialer Aspekt genannt", "Bezug zu Preis oder Haltbarkeit"])
free("Beschreibe eine Werbung, die du kürzlich gesehen hast, und erkläre, mit welchem Trick sie dich zum Kauf bringen will.",
     "Ein Video in sozialen Medien zeigte eine bekannte Person mit neuen Kopfhörern. Sie wirkte glücklich und beliebt. "
     "Der Trick: Man soll glauben, dass man mit dem Produkt auch so cool wird. Außerdem gab es einen Rabattcode, der nur heute galt (Zeitdruck).",
     ["konkrete Werbung beschrieben", "mindestens eine Werbestrategie benannt und erklärt"])

# ------------------------------------------------------------------ Geld, Konto, Haushaltsplan
topic("geld")
match("Ordne jeder Funktion des Geldes ein Beispiel zu.",
      [["Tauschmittel (Zahlungsmittel)", "Jonas bezahlt sein Brötchen mit 1 €."],
       ["Wertaufbewahrungsmittel", "Mia legt Geld für ein Fahrrad zurück."],
       ["Wertmaßstab (Recheneinheit)", "Man kann vergleichen: Das Fahrrad kostet so viel wie 50 Kinokarten."]],
      "Geld erleichtert den Tausch, man kann es aufbewahren, und es macht Werte vergleichbar.")
mc("Welches Problem hatte der reine Tauschhandel (Ware gegen Ware)?", ["Man musste jemanden finden, der genau das hat, was man will, und das will, was man hat.",
   "Es gab zu viel Geld.", "Banken waren zu teuer.", "Waren durften nicht getauscht werden."], 0,
   "Ein Bauer mit Eiern, der Schuhe braucht, musste einen Schuster finden, der gerade Eier will. Geld löst dieses Problem.")
order("Bring die Entwicklung des Geldes in die richtige Reihenfolge.", ["Tauschhandel Ware gegen Ware", "Warengeld (z. B. Muscheln, Salz)",
      "Münzgeld", "Papiergeld (Banknoten)", "Buchgeld und digitales Bezahlen"],
      "Geld wurde immer praktischer: von Waren über Metallmünzen und Papier bis zu Zahlen auf dem Konto.")
mc("Was ist Buchgeld (Giralgeld)?", ["Guthaben auf einem Bankkonto", "Geld, das in Büchern versteckt ist",
   "Münzen aus Gold", "Gutscheine einer Buchhandlung"], 0,
   "Buchgeld existiert nur als Zahl auf dem Konto. Man kann damit z. B. überweisen oder mit Karte zahlen.")
tf("Münzen und Banknoten nennt man zusammen Bargeld.", True, "Richtig. Bargeld kann man anfassen, Buchgeld nicht.")
mc("Seit wann bezahlt man in Deutschland mit Euro-Bargeld?", ["seit 2002", "seit 1990", "seit 1949", "seit 2015"], 0,
   "Der Euro wurde 1999 als Buchgeld eingeführt. Münzen und Scheine gibt es seit dem 1. Januar 2002.")
short("Wie heißt die Bank, die für die Geldpolitik im Euroraum zuständig ist? (Abkürzung reicht)",
      ["Europäische Zentralbank", "EZB", "die EZB", "Europaeische Zentralbank"],
      "Die Europäische Zentralbank (EZB) in Frankfurt am Main sorgt für einen stabilen Euro.")
mc("Wozu braucht man ein Girokonto?", ["für den täglichen Zahlungsverkehr, z. B. Lohn empfangen und Miete überweisen",
   "nur zum Sparen mit hohen Zinsen", "nur für Aktien", "um Bargeld zu drucken"], 0,
   "Das Girokonto ist das „Alltagskonto“: Geld kommt herein und geht für Zahlungen hinaus.")
match("Ordne jeder Zahlungsart ihre Beschreibung zu.",
      [["Überweisung", "Man beauftragt die Bank einmalig, Geld auf ein anderes Konto zu schicken."],
       ["Dauerauftrag", "Ein gleicher Betrag wird regelmäßig zum selben Termin überwiesen."],
       ["Lastschrift", "Der Empfänger zieht das Geld mit Erlaubnis vom Konto ein."]],
      "Für die monatliche Miete eignet sich ein Dauerauftrag, für schwankende Handyrechnungen eine Lastschrift.")
mc("Mia zahlt jeden Monat 40 € gleichbleibend für ihren Sportverein. Was ist am praktischsten?", ["Dauerauftrag", "Barzahlung per Post",
   "Scheck", "einmalige Überweisung"], 0, "Ein Dauerauftrag überweist automatisch jeden Monat denselben Betrag.")
short("Wie heißt die internationale Kontonummer, die in Deutschland mit DE beginnt?", ["IBAN"],
      "IBAN steht für International Bank Account Number. Eine deutsche IBAN hat 22 Zeichen.")
calc("Eine deutsche IBAN beginnt mit „DE“ und hat insgesamt 22 Zeichen. Wie viele Ziffern folgen nach „DE“?", "20",
     "22 Zeichen minus die 2 Buchstaben DE ergibt 20 Ziffern.")
tf("Bei der Zahlung mit der Girocard (Debitkarte) wird das Geld zeitnah vom Girokonto abgebucht.", True,
   "Richtig. Bei einer klassischen Kreditkarte wird dagegen meist erst später gesammelt abgerechnet.")
mc("Was ist ein Kredit?", ["Geld, das man sich leiht und mit Zinsen zurückzahlen muss", "ein Geschenk der Bank",
   "das Guthaben auf dem Sparbuch", "eine Gebühr für das Bargeldabheben"], 0,
   "Ein Kredit (Darlehen) muss zurückgezahlt werden, und zwar meist mit Zinsen.")
mc("Was ist ein Dispositionskredit („Dispo“)?", ["Man darf sein Girokonto bis zu einem Rahmen überziehen, zahlt aber hohe Zinsen.",
   "ein zinsloses Geschenk", "ein Sparvertrag für Kinder", "eine kostenlose Kreditkarte"], 0,
   "Der Dispo ist bequem, aber teuer. Die Zinsen sind meist deutlich höher als bei einem normalen Kredit.")
tf("Für Konten von Minderjährigen bieten Banken normalerweise keinen Dispokredit an.", True,
   "Richtig. Jugendkonten werden in der Regel nur auf Guthabenbasis geführt, man kann also nicht ins Minus gehen.")
cloze("Wer Geld spart und auf ein Sparkonto legt, bekommt von der Bank ___. Wer einen Kredit aufnimmt, muss ___ bezahlen.",
      [["Zinsen", "Zins", "Guthabenzinsen"], ["Zinsen", "Zins", "Kreditzinsen"]],
      "Zinsen sind der Preis für geliehenes Geld. Die Bank leiht sich gewissermaßen dein Erspartes.")
calc("Ben legt 200 € für ein Jahr zu 2 % Zinsen an. Wie viele Euro Zinsen bekommt er nach einem Jahr?", "4 €",
     "2 % von 200 € = 200 € · 0,02 = 4 €.", "1 % von 200 € sind 2 €.")
calc("Lea leiht sich 500 € und muss nach einem Jahr 5 % Zinsen bezahlen. Wie viel muss sie insgesamt zurückzahlen?", "525 €",
     "Zinsen: 5 % von 500 € = 25 €. Zurück: 500 € + 25 € = 525 €.")
calc("Jonas bekommt 30 € Taschengeld im Monat und spart davon jeden Monat 8 €. Wie viel hat er nach einem Jahr gespart (ohne Zinsen)?", "96 €",
     "8 € · 12 Monate = 96 €.")
calc("Mia möchte Kopfhörer für 84 € kaufen. Sie kann 12 € im Monat sparen. Wie viele Monate muss sie sparen?", "7",
     "84 € : 12 € = 7 Monate.")
mc("Was gehört in einen Haushaltsplan?", ["alle Einnahmen und Ausgaben eines Zeitraums", "nur die Einkaufsliste für heute",
   "nur die Einnahmen", "die Telefonnummern der Familie"], 0,
   "Ein Haushaltsplan stellt Einnahmen und Ausgaben gegenüber. So sieht man, ob das Geld reicht.")
match("Ordne zu: fixe oder variable Ausgabe?",
      [["Miete", "fixe Ausgabe"], ["Kinobesuch", "variable Ausgabe"]],
      "Fixe Ausgaben fallen regelmäßig in gleicher Höhe an. Variable Ausgaben schwanken.")
multi("Welche Ausgaben sind typischerweise Fixkosten eines Haushalts?", ["Miete", "Strom-Abschlag", "Versicherungsbeiträge",
   "Handyvertrag", "Restaurantbesuch"], [0, 1, 2, 3],
   "Diese Beträge sind jeden Monat (fast) gleich und lassen sich kurzfristig kaum ändern.")
calc("Lea hat im Monat 45 € Einnahmen (Taschengeld und Babysitten). Sie gibt 18 € für Handy, 12 € für Snacks und 9 € für Kino aus. Wie viel Euro bleiben übrig?", "6 €",
     "Ausgaben: 18 + 12 + 9 = 39 €. Übrig: 45 € − 39 € = 6 €.")
calc("Familie Schulz hat 3.200 € Nettoeinkommen. Fixe Ausgaben: 1.900 €. Variable Ausgaben: 1.050 €. Wie viel Euro können sie sparen?", "250 €",
     "3.200 € − 1.900 € − 1.050 € = 250 €.")
calc("Ben gibt jede Woche 4,50 € für Snacks aus. Wie viel ist das in 4 Wochen?", "18 €", "4,50 € · 4 = 18 €.")
calc("Ein Handyvertrag kostet 15 € im Monat und läuft 24 Monate. Dazu kommt eine einmalige Gebühr von 30 €. Wie viel kostet er insgesamt?", "390 €",
     "15 € · 24 = 360 €. Dazu 30 € Gebühr = 390 €.")
calc("Jonas hat 120 € auf seinem Konto. Er zahlt 35 € für ein Spiel und bekommt 50 € zum Geburtstag. Wie hoch ist jetzt sein Kontostand?", "135 €",
     "120 € − 35 € + 50 € = 135 €.")
tf("Ein Haushaltsplan ist ausgeglichen, wenn die Ausgaben die Einnahmen übersteigen.", False,
   "Falsch. Übersteigen die Ausgaben die Einnahmen, entsteht ein Defizit. Ausgeglichen ist er, wenn beide gleich hoch sind oder Geld übrig bleibt.")
multi("Was sind häufige Ursachen für Überschuldung?", ["Arbeitslosigkeit", "Krankheit oder Trennung",
   "unüberlegte Ratenkäufe und Handyverträge", "fehlender Überblick über die eigenen Finanzen", "ein ausgeglichener Haushaltsplan"],
   [0, 1, 2, 3], "Oft kommen mehrere Gründe zusammen: weniger Einkommen und gleichzeitig laufende Verpflichtungen.")
mc("Wo bekommen verschuldete Menschen kostenlose und seriöse Hilfe?", ["bei einer Schuldnerberatungsstelle, z. B. der Verbraucherzentrale oder Wohlfahrtsverbänden",
   "bei einem Kredithai im Internet", "bei einem Gewinnspiel", "nirgends, Schulden muss man allein lösen"], 0,
   "Anerkannte Schuldnerberatungen helfen, einen Plan zu machen und mit den Gläubigern zu verhandeln.")
mc("Was bedeutet „Buy now, pay later“?", ["Man bekommt die Ware sofort und bezahlt später, oft in Raten.",
   "Man bezahlt sofort und bekommt die Ware erst Jahre später.", "Man bekommt alles geschenkt.", "Man darf nur bar bezahlen."], 0,
   "Das ist bequem, kann aber dazu verleiten, mehr zu kaufen, als man sich leisten kann.")
mc("Warum ist eine Bonitätsauskunft (Auskunft über die Kreditwürdigkeit) für eine Bank wichtig?", ["Sie zeigt, ob jemand bisher Kredite zuverlässig zurückgezahlt hat.",
   "Sie zeigt das Lieblingsessen.", "Sie ersetzt den Personalausweis.", "Sie zeigt die Schulnoten."], 0,
   "Banken prüfen damit die Kreditwürdigkeit (Bonität). Wer Raten nicht zahlt, bekommt einen negativen Eintrag bei einer Auskunftei.")
calc("Die Mehrwertsteuer auf ein T-Shirt für 20 € (netto) beträgt 19 %. Wie viel kostet es mit Steuer (brutto)?", "23,80 €",
     "19 % von 20 € = 3,80 €. 20 € + 3,80 € = 23,80 €.")
calc("Ein Pullover kostet 40 €. Im Schlussverkauf gibt es 25 % Rabatt. Wie viel kostet er jetzt?", "30 €",
     "25 % von 40 € = 10 €. 40 € − 10 € = 30 €.")
tf("Wer mit der Karte im Geschäft zahlt, braucht dafür Guthaben oder einen Kreditrahmen auf seinem Konto.", True,
   "Richtig. Kartenzahlung ist Buchgeld. Ist kein Geld auf dem Konto und kein Rahmen vereinbart, wird die Zahlung abgelehnt.")
order("Bring die Schritte zum Weg aus den Schulden in eine sinnvolle Reihenfolge.",
      ["alle Schulden und Einnahmen auflisten", "Hilfe bei einer Schuldnerberatung holen", "einen Haushaltsplan mit Sparmöglichkeiten erstellen",
       "mit den Gläubigern Ratenzahlungen vereinbaren"],
      "Zuerst braucht man einen Überblick, dann Unterstützung, dann einen Plan und schließlich Vereinbarungen.")
short("Wie nennt man jemanden, dem man Geld schuldet?", ["Gläubiger", "Glaeubiger", "Gläubigerin", "Kreditgeber"],
      "Der Gläubiger hat eine Forderung, der Schuldner muss zahlen.")
short("Wie nennt man jemanden, der Geld schuldet?", ["Schuldner", "Schuldnerin"],
      "Der Schuldner muss seine Schulden beim Gläubiger begleichen.")
mc("Was bedeutet Inflation für dein Erspartes?", ["Du kannst dir mit demselben Geld später weniger kaufen.",
   "Dein Geld wird automatisch mehr wert.", "Die Preise sinken dauerhaft.", "Nichts, Inflation betrifft nur Banken."], 0,
   "Steigen die Preise, sinkt die Kaufkraft des Geldes.")
multi("Welche Bezahlmöglichkeiten sind bargeldlos?", ["Überweisung", "Girocard", "Bezahlen mit dem Smartphone", "Kreditkarte", "Zahlen mit Münzen"],
      [0, 1, 2, 3], "Bargeldlos zahlt man mit Buchgeld. Münzen sind Bargeld.")
tf("Die PIN der Bankkarte sollte man aufschreiben und zusammen mit der Karte im Portemonnaie aufbewahren.", False,
   "Falsch. Die PIN gehört nur in den Kopf. Wer Karte und PIN zusammen findet, kann sofort Geld abheben.")
mc("Du bekommst eine E-Mail „Ihre Bank“: Bitte gib über diesen Link deine PIN und dein Passwort ein. Was ist das wahrscheinlich?",
   ["Phishing, ein Betrugsversuch", "eine normale Kontoauszugsmitteilung", "ein Gewinn", "ein Dauerauftrag"], 0,
   "Banken fragen nie per E-Mail nach PIN oder Passwort. Solche Mails sind Betrugsversuche (Phishing).")
cloze("Zahlt man einen Kredit in gleichen Teilbeträgen ab, spricht man von ___.", [["Raten", "Ratenzahlung", "Ratenzahlungen"]],
      "Bei Ratenkäufen verliert man leicht den Überblick, weil die Monatsbeträge klein wirken.")
calc("Ein Fernseher kostet bar 600 €. Auf Raten zahlt man 12 · 55 €. Wie viel Euro teurer ist der Ratenkauf?", "60 €",
     "12 · 55 € = 660 €. 660 € − 600 € = 60 € mehr.")
mc("Welche Aussage zum Sparen ist richtig?", ["Wer regelmäßig einen kleinen Betrag zurücklegt, hat einen Puffer für unerwartete Ausgaben.",
   "Sparen lohnt sich nur bei großem Einkommen.", "Gespartes Geld verschwindet nach einem Jahr.", "Sparen ist für Jugendliche verboten."], 0,
   "Ein Notgroschen hilft, wenn z. B. das Fahrrad kaputtgeht, ohne Schulden machen zu müssen.")
free("Erstelle für dich einen einfachen Monatshaushaltsplan mit mindestens zwei Einnahmen und drei Ausgaben und berechne, was übrig bleibt.",
     "Einnahmen: Taschengeld 30 €, Rasenmähen bei Nachbarn 15 € = 45 €. Ausgaben: Handy 10 €, Snacks 12 €, Sparen für Fahrrad 15 € = 37 €. Übrig: 8 €.",
     ["mind. zwei Einnahmen und drei Ausgaben", "Differenz richtig berechnet"])
free("Erkläre, warum ein Ratenkauf für Jugendliche riskant sein kann.",
     "Die einzelnen Raten wirken klein, deshalb kauft man leicht etwas, das man sich eigentlich nicht leisten kann. Mehrere Raten zusammen belasten jeden Monat das Taschengeld. "
     "Oft ist der Ratenkauf am Ende teurer als ein Barkauf, und wer nicht zahlen kann, rutscht in Schulden.",
     ["Unterschätzen der Gesamtkosten oder Überblicksverlust", "Gefahr der Verschuldung oder Mehrkosten"])

# ------------------------------------------------------------------ Unternehmen, Wirtschaftskreislauf, Arbeitsteilung
topic("unternehmen")
mc("Welche Hauptaufgabe haben Unternehmen in der Wirtschaft?", ["Sie stellen Güter und Dienstleistungen her und bieten sie an.",
   "Sie beschließen Gesetze.", "Sie sprechen Urteile.", "Sie drucken Geld."], 0,
   "Unternehmen sind die Produzenten. Sie stellen Güter her oder erbringen Dienstleistungen für andere.")
mc("Welches Ziel verfolgen die meisten privaten Unternehmen vor allem?", ["Gewinn erzielen", "möglichst hohe Verluste",
   "Steuern festlegen", "Wahlen gewinnen"], 0,
   "Private Unternehmen wollen Gewinn machen. Daneben gibt es weitere Ziele wie sichere Arbeitsplätze oder Umweltschutz.")
calc("Eine Schülerfirma verkauft 80 Kuchenstücke zu je 1,50 €. Wie hoch ist der Umsatz?", "120 €",
     "Umsatz = Preis · Menge = 1,50 € · 80 = 120 €.", "Umsatz = Preis mal Menge")
calc("Die Schülerfirma hatte 120 € Umsatz und 45 € Kosten für Zutaten. Wie hoch ist der Gewinn?", "75 €",
     "Gewinn = Umsatz − Kosten = 120 € − 45 € = 75 €.")
calc("Ein Bäcker verkauft Brot für 2.000 € am Tag. Mehl, Strom und andere Vorleistungen kosten ihn 1.200 €. Wie hoch ist die Wertschöpfung?", "800 €",
     "Wertschöpfung = Produktionswert − Vorleistungen = 2.000 € − 1.200 € = 800 €.",
     "Ziehe die gekauften Vorleistungen ab.")
mc("Was bedeutet Wertschöpfung?", ["Der Wert, den ein Unternehmen durch seine Arbeit zu den eingekauften Vorleistungen hinzufügt",
   "das Geld, das ein Unternehmen spart", "die Summe aller Steuern", "der Wert des Firmengebäudes"], 0,
   "Aus Mehl für wenige Cent wird ein Brot für mehrere Euro. Der Unterschied ist die Wertschöpfung des Bäckers.")
match("Ordne die Produktionsfaktoren den Beispielen zu.",
      [["Arbeit", "die Bäckerin, die den Teig knetet"], ["Boden", "das Feld, auf dem Weizen wächst"],
       ["Kapital", "der Backofen und die Knetmaschine"]],
      "Die klassischen Produktionsfaktoren sind Arbeit, Boden und Kapital. Heute zählt man oft noch Wissen dazu.")
tf("Mit „Kapital“ als Produktionsfaktor sind vor allem Maschinen, Werkzeuge und Gebäude gemeint.", True,
   "Richtig. Man spricht von Realkapital. Geld wird erst zum Produktionsfaktor, wenn man damit z. B. Maschinen kauft.")
order("Bring die Wertschöpfungskette eines Holztisches in die richtige Reihenfolge.",
      ["Förster fällt Bäume", "Sägewerk schneidet Bretter", "Tischlerei baut den Tisch", "Möbelhaus verkauft den Tisch"],
      "Auf jeder Stufe kommt Wert hinzu, bis das fertige Produkt beim Kunden ist.")
mc("Welche zwei Gruppen stehen im einfachen Wirtschaftskreislauf einander gegenüber?", ["private Haushalte und Unternehmen",
   "Staat und Ausland", "Banken und Gerichte", "Schulen und Vereine"], 0,
   "Im einfachen Modell gibt es nur Haushalte und Unternehmen. Staat, Banken und Ausland kommen erst im erweiterten Modell dazu.")
match("Ordne im einfachen Wirtschaftskreislauf zu, was fließt.",
      [["von den Haushalten zu den Unternehmen (Güterstrom)", "Arbeitskraft"],
       ["von den Unternehmen zu den Haushalten (Geldstrom)", "Lohn und Gehalt"],
       ["von den Unternehmen zu den Haushalten (Güterstrom)", "Konsumgüter"],
       ["von den Haushalten zu den Unternehmen (Geldstrom)", "Konsumausgaben"]],
      "Güter- und Geldströme fließen jeweils in entgegengesetzte Richtung.")
tf("Im Wirtschaftskreislauf fließen Geldströme und Güterströme in entgegengesetzte Richtungen.", True,
   "Richtig. Für Arbeit gibt es Lohn, für Waren gibt man Geld aus.")
cloze("Im einfachen Wirtschaftskreislauf stellen die Haushalte den Unternehmen ihre ___ zur Verfügung und bekommen dafür ___.",
      [["Arbeitskraft", "Arbeit", "Arbeitsleistung"], ["Einkommen", "Lohn", "Gehalt", "Lohn und Gehalt"]],
      "Mit dem Einkommen kaufen die Haushalte wiederum Güter der Unternehmen.")
mc("Was ist der Wirtschaftskreislauf?", ["ein vereinfachtes Modell der Geld- und Güterströme in einer Volkswirtschaft",
   "ein Radweg rund um eine Fabrik", "ein Gesetz über Steuern", "eine Bank"], 0,
   "Modelle vereinfachen die Wirklichkeit, damit man Zusammenhänge besser versteht.")
match("Ordne jedes Unternehmen seinem Wirtschaftssektor zu.",
      [["Bauernhof", "primärer Sektor"], ["Autofabrik", "sekundärer Sektor"], ["Friseursalon", "tertiärer Sektor"]],
      "Primär: Urproduktion (Land- und Forstwirtschaft, Fischerei, Bergbau). Sekundär: Industrie und Handwerk. Tertiär: Dienstleistungen.")
mc("Zu welchem Sektor gehört ein Fischereibetrieb?", ["primärer Sektor", "sekundärer Sektor", "tertiärer Sektor", "zu keinem"], 0,
   "Fischerei gewinnt Rohstoffe aus der Natur und gehört damit zur Urproduktion.")
mc("Zu welchem Sektor gehört eine Bank?", ["tertiärer Sektor", "primärer Sektor", "sekundärer Sektor", "zu keinem"], 0,
   "Banken erbringen Dienstleistungen, also tertiärer Sektor.")
short("Wie heißt der Wirtschaftssektor der Dienstleistungen?", ["tertiärer Sektor", "tertiaerer Sektor", "tertiär", "Dienstleistungssektor", "dritter Sektor"],
      "Handel, Verkehr, Banken, Gesundheit, Bildung und viele mehr gehören zum tertiären Sektor.")
tf("In Deutschland arbeiten heute die meisten Erwerbstätigen im Dienstleistungssektor.", True,
   "Richtig. Rund drei Viertel arbeiten im tertiären Sektor. In der Landwirtschaft ist es nur noch ein kleiner Anteil.")
mc("Was versteht man unter Strukturwandel?", ["die Verschiebung der Beschäftigung zwischen den Wirtschaftssektoren im Lauf der Zeit",
   "den Umbau eines Hauses", "eine Steuererhöhung", "den Wechsel der Regierung"], 0,
   "Früher arbeiteten die meisten Menschen in der Landwirtschaft, dann in der Industrie, heute vor allem in Dienstleistungen.")
order("Bring die Entwicklung in Deutschland in die richtige Reihenfolge: Wo arbeiteten jeweils die meisten Menschen?",
      ["Landwirtschaft (vor der Industrialisierung)", "Industrie (um 1900 bis etwa 1970)", "Dienstleistungen (heute)"],
      "Das nennt man den Weg von der Agrar- über die Industrie- zur Dienstleistungsgesellschaft.")
multi("Welche Ursachen hat der Strukturwandel?", ["Maschinen ersetzen Handarbeit (Automatisierung)", "Digitalisierung",
   "billigere Produktion im Ausland", "steigende Nachfrage nach Dienstleistungen", "die Erfindung der Schulpflicht"], [0, 1, 2, 3],
   "Durch Technik braucht man in Landwirtschaft und Industrie weniger Menschen, Dienstleistungen werden wichtiger.")
mc("Was ist Arbeitsteilung?", ["Eine Gesamtaufgabe wird in Teilaufgaben zerlegt, die verschiedene Personen oder Betriebe übernehmen.",
   "Jeder macht alles selbst.", "Man teilt sich einen Arbeitsplatz zu Hause.", "Man arbeitet nur halbtags."], 0,
   "Durch Spezialisierung kann jeder das tun, was er am besten kann. Das steigert die Produktivität.")
match("Ordne die Form der Arbeitsteilung dem Beispiel zu.",
      [["berufliche Arbeitsteilung", "Es gibt eigene Berufe wie Bäcker, Tischlerin und Ärztin."],
       ["innerbetriebliche Arbeitsteilung", "Am Fließband baut jede Arbeiterin nur ein bestimmtes Teil ein."],
       ["internationale Arbeitsteilung", "Kakao wächst in Ghana, die Schokolade wird in Deutschland hergestellt."]],
      "Arbeitsteilung gibt es zwischen Berufen, innerhalb eines Betriebs, zwischen Betrieben und zwischen Ländern.")
mc("Wer führte 1913 in seinen Autofabriken das Fließband ein und machte so Autos für viele erschwinglich?", ["Henry Ford", "Adam Smith",
   "Karl Marx", "Ludwig Erhard"], 0, "Henry Ford ließ das Modell T am Fließband bauen. Die Produktionszeit sank stark, und das Auto wurde billiger.")
mc("Welcher Ökonom beschrieb 1776 am Beispiel der Stecknadelherstellung die Vorteile der Arbeitsteilung?", ["Adam Smith", "Henry Ford",
   "Ludwig Erhard", "Karl Marx"], 0,
   "Adam Smith zeigte in „Der Wohlstand der Nationen“: Zehn spezialisierte Arbeiter schaffen viel mehr Nadeln als zehn, die jeder alles machen.")
multi("Welche Vorteile hat Arbeitsteilung?", ["höhere Produktivität", "Spezialisierung und Übung", "günstigere Produkte", "eintönige Arbeit"],
      [0, 1, 2], "Eintönige Arbeit ist ein Nachteil, kein Vorteil.")
multi("Welche Nachteile kann Arbeitsteilung haben?", ["eintönige Tätigkeiten", "Abhängigkeit von anderen (z. B. Zulieferern)",
   "Fehlt ein Glied der Kette, steht alles still", "höhere Produktivität"], [0, 1, 2],
   "Wenn ein Zulieferer ausfällt, kann z. B. ein ganzes Autowerk stillstehen.")
tf("Fehlende Computerchips aus Asien können in einer deutschen Autofabrik die Produktion stoppen. Das zeigt die Abhängigkeit durch Arbeitsteilung.", True,
   "Richtig. Lange Lieferketten machen anfällig für Störungen.")
multi("Was gehört zu einer nachhaltigen Produktion?", ["Energie sparen und erneuerbare Energie nutzen", "Abfälle vermeiden und recyceln",
   "faire Löhne und sichere Arbeitsplätze", "langlebige, reparierbare Produkte", "Abwasser ungereinigt in den Fluss leiten"], [0, 1, 2, 3],
   "Nachhaltige Produktion achtet auf Umwelt, Menschen und wirtschaftlichen Erfolg zugleich.")
mc("Was bedeutet Kreislaufwirtschaft?", ["Rohstoffe aus alten Produkten werden wiederverwendet, statt sie wegzuwerfen.",
   "Fabriken stehen im Kreis.", "Waren werden nur im Kreis verkauft.", "Man kauft nur bei Kreisläufern."], 0,
   "Ziel ist, möglichst wenig Abfall zu erzeugen und Rohstoffe immer wieder zu nutzen.")
mc("Was ist ein Einzelunternehmen?", ["Ein Unternehmen, das einer einzigen Person gehört, die allein entscheidet und haftet",
   "ein Unternehmen mit nur einem Produkt", "ein Unternehmen des Staates", "ein Verein"], 0,
   "Viele kleine Betriebe wie Friseursalons oder Handwerksbetriebe sind Einzelunternehmen.")
match("Ordne die Unternehmensgröße der Beschreibung zu.",
      [["Kleinstunternehmen", "weniger als 10 Beschäftigte"], ["Großunternehmen", "250 und mehr Beschäftigte"]],
      "Die meisten Unternehmen in Deutschland sind kleine und mittlere Unternehmen (KMU).")
tf("Der Großteil der Unternehmen in Deutschland sind kleine und mittlere Unternehmen.", True,
   "Richtig. Über 99 % aller Unternehmen sind KMU. Sie heißen oft „Mittelstand“.")
multi("Welche Bedeutung haben Unternehmen für eine Region?", ["Sie schaffen Arbeits- und Ausbildungsplätze.",
   "Sie zahlen Steuern an die Gemeinde.", "Sie versorgen die Menschen mit Gütern.", "Sie wählen den Bürgermeister."], [0, 1, 2],
   "Unternehmen zahlen z. B. Gewerbesteuer an die Gemeinde. Den Bürgermeister wählen die Bürger.")
short("Welche Steuer zahlen Gewerbebetriebe an ihre Gemeinde?", ["Gewerbesteuer", "die Gewerbesteuer"],
      "Die Gewerbesteuer ist eine der wichtigsten Einnahmen der Städte und Gemeinden.")
cloze("Wer ein Unternehmen gründet und leitet, heißt ___. Er oder sie trägt das ___, also die Gefahr, Geld zu verlieren.",
      [["Unternehmer", "Unternehmerin", "Gründer", "Gründerin"], ["Risiko", "unternehmerische Risiko"]],
      "Unternehmer haben Chancen auf Gewinn, tragen aber auch das Verlustrisiko.")
mc("Was ist ein Start-up?", ["ein junges Unternehmen mit einer neuen Geschäftsidee", "ein Autorennen",
   "eine staatliche Behörde", "ein Kredit"], 0, "Start-ups setzen oft auf neue Technik oder neue Ideen und wollen schnell wachsen.")
mc("Warum lassen Unternehmen Bauteile oft von anderen Firmen (Zulieferern) herstellen?", ["Spezialisierte Zulieferer können günstiger und besser produzieren.",
   "Das ist gesetzlich vorgeschrieben.", "Damit sie keine Steuern zahlen müssen.", "Weil sie selbst keine Mitarbeiter haben dürfen."], 0,
   "Das ist überbetriebliche Arbeitsteilung: Jeder macht, was er am besten kann.")
tf("Ein Unternehmen kann auch dann gut wirtschaften, wenn es dauerhaft mehr ausgibt als es einnimmt.", False,
   "Falsch. Dauerhafte Verluste zehren das Kapital auf. Am Ende droht die Insolvenz.")
short("Wie nennt man es, wenn ein Unternehmen seine Rechnungen nicht mehr bezahlen kann?", ["Insolvenz", "Pleite", "Konkurs", "Zahlungsunfähigkeit"],
      "Bei einer Insolvenz ist das Unternehmen zahlungsunfähig. Ein Insolvenzverfahren regelt, wer wie viel Geld bekommt.")
mc("Was ist ein Betrieb im Unterschied zum Unternehmen?", ["eine einzelne Produktionsstätte, z. B. ein Werk, das zu einem Unternehmen gehören kann",
   "dasselbe wie ein Staat", "eine Bank", "ein Gericht"], 0,
   "Ein großes Unternehmen kann viele Betriebe (Werke, Filialen) an verschiedenen Orten haben.")
mc("Was bedeutet Automatisierung?", ["Maschinen und Computer übernehmen Arbeitsschritte, die früher Menschen erledigt haben.",
   "Alle fahren mit dem Auto zur Arbeit.", "Produkte werden nur noch von Hand gemacht.", "Arbeit wird verboten."], 0,
   "Automatisierung erhöht die Produktivität, verändert aber auch Berufe.")
calc("Ein Werk baut mit 200 Beschäftigten 1.000 Fahrräder pro Woche. Wie viele Fahrräder sind das pro Beschäftigtem?", "5",
     "1.000 : 200 = 5 Fahrräder pro Person. Das ist ein einfaches Maß für Produktivität.")
calc("Eine Schülerfirma kauft 50 Jutebeutel für insgesamt 75 € und bedruckt sie. Sie verkauft alle für je 4 €. Wie hoch ist der Gewinn?", "125 €",
     "Umsatz: 50 · 4 € = 200 €. Gewinn: 200 € − 75 € = 125 €.")
free("Beschreibe den einfachen Wirtschaftskreislauf mit eigenen Worten an einem Beispiel aus deiner Familie.",
     "Meine Mutter arbeitet in einem Unternehmen und stellt ihm ihre Arbeitskraft zur Verfügung. Dafür bekommt sie Lohn. "
     "Mit dem Lohn kauft unsere Familie im Supermarkt ein. Das Geld fließt so zurück zu den Unternehmen, die uns dafür Waren geben.",
     ["Arbeit gegen Einkommen erklärt", "Konsumausgaben gegen Güter erklärt"])
free("Nenne ein Unternehmen aus deiner Region (ohne Bewertung) und beschreibe, was es herstellt und in welchem Sektor es tätig ist.",
     "In unserer Stadt gibt es eine Bäckerei mit mehreren Filialen. Sie backt Brot und Kuchen (Handwerk, sekundärer Sektor) und verkauft sie in eigenen Läden (Handel, tertiärer Sektor).",
     ["Produkt oder Leistung beschrieben", "Sektor richtig zugeordnet"])
mc("Welcher Produktionsfaktor wird heute oft als vierter neben Arbeit, Boden und Kapital genannt?", ["Wissen (Bildung, Know-how)",
   "Wetter", "Werbung", "Taschengeld"], 0, "Gut ausgebildete Fachkräfte und neue Ideen sind für Unternehmen heute besonders wichtig.")
tf("Ein Supermarkt gehört zum sekundären Sektor, weil er Lebensmittel verkauft.", False,
   "Falsch. Handel ist eine Dienstleistung und gehört zum tertiären Sektor.")

# ------------------------------------------------------------------ Markt und Preisbildung
topic("markt")
mc("Was ist ein Markt im wirtschaftlichen Sinn?", ["jeder Ort, an dem Angebot und Nachfrage zusammentreffen",
   "nur der Wochenmarkt auf dem Marktplatz", "ein Supermarkt", "ein Gesetzbuch"], 0,
   "Märkte können real (Wochenmarkt) oder digital (Onlineshop) sein. Entscheidend ist das Zusammentreffen von Anbietern und Nachfragern.")
match("Ordne jedem Markt ein Beispiel zu.",
      [["Gütermarkt", "Wochenmarkt mit Obst und Gemüse"], ["Arbeitsmarkt", "Stellenanzeigen und Bewerbungen"],
       ["Finanzmarkt", "Handel mit Aktien an der Börse"]],
      "Auf dem Arbeitsmarkt wird Arbeitskraft angeboten (von Arbeitnehmern) und nachgefragt (von Arbeitgebern).")
tf("Auf dem Arbeitsmarkt sind die Arbeitnehmer die Anbieter von Arbeitskraft.", True,
   "Richtig. Arbeitnehmer bieten ihre Arbeitskraft an, Unternehmen fragen sie nach.")
mc("Wie verhält sich die Nachfrage normalerweise, wenn der Preis eines Gutes steigt?", ["Sie sinkt.", "Sie steigt.",
   "Sie bleibt immer gleich.", "Sie verschwindet sofort ganz."], 0,
   "Je teurer etwas ist, desto weniger wird davon gekauft. Das ist das Gesetz der Nachfrage.")
mc("Wie verhält sich das Angebot normalerweise, wenn der Preis eines Gutes steigt?", ["Es steigt.", "Es sinkt.",
   "Es bleibt gleich.", "Es wird verboten."], 0,
   "Höhere Preise versprechen mehr Gewinn. Deshalb wollen Anbieter mehr verkaufen.")
cloze("Je höher der Preis, desto ___ die nachgefragte Menge und desto ___ die angebotene Menge.",
      [["geringer", "kleiner", "niedriger", "weniger"], ["größer", "höher", "mehr", "groesser", "hoeher"]],
      "Anbieter und Nachfrager reagieren gegensätzlich auf den Preis.")
short("Wie heißt der Preis, bei dem die angebotene und die nachgefragte Menge gleich groß sind?",
      ["Gleichgewichtspreis", "Marktpreis", "Gleichgewichtspreis (Marktpreis)"],
      "Beim Gleichgewichtspreis wird der Markt „geräumt“: Alle, die zu diesem Preis kaufen oder verkaufen wollen, kommen zum Zug.")
mc("Was entsteht, wenn der Preis über dem Gleichgewichtspreis liegt?", ["ein Angebotsüberhang", "ein Nachfrageüberhang",
   "ein Gleichgewicht", "ein Monopol"], 0,
   "Bei hohem Preis wird viel angeboten, aber wenig gekauft. Die Händler bleiben auf Ware sitzen und senken die Preise.")
mc("Was entsteht, wenn der Preis unter dem Gleichgewichtspreis liegt?", ["ein Nachfrageüberhang", "ein Angebotsüberhang",
   "ein Gleichgewicht", "ein Oligopol"], 0,
   "Bei niedrigem Preis wollen viele kaufen, aber wenige verkaufen. Die Ware wird knapp, der Preis steigt.")
match("Ordne die Folgen richtig zu.",
      [["Angebotsüberhang", "Der Preis sinkt."], ["Nachfrageüberhang", "Der Preis steigt."]],
      "Der Preis bewegt sich so lange, bis das Gleichgewicht erreicht ist.")
calc("Auf dem Wochenmarkt: Bei 2 € pro Kilo Äpfel wollen Kunden 60 kg kaufen, Händler bieten 60 kg an. Bei 3 € kaufen sie 40 kg, angeboten werden 80 kg. Wie viel Euro beträgt der Gleichgewichtspreis?", "2 €",
     "Bei 2 € sind Angebot und Nachfrage gleich (60 kg). Das ist der Gleichgewichtspreis.")
calc("Bei einem Preis von 3 € pro Kilo werden 80 kg Äpfel angeboten, aber nur 40 kg nachgefragt. Wie groß ist der Angebotsüberhang in kg?", "40 kg",
     "80 kg − 40 kg = 40 kg bleiben unverkauft.")
calc("Bei einem Preis von 1 € pro Kilo wollen Kunden 90 kg Äpfel kaufen, die Händler bieten aber nur 30 kg an. Wie groß ist der Nachfrageüberhang in kg?", "60 kg",
     "90 kg − 30 kg = 60 kg werden nachgefragt, sind aber nicht da.")
calc("Im Gleichgewicht werden 60 kg Äpfel zu je 2 € verkauft. Wie hoch ist der Umsatz aller Händler?", "120 €",
     "Umsatz = Preis · Menge = 2 € · 60 = 120 €.")
mc("Wie heißt die Kurve, die zeigt, welche Menge Käufer zu welchem Preis kaufen wollen?", ["Nachfragekurve", "Angebotskurve",
   "Konjunkturkurve", "Lernkurve"], 0, "Die Nachfragekurve fällt von links oben nach rechts unten.")
mc("Wie verläuft die Angebotskurve im Preis-Mengen-Diagramm normalerweise?", ["von links unten nach rechts oben (steigend)",
   "von links oben nach rechts unten (fallend)", "waagerecht", "als Kreis"], 0,
   "Bei höheren Preisen wird mehr angeboten, also steigt die Kurve.")
short("Wie heißt der Punkt, an dem sich Angebots- und Nachfragekurve schneiden?", ["Gleichgewichtspunkt", "Marktgleichgewicht", "Gleichgewicht", "Schnittpunkt"],
      "Am Gleichgewichtspunkt liest man Gleichgewichtspreis und Gleichgewichtsmenge ab.")
mc("Ein neues Spiel wird durch einen Hype plötzlich sehr beliebt. Was passiert mit dem Preis, wenn das Angebot gleich bleibt?",
   ["Er steigt.", "Er sinkt.", "Er bleibt sicher gleich.", "Er wird null."], 0,
   "Die Nachfrage steigt. Bei gleichem Angebot entsteht ein Nachfrageüberhang, der Preis steigt.")
mc("Eine Rekordernte bringt sehr viele Erdbeeren auf den Markt. Was passiert normalerweise mit dem Erdbeerpreis?", ["Er sinkt.",
   "Er steigt.", "Er bleibt sicher gleich.", "Er wird vom Bürgermeister festgelegt."], 0,
   "Das Angebot steigt stark. Damit alle Erdbeeren verkauft werden, müssen die Preise sinken.")
multi("Was kann die Nachfrage nach einem Gut beeinflussen (außer dem Preis)?", ["das Einkommen der Käufer", "Mode und Trends",
   "Preise von Ersatzgütern", "Werbung", "die Hausnummer des Verkäufers"], [0, 1, 2, 3],
   "Steigt das Einkommen oder wird etwas Mode, kaufen die Leute mehr davon.")
multi("Was kann das Angebot eines Gutes beeinflussen (außer dem Preis)?", ["Kosten für Rohstoffe und Energie", "neue Technik",
   "Wetter (bei Agrarprodukten)", "Anzahl der Anbieter", "das Lieblingsessen der Käufer"], [0, 1, 2, 3],
   "Steigen z. B. die Energiekosten, wird die Produktion teurer und das Angebot sinkt.")
match("Ordne die Funktionen des Preises den Beschreibungen zu.",
      [["Signalfunktion", "Ein hoher Preis zeigt an, dass ein Gut knapp ist."],
       ["Lenkungsfunktion", "Produktion wird dorthin gelenkt, wo hohe Preise Gewinne versprechen."],
       ["Ausgleichsfunktion", "Der Preis bringt Angebot und Nachfrage zum Ausgleich."]],
      "Der Preis ist im Markt das wichtigste Steuerungssignal.")
mc("Welches ist KEINE Bedingung des vollkommenen Marktes?", ["Die Anbieter sprechen ihre Preise heimlich ab.",
   "Alle Güter sind gleichartig (homogen).", "Alle haben einen vollständigen Marktüberblick (Markttransparenz).",
   "Käufer haben keine persönlichen Vorlieben für einen Händler."], 0,
   "Preisabsprachen widersprechen dem freien Wettbewerb. Die anderen drei sind Bedingungen des vollkommenen Marktes.")
multi("Welche Bedingungen gehören zum Modell des vollkommenen Marktes?", ["homogene (gleichartige) Güter", "vollständige Markttransparenz",
   "keine Vorlieben (Präferenzen) für bestimmte Anbieter", "sofortige Reaktion auf Preisänderungen", "nur ein einziger Anbieter"], [0, 1, 2, 3],
   "Im vollkommenen Markt gibt es viele Anbieter. Nur einer wäre ein Monopol.")
tf("In der Wirklichkeit gibt es kaum vollkommene Märkte.", True,
   "Richtig. Käufer kennen nicht alle Preise, haben Lieblingsgeschäfte, und Produkte unterscheiden sich. Die Börse kommt dem Modell recht nahe.")
mc("Welcher reale Markt kommt dem vollkommenen Markt am nächsten?", ["die Börse", "der Kiosk an der Ecke",
   "der Friseursalon", "das einzige Kino der Stadt"], 0,
   "An der Börse werden gleichartige Wertpapiere gehandelt, die Preise sind für alle sichtbar und ändern sich sehr schnell.")
match("Ordne die Marktform der Zahl der Anbieter zu.",
      [["Monopol", "ein Anbieter"], ["Oligopol", "wenige Anbieter"], ["Polypol", "viele Anbieter"]],
      "Mono = einer, Oligo = wenige, Poly = viele.")
mc("Auf einem großen Wochenmarkt verkaufen 25 Stände Gemüse. Welche Marktform liegt vor?", ["Polypol", "Monopol",
   "Oligopol", "Duopol"], 0, "Viele Anbieter: Polypol. Hier gibt es starken Wettbewerb.")
mc("Wenige große Konzerne teilen sich den Markt für Mineralöl (Tankstellen). Welche Marktform ist das?", ["Oligopol", "Polypol",
   "Monopol", "vollkommener Markt"], 0, "Wenige große Anbieter: Oligopol. Sie beobachten sich gegenseitig genau.")
mc("Ein Wasserversorger ist in einer Stadt der einzige Anbieter von Leitungswasser. Welche Marktform ist das?", ["Monopol",
   "Oligopol", "Polypol", "Teilmarkt"], 0, "Ein einziger Anbieter hat ein Monopol. Deshalb überwacht der Staat solche Preise.")
mc("Welcher Nachteil droht Verbrauchern bei einem Monopol?", ["hohe Preise, weil es keine Konkurrenz gibt",
   "zu viele Wahlmöglichkeiten", "zu niedrige Preise", "zu viel Wettbewerb"], 0,
   "Ohne Konkurrenz muss der Monopolist nicht auf Preise anderer achten und kann höhere Preise verlangen.")
tf("Im Polypol hat ein einzelner Anbieter kaum Einfluss auf den Marktpreis.", True,
   "Richtig. Verlangt er mehr, kaufen die Kunden bei den vielen anderen.")
short("Wie nennt man eine verbotene Absprache von Unternehmen über Preise?", ["Kartell", "Preisabsprache", "Preiskartell"],
      "Kartelle schaden dem Wettbewerb und den Verbrauchern. Sie sind in Deutschland grundsätzlich verboten.")
mc("Welche Behörde überwacht in Deutschland den Wettbewerb und geht gegen Kartelle vor?", ["das Bundeskartellamt",
   "das Bundesverfassungsgericht", "das Jugendamt", "die Bundesagentur für Arbeit"], 0,
   "Das Bundeskartellamt in Bonn kann Bußgelder verhängen und Fusionen untersagen.")
tf("Wettbewerb zwingt Unternehmen, gute Qualität zu günstigen Preisen anzubieten.", True,
   "Richtig. Wer zu teuer oder schlecht ist, verliert Kunden an die Konkurrenz.")
multi("Welche Vorteile hat Wettbewerb für Verbraucher?", ["günstigere Preise", "mehr Auswahl", "Anreiz für neue Ideen (Innovationen)",
   "einheitliche Preise durch Absprachen"], [0, 1, 2], "Absprachen sind gerade das Gegenteil von Wettbewerb.")
mc("Was ist ein Höchstpreis, den der Staat festlegt?", ["ein Preis, der nicht überschritten werden darf",
   "ein Preis, der nicht unterschritten werden darf", "der Preis an der Börse", "der Preis im Monopol"], 0,
   "Höchstpreise sollen Verbraucher schützen, führen aber oft zu Knappheit, weil zu dem Preis wenig angeboten wird.")
mc("Was ist ein Mindestpreis?", ["ein vom Staat festgelegter Preis, der nicht unterschritten werden darf",
   "der niedrigste Preis im Sonderangebot", "ein Preis, der nie bezahlt wird", "ein Preis nur für Kinder"], 0,
   "Ein Beispiel ist der gesetzliche Mindestlohn: Er ist ein Mindestpreis für Arbeit.")
tf("Der gesetzliche Mindestlohn ist ein Beispiel für einen staatlichen Mindestpreis auf dem Arbeitsmarkt.", True,
   "Richtig. Arbeitgeber dürfen nicht weniger als den Mindestlohn pro Stunde bezahlen.")
order("Bring die Vorgänge bei einem Nachfrageüberhang in die richtige Reihenfolge.",
      ["Viele wollen kaufen, die Ware ist knapp.", "Anbieter erhöhen den Preis.", "Einige Käufer verzichten, Anbieter bieten mehr an.",
       "Angebot und Nachfrage gleichen sich aus."],
      "Über den Preis wird der Markt wieder ins Gleichgewicht gebracht.")
cloze("Wenige Anbieter bilden ein ___, ein einziger Anbieter hat ein ___.", [["Oligopol"], ["Monopol"]],
      "Polypol, Oligopol und Monopol sind die drei Marktformen auf der Angebotsseite.")
mc("Konzertkarten für eine sehr beliebte Band sind in Minuten ausverkauft. Später werden sie für das Dreifache weiterverkauft. Was zeigt das?",
   ["Zum ursprünglichen Preis gab es einen Nachfrageüberhang.", "Es gab einen Angebotsüberhang.",
    "Der Preis war viel zu hoch.", "Es gab keine Nachfrage."], 0,
   "Der Ausgabepreis lag unter dem Gleichgewichtspreis. Darum wollten viel mehr Fans Karten, als es gab.")
mc("Was bedeutet Markttransparenz?", ["Die Marktteilnehmer haben einen vollständigen Überblick über Preise und Qualität.",
   "Die Marktstände sind aus Glas.", "Alle Preise sind geheim.", "Es gibt nur einen Anbieter."], 0,
   "Vergleichsportale im Internet erhöhen die Markttransparenz.")
tf("Auf einem Oligopolmarkt beobachten die wenigen Anbieter einander genau und reagieren auf Preisänderungen der anderen.", True,
   "Richtig. Senkt eine Tankstellenkette den Preis, ziehen die anderen oft schnell nach.")
calc("Ein Händler verkauft 30 Mützen zu je 12 €. Nach einer Preissenkung auf 10 € verkauft er 45 Mützen. Um wie viel Euro steigt sein Umsatz?", "90 €",
     "Vorher: 30 · 12 € = 360 €. Nachher: 45 · 10 € = 450 €. Differenz: 90 €.")
free("Erkläre mit eigenen Worten, wie sich auf einem freien Markt der Preis bildet.",
     "Anbieter wollen möglichst teuer verkaufen, Käufer möglichst billig kaufen. Ist der Preis zu hoch, bleibt Ware übrig und die Anbieter senken den Preis. "
     "Ist er zu niedrig, wird die Ware knapp und der Preis steigt. So pendelt er sich beim Gleichgewichtspreis ein, bei dem Angebot und Nachfrage gleich groß sind.",
     ["Reaktion auf Angebots- oder Nachfrageüberhang erklärt", "Gleichgewichtspreis genannt"])
free("Vergleiche Vor- und Nachteile eines Monopols aus Sicht der Verbraucher.",
     "Nachteile: Der Monopolist kann hohe Preise verlangen, die Auswahl ist gering und es gibt wenig Anreiz für bessere Qualität. "
     "Vorteile kann es bei Netzen geben, z. B. bei Wasserleitungen: Ein einziges Netz ist günstiger als mehrere parallele Leitungen.",
     ["mindestens ein Nachteil (Preis, Auswahl, Qualität)", "mindestens ein möglicher Vorteil oder Hinweis auf staatliche Kontrolle"])
mc("Was bezeichnet man als Gleichgewichtsmenge?", ["die Menge, die beim Gleichgewichtspreis verkauft und gekauft wird",
   "die größte Menge, die ein Händler im Lager hat", "die Menge, die niemand kaufen will", "die Hälfte des Angebots"], 0,
   "Im Gleichgewicht wird genau diese Menge umgesetzt. Kein Käufer und kein Verkäufer geht leer aus, der zu diesem Preis handeln will.")
tf("Steigen die Kosten für Mehl stark, bieten Bäcker zu jedem Preis weniger Brot an, und der Brotpreis steigt eher.", True,
   "Richtig. Höhere Kosten verringern das Angebot. Bei gleicher Nachfrage steigt der Preis.")

# ------------------------------------------------------------------ Berufswahl und Arbeitswelt
topic("beruf")
order("Bring die Schritte der Berufswahl in eine sinnvolle Reihenfolge.",
      ["eigene Stärken und Interessen erkunden", "Berufe und Ausbildungswege recherchieren", "in Praktika ausprobieren",
       "sich für einen Weg entscheiden und bewerben"],
      "Berufswahl ist ein Prozess: erst sich selbst kennen, dann informieren, ausprobieren und entscheiden.")
mc("Was ist die duale Berufsausbildung?", ["Ausbildung an zwei Lernorten: im Betrieb und in der Berufsschule",
   "ein Studium an zwei Universitäten", "zwei Berufe gleichzeitig ausüben", "eine Ausbildung nur im Ausland"], 0,
   "„Dual“ heißt zweifach: Praxis im Ausbildungsbetrieb und Theorie in der Berufsschule.")
mc("Wie lange dauert eine duale Ausbildung in Deutschland meistens?", ["2 bis 3,5 Jahre", "3 Monate", "10 Jahre", "1 Woche"], 0,
   "Die meisten Ausbildungen dauern 3 Jahre. Mit Abitur kann man oft verkürzen.")
tf("Auszubildende bekommen von ihrem Ausbildungsbetrieb eine Vergütung.", True,
   "Richtig. Es gibt eine Ausbildungsvergütung, für die seit 2020 eine gesetzliche Mindesthöhe gilt.")
mc("Was ist ein duales Studium?", ["Ein Studium an einer Hochschule, verbunden mit Praxisphasen in einem Unternehmen",
   "zwei Studienfächer ohne Praxis", "ein Studium nur am Wochenende", "eine Ausbildung ohne Berufsschule"], 0,
   "Duale Studiengänge verbinden Theorie an der Hochschule mit Praxis im Betrieb. Oft wird man dabei schon bezahlt.")
match("Ordne die Wege nach der Schule richtig zu.",
      [["Universität", "wissenschaftliches Studium, z. B. Medizin oder Jura"],
       ["Hochschule für angewandte Wissenschaften", "praxisnahes Studium, z. B. Ingenieurwesen"],
       ["duale Ausbildung", "Lernen im Betrieb und in der Berufsschule"],
       ["Freiwilligendienst", "ein Jahr gemeinnützig arbeiten, z. B. FSJ"]],
      "Mit dem Abitur stehen viele Wege offen. Nicht jeder muss studieren.")
short("Wofür steht die Abkürzung FSJ?", ["Freiwilliges Soziales Jahr", "freiwilliges soziales Jahr"],
      "Im FSJ arbeitet man z. B. in einem Krankenhaus, Kindergarten oder Sportverein und sammelt Erfahrungen.")
mc("Welche Einrichtung bietet in Deutschland kostenlose Berufsberatung für Jugendliche an?", ["die Bundesagentur für Arbeit",
   "das Bundeskartellamt", "das Finanzamt", "das Amtsgericht"], 0,
   "Berufsberaterinnen und Berufsberater der Arbeitsagentur kommen auch in die Schulen.")
multi("Welche Methoden helfen, die eigenen Stärken und Interessen herauszufinden?", ["Selbsteinschätzung mit Fragebögen",
   "Fremdeinschätzung durch Freunde, Eltern oder Lehrer", "Praktika", "Berufswahltests", "Würfeln"], [0, 1, 2, 3],
   "Am aussagekräftigsten ist eine Mischung aus Selbst- und Fremdbild sowie praktischen Erfahrungen.")
match("Ordne zu: Interesse oder Fähigkeit (Stärke)?",
      [["Ich beschäftige mich gerne mit Tieren.", "Interesse"], ["Ich kann gut mit Zahlen rechnen.", "Fähigkeit"]],
      "Interessen zeigen, was man gerne macht. Fähigkeiten zeigen, was man gut kann. Beides zusammen führt zum passenden Beruf.")
mc("Was ist ein Anforderungsprofil?", ["eine Beschreibung, welche Fähigkeiten und Voraussetzungen ein Beruf verlangt",
   "ein Foto für die Bewerbung", "ein Arbeitsvertrag", "eine Liste der Urlaubstage"], 0,
   "Vergleicht man das Anforderungsprofil mit dem eigenen Fähigkeitsprofil, sieht man, ob ein Beruf passt.")
multi("Was gehört zu vollständigen Bewerbungsunterlagen?", ["Anschreiben", "Lebenslauf", "Kopien der letzten Zeugnisse", "Kontoauszüge"],
      [0, 1, 2], "Kontoauszüge gehen den Arbeitgeber nichts an.")
tf("Im Lebenslauf stehen persönliche Daten, Schulbildung, Praktika und besondere Kenntnisse.", True,
   "Richtig. Der Lebenslauf gibt einen schnellen, übersichtlichen Überblick über deinen Werdegang.")
mc("Welcher Satz passt am besten in ein Bewerbungsanschreiben?", ["„Im Praktikum habe ich gemerkt, wie viel Freude mir die Arbeit mit Kindern macht.“",
   "„Ich will einfach irgendwas machen.“", "„Hey, was zahlt ihr so?“", "„Meine Mutter meint, ich soll mich bewerben.“"], 0,
   "Ein gutes Anschreiben zeigt Motivation und begründet, warum man zum Beruf passt.")
mc("Was ist das Hauptziel eines Schülerbetriebspraktikums?", ["einen Beruf und die Arbeitswelt praktisch kennenlernen",
   "möglichst viel Geld verdienen", "die Schule zu schwänzen", "den Chef zu ersetzen"], 0,
   "Im Praktikum prüft man, ob ein Beruf zu einem passt, und sammelt erste Erfahrungen.")
multi("Welche Pflichten hast du im Schülerpraktikum?", ["pünktlich erscheinen", "Anweisungen befolgen", "Sicherheitsregeln einhalten",
   "Betriebsgeheimnisse für dich behalten", "die Arbeitszeit selbst festlegen"], [0, 1, 2, 3],
   "Die Arbeitszeit legt der Betrieb im Rahmen des Jugendarbeitsschutzes fest.")
mc("Was musst du tun, wenn du im Praktikum krank wirst?", ["sofort Betrieb und Schule informieren", "einfach nicht hingehen",
   "erst nach einer Woche Bescheid sagen", "nur den Freunden schreiben"], 0,
   "Man meldet sich am ersten Tag vor Arbeitsbeginn ab, im Betrieb und in der Schule.")
short("Wie heißt das Gesetz, das Jugendliche unter 18 Jahren bei der Arbeit besonders schützt?",
      ["Jugendarbeitsschutzgesetz", "JArbSchG", "Jugendarbeitsschutzgesetz (JArbSchG)"],
      "Es regelt z. B. Arbeitszeiten, Pausen und verbietet gefährliche Arbeiten für Jugendliche.")
mc("Wie viele Stunden dürfen Jugendliche nach dem Jugendarbeitsschutzgesetz höchstens pro Tag arbeiten (Regelfall)?", ["8 Stunden",
   "10 Stunden", "12 Stunden", "6 Stunden"], 0, "Im Regelfall gilt: höchstens 8 Stunden am Tag und 40 Stunden in der Woche.")
calc("Ein Jugendlicher darf höchstens 40 Stunden pro Woche arbeiten und arbeitet an 5 Tagen. Wie viele Stunden sind das im Schnitt pro Tag?", "8",
     "40 : 5 = 8 Stunden pro Tag.")
mc("Wie lange müssen die Pausen für Jugendliche bei mehr als 6 Stunden Arbeit insgesamt mindestens sein?", ["60 Minuten",
   "15 Minuten", "30 Minuten", "keine Pause nötig"], 0,
   "Bei mehr als 4,5 bis 6 Stunden sind es 30 Minuten, bei mehr als 6 Stunden 60 Minuten Pause.")
tf("Jugendliche dürfen grundsätzlich nicht nachts zwischen 20 und 6 Uhr arbeiten.", True,
   "Richtig. Das Jugendarbeitsschutzgesetz verbietet grundsätzlich Nachtarbeit. Für einige Branchen gibt es Ausnahmen für über 16-Jährige.")
multi("Welche Entwicklungen verändern die moderne Arbeitswelt?", ["Digitalisierung", "künstliche Intelligenz", "Homeoffice und mobiles Arbeiten",
   "Fachkräftemangel", "Abschaffung aller Maschinen"], [0, 1, 2, 3],
   "Viele Berufe verändern sich, manche entstehen ganz neu, andere verschwinden.")
mc("Was bedeutet „lebenslanges Lernen“?", ["Man bildet sich auch nach Schule und Ausbildung immer weiter fort.",
   "Man geht ein Leben lang zur Schule.", "Man lernt nur bis 18.", "Man muss jedes Jahr ein Abitur machen."], 0,
   "Weil sich Technik und Berufe schnell wandeln, muss man sich immer wieder Neues aneignen.")
match("Ordne zu: Chance oder Risiko der modernen Arbeitswelt?",
      [["flexible Arbeitszeiten durch Homeoffice", "Chance"], ["ständige Erreichbarkeit nach Feierabend", "Risiko"]],
      "Flexibilität ist ein Vorteil. Wenn Arbeit und Freizeit verschwimmen, kann das aber belasten.")
mc("Was bedeutet Fachkräftemangel?", ["Unternehmen finden nicht genug qualifizierte Arbeitskräfte.", "Es gibt zu viele Fachkräfte.",
   "Fachgeschäfte schließen.", "Schulen haben zu viele Fächer."], 0,
   "Weil viele ältere Beschäftigte in Rente gehen und weniger junge nachkommen, fehlen in vielen Berufen Fachkräfte.")
tf("Wegen der demografischen Entwicklung werden in Deutschland in vielen Berufen dringend Fachkräfte gesucht.", True,
   "Richtig. Gute Chancen gibt es z. B. in Handwerk, Pflege, IT und Technik.")
mc("Was ist ein Gap Year?", ["eine Auszeit zwischen Schule und Ausbildung oder Studium, z. B. für Reisen oder einen Freiwilligendienst",
   "ein Jahr ohne Sommerferien", "das letzte Schuljahr", "ein Kredit für Studenten"], 0,
   "Ein Gap Year kann helfen, sich zu orientieren und Erfahrungen zu sammeln.")
mc("Welcher Schulabschluss berechtigt in der Regel zum Studium an allen Hochschulen?", ["die allgemeine Hochschulreife (Abitur)",
   "der Hauptschulabschluss", "der Führerschein", "das Zeugnis der 9. Klasse"], 0,
   "Mit dem Abitur erwirbt man die allgemeine Hochschulreife.")
tf("Auch mit einer abgeschlossenen Berufsausbildung und Berufserfahrung kann man in Deutschland unter bestimmten Voraussetzungen studieren.", True,
   "Richtig. Beruflich Qualifizierte, z. B. Meister, können auch ohne Abitur studieren.")
mc("Was ist ein Meister (z. B. Tischlermeisterin)?", ["ein höherer Abschluss im Handwerk nach Ausbildung und Fortbildung",
   "ein Sportpokal", "ein Schulabschluss der 10. Klasse", "ein Studium an der Universität"], 0,
   "Mit dem Meisterbrief darf man in vielen Handwerken einen eigenen Betrieb führen und Lehrlinge ausbilden.")
cloze("Arbeitnehmer erhalten für ihre Arbeit ___, Selbstständige erzielen ___.", [["Lohn", "Gehalt", "Lohn oder Gehalt"], ["Gewinn", "Einkommen", "Gewinne"]],
      "Selbstständige tragen das Risiko selbst. Ihr Einkommen ist der Gewinn ihres Unternehmens.")
match("Ordne zu: angestellt oder selbstständig?",
      [["Lea arbeitet als Krankenpflegerin in einem Krankenhaus.", "angestellt"],
       ["Ben hat seine eigene Fahrradwerkstatt eröffnet.", "selbstständig"]],
      "Angestellte arbeiten für einen Arbeitgeber. Selbstständige führen ein eigenes Unternehmen.")
multi("Welche Chancen hat die Selbstständigkeit?", ["eigene Ideen umsetzen", "freie Zeiteinteilung", "möglicherweise hohes Einkommen",
   "garantiert festes Einkommen"], [0, 1, 2], "Ein festes Einkommen ist bei Selbstständigen gerade nicht garantiert.")
multi("Welche Risiken hat die Selbstständigkeit?", ["unsicheres Einkommen", "hohe Arbeitsbelastung", "Verlust des eingesetzten Geldes",
   "ein Chef, der alles bestimmt"], [0, 1, 2], "Selbstständige haben keinen Chef, tragen aber selbst alle Risiken.")
mc("Was ist ein Arbeitsvertrag?", ["eine Vereinbarung, in der sich der Arbeitnehmer zur Arbeit und der Arbeitgeber zur Zahlung von Lohn verpflichtet",
   "ein Schulzeugnis", "ein Kaufvertrag über Werkzeug", "ein Mietvertrag"], 0,
   "Im Arbeitsvertrag stehen u. a. Tätigkeit, Arbeitszeit, Lohn und Urlaub.")
short("Wie nennt man die Interessenvertretung der Beschäftigten in einem Betrieb?", ["Betriebsrat", "der Betriebsrat"],
      "Der Betriebsrat wird von den Beschäftigten gewählt und vertritt ihre Interessen gegenüber dem Arbeitgeber.")
mc("Was sind Gewerkschaften?", ["Zusammenschlüsse von Arbeitnehmern, die für bessere Löhne und Arbeitsbedingungen eintreten",
   "Vereinigungen von Banken", "staatliche Behörden", "Sportvereine"], 0,
   "Gewerkschaften verhandeln mit den Arbeitgeberverbänden Tarifverträge aus.")
short("Wie heißt der Vertrag zwischen Gewerkschaften und Arbeitgebern über Löhne und Arbeitszeiten einer Branche?", ["Tarifvertrag", "der Tarifvertrag"],
      "Tarifverträge gelten für viele Beschäftigte einer Branche zugleich.")
tf("Für Schülerpraktika, die die Schule verpflichtend vorschreibt, besteht kein Anspruch auf den gesetzlichen Mindestlohn.", True,
   "Richtig. Pflichtpraktika im Rahmen der Schule sind vom Mindestlohn ausgenommen.")
mc("Welche Frage solltest du nach dem Praktikum für dich auswerten?", ["Passt der Beruf zu meinen Stärken und Interessen?",
   "Wie viele Kekse gab es in der Pause?", "Welche Farbe hatte das Firmenlogo?", "Wie heißt der Hund des Chefs?"], 0,
   "Die Auswertung soll helfen, die Berufswahl weiterzuentwickeln.")
order("Bring den Ablauf eines Praktikums in die richtige Reihenfolge.", ["Praktikumsplatz suchen und bewerben", "Praktikum vorbereiten (Ziele, Fragen)",
      "Praktikum durchführen und Tagesberichte schreiben", "Praktikum auswerten und präsentieren"],
      "Vorbereitung, Durchführung und Auswertung gehören zusammen.")
mc("Was gehört NICHT in den Lebenslauf einer Bewerbung?", ["die Höhe des Taschengeldes", "Schulbildung", "Praktika", "Sprachkenntnisse"], 0,
   "Das Taschengeld ist für den Arbeitgeber unwichtig und privat.")
tf("Ein Studium ist immer der bessere Weg als eine Berufsausbildung.", False,
   "Falsch. Welcher Weg besser ist, hängt von den eigenen Stärken, Interessen und Zielen ab. Beide Wege bieten gute Chancen.")
cloze("Die Schule, die Auszubildende neben dem Betrieb besuchen, heißt ___.", [["Berufsschule"]],
      "In der Berufsschule lernt man Theorie und allgemeine Fächer.")
free("Beschreibe zwei deiner Stärken und nenne einen Beruf, zu dem sie passen könnten. Begründe kurz.",
     "Ich kann gut erklären und bin geduldig. Das passt zum Beruf Erzieherin oder Lehrer, weil man dort Kindern viel erklären und Geduld haben muss.",
     ["zwei Stärken genannt", "passender Beruf mit Begründung"])
free("Erkläre, warum ein Betriebspraktikum für die Berufswahl hilfreich sein kann.",
     "Im Praktikum erlebt man den echten Arbeitsalltag. Man merkt, ob einem die Tätigkeiten Spaß machen und ob man die Anforderungen erfüllt. "
     "Außerdem kann man Kontakte knüpfen und erfährt etwas über Ausbildungswege.",
     ["Einblick in den Arbeitsalltag", "Überprüfung der eigenen Eignung oder Interessen"])
mc("Wo wird eine duale Ausbildung am Ende mit einer Prüfung abgeschlossen, z. B. im Handwerk?", ["vor der zuständigen Kammer, z. B. der Handwerkskammer",
   "beim Bundesverfassungsgericht", "beim Bürgermeister", "beim Kartellamt"], 0,
   "Die Abschlussprüfung (Gesellen- oder Facharbeiterprüfung) nehmen Kammern wie Handwerkskammer oder IHK ab.")
tf("Auch im Schülerpraktikum gelten für Jugendliche die Schutzregeln des Jugendarbeitsschutzgesetzes.", True,
   "Richtig. Arbeitszeit, Pausen und Verbote gefährlicher Arbeiten gelten auch hier.")

# ------------------------------------------------------------------ Rechtsordnung und Gerichte
topic("rechtsordnung")
mc("Warum braucht eine Gesellschaft Regeln und Gesetze?", ["damit Menschen friedlich zusammenleben und Konflikte geregelt gelöst werden",
   "damit niemand mehr frei ist", "damit Gerichte Geld verdienen", "damit es keine Konflikte mehr geben kann"], 0,
   "Ohne Regeln würde das Recht des Stärkeren gelten. Gesetze schützen gerade die Schwächeren.")
tf("Recht schränkt die Freiheit des Einzelnen ein, um die Freiheit und Sicherheit aller zu schützen.", True,
   "Richtig. Es gibt einen Konflikt zwischen Freiheits- und Schutzbedürfnissen. Das Recht schafft einen Ausgleich.")
match("Ordne jeder Funktion des Rechts ein Beispiel zu.",
      [["Ordnungsfunktion", "Im Straßenverkehr gilt Rechtsfahrgebot."], ["Friedensfunktion", "Streit wird vor Gericht statt mit Gewalt gelöst."],
       ["Schutzfunktion", "Kinder dürfen nicht arbeiten wie Erwachsene."], ["Freiheitsfunktion", "Jeder darf seine Meinung frei äußern."]],
      "Recht ordnet, sichert Frieden, schützt Schwächere und sichert Freiheiten.")
mc("Welche Funktion des Rechts zeigt das Verbot der Selbstjustiz?", ["Friedensfunktion", "Gestaltungsfunktion",
   "Werbefunktion", "Tauschfunktion"], 0, "Konflikte sollen nicht mit Gewalt, sondern durch staatliche Gerichte gelöst werden.")
match("Ordne zu: Recht, Sitte oder Moral?",
      [["Wer stiehlt, kann bestraft werden.", "Recht"], ["Man gibt zur Begrüßung die Hand.", "Sitte"],
       ["Mein Gewissen sagt mir, dass ich helfen sollte.", "Moral"]],
      "Nur Rechtsnormen kann der Staat mit Zwang durchsetzen. Sitte und Moral werden durch Gesellschaft und Gewissen gestützt.")
tf("Verstöße gegen Sitten (z. B. Unhöflichkeit) werden vom Staat bestraft.", False,
   "Falsch. Unhöfliches Verhalten kann gesellschaftlich missbilligt werden, ist aber meist nicht strafbar.")
short("Wie heißt die Verfassung der Bundesrepublik Deutschland?", ["Grundgesetz", "das Grundgesetz", "GG"],
      "Das Grundgesetz von 1949 steht über allen anderen Gesetzen.")
order("Ordne die Rechtsquellen nach ihrem Rang, die höchste zuerst.", ["Grundgesetz", "Bundesgesetz (z. B. BGB)", "Rechtsverordnung", "Satzung einer Gemeinde"],
      "Niederrangiges Recht darf höherrangigem nicht widersprechen.")
mc("Wofür steht die Abkürzung BGB?", ["Bürgerliches Gesetzbuch", "Bundesgerichtsbuch", "Bundesgesetzblatt", "Besonderes Grundbuch"], 0,
   "Das BGB regelt das Zusammenleben der Bürger untereinander, z. B. Verträge, Eigentum, Familie und Erbe.")
mc("Wofür steht die Abkürzung StGB?", ["Strafgesetzbuch", "Staatsgerichtsbuch", "Straßengesetzbuch", "Steuergesetzbuch"], 0,
   "Im StGB steht, welche Taten strafbar sind und welche Strafen drohen.")
match("Ordne die Rechtsgebiete ihren Beschreibungen zu.",
      [["Privatrecht (Zivilrecht)", "regelt Beziehungen zwischen gleichberechtigten Bürgern"],
       ["Öffentliches Recht", "regelt Beziehungen zwischen Staat und Bürger"],
       ["Strafrecht", "legt fest, welche Taten wie bestraft werden"]],
      "Das Strafrecht ist ein Teil des öffentlichen Rechts.")
mc("Welcher Fall gehört zum Privatrecht?", ["Mia kauft ein gebrauchtes Fahrrad von Ben.", "Die Stadt verlangt Müllgebühren.",
   "Ein Dieb wird angeklagt.", "Das Finanzamt verlangt Steuern."], 0,
   "Bei einem Kauf zwischen zwei Bürgern stehen beide gleichberechtigt nebeneinander: Privatrecht.")
mc("Welcher Fall gehört zum öffentlichen Recht?", ["Die Schule erteilt einen Verweis.", "Lea mietet eine Wohnung.",
   "Jonas verkauft sein Handy.", "Ein Erbe wird unter Geschwistern geteilt."], 0,
   "Die Schule handelt als Teil des Staates (hoheitlich). Hier gilt ein Über- und Unterordnungsverhältnis.")
tf("Im öffentlichen Recht stehen sich Staat und Bürger in einem Verhältnis der Über- und Unterordnung gegenüber.", True,
   "Richtig. Der Staat kann z. B. einseitig Bescheide erlassen. Im Privatrecht sind die Beteiligten gleichgeordnet.")
mc("Welches Gericht ist in Deutschland das höchste und wacht über die Einhaltung des Grundgesetzes?", ["das Bundesverfassungsgericht",
   "der Bundesgerichtshof", "das Amtsgericht", "das Landgericht"], 0, "Das Bundesverfassungsgericht hat seinen Sitz in Karlsruhe.")
mc("In welcher Stadt hat das Bundesarbeitsgericht seinen Sitz?", ["Erfurt", "Berlin", "Karlsruhe", "München"], 0,
   "Das Bundesarbeitsgericht sitzt seit 1999 in Erfurt, der Landeshauptstadt Thüringens.")
match("Ordne jedem Fall das zuständige Fachgericht zu.",
      [["Streit um eine Kündigung des Arbeitsplatzes", "Arbeitsgericht"], ["Klage gegen eine Baugenehmigung der Stadt", "Verwaltungsgericht"],
       ["Streit mit der Krankenkasse um eine Leistung", "Sozialgericht"], ["Streit mit dem Finanzamt über Steuern", "Finanzgericht"]],
      "Neben der ordentlichen Gerichtsbarkeit (Zivil- und Strafsachen) gibt es Fachgerichte.")
order("Ordne die Gerichte der ordentlichen Gerichtsbarkeit von unten nach oben.", ["Amtsgericht", "Landgericht", "Oberlandesgericht", "Bundesgerichtshof"],
      "Gegen Urteile kann man meist in die nächsthöhere Instanz gehen (Berufung, Revision).")
mc("Welches Gericht ist für kleinere Zivilstreitigkeiten und viele Strafsachen in erster Instanz zuständig?", ["Amtsgericht",
   "Bundesgerichtshof", "Bundesverfassungsgericht", "Oberlandesgericht"], 0,
   "Das Amtsgericht ist die unterste Stufe. Es gibt viele davon, fast in jeder Kreisstadt.")
short("Wie nennt man das Rechtsmittel, mit dem man ein Urteil von einem höheren Gericht überprüfen lässt? (z. B. B…)", ["Berufung", "Revision", "Beschwerde"],
      "Mit Berufung (Tatsachen und Recht) oder Revision (nur Recht) kann man ein Urteil anfechten.")
match("Ordne die Personen im Strafprozess ihren Aufgaben zu.",
      [["Staatsanwalt", "erhebt Anklage"], ["Verteidiger", "vertritt den Angeklagten"],
       ["Richter", "leitet die Verhandlung und spricht das Urteil"], ["Angeklagter", "dem eine Straftat vorgeworfen wird"]],
      "Im Strafprozess klagt der Staat, vertreten durch die Staatsanwaltschaft, den Beschuldigten an.")
match("Ordne die Beteiligten im Zivilprozess zu.",
      [["Kläger", "erhebt Klage und fordert etwas"], ["Beklagter", "gegen ihn richtet sich die Klage"]],
      "Im Zivilprozess streiten zwei Privatpersonen, der Staat ist nur als Gericht neutral beteiligt.")
tf("Im Strafprozess gilt: Ein Angeklagter gilt bis zur rechtskräftigen Verurteilung als unschuldig.", True,
   "Richtig. Das ist die Unschuldsvermutung, ein Grundsatz des Rechtsstaats.")
mc("Was bedeutet „Im Zweifel für den Angeklagten“?", ["Kann die Schuld nicht sicher bewiesen werden, wird freigesprochen.",
   "Im Zweifel wird immer verurteilt.", "Der Angeklagte entscheidet selbst.", "Der Richter würfelt."], 0,
   "Lateinisch: in dubio pro reo. Lieber einen Schuldigen freisprechen als einen Unschuldigen verurteilen.")
short("Wie heißen ehrenamtliche Richter aus dem Volk, die am Amts- oder Landgericht in Strafsachen mitentscheiden?", ["Schöffen", "Schöffe", "Schoeffen", "Schöffin", "Schöffinnen"],
      "Schöffen haben im Strafprozess das gleiche Stimmrecht wie Berufsrichter.")
mc("Was bedeutet „Rechtsstaat“?", ["Auch der Staat ist an Recht und Gesetz gebunden, und Bürger können sich vor unabhängigen Gerichten wehren.",
   "Der Staat steht über dem Gesetz.", "Nur Rechtsanwälte dürfen wählen.", "Es gibt keine Gerichte."], 0,
   "Im Rechtsstaat sind Richter unabhängig, und staatliches Handeln kann gerichtlich überprüft werden.")
tf("Richterinnen und Richter sind in Deutschland unabhängig und nur dem Gesetz unterworfen.", True,
   "Richtig. Das steht so in Artikel 97 des Grundgesetzes.")
mc("Wer darf in Deutschland Strafen verhängen?", ["nur staatliche Gerichte", "jeder Bürger", "der Klassensprecher", "der Geschädigte selbst"], 0,
   "Das Gewaltmonopol liegt beim Staat. Selbstjustiz ist verboten.")
short("Wie nennt man es, wenn jemand eigenmächtig „Strafen“ verhängt, statt die Gerichte entscheiden zu lassen?", ["Selbstjustiz"],
      "Selbstjustiz ist verboten. Sie würde zu Willkür und Gewalt führen.")
mc("Welche Aussage über Gesetze ist richtig?", ["Gesetze werden in Deutschland von Parlamenten (z. B. dem Bundestag) beschlossen.",
   "Gesetze werden von Gerichten erfunden.", "Gesetze gelten nur für Erwachsene.", "Gesetze kann jeder selbst ändern."], 0,
   "Gesetzgebung ist Aufgabe der Legislative, auf Bundesebene des Bundestags unter Mitwirkung des Bundesrats.")
multi("Welche Merkmale haben Rechtsnormen?", ["Sie gelten für alle.", "Sie sind schriftlich festgelegt.",
   "Sie können vom Staat durchgesetzt werden.", "Man darf sie ignorieren, wenn sie einem nicht gefallen."], [0, 1, 2],
   "Rechtsnormen sind allgemein verbindlich und notfalls mit staatlichem Zwang durchsetzbar.")
cloze("Das ___ regelt die Rechtsbeziehungen der Bürger untereinander, das ___ die Beziehungen zwischen Staat und Bürger.",
      [["Privatrecht", "Zivilrecht", "bürgerliche Recht"], ["öffentliche Recht", "oeffentliche Recht", "öffentliches Recht"]],
      "Diese Unterscheidung bestimmt auch, welches Gericht zuständig ist.")
mc("Lea hat ein Problem mit ihrem Vermieter. Wer kann sie rechtlich beraten?", ["eine Rechtsanwältin oder ein Mieterverein",
   "die Staatsanwaltschaft", "der Bundespräsident", "ein Schöffe"], 0,
   "Rechtsanwälte und Beratungsstellen helfen bei Rechtsfragen. Die Staatsanwaltschaft ermittelt bei Straftaten.")
tf("Vor dem Amtsgericht muss man sich in Zivilsachen in der Regel nicht von einem Anwalt vertreten lassen.", True,
   "Richtig. Am Amtsgericht besteht in Zivilsachen meist kein Anwaltszwang, ab dem Landgericht schon.")
mc("Welche Aufgabe hat die Polizei bei einer Straftat?", ["Sie ermittelt und sichert Beweise.", "Sie spricht das Urteil.",
   "Sie verteidigt den Täter.", "Sie beschließt Gesetze."], 0,
   "Polizei und Staatsanwaltschaft ermitteln. Das Urteil spricht allein das Gericht.")
match("Ordne die Begriffe aus dem Gerichtsverfahren zu.", [["Urteil", "Entscheidung des Gerichts am Ende des Verfahrens"],
                                  ["Anklage", "Antrag der Staatsanwaltschaft auf ein Strafverfahren"],
                                  ["Klage", "Antrag einer Privatperson an ein Zivilgericht"]],
      "Anklage gibt es im Strafprozess, Klage im Zivilprozess.")
tf("Das Strafrecht regelt Streitigkeiten zwischen zwei Nachbarn über einen überhängenden Ast.", False,
   "Falsch. Ein Nachbarschaftsstreit über einen Ast ist Privatrecht. Das Strafrecht betrifft Straftaten.")
mc("Was ist eine Hausordnung oder Schulordnung?", ["eine Sammlung von Regeln für das Zusammenleben in einem bestimmten Bereich",
   "ein Strafgesetz des Bundes", "ein Gerichtsurteil", "ein Kaufvertrag"], 0,
   "Auch Schulen, Vereine und Mietshäuser brauchen Regeln, damit das Zusammenleben funktioniert.")
mc("In welchem Artikel des Grundgesetzes steht „Die Würde des Menschen ist unantastbar.“?", ["Artikel 1", "Artikel 20", "Artikel 3", "Artikel 146"], 0,
   "Artikel 1 Absatz 1 GG ist der wichtigste Grundsatz der Verfassung.")
mc("Was besagt der Gleichheitsgrundsatz in Artikel 3 GG?", ["Alle Menschen sind vor dem Gesetz gleich.", "Alle verdienen gleich viel.",
   "Alle müssen den gleichen Beruf haben.", "Alle wohnen gleich groß."], 0,
   "Niemand darf z. B. wegen Geschlecht, Herkunft oder Glauben benachteiligt werden.")
short("Wie heißt die Behörde, die bei Straftaten ermittelt und Anklage erhebt?", ["Staatsanwaltschaft", "die Staatsanwaltschaft", "Staatsanwalt"],
      "Die Staatsanwaltschaft leitet das Ermittlungsverfahren und vertritt die Anklage vor Gericht.")
mc("Was bedeutet Gerechtigkeit als Ziel des Rechts?", ["Gleiche Fälle sollen gleich, ungleiche Fälle angemessen unterschiedlich behandelt werden.",
   "Jeder bekommt genau gleich viel Geld.", "Der Stärkere bekommt recht.", "Wer reich ist, gewinnt immer."], 0,
   "Gerechtigkeit ist ein Leitgedanke des Rechts, auch wenn nicht jeder ein Urteil als gerecht empfindet.")
calc("Ein Zivilverfahren beginnt am Amtsgericht, geht in Berufung zum Landgericht und in Revision zum Bundesgerichtshof. Durch wie viele Instanzen geht es?", "3",
     "Amtsgericht, Landgericht, Bundesgerichtshof: drei Instanzen.")
mc("Wo kann sich jeder Bürger hinwenden, wenn er sich durch den Staat in seinen Grundrechten verletzt sieht (nach Ausschöpfung des Rechtswegs)?",
   ["mit einer Verfassungsbeschwerde an das Bundesverfassungsgericht", "an das Bundeskartellamt", "an die Schülervertretung", "an das Finanzamt"], 0,
   "Die Verfassungsbeschwerde kann jeder einlegen. Vorher muss man in der Regel die anderen Gerichte durchlaufen haben.")
free("Stell dir vor, an eurer Schule gäbe es keine Schulordnung. Beschreibe zwei mögliche Probleme und erkläre, wozu Regeln dienen.",
     "Ohne Regeln würden manche in der Pause die Kleinen verdrängen, und es gäbe Streit, wer zuerst an die Tischtennisplatte darf. Auch könnte jeder kommen und gehen, wann er will. "
     "Regeln schaffen Ordnung, schützen die Schwächeren und helfen, Streit friedlich zu lösen.",
     ["zwei Probleme beschrieben", "Funktion von Regeln (Ordnung, Schutz, Frieden) erklärt"])
free("Erkläre den Unterschied zwischen einem Zivilprozess und einem Strafprozess an je einem Beispiel.",
     "Im Zivilprozess streiten zwei Privatleute, z. B. klagt Jonas gegen einen Händler, weil dieser ein kaputtes Handy nicht reparieren will. "
     "Im Strafprozess klagt der Staat durch die Staatsanwaltschaft eine Person an, z. B. wegen Diebstahls. Am Ende kann eine Strafe stehen.",
     ["Zivilprozess: Privatpersonen, Beispiel", "Strafprozess: Staatsanwaltschaft/Staat, Beispiel"])
tf("Das Bundesverfassungsgericht hat seinen Sitz in Karlsruhe.", True,
   "Richtig. Auch der Bundesgerichtshof sitzt in Karlsruhe.")
mc("Was bedeutet „Gewaltenteilung“?", ["Gesetzgebung, Regierung/Verwaltung und Rechtsprechung liegen in verschiedenen Händen.",
   "Gewalt wird unter allen Bürgern gerecht verteilt.", "Die Polizei teilt sich in zwei Gruppen.", "Gerichte machen auch die Gesetze."], 0,
   "Legislative, Exekutive und Judikative kontrollieren sich gegenseitig. So wird Machtmissbrauch verhindert.")
mc("Welche Staatsgewalt üben Gerichte aus?", ["Judikative (Rechtsprechung)", "Legislative (Gesetzgebung)", "Exekutive (Ausführung)", "Presse"], 0,
   "Gerichte sprechen Recht, sie gehören zur Judikative.")

# ------------------------------------------------------------------ Rechtliche Stellung Minderjähriger
topic("minderjaehrige")
mc("Ab wann ist ein Mensch rechtsfähig, also Träger von Rechten und Pflichten?", ["mit der Vollendung der Geburt", "mit 7 Jahren",
   "mit 14 Jahren", "mit 18 Jahren"], 0, "So steht es in § 1 BGB. Schon ein Baby kann z. B. Eigentümer sein oder erben.")
tf("Ein Neugeborenes kann Eigentümer eines Hauses sein, das es geerbt hat.", True,
   "Richtig. Es ist rechtsfähig. Verwalten müssen das Haus aber die Eltern als gesetzliche Vertreter.")
mc("Was bedeutet Geschäftsfähigkeit?", ["die Fähigkeit, selbst wirksam Rechtsgeschäfte wie Verträge abzuschließen",
   "die Fähigkeit, ein Geschäft zu eröffnen", "die Fähigkeit, für Schäden zu haften", "die Fähigkeit, bestraft zu werden"], 0,
   "Wer geschäftsfähig ist, kann z. B. Kaufverträge wirksam abschließen.")
match("Ordne die Altersstufen der Geschäftsfähigkeit zu.",
      [["unter 7 Jahre", "geschäftsunfähig"], ["7 bis 17 Jahre", "beschränkt geschäftsfähig"], ["ab 18 Jahre", "voll geschäftsfähig"]],
      "Das regeln die §§ 104 bis 106 BGB. Mit 18 Jahren ist man volljährig.")
mc("Ben ist 6 Jahre alt und kauft sich mit seinem eigenen Geld eine Tüte Gummibärchen. Ist der Kaufvertrag wirksam?",
   ["Nein, Ben ist geschäftsunfähig, seine Willenserklärung ist nichtig.", "Ja, weil er bar bezahlt hat.",
    "Ja, wenn die Gummibärchen günstig sind.", "Ja, weil Kinder immer alles kaufen dürfen."], 0,
   "Kinder unter 7 Jahren sind geschäftsunfähig. In der Praxis handeln sie oft als Bote der Eltern, die das Geld mitgegeben haben.")
mc("Was bedeutet „beschränkt geschäftsfähig“?", ["Verträge sind grundsätzlich nur mit Zustimmung der Eltern wirksam.",
   "Man darf gar keine Verträge schließen.", "Man darf alles kaufen, aber nichts verkaufen.", "Man darf nur Verträge über 100 € schließen."], 0,
   "Beschränkt Geschäftsfähige (7–17 Jahre) brauchen in der Regel die Zustimmung der gesetzlichen Vertreter.")
match("Ordne die Begriffe der Zustimmung zu.",
      [["Einwilligung", "vorherige Zustimmung der Eltern"], ["Genehmigung", "nachträgliche Zustimmung der Eltern"]],
      "Beide sind Formen der Zustimmung. Wichtig ist, ob sie vor oder nach dem Vertragsschluss erteilt wird.")
cloze("Ein Vertrag einer 14-Jährigen ohne Einwilligung der Eltern ist zunächst ___ unwirksam. Genehmigen die Eltern, wird er ___.",
      [["schwebend"], ["wirksam", "gültig"]],
      "Bis die Eltern entscheiden, „schwebt“ der Vertrag. Verweigern sie die Genehmigung, ist er endgültig unwirksam.")
mc("Lea (13) kauft ohne Wissen der Eltern einen Kopfhörer für 120 € von ihrem Ersparten, das ihr die Eltern nicht zur freien Verfügung gegeben haben. Die Eltern sind dagegen. Was gilt?",
   ["Der Vertrag ist unwirksam, Kopfhörer und Geld werden zurückgegeben.", "Der Vertrag ist wirksam, weil Lea schon 13 ist.",
    "Lea muss trotzdem bezahlen.", "Der Händler darf das Geld behalten und die Kopfhörer zurückfordern."], 0,
   "Ohne Einwilligung und ohne Genehmigung der Eltern bleibt der Vertrag unwirksam. Beide Seiten geben zurück, was sie bekommen haben.")
short("Wie wird § 110 BGB umgangssprachlich genannt?", ["Taschengeldparagraf", "Taschengeldparagraph", "Taschengeld-Paragraf", "Taschengeld-Paragraph"],
      "§ 110 BGB erlaubt Minderjährigen, Verträge mit Mitteln zu erfüllen, die ihnen zur freien Verfügung überlassen wurden.")
mc("Was besagt der Taschengeldparagraf (§ 110 BGB)?", ["Ein Vertrag ist wirksam, wenn ein Minderjähriger ihn mit Mitteln voll bezahlt, die ihm dafür oder zur freien Verfügung überlassen wurden.",
   "Jugendliche dürfen mit Taschengeld auch Ratenverträge abschließen.", "Taschengeld muss mindestens 50 € betragen.",
   "Eltern müssen Taschengeld zahlen."], 0,
   "Entscheidend ist, dass der Kauf sofort vollständig mit dem Taschengeld bezahlt wird.")
tf("Nach dem Taschengeldparagrafen darf eine 15-Jährige ein Handy auf Raten kaufen, wenn sie die Raten vom Taschengeld zahlen will.", False,
   "Falsch. Der Vertrag muss mit den Mitteln vollständig „bewirkt“, also bezahlt sein. Ratenkäufe fallen nicht unter § 110 BGB.")
mc("Jonas (12) kauft sich von seinem Taschengeld ein Buch für 9 € und bezahlt sofort. Ist der Vertrag wirksam?", ["Ja, nach dem Taschengeldparagrafen.",
   "Nein, er ist geschäftsunfähig.", "Nein, Bücher dürfen erst Erwachsene kaufen.", "Nur, wenn die Lehrerin zustimmt."], 0,
   "Jonas ist beschränkt geschäftsfähig, bezahlt aber sofort vollständig mit Geld zur freien Verfügung.")
tf("Der Taschengeldparagraf gilt nicht, wenn die Eltern einen bestimmten Kauf ausdrücklich verboten haben.", True,
   "Richtig. Das Geld ist dann für diesen Zweck nicht überlassen. Wer z. B. Süßigkeiten verbietet, kann den Kauf verhindern.")
mc("Welcher Vertrag ist für einen 10-Jährigen auch ohne Zustimmung der Eltern wirksam, weil er ihm lediglich einen rechtlichen Vorteil bringt?",
   ["Er bekommt von der Oma ein Fahrrad geschenkt.", "Er kauft ein Fahrrad auf Raten.", "Er schließt einen Handyvertrag ab.",
    "Er verkauft sein Fahrrad."], 0,
   "Ein Geschenk ohne Pflichten bringt nur Vorteile. Solche Geschäfte dürfen beschränkt Geschäftsfähige allein abschließen (§ 107 BGB).")
mc("Ab welchem Alter ist man in Deutschland volljährig?", ["18 Jahre", "16 Jahre", "21 Jahre", "14 Jahre"], 0,
   "Mit 18 Jahren tritt die Volljährigkeit ein (§ 2 BGB). Dann ist man voll geschäftsfähig.")
mc("Was bedeutet Deliktsfähigkeit?", ["die Fähigkeit, für einen Schaden, den man anderen zufügt, zivilrechtlich verantwortlich zu sein (Schadensersatz)",
   "die Fähigkeit, Verträge zu schließen", "die Fähigkeit, bestraft zu werden", "die Fähigkeit, Delikatessen zu kaufen"], 0,
   "Wer deliktsfähig ist, muss Schäden ersetzen, die er schuldhaft verursacht hat.")
match("Ordne die Altersstufen der Deliktsfähigkeit zu.",
      [["unter 7 Jahre", "nicht deliktsfähig"], ["7 bis 17 Jahre", "beschränkt deliktsfähig (abhängig von der Einsichtsfähigkeit)"],
       ["ab 18 Jahre", "voll deliktsfähig"]],
      "Das regelt § 828 BGB. Bei 7- bis 17-Jährigen kommt es darauf an, ob sie die Verantwortung einsehen konnten.")
tf("Kinder zwischen 7 und 10 Jahren haften für Schäden bei einem Unfall mit einem Auto im Straßenverkehr in der Regel nicht, außer sie handeln vorsätzlich.", True,
   "Richtig. Der Gesetzgeber geht davon aus, dass Kinder in diesem Alter die Gefahren des Straßenverkehrs noch nicht richtig einschätzen.")
mc("Mia (15) schießt beim Fußballspielen im Hof absichtlich gegen ein Fenster, das zerbricht. Was gilt?",
   ["Sie ist beschränkt deliktsfähig und kann zum Schadensersatz verpflichtet sein, weil sie die Folgen einsehen konnte.",
    "Sie muss nichts zahlen, weil sie unter 18 ist.", "Nur ihre Lehrerin muss zahlen.", "Das Fenster muss der Vermieter selbst bezahlen."], 0,
   "Eine 15-Jährige kann einsehen, dass ein Schuss gegen ein Fenster Schaden anrichtet. Sie ist verantwortlich.")
tf("Eltern haften immer und automatisch für alle Schäden, die ihre Kinder verursachen.", False,
   "Falsch. Eltern haften nur, wenn sie ihre Aufsichtspflicht verletzt haben. „Eltern haften für ihre Kinder“-Schilder sind so nicht richtig.")
short("Wie heißt die Pflicht von Eltern, auf ihre Kinder aufzupassen, damit sie sich und anderen keinen Schaden zufügen?", ["Aufsichtspflicht", "die Aufsichtspflicht"],
      "Wie streng die Aufsicht sein muss, hängt vom Alter und der Reife des Kindes ab.")
mc("Ab welchem Alter ist man in Deutschland strafmündig?", ["14 Jahre", "7 Jahre", "12 Jahre", "18 Jahre"], 0,
   "Nach § 19 StGB ist schuldunfähig, wer bei der Tat noch nicht 14 Jahre alt ist.")
match("Ordne den Altersgruppen das Strafrecht zu.",
      [["unter 14 Jahre (Kinder)", "nicht strafmündig"], ["14 bis 17 Jahre (Jugendliche)", "Jugendstrafrecht"],
       ["18 bis 20 Jahre (Heranwachsende)", "Jugend- oder Erwachsenenstrafrecht, je nach Reife"], ["ab 21 Jahre", "Erwachsenenstrafrecht"]],
      "Das Jugendgerichtsgesetz (JGG) regelt die Strafen für Jugendliche und oft auch für Heranwachsende.")
short("Wie heißt das Gesetz, das das Jugendstrafrecht regelt? (Abkürzung reicht)", ["Jugendgerichtsgesetz", "JGG"],
      "Das Jugendgerichtsgesetz stellt den Erziehungsgedanken in den Vordergrund.")
mc("Welcher Gedanke steht im Jugendstrafrecht im Vordergrund?", ["Erziehung: Der Jugendliche soll künftig keine Straftaten mehr begehen.",
   "Vergeltung: möglichst harte Strafen", "Abschreckung durch lange Haft für alle", "Geldstrafen für die Eltern"], 0,
   "Jugendliche sollen lernen und sich bessern. Deshalb gibt es besondere Maßnahmen statt nur Strafe.")
match("Ordne die Maßnahmen des Jugendstrafrechts zu.",
      [["Erziehungsmaßregel", "Weisung, an einem Anti-Gewalt-Training teilzunehmen"],
       ["Zuchtmittel", "Jugendarrest am Wochenende oder Sozialstunden als Auflage"],
       ["Jugendstrafe", "Freiheitsentzug in einer Jugendstrafanstalt"]],
      "Die Maßnahmen werden immer strenger. Die Jugendstrafe ist das letzte Mittel.")
tf("Ein 12-Jähriger, der im Laden etwas stiehlt, kann nicht strafrechtlich verurteilt werden.", True,
   "Richtig. Er ist noch nicht strafmündig. Trotzdem kann er zivilrechtlich Schadensersatz schulden, und das Jugendamt kann sich einschalten.")
mc("Welche Folge kann ein Ladendiebstahl eines 12-Jährigen trotzdem haben?", ["Er kann zivilrechtlich zum Schadensersatz verpflichtet sein.",
   "Er kommt ins Gefängnis.", "Er bekommt eine Jugendstrafe.", "Er verliert sein Wahlrecht."], 0,
   "Strafmündigkeit und Deliktsfähigkeit sind verschiedene Dinge. Mit 12 ist er beschränkt deliktsfähig.")
order("Ordne die rechtlichen Altersgrenzen der Reihe nach, beginnend mit der frühesten.",
      ["Rechtsfähigkeit (Geburt)", "beschränkte Geschäftsfähigkeit (7 Jahre)", "Strafmündigkeit (14 Jahre)", "Volljährigkeit (18 Jahre)"],
      "Mit zunehmendem Alter bekommt man mehr Rechte, aber auch mehr Verantwortung.")
mc("Ab welchem Alter muss man in Deutschland einen Personalausweis besitzen?", ["16 Jahre", "14 Jahre", "12 Jahre", "21 Jahre"], 0,
   "Ab 16 Jahren besteht Ausweispflicht. Man braucht einen Personalausweis oder Reisepass.")
mc("Ab welchem Alter dürfen Jugendliche in der Öffentlichkeit Bier oder Wein trinken (ohne Eltern)?", ["16 Jahre", "14 Jahre", "12 Jahre", "21 Jahre"], 0,
   "Das Jugendschutzgesetz erlaubt Bier, Wein und Sekt ab 16. Spirituosen wie Schnaps erst ab 18.")
tf("Nach dem Jugendschutzgesetz dürfen Jugendliche unter 18 Jahren keine Tabakwaren kaufen.", True,
   "Richtig. Rauchen in der Öffentlichkeit und der Kauf von Tabak und E-Zigaretten sind erst ab 18 erlaubt.")
mc("Welche Ausnahme der beschränkten Geschäftsfähigkeit gibt es neben dem Taschengeldparagrafen, z. B. für einen Azubi?",
   ["Wer mit Erlaubnis der Eltern ein Arbeitsverhältnis eingeht, darf die dazugehörigen Geschäfte allein abschließen.",
    "Azubis sind immer voll geschäftsfähig.", "Mit 16 darf man alles kaufen.", "Mit einem Schülerausweis gilt man als volljährig."], 0,
   "§ 113 BGB: Ermächtigen die Eltern zu einem Arbeitsverhältnis, ist der Minderjährige für die damit verbundenen Geschäfte (z. B. Gehaltskonto) geschäftsfähig.")
cloze("Wer unter 7 Jahre alt ist, ist ___. Wer 7 bis 17 Jahre alt ist, ist ___ geschäftsfähig.",
      [["geschäftsunfähig", "geschaeftsunfaehig"], ["beschränkt", "beschraenkt"]],
      "Bis zum 18. Geburtstag schützt das Recht Minderjährige vor unüberlegten Verträgen.")
mc("Warum schützt das Gesetz Minderjährige bei Verträgen besonders?", ["Weil sie die Folgen von Verträgen oft noch nicht überblicken können.",
   "Weil sie kein Geld haben dürfen.", "Weil Händler sie nicht mögen.", "Weil Verträge für Kinder verboten sind."], 0,
   "Der Minderjährigenschutz soll verhindern, dass Kinder und Jugendliche sich finanziell übernehmen.")
mc("Lea (16) schließt ohne Zustimmung ihrer Eltern einen Handyvertrag mit 24 Monaten Laufzeit ab. Was gilt?",
   ["Der Vertrag ist schwebend unwirksam, bis die Eltern zustimmen oder ablehnen.", "Der Vertrag ist wirksam, weil Lea 16 ist.",
    "Der Vertrag ist nach dem Taschengeldparagrafen wirksam.", "Der Vertrag ist für immer gültig."], 0,
   "Ein Laufzeitvertrag mit monatlichen Zahlungen wird nicht sofort vollständig bezahlt, deshalb gilt der Taschengeldparagraf nicht.")
tf("Ein Händler kann die Eltern auffordern, sich zur Genehmigung eines Vertrags zu äußern. Schweigen sie zwei Wochen lang, gilt die Genehmigung als verweigert.", True,
   "Richtig. So regelt es § 108 Abs. 2 BGB. Der Händler soll nicht ewig im Ungewissen bleiben.")
multi("Welche Geschäfte darf eine 13-Jährige ohne Zustimmung der Eltern wirksam abschließen?", ["ein Geschenk ohne Gegenleistung annehmen",
   "ein Comicheft von ihrem Taschengeld sofort bar bezahlen", "einen Abo-Vertrag für ein Streamingportal abschließen",
   "einen Ratenkauf für eine Spielekonsole"], [0, 1],
   "Abos und Ratenkäufe sind keine sofort vollständig bezahlten Geschäfte, also brauchen sie die Zustimmung der Eltern.")
mc("Welcher Begriff passt? Ein 17-Jähriger beschädigt absichtlich ein Auto und muss den Schaden bezahlen.", ["Deliktsfähigkeit",
   "Geschäftsfähigkeit", "Rechtsfähigkeit", "Volljährigkeit"], 0,
   "Es geht um die Verantwortung für einen Schaden, also um Deliktsfähigkeit (Schadensersatz).")
mc("Welcher Begriff passt? Ein 15-Jähriger wird wegen Diebstahls vor dem Jugendgericht angeklagt.", ["Strafmündigkeit",
   "Geschäftsfähigkeit", "Rechtsfähigkeit", "Ehefähigkeit"], 0,
   "Er ist mindestens 14 Jahre alt und damit strafmündig.")
calc("Tom ist 11 Jahre alt. In wie vielen Jahren wird er strafmündig?", "3", "Mit 14 Jahren ist man strafmündig. 14 − 11 = 3 Jahre.")
calc("Mia bekommt 25 € Taschengeld im Monat. Wie viel Taschengeld bekommt sie in einem halben Jahr?", "150 €", "25 € · 6 = 150 €.")
free("Jonas (14) kauft sich ohne Wissen seiner Eltern von seinem Taschengeld ein Videospiel für 30 € und bezahlt bar. Die Eltern wollen das Geld zurück. Beurteile den Fall.",
     "Jonas ist mit 14 beschränkt geschäftsfähig. Er hat das Spiel aber sofort vollständig mit seinem Taschengeld bezahlt. Nach dem Taschengeldparagrafen (§ 110 BGB) ist der Vertrag wirksam, "
     "solange die Eltern solche Spiele nicht ausdrücklich verboten haben oder das Spiel für sein Alter nicht freigegeben ist. Dann bekommen die Eltern das Geld nicht zurück.",
     ["beschränkte Geschäftsfähigkeit erkannt", "Taschengeldparagraf mit vollständiger Zahlung angewendet"])
free("Erkläre den Unterschied zwischen Deliktsfähigkeit und Strafmündigkeit an einem Beispiel.",
     "Deliktsfähigkeit heißt, dass man für einen verursachten Schaden zahlen muss (Zivilrecht). Strafmündigkeit heißt, dass man vom Staat bestraft werden kann (Strafrecht). "
     "Wenn ein 12-Jähriger absichtlich eine Scheibe einwirft, kann er Schadensersatz schulden, aber nicht bestraft werden, weil er unter 14 ist.",
     ["Deliktsfähigkeit = Schadensersatz/Zivilrecht", "Strafmündigkeit = Strafe/ab 14"])
short("Wer ist bei einem Kind normalerweise der gesetzliche Vertreter?", ["die Eltern", "Eltern", "beide Eltern", "die Erziehungsberechtigten", "Erziehungsberechtigte", "Sorgeberechtigte"],
      "Die Eltern vertreten ihr Kind rechtlich, solange es minderjährig ist. Sonst kann es z. B. ein Vormund sein.")
tf("Bei einem Ehepaar mit gemeinsamem Sorgerecht müssen grundsätzlich beide Eltern einem wichtigen Vertrag ihres Kindes zustimmen.", True,
   "Richtig. Bei alltäglichen Dingen geht man aber davon aus, dass ein Elternteil auch für den anderen handelt.")
mc("Ben (8) zerkratzt aus Langeweile absichtlich das Auto des Nachbarn. Wovon hängt ab, ob er Schadensersatz leisten muss?",
   ["davon, ob er einsehen konnte, dass er Unrecht tut und dafür einstehen muss", "nur von der Farbe des Autos",
    "davon, ob er schon strafmündig ist", "Kinder müssen nie etwas ersetzen"], 0,
   "Mit 8 ist Ben beschränkt deliktsfähig. Es kommt auf seine Einsichtsfähigkeit an (§ 828 Abs. 3 BGB).")
mc("Was ist eine Jugendstrafe nach dem JGG?", ["Freiheitsentzug in einer Jugendstrafanstalt, nur bei schweren Taten oder schädlichen Neigungen",
   "eine Geldstrafe für die Eltern", "eine Verwarnung durch die Lehrerin", "Stubenarrest zu Hause"], 0,
   "Die Jugendstrafe ist das schärfste Mittel und dauert mindestens sechs Monate.")

# ------------------------------------------------------------------ Kaufvertrag und Verbraucherschutz
topic("kaufvertrag")
mc("Was ist eine Willenserklärung?", ["die Äußerung eines Willens, mit der man eine rechtliche Folge herbeiführen will",
   "ein Wunschzettel an den Weihnachtsmann", "ein Gerichtsurteil", "eine Steuererklärung"], 0,
   "Wer sagt „Ich kaufe das Fahrrad für 100 €“, gibt eine Willenserklärung ab.")
cloze("Ein Vertrag kommt durch zwei übereinstimmende Willenserklärungen zustande: ___ und ___.",
      [["Antrag", "Angebot"], ["Annahme"]],
      "Der eine macht einen Antrag (Angebot), der andere nimmt ihn an. Dann ist der Vertrag geschlossen.")
match("Ordne zu: Wie wird die Willenserklärung abgegeben?",
      [["Mia sagt im Laden: „Ich nehme die Jacke.“", "mündlich"], ["Jonas unterschreibt einen Mietvertrag.", "schriftlich"],
       ["Lea legt Ware aufs Kassenband und bezahlt wortlos.", "durch schlüssiges Handeln"]],
      "Willenserklärungen können ausdrücklich oder durch schlüssiges (konkludentes) Handeln abgegeben werden.")
tf("Schweigen gilt im Rechtsverkehr grundsätzlich nicht als Zustimmung.", True,
   "Richtig. Wer z. B. unbestellt Ware zugeschickt bekommt, muss nicht reagieren und nichts bezahlen.")
mc("Was ist die Ware im Schaufenster mit Preisschild rechtlich?", ["eine Aufforderung an Kunden, ein Angebot abzugeben",
   "ein verbindlicher Antrag des Händlers", "bereits ein Kaufvertrag", "ein Geschenk"], 0,
   "Der Händler will sich noch nicht binden. Erst der Kunde macht an der Kasse den Antrag, den der Händler annimmt.")
match("Ordne die Rechtsgeschäfte zu.",
      [["einseitiges Rechtsgeschäft", "Kündigung eines Handyvertrags"], ["zweiseitiges Rechtsgeschäft", "Kaufvertrag"]],
      "Einseitige Rechtsgeschäfte brauchen nur eine Willenserklärung, Verträge mindestens zwei.")
mc("Welches ist ein einseitiges Rechtsgeschäft?", ["ein Testament", "ein Kaufvertrag", "ein Mietvertrag", "ein Arbeitsvertrag"], 0,
   "Ein Testament wird von einer Person allein errichtet. Verträge brauchen immer mindestens zwei Personen.")
mc("Was ist der Unterschied zwischen Besitz und Eigentum?", ["Besitz ist die tatsächliche Herrschaft über eine Sache, Eigentum die rechtliche.",
   "Beides ist dasselbe.", "Eigentum hat nur der, der die Sache gerade in der Hand hält.", "Besitz gibt es nur bei Häusern."], 0,
   "Wer ein Buch aus der Bibliothek ausleiht, ist Besitzer. Eigentümer bleibt die Bibliothek.")
match("Wer ist Besitzer, wer Eigentümer?",
      [["Bibliothek, die Lea ein Buch ausleiht", "Eigentümer"], ["Lea, die das ausgeliehene Buch liest", "Besitzer"]],
      "Der Eigentümer darf grundsätzlich mit der Sache nach Belieben verfahren. Der Besitzer hat sie nur tatsächlich bei sich.")
tf("Ein Dieb wird durch den Diebstahl Besitzer, aber nicht Eigentümer der gestohlenen Sache.", True,
   "Richtig. Er hat die Sache, aber kein Recht daran. Der Bestohlene bleibt Eigentümer.")
tf("Wer eine Wohnung mietet, wird Eigentümer der Wohnung.", False,
   "Falsch. Der Mieter ist Besitzer, der Vermieter bleibt Eigentümer.")
match("Ordne jedem Vertrag seinen Gegenstand zu.",
      [["Kaufvertrag", "Eigentum an einer Sache gegen Geld"], ["Mietvertrag", "Gebrauch einer Sache gegen Entgelt"],
       ["Leihvertrag", "kostenloser Gebrauch einer Sache"], ["Schenkungsvertrag", "Übertragung ohne Gegenleistung"]],
      "Miete kostet etwas, Leihe ist kostenlos. Beim Kauf geht das Eigentum über.")
match("Ordne zu: Werkvertrag oder Dienstvertrag?",
      [["Eine Werkstatt soll das kaputte Fahrrad reparieren.", "Werkvertrag"], ["Eine Nachhilfelehrerin gibt zehn Stunden Mathe-Unterricht.", "Dienstvertrag"]],
      "Beim Werkvertrag wird ein Erfolg geschuldet (das Rad fährt wieder), beim Dienstvertrag nur die Tätigkeit.")
mc("Ben leiht sich von Mia kostenlos ihr Fahrrad für das Wochenende. Welcher Vertrag liegt vor?", ["Leihvertrag", "Mietvertrag",
   "Kaufvertrag", "Darlehensvertrag"], 0, "Kostenlos zum Gebrauch überlassen: Leihe. Gegen Geld wäre es Miete.")
mc("Jonas leiht sich von seiner Schwester 20 € und gibt später einen anderen 20-€-Schein zurück. Welcher Vertrag ist das?", ["Darlehensvertrag",
   "Leihvertrag", "Schenkungsvertrag", "Werkvertrag"], 0,
   "Beim Darlehen gibt man nicht dieselbe Sache zurück, sondern Sachen gleicher Art und Menge (z. B. Geld).")
short("In welchem Paragrafen des BGB sind die Pflichten aus dem Kaufvertrag geregelt? (Nur die Zahl)", ["433", "§ 433", "§433", "Paragraf 433"],
      "§ 433 BGB nennt die Hauptpflichten von Verkäufer und Käufer.")
match("Ordne die Pflichten aus dem Kaufvertrag (§ 433 BGB) zu.",
      [["Pflicht des Verkäufers", "die Sache frei von Mängeln übergeben und das Eigentum verschaffen"],
       ["Pflicht des Käufers", "den Kaufpreis zahlen und die Sache abnehmen"]],
      "Die Pflichten des einen sind die Rechte des anderen.")
multi("Welche Pflichten hat der Käufer nach § 433 BGB?", ["den vereinbarten Kaufpreis zahlen", "die gekaufte Sache abnehmen",
   "die Sache frei von Mängeln übergeben", "das Eigentum verschaffen"], [0, 1],
   "Übergabe und Eigentumsverschaffung sind Pflichten des Verkäufers.")
order("Bring den Ablauf eines Kaufs im Geschäft in die richtige Reihenfolge.",
      ["Kunde legt die Ware aufs Band (Antrag)", "Kassiererin scannt und nennt den Preis (Annahme)", "Kunde bezahlt", "Kunde nimmt die Ware mit (Übergabe)"],
      "Erst entsteht der Vertrag, dann wird er erfüllt: Zahlung und Übergabe.")
match("Ordne die Pflichtverletzungen beim Kaufvertrag zu.",
      [["Der Verkäufer liefert trotz fester Zusage nicht rechtzeitig.", "Lieferverzug"],
       ["Der Käufer zahlt die Rechnung nicht rechtzeitig.", "Zahlungsverzug"],
       ["Die gelieferte Ware ist beschädigt.", "mangelhafte Lieferung (Sachmangel)"],
       ["Der Käufer nimmt bestellte Möbel nicht an.", "Annahmeverzug"]],
      "Beide Seiten können ihre Pflichten verletzen.")
mc("Welcher Fall ist ein Sachmangel?", ["Der neue Rucksack hat einen kaputten Reißverschluss.", "Mia gefällt die Farbe nach dem Kauf nicht mehr.",
   "Ben hat online einen günstigeren Preis gefunden.", "Die Jacke passt nach einem Jahr Wachstum nicht mehr."], 0,
   "Ein Sachmangel liegt vor, wenn die Ware schon bei Übergabe nicht so ist, wie sie sein soll.")
multi("Welche Fälle sind Sachmängel?", ["Ware ist bei Übergabe beschädigt", "falsche Ware wird geliefert", "zu geringe Menge wird geliefert",
   "fehlerhafte Montageanleitung, sodass der Schrank falsch aufgebaut wird", "der Käufer hat es sich anders überlegt"], [0, 1, 2, 3],
   "Auch Falschlieferung, Mindermenge und Montagefehler gelten als Sachmängel.")
mc("Was kann der Käufer bei einem Sachmangel zuerst verlangen?", ["Nacherfüllung: Reparatur oder Lieferung einer neuen Sache",
   "sofort das Doppelte des Preises", "nichts, gekauft ist gekauft", "einen Gutschein über 5 €"], 0,
   "Vorrang hat die Nacherfüllung. Der Käufer darf wählen zwischen Reparatur (Nachbesserung) und Ersatzlieferung.")
match("Ordne die Rechte des Käufers bei Mängeln zu.",
      [["Nacherfüllung", "Reparatur oder neue, mangelfreie Ware"], ["Rücktritt", "Ware zurück, Geld zurück"],
       ["Minderung", "Kaufpreis wird herabgesetzt"], ["Schadensersatz", "Ausgleich eines zusätzlich entstandenen Schadens"]],
      "Rücktritt und Minderung kommen in der Regel erst infrage, wenn die Nacherfüllung fehlgeschlagen ist.")
tf("Bei einem geringfügigen Mangel kann der Käufer nicht vom Vertrag zurücktreten, aber den Preis mindern.", True,
   "Richtig. Bei unerheblichen Mängeln ist ein Rücktritt ausgeschlossen, eine Minderung aber möglich.")
mc("Wie lange beträgt die gesetzliche Gewährleistungsfrist bei neuen Waren im Regelfall?", ["2 Jahre", "6 Monate", "14 Tage", "10 Jahre"], 0,
   "Ab Übergabe hat der Käufer zwei Jahre lang Mängelrechte. Bei gebrauchten Waren kann ein Händler gegenüber Verbrauchern auf ein Jahr verkürzen.")
mc("Was ist der Unterschied zwischen Gewährleistung und Garantie?", ["Gewährleistung ist gesetzlich vorgeschrieben, eine Garantie ist eine freiwillige Zusage des Herstellers oder Händlers.",
   "Beides ist gesetzlich vorgeschrieben.", "Garantie gilt immer 10 Jahre.", "Gewährleistung gibt es nur bei Lebensmitteln."], 0,
   "Die Garantie kommt zusätzlich hinzu. Die Gewährleistung des Verkäufers gilt immer.")
tf("Bei einem Kauf im Laden hat man ein gesetzliches Recht, mangelfreie Ware umzutauschen, wenn sie einem nicht mehr gefällt.", False,
   "Falsch. Ein Umtausch mangelfreier Ware im Laden ist nur eine freiwillige Kulanz des Händlers.")
mc("Wie lange hat man beim Online-Kauf in der Regel ein Widerrufsrecht?", ["14 Tage", "3 Tage", "2 Jahre", "gar nicht"], 0,
   "Bei Fernabsatzverträgen (Internet, Telefon) kann man meist innerhalb von 14 Tagen ohne Angabe von Gründen widerrufen.")
mc("Warum gibt es beim Online-Kauf ein Widerrufsrecht, im Laden aber nicht?", ["Online kann man die Ware vor dem Kauf nicht anfassen und prüfen.",
   "Online-Händler sind unzuverlässiger.", "Weil online alles teurer ist.", "Weil es im Laden keine Verträge gibt."], 0,
   "Der Käufer soll die Ware zu Hause prüfen können, wie er es sonst im Laden tun würde.")
multi("Welche Möglichkeiten bietet der Verbraucherschutz?", ["Widerrufsrecht bei Online-Käufen", "gesetzliche Gewährleistung",
   "Beratung durch Verbraucherzentralen", "Preisangaben müssen den Endpreis inklusive Mehrwertsteuer zeigen", "Händler dürfen beliebig Preise verschweigen"], [0, 1, 2, 3],
   "Verbraucher gelten als schwächere Partei und werden durch viele Regeln geschützt.")
short("Wie heißen die Beratungsstellen, die Verbraucher in jedem Bundesland unabhängig beraten?", ["Verbraucherzentrale", "Verbraucherzentralen", "die Verbraucherzentrale"],
      "Verbraucherzentralen helfen z. B. bei Problemen mit Verträgen, Abofallen oder Reklamationen.")
mc("Was ist eine Abofalle?", ["Ein scheinbar kostenloses Angebot führt versteckt zu einem kostenpflichtigen Abonnement.",
   "ein besonders günstiges Zeitungsabo", "ein Gutschein", "eine Falle für Mäuse"], 0,
   "Vorsicht bei „gratis testen“: Oft verlängert sich das Probeabo automatisch und kostet dann Geld.")
tf("Beim Online-Kauf muss der Bestellbutton eindeutig zeigen, dass die Bestellung etwas kostet, z. B. „zahlungspflichtig bestellen“.", True,
   "Richtig. Das ist die sogenannte Button-Lösung zum Schutz vor Kostenfallen.")
mc("Mia bekommt unbestellt ein Paket mit Socken und eine Rechnung. Was muss sie tun?", ["Sie muss nichts bezahlen.",
   "Sie muss die Rechnung sofort bezahlen.", "Sie muss die Socken auf eigene Kosten zurückschicken.", "Sie muss einen Anwalt beauftragen."], 0,
   "Unbestellt zugesandte Ware begründet keinen Vertrag. Schweigen ist keine Annahme.")
calc("Lea kauft eine Jacke für 80 €. Wegen eines kleinen Fehlers vereinbart sie mit dem Händler eine Minderung um 15 %. Wie viel zahlt sie noch?", "68 €",
     "15 % von 80 € = 12 €. 80 € − 12 € = 68 €.")
calc("Ben kauft am 2. Mai online Kopfhörer und erhält sie am 5. Mai. Die Widerrufsfrist von 14 Tagen beginnt mit Erhalt der Ware. Am wievielten Mai endet sie?", "19",
     "Fristbeginn ist der Tag nach Erhalt (6. Mai). 14 Tage später ist der 19. Mai der letzte Tag.",
     "Der Tag der Lieferung wird nicht mitgezählt.")
cloze("Beim Kauf muss der Verkäufer dem Käufer die Sache ___ und ihm das ___ an der Sache verschaffen.", [["übergeben", "uebergeben"], ["Eigentum"]],
      "So steht es in § 433 Absatz 1 BGB.")
mc("Welche Form braucht ein Kaufvertrag über ein Fahrrad?", ["Er ist formfrei, also auch mündlich gültig.", "Er muss immer notariell beurkundet werden.",
   "Er muss in der Zeitung stehen.", "Er braucht zwei Zeugen."], 0,
   "Die meisten Verträge sind formfrei. Ein Grundstückskauf dagegen muss notariell beurkundet werden.")
tf("Ein Grundstückskaufvertrag muss notariell beurkundet werden.", True,
   "Richtig. Wegen der großen Bedeutung schreibt das Gesetz hier eine besondere Form vor.")
mc("Was bedeutet „Beweislastumkehr“ beim Verbrauchsgüterkauf?", ["Zeigt sich ein Mangel innerhalb eines Jahres nach dem Kauf, wird vermutet, dass er schon beim Kauf da war.",
   "Der Käufer muss immer beweisen, dass er bezahlt hat.", "Der Händler darf Mängel verschweigen.", "Der Käufer muss jeden Mangel vor Gericht beweisen."], 0,
   "Das erleichtert es Verbrauchern, ihre Rechte durchzusetzen. Danach muss der Käufer beweisen, dass der Mangel von Anfang an da war.")
match("Ordne zu: Wer ist Verbraucher, wer Unternehmer?",
      [["Lea kauft privat ein Handy.", "Verbraucher"], ["Ein Elektronikmarkt verkauft Handys.", "Unternehmer"]],
      "Verbraucher handeln privat, Unternehmer gewerblich oder beruflich.")
mc("Jonas kauft gebraucht von einer Privatperson ein Rad. Im Vertrag steht „gekauft wie gesehen, ohne Gewährleistung“. Was gilt?",
   ["Zwischen Privatleuten darf die Gewährleistung weitgehend ausgeschlossen werden.", "Der Ausschluss ist immer verboten.",
    "Jonas hat 10 Jahre Garantie.", "Jonas darf das Rad immer zurückgeben."], 0,
   "Beim Privatkauf ist ein Ausschluss möglich. Verschweigt der Verkäufer aber einen Mangel arglistig, haftet er trotzdem.")
free("Mia kauft im Laden eine Trinkflasche. Zu Hause merkt sie, dass sie undicht ist. Beschreibe, welche Rechte Mia hat und wie sie vorgehen sollte.",
     "Die undichte Flasche hat einen Sachmangel, weil sie schon beim Kauf defekt war. Mia geht mit Kassenbon in den Laden und verlangt Nacherfüllung, also eine neue Flasche oder eine Reparatur. "
     "Klappt das nicht, kann sie vom Vertrag zurücktreten und ihr Geld zurückverlangen oder den Preis mindern.",
     ["Sachmangel erkannt", "Nacherfüllung zuerst, danach Rücktritt oder Minderung"])
free("Erkläre den Unterschied zwischen Besitz und Eigentum an einem eigenen Beispiel.",
     "Wenn ich mir von Ben ein Spiel ausleihe, bin ich Besitzer, weil ich es tatsächlich habe. Ben bleibt Eigentümer, weil es ihm rechtlich gehört. "
     "Ich muss es ihm zurückgeben.",
     ["Besitz = tatsächliche Herrschaft", "Eigentum = rechtliche Herrschaft, passendes Beispiel"])
mc("Ein Händler hat ein Handy versehentlich mit 19 € statt 190 € ausgezeichnet. Muss er es an der Kasse für 19 € verkaufen?",
   ["Nein, das Preisschild ist noch kein verbindliches Angebot.", "Ja, ausgezeichnet ist ausgezeichnet.",
    "Ja, aber nur an Kinder.", "Ja, sonst macht er sich strafbar."], 0,
   "Die Auszeichnung ist nur eine Aufforderung, ein Angebot abzugeben. Der Händler kann den Antrag des Kunden an der Kasse ablehnen.")
tf("Ein Mietvertrag verpflichtet den Vermieter, die Sache gegen Zahlung der Miete zum Gebrauch zu überlassen.", True,
   "Richtig. Der Mieter darf die Sache benutzen, Eigentümer bleibt der Vermieter.")
short("Wie nennt man die Herabsetzung des Kaufpreises wegen eines Mangels?", ["Minderung", "Preisminderung"],
      "Bei der Minderung behält der Käufer die Sache und zahlt weniger.")
mc("Was sollte man beim Kauf aufheben, um später Mängel leichter geltend machen zu können?", ["den Kassenbon oder die Rechnung",
   "die Einkaufstüte", "den Parkschein", "das Preisschild aus dem Regal"], 0,
   "Mit dem Kaufbeleg kann man beweisen, wann und wo man die Ware gekauft hat.")

# ------------------------------------------------------------------ Wirtschaftsordnungen und soziale Marktwirtschaft
topic("marktwirtschaft")
mc("Warum braucht eine Volkswirtschaft eine Wirtschaftsordnung?", ["Sie legt Regeln fest, wer was produziert und wie Güter verteilt werden.",
   "Damit es keine Unternehmen gibt.", "Damit alle das Gleiche kaufen.", "Damit Geld abgeschafft wird."], 0,
   "Jede Gesellschaft muss die Fragen klären: Was wird produziert, wie und für wen?")
match("Ordne die Merkmale den Idealtypen zu.",
      [["Preise bilden sich auf dem Markt", "freie Marktwirtschaft"], ["Eine staatliche Behörde legt Produktion und Preise fest", "Zentralverwaltungswirtschaft"]],
      "In der Marktwirtschaft steuert der Preis, in der Zentralverwaltungswirtschaft der staatliche Plan.")
match("Ordne zu: Eigentum an Produktionsmitteln (Fabriken, Maschinen).",
      [["freie Marktwirtschaft", "Privateigentum"], ["Zentralverwaltungswirtschaft", "Staats- oder Gemeineigentum"]],
      "Wem die Fabriken gehören, ist ein zentraler Unterschied der beiden Wirtschaftsordnungen.")
multi("Welche Merkmale gehören zur freien Marktwirtschaft?", ["Privateigentum an Produktionsmitteln", "Wettbewerb", "freie Preisbildung",
   "Gewerbefreiheit und Vertragsfreiheit", "staatlicher Fünfjahresplan"], [0, 1, 2, 3],
   "Der Fünfjahresplan war typisch für Planwirtschaften wie die DDR oder die Sowjetunion.")
multi("Welche Merkmale gehören zur Zentralverwaltungswirtschaft?", ["zentrale Planung durch den Staat", "staatlich festgelegte Preise",
   "Staatseigentum an Betrieben", "freier Wettbewerb"], [0, 1, 2], "Freier Wettbewerb gehört zur Marktwirtschaft.")
mc("Welche Rolle hat der Staat in der freien Marktwirtschaft (Idealtyp)?", ["Er schützt nur Eigentum und Sicherheit und greift sonst nicht in die Wirtschaft ein.",
   "Er plant die gesamte Produktion.", "Er legt alle Preise fest.", "Er besitzt alle Unternehmen."], 0,
   "Man spricht vom „Nachtwächterstaat“. Er sorgt nur für Ordnung, die Wirtschaft regelt sich über den Markt.")
mc("Welcher Ökonom gilt als Vordenker der freien Marktwirtschaft und sprach von der „unsichtbaren Hand“ des Marktes?", ["Adam Smith",
   "Ludwig Erhard", "Karl Marx", "Henry Ford"], 0,
   "Adam Smith meinte: Wenn jeder seinen Eigennutz verfolgt, entsteht durch den Markt Wohlstand für alle.")
mc("Welcher deutsche Staat hatte eine Zentralverwaltungswirtschaft (Planwirtschaft)?", ["die DDR", "die Bundesrepublik Deutschland heute",
   "das heutige Thüringen", "die Schweiz"], 0, "In der DDR plante eine Staatliche Plankommission die Wirtschaft. Es gab oft Mangel an Waren.")
match("Ordne die Probleme den Wirtschaftsordnungen zu.",
      [["freie Marktwirtschaft", "große soziale Unterschiede und Monopolbildung"], ["Zentralverwaltungswirtschaft", "Versorgungsmängel und wenig Innovation"]],
      "Beide Idealtypen haben Schwächen. Die soziale Marktwirtschaft will sie ausgleichen.")
tf("In der Wirklichkeit gibt es keine reine freie Marktwirtschaft und keine reine Zentralverwaltungswirtschaft, sondern Mischformen (Realtypen).", True,
   "Richtig. Idealtypen sind Modelle. Reale Wirtschaftsordnungen mischen Elemente.")
mc("Welche Wirtschaftsordnung hat Deutschland heute?", ["soziale Marktwirtschaft", "Zentralverwaltungswirtschaft", "reine freie Marktwirtschaft", "Tauschwirtschaft"], 0,
   "Die soziale Marktwirtschaft verbindet freien Markt mit sozialem Ausgleich.")
mc("Welcher Politiker gilt als „Vater des Wirtschaftswunders“ und setzte die soziale Marktwirtschaft in der Bundesrepublik durch?", ["Ludwig Erhard",
   "Adam Smith", "Konrad Adenauer", "Willy Brandt"], 0,
   "Ludwig Erhard war ab 1949 Bundeswirtschaftsminister und später Bundeskanzler.")
short("Wer prägte den Begriff „soziale Marktwirtschaft“? (Nachname reicht)", ["Alfred Müller-Armack", "Müller-Armack", "Mueller-Armack", "Alfred Mueller-Armack"],
      "Der Ökonom Alfred Müller-Armack prägte den Begriff 1947. Ludwig Erhard setzte das Konzept politisch um.")
cloze("Die soziale Marktwirtschaft verbindet die Freiheit des ___ mit dem sozialen ___.", [["Marktes", "Markts"], ["Ausgleich"]],
      "Der Markt sorgt für Wohlstand, der Staat für sozialen Ausgleich.")
multi("Welche Aufgaben übernimmt der Staat in der sozialen Marktwirtschaft?", ["Wettbewerb schützen (z. B. Kartellverbot)",
   "soziale Sicherung (Sozialversicherungen)", "Umweltschutz", "Bildung und Infrastruktur", "alle Preise festlegen"], [0, 1, 2, 3],
   "Die Preise bilden sich weiterhin auf dem Markt. Der Staat setzt den Rahmen.")
mc("Welcher Artikel des Grundgesetzes bestimmt, dass Deutschland ein „demokratischer und sozialer Bundesstaat“ ist?", ["Artikel 20", "Artikel 1",
   "Artikel 5", "Artikel 146"], 0, "Das Sozialstaatsprinzip in Artikel 20 GG verpflichtet den Staat zu sozialem Ausgleich.")
match("Ordne die fünf Sozialversicherungen ihrem Zweck zu.",
      [["Krankenversicherung", "Kosten für Arztbesuche und Krankenhaus"], ["Rentenversicherung", "Einkommen im Alter"],
       ["Arbeitslosenversicherung", "Arbeitslosengeld bei Jobverlust"], ["Pflegeversicherung", "Unterstützung bei Pflegebedürftigkeit"],
       ["Unfallversicherung", "Schutz bei Arbeits- und Schulunfällen"]],
      "Die fünf Säulen der Sozialversicherung schützen vor den großen Lebensrisiken.")
calc("Wie viele Zweige hat die gesetzliche Sozialversicherung in Deutschland?", "5",
     "Kranken-, Renten-, Arbeitslosen-, Pflege- und Unfallversicherung.")
tf("Die gesetzliche Unfallversicherung versichert auch Schülerinnen und Schüler auf dem Schulweg und in der Schule.", True,
   "Richtig. Bei einem Unfall im Sportunterricht oder auf dem Schulweg zahlt die Unfallversicherung.")
mc("Wer zahlt die Beiträge zur gesetzlichen Unfallversicherung von Arbeitnehmern?", ["allein der Arbeitgeber", "allein der Arbeitnehmer",
   "je zur Hälfte", "niemand"], 0, "Die Unfallversicherung wird von den Arbeitgebern über die Berufsgenossenschaften finanziert.")
mc("Was bedeutet das Solidaritätsprinzip in der Sozialversicherung?", ["Alle zahlen ein und die Gemeinschaft hilft denen, die Hilfe brauchen.",
   "Jeder bekommt genau das zurück, was er eingezahlt hat.", "Nur Kranke zahlen Beiträge.", "Nur Reiche bekommen Leistungen."], 0,
   "Gesunde zahlen für Kranke, Erwerbstätige für Arbeitslose. Die Beiträge richten sich nach dem Einkommen.")
mc("Wie wird die gesetzliche Rente vor allem finanziert?", ["Die heutigen Beschäftigten zahlen Beiträge für die heutigen Rentner (Generationenvertrag).",
   "Jeder spart nur für sich selbst auf ein Sparbuch.", "Die Rente wird nur von Unternehmen bezahlt.", "Die Rentner zahlen sich selbst."], 0,
   "Das Umlageverfahren heißt auch Generationenvertrag. Zusätzlich gibt der Staat Zuschüsse aus Steuern.")
tf("Weil immer mehr ältere Menschen auf weniger junge Beschäftigte kommen, gerät der Generationenvertrag unter Druck.", True,
   "Richtig. Der demografische Wandel ist eine große Herausforderung für die Rentenversicherung.")
match("Ordne zu: Einnahme oder Ausgabe des Staates?",
      [["Einkommensteuer", "Einnahme"], ["Bau von Autobahnen", "Ausgabe"]],
      "Der Staat finanziert seine Ausgaben vor allem aus Steuern.")
multi("Welche sind Einnahmen des Staates?", ["Steuern", "Gebühren (z. B. für den Personalausweis)", "Kredite (Staatsschulden)",
   "Zuschüsse zur Rente"], [0, 1, 2], "Zuschüsse zur Rente sind eine Ausgabe des Staates.")
mc("Was ist die wichtigste Einnahmequelle des Staates?", ["Steuern", "Spenden", "Lotteriegewinne", "Bußgelder"], 0,
   "Die größten Steuern sind Lohn- und Einkommensteuer sowie die Umsatzsteuer (Mehrwertsteuer).")
mc("Wie hoch ist der allgemeine Mehrwertsteuersatz (Umsatzsteuer) in Deutschland?", ["19 %", "7 %", "25 %", "10 %"], 0,
   "Der allgemeine Satz beträgt 19 %. Für viele Lebensmittel und Bücher gilt der ermäßigte Satz von 7 %.")
calc("Ein Buch kostet netto 10 €. Darauf kommen 7 % Mehrwertsteuer. Wie viel kostet es brutto?", "10,70 €",
     "7 % von 10 € = 0,70 €. 10 € + 0,70 € = 10,70 €.")
mc("Was gehört zu den größten Ausgabenbereichen des Bundes?", ["soziale Sicherung (z. B. Zuschüsse zur Rente)", "Briefmarken",
   "Schulbücher der Gymnasien", "Feuerwerk"], 0, "Der größte Posten im Bundeshaushalt ist Arbeit und Soziales.")
mc("Was ist das „magische Sechseck“?", ["sechs wirtschaftspolitische Ziele, die der Staat gleichzeitig anstrebt",
   "ein Würfelspiel", "die sechs Bundesländer im Osten", "eine Steuerart"], 0,
   "„Magisch“ heißt es, weil man nicht alle Ziele gleichzeitig voll erreichen kann.")
multi("Welche Ziele gehören zum magischen Viereck aus dem Stabilitätsgesetz von 1967?", ["stabiles Preisniveau", "hoher Beschäftigungsstand",
   "außenwirtschaftliches Gleichgewicht", "stetiges und angemessenes Wirtschaftswachstum", "Abschaffung aller Steuern"], [0, 1, 2, 3],
   "Diese vier Ziele stehen im Stabilitäts- und Wachstumsgesetz.")
multi("Welche beiden Ziele erweitern das magische Viereck zum magischen Sechseck?", ["gerechte Einkommens- und Vermögensverteilung",
   "Schutz der Umwelt", "möglichst hohe Inflation", "Senkung der Löhne"], [0, 1],
   "Soziale Gerechtigkeit und Umweltschutz sind als weitere Ziele hinzugekommen.")
short("Wie nennt man einen allgemeinen, anhaltenden Anstieg des Preisniveaus?", ["Inflation", "Teuerung"],
      "Bei Inflation verliert das Geld an Kaufkraft. Die EZB strebt eine Inflationsrate von 2 % an.")
mc("Welche Inflationsrate strebt die Europäische Zentralbank mittelfristig an?", ["2 %", "0 %", "10 %", "50 %"], 0,
   "Ein leichter Preisanstieg von 2 % gilt als stabil. Bei 0 % droht eine schädliche Deflation.")
mc("Welcher Zielkonflikt besteht häufig im magischen Sechseck?", ["Mehr Wirtschaftswachstum kann die Umwelt stärker belasten.",
   "Umweltschutz und Wirtschaftswachstum sind immer ein Ziel.", "Es gibt nie Zielkonflikte.", "Hohe Beschäftigung senkt immer die Steuern."], 0,
   "Mehr Produktion bringt Arbeitsplätze, aber auch mehr Energieverbrauch und Emissionen.")
match("Ordne die Zielbeziehungen zu.",
      [["Zielharmonie", "Mehr Wachstum schafft auch mehr Arbeitsplätze."], ["Zielkonflikt", "Mehr Wachstum belastet die Umwelt."]],
      "Ziele können sich gegenseitig fördern (Harmonie) oder behindern (Konflikt).")
tf("Der gesetzliche Mindestlohn ist ein Beispiel für staatliches Eingreifen in der sozialen Marktwirtschaft.", True,
   "Richtig. Er soll Beschäftigte vor zu niedrigen Löhnen schützen.")
mc("Was ist die Grundsicherung für Arbeitsuchende (einige Jahre „Bürgergeld“ genannt)?", ["eine Grundsicherung für erwerbsfähige Menschen, die ihren Lebensunterhalt nicht selbst decken können",
   "ein Geschenk an alle Bürger", "die Rente ab 67", "ein Kredit für Studenten"], 0,
   "Sie gehört zum sozialen Netz und wird aus Steuern bezahlt. Name und Regeln wurden mehrfach reformiert.")
mc("Welche Leistung bekommen Eltern für ihre Kinder vom Staat?", ["Kindergeld", "Arbeitslosengeld", "Rente", "Bafög"], 0,
   "Das Kindergeld unterstützt Familien und wird bis zum 18. Lebensjahr, in Ausbildung auch länger gezahlt.")
mc("Wofür gibt es BAföG?", ["zur Förderung von Schülern (in bestimmten Fällen) und Studierenden in der Ausbildung", "für Rentner",
   "für Unternehmen", "für den Hausbau"], 0, "BAföG soll Bildung unabhängig vom Einkommen der Eltern ermöglichen.")
mc("Was ist ein Realtyp einer Wirtschaftsordnung?", ["eine tatsächlich bestehende Wirtschaftsordnung mit Elementen beider Idealtypen",
   "ein reines Gedankenmodell", "ein Wirtschaftslexikon", "eine Behörde"], 0,
   "Die soziale Marktwirtschaft in Deutschland ist ein Realtyp.")
cloze("In der freien Marktwirtschaft steuert vor allem der ___ die Wirtschaft, in der Zentralverwaltungswirtschaft der staatliche ___.",
      [["Preis", "Markt", "Marktpreis"], ["Plan", "Wirtschaftsplan"]],
      "Preis gegen Plan ist der Kern des Unterschieds.")
order("Bring die Ereignisse in die richtige zeitliche Reihenfolge.",
      ["Einführung der D-Mark in Westdeutschland (1948)", "Gründung der Bundesrepublik und der DDR (1949)",
       "Stabilitätsgesetz mit dem magischen Viereck (1967)", "Wirtschafts-, Währungs- und Sozialunion mit der DDR (1990)"],
      "1990 übernahm die DDR die D-Mark und die soziale Marktwirtschaft, kurz vor der Wiedervereinigung.")
mc("Was geschah 1990 mit der Wirtschaft der DDR?", ["Sie wurde auf die soziale Marktwirtschaft umgestellt.", "Sie wurde zur reinen Planwirtschaft.",
   "Sie blieb unverändert.", "Sie übernahm den Euro."], 0,
   "Mit der Währungsunion am 1. Juli 1990 kamen D-Mark und Marktwirtschaft. Viele Betriebe mussten schließen oder wurden privatisiert.")
free("Erkläre, warum die soziale Marktwirtschaft als „Mittelweg“ zwischen freier Marktwirtschaft und Zentralverwaltungswirtschaft gilt.",
     "Wie in der freien Marktwirtschaft gibt es Privateigentum, Wettbewerb und freie Preise. Das sorgt für Leistung und Innovation. "
     "Der Staat greift aber ein, um soziale Härten auszugleichen, z. B. mit Sozialversicherungen, Mindestlohn und Kartellverbot. So werden Nachteile beider Idealtypen gemildert.",
     ["Marktelemente genannt", "staatliche soziale Eingriffe genannt"])
free("Wähle zwei Ziele des magischen Sechsecks und beschreibe, warum sie in Konflikt geraten können.",
     "Wirtschaftswachstum und Umweltschutz: Wenn mehr produziert wird, steigen oft Energieverbrauch und CO₂-Ausstoß. Strenge Umweltauflagen können dagegen Produktion verteuern und Wachstum bremsen.",
     ["zwei Ziele richtig benannt", "Konflikt nachvollziehbar begründet"])
tf("In der sozialen Marktwirtschaft bilden sich die meisten Preise frei auf dem Markt.", True,
   "Richtig. Der Staat greift nur in Ausnahmen ein, z. B. beim Mindestlohn oder bei Monopolen.")
mc("Wie werden die Beiträge zur gesetzlichen Krankenversicherung von Arbeitnehmern im Grundsatz getragen?", ["etwa je zur Hälfte von Arbeitnehmer und Arbeitgeber",
   "allein vom Staat", "allein vom Arbeitgeber", "nur von Kranken"], 0,
   "Man nennt das paritätische Finanzierung. Die Beiträge hängen vom Einkommen ab, nicht vom Gesundheitszustand.")
mc("Was bedeutet Subsidiaritätsprinzip im Sozialstaat?", ["Zuerst hilft man sich selbst und die Familie, erst dann springt der Staat ein.",
   "Der Staat zahlt immer zuerst.", "Nur Unternehmen bekommen Hilfe.", "Jeder bekommt gleich viel Geld."], 0,
   "Hilfe zur Selbsthilfe: Die größere Gemeinschaft hilft erst, wenn die kleinere es nicht schafft.")

# ------------------------------------------------------------------ Konjunktur, EU und Globalisierung
topic("global")
mc("Was versteht man unter Konjunktur?", ["die schwankende Entwicklung der gesamten Wirtschaft im Zeitverlauf",
   "einen Feiertag", "das Gehalt eines Ministers", "einen Vertrag zwischen zwei Ländern"], 0,
   "Die Wirtschaft wächst nicht gleichmäßig, sondern in Wellen. Das nennt man Konjunkturzyklus.")
order("Bring die Phasen des idealtypischen Konjunkturzyklus in die richtige Reihenfolge, beginnend mit dem Aufschwung.",
      ["Aufschwung (Expansion)", "Hochkonjunktur (Boom)", "Abschwung (Rezession)", "Tiefstand (Depression)"],
      "Danach beginnt ein neuer Aufschwung. Wirkliche Zyklen sind unregelmäßiger als das Modell.")
match("Ordne die Merkmale den Konjunkturphasen zu.",
      [["Hochkonjunktur", "volle Auslastung, steigende Preise, kaum Arbeitslosigkeit"],
       ["Tiefstand", "hohe Arbeitslosigkeit, geringe Nachfrage, Firmenpleiten"],
       ["Aufschwung", "Nachfrage und Produktion steigen wieder, neue Stellen entstehen"],
       ["Abschwung", "Aufträge gehen zurück, Investitionen sinken"]],
      "Jede Phase hat typische Merkmale bei Produktion, Beschäftigung und Preisen.")
short("Wie heißt die Kennzahl für den Wert aller in einem Jahr in einem Land hergestellten Waren und Dienstleistungen? (Abkürzung reicht)",
      ["Bruttoinlandsprodukt", "BIP"], "Das BIP ist der wichtigste Maßstab für die Wirtschaftsleistung eines Landes.")
tf("Von einer Rezession spricht man meist, wenn das Bruttoinlandsprodukt zwei Quartale hintereinander schrumpft.", True,
   "Richtig. Das ist eine verbreitete Faustregel.")
calc("Das BIP eines Landes steigt von 400 Mrd. € auf 412 Mrd. €. Um wie viel Prozent ist die Wirtschaft gewachsen?", "3 %",
     "Zuwachs 12 Mrd. €. 12 : 400 = 0,03 = 3 %.")
mc("Welche Phase des Konjunkturzyklus liegt vor, wenn viele Unternehmen Kurzarbeit anmelden und die Arbeitslosigkeit steigt?", ["Abschwung bzw. Tiefstand",
   "Hochkonjunktur", "Aufschwung", "Boom"], 0, "Weniger Aufträge führen zu Kurzarbeit und Entlassungen.")
mc("Welche Gruppen kommen im erweiterten Wirtschaftskreislauf (5-Sektoren-Modell) zu Haushalten und Unternehmen hinzu?",
   ["Staat, Banken (Vermögensveränderung) und Ausland", "Schulen, Vereine und Kirchen", "Gerichte, Polizei und Feuerwehr", "Städte, Dörfer und Kreise"], 0,
   "So bildet das Modell die Wirklichkeit genauer ab: Steuern, Sparen, Kredite und Außenhandel kommen hinzu.")
match("Ordne im 5-Sektoren-Modell die Ströme zu.",
      [["Haushalte → Staat", "Steuern und Sozialabgaben"], ["Haushalte → Banken", "Ersparnisse"],
       ["Ausland → Unternehmen", "Zahlungen für Exporte"], ["Staat → Haushalte", "Sozialleistungen wie Kindergeld"]],
      "Im erweiterten Kreislauf fließt Geld zwischen allen fünf Sektoren.")
tf("Im 5-Sektoren-Modell sammeln Banken die Ersparnisse der Haushalte und geben sie als Kredite an Unternehmen weiter.", True,
   "Richtig. Damit finanzieren Unternehmen z. B. neue Maschinen (Investitionen).")
match("Ordne zu: Import oder Export?",
      [["Deutschland verkauft Autos nach China.", "Export"], ["Deutschland kauft Bananen aus Ecuador.", "Import"]],
      "Export = Ausfuhr ins Ausland, Import = Einfuhr aus dem Ausland.")
calc("Ein Land exportiert Waren für 1.600 Mrd. € und importiert Waren für 1.400 Mrd. €. Wie hoch ist der Exportüberschuss in Mrd. €?", "200",
     "1.600 − 1.400 = 200 Mrd. € Überschuss.")
tf("Deutschland exportiert seit vielen Jahren mehr Waren, als es importiert.", True,
   "Richtig. Deutschland hat einen Exportüberschuss, vor allem durch Autos, Maschinen und Chemieprodukte.")
mc("Was versteht man unter Globalisierung?", ["die zunehmende weltweite Verflechtung von Wirtschaft, Politik und Kultur",
   "die Herstellung von Globen", "die Abschaffung aller Grenzen weltweit", "den Rückzug aus dem Welthandel"], 0,
   "Waren, Geld, Informationen und Menschen bewegen sich heute viel schneller rund um die Welt.")
multi("Welche Gründe haben die Globalisierung vorangetrieben?", ["günstiger Transport mit Containerschiffen", "Internet und digitale Kommunikation",
   "Abbau von Zöllen und Handelsschranken", "Unterschiede bei Löhnen und Rohstoffen zwischen Ländern", "die Erfindung der Postkutsche"], [0, 1, 2, 3],
   "Durch den Container wurde Seetransport sehr billig. Das Internet macht weltweite Zusammenarbeit leicht.")
short("Wie nennt man eine Abgabe, die beim Import von Waren über eine Grenze erhoben wird?", ["Zoll", "Zölle", "Einfuhrzoll"],
      "Zölle verteuern ausländische Waren und sollen oft die heimische Wirtschaft schützen.")
mc("Was ist eine globale Lieferkette?", ["die Abfolge aller Produktionsschritte eines Produkts über mehrere Länder hinweg",
   "eine Kette aus Gold", "ein Paketdienst", "eine Supermarktkette"], 0,
   "Ein T-Shirt: Baumwolle aus Indien, Weben in China, Nähen in Bangladesch, Verkauf in Deutschland.")
order("Bring die typische Lieferkette einer Jeans in eine sinnvolle Reihenfolge.",
      ["Baumwolle wird angebaut und geerntet", "Garn wird gesponnen und Stoff gewebt", "Stoff wird gefärbt und genäht", "Jeans wird verschifft und im Laden verkauft"],
      "An jeder Station arbeiten Menschen, oft in verschiedenen Ländern.")
multi("Welche Chancen bietet die Globalisierung?", ["größere Auswahl an Waren", "günstigere Preise", "neue Absatzmärkte für Unternehmen",
   "Arbeitsplätze in ärmeren Ländern", "garantiert faire Löhne überall"], [0, 1, 2, 3],
   "Faire Löhne sind gerade nicht garantiert, das ist eine Kehrseite der Globalisierung.")
multi("Welche Risiken hat die Globalisierung?", ["schlechte Arbeitsbedingungen in manchen Produktionsländern", "Umweltbelastung durch lange Transporte",
   "Abhängigkeit von Lieferungen aus anderen Ländern", "Verlagerung von Arbeitsplätzen ins Ausland", "mehr Auswahl für Verbraucher"], [0, 1, 2, 3],
   "Mehr Auswahl ist eine Chance, kein Risiko.")
tf("In Deutschland und der EU gibt es Lieferkettenregeln, nach denen große Unternehmen auf Menschenrechte und Umweltschutz bei ihren Zulieferern achten müssen.", True,
   "Richtig. Unternehmen sollen Risiken in ihren Lieferketten prüfen und Missstände angehen. Wie weit diese Pflichten reichen, wird politisch immer wieder diskutiert.")
mc("Woran erkennt man Produkte aus fairem Handel?", ["an Siegeln unabhängiger Fair-Trade-Organisationen", "am höchsten Preis im Regal",
   "an einer bunten Verpackung", "an der Werbung im Fernsehen"], 0,
   "Fairer Handel garantiert z. B. Mindestpreise für Kleinbauern und verbietet ausbeuterische Kinderarbeit.")
mc("Was ist internationale Arbeitsteilung?", ["Länder spezialisieren sich auf die Produktion bestimmter Güter und handeln miteinander.",
   "Jedes Land produziert alles selbst.", "Arbeiter wechseln täglich das Land.", "Nur ein Land darf produzieren."], 0,
   "Jedes Land produziert, was es besonders gut oder günstig kann, und tauscht über den Handel.")
mc("Wie viele Mitgliedstaaten hat die Europäische Union (Stand 2026)?", ["27", "12", "15", "28"], 0,
   "Seit dem Austritt Großbritanniens 2020 hat die EU 27 Mitglieder.")
short("Wie heißt die gemeinsame Währung vieler EU-Staaten?", ["Euro", "der Euro"],
      "Nicht alle EU-Länder haben den Euro, z. B. Polen, Tschechien und Schweden nicht.")
match("Ordne die vier Freiheiten des EU-Binnenmarkts einem Beispiel zu.",
      [["freier Warenverkehr", "Ein Käse aus Frankreich wird ohne Zoll in Deutschland verkauft."],
       ["Personenfreizügigkeit", "Eine Pflegerin aus Polen arbeitet in Erfurt."],
       ["Dienstleistungsfreiheit", "Ein deutscher Handwerker repariert ein Dach in Österreich."],
       ["freier Kapitalverkehr", "Ein Unternehmen aus Thüringen legt Geld bei einer Bank in den Niederlanden an."]],
      "Der Binnenmarkt besteht seit 1993. Er ist einer der größten Wirtschaftsräume der Welt.")
mc("Seit wann gibt es den EU-Binnenmarkt?", ["1993", "1957", "2002", "1871"], 0,
   "Seit dem 1. Januar 1993 werden Waren an den Grenzen zwischen den Mitgliedstaaten nicht mehr kontrolliert. Zölle untereinander gab es schon seit 1968 nicht mehr.")
mc("Mit welchen Verträgen wurde 1957 die Europäische Wirtschaftsgemeinschaft (EWG) gegründet?", ["mit den Römischen Verträgen",
   "mit dem Versailler Vertrag", "mit dem Grundgesetz", "mit dem Vertrag von Lissabon"], 0,
   "Sechs Staaten gründeten 1957 in Rom die EWG, darunter die Bundesrepublik Deutschland.")
multi("Welche Werte nennt die EU als ihre Grundlage?", ["Achtung der Menschenwürde", "Freiheit und Demokratie", "Gleichheit und Rechtsstaatlichkeit",
   "Wahrung der Menschenrechte", "Gewinnmaximierung"], [0, 1, 2, 3],
   "Diese Werte stehen in Artikel 2 des EU-Vertrags. Die EU ist nicht nur Wirtschafts-, sondern auch Wertegemeinschaft.")
multi("Welche Vorteile hat die EU für Jugendliche in Deutschland?", ["Reisen ohne Grenzkontrollen im Schengenraum", "Studium und Austausch, z. B. mit Erasmus+",
   "in vielen Ländern mit Euro zahlen", "keine Roaminggebühren im EU-Ausland", "kostenlose Autos"], [0, 1, 2, 3],
   "Viele Vorteile der EU merkt man im Alltag, z. B. beim Urlaub.")
tf("Im EU-Binnenmarkt dürfen Bürgerinnen und Bürger der Mitgliedstaaten grundsätzlich in jedem anderen Mitgliedstaat arbeiten.", True,
   "Richtig. Das ist die Arbeitnehmerfreizügigkeit, ein Teil der Personenfreizügigkeit.")
mc("Was ist ein Standortfaktor?", ["ein Grund, warum sich ein Unternehmen an einem bestimmten Ort ansiedelt", "ein Wegweiser",
   "eine Steuerart", "ein Navigationsgerät"], 0, "Beispiele: Verkehrsanbindung, Fachkräfte, Löhne, Steuern, Nähe zu Kunden.")
multi("Welche Standortfaktoren sprechen für Deutschland?", ["gut ausgebildete Fachkräfte", "gute Verkehrswege", "Rechtssicherheit",
   "zentrale Lage in Europa", "sehr niedrige Löhne"], [0, 1, 2, 3],
   "Die Löhne in Deutschland sind eher hoch. Dafür punktet das Land mit Qualität und Verlässlichkeit.")
mc("Warum verlagern manche Unternehmen ihre Produktion ins Ausland?", ["wegen niedrigerer Lohn- und Produktionskosten",
   "weil es in Deutschland verboten ist zu produzieren", "weil es dort keine Gesetze gibt", "weil Deutschland keine Fabriken hat"], 0,
   "Vor allem arbeitsintensive Produktion wandert dorthin, wo Löhne niedriger sind.")
cloze("Die Einfuhr von Waren nennt man ___, die Ausfuhr ___.", [["Import"], ["Export"]],
      "Wer viel exportiert, ist stark vom Welthandel abhängig.")
mc("Was kann der Staat im Abschwung tun, um die Konjunktur anzukurbeln?", ["mehr investieren, z. B. in Straßen und Schulen", "alle Steuern verdoppeln",
   "alle Unternehmen schließen", "das Geld abschaffen"], 0,
   "Staatliche Aufträge schaffen Nachfrage und sichern Arbeitsplätze. Man spricht von antizyklischer Konjunkturpolitik.")
mc("Welches Instrument hat die Europäische Zentralbank, um die Inflation zu bekämpfen?", ["Sie erhöht die Leitzinsen.", "Sie senkt die Mehrwertsteuer.",
   "Sie verbietet Preiserhöhungen.", "Sie zahlt jedem 1.000 €."], 0,
   "Höhere Zinsen machen Kredite teurer. Dann wird weniger gekauft und investiert, und die Preise steigen langsamer.")
tf("Die Steuern in Deutschland legt die Europäische Zentralbank fest.", False,
   "Falsch. Steuern beschließen Bundestag und Bundesrat. Die EZB ist für die Geldpolitik (z. B. Leitzinsen) zuständig.")
mc("Was ist mit „Fachkräftezuwanderung“ gemeint?", ["Qualifizierte Arbeitskräfte aus dem Ausland kommen nach Deutschland, um hier zu arbeiten.",
   "Fachkräfte verlassen Deutschland.", "Schulen bilden Fachlehrer aus.", "Unternehmen schließen Filialen."], 0,
   "Wegen des Fachkräftemangels wirbt Deutschland gezielt um ausländische Fachkräfte.")
multi("Wie kannst du als Verbraucher global verantwortungsvoll handeln?", ["auf Fair-Trade- und Umweltsiegel achten", "Kleidung länger tragen",
   "regionale Produkte bevorzugen", "Elektrogeräte reparieren statt neu kaufen", "möglichst viel Einweg-Plastik kaufen"], [0, 1, 2, 3],
   "Mit jeder Kaufentscheidung beeinflusst man, wie und wo produziert wird.")
calc("Eine Firma verkauft 30 % ihrer Produktion im Inland und den Rest ins Ausland. Wie viel Prozent ist der Exportanteil?", "70 %",
     "100 % − 30 % = 70 %.")
mc("Was bedeutet „Exportnation“ für Deutschland?", ["Ein großer Teil der Wirtschaftsleistung hängt vom Verkauf ins Ausland ab.",
   "Deutschland darf nichts importieren.", "Alle Waren werden im Inland verbraucht.", "Deutschland hat keine Handelspartner."], 0,
   "Bricht die Nachfrage im Ausland ein, spüren das deutsche Unternehmen und Beschäftigte stark.")
free("Erkläre am Beispiel eines Smartphones, was Globalisierung bedeutet.",
     "Die Rohstoffe für ein Smartphone werden in verschiedenen Ländern abgebaut, z. B. in Afrika und Südamerika. Bauteile wie Chips kommen aus Asien, entwickelt wird es vielleicht in den USA, "
     "zusammengebaut in China und verkauft weltweit, auch in Deutschland. Viele Länder sind über eine Lieferkette verbunden.",
     ["mehrere Länder / Produktionsschritte genannt", "Verflechtung oder Lieferkette erklärt"])
free("Beschreibe zwei Vorteile, die die Europäische Union für dich persönlich hat.",
     "Ich kann ohne Pass-Kontrolle in viele Nachbarländer reisen und dort mit Euro bezahlen. Später könnte ich mit Erasmus+ im Ausland studieren oder in einem anderen EU-Land arbeiten.",
     ["zwei konkrete Vorteile", "persönlicher Bezug"])
mc("Welches Land ist 2020 aus der EU ausgetreten?", ["Großbritannien (Vereinigtes Königreich)", "Frankreich", "Polen", "Österreich"], 0,
   "Der Austritt heißt „Brexit“. Seitdem gibt es wieder Zölle und Kontrollen im Handel mit Großbritannien.")
tf("Alle Mitgliedstaaten der EU haben den Euro als Währung.", False,
   "Falsch. Einige EU-Länder haben eigene Währungen, z. B. Polen (Złoty) und Schweden (Krone).")
mc("Welche Konjunkturphase ist typisch, wenn die Fabriken voll ausgelastet sind und die Preise stark steigen?", ["Hochkonjunktur (Boom)",
   "Tiefstand (Depression)", "Abschwung", "Aufschwung nach der Krise"], 0, "Die Nachfrage ist dann größer als die Produktionsmöglichkeiten, deshalb steigen die Preise.")
match("Ordne die Wirtschaftsbegriffe ihrer Bedeutung zu.", [["Rezession", "die Wirtschaftsleistung schrumpft"], ["Wachstum", "die Wirtschaftsleistung nimmt zu"],
                                  ["Inflation", "das Preisniveau steigt"]],
      "Diese Begriffe hört man oft in den Wirtschaftsnachrichten.")
short("Wie heißt die Phase im Konjunkturzyklus, die auf den Tiefstand folgt?", ["Aufschwung", "Expansion", "Erholung"],
      "Nach dem Tiefstand steigen Nachfrage und Produktion wieder an.")

# ------------------------------------------------------------------ Klasse 11/12: Soziale Marktwirtschaft und Zielbeziehungen
topic("sozmw_ziele")
mc("Wer gilt als Begründer des Begriffs „soziale Marktwirtschaft“?", ["Alfred Müller-Armack", "Karl Marx", "John Maynard Keynes", "Adam Smith"], 0,
   "Der Ökonom Alfred Müller-Armack prägte den Begriff. Ludwig Erhard setzte das Konzept als Wirtschaftsminister politisch um.")
mc("Welche Idee kennzeichnet die soziale Marktwirtschaft am besten?", ["Freier Wettbewerb am Markt, ergänzt durch sozialen Ausgleich des Staates",
   "Der Staat plant Produktion und Preise vollständig", "Der Staat greift niemals in den Markt ein", "Alle Unternehmen gehören der Allgemeinheit"], 0,
   "Die soziale Marktwirtschaft verbindet die Effizienz des Marktes mit sozialer Sicherheit und Gerechtigkeit.")
match("Ordne die Wirtschaftsordnung dem Merkmal zu.",
      [["Zentralverwaltungswirtschaft", "Ein staatlicher Plan legt Produktion und Preise fest"],
       ["freie Marktwirtschaft", "Angebot und Nachfrage steuern fast alles, der Staat hält sich zurück"],
       ["soziale Marktwirtschaft", "Marktsteuerung mit staatlichem Rahmen und sozialem Ausgleich"]],
      "Die soziale Marktwirtschaft liegt zwischen den beiden Extremen: Markt als Grundprinzip, aber mit Regeln und Sozialstaat.")
mc("Welcher Grundsatz zählt zu den Prinzipien der sozialen Marktwirtschaft?", ["Wettbewerb, gesichert durch staatliche Rahmenregeln",
   "staatliche Festpreise für alle Güter", "Verbot von Privateigentum an Produktionsmitteln", "Zuteilung von Arbeitsplätzen durch den Staat"], 0,
   "Der Staat setzt die Spielregeln (z. B. Kartellrecht), damit Wettbewerb funktioniert. Er plant aber nicht die Produktion.")
cloze("Der Staat setzt in der sozialen Marktwirtschaft die ___, schützt den ___ und sorgt für sozialen ___.",
      [["Rahmenbedingungen", "Rahmenordnung", "Spielregeln", "Regeln"], ["Wettbewerb"], ["Ausgleich", "Schutz"]],
      "Diese ordnungspolitische Aufgabe geht auf Walter Eucken und Müller-Armack zurück.")
match("Ordne das Grundgesetz-Prinzip der wirtschaftlichen Bedeutung zu.",
      [["Art. 14 GG", "Schutz des Eigentums"], ["Art. 12 GG", "Berufsfreiheit"], ["Art. 9 Abs. 3 GG", "Koalitionsfreiheit der Tarifparteien"],
       ["Art. 20 GG", "Sozialstaatsprinzip"]],
      "Das Grundgesetz nennt die soziale Marktwirtschaft nicht ausdrücklich, enthält aber ihre Bausteine.")
mc("Welche Bedeutung hat das Sozialstaatsprinzip (Art. 20 GG) für die Wirtschaft?", ["Der Staat soll für sozialen Ausgleich und soziale Sicherheit sorgen",
   "Der Staat soll alle Unternehmen führen", "Die Preise müssen für alle gleich sein", "Jeder Bürger erhält das gleiche Einkommen"], 0,
   "Das Sozialstaatsprinzip verpflichtet den Staat, soziale Gerechtigkeit zu fördern, z. B. durch Sozialversicherungen.")
tf("Das Grundgesetz schreibt die soziale Marktwirtschaft ausdrücklich als einzig zulässige Wirtschaftsordnung vor.", False,
   "Falsch. Das Grundgesetz ist wirtschaftspolitisch offen. Es gibt aber Rahmen vor: Eigentum, Berufsfreiheit, Sozialstaat.")
mc("Welche Aufgabe haben die Tarifparteien im Rahmen der Tarifautonomie?", ["Sie handeln Löhne und Arbeitsbedingungen ohne staatliche Vorgaben aus",
   "Sie legen die Steuersätze fest", "Sie bestimmen die Preise der Güter", "Sie überwachen die Geldmenge"], 0,
   "Gewerkschaften und Arbeitgeberverbände verhandeln Tarifverträge selbstständig. Das schützt Art. 9 Abs. 3 GG.")
short("Wie heißt die Freiheit, dass Gewerkschaften und Arbeitgeberverbände Löhne ohne Einmischung des Staates aushandeln?", ["Tarifautonomie"],
      "Tarifautonomie bedeutet, dass der Staat Löhne nicht vorschreibt, sondern die Tarifparteien verhandeln.")
mc("Was ist ein Mindestlohn?", ["eine gesetzliche Untergrenze für den Stundenlohn", "der durchschnittliche Lohn aller Beschäftigten",
   "der Lohn, den ein Tarifvertrag nie unterschreiten darf", "eine Zahlung des Staates an Arbeitslose"], 0,
   "In Deutschland gilt der gesetzliche Mindestlohn seit 2015. Eine Kommission schlägt Anpassungen vor.")
mc("Welche Aussage über Mindestlöhne ist ein typisches Argument der Befürworter?", ["Sie schützen Beschäftigte vor Löhnen, von denen man kaum leben kann",
   "Sie senken sicher die Arbeitskosten aller Unternehmen", "Sie erhöhen niemals die Preise", "Sie ersetzen alle Tarifverträge"], 0,
   "Befürworter betonen den Schutz vor Niedrigstlöhnen. Kritiker befürchten weniger Stellen für gering Qualifizierte.")
match("Ordne die Maßnahme der Beteiligung der Beschäftigten zu.",
      [["Betriebsrat", "betriebliche Mitbestimmung nach Betriebsverfassungsgesetz"], ["Gewinnbeteiligung", "Beschäftigte erhalten einen Teil des Gewinns"],
       ["Investivlohn", "Lohnanteil wird im Unternehmen als Kapitalbeteiligung angelegt"]],
      "Alle drei Instrumente sollen Beschäftigte stärker an Entscheidungen oder am Erfolg beteiligen.")
mc("Welche Aufgabe hat der Betriebsrat?", ["Er vertritt die Interessen der Belegschaft gegenüber der Unternehmensleitung",
   "Er bestimmt die Produktpreise", "Er prüft die Bilanz für das Finanzamt", "Er verhandelt die Tarifverträge mit dem Verband"], 0,
   "Der Betriebsrat wirkt bei sozialen und personellen Fragen im Betrieb mit. Tarifverträge schließen Gewerkschaften ab.")
mc("Welche vier Ziele nennt das Stabilitäts- und Wachstumsgesetz von 1967 (magisches Viereck)?",
   ["Preisniveaustabilität, hoher Beschäftigungsstand, außenwirtschaftliches Gleichgewicht, angemessenes Wachstum",
    "Preisniveaustabilität, Umweltschutz, Bildung, Verteilungsgerechtigkeit", "Vollbeschäftigung, Steuersenkung, Zollfreiheit, Exportüberschuss",
    "Wachstum, Staatsverschuldung, Inflation, Mindestlohn"], 0,
   "§ 1 StWG verpflichtet Bund und Länder zu diesen vier Zielen, die gleichzeitig kaum zu erreichen sind (daher „magisch“).")
match("Ordne dem Ziel des magischen Vierecks einen Indikator zu.",
      [["Preisniveaustabilität", "Inflationsrate"], ["hoher Beschäftigungsstand", "Arbeitslosenquote"], ["angemessenes Wachstum", "Veränderung des realen BIP"],
       ["außenwirtschaftliches Gleichgewicht", "Leistungsbilanzsaldo"]],
      "Zu jedem Ziel gehört eine Messgröße, an der man den Grad der Zielerreichung prüft.")
mc("Welche beiden Ziele kommen zum magischen Viereck hinzu, wenn man vom magischen Sechseck spricht?",
   ["gerechte Einkommens- und Vermögensverteilung sowie Umweltschutz", "Bildung und Gesundheit", "Steuergerechtigkeit und Zollfreiheit",
    "Exportüberschuss und Staatsverschuldung"], 0,
   "Das Sechseck ergänzt das Viereck um soziale (Verteilung) und ökologische Ziele (Umwelt, Nachhaltigkeit).")
tf("Das magische Sechseck ist im Stabilitäts- und Wachstumsgesetz in dieser Form als Gesetzesziel festgeschrieben.", False,
   "Falsch. Gesetzlich steht nur das magische Viereck im StWG. Verteilung und Umwelt wurden später als Ziele ergänzt.")
mc("Welche Inflationsrate strebt die Europäische Zentralbank mittelfristig an?", ["2 %", "0 %", "5 %", "10 %"], 0,
   "Die EZB versteht Preisniveaustabilität als mittelfristige Inflationsrate von 2 %. Ein kleiner Anstieg gilt als unschädlich.",
   "Es ist eine kleine positive Zahl.")
calc("Das Preisniveau stieg von 100 auf 103,5. Wie hoch ist die Inflationsrate?", "3,5 %", "(103,5 − 100) : 100 · 100 = 3,5 %.")
calc("In einem Land gibt es 2,4 Mio. Arbeitslose und 42 Mio. zivile Erwerbspersonen. Wie hoch ist die Arbeitslosenquote (auf eine Stelle nach dem Komma gerundet)?",
     "5,7 %", "2,4 : 42 · 100 = 5,71 … ≈ 5,7 %. Die Quote bezieht sich auf alle zivilen Erwerbspersonen.")
calc("Das reale BIP betrug im Vorjahr 3 000 Mrd. € und in diesem Jahr 3 060 Mrd. €. Wie hoch ist das Wirtschaftswachstum?", "2 %",
     "(3 060 − 3 000) : 3 000 · 100 = 2 %.")
calc("Ein Land exportiert Waren für 1 500 Mrd. € und importiert Waren für 1 380 Mrd. €. Wie hoch ist der Handelsbilanzsaldo?", "120 Mrd. €",
     "1 500 − 1 380 = 120 Mrd. € Überschuss. Die Handelsbilanz erfasst nur Waren.")
mc("Was gibt die Leistungsbilanz an?", ["Saldo aus Waren, Dienstleistungen, Primär- und Sekundäreinkommen mit dem Ausland",
   "nur die Einfuhr von Rohstoffen", "die Staatsschulden gegenüber dem Ausland", "die Geldmenge im Inland"], 0,
   "Die Leistungsbilanz umfasst Handels-, Dienstleistungs-, Primär- und Sekundäreinkommensbilanz. Sie ist Teil der Zahlungsbilanz.")
mc("Was versteht man unter „importierter Inflation“?", ["Preissteigerungen im Inland, die durch teurere Einfuhrgüter wie Energie entstehen",
   "Inflation, die der Staat selbst herbeiführt", "sinkende Preise durch billige Importe", "Inflation durch Lohnerhöhungen im Inland"], 0,
   "Steigen z. B. Öl- oder Gaspreise auf dem Weltmarkt, verteuern sich Produktion und Konsum im Inland, auch ohne inländische Ursache.")
match("Ordne die Art der Arbeitslosigkeit der Ursache zu.",
      [["konjunkturelle Arbeitslosigkeit", "schwache Gesamtnachfrage im Abschwung"], ["saisonale Arbeitslosigkeit", "wiederkehrende Schwankungen, z. B. im Baugewerbe im Winter"],
       ["strukturelle Arbeitslosigkeit", "Qualifikationen passen nicht zu den neuen Stellen"], ["friktionelle Arbeitslosigkeit", "kurze Suchzeit beim Stellenwechsel"]],
      "Die Ursache bestimmt die Politik: Konjunkturpolitik hilft bei konjunktureller, Qualifizierung eher bei struktureller Arbeitslosigkeit.")
mc("Was bedeutet Vollbeschäftigung in der Wirtschaftspolitik?", ["Eine geringe Arbeitslosigkeit, die nicht mit null gleichzusetzen ist",
   "Jeder Einwohner hat eine Stelle", "Alle Unternehmen sind voll ausgelastet", "Es gibt keinen Strukturwandel mehr"], 0,
   "Schon wegen Stellenwechsels und Suchzeiten gibt es immer etwas Arbeitslosigkeit. Man spricht von Vollbeschäftigung, wenn sie sehr niedrig ist.")
mc("Was bedeutet „Zielkonflikt“ zwischen zwei Wirtschaftszielen?", ["Das Erreichen des einen Ziels erschwert das andere",
   "Beide Ziele fördern sich gegenseitig", "Beide Ziele sind unabhängig voneinander", "Beide Ziele wurden bereits erreicht"], 0,
   "Bei einem Zielkonflikt (konkurrierende Beziehung) geht Fortschritt bei einem Ziel zulasten eines anderen.")
match("Ordne das Beispiel der Zielbeziehung zu.",
      [["Mehr Wachstum schafft meist mehr Beschäftigung", "Zielharmonie"], ["Mehr Wachstum belastet oft die Umwelt", "Zielkonflikt"],
       ["Die Preisniveaustabilität hängt kaum von der Verteilung ab", "Zielneutralität"]],
      "Zielbeziehungen können komplementär (harmonisch), konkurrierend (Konflikt) oder neutral sein.")
mc("Was zeigt die Phillips-Kurve in ihrer ursprünglichen Form?", ["einen kurzfristigen Zielkonflikt zwischen Inflation und Arbeitslosigkeit",
   "den Zusammenhang zwischen Zinsen und Sparen", "den Verlauf des Konjunkturzyklus", "die Verteilung der Einkommen"], 0,
   "Nach der Phillips-Kurve geht niedrigere Arbeitslosigkeit kurzfristig mit höherer Inflation einher. In den 1970ern (Stagflation) galt das nicht mehr.")
mc("Was bezeichnet man als Stagflation?", ["gleichzeitig stagnierendes Wachstum, hohe Arbeitslosigkeit und hohe Inflation",
   "starkes Wachstum bei sinkenden Preisen", "sinkende Preise und Vollbeschäftigung", "eine Hochkonjunktur mit Geldwertstabilität"], 0,
   "Stagflation (Stagnation + Inflation) widerlegt die einfache Phillips-Kurve und stellte die Politik vor ein Dilemma.")
mc("Welcher Zusammenhang beschreibt einen typischen Zielkonflikt im magischen Sechseck?", ["Wirtschaftswachstum und Umweltschutz",
   "Wirtschaftswachstum und hoher Beschäftigungsstand", "hoher Beschäftigungsstand und Steuereinnahmen", "Preisstabilität und Zinsniveau"], 0,
   "Mehr Produktion verbraucht meist mehr Ressourcen und Energie. Technischer Fortschritt kann den Konflikt abmildern.")
mc("Ein Land erzielt dauerhaft hohe Exportüberschüsse. Welches Ziel ist dann verletzt?", ["außenwirtschaftliches Gleichgewicht",
   "Preisniveaustabilität", "Umweltschutz", "Tarifautonomie"], 0,
   "Ausgeglichen bedeutet Exporte ≈ Importe. Dauerhafte Überschüsse bedeuten, dass das Land Forderungen im Ausland aufbaut, und belasten Handelspartner.")
tf("Ein hoher Exportüberschuss ist per se immer ein Erfolg, weil er das Ziel des außenwirtschaftlichen Gleichgewichts erfüllt.", False,
   "Falsch. Gleichgewicht heißt ausgeglichene Leistungsbilanz. Überschüsse wie Defizite können langfristig problematisch sein.")
mc("Was misst der Gini-Koeffizient?", ["die Ungleichheit der Einkommens- oder Vermögensverteilung", "die Höhe der Inflation",
   "die Zahl der Arbeitslosen", "die Höhe der Staatsschulden"], 0,
   "Der Gini-Koeffizient liegt zwischen 0 (alle gleich) und 1 (eine Person besitzt alles).")
mc("Ein Gini-Koeffizient von 0 bedeutet…", ["vollkommene Gleichverteilung", "extreme Ungleichheit", "hohe Arbeitslosigkeit", "kein Wirtschaftswachstum"], 0,
   "Bei 0 hätten alle genau gleich viel. Je näher der Wert an 1 liegt, desto ungleicher ist die Verteilung.")
mc("Was versteht man unter dem Subsidiaritätsprinzip?", ["Was der Einzelne oder eine kleine Gemeinschaft leisten kann, soll nicht der Staat übernehmen",
   "Der Staat übernimmt grundsätzlich alle Aufgaben", "Jeder erhält gleich viel Hilfe", "Hilfe erhält nur, wer vorher eingezahlt hat"], 0,
   "Der Staat soll erst helfen, wenn die Kräfte von Einzelnen und Familien nicht reichen („Hilfe zur Selbsthilfe“).")
match("Ordne das Prinzip der sozialen Sicherung zu.",
      [["Solidarprinzip", "Starke helfen Schwachen, Beiträge richten sich nach Einkommen"], ["Äquivalenzprinzip", "Leistung hängt von den eingezahlten Beiträgen ab"],
       ["Subsidiaritätsprinzip", "Eigenverantwortung hat Vorrang vor staatlicher Hilfe"]],
      "Die Sozialversicherungen mischen diese Prinzipien, z. B. Solidarprinzip in der Krankenversicherung und Äquivalenzprinzip in der Rente.")
mc("Welche Versicherung gehört NICHT zu den fünf Zweigen der gesetzlichen Sozialversicherung?", ["Hausratversicherung", "Rentenversicherung", "Pflegeversicherung",
   "Unfallversicherung"], 0,
   "Die fünf Zweige sind Kranken-, Pflege-, Renten-, Arbeitslosen- und Unfallversicherung. Hausrat ist eine private Versicherung.")
mc("Wie wird die gesetzliche Rentenversicherung hauptsächlich finanziert?", ["im Umlageverfahren: Die Beiträge der Erwerbstätigen zahlen die laufenden Renten",
   "durch Aktiengewinne eines Staatsfonds", "durch Spenden", "durch Zölle"], 0,
   "Das Umlageverfahren ist ein Generationenvertrag. Bei sinkender Zahl der Beitragszahler im Verhältnis zu den Rentnern entsteht Reformdruck.")
mc("Welches Problem verschärft der demografische Wandel für die gesetzliche Rente?", ["Weniger Beitragszahler müssen mehr Rentner finanzieren",
   "Es gibt zu viele junge Arbeitskräfte", "Die Beiträge sinken von selbst", "Die Inflation steigt automatisch"], 0,
   "Eine alternde Gesellschaft verschiebt das Verhältnis zwischen Beitragszahlern und Leistungsempfängern.")
mc("Welche Maßnahme ist mit der sozialen Marktwirtschaft NICHT vereinbar?", ["vollständige staatliche Planung aller Produktionsmengen",
   "Kartellkontrolle durch eine staatliche Behörde", "Tarifverträge zwischen Gewerkschaften und Arbeitgebern", "gesetzlicher Kündigungsschutz"], 0,
   "Zentrale Planung widerspricht dem Marktprinzip. Die anderen Beispiele gehören zur Rahmenordnung.")
mc("Welche Behörde schützt in Deutschland den Wettbewerb vor Kartellen und Missbrauch von Marktmacht?", ["Bundeskartellamt", "Bundesagentur für Arbeit",
   "Statistisches Bundesamt", "Bundesrechnungshof"], 0,
   "Das Bundeskartellamt prüft Kartelle, Fusionen und Marktmissbrauch nach dem Gesetz gegen Wettbewerbsbeschränkungen (GWB).")
cloze("Zielkonflikte nennt man auch ___ Zielbeziehungen, Zielharmonien nennt man ___ Zielbeziehungen.",
      [["konkurrierende", "konkurrierend"], ["komplementäre", "komplementär"]],
      "Konkurrierende Ziele behindern sich, komplementäre Ziele fördern sich gegenseitig.")
order("Bringe die Schritte einer Zielanalyse in sinnvolle Reihenfolge.",
      ["Indikator für das Ziel auswählen", "aktuelle Daten ermitteln", "Daten mit dem Zielwert vergleichen", "Zielerreichungsgrad beurteilen"],
      "Erst misst man mit passenden Kennzahlen, dann vergleicht man mit der Zielmarke und beurteilt, ob das Ziel erreicht ist.")
mc("In einem Jahr steigen Löhne stärker als die Produktivität. Welche Folge ist wahrscheinlich?", ["Die Stückkosten steigen, was Preissteigerungen begünstigen kann",
   "Die Preise sinken automatisch", "Die Arbeitslosigkeit sinkt immer", "Das Wachstum steigt immer"], 0,
   "Steigen die Löhne schneller als die Produktivität, werden Produkte pro Stück teurer. Unternehmen können das über Preise weitergeben.")
tf("Zwischen hohem Beschäftigungsstand und hohem Wachstum besteht meist eine komplementäre Zielbeziehung.", True,
   "Richtig. Mehr Produktion braucht meist mehr Arbeitskräfte, deshalb fördern sich beide Ziele in der Regel.")
tf("Ein Ziel des magischen Vierecks kann man unabhängig von den anderen immer ohne Nebenwirkungen erreichen.", False,
   "Falsch. Die Ziele beeinflussen sich. Deshalb heißt das Viereck „magisch“: Alle vier gleichzeitig zu erreichen, ist sehr schwierig.")
mc("Welche Maßnahme dient vor allem dem Ziel einer gerechteren Einkommensverteilung?", ["ein progressiver Einkommensteuertarif", "ein Importzoll auf Autos",
   "die Senkung der Leitzinsen", "ein Exportförderprogramm"], 0,
   "Bei der Progression steigt der Steuersatz mit dem Einkommen. Wer mehr verdient, trägt anteilig mehr bei.")
mc("Welches Beispiel zeigt eine Transferleistung des Staates?", ["Bürgergeld", "Bezahlung eines Lehrers", "Kauf eines Dienstwagens", "Bau einer Straße"], 0,
   "Transferleistungen sind staatliche Zahlungen ohne direkte Gegenleistung, z. B. Kindergeld, Wohngeld, Bürgergeld.")
free("Erläutere am Beispiel von Wachstum und Umweltschutz, wie ein Zielkonflikt entsteht und wie er sich abschwächen lässt.",
     "Mehr Wachstum bedeutet meist mehr Produktion, Energie- und Rohstoffverbrauch und damit mehr Emissionen. Der Konflikt lässt sich abschwächen durch Effizienz, erneuerbare "
     "Energien, Recycling und Preise für Umweltschäden (z. B. CO2-Preis). So kann die Wirtschaft wachsen, ohne dass Umweltbelastung im gleichen Maß zunimmt.",
     ["Zielkonflikt Wachstum – Umwelt erklärt", "mindestens eine Lösung (Effizienz, CO2-Preis, Technik) genannt"])

# ------------------------------------------------------------------ Klasse 11/12: Strukturwandel, Marktversagen, Nachhaltigkeit
topic("marktversagen")
mc("Was bedeutet Strukturwandel in der Volkswirtschaft?", ["dauerhafte Verschiebung der Anteile von Branchen, Berufen oder Regionen an der Wirtschaft",
   "kurzfristige Schwankungen der Nachfrage im Jahresverlauf", "der Wechsel der Regierung", "ein Anstieg des Preisniveaus"], 0,
   "Strukturwandel ist ein langfristiger Prozess, bei dem sich die Zusammensetzung der Wirtschaft ändert, z. B. von der Industrie zu Dienstleistungen.")
match("Ordne den Wirtschaftssektor dem Beispiel zu.",
      [["Primärer Sektor", "Landwirtschaft und Bergbau"], ["Sekundärer Sektor", "Maschinenbau und Bauwesen"], ["Tertiärer Sektor", "Banken, Handel und Pflege"]],
      "Die Drei-Sektoren-Hypothese beschreibt die Verschiebung von Landwirtschaft über Industrie hin zu Dienstleistungen.")
mc("Welche Aussage beschreibt den sektoralen Strukturwandel in Deutschland am besten?", ["Der Anteil der Dienstleistungen an Wertschöpfung und Beschäftigung steigt",
   "Der Anteil der Landwirtschaft an der Beschäftigung steigt stark", "Die Industrie ist inzwischen verschwunden", "Es gibt nur noch Beschäftigung im Bergbau"], 0,
   "Die Tertiarisierung bedeutet, dass der Dienstleistungssektor in entwickelten Volkswirtschaften den größten Anteil hat.")
match("Ordne die Form des Strukturwandels dem Beispiel zu.",
      [["sektoraler Wandel", "Beschäftigung wandert von der Industrie in die Dienstleistungen"],
       ["intrasektoraler Wandel", "Innerhalb der Industrie lösen Elektroautos Verbrenner ab"],
       ["regionaler Wandel", "Ein Kohlerevier verliert Arbeitsplätze, eine Metropolregion gewinnt"]],
      "Strukturwandel zeigt sich zwischen Sektoren, innerhalb eines Sektors und zwischen Regionen.")
mc("Welche Ursache des Strukturwandels wird durch den Satz beschrieben: „Immer mehr Aufgaben übernehmen Algorithmen und Roboter“?",
   ["technischer Fortschritt und Digitalisierung", "demografischer Wandel", "Änderung der Währungsparität", "saisonale Schwankungen"], 0,
   "Technischer Fortschritt verändert Produktionsverfahren, Berufe und Qualifikationsanforderungen.")
mc("Welche Entwicklung zählt zu den Ursachen des Strukturwandels?", ["Globalisierung und veränderte Weltmarktpreise", "ein saisonaler Anstieg der Nachfrage im Dezember",
   "eine einmalige Preiserhöhung bei Brot", "ein verlängerter Ferienzeitraum"], 0,
   "Ursachen sind u. a. technischer Fortschritt, Globalisierung, veränderte Nachfrage, Demografie und Klimapolitik.")
mc("Der Kohleausstieg verändert eine Region wirtschaftlich stark. Welche Strukturpolitik ist sinnvoll?", ["Förderung neuer Branchen, Qualifizierung und Infrastruktur",
   "Verbot jeder Weiterbildung", "dauerhafte Stilllegung der Region", "Preisfestsetzung für Kohle"], 0,
   "Strukturpolitik hilft Regionen beim Übergang, z. B. mit Ansiedlung neuer Betriebe, Weiterbildung und Verkehrsanbindung.")
mc("Was bezeichnet strukturelle Arbeitslosigkeit?", ["Arbeitslosigkeit, weil Qualifikationen oder Wohnort nicht zu den vorhandenen Stellen passen",
   "Arbeitslosigkeit im Winter", "Arbeitslosigkeit durch einen kurzen Jobwechsel", "Arbeitslosigkeit, weil die Nachfrage kurzfristig sinkt"], 0,
   "Beim Strukturwandel entstehen neue Stellen, die andere Qualifikationen verlangen als die verschwundenen. Weiterbildung ist ein Gegenmittel.")
mc("Welche Maßnahme der Strukturpolitik setzt am Angebot von Arbeit an?", ["Umschulung und Weiterbildung", "Senkung des Leitzinses", "ein Zoll auf Importstahl",
   "ein Preisstopp für Energie"], 0,
   "Weiterbildung verbessert die Qualifikation und die Chancen, zu neuen Stellen zu wechseln.")
mc("Was ist das Hauptziel von Strukturpolitik?", ["Anpassung der Wirtschaft an langfristige Veränderungen erleichtern",
   "kurzfristig Konjunkturschwankungen glätten", "die Geldmenge begrenzen", "die Importe verbieten"], 0,
   "Konjunkturpolitik bekämpft kurzfristige Schwankungen, Strukturpolitik begleitet langfristigen Wandel.")
tf("Strukturwandel ist ein kurzfristiges Phänomen, das innerhalb eines Quartals abgeschlossen ist.", False,
   "Falsch. Strukturwandel wirkt über Jahre und Jahrzehnte und unterscheidet sich damit von konjunkturellen Schwankungen.")
mc("Welcher demografische Trend wirkt sich auf Branchen wie Pflege und Gesundheit aus?", ["Alterung der Bevölkerung", "stark steigende Geburtenzahlen",
   "sinkende Lebenserwartung", "abnehmende Zahl der Rentner"], 0,
   "Eine ältere Bevölkerung fragt mehr Gesundheits- und Pflegeleistungen nach, was zu sektoralen Verschiebungen führt.")
mc("Was versteht man unter Marktversagen?", ["Der Markt liefert aus gesellschaftlicher Sicht kein gutes Ergebnis, z. B. bei öffentlichen Gütern",
   "Ein Unternehmen macht Verluste", "Die Preise steigen einmal", "Der Staat erhebt Steuern"], 0,
   "Marktversagen heißt, dass freie Märkte Ressourcen nicht effizient oder gerecht verteilen. Das kann staatliche Eingriffe begründen.")
match("Ordne den Grund des Marktversagens dem Beispiel zu.",
      [["externe Effekte", "Eine Fabrik verschmutzt die Luft, ohne dafür zu zahlen"], ["öffentliche Güter", "Straßenbeleuchtung nützt allen, niemand kann ausgeschlossen werden"],
       ["Marktmacht", "Ein Monopolist kann überhöhte Preise verlangen"], ["asymmetrische Information", "Der Verkäufer eines Gebrauchtwagens kennt Mängel besser als der Käufer"]],
      "Jede dieser Ursachen verhindert, dass der Markt allein ein gesellschaftlich gutes Ergebnis erzeugt.")
mc("Was sind externe Effekte?", ["Auswirkungen wirtschaftlichen Handelns auf Dritte, die nicht über den Preis ausgeglichen werden",
   "Preissteigerungen im Ausland", "Gewinne eines Unternehmens im Ausland", "Steuern auf Importe"], 0,
   "Externe Effekte entstehen, wenn Kosten (negativ) oder Nutzen (positiv) bei Unbeteiligten anfallen, ohne dass dafür bezahlt wird.")
match("Ordne das Beispiel dem externen Effekt zu.",
      [["Abgase einer Fabrik belasten Anwohner", "negativer externer Effekt"], ["Ein Imker bestäubt nebenbei die Obstbäume des Nachbarn", "positiver externer Effekt"],
       ["Eine Bäckerei verkauft Brötchen an Kunden", "kein externer Effekt"]],
      "Beim Kauf von Brötchen zahlt der Kunde den Preis, Dritte sind nicht betroffen.")
mc("Warum ist ein negativer externer Effekt aus Sicht der Volkswirtschaft problematisch?", ["Der Verursacher trägt nicht alle Kosten, deshalb wird zu viel produziert",
   "Der Verursacher zahlt zu hohe Kosten", "Die Preise sinken immer", "Es gibt weniger Wettbewerb"], 0,
   "Die gesellschaftlichen Kosten sind höher als die privaten. Die Produktion liegt über dem gesellschaftlich besten Niveau.")
mc("Was bedeutet „Internalisierung externer Effekte“?", ["Die Kosten werden dem Verursacher zugerechnet, z. B. über Steuern oder Zertifikate",
   "Der Staat verbietet jede Produktion", "Die Kosten werden auf andere verteilt", "Die Kosten werden aus dem Ausland bezahlt"], 0,
   "Internalisierung heißt, dass der Verursacher die externen Kosten in seine Entscheidung einbezieht (Verursacherprinzip).")
match("Ordne das umweltpolitische Instrument der Beschreibung zu.",
      [["Ordnungsrecht (Verbote, Grenzwerte)", "Der Staat schreibt ein Verhalten verbindlich vor"], ["Steuer oder Abgabe", "Umweltschäden erhalten einen Preis"],
       ["Zertifikatehandel", "Die Menge der Emissionen wird begrenzt, Rechte können gehandelt werden"], ["Subvention", "Der Staat fördert umweltfreundliches Verhalten finanziell"]],
      "Der Staat kann über Gebote, Preise, Mengen oder Anreize steuern.")
mc("Wie funktioniert der europäische Emissionshandel (EU-ETS) im Grundsatz?", ["Eine Obergrenze für Emissionen wird festgelegt, Unternehmen handeln Zertifikate",
   "Der Staat verbietet allen Unternehmen jegliche Emissionen", "Jedes Unternehmen darf unbegrenzt ausstoßen, wenn es Steuern zahlt", "Nur Privathaushalte nehmen am Handel teil"], 0,
   "Die Gesamtmenge ist begrenzt (Cap). Wer weniger ausstößt, kann Zertifikate verkaufen (Trade). So entsteht ein Preis für Emissionen.")
mc("Welches Prinzip besagt, dass der Verursacher von Umweltschäden die Kosten tragen soll?", ["Verursacherprinzip", "Gemeinlastprinzip", "Äquivalenzprinzip", "Subsidiaritätsprinzip"], 0,
   "Das Verursacherprinzip ist ein Grundsatz der Umweltpolitik. Beim Gemeinlastprinzip zahlt die Allgemeinheit.")
mc("Welcher Vorschlag für den Klimaschutz ist ein marktwirtschaftliches Instrument?", ["ein CO2-Preis", "ein Verbot aller Autos", "eine feste Produktionsquote für jedes Werk",
   "die Verstaatlichung der Industrie"], 0,
   "Ein CO2-Preis nutzt Preissignale. Unternehmen und Haushalte entscheiden selbst, wie sie Emissionen vermeiden.")
mc("Was kennzeichnet ein öffentliches Gut?", ["Niemand kann von der Nutzung ausgeschlossen werden und die Nutzung durch einen mindert den Nutzen anderer nicht",
   "Es wird nur von Behörden hergestellt", "Es hat immer einen hohen Preis", "Es ist knapp und nur für Zahlende verfügbar"], 0,
   "Merkmale: Nichtausschließbarkeit und Nichtrivalität. Beispiele sind Landesverteidigung und Deichschutz.")
mc("Warum bietet der Markt öffentliche Güter oft nicht ausreichend an?", ["Wer nicht zahlt, kann trotzdem nutzen (Trittbrettfahrer), deshalb lohnt sich der Verkauf kaum",
   "Weil öffentliche Güter zu billig sind", "Weil der Staat sie verbietet", "Weil niemand sie nutzen möchte"], 0,
   "Das Trittbrettfahrer-Problem: Jeder hofft, dass andere zahlen. Der Staat finanziert solche Güter daher über Steuern.")
short("Wie nennt man Personen, die ein Gut nutzen, ohne sich an den Kosten zu beteiligen?", ["Trittbrettfahrer", "Trittbrettfahrer-Problem", "Schwarzfahrer"],
      "Beim Trittbrettfahrer-Problem sinkt die Zahlungsbereitschaft, weil man auch ohne Zahlung profitiert.")
match("Ordne das Gut der Kategorie zu.",
      [["Leuchtturm", "öffentliches Gut"], ["Eintrittskarte für ein Konzert", "privates Gut"], ["frei zugänglicher Fischbestand im Meer", "Allmendegut (Gemeingut)"]],
      "Öffentliche Güter: nicht ausschließbar, nicht rival. Allmendegüter sind nicht ausschließbar, aber rival.")
mc("Was beschreibt die „Tragik der Allmende“?", ["Eine frei zugängliche, begrenzte Ressource wird durch Übernutzung zerstört",
   "Ein Staat besitzt zu viel Land", "Ein Gut wird zu teuer verkauft", "Eine Steuer wird nicht gezahlt"], 0,
   "Jeder Einzelne profitiert von der Nutzung, die Kosten der Erschöpfung tragen alle. Beispiel: Überfischung der Meere.")
mc("Wann liegt asymmetrische Information vor?", ["Eine Marktseite weiß mehr über das Gut als die andere", "Alle Beteiligten kennen alle Fakten",
   "Beide Seiten haben gleich viel Geld", "Der Staat gibt Informationen vor"], 0,
   "Bei asymmetrischer Information kann es zu Fehlentscheidungen kommen. Beispiel: „Zitronen“ auf dem Gebrauchtwagenmarkt.")
mc("Welche Maßnahme kann Informationsvorsprünge von Anbietern verringern?", ["Pflichtangaben und Kennzeichnung, z. B. das EU-Energielabel", "ein Verbot der Werbung",
   "höhere Preise für alle", "Abschaffung des Verbraucherschutzes"], 0,
   "Informationspflichten helfen Käufern, Qualität und Folgen einzuschätzen.")
mc("Ein Monopolist verlangt überhöhte Preise. Welche Reaktion des Staates ist typisch?", ["Kartell- und Wettbewerbsrecht, Missbrauchsaufsicht",
   "Senkung der Einkommensteuer", "Erhöhung des Mindestlohns", "Erhöhung der Leitzinsen"], 0,
   "Das Bundeskartellamt kann Missbrauch von Marktmacht untersagen und Fusionen prüfen.")
tf("Der Staat sollte nach der Idee der sozialen Marktwirtschaft bei jedem Marktergebnis eingreifen.", False,
   "Falsch. Eingriffe brauchen eine Begründung (z. B. Marktversagen). Staatsversagen und Bürokratiekosten sind ebenfalls zu bedenken.")
mc("Was versteht man unter Staatsversagen?", ["Staatliche Eingriffe führen zu schlechteren Ergebnissen als der Markt", "Der Staat ist zahlungsunfähig",
   "Der Staat verbietet den Markt", "Ein Land verliert seinen Wahlen"], 0,
   "Staatsversagen: Eingriffe können durch Fehlinformation, Bürokratie oder Lobbyeinfluss Probleme verschärfen statt lösen.")
mc("Welche drei Dimensionen umfasst nachhaltige Entwicklung im „Drei-Säulen-Modell“?", ["Ökologie, Ökonomie, Soziales", "Politik, Recht, Religion",
   "Industrie, Handel, Landwirtschaft", "Export, Import, Binnenmarkt"], 0,
   "Nachhaltigkeit verlangt, ökologische, ökonomische und soziale Ziele gemeinsam zu betrachten.")
mc("Welche Aussage beschreibt starke Nachhaltigkeit am besten?", ["Natürliches Kapital lässt sich nicht beliebig durch künstliches Kapital ersetzen",
   "Natur kann immer durch Technik ersetzt werden", "Wachstum geht stets vor", "Umweltschutz ist nur Aufgabe der Privathaushalte"], 0,
   "Bei starker Nachhaltigkeit gelten ökologische Grenzen, die nicht durch mehr Sachkapital ausgeglichen werden dürfen.")
mc("Welche Aussage über das Konzept der Nachhaltigkeit nach dem Brundtland-Bericht von 1987 stimmt?", ["Die Bedürfnisse der Gegenwart sollen befriedigt werden, ohne die Chancen künftiger Generationen zu gefährden",
   "Nur die heutige Generation zählt", "Wachstum ist verboten", "Die Natur hat keinen Wert"], 0,
   "Das ist die klassische Definition nachhaltiger Entwicklung.")
mc("Welche Vorschrift im Grundgesetz verpflichtet den Staat zum Schutz der natürlichen Lebensgrundlagen?", ["Art. 20a GG", "Art. 1 GG", "Art. 12 GG", "Art. 14 GG"], 0,
   "Art. 20a GG enthält das Staatsziel Umweltschutz, auch in Verantwortung für künftige Generationen.")
tf("Umweltbewusstsein und tatsächliches Umweltverhalten stimmen bei vielen Menschen nicht vollständig überein.", True,
   "Richtig. Das nennt man Bewusstsein-Verhalten-Lücke: Man hält Umweltschutz für wichtig, handelt aber aus Bequemlichkeit oder Preisgründen anders.")
mc("Welcher Grund erklärt häufig die Diskrepanz zwischen Umweltbewusstsein und -verhalten?", ["Nachhaltige Alternativen sind oft teurer oder aufwendiger",
   "Menschen kennen keinen einzigen Umweltbegriff", "Es gibt keine nachhaltigen Produkte", "Der Staat verbietet nachhaltiges Verhalten"], 0,
   "Kosten, Gewohnheit und fehlende Information spielen eine Rolle. Politik kann durch Preise und Rahmen unterstützen.")
mc("Was beschreibt der Begriff „Rebound-Effekt“?", ["Effizienzgewinne werden durch mehr Nutzung teilweise oder ganz aufgezehrt",
   "Preise sinken bei steigender Nachfrage", "Ein Unternehmen verlässt den Markt", "Der Staat senkt Steuern"], 0,
   "Beispiel: Ein sparsameres Auto wird häufiger genutzt. Die Einsparung fällt kleiner aus als erwartet.")
match("Ordne den Nachhaltigkeitsbegriff der Beschreibung zu.",
      [["Kreislaufwirtschaft", "Rohstoffe werden möglichst lange genutzt, wiederverwendet und recycelt"], ["Lineare Wirtschaft", "herstellen, nutzen, wegwerfen"],
       ["Ökologischer Fußabdruck", "Maß für die beanspruchte Fläche und Ressourcen"]],
      "Die Kreislaufwirtschaft soll Abfälle vermeiden und Rohstoffe schonen.")
mc("Welche Folge hat ein steigender CO2-Preis typischerweise für Anbieter mit hohen Emissionen?", ["Ihre Kosten steigen und es lohnt sich mehr, Emissionen zu senken",
   "Ihre Kosten sinken", "Sie erhalten automatisch Subventionen", "Der Wettbewerb verschwindet"], 0,
   "Der Preis macht Emissionen kostspielig und setzt Anreize für klimafreundliche Technik.")
mc("Welcher Einwand wird gegen einen alleinigen nationalen CO2-Preis oft vorgebracht?", ["Produktion könnte ins Ausland verlagert werden (Carbon Leakage)",
   "Er senkt die Emissionen immer vollständig", "Er erhöht die Exporte stark", "Er ist rechtlich verboten"], 0,
   "Carbon Leakage: Unternehmen weichen in Länder mit niedrigeren Klimaauflagen aus. Deshalb gibt es Ausgleichsmechanismen wie den CO2-Grenzausgleich der EU.")
cloze("Ein ___ externer Effekt verursacht Kosten für Dritte, ein ___ externer Effekt bringt Dritten Nutzen.",
      [["negativer", "negativ"], ["positiver", "positiv"]], "Beispiele: Lärm bzw. Bildung, von der auch andere profitieren.")
cloze("Wirtschaftspolitik soll bei Marktversagen durch Regeln, ___ oder Subventionen eingreifen, ohne den ___ auszuschalten.",
      [["Steuern", "Abgaben"], ["Wettbewerb", "Markt"]], "Marktkonforme Instrumente (Preise, Steuern) nutzen den Markt und setzen trotzdem Grenzen.")
order("Bringe die Schritte der Internalisierung eines externen Effekts in sinnvolle Reihenfolge.",
      ["externen Schaden erkennen und bewerten", "Instrument auswählen (z. B. Steuer)", "Instrument umsetzen", "Wirkung überprüfen und anpassen"],
      "Erst Ursache und Schaden erfassen, dann ein Instrument einführen und nach der Wirkung nachsteuern.")
tf("Ein Zertifikatehandel legt eine Menge fest, eine Steuer legt dagegen einen Preis fest.", True,
   "Richtig. Beim Handel steuert man die Menge, der Preis bildet sich am Markt. Bei der Steuer ist der Preis vorgegeben, die Menge ergibt sich.")
tf("Subventionen für Solarstrom sind ein Beispiel für die Förderung positiver externer Effekte.", True,
   "Richtig. Saubere Energie nützt der Allgemeinheit (weniger Emissionen). Förderung soll das Angebot erhöhen.")
mc("Welche staatliche Maßnahme fördert positive externe Effekte der Bildung?", ["staatlich finanzierte Schulen und Hochschulen", "Verbot des Studiums",
   "höhere Preise für Bücher", "Abschaffung der Schulpflicht"], 0,
   "Bildung nützt auch Dritten (bessere Gesellschaft, mehr Innovation). Ohne staatliche Förderung gäbe es zu wenig davon.")
free("Beurteile, ob ein CO2-Preis oder ein Verbot von Verbrennungsmotoren besser geeignet ist, um Emissionen im Verkehr zu senken. Nenne Vorteile und Nachteile.",
     "CO2-Preis: nutzt Preissignale, Verbraucher und Firmen wählen die günstigste Vermeidung; Nachteil: soziale Härten, Wirkung unsicher. Verbot: klare, sichere Wirkung; Nachteil: "
     "wenig Flexibilität, Technologie wird vorgegeben. Abwägung: oft Kombination mit sozialem Ausgleich.",
     ["mindestens ein Vorteil und ein Nachteil je Instrument", "begründetes Urteil oder Kombination"])

# ------------------------------------------------------------------ Klasse 11/12: Kreislaufmodell, BIP, Multiplikator
topic("kreislauf_bip")
mc("Welche fünf Sektoren umfasst das Kreislaufmodell einer offenen Volkswirtschaft?", ["private Haushalte, Unternehmen, Staat, Banken (Vermögensänderung), Ausland",
   "Landwirtschaft, Industrie, Handel, Verkehr, Bildung", "Konsum, Sparen, Steuern, Zinsen, Export", "Erzeuger, Verbraucher, Händler, Lieferanten, Kunden"], 0,
   "Im 5-Sektoren-Modell kommen zum einfachen Kreislauf (Haushalte, Unternehmen) der Staat, die Vermögensänderung (Banken) und das Ausland hinzu.")
match("Ordne den Strom im Kreislauf dem Beispiel zu.",
      [["Güterstrom", "Unternehmen liefern Waren an Haushalte"], ["Geldstrom", "Haushalte zahlen für die Waren"],
       ["Faktorleistung", "Haushalte stellen Arbeit zur Verfügung"], ["Faktoreinkommen", "Unternehmen zahlen Löhne an Haushalte"]],
      "Jedem Güterstrom steht ein gegenläufiger Geldstrom gegenüber.")
mc("Was fließt im Kreislauf von den Unternehmen zu den Haushalten?", ["Löhne, Gehälter, Zinsen und Gewinnausschüttungen", "Konsumausgaben", "Steuern", "Spareinlagen"], 0,
   "Unternehmen entlohnen die Produktionsfaktoren, die Haushalte zur Verfügung stellen (Arbeit, Kapital, Boden). Haushalte geben das Einkommen für Konsum aus.")
mc("Wie lautet die Verwendungsgleichung des BIP in einer offenen Volkswirtschaft?", ["BIP = Konsum + Investitionen + Staatsausgaben + Außenbeitrag",
   "BIP = Löhne + Gewinne − Steuern", "BIP = Exporte + Importe", "BIP = Sparen − Konsum"], 0,
   "Y = C + I + G + (X − M). Der Außenbeitrag ist die Differenz aus Exporten und Importen.")
short("Wie nennt man die Differenz aus Exporten und Importen von Waren und Dienstleistungen?", ["Außenbeitrag", "Nettoexporte", "Exportüberschuss"],
      "Ein positiver Außenbeitrag erhöht das BIP, ein negativer senkt es.")
calc("Konsum 1 800 Mrd. €, Investitionen 600 Mrd. €, Staatsausgaben 700 Mrd. €, Exporte 1 100 Mrd. €, Importe 1 000 Mrd. €. Wie hoch ist das BIP (Verwendungsseite)?",
     "3200 Mrd. €", "1 800 + 600 + 700 + (1 100 − 1 000) = 3 200 Mrd. €.", "Außenbeitrag nicht vergessen.")
calc("Das BIP beträgt 3 400 Mrd. €, Konsum 1 900 Mrd. €, Staatsausgaben 750 Mrd. €, Investitionen 650 Mrd. €. Wie hoch ist der Außenbeitrag?", "100 Mrd. €",
     "Außenbeitrag = BIP − C − I − G = 3 400 − 1 900 − 650 − 750 = 100 Mrd. €.")
mc("Wofür steht BIP?", ["Bruttoinlandsprodukt", "Bundesinvestitionsprogramm", "Basisinflationspunkt", "Bilanzierter Inlandspreis"], 0,
   "Das BIP misst den Wert aller in einem Land in einem Zeitraum hergestellten Waren und Dienstleistungen (ohne Vorleistungen).")
mc("Warum werden Vorleistungen beim BIP herausgerechnet?", ["Damit nichts doppelt gezählt wird", "Weil sie nichts kosten", "Weil sie nur im Ausland entstehen",
   "Weil Vorleistungen keinen Wert haben"], 0,
   "Vorleistungen (z. B. Mehl für Brot) stecken im Wert des Endprodukts schon drin. Würde man sie addieren, entstünde eine Doppelzählung.")
calc("Ein Bäcker verkauft Brot im Wert von 80 000 €. Er hat Mehl und andere Vorleistungen für 30 000 € gekauft. Wie hoch ist seine Bruttowertschöpfung?", "50000 €",
     "Bruttowertschöpfung = Produktionswert − Vorleistungen = 80 000 − 30 000 = 50 000 €.")
match("Ordne die BIP-Berechnung der Sicht zu.",
      [["Entstehungsrechnung", "Wertschöpfung der Wirtschaftsbereiche"], ["Verwendungsrechnung", "Konsum, Investitionen, Staat, Außenbeitrag"],
       ["Verteilungsrechnung", "Arbeitnehmerentgelte sowie Unternehmens- und Vermögenseinkommen"]],
      "Die drei Rechnungen führen (theoretisch) zum gleichen BIP: Was entsteht, wird verwendet und als Einkommen verteilt.")
mc("Welche Aussage zu den drei Berechnungsarten des BIP stimmt?", ["Sie müssen im Prinzip zum gleichen Ergebnis führen", "Sie liefern völlig verschiedene Werte",
   "Nur die Entstehungsrechnung ist erlaubt", "Die Verteilungsrechnung ignoriert Einkommen"], 0,
   "Die Volkswirtschaftliche Gesamtrechnung stellt sicher, dass Entstehung, Verwendung und Verteilung konsistent sind.")
mc("Was unterscheidet das nominale vom realen BIP?", ["Das reale BIP ist um Preisänderungen bereinigt", "Das nominale BIP ist um Preisänderungen bereinigt",
   "Das reale BIP enthält nur Exporte", "Es gibt keinen Unterschied"], 0,
   "Nominal wird zu aktuellen Preisen gerechnet, real zu konstanten Preisen eines Basisjahres. Wachstumsraten betrachtet man real.")
calc("Das nominale BIP beträgt 3 150 Mrd. €, der Preisindex 105 (Basisjahr = 100). Wie hoch ist das reale BIP?", "3000 Mrd. €",
     "Reales BIP = nominales BIP : Preisindex · 100 = 3 150 : 105 · 100 = 3 000 Mrd. €.")
calc("Das nominale BIP steigt um 6 %, die Preise steigen um 4 %. Wie stark wächst das reale BIP ungefähr (in Prozentpunkten gerundet)?", "2 %",
     "Näherung: reales Wachstum ≈ nominales Wachstum − Inflationsrate = 6 − 4 = 2 %.")
calc("Das BIP einer Volkswirtschaft beträgt 3 600 Mrd. €, die Einwohnerzahl 80 Mio. Wie hoch ist das BIP pro Kopf?", "45000 €",
     "3 600 000 Mio. € : 80 Mio. = 45 000 € je Einwohner.")
mc("Welche Schwäche hat das BIP als Wohlstandsmaß?", ["Unbezahlte Arbeit, Schattenwirtschaft und Umweltschäden werden nicht richtig erfasst",
   "Es misst nur den Konsum der Reichen", "Es enthält keinerlei Dienstleistungen", "Es wird nur alle zehn Jahre berechnet"], 0,
   "Hausarbeit, Ehrenamt und Umweltzerstörung spiegeln sich nicht oder verzerrt wider. Auch Verteilung und Lebensqualität fehlen.")
mc("Welcher Vorgang erhöht das BIP, obwohl er den Wohlstand nicht unbedingt verbessert?", ["Aufräumarbeiten nach einer Naturkatastrophe", "ein Spaziergang im Park",
   "unbezahlte Pflege von Angehörigen", "ein Tauschgeschäft unter Nachbarn ohne Geld"], 0,
   "Reparaturen und Aufräumen werden als Produktion gezählt, ersetzen aber nur Zerstörtes. Das BIP unterscheidet nicht zwischen „nützlich“ und „schädlich“.")
mc("Was ist der Unterschied zwischen Bruttoinlandsprodukt und Bruttonationaleinkommen (BNE)?", ["Das BNE ist das BIP plus Saldo der Primäreinkommen mit dem Ausland",
   "Das BNE ist immer kleiner als das BIP", "Das BNE enthält keine Exporte", "Es gibt keinen Unterschied"], 0,
   "BIP: wo produziert wird (Inlandskonzept). BNE: wem das Einkommen zufließt (Inländerkonzept).")
mc("Wie wird das Nettonationaleinkommen aus dem BNE berechnet?", ["BNE minus Abschreibungen", "BNE plus Abschreibungen", "BNE minus Exporte", "BNE plus Importe"], 0,
   "Abschreibungen sind der Wertverlust des Kapitalstocks. Das Nettonationaleinkommen zeigt, was nach Ersatz des Verschleißes bleibt.")
mc("Was bezeichnet das Volkseinkommen?", ["die Summe aller Einkommen aus Arbeit, Unternehmertätigkeit und Vermögen der Inländer",
   "das Einkommen des Staates", "die Summe aller Kredite", "das Vermögen aller Haushalte"], 0,
   "Das Volkseinkommen besteht aus Arbeitnehmerentgelt und Unternehmens- und Vermögenseinkommen.")
mc("Was gehört zu den Bruttoinvestitionen?", ["Neuinvestitionen und Ersatzinvestitionen", "nur Spareinlagen", "Konsumausgaben der Haushalte", "Staatliche Transferleistungen"], 0,
   "Bruttoinvestitionen = Neuinvestitionen (Erweiterung) + Ersatzinvestitionen (Ersatz von Verschleiß).")
calc("Bruttoinvestitionen 620 Mrd. €, Abschreibungen (Ersatzinvestitionen) 450 Mrd. €. Wie hoch sind die Nettoinvestitionen?", "170 Mrd. €",
     "Nettoinvestitionen = Bruttoinvestitionen − Abschreibungen = 620 − 450 = 170 Mrd. €.")
tf("Sind die Nettoinvestitionen negativ, schrumpft der Kapitalstock einer Volkswirtschaft.", True,
   "Richtig. Dann wird weniger investiert, als verschleißt. Der Kapitalstock wird kleiner.")
mc("Wie beeinflusst Sparen den einfachen Wirtschaftskreislauf?", ["Es ist ein Abfluss, der den Konsum verringert, solange das Geld nicht investiert wird",
   "Es erhöht immer sofort den Konsum", "Es hat keine Wirkung", "Es ist ein Zufluss in den Unternehmenssektor ohne Umweg"], 0,
   "Sparen entzieht dem Kreislauf Kaufkraft. Über die Banken kann es als Kredit für Investitionen zurückfließen.")
mc("Welche Bedingung muss im einfachen Kreislauf mit Sparen erfüllt sein, damit das Volkseinkommen konstant bleibt?", ["Investitionen = Sparen", "Konsum = Investitionen",
   "Sparen = 0 und Investitionen = 0", "Steuern = Konsum"], 0,
   "Was die Haushalte sparen, müssen die Unternehmen (über die Banken) investieren. Sonst sinkt die Nachfrage.")
mc("Wie nennt man Einnahmen des Staates, die Haushalte und Unternehmen direkt auf Einkommen oder Gewinn zahlen?", ["direkte Steuern", "indirekte Steuern", "Transferleistungen", "Subventionen"], 0,
   "Beispiele für direkte Steuern: Einkommensteuer, Körperschaftsteuer. Indirekte Steuern sind z. B. Umsatzsteuer und Energiesteuer.")
match("Ordne die Steuer der Art zu.",
      [["Einkommensteuer", "direkte Steuer"], ["Umsatzsteuer", "indirekte Steuer"], ["Körperschaftsteuer", "direkte Steuer auf Gewinne von Kapitalgesellschaften"],
       ["Tabaksteuer", "indirekte Steuer (Verbrauchsteuer)"]],
      "Direkte Steuern knüpfen an die Leistungsfähigkeit der Zahlenden an, indirekte werden über den Preis getragen.")
mc("Wie wirkt der Staat im Kreislauf mit Steuern und Staatsausgaben?", ["Steuern entziehen Kaufkraft, Staatsausgaben führen sie wieder zu",
   "Beides erhöht ausschließlich die Importe", "Beides ist ohne Wirkung", "Steuern erhöhen den Konsum, Ausgaben verringern ihn"], 0,
   "Staatseinnahmen sind ein Abfluss, Staatsausgaben ein Zufluss. Ihr Saldo beeinflusst die Gesamtnachfrage.")
match("Ordne die staatliche Zahlung der Bedeutung zu.",
      [["Transferleistung", "Zahlung ohne unmittelbare Gegenleistung, z. B. Kindergeld"], ["Subvention", "finanzielle Hilfe für Unternehmen"],
       ["Staatsverbrauch", "Ausgaben für Gehälter und Sachgüter des Staates"]],
      "Transferleistungen und Subventionen zählen nicht zum BIP, weil keine Güter erzeugt werden. Der Staatsverbrauch zählt.")
mc("Was versteht man unter gesamtwirtschaftlicher Nachfrage?", ["die Summe der Nachfrage von Haushalten, Unternehmen, Staat und Ausland", "nur die Konsumnachfrage",
   "nur die Exporte", "die Nachfrage nach Arbeit"], 0,
   "AD = C + I + G + X (aus Sicht der Güternachfrage), abzüglich der Importe, die ins Ausland fließen.")
mc("Was ist ein expansiver Effekt im Kreislaufmodell?", ["Er erhöht Nachfrage und Einkommen", "Er senkt die Nachfrage", "Er verändert nichts", "Er erhöht nur die Preise"], 0,
   "Expansiv = ausweitend: z. B. mehr Staatsausgaben, höhere Exporte, Steuersenkung. Kontraktiv = einschränkend.")
match("Ordne den Vorgang dem Effekt zu.",
      [["Der Staat senkt die Einkommensteuer", "expansiv"], ["Exporte brechen ein", "kontraktiv"]],
      "Maßgeblich ist die Wirkung auf die gesamtwirtschaftliche Nachfrage.")
mc("Welche Wirkungskette beschreibt einen kontraktiven Effekt?", ["Exporte sinken → Aufträge sinken → Einkommen sinken → Konsum sinkt",
   "Staatsausgaben steigen → Aufträge steigen → Einkommen steigen", "Löhne steigen → Konsum steigt", "Steuern sinken → Konsum steigt"], 0,
   "Ein Rückgang der Nachfrage pflanzt sich über Aufträge, Beschäftigung und Einkommen durch die Wirtschaft fort.")
order("Ordne die Wirkungskette nach einer Senkung der Einkommensteuer.",
      ["verfügbares Einkommen der Haushalte steigt", "Konsumnachfrage steigt", "Unternehmen erhalten mehr Aufträge", "Produktion und Beschäftigung steigen"],
      "Die Entlastung wirkt erst auf das Einkommen, dann auf die Nachfrage und schließlich auf Produktion und Beschäftigung.")
mc("Was beschreibt der Multiplikatoreffekt?", ["Eine Änderung der Nachfrage verändert das Volkseinkommen um ein Vielfaches", "Preise verdoppeln sich bei jeder Steuererhöhung",
   "Die Geldmenge wächst durch Vermehrung der Banknoten", "Exporte werden mit Importen multipliziert"], 0,
   "Zusätzliche Ausgaben werden zu Einkommen anderer, die einen Teil wieder ausgeben. So wirkt der erste Impuls mehrfach.")
tf("Der Multiplikator ist umso größer, je höher die Konsumquote (marginale Konsumneigung) ist.", True,
   "Richtig. Je mehr jedes zusätzliche Einkommen ausgegeben wird, desto stärker wirkt der Impuls weiter.")
calc("Die marginale Konsumquote beträgt 0,8. Wie hoch ist der einfache Multiplikator k = 1 : (1 − c)?", "5", "k = 1 : (1 − 0,8) = 1 : 0,2 = 5.")
calc("Die marginale Konsumquote beträgt 0,75. Wie hoch ist der Multiplikator?", "4", "k = 1 : (1 − 0,75) = 1 : 0,25 = 4.")
calc("Der Staat investiert zusätzlich 10 Mrd. €. Der Multiplikator beträgt 4. Um wie viel steigt das Volkseinkommen insgesamt?", "40 Mrd. €",
     "ΔY = k · ΔI = 4 · 10 = 40 Mrd. €.")
calc("Die marginale Sparquote beträgt 0,2. Wie hoch ist der Multiplikator (k = 1 : Sparquote)?", "5", "k = 1 : s = 1 : 0,2 = 5.")
mc("Welche Aussage zum Multiplikator stimmt, wenn die Haushalte mehr sparen (höhere Sparquote)?", ["Der Multiplikator sinkt", "Der Multiplikator steigt", "Er bleibt gleich",
   "Er wird negativ"], 0,
   "Je mehr vom zusätzlichen Einkommen gespart wird, desto weniger fließt in neue Nachfrage. Die Kette bricht früher ab.")
mc("Welcher Faktor schwächt den Multiplikator in einer offenen Volkswirtschaft zusätzlich?", ["hohe Importneigung", "hohe Exportneigung", "Nachfrage nach inländischen Gütern",
   "höhere Investitionen"], 0,
   "Wird zusätzliches Einkommen für Importe ausgegeben, fließt Nachfrage ins Ausland ab und erreicht heimische Unternehmen nicht.")
mc("Der Multiplikator wirkt auch in umgekehrter Richtung. Was geschieht bei einem Rückgang der Investitionen um 10 Mrd. € und k = 3?", ["Das Volkseinkommen sinkt um 30 Mrd. €",
   "Das Volkseinkommen sinkt um 3 Mrd. €", "Das Volkseinkommen steigt um 30 Mrd. €", "Nichts ändert sich"], 0,
   "ΔY = k · ΔI = 3 · (−10) = −30 Mrd. €. Der Multiplikator verstärkt Abschwünge.")
mc("Was ist ein Beispiel für einen realen Ausgleichsmechanismus in der Volkswirtschaft?", ["Preisbewegungen und Mengenanpassungen gleichen Nachfrage und Angebot aus",
   "Der Staat druckt zusätzlich Geld", "Die Zentralbank ändert den Leitzins", "Die Bank vergibt Kredite"], 0,
   "Reale Mechanismen wirken über Güter, Preise und Einkommen. Monetäre Mechanismen wirken über Geldmenge und Zinsen.")
mc("Welcher Zusammenhang gilt in einer geschlossenen Volkswirtschaft ohne Staat im Gleichgewicht (ex post)?", ["Sparen = Investieren", "Konsum = Sparen", "Import = Export",
   "Steuern = Subventionen"], 0,
   "Das Einkommen wird entweder konsumiert oder gespart. Die Produktion besteht aus Konsum- und Investitionsgütern. Daher gilt S = I.")
tf("Importe erhöhen das BIP, weil importierte Güter im Inland gekauft werden.", False,
   "Falsch. Importe werden bei der Verwendungsrechnung abgezogen, weil sie nicht im Inland produziert wurden.")
mc("Welche Aussage über die volkswirtschaftliche Gesamtrechnung (VGR) ist richtig?", ["Sie erfasst Produktion, Einkommen und Verwendung einer Volkswirtschaft systematisch",
   "Sie erfasst nur Staatsausgaben", "Sie wird von jedem Unternehmen einzeln für sein Finanzamt erstellt", "Sie enthält nur Preise, keine Mengen"], 0,
   "Das Statistische Bundesamt berechnet die VGR. Sie ist die Datengrundlage der Wirtschaftspolitik.")
mc("Wieso ist die Verteilungsrechnung für die Sozialpolitik wichtig?", ["Sie zeigt, wie das Volkseinkommen auf Arbeit und Kapital aufgeteilt wird",
   "Sie misst die Inflation", "Sie bestimmt den Leitzins", "Sie berechnet Steuern der Unternehmen"], 0,
   "Die Lohnquote (Anteil der Arbeitnehmerentgelte) sagt etwas über die Verteilung zwischen Arbeit und Kapital.")
calc("Das Volkseinkommen beträgt 2 400 Mrd. €, die Arbeitnehmerentgelte 1 680 Mrd. €. Wie hoch ist die Lohnquote?", "70 %",
     "Lohnquote = Arbeitnehmerentgelt : Volkseinkommen · 100 = 1 680 : 2 400 · 100 = 70 %.")
cloze("Konsum, Investitionen, Staatsausgaben und ___ bilden zusammen die ___ des Bruttoinlandsprodukts.",
      [["Außenbeitrag", "Nettoexporte", "Exporte minus Importe"], ["Verwendung"]],
      "Die Verwendungsrechnung zeigt, wofür die produzierten Güter eingesetzt werden.")
cloze("Ein ___ Effekt erhöht die gesamtwirtschaftliche Nachfrage, ein ___ Effekt senkt sie.",
      [["expansiver", "expansiv"], ["kontraktiver", "kontraktiv"]], "Expansiv = ausweitend, kontraktiv = zusammenziehend.")
free("Entwickle eine Wirkungskette im Kreislaufmodell: Die Exporte eines Landes steigen deutlich. Beschreibe die Folgen für Unternehmen, Haushalte und Staat.",
     "Höhere Exporte → Exportunternehmen erhalten mehr Aufträge, produzieren mehr und stellen ein → Löhne und Einkommen steigen → Haushalte konsumieren mehr → "
     "weitere Aufträge (Multiplikator). Der Staat nimmt mehr Steuern und Sozialbeiträge ein. Teil des Einkommens fließt über Importe oder Sparen ab.",
     ["Wirkungskette in mehreren Schritten", "Unternehmen, Haushalte und Staat genannt", "Abfluss oder Multiplikator erwähnt"])

# ------------------------------------------------------------------ Klasse 11/12: Konjunktur, Wirtschaftspolitik, Staatshaushalt
topic("konjunkturpolitik")
mc("Welche Arten wirtschaftlicher Schwankungen unterscheidet man?", ["saisonale, konjunkturelle und langfristige (Trend-)Schwankungen",
   "nur kurzfristige Preisschwankungen", "nur Schwankungen der Währung", "nur Schwankungen der Arbeitslosigkeit"], 0,
   "Saisonale Schwankungen wiederholen sich jährlich, konjunkturelle verlaufen in mehrjährigen Wellen, der Trend beschreibt die langfristige Richtung.")
match("Ordne die Schwankung der Ursache zu.",
      [["saisonal", "Weihnachtsgeschäft im Einzelhandel"], ["konjunkturell", "mehrjähriger Wechsel von Boom und Abschwung"], ["Trend", "langfristiges Wachstum durch technischen Fortschritt"]],
      "Nur die konjunkturellen Schwankungen sind Gegenstand der Konjunkturpolitik im engeren Sinn.")
mc("Welche Phasen hat der idealtypische Konjunkturzyklus?", ["Aufschwung, Boom, Abschwung, Depression (Tiefpunkt)", "Inflation, Deflation, Stagnation, Wachstum",
   "Planung, Produktion, Verkauf, Gewinn", "Frühling, Sommer, Herbst, Winter"], 0,
   "Der Zyklus durchläuft Expansion (Aufschwung, Boom) und Kontraktion (Abschwung, Rezession, Depression/Tiefpunkt).")
order("Ordne die Phasen des Konjunkturzyklus nacheinander (ab dem Tiefpunkt).",
      ["Tiefpunkt", "Aufschwung", "Hochkonjunktur (Boom)", "Abschwung"], "Nach dem Tiefpunkt folgt der Aufschwung, dann der Boom, schließlich der Abschwung. Dann beginnt der Zyklus von vorn.")
match("Ordne das Merkmal der Konjunkturphase zu.",
      [["Aufschwung", "Auslastung und Investitionen steigen, Arbeitslosigkeit sinkt"], ["Boom", "Kapazitäten voll ausgelastet, Preise und Zinsen steigen"],
       ["Abschwung", "Nachfrage und Gewinne sinken, Entlassungen beginnen"], ["Tiefpunkt (Depression)", "Produktion niedrig, Arbeitslosigkeit hoch, Preise stagnieren"]],
      "Die Phasen unterscheiden sich in Auslastung, Beschäftigung, Preisen und Zinsen.")
mc("Wann spricht man häufig von einer technischen Rezession?", ["Wenn das reale BIP in zwei aufeinanderfolgenden Quartalen sinkt",
   "Wenn die Preise in einem Monat steigen", "Wenn die Arbeitslosenquote 5 % übersteigt", "Wenn der Leitzins auf null sinkt"], 0,
   "Das ist eine übliche Faustregel für den Beginn einer Rezession.")
tf("Eine Rezession bedeutet, dass die Wirtschaft nur langsamer wächst als im Vorjahr.", False,
   "Falsch. Bei einer Rezession schrumpft die Wirtschaftsleistung (negatives Wachstum). Ein langsameres Wachstum ist noch keine Rezession.")
mc("Wie unterscheidet man Konjunkturindikatoren nach dem zeitlichen Verlauf?", ["Früh-, Präsenz- und Spätindikatoren", "Ex-ante- und Ex-post-Indikatoren",
   "Binnen- und Außenindikatoren", "Mengen- und Preisindikatoren"], 0,
   "Frühindikatoren eilen der Konjunktur voraus, Präsenzindikatoren laufen gleichzeitig, Spätindikatoren folgen mit Verzögerung.")
match("Ordne den Indikator der Gruppe zu.",
      [["Auftragseingänge in der Industrie", "Frühindikator"], ["Kapazitätsauslastung", "Präsenzindikator"], ["Arbeitslosenquote", "Spätindikator"]],
      "Aufträge kündigen künftige Produktion an. Die Arbeitslosigkeit reagiert erst mit Verzögerung auf die Konjunktur.")
mc("Welcher Indikator gehört zu den Frühindikatoren?", ["Geschäftserwartungen der Unternehmen (z. B. ifo-Index)", "Arbeitslosenquote", "Inflationsrate", "Lohnstückkosten"], 0,
   "Erwartungen und Baugenehmigungen zeigen künftige Entwicklung. Die anderen Größen folgen der Konjunktur.")
mc("Welche Entwicklung deutet auf den Boom hin?", ["Die Kapazitätsauslastung liegt sehr hoch und die Preise steigen", "Die Arbeitslosigkeit steigt stark",
   "Die Produktion sinkt in allen Branchen", "Die Zinsen fallen auf null"], 0,
   "Im Boom ist die Nachfrage hoch, Engpässe treiben Preise und Löhne nach oben.")
mc("Welche Folge hat ein Abschwung typischerweise für den Staatshaushalt?", ["Steuereinnahmen sinken, Sozialausgaben steigen", "Steuereinnahmen steigen stark",
   "Die Staatsausgaben sinken automatisch", "Der Staat hat weniger Aufgaben"], 0,
   "Weniger Einkommen und Gewinne bedeuten geringere Steuern. Mehr Arbeitslose bedeuten höhere Sozialausgaben.")
mc("Was sind automatische Stabilisatoren?", ["Regelungen, die ohne neue Entscheidung Konjunkturausschläge abmildern, z. B. Arbeitslosengeld",
   "Beschlüsse der Notenbank in einer Krise", "Staatliche Preisobergrenzen", "Zölle auf Importe"], 0,
   "Im Abschwung sinken die Steuern und steigen die Transferleistungen. Das stützt die Nachfrage ohne neues Gesetz.")
mc("Wie wirkt die progressive Einkommensteuer als automatischer Stabilisator?", ["Im Boom steigt die Steuerlast überproportional und dämpft die Nachfrage",
   "Sie erhöht im Abschwung die Steuerlast", "Sie hat keinen Konjunktureffekt", "Sie senkt im Boom die Steuerlast"], 0,
   "Steigende Einkommen werden stärker besteuert, sinkende entlastet. Das glättet die Nachfrage.")
match("Ordne die wirtschaftspolitische Richtung ihrem Grundgedanken zu.",
      [["nachfrageorientiert", "Der Staat soll die Gesamtnachfrage steuern"], ["angebotsorientiert", "Gute Bedingungen für Unternehmen schaffen Wachstum"]],
      "Beide Konzepte setzen an unterschiedlichen Ursachen von Konjunkturproblemen an.")
mc("Welche Denkrichtung steht hinter dem Fiskalismus (Nachfragepolitik)?", ["John Maynard Keynes", "Milton Friedman", "Adam Smith", "Karl Marx"], 0,
   "Keynes sah die Nachfrage als Engpass und forderte staatliche Nachfrage in der Krise. Friedman steht für den Monetarismus.")
mc("Welche Denkrichtung steht für den Monetarismus?", ["Milton Friedman", "John Maynard Keynes", "Ludwig Erhard", "Thomas Piketty"], 0,
   "Der Monetarismus sieht die Geldmenge als wichtigste Größe und fordert eine regelgebundene Geldpolitik.")
mc("Was besagt das saysche Theorem?", ["Jedes Angebot schafft sich seine eigene Nachfrage", "Jede Nachfrage schafft sich ihr Angebot",
   "Der Staat muss die Nachfrage lenken", "Zinsen steuern allein die Konjunktur"], 0,
   "Nach Jean-Baptiste Say entsteht durch Produktion Einkommen, das wieder Nachfrage erzeugt. Dauerhafte Nachfragelücken gibt es demnach nicht. Keynes bestritt das.")
mc("Was bedeutet deficit spending?", ["Der Staat erhöht seine Ausgaben über die Einnahmen hinaus, finanziert durch Kredite, um die Nachfrage zu stützen",
   "Der Staat spart möglichst viel", "Der Staat verkauft Staatsbesitz", "Der Staat erhöht Steuern, um Schulden zu tilgen"], 0,
   "Es ist ein Instrument der nachfrageorientierten Politik im Abschwung. Im Aufschwung sollen die Schulden wieder abgebaut werden.")
match("Ordne das Merkmal der Politikrichtung zu.",
      [["Fiskalismus", "Staatsausgaben und Steuern steuern die Nachfrage"], ["Monetarismus", "stetiges Geldmengenwachstum sichert stabile Preise"],
       ["Neoklassische Angebotspolitik", "Steuersenkungen, Deregulierung und Flexibilität verbessern Produktionsbedingungen"]],
      "Jede Richtung betont ein anderes Instrument. In der Praxis werden sie oft gemischt.")
mc("Welche Maßnahme gehört zur angebotsorientierten Wirtschaftspolitik?", ["Senkung der Unternehmensteuern und Abbau bürokratischer Hürden",
   "ein staatliches Konjunkturprogramm mit Schulden", "Erhöhung von Transferleistungen zur Stützung des Konsums", "Kaufprämien für Konsumenten"], 0,
   "Angebotspolitik soll die Investitionsbedingungen verbessern. Konjunkturprogramme und Kaufprämien setzen an der Nachfrage an.")
mc("Welche Maßnahme ist typisch für nachfrageorientierte Politik in einer Rezession?", ["zusätzliche Staatsinvestitionen und Steuersenkungen für Haushalte",
   "höhere Steuern und Ausgabenkürzungen", "Abbau von Arbeitnehmerrechten", "Verringerung der Geldmenge"], 0,
   "Der Staat soll die ausfallende private Nachfrage ersetzen und so Produktion und Beschäftigung stützen.")
mc("Was bedeutet antizyklische Haushaltspolitik?", ["Im Abschwung mehr ausgeben, im Boom sparen", "Immer mehr ausgeben", "Im Boom mehr ausgeben, im Abschwung sparen", "Nie Schulden machen"], 0,
   "Der Staat wirkt dem Konjunkturverlauf entgegen. Er dämpft den Boom und stützt den Abschwung.")
mc("Was bedeutet prozyklische Haushaltspolitik?", ["Der Staat verstärkt die Konjunkturlage, z. B. kürzt im Abschwung die Ausgaben", "Der Staat wirkt dem Zyklus entgegen",
   "Der Staat ändert nichts", "Der Staat steuert nur die Geldmenge"], 0,
   "Sparen im Abschwung verschärft die Krise, Mehrausgaben im Boom heizen ihn an.")
tf("Ein Konjunkturprogramm im Boom, das die Nachfrage noch weiter erhöht, wäre prozyklisch.", True,
   "Richtig. Im Boom würde es Überhitzung und Inflation verstärken. Antizyklisch wäre eine Dämpfung.")
mc("Was meint der Begriff „Timelag“ in der Wirtschaftspolitik?", ["Zeitverzögerung zwischen Problem, Erkennen, Entscheiden und Wirkung einer Maßnahme", "Zeitunterschied zwischen zwei Börsen",
   "Verspätete Lieferung von Waren", "die Laufzeit eines Kredits"], 0,
   "Man unterscheidet Erkennungs-, Entscheidungs- und Wirkungsverzögerung. Das kann dazu führen, dass Maßnahmen zu spät greifen und prozyklisch wirken.")
match("Ordne den Timelag der Bedeutung zu.",
      [["Erkennungslag", "Die Konjunkturwende wird erst spät festgestellt"], ["Entscheidungslag", "Politik braucht Zeit, um sich zu einigen"],
       ["Wirkungslag", "Die Maßnahme entfaltet erst nach Monaten ihre Wirkung"]],
      "Alle drei Verzögerungen erschweren die Feinsteuerung der Konjunktur.")
mc("Was beschreibt der Crowding-out-Effekt?", ["Staatliche Kreditaufnahme verdrängt private Investitionen, z. B. über höhere Zinsen", "Der Staat verdrängt Importe",
   "Banken verdrängen den Staat vom Markt", "Haushalte verdrängen den Konsum"], 0,
   "Nimmt der Staat viel Geld am Kapitalmarkt auf, kann der Zins steigen, sodass private Investitionen unattraktiver werden.")
mc("Welches Problem kann bei dauerhaft hohen Staatsschulden entstehen?", ["hohe Zinslasten schränken künftige Handlungsspielräume ein",
   "Sie führen immer zu Wirtschaftswachstum", "Sie senken automatisch die Inflation", "Sie erhöhen die Zahl der Beitragszahler"], 0,
   "Zinszahlungen belasten künftige Haushalte, Mittel für Bildung oder Infrastruktur fehlen.")
mc("Was sind konsumtive Staatsausgaben?", ["Ausgaben für laufenden Betrieb, z. B. Gehälter im öffentlichen Dienst", "Ausgaben für neue Brücken",
   "Ausgaben für Forschungsgebäude", "Ausgaben für neue Schienen"], 0,
   "Investive Ausgaben schaffen dauerhaft Vermögen (Infrastruktur, Bildung). Konsumtive verbrauchen sich im laufenden Jahr.")
match("Ordne die Staatsausgabe der Art zu.",
      [["Bau einer neuen Brücke", "investive Ausgabe"], ["Gehälter für Verwaltungsangestellte", "konsumtive Ausgabe"], ["Zahlung von Kindergeld", "Transferleistung"]],
      "Investive Ausgaben erhöhen den Kapitalstock und das Wachstumspotenzial.")
mc("Welche Einnahme ist die ertragreichste des Bundes?", ["Steuern (z. B. Umsatzsteuer und Lohn-/Einkommensteuer)", "Kredite der EZB", "Gebühren für Ausweise", "Bußgelder"], 0,
   "Steuern machen den größten Teil der Einnahmen aus. Kredite sind keine Einnahmen im engeren Sinn, sondern Finanzierung eines Defizits.")
mc("Wie nennt man die Differenz zwischen Einnahmen und Ausgaben des Staates in einem Jahr?", ["Haushaltssaldo (Überschuss oder Defizit)", "Außenbeitrag", "Konsumquote", "Schuldenstand"], 0,
   "Ist der Saldo negativ, liegt ein Defizit vor. Die Summe vergangener Defizite ergibt den Schuldenstand.")
calc("Der Staat nimmt 820 Mrd. € ein und gibt 860 Mrd. € aus. Wie hoch ist das Defizit?", "40 Mrd. €", "860 − 820 = 40 Mrd. € Defizit.")
calc("Das BIP beträgt 4000 Mrd. €, das Staatsdefizit 100 Mrd. €. Wie hoch ist die Defizitquote?", "2,5 %", "100 : 4000 · 100 = 2,5 %. Der Maastricht-Wert liegt bei maximal 3 %.")
calc("Die Staatsverschuldung beträgt 2400 Mrd. €, das BIP 4000 Mrd. €. Wie hoch ist die Schuldenquote?", "60 %",
     "2400 : 4000 · 100 = 60 %. Das ist der Referenzwert der Maastricht-Kriterien.")
mc("Welche Referenzwerte nennen die Maastricht-Kriterien für Staatsdefizit und Schuldenstand?", ["3 % und 60 % des BIP", "6 % und 30 % des BIP", "1 % und 100 % des BIP", "10 % und 80 % des BIP"], 0,
   "Das jährliche Defizit soll höchstens 3 % des BIP betragen, der Schuldenstand höchstens 60 % des BIP.")
mc("Was regelt die Schuldenbremse im Grundgesetz für den Bund?", ["Das strukturelle Defizit darf höchstens 0,35 % des BIP betragen", "Der Bund darf überhaupt keine Kredite aufnehmen",
   "Die Schulden dürfen jährlich um 10 % steigen", "Die Länder dürfen unbegrenzt Schulden aufnehmen"], 0,
   "Die Schuldenbremse (Art. 109, 115 GG) begrenzt die Neuverschuldung. Ausnahmen gibt es bei Naturkatastrophen und Notlagen und bei Konjunktureinbrüchen.")
tf("Die Schuldenbremse erlaubt dem Bund in schweren Krisen unter bestimmten Bedingungen Ausnahmen.", True,
   "Richtig. Bei Naturkatastrophen und außergewöhnlichen Notlagen kann der Bundestag eine Ausnahme beschließen, mit Tilgungsplan.")
mc("Wer entscheidet in der Eurozone über den Leitzins?", ["der EZB-Rat", "die Bundesregierung", "der Deutsche Bundestag", "der Internationale Währungsfonds"], 0,
   "Die Europäische Zentralbank steuert die Geldpolitik der Eurozone unabhängig von Regierungen.")
mc("Was ist das vorrangige Ziel der EZB?", ["Preisstabilität", "Vollbeschäftigung", "Exportüberschüsse", "Staatsfinanzierung"], 0,
   "Nach dem EU-Vertrag ist die Preisstabilität das Hauptziel. Darüber hinaus unterstützt die EZB die allgemeine Wirtschaftspolitik, wenn dies das Ziel nicht gefährdet.")
mc("Wie wirkt eine Senkung des Leitzinses typischerweise?", ["Kredite werden günstiger, Investitionen und Konsum können steigen", "Kredite werden teurer",
   "Die Geldmenge sinkt", "Die Preise sinken sofort"], 0,
   "Niedrigere Zinsen verbilligen Kredite und regen die Nachfrage an. Das ist expansive Geldpolitik.")
match("Ordne das geldpolitische Instrument der Wirkung zu.",
      [["Leitzins (Hauptrefinanzierungssatz)", "Preis, zu dem sich Banken kurzfristig bei der Zentralbank Geld leihen"], ["Mindestreserve", "Banken müssen einen Teil der Einlagen bei der Zentralbank halten"],
       ["Offenmarktgeschäft", "Zentralbank kauft oder verkauft Wertpapiere gegen Zentralbankgeld"], ["Einlagefazilität", "Banken parken überschüssiges Geld bei der Zentralbank"]],
      "Die EZB steuert mit diesen Instrumenten Zinsen und Liquidität im Bankensystem.")
mc("Was unterscheidet Mengentender und Zinstender?", ["Beim Mengentender ist der Zins fest und die Banken nennen Mengen, beim Zinstender bieten sie Zinsen",
   "Mengentender sind verboten", "Zinstender legen die Menge fest", "Es gibt keinen Unterschied"], 0,
   "Beim Mengentender steht der Zinssatz fest. Beim Zinstender bieten Banken Zinssätze und Mengen, die Zentralbank wählt die höchsten Gebote.")
mc("Warum sind geldpolitische Maßnahmen nicht immer wirksam?", ["Banken können die Kredite trotz niedriger Zinsen nicht vergeben oder Unternehmen fragen keine nach",
   "Zinsänderungen wirken immer sofort", "Geldpolitik hat nie Nebenwirkungen", "Der Staat ändert den Zins per Gesetz"], 0,
   "Bei schlechter Stimmung („Liquiditätsfalle“) helfen niedrige Zinsen kaum. Es gibt auch Zeitverzögerungen.")
mc("Welche Folge hat hohe Inflation für Sparer, wenn der Zins niedriger als die Inflationsrate ist?", ["Die Kaufkraft ihrer Ersparnisse sinkt (negativer Realzins)",
   "Die Kaufkraft steigt", "Die Ersparnisse wachsen schneller", "Nichts verändert sich"], 0,
   "Realzins ≈ Nominalzins − Inflationsrate. Ist er negativ, verlieren Sparguthaben an Wert.")
calc("Der Nominalzins beträgt 2 %, die Inflationsrate 3,5 %. Wie hoch ist der Realzins (näherungsweise)?", "-1,5 %", "Realzins ≈ 2 − 3,5 = −1,5 %.")
mc("Wie ist die Wirkung eines Konjunkturpakets im Boom, wenn die Kapazitäten bereits voll ausgelastet sind?", ["Es treibt vor allem die Preise und kaum die Produktion",
   "Es erhöht die Produktion kräftig", "Es senkt die Preise", "Es senkt die Arbeitslosigkeit stark"], 0,
   "Ohne freie Kapazitäten kann das Angebot nicht mehr wachsen. Die zusätzliche Nachfrage führt zu Preissteigerungen.")
mc("Wirtschaftswachstum und Nachhaltigkeit können im Konflikt stehen. Welcher Begriff beschreibt die Idee, Wohlstand nicht mehr an Wachstum zu koppeln?", ["Postwachstum (Degrowth)", "Stagflation", "Protektionismus", "Fiskalismus"], 0,
   "Postwachstumskonzepte fordern, ökologische Grenzen höher zu gewichten als BIP-Wachstum. Ihre Realisierbarkeit ist umstritten.")
cloze("Der Staat nutzt in der Konjunkturpolitik die ___ (Einnahmen und Ausgaben des Staates) und die Zentralbank die ___.",
      [["Fiskalpolitik", "Finanzpolitik"], ["Geldpolitik"]], "Fiskal- und Geldpolitik sind die beiden Säulen der Konjunkturpolitik.")
cloze("Im Aufschwung sinkt die ___ , im Abschwung steigt sie. Dabei reagiert sie als ___ verzögert.",
      [["Arbeitslosigkeit", "Arbeitslosenquote"], ["Spätindikator"]], "Die Arbeitslosenquote folgt der Konjunktur mit Verzögerung.")
free("Ein Land steckt in einer Rezession. Vergleiche, wie eine nachfrageorientierte und eine angebotsorientierte Politik darauf reagieren würden, und beurteile kurz, welche Maßnahme schneller wirkt.",
     "Nachfrageorientiert: Staat erhöht Investitionen, senkt Steuern für Haushalte, Transferleistungen steigen; wirkt relativ schnell auf die Nachfrage, belastet aber den Haushalt (Schulden). "
     "Angebotsorientiert: Unternehmenssteuern senken, Bürokratie abbauen, Arbeitsmarkt flexibilisieren; wirkt eher langfristig, weil Unternehmen erst investieren müssen. In der akuten Rezession wirken Nachfragemaßnahmen meist schneller.",
     ["mindestens zwei Maßnahmen je Richtung", "Vergleich der Wirkungsgeschwindigkeit", "begründetes Urteil"])

# ------------------------------------------------------------------ Klasse 11/12: Unternehmen, Rechtsformen, Kosten, Break-even
topic("betrieb_kosten")
mc("Welches Motiv nennt man häufig bei einer Unternehmensgründung?", ["Selbstständigkeit und die Chance, eigene Ideen umzusetzen", "Pflicht durch das Finanzamt",
   "automatische staatliche Zuweisung", "Verbot einer Anstellung"], 0,
   "Typische Motive: eigenes Einkommen, Unabhängigkeit, Selbstverwirklichung, Chance auf Gewinn.")
mc("Welches Risiko trägt ein Existenzgründer besonders?", ["Er haftet mit seinem Kapital und kann sein Einkommen verlieren, wenn die Idee scheitert",
   "Er hat nie Konkurrenz", "Er erhält garantiert Gewinn", "Er muss keine Steuern zahlen"], 0,
   "Gründer tragen das unternehmerische Risiko: Verluste, Kreditschulden und unsichere Einnahmen.")
mc("Was ist ein Businessplan?", ["ein schriftliches Konzept zu Idee, Markt, Finanzen und Organisation eines Vorhabens", "ein Mietvertrag für die Geschäftsräume",
   "eine Steuererklärung", "ein Tarifvertrag"], 0,
   "Der Businessplan dient der eigenen Planung und überzeugt Kreditgeber und Investoren.")
mc("Was ist eine Innovation im wirtschaftlichen Sinn?", ["eine neue Idee, die erfolgreich in Produkt, Verfahren oder Dienstleistung umgesetzt wird", "jede neue Idee, auch wenn sie nie genutzt wird",
   "ein Patent allein", "ein Nachbau eines Produkts"], 0,
   "Entscheidend ist die Markteinführung. Eine Erfindung allein (Invention) wird erst durch die Umsetzung zur Innovation.")
match("Ordne die Innovationsart dem Beispiel zu.",
      [["Produktinnovation", "ein neues Elektroauto kommt auf den Markt"], ["Prozessinnovation", "ein Betrieb nutzt ein neues, effizienteres Fertigungsverfahren"],
       ["soziale Innovation", "neue Form der Zusammenarbeit, z. B. Sharing-Modelle"]],
      "Innovationen betreffen Produkte, Prozesse oder die Organisation des Zusammenlebens.")
match("Ordne den Standortfaktor der Art zu.",
      [["Verkehrsanbindung", "harter Standortfaktor"], ["Kulturangebot und Wohnqualität", "weicher Standortfaktor"], ["Steuern und Fördermittel", "harter Standortfaktor (Kosten)"]],
      "Harte Faktoren sind messbar und kostenwirksam. Weiche Faktoren beeinflussen die Zufriedenheit, vor allem der Beschäftigten.")
mc("Welcher Standortfaktor ist für eine Brauerei mit hohem Wasserverbrauch besonders wichtig?", ["Zugang zu Wasser", "ein großes Kulturangebot", "viele Bürogebäude", "Nähe zum Flughafen"], 0,
   "Der Standort richtet sich nach dem wichtigsten Faktor des Betriebs, hier der Rohstoffversorgung.")
mc("Was ist der Unterschied zwischen gewinnorientierten und gemeinnützigen Unternehmen?", ["Gemeinnützige Organisationen verfolgen vor allem gemeinwohlorientierte Zwecke und schütten Gewinne nicht an Eigentümer aus",
   "Gemeinnützige Unternehmen zahlen keine Löhne", "Gewinnorientierte Unternehmen verfolgen keine Ziele", "Es gibt keinen Unterschied"], 0,
   "Beispiele für gemeinnützige Organisationen: e. V., gGmbH, Stiftungen. Gewinne werden für den Satzungszweck verwendet.")
mc("Was bedeutet Corporate Social Responsibility (CSR)?", ["Ein Unternehmen übernimmt freiwillig soziale und ökologische Verantwortung", "ein gesetzlich vorgeschriebener Jahresabschluss",
   "ein besonderer Steuertarif", "eine Werbeaktion"], 0,
   "CSR geht über gesetzliche Pflichten hinaus, z. B. faire Lieferketten, Klimaschutz, Engagement vor Ort.")
mc("Welche Rechtsform haftet der Inhaber mit seinem gesamten Privatvermögen?", ["Einzelunternehmen", "GmbH", "AG", "UG (haftungsbeschränkt)"], 0,
   "Beim Einzelunternehmen gibt es keine Trennung zwischen privatem und geschäftlichem Vermögen.")
match("Ordne die Rechtsform der Haftung zu.",
      [["Einzelunternehmen", "Inhaber haftet unbeschränkt"], ["OHG", "alle Gesellschafter haften unbeschränkt und solidarisch"],
       ["GmbH", "Haftung grundsätzlich auf das Gesellschaftsvermögen beschränkt"], ["KG", "Komplementär unbeschränkt, Kommanditist bis zur Einlage"]],
      "Die Haftung ist ein zentrales Kriterium bei der Wahl der Rechtsform.")
mc("Wie hoch ist das gesetzliche Mindest-Stammkapital einer GmbH?", ["25 000 €", "1 €", "50 000 €", "500 000 €"], 0,
   "§ 5 GmbHG: Mindeststammkapital 25 000 €. Die UG (haftungsbeschränkt) kann ab 1 € gegründet werden.",
   "Die Aktiengesellschaft braucht 50 000 €.")
mc("Wie hoch ist das gesetzliche Mindest-Grundkapital einer Aktiengesellschaft?", ["50 000 €", "25 000 €", "1 €", "1 Mio. €"], 0,
   "§ 7 AktG: Das Grundkapital beträgt mindestens 50 000 €.")
mc("Wie wird eine GmbH wirksam gegründet?", ["Gesellschaftsvertrag in notarieller Form und Eintragung ins Handelsregister", "Mündliche Absprache der Gesellschafter",
   "Eintragung im Melderegister", "Antrag bei der Industrie- und Handelskammer allein"], 0,
   "Der Gesellschaftsvertrag muss notariell beurkundet werden. Mit der Eintragung im Handelsregister entsteht die GmbH als juristische Person.")
mc("Was ist ein Kommanditist?", ["Gesellschafter einer KG, der nur mit seiner Einlage haftet", "Geschäftsführer einer GmbH", "Aktionär einer AG", "Vollhafter einer OHG"], 0,
   "Der Komplementär führt die KG und haftet unbeschränkt, der Kommanditist ist Kapitalgeber mit beschränkter Haftung.")
match("Ordne das Organ der AG der Aufgabe zu.",
      [["Vorstand", "leitet das Unternehmen in eigener Verantwortung"], ["Aufsichtsrat", "bestellt und überwacht den Vorstand"], ["Hauptversammlung", "Aktionäre beschließen z. B. über Gewinnverwendung"]],
      "Die AG hat eine Trennung von Leitung, Kontrolle und Eigentümern.")
mc("Wer trifft in der Hauptversammlung einer AG Entscheidungen?", ["die Aktionäre", "die Gewerkschaft", "das Finanzamt", "der Betriebsrat allein"], 0,
   "Aktionäre als Anteilseigner stimmen u. a. über die Gewinnverwendung und die Entlastung von Vorstand und Aufsichtsrat ab.")
mc("Welcher Vorteil spricht für die Rechtsform der Kapitalgesellschaft (GmbH, AG)?", ["Haftungsbeschränkung auf das Gesellschaftsvermögen", "keine Pflicht zur Buchführung",
   "keine Steuerpflicht", "geringere Gründungsformalitäten als beim Einzelunternehmen"], 0,
   "Die Gesellschafter riskieren in der Regel nur ihre Einlage. Dafür gelten strengere Formvorschriften.")
mc("Welcher Nachteil ist mit der Rechtsform AG besonders verbunden?", ["aufwendige Gründung und strenge Publizitäts- und Kontrollpflichten", "unbeschränkte Haftung aller Aktionäre",
   "Verbot, Kapital aufzunehmen", "keine Möglichkeit, Eigentum zu übertragen"], 0,
   "Als börsennotierte oder große Gesellschaft hat die AG hohe Anforderungen an Berichte und Transparenz.")
match("Ordne den Fall der geeigneten Rechtsform zu.",
      [["Eine Friseurin eröffnet allein ein kleines Studio", "Einzelunternehmen"], ["Zwei Freunde starten ein Start-up und wollen ihre Haftung begrenzen", "GmbH oder UG"],
       ["Ein Großkonzern will viel Eigenkapital über die Börse einsammeln", "Aktiengesellschaft"]],
      "Die Wahl hängt von Haftung, Kapitalbedarf, Zahl der Gesellschafter und Aufwand ab.")
mc("Was beschreibt eine Genossenschaft?", ["Zusammenschluss von Mitgliedern zur Förderung ihrer wirtschaftlichen Interessen, jedes Mitglied hat eine Stimme", "ein Konzern aus mehreren Aktiengesellschaften",
   "eine staatliche Behörde", "ein Einzelunternehmen mit mehreren Standorten"], 0,
   "Genossenschaften (z. B. Wohnungsbau-, Energie- oder Volksbanken) folgen dem Prinzip „ein Mitglied, eine Stimme“.")
tf("Eine UG (haftungsbeschränkt) kann mit einem Stammkapital von nur 1 € gegründet werden.", True,
   "Richtig. Sie ist eine Sonderform der GmbH. Sie muss aber Rücklagen aus dem Gewinn bilden.")
mc("Was ist im Handelsregister eingetragen?", ["Firma, Rechtsform, Sitz und Vertretungsberechtigte von Unternehmen", "Steuerschulden von Privatpersonen",
   "alle Arbeitsverträge", "Preise von Produkten"], 0,
   "Das Handelsregister ist öffentlich und gibt Auskunft über wichtige Rechtsverhältnisse von Kaufleuten und Gesellschaften.")
mc("Welcher Begriff beschreibt Kosten, die unabhängig von der Produktionsmenge anfallen?", ["Fixkosten", "variable Kosten", "Grenzkosten", "Erlöse"], 0,
   "Fixkosten fallen auch bei Produktion von null Stück an, z. B. Miete, Versicherung, Zinsen.")
match("Ordne die Kostenart dem Beispiel zu.",
      [["Fixkosten", "monatliche Miete der Werkhalle"], ["variable Kosten", "Materialkosten pro Stück"], ["sprungfixe Kosten", "zusätzliche Halle bei Überschreiten der Kapazität"]],
      "Variable Kosten wachsen mit der Menge, Fixkosten bleiben konstant, sprungfixe Kosten steigen stufenweise.")
mc("Wie lautet die lineare Gesamtkostenfunktion?", ["K = Kf + kv · x", "K = p · x", "K = x : kv", "K = Kf − kv · x"], 0,
   "Gesamtkosten = Fixkosten + variable Stückkosten · Menge. Der Graph ist eine Gerade, die bei Kf beginnt.")
mc("Wie ist die Erlösfunktion (Umsatz) bei konstantem Preis p definiert?", ["E = p · x", "E = p + x", "E = Kf + p", "E = x : p"], 0,
   "Erlös = Preis · Absatzmenge. Bei konstantem Preis ist der Erlös linear.")
mc("Wie lautet die Gewinnfunktion?", ["G = E − K", "G = K − E", "G = p · x + K", "G = E : K"], 0, "Gewinn = Erlös − Kosten. Ein negativer Wert bedeutet Verlust.")
calc("Fixkosten 12000 €, variable Stückkosten 8 €, Menge 3000 Stück. Wie hoch sind die Gesamtkosten?", "36000 €", "K = 12000 + 8 · 3000 = 36000 €.")
calc("Gesamtkosten 36000 € bei 3000 Stück. Wie hoch sind die Stückkosten (Durchschnittskosten)?", "12 €", "k = K : x = 36000 : 3000 = 12 €.")
calc("Preis 20 € pro Stück, Absatz 3000 Stück, Gesamtkosten 36000 €. Wie hoch ist der Gewinn?", "24000 €", "E = 20 · 3000 = 60000 €. G = 60000 − 36000 = 24000 €.")
calc("Preis 15 €, variable Stückkosten 9 €. Wie hoch ist der Stückdeckungsbeitrag?", "6 €", "db = p − kv = 15 − 9 = 6 €.")
mc("Was bedeutet der Stückdeckungsbeitrag?", ["Der Betrag, den ein verkauftes Stück zur Deckung der Fixkosten und des Gewinns beiträgt", "der Gewinn pro Stück vor allen Kosten",
   "die Steuer pro Stück", "der Einkaufspreis eines Stücks"], 0,
   "db = Preis − variable Stückkosten. Erst wenn die Summe aller Deckungsbeiträge die Fixkosten übersteigt, entsteht Gewinn.")
mc("Wie wird die Gewinnschwelle (Break-even-Point) in Mengen berechnet?", ["x = Fixkosten : (Preis − variable Stückkosten)", "x = Preis : Fixkosten", "x = Fixkosten · Preis",
   "x = variable Kosten : Fixkosten"], 0,
   "Am BEP gilt E = K. Aus p · x = Kf + kv · x folgt x = Kf : (p − kv).")
calc("Fixkosten 24000 €, Preis 14 €, variable Stückkosten 8 €. Bei welcher Menge liegt der Break-even-Point?", "4000", "x = 24000 : (14 − 8) = 24000 : 6 = 4000 Stück.")
calc("Fixkosten 9000 €, Preis 25 €, variable Stückkosten 10 €. Wie viele Stück muss das Unternehmen mindestens verkaufen, um keinen Verlust zu machen?", "600",
     "x = 9000 : (25 − 10) = 9000 : 15 = 600 Stück.")
calc("Fixkosten 15000 €, Preis 12 €, variable Stückkosten 7 €. Wie hoch ist der Umsatz am Break-even-Point?", "36000 €",
     "BEP-Menge: 15000 : 5 = 3000 Stück. Umsatz = 3000 · 12 = 36000 €.")
calc("Der BEP liegt bei 500 Stück, der Preis beträgt 40 €. Bei 700 verkauften Stück beträgt der Stückdeckungsbeitrag 10 €. Wie hoch ist der Gewinn?", "2000 €",
     "Über dem BEP erzielt jedes Stück den Deckungsbeitrag als Gewinn: (700 − 500) · 10 = 2000 €.")
mc("Was geschieht mit dem BEP, wenn die Fixkosten steigen und alles andere gleich bleibt?", ["Er steigt (mehr Stück müssen verkauft werden)", "Er sinkt", "Er bleibt gleich",
   "Er verschwindet"], 0,
   "Höhere Fixkosten verlangen mehr Deckungsbeiträge, also eine höhere Mindestmenge.")
mc("Was geschieht mit dem BEP, wenn der Verkaufspreis steigt und die Kosten gleich bleiben?", ["Er sinkt (weniger Stück reichen)", "Er steigt", "Er bleibt gleich", "Er wird negativ"], 0,
   "Ein höherer Preis erhöht den Stückdeckungsbeitrag, sodass die Fixkosten schneller gedeckt sind.")
mc("Wo schneiden sich Erlös- und Kostenfunktion im Diagramm?", ["im Break-even-Point (Gewinnschwelle)", "im Kostenoptimum", "im Nullpunkt", "bei der Sättigungsmenge"], 0,
   "Dort ist der Gewinn null. Links davon liegt die Verlustzone, rechts die Gewinnzone.")
tf("Unterhalb des Break-even-Points macht das Unternehmen Gewinn.", False, "Falsch. Unterhalb der Gewinnschwelle sind die Kosten höher als der Erlös, es entsteht Verlust.")
mc("Was versteht man unter Fixkostendegression?", ["Die fixen Kosten pro Stück sinken, wenn die Menge steigt", "Die variablen Kosten steigen mit der Menge",
   "Die Fixkosten steigen mit jeder zusätzlichen Einheit", "Die Gesamtkosten sinken mit der Menge"], 0,
   "Die gleichen Fixkosten verteilen sich auf mehr Stück. Dadurch sinken die Stückkosten (Skaleneffekt).")
calc("Fixkosten 20000 €, Produktion 2000 Stück. Wie hoch sind die fixen Kosten pro Stück?", "10 €", "20000 : 2000 = 10 € je Stück.")
mc("Was sind Grenzkosten?", ["zusätzliche Kosten für die Herstellung einer weiteren Einheit", "Kosten an der Landesgrenze", "die höchsten Kosten eines Betriebs", "Fixkosten pro Stück"], 0,
   "Bei linearem Kostenverlauf entsprechen die Grenzkosten den konstanten variablen Stückkosten.")
mc("Bei einer linearen Kostenfunktion K = 5000 + 3x entsprechen die Grenzkosten…", ["3 € je Stück", "5000 €", "5003 €", "1666 €"], 0,
   "Jede zusätzliche Einheit verursacht 3 € mehr Kosten. Die Fixkosten bleiben unverändert.")
mc("Wann ist es kostengünstiger, einen Bauteil selbst herzustellen als zuzukaufen („Make or Buy“)?", ["wenn die Eigenfertigungskosten niedriger sind als der Bezugspreis",
   "immer", "nie", "wenn der Lieferant ein großes Unternehmen ist"], 0,
   "Make-or-Buy vergleicht Kosten, Qualität, Kapazitäten und Abhängigkeit vom Lieferanten.")
mc("Welcher Zielkonflikt besteht oft zwischen Kunden- und Kostenorientierung?", ["Hohe Qualität und Service erhöhen die Kosten, niedrige Kosten gefährden die Kundenzufriedenheit",
   "Beide Ziele widersprechen sich nie", "Kundenorientierung senkt immer die Kosten", "Kostenorientierung steigert automatisch die Qualität"], 0,
   "Unternehmen müssen abwägen, wie viel Kundennutzen sich über Preise finanzieren lässt.")
mc("Welches Argument spricht für Nachhaltigkeit als Kostenfaktor im Unternehmen?", ["Energie- und Rohstoffeinsparung senkt Kosten, schlechter Ruf kann Umsatz kosten",
   "Nachhaltigkeit verursacht immer nur Kosten", "Nachhaltigkeit spielt für Kunden keine Rolle", "Umweltauflagen gelten nur für den Staat"], 0,
   "Effizienz spart Geld, ökologische und soziale Probleme können Reputation und Absatz belasten.")
mc("Was sind externe Kosten eines Unternehmens?", ["Kosten, die Dritte oder die Allgemeinheit tragen, z. B. Umweltschäden", "Kosten für externe Berater", "Zinsen für Kredite",
   "Lieferantenrechnungen"], 0,
   "Externe Kosten tauchen in der Kalkulation des Verursachers nicht auf. Sie werden z. B. durch Abgaben internalisiert.")
cloze("Gesamtkosten setzen sich aus ___ Kosten und ___ Kosten zusammen.", [["fixen", "fixe", "Fix"], ["variablen", "variable"]],
      "Fixe Kosten fallen mengenunabhängig an, variable wachsen mit der Menge.")
cloze("Am Break-even-Point sind Erlös und ___ gleich groß, der ___ beträgt null.", [["Kosten", "Gesamtkosten"], ["Gewinn"]],
      "Danach beginnt die Gewinnzone.")
order("Bringe die Schritte der Break-even-Analyse in sinnvolle Reihenfolge.",
      ["Fixkosten und variable Stückkosten ermitteln", "Verkaufspreis festlegen", "Stückdeckungsbeitrag berechnen", "Break-even-Menge berechnen"],
      "Erst Kosten und Preis, dann der Deckungsbeitrag, damit die Mindestmenge ermittelt werden kann.")
tf("Je höher die Fixkosten eines Betriebs sind, desto größer ist sein Risiko bei sinkendem Absatz.", True,
   "Richtig. Fixkosten fallen trotz Absatzrückgang an. Der Betrieb muss die Gewinnschwelle trotzdem erreichen.")
free("Eine Gründerin plant ein Café. Beschreibe, welche Fix- und variablen Kosten anfallen und wie sie ihre Gewinnschwelle bestimmen kann.",
     "Fixkosten: Miete, Versicherung, Geräte-Abschreibung, Grundgehälter; variable Kosten: Kaffee, Milch, Backwaren, Verpackung. Stückdeckungsbeitrag = Verkaufspreis − variable Kosten je Tasse. "
     "Break-even-Menge = Fixkosten : Stückdeckungsbeitrag. Liegt die erwartete Menge darüber, entsteht Gewinn.",
     ["Fixkosten und variable Kosten korrekt zugeordnet", "Formel oder Rechenweg für den Break-even genannt"])

# ------------------------------------------------------------------ Klasse 11/12: Marketing, Marktformen, Preisbildung
topic("marketing_markt")
mc("Was bedeutet Marketing im modernen Sinn?", ["konsequente Ausrichtung aller Unternehmensentscheidungen an den Bedürfnissen des Marktes", "nur Werbung und Plakate",
   "nur der Verkauf an der Kasse", "die Herstellung der Ware"], 0,
   "Marketing umfasst Marktforschung, Produkt-, Preis-, Vertriebs- und Kommunikationspolitik, nicht nur Werbung.")
match("Ordne die Marktforschungsart dem Beispiel zu.",
      [["Primärforschung", "eigene Kundenbefragung zu einem neuen Produkt"], ["Sekundärforschung", "Auswertung vorhandener Branchenstatistiken"]],
      "Primärdaten werden neu erhoben, Sekundärdaten sind schon vorhanden und werden ausgewertet.")
mc("Was ist Marktsegmentierung?", ["Aufteilung des Marktes in Kundengruppen mit ähnlichen Merkmalen", "Aufteilung des Gewinns auf die Eigentümer", "Verbot von Werbung",
   "Zusammenlegung zweier Märkte"], 0,
   "Segmentiert wird z. B. nach Alter, Einkommen, Lebensstil oder Region, um Zielgruppen gezielt anzusprechen.")
mc("Welche Aussage über eine Zielgruppe ist richtig?", ["Sie ist die Gruppe, die ein Unternehmen mit seinem Marketing gezielt ansprechen möchte", "Sie umfasst alle Einwohner eines Landes",
   "Sie besteht nur aus Mitarbeitenden", "Sie wird vom Staat vorgegeben"], 0,
   "Je genauer die Zielgruppe beschrieben ist, desto gezielter lassen sich Produkt, Preis und Werbung planen.")
match("Ordne die Politik des Marketingmix dem Beispiel zu.",
      [["Produktpolitik", "neue Verpackung und Markenname"], ["Preispolitik", "Rabatte und Sonderpreise"], ["Distributionspolitik", "Verkauf über Onlineshop und Fachhandel"],
       ["Kommunikationspolitik", "Werbespots und Social-Media-Kampagne"]],
      "Die vier Instrumente (4 P: product, price, place, promotion) müssen aufeinander abgestimmt sein.")
mc("Wofür stehen die „4 P“ des Marketingmix?", ["Product, Price, Place, Promotion", "Profit, Planning, People, Politics", "Plan, Produce, Pack, Pay", "Price, Pay, Place, Profit"], 0,
   "Product (Produkt), Price (Preis), Place (Distribution) und Promotion (Kommunikation).")
mc("Welche Aussage über den Produktlebenszyklus stimmt?", ["Jedes Produkt durchläuft Phasen von der Einführung bis zum Rückgang", "Ein Produkt wächst ewig",
   "Ein Produkt endet direkt nach der Einführung", "Der Produktlebenszyklus gilt nur für Dienstleistungen"], 0,
   "Typische Phasen: Einführung, Wachstum, Reife, Sättigung, Rückgang. Der Umsatz steigt, erreicht ein Maximum und sinkt dann.")
order("Ordne die Phasen des Produktlebenszyklus.", ["Einführung", "Wachstum", "Reife", "Rückgang"], "Der Umsatz beginnt niedrig, wächst, flacht in der Reife ab und sinkt zuletzt.")
mc("In welcher Phase des Produktlebenszyklus sind Umsatz und Gewinn meist am höchsten?", ["Reifephase", "Einführungsphase", "Rückgangsphase", "vor der Markteinführung"], 0,
   "In der Reife ist das Produkt bekannt, die Entwicklungskosten sind getilgt und die Nachfrage liegt hoch.")
mc("Ein Hersteller bringt ein verbessertes Modell eines bestehenden Produkts auf den Markt. Welche produktpolitische Entscheidung ist das?", ["Produktvariation", "Produktelimination",
   "Diversifikation", "Preisdifferenzierung"], 0,
   "Bei der Variation wird ein vorhandenes Produkt verändert. Bei der Diversifikation kommen ganz neue Produkte dazu.")
mc("Ein Hersteller von Fahrrädern nimmt zusätzlich Pflegeprodukte ins Sortiment auf. Was ist das?", ["Diversifikation", "Variation", "Elimination", "Markenpiraterie"], 0,
   "Diversifikation bedeutet, das Sortiment um neue Produkte zu erweitern, auch in neuen Märkten.")
match("Ordne die Preisstrategie der Beschreibung zu.",
      [["Skimming", "hoher Einführungspreis, dann schrittweise Senkung"], ["Penetration", "niedriger Einführungspreis zur schnellen Marktdurchdringung"]],
      "Skimming schöpft die Zahlungsbereitschaft zuerst ab, Penetration will schnell Marktanteile.")
mc("Was ist Preisdifferenzierung?", ["Dasselbe Produkt wird zu unterschiedlichen Preisen an verschiedene Kundengruppen verkauft", "Der Preis wird ständig gesenkt", "Der Preis ist staatlich festgelegt",
   "Der Preis sinkt bei steigender Qualität"], 0,
   "Ziel ist, die unterschiedlichen Zahlungsbereitschaften auszunutzen und die Konsumentenrente abzuschöpfen.")
match("Ordne die Form der Preisdifferenzierung dem Beispiel zu.",
      [["zeitlich", "günstigerer Kinopreis am Dienstag"], ["räumlich", "Medikamentenpreise in verschiedenen Ländern"], ["personell", "Schülerticket im Zug"], ["mengenmäßig", "Rabatt bei Abnahme großer Mengen"]],
      "Preisdifferenzierung kann nach Zeit, Ort, Person oder Menge erfolgen.")
mc("Welche Voraussetzung muss gegeben sein, damit Preisdifferenzierung funktioniert?", ["Die Märkte müssen getrennt sein, damit Kunden nicht billig kaufen und weiterverkaufen", "Alle Kunden müssen gleich viel zahlen wollen",
   "Es darf keine Nachfrage geben", "Der Staat muss die Preise festlegen"], 0,
   "Sonst kaufen Kunden zum günstigen Preis und verkaufen weiter (Arbitrage).")
calc("Eine Kundin würde höchstens 12 € für ein Buch zahlen. Sie kauft es für 8 €. Wie hoch ist ihre Konsumentenrente?", "4 €", "Konsumentenrente = höchste Zahlungsbereitschaft − bezahlter Preis = 12 − 8 = 4 €.")
mc("Was ist die Produzentenrente?", ["Differenz zwischen dem erzielten Marktpreis und dem Preis, den der Anbieter mindestens akzeptiert hätte", "Gewinn aus Exporten",
   "Preis-Mengen-Produkt", "Rente für Hersteller"], 0,
   "Produzentenrente = Marktpreis − Mindestpreis des Anbieters. Sie misst den Vorteil der Anbieter durch den Markt.")
calc("Ein Anbieter hätte seine Ware schon ab 5 € verkauft. Der Marktpreis beträgt 9 €. Wie hoch ist seine Produzentenrente je Stück?", "4 €", "9 − 5 = 4 €.")
mc("Was ist ein vollkommener Markt?", ["Homogene Güter, vollständige Transparenz, keine Präferenzen, schnelle Anpassung", "Ein Markt ohne Konkurrenz", "Ein Markt, auf dem der Staat die Preise festlegt",
   "Ein Markt mit nur einem Anbieter"], 0,
   "Das Modell dient als Maßstab. In der Realität gibt es Präferenzen, Informationslücken und Marktmacht (unvollkommene Märkte).")
mc("Welche Marktform hat viele kleine Anbieter und viele Nachfrager?", ["Polypol", "Monopol", "Oligopol", "Monopson"], 0,
   "Im Polypol hat der einzelne Anbieter kaum Einfluss auf den Marktpreis.")
match("Ordne die Marktform der Anbieterzahl zu (viele Nachfrager).",
      [["Monopol", "ein Anbieter"], ["Oligopol", "wenige große Anbieter"], ["Polypol", "viele kleine Anbieter"]],
      "Je weniger Anbieter, desto größer ihre Preissetzungsmacht.")
mc("Wie verhält sich ein Anbieter im Polypol auf einem vollkommenen Markt?", ["Er ist Preisnehmer und passt seine Menge an", "Er ist Preissetzer", "Er legt Menge und Preis allein fest",
   "Er verlässt sofort den Markt"], 0,
   "Der Marktpreis ist für ihn gegeben. Er maximiert den Gewinn, indem er die Menge wählt, bei der die Grenzkosten dem Preis entsprechen.")
mc("Wie verhält sich ein Monopolist?", ["Er ist Preissetzer und wählt Preis und Menge entlang der Nachfragekurve", "Er ist Preisnehmer", "Er hat keinen Einfluss auf den Preis",
   "Er kann nur Mengen anbieten, nicht Preise"], 0,
   "Als einziger Anbieter kann er nur entweder den Preis oder die Menge frei wählen. Die andere Größe bestimmt die Nachfragekurve.")
tf("Ein Monopolist kann gleichzeitig Preis und Menge beliebig festlegen, ohne dass die Nachfrage Einfluss hat.", False,
   "Falsch. Er kann nur einen der beiden Werte frei wählen. Der andere folgt aus der Preis-Absatz-Funktion.")
mc("Wo liegt der Cournotsche Punkt?", ["bei der gewinnmaximalen Preis-Mengen-Kombination des Monopolisten auf der Preis-Absatz-Funktion", "beim Schnittpunkt von Angebot und Nachfrage im Polypol",
   "beim Break-even-Point", "bei den minimalen Stückkosten"], 0,
   "Der Monopolist wählt die Menge mit Grenzerlös = Grenzkosten. Der zugehörige Preis auf der Nachfragekurve ist der Cournotsche Preis.")
mc("Welche Bedingung kennzeichnet das Gewinnmaximum?", ["Grenzerlös = Grenzkosten", "Erlös = Kosten", "Preis = Fixkosten", "Menge = Preis"], 0,
   "Solange der zusätzliche Erlös höher ist als die zusätzlichen Kosten, lohnt sich mehr Produktion. Beim Schnittpunkt ist das Maximum erreicht.")
calc("Die Preis-Absatz-Funktion eines Monopolisten lautet p = 80 − 2x. Der Erlös ist E = 80x − 2x². Der Grenzerlös beträgt GE = 80 − 4x. Die Grenzkosten sind konstant 20 €. Welche Menge maximiert den Gewinn?", "15",
     "GE = GK: 80 − 4x = 20 → 4x = 60 → x = 15 Stück.", "Setze Grenzerlös gleich Grenzkosten.")
calc("Gleiche Funktion (p = 80 − 2x, Gewinnmenge x = 15). Wie hoch ist der Cournotsche Preis?", "50 €", "p = 80 − 2 · 15 = 50 €.")
calc("Preis-Absatz-Funktion p = 80 − 2x, Gewinnmenge 15, Preis 50 €, variable Stückkosten 20 €, Fixkosten 100 €. Wie hoch ist der maximale Gewinn?", "350 €",
     "E = 50 · 15 = 750 €. K = 100 + 20 · 15 = 400 €. G = 750 − 400 = 350 €.")
mc("Welche Folgen hat ein Monopol im Vergleich zum Wettbewerb typischerweise für Verbraucher?", ["höherer Preis und geringere Menge", "niedrigerer Preis und größere Menge", "kein Unterschied",
   "höhere Qualität garantiert"], 0,
   "Der Monopolist verknappt die Menge, um einen höheren Preis durchzusetzen. Das ist ein Fall von Marktversagen.")
mc("Wie nennt man die Situation, wenn die Nachfrage bei einem Preis über dem Angebot liegt?", ["Angebotslücke (Nachfrageüberhang)", "Nachfragelücke", "Gleichgewicht", "Sättigung"], 0,
   "Bei Nachfrage > Angebot liegt eine Angebotslücke vor. Der Preis tendiert zu steigen.")
mc("Bei einem Preis über dem Gleichgewichtspreis entsteht…", ["Angebotsüberhang (Nachfragelücke)", "Nachfrageüberhang", "Vollbeschäftigung", "ein neues Gleichgewicht ohne Anpassung"], 0,
   "Zu hoher Preis → Angebot > Nachfrage. Die Anbieter senken die Preise, bis der Markt geräumt ist.")
mc("Ein Höchstpreis liegt unter dem Gleichgewichtspreis. Was ist die Folge?", ["Nachfrageüberhang, es wird knapp", "Angebotsüberhang", "keine Folge", "höhere Produktion"], 0,
   "Der niedrige Preis erhöht die Nachfrage und senkt das Angebot. Es kommt zu Knappheit, Warteschlangen oder Schwarzmarkt.")
mc("Ein Mindestpreis liegt über dem Gleichgewichtspreis. Was ist die Folge?", ["Angebotsüberhang", "Nachfrageüberhang", "Gleichgewicht", "sinkende Produktion"], 0,
   "Anbieter wollen mehr verkaufen, als die Nachfrager zum höheren Preis abnehmen. Beispiel: früher Agrarmarkt.")
match("Ordne die Preisfunktion der Wirkung zu.",
      [["Informationsfunktion", "Der Preis zeigt Knappheit und Zahlungsbereitschaft"], ["Lenkungsfunktion", "Ressourcen fließen dorthin, wo sie am dringendsten gebraucht werden"],
       ["Ausgleichsfunktion", "Der Preis bringt Angebot und Nachfrage zum Ausgleich"]],
      "Der Preis ist im Markt Signalgeber, Lenker und Ausgleicher zugleich.")
mc("Was sind Unternehmenszusammenschlüsse?", ["Verbindungen von Unternehmen zur Zusammenarbeit oder Vereinigung", "Streiks von Beschäftigten", "Konkurse von Betrieben", "Abspaltungen von Betrieben"], 0,
   "Zusammenschlüsse gibt es vom losen Zusammenwirken (Kartell) bis zur Verschmelzung (Fusion).")
mc("Warum schließen sich Unternehmen zusammen?", ["um Kosten zu senken, Marktmacht zu gewinnen und Risiken zu teilen", "um Steuern zu erhöhen", "um den Wettbewerb zu fördern",
   "um weniger Gewinn zu machen"], 0,
   "Motive sind Größenvorteile, Know-how, Marktzugang und Verringerung von Konkurrenz.")
match("Ordne die Form des Zusammenschlusses der Beschreibung zu.",
      [["Kartell", "rechtlich selbstständige Unternehmen stimmen z. B. Preise ab"], ["Konzern", "rechtlich selbstständige Unternehmen unter einheitlicher Leitung"],
       ["Trust (Fusion)", "Unternehmen verlieren ihre rechtliche Selbstständigkeit"], ["Konsortium", "zeitlich befristete Zusammenarbeit für ein Projekt"]],
      "Mit zunehmender Bindung nimmt die Selbstständigkeit der Beteiligten ab.")
tf("Preisabsprachen zwischen Wettbewerbern sind in Deutschland und der EU grundsätzlich verboten.", True,
   "Richtig. Kartelle sind nach § 1 GWB und Art. 101 AEUV verboten, weil sie Wettbewerb ausschalten.")
mc("Ein Autohersteller kauft einen Zulieferer von Bremsen. Was ist das?", ["vertikaler Zusammenschluss", "horizontaler Zusammenschluss", "diagonaler Zusammenschluss", "Kartell"], 0,
   "Vertikal = aufeinanderfolgende Produktionsstufen. Horizontal = gleiche Stufe (zwei Autohersteller). Diagonal = branchenfremd.")
mc("Zwei Supermarktketten verschmelzen. Was ist das?", ["horizontaler Zusammenschluss", "vertikaler Zusammenschluss", "diagonaler Zusammenschluss", "Konsortium"], 0,
   "Beide Unternehmen sind auf derselben Wirtschaftsstufe tätig. Dadurch sinkt der Wettbewerb.")
mc("Welche Behörde prüft in Deutschland große Fusionen auf Wettbewerbswirkungen?", ["Bundeskartellamt", "Statistisches Bundesamt", "Bundesbank", "Bundesagentur für Arbeit"], 0,
   "Fusionen ab bestimmten Umsatzschwellen müssen angemeldet werden. Bei EU-weiter Bedeutung prüft die Europäische Kommission.")
mc("Welcher Vertriebsweg ist ein indirekter Absatzweg?", ["Verkauf über den Handel", "Verkauf über den eigenen Onlineshop des Herstellers", "Verkauf im Werksverkauf", "Verkauf durch eigenen Außendienst"], 0,
   "Beim indirekten Vertrieb schalten Hersteller Zwischenhändler ein. Direkter Vertrieb geht ohne Zwischenstufen.")
match("Ordne das Kommunikationsinstrument der Beschreibung zu.",
      [["Werbung", "bezahlte Botschaft über Medien"], ["Public Relations", "Pflege des Bildes in der Öffentlichkeit"], ["Verkaufsförderung", "zeitlich begrenzte Aktionen wie Proben oder Gutscheine"],
       ["Sponsoring", "Unterstützung von Sport oder Kultur gegen Werbewirkung"]],
      "Die Kommunikationspolitik nutzt mehrere Instrumente, oft kombiniert.")
mc("Welcher Einfluss geht von Werbung auf das Konsumentenverhalten aus?", ["Sie kann Bedürfnisse wecken und Kaufentscheidungen lenken", "Sie hat nie eine Wirkung", "Sie verbietet den Kauf anderer Marken",
   "Sie ersetzt alle Informationen"], 0,
   "Werbung informiert, weckt aber auch Wünsche und prägt Marken. Verbraucher sollten ihre Wirkung kritisch prüfen.")
mc("Welches Ziel hat Markenbildung (Branding)?", ["Wiedererkennung, Vertrauen und Bindung der Kunden", "Senkung der Produktionskosten", "Verbot von Konkurrenz", "Reduzierung der Qualität"], 0,
   "Eine starke Marke kann einen höheren Preis rechtfertigen und Kunden treu halten.")
cloze("Ein Anbieter, der den Marktpreis als gegeben hinnehmen muss, heißt ___. Ein Anbieter, der den Preis selbst festlegen kann, heißt ___.",
      [["Preisnehmer", "Mengenanpasser"], ["Preissetzer", "Preisbestimmer"]], "Preisnehmer finden sich im Polypol, Preissetzer in Monopol und Oligopol.")
cloze("Liegt der Preis über dem Gleichgewichtspreis, entsteht ein ___, liegt er darunter, ein ___.",
      [["Angebotsüberhang", "Angebotsüberschuss"], ["Nachfrageüberhang", "Nachfrageüberschuss"]], "Der Markt gleicht dies über Preisanpassungen wieder aus.")
tf("Auf einem unvollkommenen Markt können Präferenzen der Käufer unterschiedliche Preise für dasselbe Gut ermöglichen.", True,
   "Richtig. Markenbindung oder Standortvorteile führen dazu, dass der Preis nicht für alle Anbieter gleich ist.")
free("Entwickle ein kurzes Marketingkonzept für ein neues Mehrwegprodukt (z. B. eine Trinkflasche). Beschreibe Zielgruppe und je eine Maßnahme zu Produkt, Preis, Vertrieb und Kommunikation.",
     "Zielgruppe: umweltbewusste Schüler und Studierende (14 bis 25). Produkt: robuste, auslaufsichere Flasche mit Designauswahl. Preis: mittleres Segment, Einführungsrabatt. "
     "Vertrieb: Onlineshop und Partnerläden. Kommunikation: Social Media mit Influencern, Aktion „Schulwasser“. Alle Maßnahmen passen zur Zielgruppe und zum Nachhaltigkeitsversprechen.",
     ["Zielgruppe benannt", "je eine Maßnahme zu allen vier P", "Stimmigkeit der Maßnahmen"])

# ------------------------------------------------------------------ Klasse 11/12: Investition, Finanzierung, Bilanz, Erfolg
topic("finanz_bilanz")
mc("Was ist eine Investition?", ["die langfristige Bindung von Kapital in Vermögenswerten, um künftig Erträge zu erzielen", "der Verbrauch von Material im Betrieb",
   "die Zahlung von Gehältern", "der Verkauf von Waren"], 0,
   "Investitionen verwandeln Geld in Anlagen, Beteiligungen oder Immaterielles, z. B. eine Maschine, Patent oder Software.")
match("Ordne die Investitionsart dem Beispiel zu.",
      [["Ersatzinvestition", "Eine verschlissene Maschine wird durch eine gleichwertige ersetzt"], ["Erweiterungsinvestition", "Eine zweite Produktionshalle erhöht die Kapazität"],
       ["Rationalisierungsinvestition", "Ein Roboter senkt die Stückkosten"]],
      "Nach dem Zweck unterscheidet man Ersatz-, Erweiterungs- und Rationalisierungsinvestitionen.")
match("Ordne die Investitionsart dem Gegenstand zu.",
      [["Sachinvestition", "Maschinen und Gebäude"], ["Finanzinvestition", "Kauf von Aktien oder Beteiligungen"], ["immaterielle Investition", "Forschung, Patente, Mitarbeiterschulung"]],
      "Nach dem Gegenstand wird zwischen Sach-, Finanz- und immateriellen Investitionen unterschieden.")
mc("Wie hängen Investition und Finanzierung zusammen?", ["Die Investition verwendet Kapital, die Finanzierung beschafft es", "Beides bedeutet dasselbe", "Die Finanzierung ist immer billiger als die Investition",
   "Investition und Finanzierung haben nichts miteinander zu tun"], 0,
   "Finanzierung = Mittelherkunft (Kapitalbeschaffung). Investition = Mittelverwendung (Kapitalanlage).")
mc("Was ist die Hauptaufgabe der Finanzwirtschaft eines Unternehmens?", ["Die Zahlungsfähigkeit (Liquidität) jederzeit sichern", "die Werbung planen", "die Löhne möglichst niedrig halten",
   "Waren herstellen"], 0,
   "Ein Unternehmen muss jederzeit zahlen können. Fehlende Liquidität kann auch bei Gewinn zur Insolvenz führen.")
match("Ordne die Finanzierungsart dem Beispiel zu.",
      [["Außenfinanzierung mit Eigenkapital", "Gesellschafter zahlen neue Einlagen ein"], ["Außenfinanzierung mit Fremdkapital", "Aufnahme eines Bankkredits"],
       ["Innenfinanzierung", "Gewinne bleiben im Unternehmen (Selbstfinanzierung)"]],
      "Außenfinanzierung führt Kapital von außen zu, Innenfinanzierung stammt aus dem Umsatzprozess des Unternehmens.")
mc("Welche Aussage über Eigenkapital ist richtig?", ["Es wird von den Eigentümern bereitgestellt und haftet für Verluste", "Es muss an einem festen Termin zurückgezahlt werden",
   "Es besteht aus Krediten von Banken", "Es hat keinen Einfluss auf die Kreditwürdigkeit"], 0,
   "Eigenkapital ist Haftungskapital und stärkt das Vertrauen von Banken. Fremdkapital muss zurückgezahlt und verzinst werden.")
mc("Was ist ein Vorteil der Fremdfinanzierung?", ["Zinsen sind steuerlich abzugsfähig und die Eigentümer behalten ihre Mitbestimmung", "Es gibt keine Rückzahlungspflicht", "Sie ist immer billiger als Eigenkapital",
   "Gläubiger haften für Verluste"], 0,
   "Zinsen mindern den steuerpflichtigen Gewinn. Gläubiger erhalten kein Stimmrecht. Dafür steigen Zins- und Tilgungsverpflichtungen.")
match("Ordne die Finanzierungsform der Beschreibung zu.",
      [["Leasing", "Nutzung eines Gegenstands gegen Raten, ohne ihn zu kaufen"], ["Factoring", "Verkauf von Forderungen an ein Unternehmen gegen sofortige Auszahlung"],
       ["Aktienemission", "Ausgabe neuer Anteile an Anleger"], ["Lieferantenkredit", "Waren werden geliefert, bezahlt wird später"]],
      "Leasing und Factoring sind Sonderformen, die Liquidität schonen.")
mc("Was ist ein Vorteil von Leasing für ein Start-up?", ["Es muss nicht sofort hohe Anschaffungskosten aufbringen", "Es erwirbt automatisch Eigentum", "Es zahlt keine Raten", "Es erhält immer die günstigsten Konditionen"], 0,
   "Leasing schont die Liquidität. Nachteil: Die Summe der Raten ist oft höher als der Kaufpreis, und das Eigentum bleibt beim Leasinggeber.")
mc("Was geschieht bei Factoring?", ["Ein Unternehmen verkauft Kundenforderungen an eine Factoringgesellschaft und erhält sofort Geld", "Ein Unternehmen verkauft seine Maschinen",
   "Die Bank schenkt Kapital", "Der Staat zahlt Subventionen"], 0,
   "Das Unternehmen erhält schneller Liquidität, übergibt aber das Einzugsrisiko (je nach Vertrag) und zahlt eine Gebühr.")
mc("Was bedeutet Selbstfinanzierung?", ["Gewinne werden nicht ausgeschüttet, sondern im Unternehmen behalten (Rücklagen)", "Das Unternehmen nimmt einen Kredit auf",
   "Die Eigentümer zahlen neues Kapital ein", "Der Staat gibt einen Zuschuss"], 0,
   "Selbstfinanzierung ist Innenfinanzierung aus dem Gewinn. Sie erhöht das Eigenkapital ohne neue Einlagen.")
mc("Was beschreibt der Lohmann-Ruchti-Effekt?", ["Abschreibungsgelder fließen in neue Maschinen zurück und erhöhen mit der Zeit die Kapazität", "Löhne steigen mit der Inflation",
   "Preise steigen durch höhere Löhne", "Aktien steigen durch Kapitalerhöhung"], 0,
   "Die über den Preis verdienten Abschreibungen werden reinvestiert. So kann mit der Zeit mehr Kapital gebunden und die Kapazität vergrößert werden.")
tf("Rückstellungen sind Verbindlichkeiten, deren Höhe oder Fälligkeit noch ungewiss ist, und stellen bis zur Auszahlung zinslos Kapital zur Verfügung.", True,
   "Richtig. Beispiel: Rückstellung für einen drohenden Gerichtsprozess oder Pensionen. Sie mindern den Gewinn und halten Geld im Unternehmen.")
match("Ordne den Begriff aus dem Jahresabschluss der Beschreibung zu.",
      [["Rückstellung", "Vorsorge für eine ungewisse Verbindlichkeit"], ["Rücklage", "aus dem Gewinn gebildeter Teil des Eigenkapitals"], ["Abschreibung", "Erfassung des Wertverlusts von Anlagegütern"]],
      "Rückstellungen sind Fremdkapital, Rücklagen Eigenkapital. Abschreibungen verteilen die Anschaffungskosten auf die Nutzungsdauer.")
calc("Eine Maschine kostet 60000 €, die Nutzungsdauer beträgt 5 Jahre, der Restwert 0 €. Wie hoch ist die jährliche lineare Abschreibung?", "12000 €", "60000 : 5 = 12000 € pro Jahr.")
calc("Maschine: Anschaffungskosten 60000 €, jährliche Abschreibung 12000 €. Wie hoch ist der Buchwert nach zwei Jahren?", "36000 €", "60000 − 2 · 12000 = 36000 €.")
calc("Anschaffungskosten 45000 €, Restwert 5000 €, Nutzungsdauer 8 Jahre. Wie hoch ist die lineare Abschreibung pro Jahr?", "5000 €", "(45000 − 5000) : 8 = 5000 € pro Jahr.")
calc("Ein Fahrzeug (Anschaffung 30000 €) wird degressiv mit 20 % vom Buchwert abgeschrieben. Wie hoch ist der Buchwert nach dem ersten Jahr?", "24000 €",
     "30000 · 0,8 = 24000 €. Abschreibung im ersten Jahr: 6000 €.")
mc("Was unterscheidet die degressive von der linearen Abschreibung?", ["Die degressive Abschreibung ist anfangs höher und sinkt von Jahr zu Jahr", "Die lineare Abschreibung wird jährlich größer",
   "Beide sind identisch", "Die degressive Abschreibung entfällt im ersten Jahr"], 0,
   "Bei der linearen Methode bleibt der Betrag gleich. Bei der degressiven richtet er sich nach dem sinkenden Restbuchwert.")
mc("Was ist ein Bezugsrecht bei einer Kapitalerhöhung?", ["Das Recht der Altaktionäre, neue Aktien vorrangig zu beziehen", "Das Recht auf Dividende", "Das Recht, Aktien zu verkaufen", "Das Recht auf Mitbestimmung im Betriebsrat"], 0,
   "So können Altaktionäre ihren Anteil am Unternehmen behalten und werden vor Verwässerung geschützt.")
mc("Was bedeutet das Bezugsverhältnis 4 : 1?", ["Auf vier alte Aktien kann eine neue Aktie bezogen werden", "Eine alte Aktie berechtigt zu vier neuen Aktien", "Der Preis sinkt um 4 %", "Vier Aktionäre teilen eine Aktie"], 0,
   "Aus dem Verhältnis von altem Grundkapital zur Kapitalerhöhung ergibt sich, wie viele alte Aktien für eine neue nötig sind.")
mc("Was ist ein Agio?", ["Aufpreis des Ausgabekurses über den Nennwert einer Aktie", "Abschlag vom Nennwert", "Steuer auf Dividenden", "Bearbeitungsgebühr der Bank"], 0,
   "Das Agio fließt in die Kapitalrücklage und stärkt das Eigenkapital.")
calc("Der Nennwert einer Aktie beträgt 1 €, der Ausgabekurs 12 €. Wie hoch ist das Agio je Aktie?", "11 €", "12 − 1 = 11 € Agio.")
calc("Alte Aktie: 40 €. Neue Aktie: 25 € (Bezugspreis). Bezugsverhältnis 4 : 1. Wie hoch ist der Mischkurs?", "37 €",
     "Mischkurs = (4 · 40 + 1 · 25) : 5 = 185 : 5 = 37 €.")
calc("Alter Kurs 40 €, Mischkurs 37 €. Wie hoch ist der rechnerische Wert des Bezugsrechts?", "3 €", "Bezugsrechtswert = alter Kurs − Mischkurs = 40 − 37 = 3 €.")
mc("Was sagt die horizontale Finanzierungsregel (goldene Finanzierungsregel)?", ["Langfristig gebundenes Vermögen soll langfristig finanziert werden", "Das Eigenkapital muss gleich dem Fremdkapital sein",
   "Das Umlaufvermögen muss mit Eigenkapital finanziert werden", "Kredite müssen innerhalb eines Monats getilgt werden"], 0,
   "Das ist die Fristenkongruenz („Banker's Rule“): Die Kapitalbindung im Vermögen soll zur Kapitalüberlassungsdauer passen.")
mc("Was besagt die vertikale Finanzierungsregel?", ["Das Verhältnis von Eigenkapital zu Fremdkapital soll ausgewogen sein, z. B. Eigenkapital mindestens ein Drittel der Bilanzsumme", "Anlagevermögen und Umlaufvermögen sind gleich groß",
   "Alle Schulden müssen sofort getilgt werden", "Das Fremdkapital muss das Eigenkapital übersteigen"], 0,
   "Die vertikale Regel betrachtet die Kapitalstruktur (Passivseite). Zu wenig Eigenkapital erhöht das Insolvenzrisiko.")
mc("Wofür steht die Bilanz?", ["Gegenüberstellung von Vermögen (Aktiva) und Kapital (Passiva) zu einem Stichtag", "Aufstellung aller Aufwendungen und Erträge eines Jahres",
   "Liste aller Mitarbeitenden", "Plan der künftigen Einnahmen"], 0,
   "Die Bilanz ist eine Stichtagsrechnung. Die Gewinn- und Verlustrechnung dagegen eine Zeitraumrechnung.")
match("Ordne den Bilanzposten der Seite zu.",
      [["Maschinen", "Aktiva, Anlagevermögen"], ["Warenbestand", "Aktiva, Umlaufvermögen"], ["Eigenkapital", "Passiva"], ["Bankdarlehen", "Passiva, Fremdkapital"]],
      "Die Aktivseite zeigt die Mittelverwendung, die Passivseite die Mittelherkunft.")
mc("Welche Gleichung gilt für die Bilanz?", ["Summe Aktiva = Summe Passiva", "Vermögen < Kapital", "Eigenkapital = Fremdkapital", "Anlagevermögen = Umlaufvermögen"], 0,
   "Jedes Vermögen muss irgendwie finanziert sein: Die beiden Bilanzseiten sind immer gleich groß.")
calc("Das Anlagevermögen beträgt 400000 €, das Umlaufvermögen 250000 €. Das Eigenkapital beträgt 300000 €. Wie hoch ist das Fremdkapital?", "350000 €",
     "Bilanzsumme = 400000 + 250000 = 650000 €. Fremdkapital = 650000 − 300000 = 350000 €.")
calc("Eigenkapital 200000 €, Fremdkapital 300000 €. Wie hoch ist die Eigenkapitalquote?", "40 %", "Eigenkapitalquote = EK : Bilanzsumme · 100 = 200000 : 500000 · 100 = 40 %.")
calc("Eigenkapital 200000 €, Fremdkapital 300000 €. Wie hoch ist der Verschuldungsgrad (Fremdkapital in Prozent des Eigenkapitals)?", "150 %",
     "Verschuldungsgrad = Fremdkapital : Eigenkapital · 100 = 300000 : 200000 · 100 = 150 %.")
mc("Zu welchem Bereich gehört eine Forderung aus Lieferungen und Leistungen?", ["Umlaufvermögen", "Anlagevermögen", "Eigenkapital", "Rücklagen"], 0,
   "Forderungen werden in absehbarer Zeit zu Geld und gehören zum Umlaufvermögen, ebenso Vorräte und Kasse.")
mc("Was geschieht mit der Bilanz, wenn ein Unternehmen Waren auf Ziel (Rechnung) einkauft?", ["Der Warenbestand und die Verbindlichkeiten steigen (Bilanzverlängerung)", "Der Warenbestand sinkt und die Kasse steigt",
   "Das Eigenkapital steigt", "Nichts verändert sich"], 0,
   "Aktiva (Waren) und Passiva (Verbindlichkeiten) nehmen um denselben Betrag zu: Aktiv-Passiv-Mehrung.")
mc("Welcher Vorgang ist ein Aktivtausch?", ["Barzahlung eines Kunden für eine offene Forderung", "Kreditaufnahme zum Kauf einer Maschine", "Gewinnausschüttung", "Rückzahlung eines Darlehens aus der Kasse"], 0,
   "Beim Aktivtausch tauschen zwei Aktivposten die Beträge, hier Forderungen gegen Kasse. Die Bilanzsumme bleibt gleich.")
mc("Was gehört zu den Erfolgskonten?", ["Aufwands- und Ertragskonten", "Kassenkonto und Bankkonto", "Eigenkapitalkonto", "Forderungs- und Verbindlichkeitenkonten"], 0,
   "Erfolgskonten erfassen Aufwendungen und Erträge. Sie werden über die Gewinn- und Verlustrechnung abgeschlossen.")
match("Ordne das Konto der Art zu.",
      [["Kasse", "Bestandskonto (Aktiv)"], ["Verbindlichkeiten", "Bestandskonto (Passiv)"], ["Mietaufwand", "Erfolgskonto (Aufwand)"], ["Zinserträge", "Erfolgskonto (Ertrag)"]],
      "Bestandskonten zeigen Bestände, Erfolgskonten Veränderungen des Eigenkapitals durch Aufwand und Ertrag.")
calc("Erträge 520000 €, Aufwendungen 470000 €. Wie hoch ist der Jahresüberschuss?", "50000 €", "Erfolg = Erträge − Aufwendungen = 520000 − 470000 = 50000 €.")
mc("Wie wirkt ein Jahresüberschuss auf das Eigenkapital (ohne Ausschüttung)?", ["Das Eigenkapital steigt", "Das Eigenkapital sinkt", "Es bleibt unverändert", "Das Fremdkapital sinkt automatisch"], 0,
   "Gewinn erhöht das Eigenkapital. Verlust mindert es.")
mc("Wie lautet der Buchungssatz für den Barkauf von Waren für 500 € (Wareneinsatz)?", ["Wareneinsatz an Kasse", "Kasse an Wareneinsatz", "Verbindlichkeiten an Kasse", "Kasse an Forderungen"], 0,
   "Soll (Aufwand, Zunahme) an Haben (Kasse nimmt ab). Man liest „Soll an Haben“.")
mc("Wie lautet der Buchungssatz, wenn ein Kunde eine offene Rechnung bar bezahlt?", ["Kasse an Forderungen", "Forderungen an Kasse", "Kasse an Verbindlichkeiten", "Verbindlichkeiten an Kasse"], 0,
   "Die Kasse nimmt zu (Soll), die Forderung nimmt ab (Haben).")
mc("Was ist ein Merkmal der doppelten Buchführung?", ["Jeder Geschäftsvorfall wird auf mindestens zwei Konten erfasst (Soll und Haben)", "Jeder Geschäftsvorfall wird zweimal bezahlt",
   "Es gibt zwei Bilanzen pro Tag", "Jede Buchung wird doppelt kontrolliert"], 0,
   "Das Prinzip „Soll gleich Haben“ ermöglicht Kontrolle und die Erfolgsermittlung über Bestands- und Erfolgskonten.")
mc("Was regelt das Handelsgesetzbuch (HGB) in Bezug auf die Bilanz?", ["Kaufleute müssen Bücher führen und einen Jahresabschluss aufstellen", "Wie hoch die Dividende sein muss",
   "Wie viele Aktien ausgegeben werden", "Wie hoch die Löhne sein müssen"], 0,
   "Nach § 238 HGB sind Kaufleute zur Buchführung verpflichtet. Nach § 242 HGB sind Eröffnungsbilanz und Jahresabschluss aufzustellen.")
mc("Was ist die Liquidität eines Unternehmens?", ["Fähigkeit, Zahlungsverpflichtungen fristgerecht zu erfüllen", "Höhe des Gewinns", "Menge der Lagerbestände", "Höhe des Eigenkapitals"], 0,
   "Zahlungsfähigkeit ist Voraussetzung für das Fortbestehen. Eine dauerhafte Zahlungsunfähigkeit ist ein Insolvenzgrund.")
calc("Flüssige Mittel 40000 €, Forderungen 60000 €, kurzfristige Verbindlichkeiten 100000 €. Wie hoch ist die Liquidität 2. Grades?", "100 %",
     "(40000 + 60000) : 100000 · 100 = 100 %. Ein Wert von mindestens 100 % gilt als solide.")
calc("Eigenkapital 300000 €, Anlagevermögen 450000 €. Wie hoch ist der Anlagendeckungsgrad I (auf eine Stelle nach dem Komma gerundet)?", "66,7 %", "300000 : 450000 · 100 = 66,67 … ≈ 66,7 %. Ideal wäre ≥ 100 % (Anlagevermögen durch Eigenkapital gedeckt).")
calc("Jahresüberschuss 40000 €, Abschreibungen 25000 €. Wie hoch ist der vereinfachte Cash-Flow (Jahresüberschuss + Abschreibungen)?", "65000 €",
     "Der Cash-Flow zeigt die selbst erwirtschafteten Mittel für Investitionen, Tilgung und Ausschüttung: 40000 + 25000 = 65000 €.")
calc("Gewinn 30000 €, Eigenkapital 300000 €. Wie hoch ist die Eigenkapitalrentabilität?", "10 %", "30000 : 300000 · 100 = 10 %.")
calc("Gewinn 30000 €, Umsatz 600000 €. Wie hoch ist die Umsatzrentabilität?", "5 %", "30000 : 600000 · 100 = 5 %.")
mc("Was beschreibt der Leverage-Effekt?", ["Mehr Fremdkapital erhöht die Eigenkapitalrentabilität, solange die Gesamtkapitalrentabilität über dem Fremdkapitalzins liegt",
   "Mehr Fremdkapital senkt immer das Risiko", "Der Zins steigt mit der Gewinnhöhe", "Ein Unternehmen ist zahlungsunfähig"], 0,
   "Der Hebel wirkt in beide Richtungen: Bei Verlusten und niedriger Rendite verstärkt Fremdkapital den Rückgang.")
calc("Das Gesamtkapital beträgt 1000000 € (davon 400000 € Eigenkapital). Der Gewinn vor Zinsen beträgt 100000 €, der Fremdkapitalzins 5 % auf 600000 € = 30000 €. Wie hoch ist die Eigenkapitalrentabilität (Gewinn nach Zinsen : Eigenkapital)?", "17,5 %",
     "Gewinn nach Zinsen = 100000 − 30000 = 70000 €. 70000 : 400000 · 100 = 17,5 %. Gesamtkapitalrentabilität: 10 %, größer als Zins 5 % → positiver Leverage.")
mc("Welches Risiko entsteht bei hoher Verschuldung, wenn die Gesamtkapitalrentabilität unter den Fremdkapitalzins fällt?", ["Die Eigenkapitalrentabilität sinkt stärker (negativer Leverage)", "Die Rentabilität steigt weiter",
   "Es entsteht keine Wirkung", "Das Fremdkapital fällt weg"], 0,
   "Zinszahlungen bleiben fest, auch wenn der Gewinn einbricht. Das verstärkt Verluste.")
cloze("Die ___ zeigt das Vermögen und das Kapital zu einem Stichtag, die ___ zeigt Erträge und Aufwendungen eines Zeitraums.",
      [["Bilanz"], ["Gewinn- und Verlustrechnung", "GuV", "Gewinn und Verlustrechnung"]], "Beide zusammen bilden den Kern des Jahresabschlusses.")
cloze("Die Aktivseite der Bilanz zeigt die Mittel___, die Passivseite die Mittel___.", [["verwendung"], ["herkunft"]],
      "Aktiva = Verwendung des Kapitals (Vermögen), Passiva = Herkunft (Eigen- und Fremdkapital).")
order("Bringe die Schritte des Jahresabschlusses in eine sinnvolle Reihenfolge.",
      ["Inventur durchführen", "Erfolgskonten über die GuV abschließen", "Gewinn oder Verlust auf das Eigenkapitalkonto buchen", "Schlussbilanz aufstellen"],
      "Erst werden Bestände erfasst, dann der Erfolg über die GuV ermittelt und dem Eigenkapital zugeschrieben. Zuletzt entsteht die Schlussbilanz.")
tf("Ein Unternehmen kann trotz Gewinn zahlungsunfähig werden, wenn Zahlungen zu spät eingehen.", True,
   "Richtig. Gewinn und Liquidität sind verschiedene Größen. Hohe Forderungen und knappe Kasse können zur Zahlungsunfähigkeit führen.")
free("Ein Unternehmen will eine Maschine für 200000 € kaufen. Vergleiche Kredit und Leasing und erläutere, welche Finanzierung zu einem jungen Betrieb mit wenig Eigenkapital passt.",
     "Kredit: Eigentum an der Maschine, Zinsen und Tilgung, Sicherheiten nötig, Belastung der Bilanz. Leasing: geringere Anfangsbelastung, Rate als Aufwand, Maschine gehört dem Leasinggeber, "
     "insgesamt oft teurer. Für ein junges Unternehmen mit wenig Eigenkapital ist Leasing meist günstiger, weil es die Liquidität schont. Entscheidend sind Gesamtkosten und Nutzungsdauer.",
     ["je zwei Eigenschaften von Kredit und Leasing", "begründete Empfehlung"])

# ------------------------------------------------------------------ Klasse 11/12: Vertragslehre und Pflichtverletzungen beim Kauf
topic("vertrag_kauf_q")
mc("Was versteht man unter Rechtsfähigkeit?", ["die Fähigkeit, Träger von Rechten und Pflichten zu sein", "die Fähigkeit, wirksame Verträge zu schließen", "die Fähigkeit, Straftaten zu begehen",
   "die Fähigkeit, vor Gericht zu klagen, ohne Anwalt"], 0,
   "Rechtsfähig ist jeder Mensch ab Vollendung der Geburt (§ 1 BGB). Auch juristische Personen wie GmbH oder Verein sind rechtsfähig.")
match("Ordne den Personentyp dem Beispiel zu.",
      [["natürliche Person", "ein Mensch, z. B. Mia"], ["juristische Person des Privatrechts", "eine GmbH oder ein eingetragener Verein"], ["juristische Person des öffentlichen Rechts", "eine Gemeinde oder eine Universität"]],
      "Natürliche Personen sind Menschen, juristische Personen sind rechtlich geschaffene Einheiten, die Rechte und Pflichten haben können.")
match("Ordne die Stufe der Geschäftsfähigkeit dem Alter zu.",
      [["geschäftsunfähig", "unter 7 Jahren"], ["beschränkt geschäftsfähig", "7 bis 17 Jahre"], ["voll geschäftsfähig", "ab 18 Jahren"]],
      "§§ 104, 106, 2 BGB. Geschäftsunfähig sind außerdem Menschen mit krankhafter Störung der Geistestätigkeit, die ihren Willen nicht frei bestimmen können.")
mc("Wie ist die Willenserklärung eines 5-jährigen Kindes rechtlich zu bewerten?", ["nichtig", "wirksam", "schwebend unwirksam", "anfechtbar"], 0,
   "Willenserklärungen Geschäftsunfähiger sind nichtig (§ 105 BGB). Nur die Eltern können wirksam handeln.")
mc("Wie ist ein Vertrag zu bewerten, den ein 16-Jähriger ohne Zustimmung der Eltern schließt (nicht nur vorteilhaft)?", ["schwebend unwirksam, bis die Eltern genehmigen", "sofort wirksam", "sofort nichtig", "anfechtbar durch den Verkäufer"], 0,
   "Ohne Einwilligung hängt die Wirksamkeit von der Genehmigung der gesetzlichen Vertreter ab (§ 108 BGB).")
mc("Was regelt der „Taschengeldparagraph“ (§ 110 BGB)?", ["Verträge Minderjähriger sind wirksam, wenn sie mit eigenen Mitteln vollständig erfüllt werden, die ihnen überlassen wurden", "Minderjährige dürfen nie Verträge schließen",
   "Eltern müssen alle Verträge bezahlen", "Minderjährige dürfen Ratenverträge ohne Zustimmung schließen"], 0,
   "Das gilt für Mittel, die zu diesem Zweck oder zur freien Verfügung überlassen wurden. Ratenkäufe sind davon nicht gedeckt.")
mc("Welche Rechtsgeschäfte darf ein beschränkt Geschäftsfähiger allein wirksam abschließen?", ["solche, die ihm nur einen rechtlichen Vorteil bringen, z. B. eine Schenkung", "Käufe mit hohem Preis", "Kreditverträge",
   "Mietverträge für eine Wohnung"], 0,
   "§ 107 BGB: Nur lediglich rechtlich vorteilhafte Geschäfte bedürfen keiner Einwilligung.")
mc("Lea (15) kauft von ihrem Taschengeld ein Buch für 12 € bar. Ist der Kauf wirksam?", ["Ja, nach § 110 BGB", "Nein, nur mit Genehmigung der Eltern", "Nein, weil sie unter 16 ist", "Nur wenn der Verkäufer zustimmt"], 0,
   "Das Buch wird sofort mit eigenen Mitteln bezahlt. Der Vertrag gilt damit von Anfang an als wirksam.")
mc("Jonas (17) schließt ohne Wissen der Eltern einen Handyvertrag über 24 Monate mit monatlicher Zahlung. Wie ist der Vertrag zu beurteilen?", ["schwebend unwirksam, Genehmigung der Eltern erforderlich", "wirksam, weil er fast 18 ist",
   "wirksam, weil Mobilfunk Taschengeld ist", "nichtig von Anfang an"], 0,
   "Ein Vertrag mit Ratenzahlung ist nicht „bewirkt“ im Sinne von § 110 BGB. Ohne Genehmigung bleibt er unwirksam.")
mc("Was geschieht, wenn die Eltern einen schwebend unwirksamen Vertrag genehmigen?", ["Er wird von Anfang an wirksam", "Er wird erst ab der Genehmigung wirksam", "Er wird nichtig", "Er muss neu abgeschlossen werden"], 0,
   "Die Genehmigung wirkt zurück (§ 184 BGB). Verweigern die Eltern, ist der Vertrag endgültig unwirksam.")
mc("Der Verkäufer fordert die Eltern auf, einen schwebend unwirksamen Vertrag zu genehmigen. Sie äußern sich nicht. Was gilt nach zwei Wochen?", ["Die Genehmigung gilt als verweigert (§ 108 Abs. 2 BGB)", "Die Genehmigung gilt automatisch als erteilt",
   "Der Verkäufer kann auf Zahlung klagen", "Der Minderjährige muss die Ware behalten"], 0,
   "Nach der Aufforderung durch den Vertragspartner muss die Genehmigung innerhalb von zwei Wochen erklärt werden. Schweigen bedeutet Verweigerung.")
mc("Was versteht man unter Deliktsfähigkeit?", ["die Fähigkeit, für unerlaubte Handlungen zivilrechtlich verantwortlich zu sein", "die Fähigkeit, Verträge zu schließen",
   "die Fähigkeit, Gerichtsurteile zu vollstrecken", "die Fähigkeit, ein Geschäft zu führen"], 0,
   "Nach § 828 BGB sind Kinder unter 7 nicht deliktsfähig, im Straßenverkehr unter 10. Ab 7 bzw. 10 haften sie nur bei Einsichtsfähigkeit.")
mc("Was ist eine Willenserklärung?", ["die Äußerung eines Willens, die eine Rechtsfolge herbeiführen soll", "jedes Gespräch über Wünsche", "eine Erklärung vor dem Standesamt",
   "die Zusage eines Gerichts"], 0,
   "Beispiele: Angebot, Annahme, Kündigung, Anfechtung. Sie ist Kernbestandteil jedes Rechtsgeschäfts.")
match("Ordne die Form der Willenserklärung dem Beispiel zu.",
      [["ausdrücklich", "Ich möchte das Fahrrad für 80 € kaufen"], ["konkludent (schlüssiges Verhalten)", "Legen von Waren auf das Kassenband"], ["Schweigen", "keine Antwort auf ein Angebot (grundsätzlich keine Zustimmung)"]],
      "Auch durch schlüssiges Verhalten kann man Willen erklären. Schweigen gilt grundsätzlich nicht als Zustimmung.")
mc("Welche Bestandteile hat der innere Tatbestand einer Willenserklärung?", ["Handlungswille, Erklärungsbewusstsein, Geschäftswille", "Preis, Menge, Qualität", "Name, Anschrift, Unterschrift", "Alter, Beruf, Einkommen"], 0,
   "Handlungswille: bewusstes Handeln. Erklärungsbewusstsein: Bewusstsein, etwas rechtlich Erhebliches zu erklären. Geschäftswille: Wille zu einem bestimmten Rechtsgeschäft.")
match("Ordne die Art der Willenserklärung der Beschreibung zu.",
      [["empfangsbedürftige Willenserklärung", "muss einer anderen Person zugehen, z. B. Kündigung"], ["nicht empfangsbedürftige Willenserklärung", "wird schon mit der Abgabe wirksam, z. B. Testament"]],
      "Die meisten Willenserklärungen sind empfangsbedürftig und werden erst mit Zugang wirksam.")
mc("Wann wird eine Willenserklärung unter Abwesenden wirksam?", ["wenn sie dem Empfänger zugeht (§ 130 BGB)", "wenn sie abgeschickt wird", "wenn der Empfänger sie liest", "nach drei Tagen"], 0,
   "Zugegangen ist sie, wenn sie so in den Machtbereich des Empfängers gelangt, dass dieser unter normalen Umständen Kenntnis nehmen kann, z. B. Einwurf in den Briefkasten.")
mc("Jonas wirft einen Brief mit Kündigung abends um 22 Uhr in den Briefkasten des Vermieters. Wann geht sie in der Regel zu?", ["am nächsten Tag zur üblichen Leerungszeit", "sofort um 22 Uhr", "erst nach drei Tagen", "wenn der Vermieter antwortet"], 0,
   "Nach der Verkehrsanschauung ist der Zugang erst dann gegeben, wenn der Empfänger normalerweise den Briefkasten leert.")
mc("Bis wann kann man eine Willenserklärung unter Abwesenden widerrufen?", ["bis spätestens gleichzeitig mit dem Zugang", "nur bis zur Absendung", "bis eine Woche nach dem Zugang", "gar nicht"], 0,
   "§ 130 Abs. 1 Satz 2 BGB: Der Widerruf muss dem Empfänger vor oder gleichzeitig mit der Erklärung zugehen.")
mc("Wie kommt ein Vertrag grundsätzlich zustande?", ["durch Antrag und Annahme, die inhaltlich übereinstimmen", "durch einseitigen Beschluss des Verkäufers", "durch Eintragung ins Handelsregister",
   "durch Zahlung der Steuer"], 0,
   "Zwei übereinstimmende Willenserklärungen (Antrag und Annahme) bilden den Vertrag.")
mc("Ein Schuhgeschäft stellt Schuhe mit Preisschild ins Schaufenster. Was ist das rechtlich?", ["Aufforderung an Kunden, ein Angebot abzugeben (invitatio ad offerendum)", "verbindliches Angebot, das jeder annehmen kann", "Annahme eines Angebots",
   "Schenkungsversprechen"], 0,
   "Der Händler will sich nicht an alle Interessenten binden. Das Angebot gibt der Kunde an der Kasse ab, die Annahme erklärt der Händler.")
mc("Der Kunde bietet 90 € für das Fahrrad, der Verkäufer antwortet: „Nur 100 €.“ Wie ist das rechtlich zu werten?", ["als Ablehnung verbunden mit einem neuen Antrag (§ 150 Abs. 2 BGB)", "als Annahme", "als Widerruf", "als Schenkung"], 0,
   "Eine Annahme mit Änderungen gilt als neuer Antrag. Ein Vertrag entsteht erst, wenn die andere Seite zustimmt.")
mc("Wie lange ist man an einen Antrag unter Anwesenden gebunden?", ["nur bis zum Ende des Gesprächs", "eine Woche", "einen Monat", "unbegrenzt"], 0,
   "Unter Anwesenden kann der Antrag nur sofort angenommen werden (§ 147 BGB). Unter Abwesenden gilt eine angemessene Frist.")
match("Ordne die Freiheit der Vertragsfreiheit zu.",
      [["Abschlussfreiheit", "Man darf frei entscheiden, ob und mit wem man einen Vertrag schließt"], ["Inhaltsfreiheit", "Die Vertragsparteien gestalten den Inhalt selbst"],
       ["Formfreiheit", "Verträge sind meist formlos wirksam, z. B. mündlich"]],
      "Vertragsfreiheit gehört zur Privatautonomie. Sie wird durch Gesetze begrenzt.")
mc("Welcher Vertrag bedarf einer besonderen Form?", ["Grundstückskaufvertrag (notarielle Beurkundung)", "Kauf eines Brotes", "mündlicher Kauf eines Fahrrads", "Tauschgeschäft unter Freunden"], 0,
   "§ 311b BGB: Verträge über Grundstücke müssen notariell beurkundet werden. Das schützt vor Übereilung und sichert Beweis.")
mc("Welche Folge hat ein Formverstoß, wenn das Gesetz eine Form vorschreibt?", ["Der Vertrag ist nichtig (§ 125 BGB)", "Der Vertrag bleibt voll wirksam", "Der Vertrag ist nur anfechtbar", "Der Vertrag wird genehmigt"], 0,
   "Die Form dient der Sicherheit. Ohne sie ist das Geschäft in der Regel nichtig.")
mc("Welche Grenze der Vertragsfreiheit ist ein Abschlusszwang?", ["Ein Energieversorger muss Haushalte in der Grundversorgung beliefern", "Jeder muss Versicherungen abschließen, die ihm angeboten werden",
   "Jeder Verkäufer muss jedes Angebot annehmen", "Jeder Kunde muss Waren kaufen"], 0,
   "Abschlusszwang gibt es für lebensnotwendige Leistungen, z. B. Grundversorgung mit Strom, Gas oder Wasser.")
mc("Was macht ein Vertrag, der gegen die guten Sitten verstößt (z. B. Wucher)?", ["Er ist nichtig (§ 138 BGB)", "Er ist wirksam", "Er ist nur durch Genehmigung wirksam", "Er ist nur schwebend unwirksam"], 0,
   "Sittenwidrige Rechtsgeschäfte, z. B. Wucherzinsen, sind nichtig.")
match("Ordne Rechtsgeschäft und Realakt der Beschreibung zu.",
      [["Rechtsgeschäft", "enthält mindestens eine Willenserklärung und führt eine gewollte Rechtsfolge herbei"], ["Realakt", "tatsächliches Handeln, bei dem die Rechtsfolge kraft Gesetz eintritt, z. B. Verarbeitung"]],
      "Beim Realakt kommt es auf den Willen zur Rechtsfolge nicht an, beim Rechtsgeschäft schon.")
mc("Welches Beispiel ist ein einseitiges Rechtsgeschäft?", ["Kündigung eines Mietvertrags", "Kaufvertrag", "Mietvertrag", "Schenkungsvertrag"], 0,
   "Beim einseitigen Rechtsgeschäft genügt die Willenserklärung einer Seite. Verträge sind mehrseitig.")
mc("Was sagt das Trennungs- und Abstraktionsprinzip aus?", ["Verpflichtungs- und Verfügungsgeschäft sind rechtlich getrennt zu betrachten", "Ein Vertrag besteht nur, wenn die Ware übergeben wurde",
   "Kaufvertrag und Zahlung sind dasselbe Geschäft", "Eigentum geht mit der Unterschrift über"], 0,
   "Der Kaufvertrag (§ 433 BGB) verpflichtet, die Übereignung (§ 929 BGB) erfüllt. Dadurch bleibt das Verfügungsgeschäft auch bei Mängeln des Kaufvertrags in der Regel wirksam.")
tf("Beim Kauf eines Brötchens am Kiosk liegen rechtlich mehrere Rechtsgeschäfte vor: Kaufvertrag, Übereignung der Ware und Übereignung des Geldes.", True,
   "Richtig. Man spricht vom Trennungsprinzip. Im Alltag laufen alle Geschäfte gleichzeitig ab.")
match("Ordne die Vertragsart dem Beispiel zu.",
      [["Kaufvertrag (§ 433 BGB)", "Ware gegen Geld"], ["Mietvertrag (§ 535 BGB)", "Gebrauchsüberlassung gegen Miete"], ["Schenkungsvertrag (§ 516 BGB)", "unentgeltliche Zuwendung"],
       ["Darlehensvertrag (§ 488 BGB)", "Überlassung von Geld mit Rückzahlungspflicht"]],
      "Jeder Vertragstyp hat eigene Pflichten der Parteien.")
mc("Worin unterscheiden sich Werkvertrag und Dienstvertrag?", ["Beim Werkvertrag wird ein Erfolg geschuldet, beim Dienstvertrag eine Tätigkeit", "Beim Dienstvertrag wird ein Erfolg geschuldet",
   "Beim Werkvertrag wird nur Zeit bezahlt", "Es gibt keinen Unterschied"], 0,
   "Beispiel Werkvertrag: Reparatur wird erledigt. Dienstvertrag: Arzt, Lehrer, Arbeitnehmer schulden die Tätigkeit, nicht den Heilerfolg.")
mc("Was ist die Pflicht des Verkäufers beim Kaufvertrag?", ["die Sache frei von Sach- und Rechtsmängeln zu übergeben und das Eigentum zu verschaffen", "den Kaufpreis zu zahlen",
   "die Ware zu bewerben", "den Käufer zu beraten, was er kaufen soll"], 0,
   "§ 433 Abs. 1 BGB. Der Käufer muss den Preis zahlen und die Ware abnehmen (Abs. 2).")
mc("Welche Pflichtverletzungen unterscheidet man beim Kaufvertrag in der Praxis häufig?", ["mangelhafte Lieferung, Lieferverzug und Zahlungsverzug", "Preiserhöhung und Preissenkung", "Werbung und Absatz",
   "Zinsen und Tilgung"], 0,
   "Der Verkäufer kann mangelhaft oder zu spät liefern. Der Käufer kann mit der Zahlung in Verzug geraten.")
match("Ordne die Art des Sachmangels dem Beispiel zu.",
      [["Mangel der vereinbarten Beschaffenheit", "Das Handy hat nicht den vereinbarten Speicher"], ["Mangel der üblichen Verwendbarkeit", "Das Fahrrad hat Bremsen, die nicht funktionieren"],
       ["Montagemangel", "Der Schrank wird falsch aufgebaut"], ["Falschlieferung (Aliud)", "Es wird ein anderes Modell geliefert als bestellt"]],
      "§ 434 BGB. Auch eine falsche Montageanleitung kann ein Mangel sein.")
mc("Was ist ein Rechtsmangel?", ["Ein Dritter kann Rechte an der Sache geltend machen, z. B. weil sie gestohlen ist", "Die Ware ist kaputt", "Der Kaufpreis ist zu hoch", "Die Ware wurde zu spät geliefert"], 0,
   "§ 435 BGB. Ein Rechtsmangel besteht, wenn der Käufer vom Dritten Herausgabe oder Nutzungsverbote befürchten muss.")
mc("Welcher Anspruch hat bei einem mangelhaften Kaufgegenstand grundsätzlich Vorrang?", ["Nacherfüllung (Reparatur oder Ersatzlieferung)", "Minderung", "Rücktritt", "Schadensersatz statt der Leistung"], 0,
   "§ 439 BGB. Erst wenn die Nacherfüllung fehlschlägt oder verweigert wird, kommen Rücktritt, Minderung oder Schadensersatz in Betracht.")
mc("Wer wählt bei der Nacherfüllung zwischen Reparatur und Ersatzlieferung?", ["der Käufer", "der Verkäufer", "ein Gericht", "die Verbraucherzentrale"], 0,
   "Der Käufer hat das Wahlrecht. Der Verkäufer darf die gewählte Art aber verweigern, wenn sie unverhältnismäßige Kosten verursacht.")
match("Ordne das Recht der Wirkung zu.",
      [["Rücktritt", "Der Kauf wird rückgängig gemacht, Ware und Geld werden zurückgegeben"], ["Minderung", "Der Kaufpreis wird herabgesetzt, die Ware wird behalten"],
       ["Nacherfüllung", "Mangel wird beseitigt oder mangelfreie Ware geliefert"], ["Schadensersatz", "Ausgleich eines zusätzlichen Schadens, z. B. Folgeschäden"]],
      "Die Rechte stehen unter bestimmten Voraussetzungen nebeneinander (§ 437 BGB).")
order("Ordne die Schritte bei einer mangelhaften Kaufsache.",
      ["Mangel feststellen und dokumentieren", "Verkäufer informieren und Nacherfüllung verlangen", "angemessene Frist setzen", "bei Misserfolg Rücktritt oder Minderung erklären"],
      "Zuerst Beweise sichern, dann Nacherfüllung, Fristsetzung und erst danach Rücktritt oder Minderung.")
mc("Wie lang ist die gesetzliche Verjährungsfrist für Mängelansprüche beim Kauf neuer beweglicher Sachen?", ["zwei Jahre", "sechs Monate", "fünf Jahre", "zehn Jahre"], 0,
   "§ 438 BGB: Zwei Jahre ab Ablieferung. Bei Bauwerken fünf Jahre.")
mc("Was bedeutet Beweislastumkehr beim Verbrauchsgüterkauf?", ["Innerhalb der ersten 12 Monate wird vermutet, dass der Mangel schon bei Übergabe vorlag", "Der Käufer muss immer beweisen, dass die Ware mangelhaft ist",
   "Der Verkäufer muss nie etwas beweisen", "Der Mangel gilt als nie vorhanden"], 0,
   "§ 477 BGB. Der Verkäufer muss beweisen, dass der Mangel nicht schon bei Übergabe bestand.")
mc("Was ist ein Verbrauchsgüterkauf?", ["Kauf einer beweglichen Sache durch einen Verbraucher von einem Unternehmer", "Kauf zwischen zwei Privatleuten", "Kauf zwischen zwei Unternehmen", "Kauf eines Grundstücks"], 0,
   "§§ 474 ff. BGB schützen Verbraucher besonders, z. B. durch Beweislastumkehr und Einschränkung von Haftungsausschlüssen.")
tf("Beim Verbrauchsgüterkauf darf der Verkäufer die Mängelrechte des Verbrauchers in AGB ganz ausschließen.", False,
   "Falsch. Von den Verbraucherschutzregeln darf zum Nachteil des Verbrauchers nicht abgewichen werden (§ 476 BGB).")
mc("Welche Aussage über Garantie und Gewährleistung ist richtig?", ["Gewährleistung ist gesetzlich vorgeschrieben, Garantie ist eine freiwillige zusätzliche Zusage", "Garantie ist gesetzlich, Gewährleistung freiwillig",
   "Beide sind dasselbe", "Beides gibt es nur bei Gebrauchtwagen"], 0,
   "Die gesetzliche Gewährleistung trifft den Verkäufer. Garantien geben Hersteller oder Händler freiwillig, oft für längere Zeit.")
mc("Was bedeutet Kulanz?", ["Ein Händler hilft freiwillig, obwohl keine rechtliche Pflicht besteht", "Ein Händler erfüllt seine gesetzliche Pflicht", "Der Käufer verzichtet auf alle Rechte", "Der Hersteller verlängert die Garantie gesetzlich"], 0,
   "Kulanz ist ein Entgegenkommen aus Kundenbindung, kein Rechtsanspruch.")
match("Ordne Gewährleistung, Garantie und Kulanz der Beschreibung zu.",
      [["Gewährleistung", "gesetzliche Haftung des Verkäufers für Mängel"], ["Garantie", "freiwillige Zusage des Herstellers oder Händlers"], ["Kulanz", "freiwilliges Entgegenkommen ohne Rechtsanspruch"]],
      "Der Unterschied ist für die Durchsetzung von Ansprüchen entscheidend.")
mc("Wann kommt der Verkäufer in Lieferverzug?", ["wenn er nach Fälligkeit und Mahnung nicht leistet, obwohl er es könnte", "sobald der Kauf vereinbart ist", "wenn der Käufer noch nicht gezahlt hat",
   "wenn der Preis steigt"], 0,
   "§ 286 BGB: Verzug setzt in der Regel eine Mahnung voraus, außer wenn die Leistung kalendermäßig bestimmt ist oder der Schuldner ernsthaft verweigert.")
mc("Welche Rechte hat der Käufer bei Lieferverzug nach erfolgloser Fristsetzung?", ["Rücktritt oder Schadensersatz statt der Leistung", "nur ein Recht auf Zinsen", "Mietminderung", "keine Rechte"], 0,
   "§§ 281, 323 BGB. Zusätzlich kann er Ersatz des Verzögerungsschadens verlangen.")
mc("Wie lange läuft die gesetzliche Widerrufsfrist bei Fernabsatzverträgen (z. B. Online-Kauf)?", ["14 Tage", "7 Tage", "30 Tage", "ein Jahr"], 0,
   "§§ 312g, 355 BGB. Die Frist beginnt in der Regel mit Erhalt der Ware, vorausgesetzt der Verbraucher wurde über sein Widerrufsrecht informiert.")
mc("Welches Risiko besteht im Onlinehandel besonders für Verbraucher?", ["Man kann die Ware vor dem Kauf nicht prüfen und Anbieter sind schwer erreichbar", "Es gibt immer zu viele Rabatte", "Die Produkte sind immer zu teuer",
   "Es gibt keinen Rechtsschutz"], 0,
   "Daher gelten Informationspflichten, Widerrufsrecht und Verbraucherschutz. Zahlungsarten mit Käuferschutz sind zu empfehlen.")
mc("Was gilt bei digitalen Produkten (z. B. Software, Streaming) in Bezug auf Mängel?", ["Der Unternehmer muss während der Vertragslaufzeit Aktualisierungen bereitstellen", "Es gelten keine Mängelrechte",
   "Der Käufer trägt alle Risiken", "Nur Hardware kann mangelhaft sein"], 0,
   "§§ 327 ff. BGB regeln Verträge über digitale Produkte. Eine Update-Pflicht ist wesentlicher Bestandteil.")
mc("Was sind Allgemeine Geschäftsbedingungen (AGB)?", ["vorformulierte Vertragsbedingungen, die eine Partei für viele Verträge stellt", "individuell ausgehandelte Verträge", "Gesetze für alle Käufer",
   "Anweisungen des Gerichts"], 0,
   "§ 305 BGB. Sie müssen wirksam einbezogen werden und unterliegen einer Inhaltskontrolle.")
mc("Was gilt, wenn AGB-Klauseln überraschend sind?", ["Sie werden nicht Vertragsbestandteil (§ 305c BGB)", "Sie gelten immer", "Sie sind nur für Unternehmer wirksam", "Sie werden vom Gericht erhöht"], 0,
   "Ungewöhnliche Klauseln, mit denen man nicht rechnen muss, schützen den Kunden nicht zu seinem Nachteil.")
mc("Welche Rangfolge gilt zwischen individueller Absprache und AGB?", ["Individuelle Vertragsabreden haben Vorrang vor AGB", "AGB haben immer Vorrang", "Beide sind gleichrangig", "AGB gelten nur mündlich"], 0,
   "§ 305b BGB. Was die Parteien im Einzelfall vereinbart haben, geht den vorformulierten Regeln vor.")
mc("Der Händler verlangt von einem Verbraucher in den AGB den Ausschluss jeder Haftung für Mängel. Wie ist das zu bewerten?", ["unwirksam", "wirksam, wenn der Kunde unterschreibt", "wirksam bei Gebrauchtwagen immer", "wirksam, wenn der Händler es erklärt"], 0,
   "§§ 307 ff., 309 Nr. 7, 8 BGB sowie § 476 BGB: Ein umfassender Haftungsausschluss benachteiligt den Verbraucher unangemessen.")
mc("Was sind Strategien zur außergerichtlichen Durchsetzung von Ansprüchen?", ["Mängelanzeige, Fristsetzung, Beratung durch die Verbraucherzentrale, Schlichtung", "sofort Klage erheben", "Ware zurückschicken, ohne Kontakt aufzunehmen",
   "Rechnung nicht mehr bezahlen und schweigen"], 0,
   "Zuerst schriftlich und mit Frist verlangen, Beweise sichern und notfalls Verbraucherschlichtung nutzen. Gerichte sind die letzte Stufe.")
mc("Welche Aufgabe hat das gerichtliche Mahnverfahren?", ["schnelle Titulierung unbestrittener Geldforderungen", "Entscheidung über Mängelstreit", "Beratung von Käufern", "Prüfung von AGB"], 0,
   "Gegen den Mahnbescheid kann Widerspruch eingelegt werden. Dann folgt ein normales Verfahren, sonst gibt es einen Vollstreckungsbescheid.")
cloze("Im Rechtsgutachten prüft man erst die ___, dann wendet man die Rechtsnorm auf den Fall an (___) und formuliert zuletzt das ___.",
      [["Voraussetzungen", "Tatbestandsmerkmale", "Tatbestandsvoraussetzungen"], ["Subsumtion", "subsumieren"], ["Ergebnis"]],
      "Subsumtion bedeutet, den Sachverhalt den Merkmalen der Norm zuzuordnen.")
cloze("Eine Rechtsnorm besteht aus ___ (Voraussetzungen) und ___ (was folgt).", [["Tatbestand"], ["Rechtsfolge"]], "Wenn der Tatbestand erfüllt ist, tritt die Rechtsfolge ein.")
tf("Ein Vertragspartner, der wusste, dass sein Gegenüber minderjährig ist, kann den schwebend unwirksamen Vertrag grundsätzlich jederzeit bis zur Genehmigung widerrufen.", False,
   "Falsch. Wer die Minderjährigkeit kannte, darf nur widerrufen, wenn der Minderjährige die Einwilligung der Eltern wahrheitswidrig behauptet hat (§ 109 BGB).")
free("Mia kauft online ein Smartphone. Nach vier Monaten fällt der Akku ständig aus. Beschreibe, welche Rechte sie hat und in welcher Reihenfolge sie vorgehen sollte.",
     "Es liegt ein Sachmangel vor (§ 434 BGB). Innerhalb der ersten 12 Monate wird vermutet, dass er schon bei Übergabe bestand (Verbrauchsgüterkauf). Mia verlangt Nacherfüllung (Reparatur oder Ersatz) "
     "und setzt eine Frist. Hilft das nicht, kann sie vom Vertrag zurücktreten oder den Preis mindern, ggf. Schadensersatz verlangen. Außergerichtlich kann sie die Verbraucherzentrale einschalten.",
     ["Sachmangel erkannt", "Nacherfüllung zuerst, dann Rücktritt oder Minderung", "Beweislastumkehr oder Fristsetzung erwähnt"])


def main(out):
    pack = {"subject": "wirtschaft_recht", "version": 1, "title": "Wirtschaft und Recht Klasse 9 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Wirtschaft und Recht Gymnasium Thüringen, Erprobungsfassung 2026 (Klassenstufen 9/10) und Lehrplan 2013 (Qualifikationsphase 11/12)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
