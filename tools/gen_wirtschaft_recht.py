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


def main(out):
    pack = {"subject": "wirtschaft_recht", "version": 1, "title": "Wirtschaft und Recht Klasse 9/10 (Gymnasium Thüringen)",
            "source": "Lehrplan Wirtschaft und Recht Gymnasium Thüringen, Erprobungsfassung 2026 (Klassenstufen 9/10)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1])
