"""Erzeugt mathewelt/backend/mathewelt/packs/sozialkunde.json (Sozialkunde, Gymnasium Thüringen, Klasse 9/10 und 11/12).

Aufruf: python tools/gen_sozialkunde.py mathewelt/backend/mathewelt/packs/sozialkunde.json

Grundlage ist der Lehrplan Sozialkunde für den Erwerb der allgemeinen Hochschulreife (Thüringen, 2012), Abschnitt 2.1
(Klassenstufen 9/10), vor allem die Lernbereiche „Demokratie in der Bundesrepublik Deutschland“ und „Gesellschaft und
Politik im Wandel“ (Sozialstaat, Europäische Union). Sozialkunde beginnt am Gymnasium in Thüringen erst in Klasse 9,
deshalb gibt es keine Wiederholungsthemen aus früheren Klassen. Dazu kommt das Thema „Jugend und Recht“.

Die Aufgaben sind politisch neutral (Beutelsbacher Konsens): Es werden keine Parteien bewertet, abgefragt werden nur
gesicherte Fakten zu Institutionen, Verfahren und Begriffen (Stand 2026). Zahlen, die sich oft ändern (z. B. die genaue
Zahl der Abgeordneten), werden vermieden. Meinungsfragen gibt es nur als free (höchstens zwei je Thema); dort zählt
nur die Begründung. Alle Texte sind für Lernorbit selbst geschrieben; Zitate nur aus gemeinfreien Quellen.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def _lesetext(t):
    """0.1.53: Steht vor der Frage ein Fall (durch eine Leerzeile getrennt), kommt er in den Kasten über der Frage."""
    if "\n\n" in t["q"]:
        t["text"], t["q"] = t["q"].split("\n\n", 1)


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"sok-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
    _lesetext(t)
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


def short(q, answers, explain, hint="", exact=False):
    kw = {"exact": True} if exact else {}
    add("short", q, explain, hint, answers=answers, **kw)


def cloze(q, gaps, explain, hint="", exact=False):
    kw = {"exact": True} if exact else {}
    add("cloze", q, explain, hint, gaps=gaps, **kw)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


MEINUNG = "Kein Richtig oder Falsch: Jede Meinung zählt, wenn sie klar gesagt und begründet ist."


def free(q, model, criteria, meinung=True):
    """Offene Aufgabe. meinung=True: Meinungsfrage ohne Richtig/Falsch, bewertet wird nur die Begründung."""
    cur["n"] += 1
    pre = "Beispiel (andere Meinungen sind genauso möglich): " if meinung else "Beispiel: "
    T.append({"id": f"sok-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
              "model": pre + model, "criteria": ([MEINUNG] if meinung else []) + criteria})
    _lesetext(T[-1])


N7 = "Im Thüringer Lehrplan beginnt Sozialkunde erst in Klasse 9. Diese Themen passen, wenn die Schule das Fach früher unterrichtet."
TOPICS = [
    # 0.1.53: für Schulen, die Sozialkunde schon in Klasse 7 unterrichten
    {"id": "fallanalyse", "name": "Fallanalyse: einen Fall Schritt für Schritt untersuchen", "grade": "7/8", "note": N7},
    {"id": "regeln", "name": "Regeln und ihre Funktionen", "grade": "7/8", "note": N7},
    {"id": "entscheiden", "name": "Gemeinsam entscheiden: Interessen, Abstimmung, Kompromiss", "grade": "7/8", "note": N7},
    {"id": "grundgesetz", "name": "Grundgesetz und Grundrechte", "grade": "9/10"},
    {"id": "demokratie", "name": "Demokratie und Verfassungsprinzipien", "grade": "9/10"},
    {"id": "wahlen", "name": "Wahlen in Deutschland", "grade": "9/10"},
    {"id": "verfassungsorgane", "name": "Bundestag, Bundesrat, Bundesregierung, Bundespräsident, Bundesverfassungsgericht", "grade": "9/10"},
    {"id": "gesetzgebung", "name": "Gesetzgebung des Bundes", "grade": "9/10"},
    {"id": "foederalismus", "name": "Föderalismus und Thüringer Landtag", "grade": "9/10"},
    {"id": "parteien", "name": "Parteien und politische Mitwirkung", "grade": "9/10"},
    {"id": "medien", "name": "Medien und Politik", "grade": "9/10"},
    {"id": "jugend_recht", "name": "Jugend und Recht", "grade": "9/10"},
    {"id": "eu", "name": "Die Europäische Union", "grade": "9/10"},
    {"id": "sozialstaat", "name": "Sozialstaat und sozialer Wandel", "grade": "9/10"},
    {"id": "sozialisation", "name": "Sozialisation, Identität und soziale Rollen", "grade": "11/12"},
    {"id": "sozialer_wandel", "name": "Sozialer Wandel und Transformation moderner Gesellschaften", "grade": "11/12"},
    {"id": "ungleichheit", "name": "Soziale Ungleichheit und Sozialstruktur", "grade": "11/12"},
    {"id": "sozialpolitik", "name": "Sozialpolitik, Gerechtigkeit und Sozialstaat im Vergleich", "grade": "11/12"},
    {"id": "demokratietheorien", "name": "Herrschaftsformen, Demokratietheorien und politische Grundströmungen", "grade": "11/12"},
    {"id": "regierungssysteme", "name": "Regierungssysteme, Wahlsysteme, Partizipation und Medien", "grade": "11/12"},
    {"id": "eu_oberstufe", "name": "Die Europäische Union: Institutionen, Politik und Zukunft", "grade": "11/12"},
    {"id": "internationale_bez", "name": "Internationale Beziehungen: Konflikte, UNO, NATO und globale Herausforderungen", "grade": "11/12"},
]

# ------------------------------------------------------------------ Grundgesetz und Grundrechte
topic("grundgesetz")
short("Wie heißt die Verfassung der Bundesrepublik Deutschland?", ["Grundgesetz", "das Grundgesetz", "GG",
      "Grundgesetz für die Bundesrepublik Deutschland"],
      "Die deutsche Verfassung heißt Grundgesetz (GG). Der Name sollte 1949 zeigen, dass es als vorläufige Ordnung bis zur "
      "Wiedervereinigung gedacht war.")
mc("Wann wurde das Grundgesetz verkündet?", ["am 23. Mai 1949", "am 3. Oktober 1990", "am 8. Mai 1945", "am 9. November 1989"], 0,
   "Das Grundgesetz wurde am 23. Mai 1949 in Bonn verkündet. Deshalb ist der 23. Mai der „Tag des Grundgesetzes“.",
   "Es war vier Jahre nach Kriegsende.")
mc("Welches Gremium hat das Grundgesetz ausgearbeitet?", ["der Parlamentarische Rat", "der Bundestag", "der Reichstag",
   "die Nationalversammlung in Weimar"], 0,
   "Der Parlamentarische Rat tagte 1948/49 in Bonn. Seine Mitglieder wurden von den Landtagen der westdeutschen Länder bestimmt.")
mc("Wer war Präsident des Parlamentarischen Rates?", ["Konrad Adenauer", "Theodor Heuss", "Willy Brandt", "Otto von Bismarck"], 0,
   "Konrad Adenauer leitete den Parlamentarischen Rat und wurde 1949 der erste Bundeskanzler.")
cloze("Art. 1 Abs. 1 GG: „Die Würde des Menschen ist ___. Sie zu achten und zu schützen ist Verpflichtung aller staatlichen Gewalt.“",
      [["unantastbar"]], "Die Menschenwürde steht bewusst ganz am Anfang. Sie ist der oberste Wert des Grundgesetzes.",
      "Man darf sie nicht antasten, also nicht verletzen.")
tf("Die Grundrechte stehen im ersten Abschnitt des Grundgesetzes (Art. 1 bis 19).", True,
   "Richtig. Die Väter und Mütter des Grundgesetzes stellten die Grundrechte nach den Erfahrungen der NS-Diktatur an den Anfang.")
mc("Warum stehen die Grundrechte am Anfang des Grundgesetzes?", ["weil der Staat für den Menschen da ist und nicht umgekehrt",
   "weil sie am kürzesten sind", "weil sie zuletzt geschrieben wurden", "weil sie nur für Beamte gelten"], 0,
   "Nach der NS-Zeit sollte klar sein: Der Mensch und seine Würde stehen im Mittelpunkt, der Staat muss sie schützen.")
match("Ordne die Artikel des Grundgesetzes ihrem Inhalt zu.",
      [["Art. 1", "Schutz der Menschenwürde"], ["Art. 3", "Gleichheit vor dem Gesetz"], ["Art. 5", "Meinungs- und Pressefreiheit"],
       ["Art. 8", "Versammlungsfreiheit"], ["Art. 17", "Petitionsrecht"]],
      "Diese Artikel gehören zu den bekanntesten Grundrechten.")
mc("Welches Grundrecht schützt Art. 5 GG unter anderem?", ["die Meinungsfreiheit", "das Wahlrecht", "das Asylrecht", "das Eigentum"], 0,
   "Art. 5 GG schützt die Freiheit der Meinung, der Presse, des Rundfunks, der Kunst und der Wissenschaft.")
cloze("Art. 3 Abs. 1 GG: „Alle Menschen sind vor dem Gesetz ___.“", [["gleich"]],
      "Der Gleichheitssatz verbietet dem Staat, Menschen ohne sachlichen Grund unterschiedlich zu behandeln.")
cloze("Art. 3 Abs. 2 GG: „Männer und Frauen sind ___.“", [["gleichberechtigt"]],
      "Der Staat soll außerdem die tatsächliche Gleichberechtigung fördern und bestehende Nachteile beseitigen.")
mc("Welches Grundrecht nutzt eine Gruppe, die friedlich und ohne Waffen auf einem Platz demonstriert?", ["Versammlungsfreiheit (Art. 8)",
   "Berufsfreiheit (Art. 12)", "Unverletzlichkeit der Wohnung (Art. 13)", "Eigentum (Art. 14)"], 0,
   "Art. 8 GG garantiert allen Deutschen, sich friedlich und ohne Waffen zu versammeln. Versammlungen unter freiem Himmel kann man "
   "aber durch Gesetz beschränken, z. B. durch eine Anmeldepflicht.")
mc("Mia schreibt an den Petitionsausschuss des Bundestages, weil sie eine Regel ungerecht findet. Welches Grundrecht nutzt sie?",
   ["das Petitionsrecht", "die Glaubensfreiheit", "das Briefgeheimnis", "die Freizügigkeit"], 0,
   "Nach Art. 17 GG darf sich jeder mit Bitten oder Beschwerden an die Volksvertretung wenden. Das geht auch ohne Wahlrecht.")
short("Wie heißt das Recht aus Art. 17 GG, sich mit Bitten oder Beschwerden an die Volksvertretung zu wenden?",
      ["Petitionsrecht", "das Petitionsrecht", "Petition"], "Eine Petition kann jeder einreichen, auch Kinder und Jugendliche.")
mc("Was schützt Art. 10 GG?", ["das Brief-, Post- und Fernmeldegeheimnis", "das Recht auf Arbeit", "die Freiheit der Kunst",
   "das Recht auf Bildung"], 0,
   "Der Staat darf Briefe, Telefonate und Nachrichten grundsätzlich nicht heimlich mitlesen. Ausnahmen braucht ein Gesetz.")
mc("Welches Grundrecht schützt Art. 4 GG?", ["die Glaubens- und Gewissensfreiheit", "die Versammlungsfreiheit", "das Eigentum",
   "die Berufsfreiheit"], 0,
   "Jeder darf frei entscheiden, ob und woran er glaubt, und seine Religion ungestört ausüben.")
mc("Welches Grundrecht ist berührt, wenn die Polizei ohne richterlichen Beschluss eine Wohnung durchsuchen will?",
   ["die Unverletzlichkeit der Wohnung (Art. 13)", "die Meinungsfreiheit (Art. 5)", "die Berufsfreiheit (Art. 12)",
    "das Petitionsrecht (Art. 17)"], 0,
   "Durchsuchungen darf grundsätzlich nur ein Richter anordnen, bei Gefahr im Verzug auch andere gesetzlich bestimmte Stellen.")
mc("Jonas möchte später Tierarzt werden. Welches Grundrecht schützt seine freie Wahl des Berufs?", ["Art. 12 GG (Berufsfreiheit)",
   "Art. 4 GG (Glaubensfreiheit)", "Art. 10 GG (Briefgeheimnis)", "Art. 16a GG (Asylrecht)"], 0,
   "Art. 12 GG gibt allen Deutschen das Recht, Beruf, Arbeitsplatz und Ausbildungsstätte frei zu wählen.")
mc("Was ist der Unterschied zwischen Menschenrechten und Bürgerrechten im Grundgesetz?",
   ["Menschenrechte gelten für alle Menschen, Bürgerrechte nur für deutsche Staatsangehörige.",
    "Menschenrechte gelten nur für Erwachsene, Bürgerrechte für Kinder.",
    "Menschenrechte gelten nur im Ausland.", "Es gibt keinen Unterschied."], 0,
   "Bei Menschenrechten heißt es „Jeder …“ oder „Alle Menschen …“, bei Bürgerrechten „Alle Deutschen …“.",
   "Achte auf die Formulierung im Artikel.")
multi("Welche dieser Grundrechte sind im Grundgesetz als Bürgerrechte formuliert („Alle Deutschen …“)?",
      ["Versammlungsfreiheit (Art. 8)", "Berufsfreiheit (Art. 12)", "Menschenwürde (Art. 1)", "Glaubensfreiheit (Art. 4)",
       "Freizügigkeit im Bundesgebiet (Art. 11)"], [0, 1, 4],
      "Menschenwürde und Glaubensfreiheit stehen jedem Menschen zu. Versammlungsfreiheit, Freizügigkeit und Berufsfreiheit "
      "sind im Grundgesetz Deutschen vorbehalten.")
tf("Grundrechte sind vor allem Abwehrrechte des Bürgers gegenüber dem Staat.", True,
   "Richtig. Ursprünglich schützen sie die Freiheit des Einzelnen vor Eingriffen des Staates. Der Staat muss sie außerdem schützen.")
cloze("Art. 1 Abs. 3 GG: Die Grundrechte binden Gesetzgebung, vollziehende Gewalt und Rechtsprechung als unmittelbar geltendes ___.",
      [["Recht"]], "Grundrechte sind keine bloßen Wünsche. Alle staatlichen Gewalten müssen sie beachten, und man kann sie vor Gericht einklagen.")
tf("Grundrechte gelten grenzenlos, also ohne jede Einschränkung.", False,
   "Falsch. Grundrechte können sich gegenseitig begrenzen, und viele dürfen durch ein Gesetz eingeschränkt werden. Der Wesensgehalt "
   "darf aber nicht angetastet werden (Art. 19 Abs. 2 GG).")
mc("Was bedeutet die Wesensgehaltsgarantie (Art. 19 Abs. 2 GG)?", ["Ein Grundrecht darf in seinem Kern nie ganz ausgehöhlt werden.",
   "Grundrechte dürfen nie eingeschränkt werden.", "Grundrechte gelten nur für Erwachsene.", "Nur der Bundespräsident darf Grundrechte ändern."], 0,
   "Auch wenn ein Gesetz ein Grundrecht einschränkt, muss ein Kernbereich davon erhalten bleiben.")
mc("Lea sagt in der Schule öffentlich ihre Meinung zu einem Gesetz. Ein Mitschüler beleidigt daraufhin eine Lehrerin und beruft sich "
   "ebenfalls auf die Meinungsfreiheit. Was stimmt?", ["Beleidigungen sind nicht durch die Meinungsfreiheit gedeckt.",
   "Meinungsfreiheit erlaubt jede Äußerung.", "Meinungsfreiheit gilt in der Schule nicht.", "Nur Leas Äußerung ist verboten."], 0,
   "Die Meinungsfreiheit findet ihre Schranken unter anderem im Recht der persönlichen Ehre (Art. 5 Abs. 2 GG).")
cloze("Art. 5 Abs. 1 GG endet mit dem Satz: „Eine ___ findet nicht statt.“", [["Zensur"]],
      "Der Staat darf Zeitungen, Filme oder Bücher nicht vorher prüfen und genehmigen.")
mc("Was regelt Art. 16a GG?", ["das Asylrecht für politisch Verfolgte", "das Wahlrecht", "die Schulpflicht", "die Bundeswehr"], 0,
   "„Politisch Verfolgte genießen Asylrecht.“ Weitere Absätze regeln, wann das Recht nicht geltend gemacht werden kann.")
mc("Was bedeutet die Rechtsweggarantie (Art. 19 Abs. 4 GG)?", ["Wer sich vom Staat in seinen Rechten verletzt fühlt, kann vor Gericht gehen.",
   "Jeder bekommt kostenlos einen Anwalt.", "Gerichte dürfen keine Urteile gegen den Staat fällen.", "Nur Politiker dürfen klagen."], 0,
   "Die Rechtsweggarantie ist ein Kern des Rechtsstaats: Gegen Maßnahmen des Staates gibt es Rechtsschutz durch unabhängige Gerichte.")
short("Mit welchem Rechtsmittel kann jeder Mensch das Bundesverfassungsgericht anrufen, wenn er sich durch den Staat in seinen "
      "Grundrechten verletzt fühlt?", ["Verfassungsbeschwerde", "die Verfassungsbeschwerde", "eine Verfassungsbeschwerde"],
      "Meist muss man vorher den Weg durch die anderen Gerichte gehen. Nur wenige Verfassungsbeschwerden haben Erfolg.")
tf("Die Todesstrafe ist nach dem Grundgesetz abgeschafft.", True, "Richtig. Art. 102 GG: „Die Todesstrafe ist abgeschafft.“")
mc("Welcher Artikel des Grundgesetzes verpflichtet den Staat, die natürlichen Lebensgrundlagen und die Tiere zu schützen?",
   ["Art. 20a", "Art. 1", "Art. 38", "Art. 116"], 0,
   "Art. 20a ist ein Staatsziel. Er wurde 1994 (Umweltschutz) und 2002 (Tierschutz) ins Grundgesetz aufgenommen.")
mc("Was unterscheidet ein Staatsziel (z. B. Umweltschutz) von einem Grundrecht?",
   ["Ein Staatsziel verpflichtet den Staat, gibt aber dem Einzelnen meist keinen direkt einklagbaren Anspruch.",
    "Ein Staatsziel gilt nur für Kinder.", "Ein Staatsziel ist wichtiger als die Menschenwürde.", "Es gibt keinen Unterschied."], 0,
   "Staatsziele geben eine Richtung für die Politik vor. Wie sie umgesetzt werden, entscheidet vor allem der Gesetzgeber.")
cloze("Eine Änderung des Grundgesetzes braucht eine Mehrheit von zwei ___ im Bundestag und im Bundesrat.", [["Dritteln", "Drittel"]],
      "So können Verfassungsänderungen nur mit sehr breiter Zustimmung beschlossen werden (Art. 79 Abs. 2 GG).",
      "Es ist ein Bruch.")
mc("Was legt die sogenannte Ewigkeitsklausel (Art. 79 Abs. 3 GG) fest?",
   ["Die Menschenwürde und die Grundsätze aus Art. 1 und Art. 20 dürfen nicht abgeschafft werden.",
    "Das Grundgesetz darf nie geändert werden.", "Der Bundeskanzler bleibt für immer im Amt.", "Gesetze gelten für immer."], 0,
   "Auch mit großer Mehrheit kann man den Kern der freiheitlichen Ordnung und die Gliederung in Länder nicht abschaffen.")
tf("Das Grundgesetz wurde seit 1949 nie geändert.", False,
   "Falsch. Das Grundgesetz wurde schon viele Male geändert, z. B. zur Wiedervereinigung oder bei der Föderalismusreform.")
mc("Wo kann man nachlesen, ob ein Recht ein Grundrecht ist?", ["im Grundgesetz", "im Bürgerlichen Gesetzbuch", "in der Schulordnung",
   "im Strafgesetzbuch"], 0, "Grundrechte stehen in der Verfassung, vor allem in den Artikeln 1 bis 19, einige weitere später (z. B. Art. 38, 101, 103).")
match("Ordne dem Fall das passende Grundrecht zu.",
      [["Ben tritt einem Sportverein bei.", "Vereinigungsfreiheit"], ["Lea zieht von Erfurt nach Hamburg.", "Freizügigkeit"],
       ["Ein Künstler malt ein provokantes Bild.", "Kunstfreiheit"], ["Eine Familie lebt nach ihrem Glauben.", "Religionsfreiheit"],
       ["Eine Zeitung kritisiert die Regierung.", "Pressefreiheit"]],
      "Viele Alltagssituationen werden durch Grundrechte geschützt, ohne dass man es merkt.")
mc("Welches Grundrecht steht in Art. 2 Abs. 2 GG?", ["das Recht auf Leben und körperliche Unversehrtheit", "das Wahlrecht",
   "das Petitionsrecht", "das Recht auf Asyl"], 0,
   "Art. 2 Abs. 2 GG schützt Leben, körperliche Unversehrtheit und die Freiheit der Person.")
short("Art. 2 Abs. 1 GG schützt das Recht auf die freie ___ der Persönlichkeit. Ergänze das fehlende Wort.",
      ["Entfaltung", "die Entfaltung"], "Jeder darf grundsätzlich tun und lassen, was er will, solange er nicht die Rechte anderer verletzt "
      "und nicht gegen die verfassungsmäßige Ordnung oder das Sittengesetz verstößt.")
mc("Was steht in Art. 6 GG?", ["Ehe und Familie stehen unter dem besonderen Schutz des Staates.", "Jeder hat ein Recht auf ein Auto.",
   "Kinder dürfen ab 14 wählen.", "Die Bundeswehr verteidigt Deutschland."], 0,
   "Art. 6 GG regelt auch, dass Pflege und Erziehung der Kinder das natürliche Recht und die Pflicht der Eltern sind.")
tf("Nach Art. 7 GG steht das gesamte Schulwesen unter der Aufsicht des Staates.", True,
   "Richtig. Deshalb gibt es Schulpflicht und staatliche Lehrpläne. Die Schulen selbst sind vor allem Sache der Länder.")
order("Bringe die Schritte einer Verfassungsbeschwerde in eine sinnvolle Reihenfolge.",
      ["Eine Person fühlt sich durch eine staatliche Maßnahme in einem Grundrecht verletzt.",
       "Sie klagt zuerst vor den zuständigen Fachgerichten.", "Sie verliert in der letzten Instanz.",
       "Sie erhebt Verfassungsbeschwerde beim Bundesverfassungsgericht.", "Das Bundesverfassungsgericht prüft und entscheidet."],
      "Die Verfassungsbeschwerde ist kein zusätzliches Rechtsmittel, sondern meist erst möglich, wenn der normale Rechtsweg ausgeschöpft ist.")
mc("Welche Grundrechte können nach Art. 18 GG verwirkt werden?", ["Grundrechte, die jemand zum Kampf gegen die freiheitliche "
   "demokratische Grundordnung missbraucht", "alle Grundrechte von Kindern", "das Recht auf Leben", "die Menschenwürde"], 0,
   "Über eine Verwirkung entscheidet nur das Bundesverfassungsgericht. Das ist ein Mittel der wehrhaften Demokratie und wurde noch nie ausgesprochen.")
mc("Welches Dokument verkündeten die Vereinten Nationen 1948?", ["die Allgemeine Erklärung der Menschenrechte", "das Grundgesetz",
   "die Europäische Verfassung", "die Magna Carta"], 0,
   "Die Allgemeine Erklärung der Menschenrechte vom 10. Dezember 1948 beeinflusste auch das Grundgesetz.")
tf("Kinder und Jugendliche haben dieselbe Menschenwürde wie Erwachsene.", True,
   "Richtig. Die Menschenwürde steht jedem Menschen von Geburt an zu, unabhängig von Alter, Herkunft oder Leistung.")
mc("Ein Gesetz verbietet allen Menschen mit roten Haaren, Busse zu benutzen. Gegen welches Grundrecht verstößt es vor allem?",
   ["Gleichheitssatz (Art. 3)", "Briefgeheimnis (Art. 10)", "Petitionsrecht (Art. 17)", "Asylrecht (Art. 16a)"], 0,
   "Eine Ungleichbehandlung ohne sachlichen Grund ist verboten. Die Haarfarbe hat nichts mit dem Busfahren zu tun.")
mc("Was versteht man unter „Drittwirkung“ der Grundrechte?", ["Grundrechte wirken über Gesetze und Gerichte auch zwischen Privatpersonen.",
   "Grundrechte gelten nur für jeden dritten Bürger.", "Grundrechte gelten nur drei Jahre.", "Es gibt nur drei Grundrechte."], 0,
   "Die Grundrechte binden eigentlich den Staat. Gerichte müssen sie aber auch beachten, wenn sie Streit zwischen Bürgern entscheiden.")
cloze("Art. 3 Abs. 3 Satz 2 GG (seit 1994): „Niemand darf wegen seiner ___ benachteiligt werden.“", [["Behinderung"]],
      "Art. 3 Abs. 3 GG nennt u. a. Geschlecht, Abstammung, Sprache, Heimat und Herkunft, Glauben, religiöse oder politische "
      "Anschauungen. Satz 2 lautet: „Niemand darf wegen seiner Behinderung benachteiligt werden.“")
match("Ordne die Begriffe ihrer Erklärung zu.",
      [["Grundrecht", "in der Verfassung garantiertes Recht des Einzelnen"], ["Menschenrecht", "steht jedem Menschen zu"],
       ["Bürgerrecht", "steht nur Staatsangehörigen zu"], ["Staatsziel", "verpflichtet den Staat zu einer Aufgabe"]],
      "Diese Begriffe hängen zusammen, bedeuten aber Unterschiedliches.")
mc("Welcher Satz beschreibt Grundrechte als „Teilhaberechte“ am besten?",
   ["Bürger können sich am staatlichen Leben beteiligen, z. B. durch Wahlen.", "Der Staat darf nie Steuern erheben.",
    "Bürger dürfen staatliches Eigentum mitnehmen.", "Nur Beamte haben Rechte."], 0,
   "Neben Abwehrrechten gibt es Rechte, mit denen Bürger am Staat teilhaben, z. B. das Wahlrecht oder der Zugang zu öffentlichen Ämtern.")
free("Wähle ein Grundrecht aus, das dir persönlich besonders wichtig ist. Erkläre, was es schützt und warum es dir wichtig ist.",
     "Mir ist die Meinungsfreiheit besonders wichtig. Sie schützt, dass ich meine Meinung sagen und schreiben darf, auch wenn sie "
     "der Regierung nicht gefällt. Ohne sie könnte niemand Missstände öffentlich kritisieren.",
     ["Ein Grundrecht ist richtig benannt.", "Sein Inhalt ist zutreffend erklärt.", "Die eigene Wahl ist begründet."])
free("Zwei Grundrechte geraten in Konflikt: Eine Zeitung möchte Fotos aus dem Privatleben einer bekannten Sängerin veröffentlichen. "
     "Welche Grundrechte stehen sich gegenüber? Wie würdest du abwägen?",
     "Hier steht die Pressefreiheit gegen das Persönlichkeitsrecht der Sängerin. Ich finde, Fotos aus dem privaten Alltag ohne "
     "Bezug zu ihrer öffentlichen Rolle sollten nicht gedruckt werden, weil auch Prominente ein Privatleben haben dürfen.",
     ["Pressefreiheit und Persönlichkeitsrecht werden genannt.", "Eine eigene Abwägung ist erkennbar.", "Die Abwägung ist begründet."])
tf("Das Grundgesetz trat nach der Wiedervereinigung 1990 auch in den neuen Ländern, also auch in Thüringen, in Kraft.", True,
   "Richtig. Mit dem Beitritt der DDR am 3. Oktober 1990 gilt das Grundgesetz in ganz Deutschland.")
mc("Wie heißt der einleitende Text vor Art. 1 des Grundgesetzes?", ["Präambel", "Prolog", "Fazit", "Anhang"], 0,
   "Die Präambel nennt die Ziele: u. a. in einem vereinten Europa dem Frieden der Welt zu dienen.")

# ------------------------------------------------------------------ Demokratie und Verfassungsprinzipien
topic("demokratie")
mc("Was bedeutet das griechische Wort „Demokratie“ wörtlich?", ["Herrschaft des Volkes", "Herrschaft eines Königs",
   "Herrschaft der Reichen", "Herrschaft der Götter"], 0,
   "Demos heißt Volk, kratein heißt herrschen. Die Idee stammt aus dem antiken Athen.")
cloze("Art. 20 Abs. 2 GG: „Alle Staatsgewalt geht vom ___ aus.“", [["Volke", "Volk"]],
      "Dieser Grundsatz heißt Volkssouveränität. Das Volk übt die Staatsgewalt in Wahlen und Abstimmungen und durch besondere Organe aus.")
short("Wie nennt man den Grundsatz, dass alle Staatsgewalt vom Volk ausgeht?", ["Volkssouveränität", "die Volkssouveränität",
      "Volkssouveraenitaet"], "Souverän ist, wer die höchste Macht hat. In der Demokratie ist das das Volk.")
multi("Welche Strukturprinzipien nennt Art. 20 GG für die Bundesrepublik Deutschland?", ["Demokratie", "Republik", "Bundesstaat",
      "Sozialstaat", "Rechtsstaat", "Monarchie"], [0, 1, 2, 3, 4],
      "Art. 20 Abs. 1 GG: „Die Bundesrepublik Deutschland ist ein demokratischer und sozialer Bundesstaat.“ Republik steckt im Namen, "
      "der Rechtsstaat ergibt sich aus Art. 20 Abs. 3.")
match("Ordne jedes Verfassungsprinzip seiner Bedeutung zu.",
      [["Republik", "Das Staatsoberhaupt wird auf Zeit gewählt, es gibt keinen König."],
       ["Bundesstaat", "Der Staat besteht aus Bund und Ländern."],
       ["Rechtsstaat", "Der Staat ist an Recht und Gesetz gebunden."],
       ["Sozialstaat", "Der Staat sorgt für soziale Sicherheit und Gerechtigkeit."],
       ["Demokratie", "Die Macht geht vom Volk aus."]],
      "Die fünf Prinzipien des Art. 20 GG sind durch die Ewigkeitsklausel besonders geschützt.")
mc("Was ist ein Merkmal einer Republik?", ["Das Staatsoberhaupt wird für eine begrenzte Zeit gewählt.",
   "Das Staatsoberhaupt erbt sein Amt.", "Es gibt keine Gesetze.", "Es gibt nur eine Partei."], 0,
   "In Deutschland ist der Bundespräsident das Staatsoberhaupt. Er wird für fünf Jahre gewählt.")
mc("Welche drei Staatsgewalten unterscheidet man bei der Gewaltenteilung?",
   ["Gesetzgebung, vollziehende Gewalt, Rechtsprechung", "Bund, Länder, Gemeinden", "Polizei, Armee, Feuerwehr",
    "Presse, Rundfunk, Internet"], 0,
   "Man nennt sie auch Legislative, Exekutive und Judikative.")
match("Ordne die Fachbegriffe der Gewaltenteilung zu.",
      [["Legislative", "gesetzgebende Gewalt"], ["Exekutive", "ausführende Gewalt"], ["Judikative", "rechtsprechende Gewalt"]],
      "Die Gewalten sollen sich gegenseitig kontrollieren, damit keine zu viel Macht bekommt.")
match("Ordne die Institutionen der passenden Staatsgewalt zu.",
      [["Bundestag", "Legislative"], ["Bundesregierung", "Exekutive"], ["Bundesverfassungsgericht", "Judikative"]],
      "Der Bundestag beschließt Gesetze, die Regierung führt sie mit der Verwaltung aus, Gerichte sprechen Recht.")
short("Welcher französische Philosoph beschrieb im 18. Jahrhundert die Teilung der Staatsgewalt in drei Gewalten?",
      ["Montesquieu", "Charles de Montesquieu", "Charles-Louis de Montesquieu"],
      "Montesquieu veröffentlichte 1748 „Vom Geist der Gesetze“. Seine Idee prägt viele moderne Verfassungen.")
mc("Warum ist Gewaltenteilung wichtig?", ["damit keine Person oder Institution die ganze Macht hat und Macht kontrolliert wird",
   "damit der Staat schneller entscheiden kann", "damit es weniger Gesetze gibt", "damit Richter Gesetze machen"], 0,
   "Konzentrierte Macht kann missbraucht werden. Getrennte Gewalten kontrollieren und begrenzen sich gegenseitig.")
tf("In Deutschland gibt es neben der horizontalen Gewaltenteilung (Legislative, Exekutive, Judikative) auch eine vertikale "
   "Gewaltenteilung zwischen Bund, Ländern und Gemeinden.", True,
   "Richtig. Durch den Föderalismus wird Macht zusätzlich auf verschiedene Ebenen verteilt.")
mc("Was bedeutet „repräsentative Demokratie“?", ["Das Volk wählt Vertreter, die stellvertretend entscheiden.",
   "Das Volk stimmt über jedes Gesetz selbst ab.", "Ein König entscheidet für das Volk.", "Gerichte machen alle Gesetze."], 0,
   "Deutschland ist auf Bundesebene vor allem eine repräsentative Demokratie: Die Bürger wählen den Bundestag.")
mc("Welches Beispiel gehört zur direkten Demokratie?", ["ein Volksentscheid über ein Gesetz", "die Wahl eines Bundeskanzlers durch den Bundestag",
   "ein Urteil eines Gerichts", "eine Rede im Parlament"], 0,
   "Bei der direkten Demokratie entscheiden die Bürger selbst über eine Sachfrage. In Deutschland ist das vor allem in Ländern und Gemeinden möglich.")
tf("Auf Bundesebene sieht das Grundgesetz Volksentscheide nur in wenigen Fällen vor, z. B. bei der Neugliederung des Bundesgebietes.", True,
   "Richtig. Volksabstimmungen über normale Bundesgesetze gibt es nicht. In den Ländern und Gemeinden gibt es dagegen Volks- und Bürgerentscheide.")
mc("Welcher Satz beschreibt das Mehrheitsprinzip in einer Demokratie richtig?",
   ["Es gilt, was die Mehrheit beschließt, aber die Rechte der Minderheit bleiben geschützt.",
    "Die Mehrheit darf der Minderheit alle Rechte nehmen.", "Es entscheidet immer die Minderheit.", "Alle müssen immer einstimmig sein."], 0,
   "Ohne Minderheitenschutz könnte eine Mehrheit andere unterdrücken. Grundrechte gelten deshalb für alle.")
short("Wie nennt man in einem Parlament die Parteien oder Fraktionen, die nicht an der Regierung beteiligt sind?",
      ["Opposition", "die Opposition"], "Die Opposition kritisiert und kontrolliert die Regierung und zeigt Alternativen auf.")
mc("Welche Aufgabe hat die Opposition vor allem?", ["die Regierung kontrollieren und Alternativen aufzeigen", "Gesetze unterschreiben",
   "Urteile sprechen", "den Bundespräsidenten ernennen"], 0,
   "Eine starke Opposition gehört zu jeder funktionierenden Demokratie. Sie kann z. B. Anfragen stellen und Untersuchungsausschüsse beantragen.")
short("Wie nennt man die Vielfalt von Meinungen, Interessen und Gruppen in einer Gesellschaft, die in einer Demokratie erwünscht ist?",
      ["Pluralismus", "der Pluralismus"], "Im Pluralismus konkurrieren verschiedene Interessen friedlich miteinander. Konflikte werden nach Regeln ausgetragen.")
mc("Welche Herrschaftsform beschreibt einen Staat, in dem eine Person oder eine kleine Gruppe ohne freie Wahlen und ohne Kontrolle herrscht?",
   ["Diktatur", "parlamentarische Demokratie", "Republik mit Gewaltenteilung", "Bundesstaat"], 0,
   "In einer Diktatur fehlen freie Wahlen, Gewaltenteilung und garantierte Grundrechte.")
mc("Was kennzeichnet einen totalitären Staat zusätzlich zu einer einfachen Diktatur?",
   ["Er will alle Lebensbereiche der Menschen kontrollieren und eine Ideologie durchsetzen.", "Er hat freie Wahlen.",
    "Er hat unabhängige Gerichte.", "Er hat eine starke Opposition."], 0,
   "Beispiele für totalitäre Staaten sind das nationalsozialistische Deutschland und die Sowjetunion unter Stalin.")
match("Ordne die Merkmale der Demokratie oder der Diktatur zu.",
      [["freie, geheime Wahlen", "Demokratie"], ["Einheitspartei ohne Konkurrenz", "Diktatur"]],
      "Freie Wahlen mit echter Auswahl sind ein zentrales Kennzeichen der Demokratie.")
multi("Welche Merkmale gehören zu einer Demokratie?", ["freie Wahlen", "Gewaltenteilung", "Meinungs- und Pressefreiheit",
      "Zensur der Medien", "Verbot jeder Opposition", "unabhängige Gerichte"], [0, 1, 2, 5],
      "Zensur und das Verbot von Opposition sind typisch für Diktaturen.")
mc("Was bedeutet „Rechtsstaat“?", ["Alle staatlichen Stellen sind an Recht und Gesetz gebunden und werden von unabhängigen Gerichten kontrolliert.",
   "Der Staat darf alles, was der Regierung nützt.", "Nur rechte Parteien dürfen regieren.", "Richter werden von der Regierung angewiesen."], 0,
   "Art. 20 Abs. 3 GG: Die vollziehende Gewalt und die Rechtsprechung sind an Gesetz und Recht gebunden.")
multi("Welche Merkmale gehören zum Rechtsstaat?", ["Unabhängigkeit der Richter", "Gleichheit vor dem Gesetz",
      "Rechtsweggarantie gegen den Staat", "Strafe ohne Gesetz", "Willkür der Polizei"], [0, 1, 2],
      "Im Rechtsstaat gilt: keine Strafe ohne Gesetz (Art. 103 Abs. 2 GG), und der Staat darf nicht willkürlich handeln.")
cloze("Art. 97 Abs. 1 GG: „Die Richter sind ___ und nur dem Gesetze unterworfen.“", [["unabhängig"]],
      "Kein Minister darf einem Richter vorschreiben, wie er urteilen soll.")
mc("Was versteht man unter der „wehrhaften“ (streitbaren) Demokratie?",
   ["Die Demokratie kann sich mit rechtlichen Mitteln gegen ihre Feinde schützen, z. B. durch Parteiverbote.",
    "Jeder Bürger muss eine Waffe besitzen.", "Die Bundeswehr regiert im Notfall.", "Demokratie darf nie kritisiert werden."], 0,
   "Nach dem Ende der Weimarer Republik sollte die Demokratie nicht noch einmal legal abgeschafft werden können.")
multi("Welche Instrumente gehören zur wehrhaften Demokratie im Grundgesetz?", ["Parteiverbot durch das Bundesverfassungsgericht",
      "Ewigkeitsklausel", "Verwirkung von Grundrechten", "Abschaffung der Wahlen", "Verbot von Kritik an der Regierung"], [0, 1, 2],
      "Kritik an der Regierung ist ausdrücklich erlaubt und gehört zur Demokratie.")
mc("Was ist mit der „freiheitlichen demokratischen Grundordnung“ (FDGO) gemeint?",
   ["der unveränderliche Kern der Verfassung, z. B. Menschenwürde, Volkssouveränität und Rechtsstaat",
    "die Geschäftsordnung des Bundestages", "die Ordnung in einer Schulklasse", "ein Parteiprogramm"], 0,
   "Das Bundesverfassungsgericht hat die FDGO in mehreren Urteilen beschrieben. Wer sie bekämpft, kann z. B. mit einem Parteiverbot rechnen.")
cloze("Art. 20 Abs. 4 GG gibt allen Deutschen ein Recht zum ___, wenn jemand die verfassungsmäßige Ordnung beseitigen will "
      "und andere Abhilfe nicht möglich ist.", [["Widerstand"]],
      "Das Widerstandsrecht ist das letzte Mittel zur Verteidigung der Demokratie.")
mc("Welche drei Dimensionen des Politikbegriffs unterscheidet die Politikwissenschaft?", ["Polity, Policy, Politics",
   "Bund, Land, Gemeinde", "Legislative, Exekutive, Judikative", "Wirtschaft, Kultur, Sport"], 0,
   "Polity ist die Form (Verfassung, Institutionen), Policy der Inhalt (Ziele, Probleme), Politics der Prozess (Streit, Macht, Kompromiss).")
match("Ordne die Dimensionen des Politikbegriffs zu.",
      [["Polity", "Form: Verfassung, Institutionen, Regeln"], ["Policy", "Inhalt: Ziele und Lösungen für Probleme"],
       ["Politics", "Prozess: Interessen, Macht, Kompromisse"]],
      "Mit diesen drei Dimensionen kann man jedes politische Thema untersuchen.")
mc("Die Klasse 9b streitet, ob das Klassengeld für eine Fahrt oder für eine Party verwendet wird. Am Ende wird abgestimmt. "
   "Welche Dimension des Politikbegriffs steht beim Streiten und Abstimmen im Vordergrund?",
   ["Politics", "Polity", "Policy", "keine"], 0,
   "Politics beschreibt den Prozess: Interessen treffen aufeinander, es wird verhandelt und entschieden.")
tf("Politik findet nur im Bundestag statt.", False,
   "Falsch. Politik findet auch in der Gemeinde, in der Schule (Schülervertretung) und in Vereinen statt, überall wo Regeln für das "
   "Zusammenleben ausgehandelt werden.")
mc("Welche Möglichkeit, sich politisch zu beteiligen, haben Schülerinnen und Schüler direkt an ihrer Schule?",
   ["in der Schülervertretung mitarbeiten", "Gesetze im Bundestag beschließen", "den Bundeskanzler wählen", "Richter werden"], 0,
   "In Thüringen gibt es Klassensprecher, Schülersprecher und Schülervertretungen. Auch das ist gelebte Demokratie.")
multi("Welche Formen politischer Beteiligung sind in Deutschland legal?", ["an einer angemeldeten Demonstration teilnehmen",
      "eine Petition unterschreiben", "einen Leserbrief schreiben", "in einer Bürgerinitiative mitarbeiten", "Wahlzettel fälschen"],
      [0, 1, 2, 3], "Wahlfälschung ist eine Straftat. Alle anderen Formen sind legitime Wege, seine Meinung einzubringen.")
short("Wie nennt man einen Zusammenschluss von Bürgern, die sich gemeinsam für ein konkretes Anliegen vor Ort einsetzen, "
      "z. B. für einen neuen Radweg?", ["Bürgerinitiative", "die Bürgerinitiative", "Buergerinitiative"],
      "Bürgerinitiativen sind meist auf ein Thema begrenzt und lösen sich auf, wenn das Ziel erreicht ist.")
mc("Welche Aussage über Kompromisse in der Demokratie stimmt?", ["Kompromisse sind normal, weil verschiedene Interessen ausgeglichen werden müssen.",
   "Kompromisse sind immer ein Zeichen von Schwäche.", "In der Demokratie gibt es keine Kompromisse.", "Kompromisse sind verboten."], 0,
   "Weil in einer pluralistischen Gesellschaft viele Interessen bestehen, müssen Lösungen oft ausgehandelt werden.")
mc("Welches Zitat stammt von Abraham Lincoln (1863) und beschreibt die Demokratie?",
   ["„Regierung des Volkes, durch das Volk, für das Volk“", "„Der Staat bin ich.“", "„Teile und herrsche.“",
    "„Wissen ist Macht.“"], 0,
   "Lincoln sagte dies in der Rede von Gettysburg. „Der Staat bin ich“ wird dem absolutistischen König Ludwig XIV. zugeschrieben.")
mc("Welche Staatsform hat Deutschland heute?", ["parlamentarische Demokratie und Bundesstaat", "konstitutionelle Monarchie",
   "Präsidialdiktatur", "Einheitsstaat ohne Länder"], 0,
   "Die Regierung hängt vom Vertrauen des Parlaments ab. Das Staatsgebiet ist in 16 Länder gegliedert.")
mc("Was unterscheidet eine parlamentarische von einer präsidentiellen Demokratie?",
   ["In der parlamentarischen Demokratie wählt das Parlament den Regierungschef und kann ihn abwählen.",
    "In der parlamentarischen Demokratie gibt es keine Wahlen.", "In der präsidentiellen Demokratie gibt es kein Parlament.",
    "Es gibt keinen Unterschied."], 0,
   "Ein Beispiel für ein präsidentielles System sind die USA: Dort wird der Präsident getrennt vom Parlament gewählt.")
order("Bringe die Staatsformen in Deutschland in die richtige zeitliche Reihenfolge.",
      ["Deutsches Kaiserreich", "Weimarer Republik", "nationalsozialistische Diktatur", "Bundesrepublik Deutschland und DDR",
       "wiedervereinigtes Deutschland"],
      "1871 bis 1918 Kaiserreich, 1919 bis 1933 Weimarer Republik, 1933 bis 1945 NS-Diktatur, 1949 bis 1990 zwei deutsche Staaten, seit 1990 vereint.")
tf("Die Weimarer Verfassung wurde 1919 in Weimar in Thüringen beschlossen.", True,
   "Richtig. Die Nationalversammlung tagte im Deutschen Nationaltheater in Weimar, weil es in Berlin zu unruhig war.")
mc("Welche Lehre zog der Parlamentarische Rat aus dem Scheitern der Weimarer Republik?",
   ["Er stärkte die Stellung des Kanzlers und schuf Schutzmechanismen gegen Verfassungsfeinde.",
    "Er gab dem Staatsoberhaupt mehr Macht als in Weimar.", "Er schaffte alle Parteien ab.", "Er verbot Wahlen."], 0,
   "Beispiele sind das konstruktive Misstrauensvotum, die Ewigkeitsklausel und die Möglichkeit von Parteiverboten.")
mc("Welche drei Grundsätze bilden den Beutelsbacher Konsens für den Politikunterricht?",
   ["Überwältigungsverbot, Kontroversität, Schülerorientierung", "Pünktlichkeit, Ordnung, Fleiß",
    "Legislative, Exekutive, Judikative", "Freiheit, Gleichheit, Brüderlichkeit"], 0,
   "Lehrkräfte dürfen Schülern keine Meinung aufzwingen. Was in Wissenschaft und Politik umstritten ist, muss auch im Unterricht "
   "umstritten erscheinen. Schüler sollen ihre eigenen Interessen erkennen können.")
mc("Was verlangt das Kontroversitätsgebot im Politikunterricht?",
   ["Was in der Politik umstritten ist, muss auch im Unterricht mit verschiedenen Sichtweisen dargestellt werden.",
    "Lehrkräfte müssen immer ihre eigene Partei vorstellen.", "Über Politik darf nicht gesprochen werden.",
    "Nur eine Meinung ist richtig."], 0,
   "So können Schülerinnen und Schüler sich selbst ein Urteil bilden.")
cloze("In einer Demokratie werden Mächtige auf ___ gewählt und können bei der nächsten Wahl wieder abgewählt werden.",
      [["Zeit"]], "Herrschaft auf Zeit ist ein Kennzeichen der Demokratie. Machtwechsel erfolgen friedlich durch Wahlen.")
free("Sollten auf Bundesebene Volksentscheide über Gesetze eingeführt werden? Nenne Pro- und Kontra-Argumente und bilde dir ein Urteil.",
     "Für Volksentscheide spricht, dass die Bürger direkt mitbestimmen können und sich mehr für Politik interessieren. Dagegen spricht, "
     "dass schwierige Themen auf Ja oder Nein verkürzt werden. Ich wäre für Volksentscheide nur bei wenigen, gut erklärten Fragen.",
     ["Mindestens ein Pro-Argument ist genannt.", "Mindestens ein Kontra-Argument ist genannt.", "Ein begründetes eigenes Urteil ist erkennbar."])
free("Erkläre an einem Beispiel aus deinem Alltag (Schule, Verein, Familie), wie dort demokratisch entschieden wird oder werden könnte.",
     "In unserer Klasse wählen wir einmal im Jahr den Klassensprecher in geheimer Wahl. Jeder darf kandidieren, und die Stimme jeder "
     "Schülerin und jedes Schülers zählt gleich.",
     ["Ein konkretes Beispiel ist beschrieben.", "Demokratische Merkmale (z. B. Wahl, Mehrheit, Mitsprache) werden genannt."], meinung=False)
tf("In einer Demokratie darf man die Regierung öffentlich kritisieren.", True,
   "Richtig. Kritik an der Regierung ist durch die Meinungs- und Pressefreiheit geschützt und für die Demokratie wichtig.")
mc("Was bedeutet „Legitimation“ politischer Macht in der Demokratie?", ["Die Macht ist durch Wahlen vom Volk abgeleitet und damit anerkannt.",
   "Die Macht wurde geerbt.", "Die Macht wurde mit Gewalt erobert.", "Die Macht wurde gekauft."], 0,
   "Jede staatliche Stelle muss sich über eine Kette von Wahlen und Ernennungen auf das Volk zurückführen lassen.")

# ------------------------------------------------------------------ Wahlen
topic("wahlen")
multi("Welche Wahlgrundsätze nennt Art. 38 Abs. 1 GG für die Wahl zum Bundestag?", ["allgemein", "unmittelbar", "frei", "gleich",
      "geheim", "öffentlich", "freiwillig bezahlt"], [0, 1, 2, 3, 4],
      "Die Abgeordneten werden in allgemeiner, unmittelbarer, freier, gleicher und geheimer Wahl gewählt.",
      "Es sind fünf.")
match("Ordne jeden Wahlgrundsatz seiner Bedeutung zu.",
      [["allgemein", "Alle Staatsbürger ab dem Wahlalter dürfen wählen."], ["unmittelbar", "Die Wähler wählen die Abgeordneten direkt."],
       ["frei", "Niemand darf zur Stimmabgabe für jemanden gezwungen werden."], ["gleich", "Jede Stimme hat das gleiche Gewicht."],
       ["geheim", "Niemand darf erfahren, wie jemand gewählt hat."]],
      "Die Wahlgrundsätze sichern, dass Wahlen demokratisch sind.")
mc("Ein Unternehmer verspricht seinen Mitarbeitern eine Prämie, wenn sie ein Foto ihres ausgefüllten Stimmzettels zeigen. "
   "Welche Wahlgrundsätze werden verletzt?", ["frei und geheim", "allgemein und unmittelbar", "nur gleich", "keiner"], 0,
   "Druck oder Belohnung verletzt die freie Wahl, das Vorzeigen des Stimmzettels das Wahlgeheimnis.")
mc("Früher hatten in Preußen reiche Bürger mehr Stimmgewicht als arme (Dreiklassenwahlrecht). Welcher heutige Wahlgrundsatz "
   "verbietet das?", ["gleich", "geheim", "unmittelbar", "frei"], 0,
   "Heute zählt jede Stimme gleich, unabhängig von Einkommen, Bildung oder Geschlecht.")
mc("Welcher Wahlgrundsatz wäre verletzt, wenn Frauen nicht wählen dürften?", ["allgemein", "geheim", "unmittelbar", "frei"], 0,
   "Allgemein heißt: Kein Staatsbürger darf aus Gründen wie Geschlecht, Religion oder Einkommen ausgeschlossen werden.")
mc("Seit wann dürfen Frauen in Deutschland wählen?", ["seit 1918/1919", "seit 1949", "seit 1871", "seit 1990"], 0,
   "Das Frauenwahlrecht wurde im November 1918 eingeführt. Bei der Wahl zur Nationalversammlung im Januar 1919 wählten Frauen zum ersten Mal.")
short("Ab welchem Alter darf man bei der Bundestagswahl wählen? (Zahl)", ["18", "18 Jahre", "achtzehn", "ab 18"],
      "Aktives Wahlrecht zum Bundestag besteht ab 18 Jahren (Art. 38 Abs. 2 GG).")
mc("Was bedeutet „passives Wahlrecht“?", ["das Recht, selbst gewählt zu werden", "das Recht, nicht zur Wahl zu gehen",
   "das Recht, im Wahllokal zuzuschauen", "das Recht, per Brief zu wählen"], 0,
   "Aktives Wahlrecht heißt wählen dürfen, passives Wahlrecht heißt kandidieren und gewählt werden dürfen.")
match("Ordne die Begriffe zu.", [["aktives Wahlrecht", "wählen dürfen"], ["passives Wahlrecht", "gewählt werden dürfen"]],
      "Beim Bundestag liegen beide Altersgrenzen bei 18 Jahren.")
tf("Bei der Europawahl 2024 durften in Deutschland erstmals schon 16-Jährige wählen.", True,
   "Richtig. Das Wahlalter für die Europawahl wurde in Deutschland auf 16 Jahre gesenkt.")
mc("Wie viele Stimmen hat jeder Wähler bei der Bundestagswahl?", ["zwei", "eine", "drei", "so viele, wie es Parteien gibt"], 0,
   "Mit der Erststimme wählt man eine Person im Wahlkreis, mit der Zweitstimme die Landesliste einer Partei.")
match("Ordne die Stimmen ihrer Funktion zu.", [["Erststimme", "Wahl einer Kandidatin oder eines Kandidaten im Wahlkreis"],
       ["Zweitstimme", "Wahl der Landesliste einer Partei"]],
      "Die Zweitstimme entscheidet darüber, wie viele Sitze eine Partei insgesamt im Bundestag bekommt.")
mc("Welche Stimme ist für die Verteilung der Sitze auf die Parteien im Bundestag entscheidend?", ["die Zweitstimme", "die Erststimme",
   "beide genau gleich", "keine, das Los entscheidet"], 0,
   "Die Sitze werden nach dem Anteil der Zweitstimmen verteilt. Deshalb ist die Zweitstimme die wichtigere Stimme.")
tf("Die Zweitstimme ist weniger wichtig als die Erststimme, weil sie an zweiter Stelle steht.", False,
   "Falsch. Der Name ist irreführend: Die Zweitstimme bestimmt die Stärke der Parteien im Bundestag.")
short("Wie nennt man das Wahlsystem für den Bundestag, das Elemente von Mehrheits- und Verhältniswahl verbindet?",
      ["personalisierte Verhältniswahl", "personalisiertes Verhältniswahlrecht", "Verhältniswahl", "personalisierte Verhaeltniswahl"],
      "Personen werden über die Erststimme gewählt, die Stärke der Parteien richtet sich aber im Verhältnis nach den Zweitstimmen.")
match("Ordne die Wahlsysteme ihren Merkmalen zu.",
      [["Mehrheitswahl", "Wer im Wahlkreis die meisten Stimmen hat, gewinnt den Sitz."],
       ["Verhältniswahl", "Parteien bekommen Sitze entsprechend ihrem Stimmenanteil."]],
      "Mehrheitswahl führt oft zu klaren Mehrheiten, Verhältniswahl bildet die Meinungen genauer ab.")
mc("Welcher Vorteil wird der Verhältniswahl meist zugeschrieben?", ["Das Parlament spiegelt die Stimmenverteilung recht genau wider.",
   "Es gibt immer nur zwei Parteien.", "Eine Partei hat immer die absolute Mehrheit.", "Es gibt keine Koalitionen."], 0,
   "Nachteil kann sein, dass viele Parteien ins Parlament kommen und Koalitionen nötig werden.")
mc("Welcher Vorteil wird der Mehrheitswahl meist zugeschrieben?", ["klare Mehrheiten und eine enge Bindung zwischen Abgeordnetem und Wahlkreis",
   "Jede kleine Partei kommt sicher ins Parlament.", "Alle Stimmen werden exakt abgebildet.", "Es braucht keine Kandidaten."], 0,
   "Nachteil: Stimmen für unterlegene Kandidaten bleiben ohne Wirkung, kleine Parteien haben es schwer.")
short("Wie viel Prozent der Zweitstimmen braucht eine Partei grundsätzlich, um in den Bundestag einzuziehen? (Zahl)",
      ["5", "5 %", "5%", "fünf", "5 Prozent", "fünf Prozent"],
      "Die Fünf-Prozent-Hürde (Sperrklausel) soll eine Zersplitterung des Parlaments verhindern. Für Parteien nationaler Minderheiten "
      "gilt sie nicht.")
mc("Warum gibt es die Fünf-Prozent-Hürde bei der Bundestagswahl?", ["um eine Zersplitterung des Parlaments in viele kleine Parteien zu verhindern",
   "um Wahlen billiger zu machen", "um große Parteien zu verbieten", "um die Zahl der Wähler zu senken"], 0,
   "In der Weimarer Republik saßen sehr viele Parteien im Reichstag, was die Regierungsbildung erschwerte.")
tf("Für Parteien nationaler Minderheiten, z. B. der dänischen Minderheit, gilt die Fünf-Prozent-Hürde bei der Bundestagswahl nicht.", True,
   "Richtig. Der Südschleswigsche Wählerverband (SSW) ist davon befreit.")
short("Für wie viele Jahre wird der Bundestag gewählt? (Zahl)", ["4", "vier", "4 Jahre", "vier Jahre"],
      "Die Wahlperiode des Bundestages dauert vier Jahre (Art. 39 GG).")
mc("Wie heißt das Gebiet, in dem mit der Erststimme ein Abgeordneter direkt gewählt wird?", ["Wahlkreis", "Bundesland", "Wahllokal",
   "Wahlbezirk der EU"], 0, "Deutschland ist für die Bundestagswahl in Wahlkreise eingeteilt. Thüringen hat mehrere davon.")
mc("Was ist eine Landesliste?", ["eine Liste von Kandidaten, die eine Partei für ein Bundesland aufstellt", "eine Liste aller Wähler eines Landes",
   "die Liste der Ministerpräsidenten", "ein Verzeichnis der Gesetze eines Landes"], 0,
   "Über die Landesliste ziehen Kandidaten in der festgelegten Reihenfolge in den Bundestag ein.")
mc("Wie kann man wählen, wenn man am Wahltag nicht ins Wahllokal gehen kann?", ["per Briefwahl", "per Telefon", "per E-Mail",
   "durch einen Freund, der für einen mitwählt"], 0,
   "Die Briefwahl muss man vorher beantragen. Wählen lassen durch andere ist nicht erlaubt, außer als Hilfe bei Behinderung.")
order("Bringe den Ablauf einer Wahl im Wahllokal in die richtige Reihenfolge.",
      ["Wahlbenachrichtigung und Ausweis vorzeigen", "Stimmzettel erhalten", "in der Wahlkabine ankreuzen",
       "Stimmzettel falten und in die Urne werfen", "nach 18 Uhr öffentliche Auszählung"],
      "Das Wahllokal ist von 8 bis 18 Uhr geöffnet. Die Auszählung ist öffentlich, jeder darf zusehen.")
tf("Die Auszählung der Stimmen im Wahllokal ist öffentlich, jeder darf zuschauen.", True,
   "Richtig. Die Öffentlichkeit der Auszählung schafft Vertrauen und erschwert Manipulation.")
tf("In Deutschland besteht eine gesetzliche Wahlpflicht.", False,
   "Falsch. Wählen ist ein Recht, keine Pflicht. In manchen Ländern wie Belgien oder Australien gibt es dagegen eine Wahlpflicht.")
short("Wie nennt man den Anteil der Wahlberechtigten, die tatsächlich gewählt haben?", ["Wahlbeteiligung", "die Wahlbeteiligung"],
      "Eine hohe Wahlbeteiligung gilt als Zeichen für eine lebendige Demokratie.")
mc("Was zeigt eine Hochrechnung am Wahlabend?", ["eine Schätzung des Ergebnisses auf Grundlage bereits ausgezählter Stimmen",
   "das amtliche Endergebnis", "eine Umfrage vor der Wahl", "die Zahl der Wahllokale"], 0,
   "Hochrechnungen werden im Laufe des Abends immer genauer. Das amtliche Endergebnis wird später festgestellt.")
mc("Was ist eine Prognose am Wahlabend um 18 Uhr?", ["eine Vorhersage, die vor allem auf Befragungen von Wählern beim Verlassen der Wahllokale beruht",
   "das amtliche Ergebnis", "eine Aussage des Bundespräsidenten", "eine Liste der Kandidaten"], 0,
   "Diese Befragungen nennt man auch „exit polls“. Ergebnisse dürfen erst nach Schließung der Wahllokale veröffentlicht werden.")
mc("Wer ist bei der Bundestagswahl wahlberechtigt?", ["Deutsche ab 18 Jahren", "alle Menschen, die in Deutschland wohnen, ab 16",
   "nur Steuerzahler", "nur Parteimitglieder"], 0,
   "Bei der Bundestagswahl dürfen deutsche Staatsangehörige ab 18 wählen. EU-Bürger dürfen in Deutschland bei Kommunal- und Europawahlen wählen.")
tf("EU-Bürger, die in Deutschland wohnen, dürfen bei Kommunalwahlen wählen.", True,
   "Richtig. Das Kommunalwahlrecht für Unionsbürger ist im Grundgesetz (Art. 28 Abs. 1) verankert.")
mc("Welches Wahlrecht haben Menschen ohne deutsche oder EU-Staatsangehörigkeit, die in Deutschland leben?",
   ["Sie dürfen bei staatlichen Wahlen nicht wählen.", "Sie dürfen bei allen Wahlen wählen.", "Sie dürfen nur bei der Bundestagswahl wählen.",
    "Sie müssen wählen."], 0,
   "Das Wahlrecht ist an die Staatsangehörigkeit gebunden. Viele Gemeinden haben aber Beiräte, in denen sie mitwirken können.")
order("Bringe die Schritte von der Bundestagswahl bis zur neuen Regierung in die richtige Reihenfolge.",
      ["Bundestagswahl", "Koalitionsverhandlungen", "Wahl des Bundeskanzlers im Bundestag", "Ernennung der Minister durch den Bundespräsidenten"],
      "Hat keine Partei allein die Mehrheit, verhandeln mehrere Parteien über eine Koalition.")
short("Wie nennt man ein Regierungsbündnis aus mehreren Parteien?", ["Koalition", "die Koalition", "Regierungskoalition"],
      "In Deutschland regieren auf Bundesebene seit Jahrzehnten Koalitionen, weil selten eine Partei allein die Mehrheit erreicht.")
mc("Wie nennt man den schriftlichen Vertrag, in dem die Regierungsparteien ihre gemeinsamen Pläne festlegen?", ["Koalitionsvertrag",
   "Grundgesetz", "Parteiprogramm", "Wahlschein"], 0,
   "Ein Koalitionsvertrag ist eine politische Vereinbarung, kein einklagbares Gesetz.")
mc("Was ist ein Wahlprogramm?", ["eine Schrift, in der eine Partei ihre Ziele für die nächste Wahlperiode vorstellt",
   "der Ablaufplan im Wahllokal", "ein Fernsehprogramm am Wahlabend", "die Liste aller Wahlberechtigten"], 0,
   "Wahlprogramme helfen beim Vergleich der Parteien. Online-Tools wie der Wahl-O-Mat bauen darauf auf.")
mc("Was ist der Wahl-O-Mat?", ["ein Online-Angebot der Bundeszentrale für politische Bildung, das eigene Positionen mit denen der Parteien vergleicht",
   "ein Automat zum Wählen", "eine Partei", "ein Gerät zur Stimmenauszählung"], 0,
   "Er ist eine Orientierungshilfe, keine Wahlempfehlung.")
mc("Wann findet bei Bundestagswahlen der Wahltag statt?", ["an einem Sonntag oder gesetzlichen Feiertag", "immer an einem Montag",
   "an einem beliebigen Werktag", "immer am 1. Januar"], 0, "So können möglichst viele Berufstätige wählen gehen.")
mc("Welche Mittel des Wahlkampfs nutzen Parteien typischerweise?", ["Wahlplakate, Werbespots, Infostände und Beiträge in sozialen Medien",
   "Bezahlung von Wählern", "Schließung von Wahllokalen", "Verbot anderer Parteien"], 0,
   "Stimmen zu kaufen ist eine Straftat. Wahlwerbung ist dagegen erlaubt und gehört zum demokratischen Wettbewerb.")
tf("Wer ins Wahllokal geht und einen ungültigen Stimmzettel abgibt, zählt trotzdem zur Wahlbeteiligung.", True,
   "Richtig. Ungültige Stimmen zählen zur Wahlbeteiligung, werden aber bei der Sitzverteilung nicht berücksichtigt.")
cloze("Wer am Wahltag in einem anderen Ort ist, kann vorher die ___wahl beantragen.", [["Brief"]],
      "Die Briefwahl ermöglicht die Teilnahme auch bei Abwesenheit.", "Die Unterlagen kommen mit der Post.")
mc("Wer wird über die Erststimme in den Bundestag gewählt?", ["Wahlkreiskandidaten", "nur Minister", "der Bundespräsident",
   "nur Parteivorsitzende"], 0, "Wer im Wahlkreis die meisten Erststimmen erhält, kann den Wahlkreis direkt gewinnen.")
mc("Welche Rolle spielen Meinungsumfragen vor einer Wahl?", ["Sie zeigen Stimmungen, sind aber keine sicheren Vorhersagen des Ergebnisses.",
   "Sie stehen schon vorher als Ergebnis fest.", "Sie ersetzen die Wahl.", "Sie sind verboten."], 0,
   "Umfragen haben eine Fehlerspanne und können sich bis zum Wahltag ändern.")
free("Sollte das Wahlalter bei Bundestagswahlen auf 16 Jahre gesenkt werden? Begründe deine Meinung mit mindestens zwei Argumenten.",
     "Ich bin dafür, weil Entscheidungen über Klima, Schule und Rente vor allem Jüngere betreffen und 16-Jährige bei der Europawahl "
     "auch schon wählen dürfen. Ein Gegenargument ist, dass manche sich noch wenig mit Politik beschäftigen.",
     ["Eine klare Position ist erkennbar.", "Mindestens zwei Argumente werden genannt.", "Ein Gegenargument wird berücksichtigt."])
free("Ben sagt: „Meine Stimme ändert sowieso nichts, ich gehe nicht wählen.“ Was könntest du ihm antworten?",
     "Ich würde Ben sagen, dass Wahlen oft knapp ausgehen und viele einzelne Stimmen zusammen viel bewirken. Wer nicht wählt, "
     "überlässt die Entscheidung anderen.",
     ["Es wird auf Bens Aussage eingegangen.", "Mindestens ein Argument ist genannt."])
mc("Was bedeutet „Stimmensplitting“?", ["Erst- und Zweitstimme für verschiedene Parteien abgeben", "einen Stimmzettel zerreißen",
   "zweimal wählen", "die Stimme verkaufen"], 0, "Stimmensplitting ist erlaubt. Man kann z. B. einen Wahlkreiskandidaten wählen, "
   "der nicht der Partei angehört, die man mit der Zweitstimme wählt.")
mc("Welche Behörde leitet die Durchführung der Bundestagswahl?", ["die Bundeswahlleiterin bzw. der Bundeswahlleiter",
   "das Bundesverfassungsgericht", "die Bundeswehr", "die Europäische Kommission"], 0,
   "Bundes-, Landes- und Kreiswahlleiter organisieren die Wahl. In den Wahllokalen arbeiten ehrenamtliche Wahlhelfer.")
tf("Wahlhelfer im Wahllokal sind meist ehrenamtliche Bürgerinnen und Bürger.", True,
   "Richtig. Ohne viele ehrenamtliche Helfer könnten Wahlen nicht durchgeführt werden.")

# ------------------------------------------------------------------ Verfassungsorgane
topic("verfassungsorgane")
multi("Welche dieser Institutionen sind ständige Verfassungsorgane des Bundes?", ["Bundestag", "Bundesrat", "Bundesregierung",
      "Bundespräsident", "Bundesverfassungsgericht", "Landtag"], [0, 1, 2, 3, 4],
      "Der Landtag ist ein Organ eines Landes, kein Verfassungsorgan des Bundes. Die Bundesversammlung tritt nur zur Wahl des "
      "Bundespräsidenten zusammen.")
short("In welchem Gebäude in Berlin tagt der Bundestag?", ["Reichstagsgebäude", "Reichstag", "im Reichstagsgebäude", "im Reichstag"],
      "Seit 1999 tagt der Bundestag im umgebauten Reichstagsgebäude mit der gläsernen Kuppel.")
multi("Welche Aufgaben hat der Bundestag?", ["Gesetze beschließen", "den Bundeskanzler wählen", "die Regierung kontrollieren",
      "den Bundeshaushalt beschließen", "Urteile in Strafprozessen sprechen"], [0, 1, 2, 3],
      "Urteile sprechen Gerichte. Der Bundestag ist Gesetzgeber, Wahlorgan und Kontrollorgan.")
mc("Wer wählt den Bundeskanzler oder die Bundeskanzlerin?", ["der Bundestag", "das Volk direkt", "der Bundesrat",
   "das Bundesverfassungsgericht"], 0,
   "Der Bundestag wählt auf Vorschlag des Bundespräsidenten ohne Aussprache (Art. 63 GG). Das Volk wählt den Kanzler nicht direkt.")
tf("Die Bürgerinnen und Bürger wählen den Bundeskanzler direkt.", False,
   "Falsch. Die Bürger wählen den Bundestag, und dieser wählt den Bundeskanzler.")
short("Wie nennt man die Mehrheit der Mitglieder des Bundestages, die zur Wahl des Bundeskanzlers im ersten Wahlgang nötig ist?",
      ["Kanzlermehrheit", "absolute Mehrheit", "die Kanzlermehrheit", "die absolute Mehrheit"],
      "Es reicht nicht die Mehrheit der anwesenden Abgeordneten, sondern es braucht mehr als die Hälfte aller Mitglieder.")
mc("Wie kann der Bundestag einen Bundeskanzler vorzeitig abwählen?", ["durch ein konstruktives Misstrauensvotum", "durch eine Volksabstimmung",
   "durch ein Urteil des Bundesrates", "durch einen Beschluss des Bundespräsidenten"], 0,
   "Nach Art. 67 GG muss der Bundestag gleichzeitig mit der Mehrheit seiner Mitglieder einen Nachfolger wählen.")
mc("Warum heißt das Misstrauensvotum „konstruktiv“?", ["weil zugleich ein neuer Kanzler gewählt werden muss",
   "weil es besonders freundlich ist", "weil es auf einer Baustelle stattfindet", "weil der Bundesrat zustimmen muss"], 0,
   "So soll verhindert werden, dass eine Regierung gestürzt wird, ohne dass es eine neue Mehrheit gibt, wie oft in der Weimarer Republik.")
tf("Ein konstruktives Misstrauensvotum war in der Geschichte der Bundesrepublik bisher nur einmal erfolgreich (1982).", True,
   "Richtig. 1982 wurde Helmut Schmidt abgewählt und Helmut Kohl zum Kanzler gewählt. 1972 scheiterte ein Versuch gegen Willy Brandt.")
mc("Was ist die Vertrauensfrage (Art. 68 GG)?", ["Der Kanzler lässt den Bundestag abstimmen, ob er ihm noch das Vertrauen ausspricht.",
   "Der Bundespräsident fragt das Volk nach seiner Meinung.", "Eine Umfrage über Politiker.", "Eine Frage im Unterricht."], 0,
   "Findet der Kanzler keine Mehrheit, kann der Bundespräsident auf seinen Vorschlag den Bundestag auflösen. Dann gibt es Neuwahlen.")
short("Wie nennt man die Befugnis des Bundeskanzlers, die Grundlinien der Politik festzulegen?", ["Richtlinienkompetenz",
      "die Richtlinienkompetenz"], "Art. 65 GG: „Der Bundeskanzler bestimmt die Richtlinien der Politik und trägt dafür die Verantwortung.“")
match("Ordne die Prinzipien der Bundesregierung (Art. 65 GG) ihrer Bedeutung zu.",
      [["Kanzlerprinzip", "Der Kanzler bestimmt die Richtlinien der Politik."],
       ["Ressortprinzip", "Jeder Minister leitet seinen Geschäftsbereich selbstständig."],
       ["Kollegialprinzip", "Bei Meinungsverschiedenheiten zwischen Ministern entscheidet die Regierung gemeinsam."]],
      "Die drei Prinzipien regeln die Zusammenarbeit innerhalb der Bundesregierung.")
mc("Woraus besteht die Bundesregierung?", ["aus dem Bundeskanzler und den Bundesministern", "aus allen Abgeordneten des Bundestages",
   "aus den Ministerpräsidenten der Länder", "aus dem Bundespräsidenten und den Richtern"], 0,
   "Die Bundesregierung wird auch Kabinett genannt (Art. 62 GG).")
mc("Wer ernennt die Bundesminister?", ["der Bundespräsident auf Vorschlag des Bundeskanzlers", "der Bundesrat",
   "das Volk", "der Bundestagspräsident"], 0, "Der Kanzler sucht seine Minister aus, der Bundespräsident ernennt sie formell (Art. 64 GG).")
short("Wer ist das Staatsoberhaupt der Bundesrepublik Deutschland? (Amt)", ["Bundespräsident", "der Bundespräsident",
      "Bundespräsidentin", "die Bundespräsidentin"], "Der Bundespräsident vertritt Deutschland nach außen und hat vor allem repräsentative Aufgaben.")
mc("Wer wählt den Bundespräsidenten?", ["die Bundesversammlung", "das Volk direkt", "der Bundesrat allein", "die Bundesregierung"], 0,
   "Die Bundesversammlung besteht aus den Mitgliedern des Bundestages und ebenso vielen Mitgliedern, die von den Landesparlamenten gewählt werden.")
mc("Aus wem besteht die Bundesversammlung?", ["aus allen Bundestagsabgeordneten und ebenso vielen von den Landtagen gewählten Mitgliedern",
   "nur aus den Ministerpräsidenten", "aus allen Bürgerinnen und Bürgern", "aus den Richtern des Bundesverfassungsgerichts"], 0,
   "Die Landtage können auch Personen wählen, die nicht Abgeordnete sind, z. B. Sportler oder Künstler.")
short("Für wie viele Jahre wird der Bundespräsident gewählt? (Zahl)", ["5", "fünf", "5 Jahre", "fünf Jahre"],
      "Die Amtszeit dauert fünf Jahre. Eine anschließende Wiederwahl ist nur einmal zulässig (Art. 54 GG).")
mc("Wie oft darf ein Bundespräsident direkt hintereinander wiedergewählt werden?", ["einmal", "gar nicht", "beliebig oft", "dreimal"], 0,
   "Eine anschließende Wiederwahl ist nur einmal möglich. Somit kann man höchstens zehn Jahre am Stück im Amt sein.")
short("Wie alt muss man mindestens sein, um Bundespräsident werden zu können? (Zahl)", ["40", "vierzig", "40 Jahre"],
      "Wählbar ist jeder Deutsche, der das Wahlrecht zum Bundestag besitzt und das 40. Lebensjahr vollendet hat.")
multi("Welche Aufgaben hat der Bundespräsident?", ["Gesetze ausfertigen (unterzeichnen)", "den Bundeskanzler zur Wahl vorschlagen",
      "Deutschland völkerrechtlich vertreten", "Begnadigungen aussprechen", "die Richtlinien der Politik bestimmen"], [0, 1, 2, 3],
      "Die Richtlinien der Politik bestimmt der Bundeskanzler, nicht der Bundespräsident.")
tf("Der Bundespräsident prüft vor der Unterzeichnung, ob ein Gesetz verfassungsgemäß zustande gekommen ist, und kann die Unterschrift "
   "in seltenen Fällen verweigern.", True,
   "Richtig. Das ist seit 1949 nur wenige Male vorgekommen, z. B. wenn er Zweifel an der Verfassungsmäßigkeit hatte.")
mc("Warum hat der Bundespräsident weniger Macht als der Reichspräsident der Weimarer Republik?",
   ["Der Parlamentarische Rat wollte keinen „Ersatzkaiser“ mit Notverordnungsrecht mehr.", "Weil er jünger ist.",
    "Weil er vom Volk gewählt wird.", "Weil er nur für ein Jahr gewählt wird."], 0,
   "Der Weimarer Reichspräsident wurde direkt gewählt, konnte per Notverordnung regieren und den Reichstag auflösen.")
mc("Wer vertritt den Bundespräsidenten, wenn er verhindert ist?", ["der Präsident bzw. die Präsidentin des Bundesrates",
   "der Bundeskanzler", "der Bundestagspräsident", "der Präsident des Bundesverfassungsgerichts"], 0,
   "Nach Art. 57 GG nimmt der Bundesratspräsident die Befugnisse wahr. Dieses Amt wechselt jedes Jahr zwischen den Ländern.")
mc("Wer sitzt im Bundesrat?", ["Mitglieder der Landesregierungen", "direkt gewählte Senatoren", "alle Landtagsabgeordneten",
   "Bürgermeister großer Städte"], 0,
   "Im Bundesrat sitzen Mitglieder der Regierungen der 16 Länder, z. B. Ministerpräsidenten und Minister.")
mc("Welche Aufgabe hat der Bundesrat?", ["Durch ihn wirken die Länder bei Gesetzgebung und Verwaltung des Bundes mit.",
   "Er wählt den Bundeskanzler.", "Er spricht Urteile.", "Er ernennt die Bundesminister."], 0,
   "Art. 50 GG. Der Bundesrat ist die Vertretung der Länder auf Bundesebene.")
mc("Wonach richtet sich die Zahl der Stimmen eines Landes im Bundesrat?", ["nach der Einwohnerzahl, gestaffelt von 3 bis 6 Stimmen",
   "jedes Land hat genau 1 Stimme", "nach der Fläche", "nach der Wirtschaftskraft"], 0,
   "Größere Länder haben mehr Stimmen, aber nicht im genauen Verhältnis zur Einwohnerzahl. So haben kleine Länder vergleichsweise viel Gewicht.")
short("Wie viele Stimmen hat Thüringen im Bundesrat? (Zahl)", ["4", "vier", "4 Stimmen"],
      "Länder mit mehr als zwei Millionen Einwohnern haben vier Stimmen. Thüringen gehört dazu.")
tf("Ein Land muss seine Stimmen im Bundesrat einheitlich abgeben.", True,
   "Richtig. Die Stimmen eines Landes können nur einheitlich abgegeben werden (Art. 51 Abs. 3 GG). Uneinige Koalitionen enthalten sich oft.")
mc("Wo hat das Bundesverfassungsgericht seinen Sitz?", ["in Karlsruhe", "in Berlin", "in Bonn", "in Leipzig"], 0,
   "Das Bundesverfassungsgericht sitzt in Karlsruhe, bewusst nicht in der Hauptstadt. In Leipzig sitzt das Bundesverwaltungsgericht.")
short("Wie nennt man das Bundesverfassungsgericht wegen seiner Aufgabe oft?", ["Hüter der Verfassung", "Hueter der Verfassung",
      "Hüter des Grundgesetzes"], "Es wacht darüber, dass alle staatlichen Organe das Grundgesetz einhalten.")
multi("Wofür ist das Bundesverfassungsgericht zuständig?", ["Verfassungsbeschwerden", "Parteiverbote", "Streit zwischen Bund und Ländern",
      "Prüfung, ob Gesetze mit dem Grundgesetz vereinbar sind", "Verkehrsunfälle", "Mietstreitigkeiten"], [0, 1, 2, 3],
      "Für Verkehrsunfälle oder Mietstreit sind die Fachgerichte zuständig, z. B. Amts- und Landgerichte.")
mc("Wie viele Richterinnen und Richter hat das Bundesverfassungsgericht insgesamt?", ["16", "9", "27", "100"], 0,
   "Es hat zwei Senate mit je acht Richtern.")
mc("Wer wählt die Richter des Bundesverfassungsgerichts?", ["je zur Hälfte Bundestag und Bundesrat", "der Bundeskanzler",
   "das Volk", "die Richter selbst"], 0, "Für die Wahl ist eine Zweidrittelmehrheit nötig. So sollen breit akzeptierte Personen gewählt werden.")
short("Für wie viele Jahre werden Richter des Bundesverfassungsgerichts gewählt? (Zahl)", ["12", "zwölf", "12 Jahre"],
      "Die Amtszeit dauert zwölf Jahre, eine Wiederwahl ist ausgeschlossen. Das stärkt ihre Unabhängigkeit.")
tf("Das Bundesverfassungsgericht wird von sich aus tätig, wenn es ein Gesetz für verfassungswidrig hält.", False,
   "Falsch. Das Gericht entscheidet nur, wenn es angerufen wird, z. B. durch eine Verfassungsbeschwerde oder einen Antrag.")
mc("Was ist eine Normenkontrolle?", ["die Prüfung, ob ein Gesetz mit dem Grundgesetz vereinbar ist", "eine Verkehrskontrolle",
   "die Kontrolle von Wahlplakaten", "die Prüfung der Rechtschreibung von Gesetzen"], 0,
   "Bei der abstrakten Normenkontrolle können z. B. die Bundesregierung, eine Landesregierung oder ein Viertel der Bundestagsmitglieder "
   "ein Gesetz prüfen lassen.")
match("Ordne den Verfassungsorganen ihre Hauptaufgabe zu.",
      [["Bundestag", "beschließt Gesetze und wählt den Kanzler"], ["Bundesrat", "vertritt die Länder auf Bundesebene"],
       ["Bundesregierung", "leitet die Politik und führt Gesetze aus"], ["Bundespräsident", "Staatsoberhaupt mit repräsentativen Aufgaben"],
       ["Bundesverfassungsgericht", "wacht über die Einhaltung des Grundgesetzes"]],
      "Die Verfassungsorgane kontrollieren sich gegenseitig.")
cloze("Art. 38 Abs. 1 GG: Die Abgeordneten sind Vertreter des ganzen Volkes, an Aufträge und Weisungen nicht gebunden und nur ihrem "
      "___ unterworfen.", [["Gewissen"]],
      "Das nennt man freies Mandat. Kein Abgeordneter kann gezwungen werden, gegen seine Überzeugung abzustimmen.")
mc("Was ist eine Fraktion im Bundestag?", ["ein Zusammenschluss von Abgeordneten meist derselben Partei", "ein Ausschuss für Finanzen",
   "eine Gruppe von Richtern", "ein Teil der Bundesregierung"], 0,
   "Fraktionen organisieren die Arbeit im Parlament. Für eine Fraktion braucht man mindestens fünf Prozent der Abgeordneten.")
mc("Was versteht man unter Fraktionsdisziplin?", ["Die Abgeordneten einer Fraktion stimmen meist einheitlich ab.",
   "Abgeordnete müssen pünktlich sein.", "Abgeordnete dürfen nicht reden.", "Fraktionen dürfen sich nicht treffen."], 0,
   "Fraktionsdisziplin ist üblich, aber kein rechtlicher Zwang, denn Abgeordnete haben ein freies Mandat. Einen echten Fraktionszwang "
   "darf es nicht geben.")
mc("In welchen Gremien des Bundestages wird ein großer Teil der Detailarbeit an Gesetzen erledigt?", ["in den Ausschüssen",
   "in der Bundesversammlung", "im Kabinett", "in der Kantine"], 0,
   "In Fachausschüssen (z. B. für Bildung oder Haushalt) beraten Abgeordnete und hören Sachverständige an.")
multi("Mit welchen Mitteln kann der Bundestag die Regierung kontrollieren?", ["Kleine und Große Anfragen", "Fragestunde",
      "Untersuchungsausschüsse", "konstruktives Misstrauensvotum", "Verhaftung von Ministern"], [0, 1, 2, 3],
      "Diese Kontrollrechte werden vor allem von der Opposition genutzt.")
mc("Wer leitet die Sitzungen des Bundestages?", ["die Bundestagspräsidentin bzw. der Bundestagspräsident", "der Bundeskanzler",
   "der Bundespräsident", "der älteste Minister"], 0,
   "Das Bundestagspräsidium leitet die Sitzungen. Das Amt ist protokollarisch das zweithöchste im Staat nach dem Bundespräsidenten.")
tf("Bundestagsabgeordnete genießen Immunität, d. h. sie dürfen grundsätzlich nur mit Genehmigung des Bundestages strafrechtlich "
   "verfolgt werden.", True,
   "Richtig. Die Immunität schützt die Arbeitsfähigkeit des Parlaments. Der Bundestag kann sie aufheben.")
mc("Wie nennt man die Gruppe der Abgeordneten, die die Regierung unterstützen?", ["Regierungsmehrheit (Koalitionsfraktionen)",
   "Opposition", "Bundesversammlung", "Senat"], 0,
   "Im parlamentarischen System verläuft die wichtigste Trennlinie nicht zwischen Parlament und Regierung, sondern zwischen "
   "Regierungsmehrheit und Opposition.")
order("Bringe die Ämter in die protokollarische Rangfolge, beginnend mit dem höchsten.",
      ["Bundespräsident", "Bundestagspräsident", "Bundeskanzler"],
      "Protokollarisch steht der Bundespräsident an erster Stelle, dann folgen Bundestagspräsident und Bundeskanzler. Danach kommen "
      "weitere Ämter wie der Bundesratspräsident und der Präsident des Bundesverfassungsgerichts.")
free("Erkläre, warum es sinnvoll sein kann, dass der Bundespräsident nicht direkt vom Volk gewählt wird. Nenne auch ein Gegenargument.",
     "Weil der Bundespräsident vor allem repräsentative Aufgaben hat, braucht er keine eigene Legitimation durch das Volk. Eine "
     "Direktwahl könnte zu Konkurrenz mit dem Kanzler führen. Dagegen spricht, dass eine Direktwahl die Bürger stärker beteiligen würde.",
     ["Ein Grund für die indirekte Wahl ist genannt.", "Ein Gegenargument ist genannt.", "Die Argumente sind nachvollziehbar."],
     meinung=False)
mc("Wo tagt der Bundesrat?", ["im ehemaligen Preußischen Herrenhaus in Berlin", "im Reichstagsgebäude", "in Karlsruhe",
   "im Schloss Bellevue"], 0, "Schloss Bellevue ist der Amtssitz des Bundespräsidenten in Berlin.")
mc("Wie heißt der Amtssitz des Bundespräsidenten in Berlin?", ["Schloss Bellevue", "Kanzleramt", "Reichstagsgebäude", "Rotes Rathaus"], 0,
   "Der zweite Amtssitz ist die Villa Hammerschmidt in Bonn. Im Kanzleramt arbeitet der Bundeskanzler.")

# ------------------------------------------------------------------ Gesetzgebung
topic("gesetzgebung")
multi("Wer darf beim Bundestag einen Gesetzentwurf einbringen (Gesetzesinitiative, Art. 76 GG)?", ["die Bundesregierung",
      "der Bundesrat", "Abgeordnete aus der Mitte des Bundestages", "der Bundespräsident", "jede einzelne Bürgerin"], [0, 1, 2],
      "Bürger können über eine Petition Anregungen geben, aber selbst keinen Gesetzentwurf im Bundestag einbringen.")
short("Wie nennt man das Recht, einen Gesetzentwurf in das Parlament einzubringen?", ["Gesetzesinitiative", "Initiativrecht",
      "die Gesetzesinitiative", "das Initiativrecht", "Gesetzesinitiativrecht"],
      "Die meisten Gesetzentwürfe kommen von der Bundesregierung, weil die Ministerien über viel Fachwissen verfügen.")
mc("Von wem stammen die meisten Gesetzentwürfe, die im Bundestag beraten werden?", ["von der Bundesregierung", "vom Bundespräsidenten",
   "vom Bundesverfassungsgericht", "von den Gemeinden"], 0,
   "Die Ministerien erarbeiten Entwürfe mit ihren Fachleuten. Die Regierung wird dabei von ihrer Mehrheit im Bundestag unterstützt.")
tf("Ein Gesetzentwurf der Bundesregierung geht zuerst an den Bundesrat, der dazu Stellung nehmen kann.", True,
   "Richtig. Man nennt das den ersten Durchgang im Bundesrat. Danach geht der Entwurf an den Bundestag.")
short("Wie viele Lesungen hat ein Gesetzentwurf im Bundestag in der Regel? (Zahl)", ["3", "drei", "3 Lesungen", "drei Lesungen"],
      "In der ersten Lesung wird der Entwurf beraten und an Ausschüsse überwiesen, in der zweiten wird über Einzelheiten beraten, "
      "in der dritten wird abgestimmt.")
order("Bringe die Stationen eines Regierungsentwurfs in die richtige Reihenfolge.",
      ["Entwurf im Ministerium", "Beschluss im Bundeskabinett", "Stellungnahme des Bundesrates (erster Durchgang)",
       "Lesungen und Ausschussberatungen im Bundestag", "Beschluss im Bundestag", "Beratung im Bundesrat (zweiter Durchgang)",
       "Ausfertigung durch den Bundespräsidenten", "Verkündung im Bundesgesetzblatt"],
      "Erst wenn ein Gesetz verkündet ist, kann es in Kraft treten.")
order("Bringe die Lesungen im Bundestag in die richtige Reihenfolge.",
      ["erste Lesung: allgemeine Aussprache und Überweisung an Ausschüsse", "Beratung in den Fachausschüssen",
       "zweite Lesung: Beratung der Einzelheiten und Änderungsanträge", "dritte Lesung mit Schlussabstimmung"],
      "Die eigentliche Detailarbeit findet zwischen erster und zweiter Lesung in den Ausschüssen statt.")
mc("Was passiert in der ersten Lesung im Bundestag?", ["Der Entwurf wird allgemein beraten und an die zuständigen Ausschüsse überwiesen.",
   "Das Gesetz wird verkündet.", "Der Bundespräsident unterschreibt.", "Der Bundesrat stimmt ab."], 0,
   "Bei vielen Gesetzen wird in der ersten Lesung gar nicht lange geredet, sondern der Entwurf direkt an die Ausschüsse verwiesen.")
mc("Was ist eine Anhörung (Hearing) in einem Ausschuss?", ["Sachverständige und Verbände äußern sich zum Gesetzentwurf.",
   "Die Bürger stimmen über das Gesetz ab.", "Der Bundeskanzler wird befragt, ob er zurücktritt.", "Ein Gericht verhört Zeugen."], 0,
   "Bei Anhörungen hören die Abgeordneten Fachleute, um die Folgen eines Gesetzes besser einschätzen zu können.")
match("Ordne die Gesetzesarten zu.",
      [["Einspruchsgesetz", "Der Bundestag kann einen Einspruch des Bundesrates überstimmen."],
       ["Zustimmungsgesetz", "Ohne Zustimmung des Bundesrates kommt das Gesetz nicht zustande."]],
      "Zustimmungsgesetze sind z. B. Gesetze, die das Grundgesetz ändern oder die Verwaltung und Finanzen der Länder betreffen.")
tf("Bei einem Zustimmungsgesetz kann der Bundestag ein Nein des Bundesrates einfach überstimmen.", False,
   "Falsch. Bei Zustimmungsgesetzen hat der Bundesrat ein echtes Vetorecht. Nur bei Einspruchsgesetzen kann der Bundestag überstimmen.")
mc("Welche Gesetze sind in der Regel zustimmungspflichtig?", ["Gesetze, die die Länder besonders betreffen, z. B. ihre Finanzen oder Verwaltung",
   "alle Gesetze ohne Ausnahme", "nur Gesetze über die Bundeswehr", "nur Gesetze über das Wetter"], 0,
   "Welche Gesetze zustimmungspflichtig sind, legt das Grundgesetz in einzelnen Artikeln fest.")
short("Wie heißt das Gremium aus Mitgliedern von Bundestag und Bundesrat, das bei Streit über ein Gesetz einen Kompromiss sucht?",
      ["Vermittlungsausschuss", "der Vermittlungsausschuss"],
      "Der Vermittlungsausschuss besteht je zur Hälfte aus Mitgliedern des Bundestages und des Bundesrates (Art. 77 GG).")
mc("Wie ist der Vermittlungsausschuss zusammengesetzt?", ["je zur Hälfte aus Mitgliedern des Bundestages und des Bundesrates",
   "nur aus Ministern", "nur aus Richtern", "aus Mitgliedern des Europäischen Parlaments"], 0,
   "Die Mitglieder des Bundesrates sind dort an keine Weisungen ihrer Landesregierungen gebunden.")
mc("Wer unterzeichnet (fertigt aus) ein Bundesgesetz, bevor es verkündet wird?", ["der Bundespräsident", "der Bundesratspräsident",
   "der Präsident des Bundesverfassungsgerichts", "jeder Abgeordnete"], 0,
   "Vorher wird das Gesetz vom Bundeskanzler oder dem zuständigen Minister gegengezeichnet (Art. 82 GG).")
short("Wo werden Bundesgesetze verkündet, damit sie in Kraft treten können?", ["Bundesgesetzblatt", "im Bundesgesetzblatt", "BGBl"],
      "Seit 2023 erscheint das Bundesgesetzblatt elektronisch im Internet.")
tf("Wenn in einem Gesetz kein Datum für das Inkrafttreten steht, tritt es mit dem 14. Tag nach der Verkündung in Kraft.", True,
   "Richtig. Das regelt Art. 82 Abs. 2 GG. Meist enthält ein Gesetz aber ein eigenes Datum.")
mc("Welche Mehrheit braucht ein einfaches Gesetz bei der Schlussabstimmung im Bundestag?", ["die Mehrheit der abgegebenen Stimmen",
   "zwei Drittel aller Mitglieder", "Einstimmigkeit", "drei Viertel der Abgeordneten"], 0,
   "Für normale Gesetze reicht die einfache Mehrheit. Für Verfassungsänderungen sind zwei Drittel der Mitglieder nötig.")
match("Ordne die Gesetzgebungszuständigkeit zu.",
      [["ausschließliche Gesetzgebung des Bundes", "nur der Bund darf Gesetze erlassen, z. B. Verteidigung"],
       ["konkurrierende Gesetzgebung", "die Länder dürfen, solange der Bund keine Regelung trifft"],
       ["Gesetzgebung der Länder", "Bereiche wie Schule und Polizei"]],
      "Grundsätzlich haben die Länder das Recht der Gesetzgebung, soweit das Grundgesetz nicht dem Bund Befugnisse verleiht (Art. 70 GG).")
multi("Welche Bereiche gehören zur ausschließlichen Gesetzgebung des Bundes (Art. 73 GG)?", ["Auswärtige Angelegenheiten",
      "Verteidigung", "Währung und Geld", "Staatsangehörigkeit im Bund", "Schulwesen", "Landespolizei"], [0, 1, 2, 3],
      "Schulen und Polizei sind grundsätzlich Sache der Länder.")
mc("Wer ist für das Schulgesetz in Thüringen zuständig?", ["der Thüringer Landtag", "der Bundestag", "das Europäische Parlament",
   "der Bundespräsident"], 0, "Bildung ist Ländersache (Kulturhoheit der Länder). Deshalb gibt es 16 verschiedene Schulgesetze.")
cloze("Art. 31 GG: „Bundesrecht bricht ___.“", [["Landesrecht"]],
      "Widersprechen sich ein gültiges Bundesgesetz und ein Landesgesetz, gilt das Bundesrecht.")
mc("Was ist ein Interessenverband (Lobby)?", ["eine Organisation, die die Interessen einer Gruppe gegenüber der Politik vertritt",
   "ein Ausschuss des Bundestages", "ein Gericht", "eine Partei, die zur Wahl antritt"], 0,
   "Beispiele sind Gewerkschaften, Arbeitgeberverbände, Umwelt- oder Sozialverbände. Sie wollen Gesetze in ihrem Sinne beeinflussen.")
short("Wie nennt man die Einflussnahme von Interessengruppen auf Abgeordnete und Ministerien?", ["Lobbyismus", "Lobbying",
      "der Lobbyismus", "Lobbyarbeit"], "Der Begriff kommt von der Lobby (Vorhalle) des Parlaments, wo Interessenvertreter früher auf Abgeordnete warteten.")
tf("Für Interessenvertreter, die beim Bundestag und bei der Bundesregierung Einfluss nehmen, gibt es seit 2022 ein Lobbyregister.", True,
   "Richtig. Dort müssen sich Interessenvertreter eintragen. Das soll mehr Transparenz schaffen.")
mc("Warum werden Verbände oft vor einem Gesetz angehört?", ["weil sie Fachwissen und die Sicht der Betroffenen einbringen können",
   "weil sie das Gesetz beschließen", "weil sie den Kanzler wählen", "weil sie die Gesetze unterschreiben"], 0,
   "Problematisch wird es, wenn einzelne Interessen ein zu großes Gewicht bekommen. Transparenz ist daher wichtig.")
mc("Wie oft muss der Bundesrat über ein Gesetz des Bundestages beraten, bevor es zustande kommt?",
   ["Er muss sich nach dem Beschluss des Bundestages damit befassen (zweiter Durchgang).", "Nie.",
    "Nur wenn der Bundespräsident es verlangt.", "Nur bei Gesetzen über das Wetter."], 0,
   "Jedes Bundesgesetz geht nach dem Beschluss des Bundestages an den Bundesrat.")
order("Ordne die Schritte bei einem Einspruchsgesetz, wenn der Bundesrat nicht einverstanden ist.",
      ["Der Bundestag beschließt das Gesetz.", "Der Bundesrat ruft den Vermittlungsausschuss an.",
       "Der Vermittlungsausschuss findet keine Einigung.", "Der Bundesrat legt Einspruch ein.", "Der Bundestag weist den Einspruch zurück."],
      "Für das Zurückweisen braucht der Bundestag je nach Stärke des Einspruchs die absolute Mehrheit oder eine Zweidrittelmehrheit.")
mc("Ein Gesetzentwurf des Bundesrates geht zuerst an …", ["die Bundesregierung, die dazu Stellung nimmt", "den Bundespräsidenten",
   "das Bundesverfassungsgericht", "die Europäische Kommission"], 0,
   "Die Bundesregierung leitet den Entwurf mit ihrer Stellungnahme an den Bundestag weiter.")
tf("Ein Gesetzentwurf aus der Mitte des Bundestages braucht die Unterstützung einer Fraktion oder von fünf Prozent der Abgeordneten.", True,
   "Richtig. So ist es in der Geschäftsordnung des Bundestages geregelt.")
mc("Welches Gesetz beschließt der Bundestag jedes Jahr und legt damit Einnahmen und Ausgaben des Bundes fest?", ["das Haushaltsgesetz",
   "das Grundgesetz", "das Strafgesetzbuch", "das Jugendschutzgesetz"], 0,
   "Das Haushaltsrecht ist das „Königsrecht“ des Parlaments, weil ohne Geld keine Politik umgesetzt werden kann.")
short("Wie nennt man die Gegenzeichnung eines Gesetzes durch den Bundeskanzler oder einen Minister vor der Unterschrift des "
      "Bundespräsidenten? (Fremdwort mit K)", ["Kontrasignatur", "die Kontrasignatur", "Gegenzeichnung"],
      "Mit der Gegenzeichnung übernimmt die Regierung die politische Verantwortung.")
mc("Wann kann ein Gesetz vom Bundesverfassungsgericht für nichtig erklärt werden?", ["wenn es gegen das Grundgesetz verstößt",
   "wenn es zu lang ist", "wenn es in der Zeitung kritisiert wurde", "wenn es älter als zehn Jahre ist"], 0,
   "Das Gericht prüft ein Gesetz aber nur auf Antrag, z. B. nach einer Verfassungsbeschwerde oder einer Normenkontrollklage.")
mc("Wer in den Ministerien erarbeitet einen ersten Gesetzentwurf (Referentenentwurf)?", ["Fachleute und Beamte im zuständigen Ministerium",
   "der Bundespräsident", "Schülerinnen und Schüler", "Richter des Bundesverfassungsgerichts"], 0,
   "Der Referentenentwurf wird oft mit anderen Ministerien, Ländern und Verbänden abgestimmt, bevor das Kabinett beschließt.")
mc("Was bedeutet „Verordnung“ im deutschen Recht?", ["eine Rechtsvorschrift, die eine Regierung oder ein Ministerium aufgrund eines "
   "Gesetzes erlässt", "ein Urteil des Bundesverfassungsgerichts", "ein Wahlplakat", "ein Brief des Bundespräsidenten"], 0,
   "Ein Gesetz muss Inhalt, Zweck und Ausmaß der Ermächtigung bestimmen (Art. 80 GG). So regelt z. B. die Straßenverkehrs-Ordnung Details.")
tf("Ein Gesetz gilt erst, wenn es verkündet worden ist.", True,
   "Richtig. Bürger müssen die Möglichkeit haben, Gesetze zu kennen. Deshalb werden sie amtlich veröffentlicht.")
mc("Welcher Schritt gehört NICHT zum Gesetzgebungsverfahren des Bundes?", ["Abstimmung aller Bürger über das Gesetz",
   "Beschluss im Bundestag", "Beteiligung des Bundesrates", "Ausfertigung durch den Bundespräsidenten"], 0,
   "Volksabstimmungen über Bundesgesetze sieht das Grundgesetz nicht vor.")
mc("Warum dauert die Gesetzgebung oft lange?", ["weil viele Beteiligte beraten, Experten angehört und Kompromisse gefunden werden müssen",
   "weil der Bundestag nur einmal im Jahr tagt", "weil Gesetze mit der Hand abgeschrieben werden", "weil jedes Gesetz verboten ist"], 0,
   "Sorgfältige Beratung soll Fehler vermeiden und verschiedene Interessen berücksichtigen.")
cloze("Bei einem ___gesetz kann der Bundestag einen Einspruch des Bundesrates überstimmen.", [["Einspruchs"]],
      "Bei Einspruchsgesetzen hat der Bundesrat nur ein aufschiebendes Veto.")
cloze("Bei einem ___gesetz muss der Bundesrat zustimmen, sonst scheitert es.", [["Zustimmungs"]],
      "Bei Zustimmungsgesetzen hat der Bundesrat ein absolutes Veto.")
mc("Welche Mehrheit braucht ein Gesetz, das das Grundgesetz ändert, im Bundesrat?", ["zwei Drittel der Stimmen",
   "die einfache Mehrheit", "keine, der Bundesrat wird nicht gefragt", "Einstimmigkeit"], 0,
   "Grundgesetzänderungen brauchen zwei Drittel der Mitglieder des Bundestages und zwei Drittel der Stimmen des Bundesrates.")
mc("Was ist ein Beispiel für ein Gesetz, das alle Jugendlichen direkt betrifft und vom Bund beschlossen wurde?",
   ["das Jugendschutzgesetz", "das Thüringer Schulgesetz", "die Hausordnung der Schule", "die Satzung eines Sportvereins"], 0,
   "Das Thüringer Schulgesetz ist ein Landesgesetz. Hausordnungen und Satzungen sind keine Gesetze.")
match("Ordne die Akteure ihrer Rolle im Gesetzgebungsverfahren zu.",
      [["Bundesregierung", "bringt die meisten Entwürfe ein"], ["Bundestag", "beschließt das Gesetz"],
       ["Bundesrat", "wirkt für die Länder mit"], ["Bundespräsident", "fertigt das Gesetz aus"],
       ["Vermittlungsausschuss", "sucht Kompromisse bei Streit"]],
      "Viele Verfassungsorgane wirken bei einem Bundesgesetz zusammen.")
mc("Wie können Bürgerinnen und Bürger auf ein geplantes Gesetz Einfluss nehmen?", ["z. B. durch Petitionen, Kontakt zu Abgeordneten, "
   "Demonstrationen oder Mitarbeit in Verbänden", "durch Unterschrift im Bundesgesetzblatt", "durch Teilnahme an der dritten Lesung "
   "als Abstimmende", "gar nicht"], 0,
   "Bürger stimmen im Bundestag nicht selbst ab, können aber auf vielen Wegen ihre Meinung einbringen.")
tf("Öffentliche Petitionen an den Bundestag kann man online mitzeichnen.", True,
   "Richtig. Erreicht eine öffentliche Petition genug Unterstützer, wird sie in der Regel im Petitionsausschuss öffentlich beraten.")
free("Beschreibe den Weg eines Gesetzes in eigenen Worten an einem selbst gewählten Beispiel (z. B. ein Gesetz zum Handyverbot an Schulen "
     "oder zu Tempolimits). Achte darauf, ob Bund oder Land zuständig wäre.",
     "Ein Tempolimit auf Autobahnen wäre Sache des Bundes. Das Verkehrsministerium schreibt einen Entwurf, das Kabinett beschließt ihn, "
     "der Bundesrat nimmt Stellung, der Bundestag berät in drei Lesungen und beschließt, der Bundesrat berät erneut, der Bundespräsident "
     "unterschreibt und das Gesetz wird verkündet. Ein Handyverbot an Schulen wäre dagegen Ländersache.",
     ["Die Zuständigkeit (Bund oder Land) ist richtig eingeschätzt.", "Die wichtigsten Stationen sind in sinnvoller Reihenfolge genannt."],
     meinung=False)
free("Sollte der Einfluss von Interessenverbänden (Lobbyismus) auf die Gesetzgebung stärker begrenzt werden? Begründe deine Meinung.",
     "Ich finde, Verbände sollten angehört werden, weil sie Fachwissen haben. Es muss aber offen sichtbar sein, wer mit wem gesprochen "
     "hat, damit kein Verband heimlich zu viel Einfluss bekommt.",
     ["Eine Position ist erkennbar.", "Sie wird begründet.", "Eine Gegenseite wird bedacht."])
tf("Der Bundesrat kann bei Einspruchsgesetzen das Inkrafttreten verzögern, aber nicht endgültig verhindern, wenn der Bundestag "
   "die nötige Mehrheit hat.", True, "Richtig. Deshalb spricht man von einem aufschiebenden (suspensiven) Veto.")
mc("Was regelt das Strafgesetzbuch (StGB)?", ["welche Handlungen Straftaten sind und welche Strafen drohen", "die Verträge zwischen Bürgern",
   "die Wahl des Bundespräsidenten", "die Lehrpläne der Schulen"], 0,
   "Strafrecht ist Bundesrecht im Rahmen der konkurrierenden Gesetzgebung (Art. 74 GG).")

# ------------------------------------------------------------------ Föderalismus und Thüringer Landtag
topic("foederalismus")
short("Aus wie vielen Ländern besteht die Bundesrepublik Deutschland? (Zahl)", ["16", "sechzehn", "16 Länder"],
      "Seit der Wiedervereinigung 1990 gibt es 16 Länder, darunter Thüringen.")
mc("Was bedeutet Föderalismus?", ["Der Staat ist in einen Gesamtstaat (Bund) und Gliedstaaten (Länder) mit eigenen Zuständigkeiten aufgeteilt.",
   "Alle Macht liegt bei der Hauptstadt.", "Es gibt keine Regierung.", "Die Länder sind unabhängige Staaten ohne Bund."], 0,
   "Das Wort kommt vom lateinischen „foedus“ (Bündnis). Bund und Länder haben jeweils eigene Staatsgewalt.")
multi("Welche drei Länder sind Stadtstaaten?", ["Berlin", "Hamburg", "Bremen", "München", "Erfurt"], [0, 1, 2],
      "München und Erfurt sind Landeshauptstädte von Flächenländern (Bayern und Thüringen).")
short("Wie heißt die Landeshauptstadt von Thüringen?", ["Erfurt"], "In Erfurt haben der Thüringer Landtag und die Staatskanzlei ihren Sitz.")
short("Wie heißt das Parlament des Freistaats Thüringen?", ["Thüringer Landtag", "Landtag", "der Thüringer Landtag", "der Landtag"],
      "Der Thüringer Landtag sitzt in Erfurt. Er beschließt die Landesgesetze und wählt den Ministerpräsidenten.")
mc("Wer wählt den Thüringer Ministerpräsidenten?", ["der Thüringer Landtag", "die Bürger direkt", "der Bundestag", "der Bundespräsident"], 0,
   "Wie auf Bundesebene wählen die Bürger das Parlament, und dieses wählt den Regierungschef.")
short("Wie heißt der Regierungschef eines Flächenlandes wie Thüringen? (Amt)", ["Ministerpräsident", "Ministerpräsidentin",
      "der Ministerpräsident", "die Ministerpräsidentin"],
      "In den Stadtstaaten heißt das Amt anders, z. B. Regierender Bürgermeister in Berlin oder Erster Bürgermeister in Hamburg.")
short("Für wie viele Jahre wird der Thüringer Landtag gewählt? (Zahl)", ["5", "fünf", "5 Jahre", "fünf Jahre"],
      "Die Wahlperiode des Thüringer Landtags beträgt fünf Jahre, die des Bundestages vier Jahre.")
mc("Wie bezeichnet sich Thüringen in seinem offiziellen Namen?", ["Freistaat Thüringen", "Königreich Thüringen", "Bundesland Nord",
   "Stadtstaat Thüringen"], 0,
   "„Freistaat“ ist ein anderes Wort für Republik. Auch Bayern und Sachsen nennen sich Freistaat. Rechtlich sind sie Länder wie alle anderen.")
mc("Wo wurde die Verfassung des Freistaats Thüringen 1993 in einer Festsitzung des Landtags beschlossen?", ["auf der Wartburg",
   "im Reichstagsgebäude", "in Karlsruhe", "in Brüssel"], 0,
   "Die Thüringer Verfassung wurde am 25. Oktober 1993 auf der Wartburg bei Eisenach beschlossen und 1994 per Volksentscheid bestätigt.")
mc("Wo hat der Thüringer Verfassungsgerichtshof seinen Sitz?", ["in Weimar", "in Erfurt", "in Jena", "in Gera"], 0,
   "Der Verfassungsgerichtshof prüft, ob Landesgesetze und das Handeln der Landesorgane mit der Thüringer Verfassung vereinbar sind.")
tf("Das Land Thüringen wurde in der DDR 1952 aufgelöst und in Bezirke aufgeteilt.", True,
   "Richtig. Es entstanden die Bezirke Erfurt, Gera und Suhl. 1990 wurde das Land Thüringen wiedergegründet.")
mc("Wann wurde Thüringen als Land wiedergegründet?", ["1990", "1945", "1952", "2000"], 0,
   "Mit der Wiedervereinigung entstanden die ostdeutschen Länder neu. Thüringen gehört seit dem 3. Oktober 1990 zur Bundesrepublik.")
multi("Welche Länder grenzen an Thüringen?", ["Bayern", "Hessen", "Niedersachsen", "Sachsen-Anhalt", "Sachsen", "Brandenburg",
      "Baden-Württemberg"], [0, 1, 2, 3, 4], "Thüringen liegt in der Mitte Deutschlands und hat fünf Nachbarländer.")
multi("Welche Aufgaben hat der Thüringer Landtag?", ["Landesgesetze beschließen", "den Ministerpräsidenten wählen",
      "die Landesregierung kontrollieren", "den Landeshaushalt beschließen", "den Bundeskanzler wählen"], [0, 1, 2, 3],
      "Den Bundeskanzler wählt der Bundestag.")
match("Ordne die Zuständigkeit zu: Ist eher der Bund oder das Land zuständig?",
      [["Bundeswehr", "Bund"], ["Schulen und Lehrpläne", "Land"]],
      "Verteidigung ist ausschließlich Bundessache, Bildung gehört zur Kulturhoheit der Länder.")
multi("Für welche Bereiche sind vor allem die Länder zuständig?", ["Schule und Bildung", "Polizei", "Kultur", "Kommunalrecht",
      "Außenpolitik", "Währung"], [0, 1, 2, 3],
      "Außenpolitik und Währung sind Sache des Bundes (Währung heute zusätzlich der Europäischen Union).")
mc("Was bedeutet „Kulturhoheit der Länder“?", ["Die Länder sind vor allem für Bildung, Schule und Kultur zuständig.",
   "Nur die Länder dürfen Theater besuchen.", "Der Bund bestimmt alle Lehrpläne.", "Kultur ist in Deutschland verboten."], 0,
   "Deshalb unterscheiden sich Schulsysteme und Ferien zwischen den Ländern.")
short("Wie heißt das Gremium, in dem sich die Bildungsminister der Länder abstimmen? (Abkürzung oder Name)",
      ["KMK", "Kultusministerkonferenz", "die Kultusministerkonferenz", "Bildungsministerkonferenz"],
      "Die Kultusministerkonferenz sorgt z. B. für gemeinsame Bildungsstandards und die gegenseitige Anerkennung des Abiturs.")
multi("Welche Vorteile werden dem Föderalismus zugeschrieben?", ["zusätzliche Gewaltenteilung", "Nähe der Politik zu regionalen Problemen",
      "Wettbewerb um gute Lösungen", "einheitliche Regeln in ganz Deutschland für alles", "keine Abstimmung zwischen Bund und Ländern nötig"],
      [0, 1, 2], "Kritiker bemängeln dagegen z. B. unterschiedliche Regeln beim Umzug in ein anderes Land und langsame Entscheidungen.")
mc("Welcher Nachteil wird dem Föderalismus häufig vorgeworfen?", ["Unterschiedliche Regeln in den Ländern, z. B. beim Schulwechsel",
   "Es gibt zu wenig Gewaltenteilung.", "Die Bürger haben keine Wahl.", "Es gibt nur eine Regierung."], 0,
   "Ein Schüler, der von Thüringen in ein anderes Land zieht, findet dort oft andere Lehrpläne und Schulformen vor.")
mc("Welcher Artikel des Grundgesetzes garantiert den Gemeinden das Recht, ihre örtlichen Angelegenheiten selbst zu regeln?",
   ["Art. 28 Abs. 2", "Art. 1", "Art. 102", "Art. 116"], 0,
   "Das nennt man kommunale Selbstverwaltung. Gemeinden regeln z. B. Kindergärten, Ortsstraßen oder Bebauungspläne.")
short("Wie nennt man das Recht der Gemeinden, ihre eigenen Angelegenheiten in eigener Verantwortung zu regeln?",
      ["kommunale Selbstverwaltung", "Selbstverwaltung", "Selbstverwaltungsrecht"],
      "Die Kommunen sind die unterste Ebene des Staatsaufbaus und den Bürgern am nächsten.")
match("Ordne die Ebenen ihren Parlamenten oder Vertretungen zu.",
      [["Bund", "Bundestag"], ["Land Thüringen", "Landtag"], ["Landkreis", "Kreistag"], ["Gemeinde", "Gemeinderat"]],
      "Auf jeder Ebene gibt es gewählte Vertretungen.")
match("Ordne die Ebenen ihren Spitzenämtern zu.",
      [["Bund", "Bundeskanzler"], ["Land Thüringen", "Ministerpräsident"], ["Landkreis", "Landrat"], ["Gemeinde", "Bürgermeister"]],
      "In Thüringen werden Bürgermeister und Landräte direkt von den Bürgern gewählt.")
tf("In Thüringen werden Bürgermeister und Landräte direkt von den Bürgerinnen und Bürgern gewählt.", True,
   "Richtig. Anders als der Ministerpräsident, der vom Landtag gewählt wird.")
mc("Was ist ein Bürgerentscheid?", ["eine Abstimmung der Bürger einer Gemeinde über eine Sachfrage", "die Wahl des Bundestages",
   "ein Gerichtsurteil", "ein Beschluss des Bundesrates"], 0,
   "Ein Bürgerentscheid kann durch ein Bürgerbegehren mit genügend Unterschriften ausgelöst werden.")
order("Bringe die Schritte der Volksgesetzgebung in Thüringen in die richtige Reihenfolge.",
      ["Bürgerantrag", "Volksbegehren", "Volksentscheid"],
      "Zuerst müssen genug Unterschriften für einen Antrag gesammelt werden. Hat ein Volksbegehren Erfolg und übernimmt der Landtag "
      "das Anliegen nicht, kommt es zum Volksentscheid.")
tf("In Thüringen können die Bürger über ein Volksbegehren und einen Volksentscheid selbst Landesgesetze beschließen.", True,
   "Richtig. Die Thüringer Verfassung sieht diese Form der direkten Demokratie vor.")
multi("Was gehört zu den Aufgaben einer Gemeinde?", ["Kindergärten", "Ortsstraßen", "Friedhöfe", "Feuerwehr",
      "Außenpolitik", "Bundeswehr"], [0, 1, 2, 3], "Außenpolitik und Bundeswehr sind Bundesangelegenheiten.")
mc("Was ist eine kreisfreie Stadt?", ["eine Stadt, die keinem Landkreis angehört und dessen Aufgaben selbst erfüllt",
   "eine Stadt ohne Bürgermeister", "eine Stadt, in der keine Wahlen stattfinden", "eine Stadt im Ausland"], 0,
   "In Thüringen sind z. B. Erfurt, Jena und Weimar kreisfreie Städte. An ihrer Spitze steht ein Oberbürgermeister.")
mc("Wie heißt der Regierungssitz bzw. die Behörde des Thüringer Ministerpräsidenten?", ["Thüringer Staatskanzlei",
   "Bundeskanzleramt", "Schloss Bellevue", "Rotes Rathaus"], 0, "Die Staatskanzlei in Erfurt unterstützt den Ministerpräsidenten.")
tf("Die Landesregierung Thüringens besteht aus dem Ministerpräsidenten und den Landesministern.", True,
   "Richtig. Die Minister leiten Fachministerien, z. B. für Bildung oder Inneres.")
mc("Über welches Verfassungsorgan wirken die Länder an der Gesetzgebung des Bundes mit?", ["Bundesrat", "Bundesversammlung",
   "Bundesverfassungsgericht", "Europäisches Parlament"], 0,
   "Im Bundesrat vertreten die Landesregierungen die Interessen ihrer Länder.")
mc("Was bedeutet das Subsidiaritätsprinzip im Staatsaufbau?", ["Aufgaben sollen möglichst von der kleinsten, bürgernächsten Ebene erledigt werden.",
   "Der Bund regelt alles selbst.", "Die Gemeinden müssen dem Bund Steuern zahlen.", "Nur die EU darf Gesetze machen."], 0,
   "Erst wenn die kleinere Einheit eine Aufgabe nicht gut erfüllen kann, soll die größere Ebene helfen oder übernehmen.")
mc("Was ist mit „Finanzausgleich“ zwischen Bund und Ländern gemeint?", ["Steuereinnahmen werden so verteilt, dass auch finanzschwächere "
   "Länder ihre Aufgaben erfüllen können.", "Jedes Land behält alles Geld selbst.", "Die Länder zahlen Geld an die EU-Kommission.",
   "Bürger bekommen Geld zurück."], 0,
   "Das Grundgesetz will gleichwertige Lebensverhältnisse im ganzen Bundesgebiet.")
tf("Die Länder sind eigenständige Staaten mit eigener Verfassung, eigenem Parlament und eigener Regierung.", True,
   "Richtig. Sie haben aber keine eigene Außen- und Verteidigungspolitik und müssen das Grundgesetz beachten.")
cloze("Thüringen hat eine eigene ___, die 1993 beschlossen wurde.", [["Verfassung", "Landesverfassung"]],
      "Jedes Land hat eine eigene Verfassung. Sie muss mit den Grundsätzen des Grundgesetzes übereinstimmen (Art. 28 Abs. 1 GG).")
mc("Wer kontrolliert die Thüringer Landesregierung im Landtag vor allem?", ["die Oppositionsfraktionen", "der Bundespräsident",
   "das Europäische Parlament", "die Bundesregierung"], 0, "Wie im Bundestag haben Abgeordnete Frage- und Kontrollrechte.")
mc("Welche Wahl findet in Thüringen alle fünf Jahre statt und bestimmt die Zusammensetzung der Gemeinderäte?", ["die Kommunalwahl",
   "die Bundestagswahl", "die Wahl zum Bundespräsidenten", "die Europawahl"], 0,
   "Bei Kommunalwahlen werden u. a. Gemeinderäte, Stadträte und Kreistage gewählt.")
tf("Die Landtagswahl in Thüringen kennt wie die Bundestagswahl zwei Stimmen: eine für einen Wahlkreiskandidaten und eine für eine Landesliste.", True,
   "Richtig. Auch hier gilt eine Fünf-Prozent-Hürde für den Einzug der Parteien.")
mc("Welcher Begriff bezeichnet die Zusammenarbeit von Bund und Ländern, z. B. in gemeinsamen Konferenzen?", ["kooperativer Föderalismus",
   "Zentralismus", "Absolutismus", "Monarchie"], 0,
   "Bund und Länder arbeiten bei vielen Aufgaben eng zusammen, etwa bei der Ministerpräsidentenkonferenz mit dem Bundeskanzler.")
mc("Welcher Begriff ist das Gegenteil von Föderalismus?", ["Zentralismus", "Pluralismus", "Liberalismus", "Parlamentarismus"], 0,
   "In einem Zentralstaat wie Frankreich werden viele Entscheidungen in der Hauptstadt getroffen.")
mc("Warum ist der Föderalismus durch die Ewigkeitsklausel geschützt?", ["Nach der NS-Zeit sollte Macht nie wieder in einer Zentrale gebündelt werden.",
   "Weil die Länder älter als der Bund sind.", "Weil die EU es verlangt.", "Weil es dafür keinen Grund gibt."], 0,
   "Die Nationalsozialisten hatten die Länder gleichgeschaltet. Die Gliederung des Bundes in Länder darf deshalb nicht abgeschafft werden.")
free("Stell dir vor, die Schulferien sollen in ganz Deutschland zur gleichen Zeit beginnen. Nenne ein Argument dafür und eines dagegen und bilde dir ein Urteil.",
     "Dafür spricht, dass Familien in verschiedenen Ländern leichter gemeinsam Urlaub machen könnten. Dagegen spricht, dass dann alle "
     "gleichzeitig auf den Autobahnen und in den Urlaubsorten wären. Ich finde die gestaffelten Ferien sinnvoll.",
     ["Ein Pro-Argument ist genannt.", "Ein Kontra-Argument ist genannt.", "Ein begründetes Urteil ist erkennbar."])
free("Nenne ein Problem in deinem Wohnort, das die Gemeinde lösen könnte, und beschreibe, wie du als Jugendliche oder Jugendlicher "
     "darauf Einfluss nehmen könntest.",
     "In unserem Ort fehlt ein sicherer Radweg zur Schule. Ich könnte mit anderen Unterschriften sammeln, einen Brief an den Bürgermeister "
     "schreiben oder in der Einwohnerfragestunde des Gemeinderates das Anliegen vortragen.",
     ["Ein örtliches Problem ist genannt.", "Mindestens ein realistischer Weg der Einflussnahme ist beschrieben."], meinung=False)
tf("Der Bundestag darf Gesetze über alle Bereiche beschließen, auch über Lehrpläne der Thüringer Gymnasien.", False,
   "Falsch. Der Bund darf nur in den Bereichen Gesetze machen, die ihm das Grundgesetz zuweist. Schulen sind Ländersache.")
mc("In welcher Thüringer Stadt tagt der Landtag?", ["Erfurt", "Weimar", "Jena", "Gotha"], 0,
   "Der Thüringer Landtag hat seinen Sitz in Erfurt. In Weimar sitzt der Verfassungsgerichtshof.")
mc("Was bedeutet „Kommunalaufsicht“?", ["Das Land achtet darauf, dass Gemeinden die Gesetze einhalten.",
   "Die Gemeinden kontrollieren den Bundestag.", "Die Polizei überwacht die Bürger.", "Die EU ernennt Bürgermeister."], 0,
   "Die Gemeinden handeln selbstständig, aber im Rahmen der Gesetze. Das Land prüft die Rechtmäßigkeit.")

# ------------------------------------------------------------------ Parteien
topic("parteien")
cloze("Art. 21 Abs. 1 GG: „Die Parteien wirken bei der politischen ___ des Volkes mit.“", [["Willensbildung"]],
      "Parteien bündeln Meinungen und Interessen und bringen sie in Parlamente und Regierungen ein.")
mc("Was ist eine politische Partei?", ["eine dauerhafte Vereinigung von Bürgern, die politischen Einfluss nehmen und sich an Wahlen beteiligen will",
   "ein einmaliges Fest", "eine Behörde des Staates", "ein Gericht"], 0,
   "Was eine Partei ist, regelt das Parteiengesetz. Entscheidend ist u. a. die Teilnahme an Wahlen.")
multi("Welche Aufgaben (Funktionen) haben Parteien in der Demokratie?", ["Interessen bündeln und vertreten", "Kandidaten für Wahlen aufstellen",
      "politische Programme entwickeln", "Bürger politisch beteiligen und bilden", "Urteile sprechen"], [0, 1, 2, 3],
      "Urteile sprechen Gerichte. Parteien sind ein Bindeglied zwischen Bürgern und Staat.")
mc("Warum werden Parteien oft als Bindeglied zwischen Bürgern und Staat bezeichnet?",
   ["weil sie Wünsche aus der Bevölkerung aufnehmen und in Parlament und Regierung einbringen", "weil sie die Polizei leiten",
    "weil sie die Steuern einziehen", "weil sie die Gerichte führen"], 0,
   "Über Parteien gelangen Ideen und Personen aus der Gesellschaft in die staatlichen Institutionen.")
tf("Die innere Ordnung einer Partei muss nach dem Grundgesetz demokratischen Grundsätzen entsprechen.", True,
   "Richtig. Parteien müssen z. B. ihre Vorstände wählen und Mitgliedern Mitsprache geben (Art. 21 Abs. 1 GG).")
tf("Parteien müssen öffentlich Rechenschaft über die Herkunft und Verwendung ihrer Mittel und über ihr Vermögen geben.", True,
   "Richtig. Das soll verhindern, dass Parteien heimlich von Geldgebern abhängig werden.")
multi("Woher bekommen Parteien Geld?", ["Mitgliedsbeiträge", "Spenden", "staatliche Teilfinanzierung", "Mandatsträgerbeiträge",
      "Geldstrafen von Bürgern"], [0, 1, 2, 3],
      "Die staatliche Teilfinanzierung richtet sich u. a. nach Wahlergebnissen und den selbst eingeworbenen Mitteln.")
mc("Wer darf eine Partei in Deutschland verbieten?", ["nur das Bundesverfassungsgericht", "die Bundesregierung allein",
   "der Bundespräsident", "jede Landesregierung"], 0,
   "Das Parteienprivileg schützt Parteien vor einem Verbot durch die Regierung. Anträge können Bundestag, Bundesrat oder Bundesregierung stellen.")
short("Wie nennt man den besonderen Schutz der Parteien, nach dem nur das Bundesverfassungsgericht sie verbieten kann?",
      ["Parteienprivileg", "das Parteienprivileg"], "Vereine können vom Innenministerium verboten werden, Parteien nur vom Bundesverfassungsgericht.")
mc("Wann kann eine Partei nach Art. 21 GG verboten werden?", ["wenn sie darauf ausgeht, die freiheitliche demokratische Grundordnung "
   "zu beeinträchtigen oder zu beseitigen", "wenn sie bei einer Wahl wenig Stimmen bekommt", "wenn sie die Regierung kritisiert",
   "wenn sie neu gegründet wurde"], 0,
   "Kritik an der Regierung ist kein Verbotsgrund. Es muss um die Bekämpfung der demokratischen Grundordnung gehen.")
mc("Welche beiden Parteien wurden in der Bundesrepublik bisher durch das Bundesverfassungsgericht verboten?",
   ["die Sozialistische Reichspartei (1952) und die KPD (1956)", "keine einzige", "zehn Parteien", "alle kleinen Parteien"], 0,
   "Seitdem gab es weitere Verbotsverfahren, die aber nicht zu einem Verbot führten.")
tf("Seit einer Grundgesetzänderung 2017 kann das Bundesverfassungsgericht verfassungsfeindliche Parteien auch von der staatlichen "
   "Finanzierung ausschließen, ohne sie zu verbieten.", True,
   "Richtig. Diese Möglichkeit steht in Art. 21 Abs. 3 GG.")
mc("Was ist ein Parteiprogramm?", ["ein Text, in dem eine Partei ihre grundlegenden Ziele und Werte darlegt", "eine Liste der Mitglieder",
   "ein Fernsehprogramm", "die Tagesordnung des Bundestages"], 0,
   "Grundsatzprogramme gelten lange. Wahlprogramme beziehen sich auf die nächste Wahlperiode.")
match("Ordne die Programmarten zu.", [["Grundsatzprogramm", "langfristige Werte und Ziele einer Partei"],
       ["Wahlprogramm", "konkrete Vorhaben für die nächste Wahlperiode"]],
      "Beide Programme werden von Parteitagen beschlossen.")
short("Wie heißt die Versammlung von Delegierten einer Partei, die Programme beschließt und Vorstände wählt?", ["Parteitag", "der Parteitag",
      "Bundesparteitag"], "Der Parteitag ist das höchste Organ einer Partei.")
mc("Welche politische Grundrichtung legt besonderen Wert auf Freiheit des Einzelnen und Marktwirtschaft?", ["Liberalismus",
   "Sozialismus", "Konservatismus", "Anarchismus"], 0,
   "Der Liberalismus entstand im 18./19. Jahrhundert und betont die Rechte des Einzelnen gegenüber dem Staat.")
mc("Welche politische Grundrichtung betont vor allem das Bewahren von Traditionen und bewährten Ordnungen?", ["Konservatismus",
   "Liberalismus", "Sozialismus", "Ökologismus"], 0, "Konservativ kommt vom lateinischen „conservare“ (bewahren).")
mc("Welche politische Grundrichtung betont vor allem soziale Gleichheit und Solidarität?", ["Sozialismus bzw. Sozialdemokratie",
   "Konservatismus", "Liberalismus", "Monarchismus"], 0,
   "Diese Strömung entstand im 19. Jahrhundert mit der Arbeiterbewegung.")
mc("Welche politische Strömung stellt den Schutz der natürlichen Lebensgrundlagen in den Mittelpunkt?", ["die ökologische Strömung",
   "der Absolutismus", "der Feudalismus", "der Merkantilismus"], 0,
   "Ökologische Bewegungen wurden in Deutschland seit den 1970er-Jahren stärker.")
match("Ordne den Grundrichtungen ihren zentralen Wert zu.",
      [["Liberalismus", "Freiheit"], ["Konservatismus", "Bewahrung"], ["Sozialismus", "Gleichheit"], ["Ökologie", "Nachhaltigkeit"]],
      "Viele Parteien verbinden Elemente aus mehreren Grundrichtungen.")
mc("Woher kommen die Begriffe „links“ und „rechts“ in der Politik?",
   ["aus der Sitzordnung der französischen Nationalversammlung nach 1789", "aus dem Straßenverkehr", "aus dem Fußball",
    "aus der Bibel"], 0,
   "Damals saßen die Anhänger von Veränderungen links, die Anhänger der alten Ordnung rechts vom Präsidenten.")
tf("Das Links-Rechts-Schema ist eine starke Vereinfachung und kann nicht alle politischen Positionen genau abbilden.", True,
   "Richtig. Manche Positionen passen in kein Schema, z. B. bei Fragen zu Umwelt oder Digitalisierung.")
mc("Was ist eine Volkspartei?", ["eine Partei, die Wähler aus vielen gesellschaftlichen Gruppen ansprechen will",
   "eine Partei, die nur von einer Berufsgruppe gewählt wird", "eine verbotene Partei", "eine Partei ohne Mitglieder"], 0,
   "Klientelparteien sprechen dagegen vor allem bestimmte Gruppen an.")
mc("Ab welchem Alter kann man in Deutschland meist Mitglied einer Partei werden?", ["je nach Satzung der Partei, oft schon mit 14 oder 16 Jahren",
   "erst mit 40 Jahren", "nur mit Abitur", "nur nach einer Prüfung"], 0,
   "Das Mindestalter legen die Parteien selbst in ihren Satzungen fest. Viele Parteien haben eigene Jugendorganisationen.")
short("Wie nennt man Organisationen junger Mitglieder, die zu einer Partei gehören?", ["Jugendorganisation", "Jugendorganisationen",
      "Parteijugend", "Jugendverband"], "Jugendorganisationen bieten jungen Menschen einen Einstieg in die Parteiarbeit.")
mc("Wie viele Parteien braucht eine Demokratie mindestens, damit es echte Wahlen gibt?", ["mindestens zwei konkurrierende Parteien oder Kandidaten",
   "genau eine", "keine", "genau zehn"], 0,
   "Ohne Auswahl gibt es keine echte Wahl. Einparteiensysteme sind typisch für Diktaturen.")
mc("Was bezeichnet man als Mehrparteiensystem?", ["ein System, in dem mehrere Parteien realistische Chancen auf Parlamentssitze haben",
   "ein System mit nur einer Partei", "ein System ohne Parlament", "ein System, in dem Parteien verboten sind"], 0,
   "Deutschland hat ein Mehrparteiensystem. Deshalb sind Koalitionen üblich.")
tf("Parteien in Deutschland dürfen anonyme Großspenden in beliebiger Höhe annehmen.", False,
   "Falsch. Spenden über einer bestimmten Höhe müssen mit Namen des Spenders veröffentlicht werden, anonyme Spenden sind nur bis zu "
   "einer niedrigen Grenze erlaubt.")
mc("Welche Behörde beobachtet in Deutschland Bestrebungen gegen die freiheitliche demokratische Grundordnung?", ["der Verfassungsschutz",
   "das Bundeskartellamt", "die Bundesagentur für Arbeit", "das Umweltbundesamt"], 0,
   "Es gibt ein Bundesamt und Landesbehörden für Verfassungsschutz. Sie sammeln Informationen; Verbote sprechen sie nicht aus.")
mc("Wer stellt die Kandidaten einer Partei für die Landesliste auf?", ["Versammlungen der Parteimitglieder oder Delegierten in geheimer Wahl",
   "der Bundespräsident", "die Bundeswahlleiterin allein", "ein Losverfahren"], 0,
   "Die Aufstellung muss demokratisch erfolgen. Das wird von den Wahlbehörden geprüft.")
mc("Was ist eine Koalitionsaussage?", ["die Erklärung einer Partei vor der Wahl, mit wem sie regieren möchte oder nicht",
   "ein Gerichtsurteil", "eine Rede des Bundespräsidenten", "ein Wahlergebnis"], 0,
   "Koalitionsaussagen helfen Wählern einzuschätzen, welche Regierung nach der Wahl möglich ist.")
mc("Was versteht man unter Mitgliederschwund der Parteien?", ["Viele Parteien haben heute weniger Mitglieder als früher.",
   "Parteien dürfen keine Mitglieder mehr aufnehmen.", "Mitglieder verschwinden spurlos.", "Parteien wachsen ständig."], 0,
   "Viele Menschen engagieren sich heute lieber in Initiativen oder einzelnen Projekten als dauerhaft in einer Partei.")
multi("Welche Formen der politischen Beteiligung gibt es außerhalb von Parteien?", ["Bürgerinitiativen", "Vereine und Verbände",
      "Demonstrationen", "Petitionen", "Abgabe der Erststimme im Namen eines Freundes"], [0, 1, 2, 3],
      "Man darf nur selbst wählen. Es gibt aber viele andere legale Wege der Beteiligung.")
mc("Was ist der Unterschied zwischen einer Partei und einem Interessenverband?", ["Eine Partei will über Wahlen Regierungsverantwortung "
   "übernehmen, ein Verband nimmt nur Einfluss, ohne selbst zu kandidieren.", "Es gibt keinen Unterschied.",
   "Verbände kandidieren bei Wahlen, Parteien nicht.", "Parteien sind immer kleiner als Verbände."], 0,
   "Gewerkschaften oder Umweltverbände stellen keine eigenen Kandidaten zur Wahl auf.")
mc("Was ist ein Wechselwähler?", ["jemand, der bei verschiedenen Wahlen unterschiedliche Parteien wählt", "jemand, der zweimal wählt",
   "ein Wahlhelfer", "jemand, der gar nicht wählt"], 0,
   "Die Zahl der Stammwähler, die immer dieselbe Partei wählen, ist in den letzten Jahrzehnten gesunken.")
mc("Welche Methode eignet sich, um die Position einer Partei zu einem Thema neutral zu ermitteln?",
   ["das Wahl- oder Parteiprogramm im Original lesen", "nur Gerüchte in Chats glauben", "nur Kommentare von Gegnern lesen",
    "die Farbe des Plakats betrachten"], 0,
   "Originalquellen sind die verlässlichste Grundlage. Danach kann man Positionen vergleichen und bewerten.")
tf("Lehrkräfte dürfen im Unterricht für eine bestimmte Partei werben.", False,
   "Falsch. Nach dem Überwältigungsverbot des Beutelsbacher Konsenses und dem Neutralitätsgebot dürfen Lehrkräfte Schüler nicht "
   "parteipolitisch beeinflussen.")
mc("Was ist ein Mandat?", ["der Auftrag bzw. Sitz eines gewählten Abgeordneten im Parlament", "ein Parteibuch", "ein Wahlplakat",
   "ein Gesetz"], 0, "Abgeordnete üben ein freies Mandat aus und sind nur ihrem Gewissen unterworfen.")
tf("Ein Abgeordneter, der seine Partei verlässt, verliert automatisch sein Bundestagsmandat.", False,
   "Falsch. Wegen des freien Mandats behält er seinen Sitz. Er kann fraktionslos werden oder in eine andere Fraktion wechseln.")
mc("Welche Aufgabe hat ein Parteivorstand?", ["Er leitet die Partei zwischen den Parteitagen.", "Er spricht Urteile.",
   "Er wählt den Bundespräsidenten.", "Er leitet den Bundestag."], 0, "Der Vorstand wird vom Parteitag gewählt.")
order("Bringe die Schritte bei der Entstehung eines Parteiprogramms in eine sinnvolle Reihenfolge.",
      ["Mitglieder und Gremien sammeln Ideen", "eine Kommission schreibt einen Entwurf", "Mitglieder stellen Änderungsanträge",
       "der Parteitag beschließt das Programm"],
      "So wird sichergestellt, dass die Mitglieder mitbestimmen können.")
mc("Was ist eine Splitterpartei?", ["eine sehr kleine Partei mit geringem Stimmenanteil", "eine verbotene Partei",
   "eine Regierungspartei", "eine Partei im Ausland"], 0,
   "Kleine Parteien scheitern häufig an der Fünf-Prozent-Hürde, können aber Themen in die Debatte bringen.")
mc("Welche Aussage über das Verhältnis von Parteien und Staat ist richtig?", ["Parteien sind keine staatlichen Behörden, sondern "
   "freie Vereinigungen von Bürgern.", "Parteien sind Teil der Bundesregierung.", "Parteien sind Gerichte.", "Parteien gehören der Polizei."], 0,
   "Parteien wirken mit, ersetzen aber nicht die Verfassungsorgane.")
free("Was spricht aus deiner Sicht für oder gegen ein Verbot von Parteien, die die Demokratie abschaffen wollen? Wäge ab.",
     "Für ein Verbot spricht, dass die Demokratie sich vor ihren Feinden schützen muss, wie es nach Weimar gewollt war. Dagegen spricht, "
     "dass Verbote die Anhänger nicht überzeugen und Ideen nicht verschwinden. Ich finde Verbote nur als letztes Mittel sinnvoll.",
     ["Ein Argument dafür ist genannt.", "Ein Argument dagegen ist genannt.", "Ein begründetes Urteil wird formuliert."])
free("Lea überlegt, in eine Partei einzutreten. Nenne zwei Gründe, die dafür sprechen können, und einen Grund, der sie zögern lassen könnte.",
     "Dafür spricht, dass sie direkt bei Programmen mitreden und selbst kandidieren kann. Außerdem lernt sie, wie Politik funktioniert. "
     "Sie könnte zögern, weil Parteiarbeit viel Zeit kostet.",
     ["Zwei Gründe dafür sind genannt.", "Ein Gegengrund ist genannt."], meinung=False)
tf("Wahlplakate dürfen von Passanten beschädigt werden, weil sie im öffentlichen Raum hängen.", False,
   "Falsch. Das Beschädigen fremder Wahlplakate ist eine Sachbeschädigung und damit strafbar.")
mc("Was beschreibt der Begriff „Parteiendemokratie“?", ["Parteien spielen eine zentrale Rolle bei der Willensbildung und in den Parlamenten.",
   "Es gibt nur eine Partei.", "Parteien sind verboten.", "Parteien ersetzen die Gerichte."], 0,
   "Deutschland gilt als Parteiendemokratie, weil fast alle Abgeordneten über Parteien gewählt werden.")
mc("Was bedeutet Chancengleichheit im Wettbewerb der Parteien?", ["Alle zugelassenen Parteien müssen vom Staat grundsätzlich gleich behandelt werden.",
   "Alle Parteien bekommen gleich viele Stimmen.", "Nur Regierungsparteien dürfen werben.", "Kleine Parteien dürfen keine Plakate aufhängen."], 0,
   "Bei Sendezeiten für Wahlwerbung oder öffentlichen Räumen gilt eine abgestufte Chancengleichheit, die sich an der Bedeutung der Partei orientiert.")
short("Wie nennt man Abgeordnete, die keiner Fraktion angehören?", ["fraktionslos", "Fraktionslose", "fraktionslose Abgeordnete"],
      "Fraktionslose Abgeordnete haben weniger Rederechte und sitzen in keinem Ausschuss mit Stimmrecht.")
tf("Eine Partei, die sechs Jahre lang an keiner Bundestags- oder Landtagswahl teilgenommen hat, verliert ihre Rechtsstellung als Partei.", True,
   "Richtig. So regelt es das Parteiengesetz. Die Teilnahme an Wahlen gehört zum Wesen einer Partei.")

# ------------------------------------------------------------------ Medien und Politik
topic("medien")
multi("Welche Aufgaben (Funktionen) haben Medien in einer Demokratie?", ["informieren", "zur Meinungsbildung beitragen",
      "kritisieren und kontrollieren", "Gesetze beschließen", "Urteile sprechen"], [0, 1, 2],
      "Medien informieren über Politik, ermöglichen Diskussionen und decken Missstände auf.")
short("Wie werden die Medien wegen ihrer Kontrollfunktion gegenüber Legislative, Exekutive und Judikative oft genannt?",
      ["vierte Gewalt", "die vierte Gewalt", "4. Gewalt"],
      "Medien sind keine staatliche Gewalt, kontrollieren aber durch Berichterstattung die Mächtigen.")
mc("Welcher Artikel des Grundgesetzes schützt die Pressefreiheit?", ["Art. 5", "Art. 1", "Art. 20", "Art. 38"], 0,
   "Art. 5 Abs. 1 GG gewährleistet die Pressefreiheit und die Freiheit der Berichterstattung durch Rundfunk und Film.")
mc("Was versteht man unter dem dualen Rundfunksystem in Deutschland?", ["Nebeneinander von öffentlich-rechtlichem und privatem Rundfunk",
   "Radio und Fernsehen gehören dem Staat", "es gibt nur zwei Sender", "Rundfunk nur in zwei Sprachen"], 0,
   "Seit den 1980er-Jahren gibt es neben ARD, ZDF und Deutschlandradio auch private Sender.")
match("Ordne die Rundfunkanbieter zu.", [["öffentlich-rechtlich", "finanziert vor allem durch den Rundfunkbeitrag"],
       ["privat", "finanziert vor allem durch Werbung"]],
      "Öffentlich-rechtliche Sender haben einen gesetzlichen Auftrag zur Grundversorgung mit Information, Bildung, Kultur und Unterhaltung.")
short("Wie heißt die Landesrundfunkanstalt der ARD, die für Thüringen, Sachsen und Sachsen-Anhalt zuständig ist? (Abkürzung)",
      ["MDR", "Mitteldeutscher Rundfunk", "der MDR"], "Der Mitteldeutsche Rundfunk hat seinen Sitz in Leipzig, das Landesfunkhaus Thüringen ist in Erfurt.")
tf("Öffentlich-rechtliche Sender sind staatsfern organisiert, d. h. die Regierung darf ihnen nicht vorschreiben, was sie berichten.", True,
   "Richtig. Aufsichtsgremien wie Rundfunkräte setzen sich aus Vertretern vieler gesellschaftlicher Gruppen zusammen.")
mc("Wie wird der öffentlich-rechtliche Rundfunk vor allem finanziert?", ["durch den Rundfunkbeitrag der Haushalte", "nur durch Werbung",
   "durch Spenden der Parteien", "durch Eintrittsgelder"], 0,
   "Der Beitrag wird pro Wohnung erhoben. Werbung spielt nur eine kleine Rolle.")
mc("Was ist der Unterschied zwischen Nachricht und Kommentar?", ["Eine Nachricht informiert sachlich, ein Kommentar gibt die Meinung des Autors wieder.",
   "Eine Nachricht ist immer länger.", "Ein Kommentar ist immer falsch.", "Es gibt keinen Unterschied."], 0,
   "Seriöse Medien trennen Information und Meinung deutlich und kennzeichnen Kommentare.")
match("Ordne die journalistischen Darstellungsformen zu.",
      [["Nachricht", "knappe, sachliche Information"], ["Kommentar", "Meinung des Autors"], ["Reportage", "lebendiger Erlebnisbericht vor Ort"],
       ["Interview", "Gespräch in Frage und Antwort"]],
      "Wer Medien kritisch nutzen will, muss die Formen unterscheiden können.")
multi("Welche W-Fragen soll eine Nachricht beantworten?", ["Wer?", "Was?", "Wann?", "Wo?", "Warum?", "Wieso nicht ich?"], [0, 1, 2, 3, 4],
      "Weitere W-Fragen sind „Wie?“ und „Woher stammt die Information?“.")
short("Wie nennt man absichtlich verbreitete Falschmeldungen, die wie echte Nachrichten aussehen? (Englischer Begriff)",
      ["Fake News", "Fakenews", "Fake-News"], "Ein deutscher Fachbegriff dafür ist Desinformation.")
multi("Woran kann man eine seriöse Nachrichtenquelle erkennen?", ["Impressum mit Verantwortlichen", "Angabe von Quellen",
      "Trennung von Nachricht und Meinung", "reißerische Überschriften in Großbuchstaben", "keine Angaben zum Autor"], [0, 1, 2],
      "Reißerische Überschriften und fehlende Angaben sind Warnzeichen.")
order("Bringe die Schritte zum Prüfen einer Meldung in eine sinnvolle Reihenfolge.",
      ["Absender und Impressum prüfen", "nach der ursprünglichen Quelle suchen", "mit anderen seriösen Medien vergleichen",
       "erst dann entscheiden, ob man die Meldung teilt"],
      "Erst prüfen, dann teilen: So verhindert man die Verbreitung von Falschmeldungen.")
mc("Was ist eine Filterblase?", ["Ein Algorithmus zeigt einem vor allem Inhalte, die zu den eigenen bisherigen Vorlieben passen.",
   "eine Seifenblase mit Filter", "ein Werbeblocker", "ein Fernsehsender"], 0,
   "Dadurch sieht man andere Meinungen seltener. Der Begriff wurde von Eli Pariser geprägt.")
mc("Was ist eine Echokammer im Internet?", ["Eine Gruppe, in der sich Gleichgesinnte gegenseitig in ihrer Meinung bestätigen.",
   "ein Raum mit gutem Klang", "eine Suchmaschine", "ein Gesetz"], 0,
   "Gegenmeinungen dringen kaum durch, dadurch können sich Ansichten verstärken.")
short("Wie nennt man die automatischen Rechenregeln, mit denen soziale Netzwerke entscheiden, welche Beiträge man sieht?",
      ["Algorithmus", "Algorithmen", "der Algorithmus"],
      "Algorithmen sind oft darauf ausgelegt, dass Nutzer möglichst lange auf der Plattform bleiben.")
mc("Was ist ein Social Bot?", ["ein Computerprogramm, das in sozialen Netzwerken wie ein Mensch Beiträge verbreitet",
   "ein freundlicher Roboter in der Schule", "ein Fernsehmoderator", "ein Abgeordneter"], 0,
   "Social Bots können den Eindruck erwecken, eine Meinung sei weiter verbreitet, als sie es ist.")
mc("Was bedeutet „Agenda-Setting“?", ["Medien beeinflussen, welche Themen öffentlich als wichtig wahrgenommen werden.",
   "Ein Kalender für Politiker wird erstellt.", "Medien schreiben Gesetze.", "Zeitungen setzen Preise fest."], 0,
   "Medien entscheiden mit, worüber gesprochen wird, auch wenn sie nicht festlegen, was man darüber denkt.")
mc("Was ist ein „Gatekeeper“ in den Medien?", ["jemand, der entscheidet, welche Nachrichten veröffentlicht werden",
   "ein Pförtner im Bundestag", "ein Torwart", "ein Zensor der Regierung"], 0,
   "Klassisch sind das Redaktionen. In sozialen Netzwerken übernehmen teilweise Algorithmen diese Rolle.")
mc("Wodurch unterscheiden sich soziale Medien von klassischen Medien wie Zeitung oder Fernsehen vor allem?",
   ["Jeder kann ohne Redaktion selbst Inhalte veröffentlichen.", "Soziale Medien sind immer wahr.",
    "Klassische Medien gibt es nicht mehr.", "Soziale Medien sind staatlich."], 0,
   "Das ermöglicht Vielfalt, aber auch die schnelle Verbreitung von ungeprüften Inhalten.")
tf("Eine Zensur von Zeitungen durch den Staat ist in Deutschland verboten.", True,
   "Richtig. Art. 5 Abs. 1 GG: „Eine Zensur findet nicht statt.“")
short("Wie heißt die Selbstkontrolle der Presse in Deutschland, die Beschwerden über Zeitungsartikel prüft?", ["Presserat",
      "Deutscher Presserat", "der Presserat"],
      "Grundlage seiner Arbeit ist der Pressekodex mit Regeln wie Wahrhaftigkeit und Schutz der Persönlichkeit.")
mc("Was regelt der Pressekodex?", ["ethische Regeln für Journalisten, z. B. Wahrhaftigkeit und Achtung der Menschenwürde",
   "die Preise für Zeitungen", "die Wahl des Bundestags", "die Ferienzeiten"], 0,
   "Der Pressekodex ist kein Gesetz, sondern eine freiwillige Selbstverpflichtung der Presse.")
mc("Welche Organisation veröffentlicht jährlich eine Rangliste der Pressefreiheit weltweit?", ["Reporter ohne Grenzen",
   "die Bundeswehr", "die FIFA", "der Bundesrat"], 0, "In Staaten ohne Pressefreiheit werden Journalisten verfolgt oder inhaftiert.")
mc("Was ist ein typisches Merkmal der Boulevardpresse?", ["große Schlagzeilen, viele Bilder und Fokus auf Gefühle und Prominente",
   "lange wissenschaftliche Analysen ohne Bilder", "Verzicht auf Überschriften", "nur Börsenkurse"], 0,
   "Boulevardzeitungen werden meist am Kiosk verkauft und müssen täglich neu Aufmerksamkeit erregen.")
mc("Was ist mit „Clickbait“ gemeint?", ["reißerische Überschriften, die zum Anklicken verleiten sollen", "ein Angelköder",
   "eine Computermaus", "ein Wahlplakat"], 0, "Oft hält der Artikel nicht, was die Überschrift verspricht.")
mc("Wie können Politiker Medien für ihre Ziele nutzen?", ["durch Pressekonferenzen, Interviews und eigene Kanäle in sozialen Medien",
   "indem sie Zeitungen verbieten", "indem sie Journalisten Anweisungen erteilen", "gar nicht"], 0,
   "Politiker brauchen Öffentlichkeit, um ihre Positionen bekannt zu machen. Journalisten sollen das kritisch begleiten.")
tf("Politische Karikaturen sind Zeichnungen, die politische Ereignisse oder Personen überspitzt und oft kritisch darstellen.", True,
   "Richtig. Karikaturen sind durch Kunst- und Pressefreiheit geschützt und dienen der Meinungsbildung.")
order("Bringe die Schritte einer Karikaturanalyse in eine sinnvolle Reihenfolge.",
      ["beschreiben, was zu sehen ist", "Symbole und Personen deuten", "den politischen Zusammenhang klären",
       "die Aussage des Zeichners formulieren", "die Aussage beurteilen"],
      "Erst genau hinschauen, dann deuten und schließlich bewerten.")
match("Ordne die Symbole in Karikaturen ihrer häufigen Bedeutung zu.",
      [["Taube", "Frieden"], ["Waage", "Gerechtigkeit"], ["deutscher Michel mit Zipfelmütze", "der einfache deutsche Bürger"],
       ["Sparschwein", "Geld, Haushalt"]],
      "Karikaturisten nutzen bekannte Symbole, damit die Aussage schnell verstanden wird.")
mc("Was bedeutet Medienkompetenz?", ["die Fähigkeit, Medien sinnvoll, kritisch und verantwortungsvoll zu nutzen",
   "möglichst viele Stunden am Handy verbringen", "einen Fernseher reparieren können", "nur eine Zeitung lesen"], 0,
   "Dazu gehört, Quellen zu prüfen, Meinungen zu erkennen und eigene Inhalte verantwortungsvoll zu teilen.")
mc("Ben sieht ein Video, in dem ein Politiker etwas Unglaubliches sagt. Die Lippen passen nicht ganz zur Stimme. Was könnte es sein?",
   ["ein Deepfake, also ein mit künstlicher Intelligenz manipuliertes Video", "eine Live-Sendung", "eine Bundestagsrede",
    "ein Kommentar in der Zeitung"], 0,
   "Deepfakes werden immer realistischer. Man sollte prüfen, ob seriöse Medien über die Aussage berichten.")
tf("Ein Video, das sehr oft geteilt wurde, ist deshalb automatisch wahr.", False,
   "Falsch. Häufiges Teilen sagt nichts über den Wahrheitsgehalt aus. Falschmeldungen verbreiten sich oft besonders schnell.")
short("Wie nennt man die Pflichtangabe auf Webseiten, aus der hervorgeht, wer für den Inhalt verantwortlich ist?",
      ["Impressum", "das Impressum"], "Fehlt ein Impressum bei einer Nachrichtenseite, ist Vorsicht geboten.")
mc("Was sind Faktenchecker?", ["Journalisten oder Organisationen, die Behauptungen auf ihren Wahrheitsgehalt überprüfen",
   "Lehrer, die Hausaufgaben kontrollieren", "Wahlhelfer", "Polizisten"], 0,
   "Viele Medienhäuser haben eigene Faktencheck-Teams.")
mc("Warum ist Medienvielfalt (Pluralismus der Medien) wichtig für die Demokratie?", ["damit verschiedene Sichtweisen öffentlich werden",
   "damit alle dasselbe lesen", "damit Werbung teurer wird", "damit es weniger Nachrichten gibt"], 0,
   "Wenn wenige Unternehmen viele Medien besitzen, kann die Meinungsvielfalt leiden.")
mc("Was ist ein „Shitstorm“?", ["eine Welle massiver, oft beleidigender Kritik im Internet", "ein Unwetter",
   "eine Fernsehsendung", "eine Petition"], 0, "Beleidigungen und Bedrohungen im Netz können strafbar sein.")
short("Wie nennt man Hassbotschaften und Hetze gegen Menschen oder Gruppen im Internet? (Englischer Begriff)", ["Hate Speech",
      "Hatespeech", "Hassrede", "Hate-Speech"],
      "Volksverhetzung, Beleidigung und Bedrohung sind auch im Netz Straftaten.")
tf("Was man in sozialen Medien schreibt, ist rechtlich folgenlos, weil das Internet ein rechtsfreier Raum ist.", False,
   "Falsch. Auch im Internet gelten Gesetze. Beleidigungen oder Drohungen können strafrechtlich verfolgt werden.")
mc("Welche Rolle spielen Influencer für die politische Meinungsbildung Jugendlicher?", ["Sie können Meinungen beeinflussen, "
   "weil ihnen viele junge Menschen folgen und vertrauen.", "Sie haben keinerlei Einfluss.", "Sie sind Mitglieder des Bundestages.",
   "Sie dürfen nicht über Politik sprechen."], 0,
   "Deshalb ist es wichtig, auch bei Influencern zu prüfen, ob Aussagen stimmen und ob Werbung gekennzeichnet ist.")
mc("Wie sollten Medien über Kriege berichten, um seriös zu bleiben?", ["Quellen prüfen, verschiedene Seiten darstellen und "
   "Unsicheres als unsicher kennzeichnen", "nur die Sicht einer Seite zeigen", "möglichst dramatische Bilder erfinden",
   "gar nicht berichten"], 0,
   "In Kriegen nutzen Konfliktparteien oft Propaganda. Seriöse Medien kennzeichnen nicht überprüfbare Angaben.")
short("Wie nennt man gezielte, einseitige Beeinflussung der öffentlichen Meinung, besonders durch Staaten oder Parteien in Diktaturen?",
      ["Propaganda", "die Propaganda"], "In Diktaturen werden die Medien oft gleichgeschaltet und für Propaganda genutzt.")
mc("Was bedeutet „Gleichschaltung“ der Medien in einer Diktatur?", ["Alle Medien müssen die Linie der Machthaber vertreten.",
   "Alle Sender laufen gleich laut.", "Alle Zeitungen erscheinen zur gleichen Zeit.", "Medien schalten sich ab."], 0,
   "Im Nationalsozialismus und in der DDR wurden die Medien staatlich gelenkt.")
tf("Werbung in sozialen Medien muss als Werbung gekennzeichnet sein.", True,
   "Richtig. Influencer müssen bezahlte Beiträge z. B. mit „Werbung“ oder „Anzeige“ kennzeichnen.")
mc("Was ist ein Leserbrief?", ["ein Brief eines Lesers an eine Zeitung, in dem er seine Meinung äußert", "ein Brief der Zeitung an die Leser",
   "ein Liebesbrief", "ein Gesetzentwurf"], 0, "Leserbriefe sind eine einfache Form der politischen Beteiligung.")
free("Beschreibe, wie du vorgehen würdest, wenn du in einem Klassenchat eine schockierende Nachricht über einen Politiker siehst.",
     "Ich würde die Nachricht nicht sofort weiterleiten, sondern nach der Quelle suchen und prüfen, ob seriöse Medien darüber berichten. "
     "Wenn sie falsch ist, würde ich die anderen freundlich darauf hinweisen.",
     ["Mindestens zwei Prüfschritte werden genannt.", "Ein verantwortungsvoller Umgang mit dem Teilen ist erkennbar."], meinung=False)
free("Sollten soziale Netzwerke für Jugendliche unter 16 Jahren verboten werden? Begründe deine Meinung.",
     "Ich bin gegen ein komplettes Verbot, weil soziale Netzwerke auch für Freundschaften und Information wichtig sind. Ich fände es "
     "aber gut, wenn die Plattformen Jugendliche besser vor Hass und süchtig machenden Funktionen schützen müssten.",
     ["Eine Position ist erkennbar.", "Sie wird begründet.", "Ein Gegenargument wird berücksichtigt."])
mc("Welche Quelle ist für eine Information über einen Bundestagsbeschluss am verlässlichsten?", ["die Internetseite des Bundestages",
   "ein anonymer Kommentar unter einem Video", "ein Kettenbrief im Chat", "ein Meme ohne Quelle"], 0,
   "Offizielle Quellen und seriöse Medien sind verlässlicher als anonyme Beiträge.")

# ------------------------------------------------------------------ Jugend und Recht
topic("jugend_recht")
mc("Ab wann ist ein Mensch nach dem Bürgerlichen Gesetzbuch rechtsfähig, also Träger von Rechten und Pflichten?", ["mit der Vollendung der Geburt",
   "mit 7 Jahren", "mit 14 Jahren", "mit 18 Jahren"], 0,
   "§ 1 BGB: Die Rechtsfähigkeit beginnt mit der Vollendung der Geburt. Schon ein Baby kann z. B. erben.")
match("Ordne die Stufen der Geschäftsfähigkeit dem Alter zu.",
      [["unter 7 Jahren", "geschäftsunfähig"], ["7 bis 17 Jahre", "beschränkt geschäftsfähig"], ["ab 18 Jahren", "voll geschäftsfähig"]],
      "Die Geschäftsfähigkeit bestimmt, ob man wirksam Verträge schließen kann.")
short("Mit wie vielen Jahren wird man in Deutschland volljährig? (Zahl)", ["18", "achtzehn", "18 Jahre", "mit 18"],
      "Mit 18 Jahren ist man voll geschäftsfähig und darf z. B. Verträge ohne Zustimmung der Eltern schließen.")
mc("Was bedeutet „beschränkt geschäftsfähig“?", ["Verträge brauchen meist die Zustimmung der Eltern, außer sie bringen nur rechtliche Vorteile.",
   "Man darf gar nichts kaufen.", "Man darf alles kaufen.", "Man darf nur Lebensmittel kaufen."], 0,
   "Ein Geschenk anzunehmen ist z. B. ohne Zustimmung möglich, weil es nur einen rechtlichen Vorteil bringt.")
short("Wie nennt man umgangssprachlich § 110 BGB, nach dem Minderjährige Verträge wirksam mit eigenem Taschengeld erfüllen können?",
      ["Taschengeldparagraf", "Taschengeldparagraph", "der Taschengeldparagraf", "der Taschengeldparagraph"],
      "Der Vertrag ist wirksam, wenn der Jugendliche die Leistung mit Mitteln bewirkt, die ihm dazu oder zur freien Verfügung überlassen wurden.")
mc("Die 13-jährige Mia kauft von ihrem Taschengeld ein Buch für 12 Euro und bezahlt sofort. Ist der Kauf wirksam?",
   ["Ja, nach dem Taschengeldparagrafen.", "Nein, Kinder dürfen nie etwas kaufen.", "Nur, wenn der Bundespräsident zustimmt.",
    "Nur, wenn sie das Buch zurückgibt."], 0, "Mit dem Taschengeld bar bezahlte, angemessene Käufe sind in der Regel wirksam.")
mc("Der 15-jährige Jonas schließt ohne Wissen seiner Eltern einen Handyvertrag mit monatlichen Raten ab. Was gilt?",
   ["Der Vertrag ist schwebend unwirksam, bis die Eltern zustimmen oder ablehnen.", "Der Vertrag ist sofort voll wirksam.",
    "Jonas muss ins Gefängnis.", "Der Händler darf die Eltern zur Zahlung zwingen."], 0,
   "Ratenzahlungen sind nicht mit dem Taschengeld sofort bewirkt. Verweigern die Eltern die Genehmigung, ist der Vertrag unwirksam.")
tf("Ein Sechsjähriger kann keinen wirksamen Kaufvertrag schließen, auch nicht über ein Eis.", True,
   "Richtig. Kinder unter sieben Jahren sind geschäftsunfähig. Im Alltag regeln das Eltern meist stillschweigend.")
short("Ab welchem Alter ist man in Deutschland strafmündig? (Zahl)", ["14", "vierzehn", "14 Jahre", "mit 14"],
      "§ 19 StGB: Wer bei Begehung der Tat noch nicht 14 Jahre alt ist, ist schuldunfähig.")
tf("Ein 13-Jähriger, der etwas stiehlt, kann nicht zu einer Jugendstrafe verurteilt werden.", True,
   "Richtig. Kinder unter 14 sind nicht strafmündig. Das Jugendamt kann aber Hilfen anbieten, und zivilrechtlich kann Schadensersatz fällig werden.")
match("Ordne die Begriffe des Jugendstrafrechts dem Alter zu.",
      [["Kind", "unter 14 Jahren"], ["Jugendlicher", "14 bis 17 Jahre"], ["Heranwachsender", "18 bis 20 Jahre"]],
      "Für Jugendliche gilt das Jugendgerichtsgesetz. Bei Heranwachsenden entscheidet das Gericht, ob Jugend- oder Erwachsenenstrafrecht angewendet wird.")
short("Wie heißt das Gesetz, das die Strafverfahren gegen Jugendliche regelt? (Abkürzung oder Name)", ["JGG", "Jugendgerichtsgesetz",
      "das Jugendgerichtsgesetz"], "Das Jugendgerichtsgesetz stellt den Erziehungsgedanken in den Vordergrund.")
mc("Was steht im Jugendstrafrecht im Vordergrund?", ["der Erziehungsgedanke", "möglichst harte Strafen", "Geldstrafen für die Eltern",
   "die Abschreckung aller Erwachsenen"], 0,
   "Jugendliche sollen lernen, Verantwortung zu übernehmen, und künftig straffrei leben.")
match("Ordne die Maßnahmen des Jugendstrafrechts zu.",
      [["Erziehungsmaßregel", "z. B. Weisung, an einem sozialen Trainingskurs teilzunehmen"],
       ["Zuchtmittel", "z. B. Verwarnung, Auflagen oder Jugendarrest"],
       ["Jugendstrafe", "Freiheitsentzug in einer Jugendstrafanstalt"]],
      "Die Jugendstrafe ist das schwerste Mittel und wird nur verhängt, wenn andere Maßnahmen nicht ausreichen.")
mc("Was ist ein Täter-Opfer-Ausgleich?", ["Täter und Opfer versuchen mit Hilfe eines Vermittlers, den Konflikt zu klären und den Schaden "
   "wiedergutzumachen.", "Das Opfer bekommt eine Strafe.", "Täter und Opfer tauschen die Rollen.", "Ein Gerichtsurteil ohne Täter."], 0,
   "Der Täter-Opfer-Ausgleich kann sich positiv auf das Strafverfahren auswirken.")
match("Ordne die Rechtsgebiete zu.",
      [["Strafrecht", "Der Staat bestraft Straftaten, z. B. Diebstahl."], ["Zivilrecht", "Regelt Beziehungen zwischen Bürgern, z. B. Kaufverträge."],
       ["öffentliches Recht", "Regelt das Verhältnis zwischen Bürger und Staat, z. B. Schulrecht."]],
      "Ein und dieselbe Handlung kann mehrere Rechtsgebiete betreffen: Wer etwas beschädigt, kann bestraft werden und muss Schadensersatz leisten.")
mc("Lea zerkratzt absichtlich das Fahrrad eines Mitschülers. Sie ist 15. Welche Folgen sind möglich?",
   ["Sie kann wegen Sachbeschädigung nach Jugendstrafrecht belangt werden und muss den Schaden ersetzen.",
    "Gar keine, weil sie minderjährig ist.", "Nur ihre Lehrerin wird bestraft.", "Nur ihre Eltern müssen ins Gefängnis."], 0,
   "Mit 15 ist sie strafmündig. Zivilrechtlich haftet sie für den Schaden, wenn sie die nötige Einsicht hatte.")
cloze("Wer einem anderen schuldhaft einen Schaden zufügt, muss ihn nach dem BGB in der Regel ___ (ersetzen).", [["ersetzen"]],
      "Das ist Schadensersatz nach § 823 BGB. Wer noch nicht sieben Jahre alt ist, ist nicht deliktsfähig.")
mc("Ab welchem Alter dürfen Jugendliche nach dem Jugendschutzgesetz in der Öffentlichkeit Bier oder Wein kaufen und trinken?",
   ["ab 16 Jahren", "ab 12 Jahren", "ab 14 Jahren ohne Einschränkung", "ab 21 Jahren"], 0,
   "Branntweinhaltige Getränke wie Schnaps und Mischgetränke damit sind erst ab 18 erlaubt.")
mc("Ab welchem Alter dürfen Spirituosen (z. B. Schnaps oder Alkopops) an Jugendliche abgegeben werden?", ["ab 18 Jahren",
   "ab 16 Jahren", "ab 14 Jahren", "ab 12 Jahren"], 0, "Spirituosen enthalten viel Alkohol und sind deshalb erst für Erwachsene erlaubt.")
tf("Tabakwaren und E-Zigaretten dürfen an Jugendliche unter 18 Jahren nicht verkauft werden.", True,
   "Richtig. Das Rauchen in der Öffentlichkeit ist Kindern und Jugendlichen nach dem Jugendschutzgesetz ebenfalls nicht gestattet.")
mc("Wie lange dürfen sich 16- und 17-Jährige ohne Begleitung einer erziehungsbeauftragten Person in einer Disco aufhalten?",
   ["bis 24 Uhr", "bis 20 Uhr", "die ganze Nacht", "gar nicht"], 0,
   "Unter 16-Jährige dürfen ohne Begleitung grundsätzlich nicht in eine Disco. Ausnahmen gibt es z. B. für Veranstaltungen anerkannter Jugendträger.")
short("Wie heißt die Einrichtung, die in Deutschland Altersfreigaben für Filme festlegt? (Abkürzung)", ["FSK",
      "Freiwillige Selbstkontrolle der Filmwirtschaft"],
      "Die FSK vergibt Freigaben ab 0, 6, 12, 16 und 18 Jahren. Für Computerspiele ist die USK zuständig.")
match("Ordne die Altersfreigaben-Stellen ihrem Bereich zu.", [["FSK", "Filme"], ["USK", "Computerspiele"]],
      "Die Kennzeichnung soll Kinder und Jugendliche vor Inhalten schützen, die ihre Entwicklung beeinträchtigen könnten.")
mc("Welches Gesetz regelt, ab welchem Alter und wie lange Jugendliche arbeiten dürfen?", ["das Jugendarbeitsschutzgesetz",
   "das Grundgesetz Art. 1", "das Straßenverkehrsgesetz", "das Parteiengesetz"], 0,
   "Kinderarbeit ist grundsätzlich verboten. Für Jugendliche gelten besondere Grenzen bei Arbeitszeit und Pausen.")
tf("Ab 13 Jahren dürfen Kinder mit Einwilligung der Eltern leichte Tätigkeiten wie Zeitungaustragen ausüben, aber nur begrenzte Zeit am Tag.", True,
   "Richtig. Die Arbeit muss leicht und für Kinder geeignet sein und darf die Schule nicht beeinträchtigen.")
mc("Wie lange dürfen vollzeitschulpflichtige Jugendliche in den Schulferien höchstens arbeiten?", ["vier Wochen im Kalenderjahr",
   "die gesamten Ferien", "ein Jahr", "gar nicht"], 0, "So bleibt genug Zeit für Erholung.")
tf("Mit 14 Jahren dürfen Jugendliche selbst entscheiden, welcher Religion sie angehören wollen.", True,
   "Richtig. Das regelt das Gesetz über die religiöse Kindererziehung (Religionsmündigkeit).")
mc("Ab welchem Alter dürfen Jugendliche in Deutschland ein Testament errichten?", ["ab 16 Jahren", "ab 7 Jahren", "ab 12 Jahren",
   "erst ab 25 Jahren"], 0, "Bis zur Volljährigkeit geht das nur in Form einer Erklärung vor einem Notar.")
mc("Ab welchem Alter darf man in Deutschland heiraten?", ["ab 18 Jahren", "ab 14 Jahren", "ab 16 Jahren ohne Bedingungen",
   "ab 21 Jahren"], 0, "Seit 2017 ist eine Ehe erst ab 18 Jahren möglich. Vorher gab es Ausnahmen ab 16.")
match("Ordne den Altersstufen typische Rechte zu (vereinfacht).",
      [["14 Jahre", "Religionsmündigkeit und Strafmündigkeit"], ["16 Jahre", "Bier und Wein in der Öffentlichkeit"],
       ["17 Jahre", "begleitetes Autofahren möglich"], ["18 Jahre", "Volljährigkeit und Wahlrecht zum Bundestag"]],
      "Mit dem Alter wachsen Rechte, aber auch Pflichten und Verantwortung.")
tf("Beim begleiteten Fahren ab 17 darf man ein Auto nur mit einer eingetragenen Begleitperson im Fahrzeug fahren.", True,
   "Richtig. Ohne Begleitung darf man erst mit 18 fahren.")
mc("Was bedeutet die Unschuldsvermutung?", ["Jeder gilt als unschuldig, bis ihm seine Schuld in einem Verfahren nachgewiesen wurde.",
   "Wer angeklagt ist, ist automatisch schuldig.", "Kinder sind immer unschuldig.", "Die Polizei entscheidet über die Schuld."], 0,
   "Die Unschuldsvermutung ist ein Grundsatz des Rechtsstaats und der Europäischen Menschenrechtskonvention.")
cloze("Art. 103 Abs. 2 GG: Eine Tat kann nur bestraft werden, wenn die Strafbarkeit gesetzlich bestimmt war, bevor die Tat begangen "
      "wurde. Kurz: Keine ___ ohne Gesetz.", [["Strafe"]], "Niemand darf für etwas bestraft werden, das zur Tatzeit noch erlaubt war.")
mc("Wer entscheidet in Deutschland über Schuld und Strafe?", ["unabhängige Gerichte", "die Polizei", "die Opfer", "der Bürgermeister"], 0,
   "Die Polizei ermittelt, die Staatsanwaltschaft erhebt Anklage, das Gericht entscheidet.")
order("Bringe die Schritte eines Strafverfahrens in die richtige Reihenfolge.",
      ["Anzeige bei der Polizei", "Ermittlungen", "Anklage durch die Staatsanwaltschaft", "Hauptverhandlung vor Gericht", "Urteil"],
      "Die Staatsanwaltschaft prüft nach den Ermittlungen, ob genug Beweise für eine Anklage vorliegen.")
match("Ordne den Beteiligten im Strafprozess ihre Aufgabe zu.",
      [["Richter", "entscheidet über Schuld und Strafe"], ["Staatsanwalt", "erhebt die Anklage"],
       ["Verteidiger", "vertritt die Interessen des Angeklagten"], ["Zeuge", "berichtet, was er wahrgenommen hat"]],
      "Bei Jugendlichen nimmt außerdem die Jugendgerichtshilfe teil.")
tf("Verhandlungen gegen Jugendliche vor dem Jugendgericht sind in der Regel nicht öffentlich.", True,
   "Richtig. So sollen Jugendliche vor einer Bloßstellung geschützt werden.")
mc("Was ist Cybermobbing?", ["das wiederholte Beleidigen, Bloßstellen oder Bedrohen einer Person über digitale Medien",
   "das Programmieren eines Spiels", "ein Computervirus", "ein Online-Kurs"], 0,
   "Viele Handlungen beim Cybermobbing, etwa Beleidigung, Bedrohung oder Nachstellung, sind strafbar.")
mc("Ben postet ohne Erlaubnis ein peinliches Foto von Lea in einer Gruppe. Welches Recht verletzt er?", ["das Recht am eigenen Bild",
   "das Wahlrecht", "das Asylrecht", "das Petitionsrecht"], 0,
   "Bilder von Personen dürfen grundsätzlich nur mit deren Einwilligung veröffentlicht werden.")
tf("Wer Musik oder Filme ohne Erlaubnis der Rechteinhaber im Internet zum Download anbietet, verletzt das Urheberrecht.", True,
   "Richtig. Das kann teure Abmahnungen und Schadensersatzforderungen nach sich ziehen.")
mc("Wie lange hat man bei einem Online-Kauf in der Regel ein Widerrufsrecht?", ["14 Tage", "1 Tag", "1 Jahr", "kein Widerrufsrecht"], 0,
   "Das Widerrufsrecht schützt Verbraucher bei Käufen im Internet. Im Laden gibt es dieses gesetzliche Recht nicht.")
tf("Im Geschäft gekaufte Ware kann man immer ohne Grund zurückgeben.", False,
   "Falsch. Ein gesetzliches Rückgaberecht ohne Mangel gibt es im Laden nicht. Viele Geschäfte bieten es freiwillig an.")
short("Welche Behörde hilft Kindern, Jugendlichen und Familien bei Problemen und kann bei Gefährdung des Kindeswohls eingreifen?",
      ["Jugendamt", "das Jugendamt"], "Das Jugendamt bietet Beratung an und arbeitet bei Strafverfahren als Jugendgerichtshilfe mit.")
mc("Was bedeutet das Recht auf gewaltfreie Erziehung (§ 1631 BGB)?", ["Körperliche Bestrafungen und seelische Verletzungen sind verboten.",
   "Kinder dürfen nicht erzogen werden.", "Eltern dürfen Kinder schlagen, wenn sie schlechte Noten haben.", "Nur Lehrer dürfen erziehen."], 0,
   "Seit 2000 haben Kinder in Deutschland ein Recht auf gewaltfreie Erziehung.")
mc("Welche Vereinbarung der Vereinten Nationen schützt die Rechte von Kindern weltweit?", ["die UN-Kinderrechtskonvention",
   "die Charta der Fußballverbände", "das Grundgesetz", "der Pressekodex"], 0,
   "Die Kinderrechtskonvention wurde 1989 verabschiedet. Sie garantiert u. a. das Recht auf Bildung, Schutz und Beteiligung.")
free("Mit 16 darf man in Deutschland bereits bei der Europawahl wählen, aber erst mit 18 einen Vertrag ohne Zustimmung der Eltern "
     "abschließen. Findest du diese Altersgrenzen sinnvoll? Begründe.",
     "Ich finde es sinnvoll, dass man früher wählen darf, weil man mit 16 schon politische Meinungen hat. Bei Verträgen geht es um "
     "Geld und Schulden, deshalb ist ein besonderer Schutz bis 18 verständlich.",
     ["Eine Position ist erkennbar.", "Beide Altersgrenzen werden einbezogen.", "Die Meinung ist begründet."])
free("Erkläre, warum das Jugendstrafrecht stärker auf Erziehung als auf Strafe setzt. Nenne ein mögliches Argument von Kritikern.",
     "Jugendliche sind noch in der Entwicklung und können aus Fehlern lernen. Harte Strafen können dagegen dazu führen, dass sie in "
     "Haft andere Straftäter kennenlernen. Kritiker sagen, milde Maßnahmen würden manche Jugendliche nicht genug abschrecken.",
     ["Der Erziehungsgedanke ist erklärt.", "Ein Kritikpunkt ist genannt."], meinung=False)
mc("Ab welchem Alter darf man mit einer Prüfbescheinigung ein Mofa (bis 25 km/h) fahren?", ["ab 15 Jahren",
   "ab 10 Jahren", "ab 18 Jahren", "ab 21 Jahren"], 0, "Für die Mofa-Prüfbescheinigung braucht man eine kurze Ausbildung und eine theoretische Prüfung.")
tf("Eltern haften automatisch für alle Schäden, die ihre Kinder verursachen.", False,
   "Falsch. Eltern haften vor allem dann, wenn sie ihre Aufsichtspflicht verletzt haben. Der Satz „Eltern haften für ihre Kinder“ "
   "auf Baustellenschildern ist rechtlich ungenau.")

# ------------------------------------------------------------------ Europäische Union
topic("eu")
short("Wie viele Mitgliedstaaten hat die Europäische Union seit dem Austritt Großbritanniens 2020? (Zahl)", ["27", "siebenundzwanzig"],
      "Großbritannien trat am 31. Januar 2020 aus der EU aus (Brexit). Seitdem hat die EU 27 Mitgliedstaaten.")
mc("Welches Motiv stand nach dem Zweiten Weltkrieg am Anfang der europäischen Einigung?", ["Frieden zwischen den früheren Kriegsgegnern sichern",
   "eine gemeinsame Fußballliga gründen", "Kolonien erobern", "eine gemeinsame Sprache einführen"], 0,
   "Durch wirtschaftliche Verflechtung sollte ein neuer Krieg, besonders zwischen Deutschland und Frankreich, unmöglich werden.")
mc("Welche Gemeinschaft wurde 1951 als erster Schritt der europäischen Einigung gegründet?", ["die Europäische Gemeinschaft für Kohle und Stahl (Montanunion)",
   "die NATO", "die Vereinten Nationen", "der Euro-Raum"], 0,
   "Kohle und Stahl waren wichtig für die Rüstung. Ihre gemeinsame Kontrolle sollte Krieg verhindern.")
multi("Welche sechs Staaten gründeten die Europäischen Gemeinschaften?", ["Belgien", "Bundesrepublik Deutschland", "Frankreich", "Italien",
      "Luxemburg", "Niederlande", "Großbritannien", "Spanien"], [0, 1, 2, 3, 4, 5],
      "Großbritannien trat 1973 bei, Spanien 1986.")
short("In welcher Stadt wurden 1957 die Verträge zur Gründung der Europäischen Wirtschaftsgemeinschaft (EWG) unterzeichnet?",
      ["Rom", "in Rom"], "Man spricht von den Römischen Verträgen. Gegründet wurden die EWG und Euratom.")
order("Bringe die Schritte der europäischen Einigung in die richtige zeitliche Reihenfolge.",
      ["Montanunion (1951)", "Römische Verträge (1957)", "Vertrag von Maastricht, Gründung der EU (1992)", "Euro als Bargeld (2002)",
       "Vertrag von Lissabon (2007)"],
      "Die EU hat sich schrittweise von einer Wirtschaftsgemeinschaft zu einer politischen Union entwickelt.")
mc("Mit welchem Vertrag wurde die Europäische Union gegründet?", ["Vertrag von Maastricht", "Vertrag von Versailles",
   "Westfälischer Frieden", "Zwei-plus-Vier-Vertrag"], 0, "Der Vertrag wurde 1992 unterzeichnet und trat 1993 in Kraft.")
tf("Der Vertrag von Lissabon trat 2009 in Kraft und stärkte unter anderem das Europäische Parlament.", True,
   "Richtig. Er regelt bis heute die Arbeitsweise der EU.")
mc("Wann wurde der Euro als Bargeld eingeführt?", ["am 1. Januar 2002", "1957", "1990", "2020"], 0,
   "Als Buchgeld gab es den Euro schon seit 1999. Nicht alle EU-Staaten haben den Euro eingeführt.")
tf("Alle EU-Mitgliedstaaten bezahlen mit dem Euro.", False,
   "Falsch. Einige Staaten, z. B. Dänemark, Schweden oder Polen, haben weiterhin eine eigene Währung.")
multi("Welche vier Freiheiten gelten im europäischen Binnenmarkt?", ["freier Warenverkehr", "Personenfreizügigkeit",
      "freier Dienstleistungsverkehr", "freier Kapitalverkehr", "freie Wahl der Staatsangehörigkeit"], [0, 1, 2, 3],
      "Der Binnenmarkt ermöglicht es, ohne Zölle zu handeln und in anderen EU-Ländern zu leben, zu arbeiten und zu studieren.")
match("Ordne die Grundfreiheiten des Binnenmarkts einem Beispiel zu.",
      [["Warenverkehr", "Thüringer Wurst wird zollfrei nach Italien geliefert."],
       ["Personenfreizügigkeit", "Lea studiert später in Spanien."],
       ["Dienstleistungsverkehr", "Ein polnischer Handwerker repariert ein Dach in Gera."],
       ["Kapitalverkehr", "Ben überweist Geld auf ein Konto in Österreich."]],
      "Die vier Freiheiten machen die EU zum größten gemeinsamen Markt der Welt.")
short("Wie heißt das Abkommen, durch das an vielen Binnengrenzen in Europa keine regelmäßigen Personenkontrollen mehr stattfinden?",
      ["Schengen", "Schengener Abkommen", "Schengen-Abkommen", "das Schengener Abkommen"],
      "Benannt nach dem Ort Schengen in Luxemburg. Zeitweise können Staaten wieder Grenzkontrollen einführen.")
match("Ordne den EU-Institutionen ihre Hauptaufgabe zu.",
      [["Europäisches Parlament", "von den Bürgern gewählt, beschließt Gesetze mit"],
       ["Rat der EU (Ministerrat)", "Fachminister der Mitgliedstaaten beschließen Gesetze mit"],
       ["Europäische Kommission", "schlägt Gesetze vor und überwacht die Einhaltung der Verträge"],
       ["Europäischer Rat", "Staats- und Regierungschefs legen die allgemeine Richtung fest"],
       ["Gerichtshof der EU", "sichert die einheitliche Auslegung des EU-Rechts"]],
      "Die Institutionen arbeiten zusammen. Wichtig ist, die ähnlich klingenden Namen genau zu unterscheiden.")
mc("Welche EU-Institution wird direkt von den Bürgerinnen und Bürgern gewählt?", ["das Europäische Parlament", "die Europäische Kommission",
   "der Europäische Rat", "der Gerichtshof der EU"], 0, "Die Europawahl findet alle fünf Jahre statt, zuletzt 2024.")
short("Alle wie viele Jahre wird das Europäische Parlament gewählt? (Zahl)", ["5", "fünf", "5 Jahre", "fünf Jahre"],
      "Seit 1979 wird das Europäische Parlament direkt gewählt.")
mc("In welcher Stadt finden die meisten Plenarsitzungen des Europäischen Parlaments statt?", ["Straßburg", "Berlin", "Rom", "Wien"], 0,
   "Das Parlament tagt in Straßburg, Ausschüsse arbeiten vor allem in Brüssel, das Generalsekretariat sitzt in Luxemburg.")
mc("Welche Institution hat in der EU im Normalfall das alleinige Recht, Gesetze vorzuschlagen?", ["die Europäische Kommission",
   "das Europäische Parlament", "der Gerichtshof", "die Europäische Zentralbank"], 0,
   "Das Parlament und der Rat können die Kommission aber auffordern, einen Vorschlag vorzulegen.")
short("Wie wird die Europäische Kommission wegen ihrer Aufgabe, auf die Einhaltung der EU-Verträge zu achten, oft genannt?",
      ["Hüterin der Verträge", "Hueterin der Vertraege", "Hüter der Verträge"],
      "Verstößt ein Staat gegen EU-Recht, kann die Kommission ein Vertragsverletzungsverfahren einleiten.")
tf("Jeder Mitgliedstaat stellt ein Mitglied der Europäischen Kommission.", True,
   "Richtig. Die Kommissare sind aber den Interessen der gesamten EU verpflichtet, nicht ihrem Heimatland.")
mc("Wer sitzt im Europäischen Rat?", ["die Staats- und Regierungschefs der Mitgliedstaaten, sein Präsident und die Kommissionspräsidentin bzw. der Kommissionspräsident",
   "alle Europaabgeordneten", "die Fachminister für Landwirtschaft", "Richter aus allen Ländern"], 0,
   "Der Europäische Rat legt die politischen Ziele fest, beschließt aber keine Gesetze.")
tf("Der Europäische Rat und der Europarat sind dieselbe Institution.", False,
   "Falsch. Der Europarat ist eine eigene Organisation außerhalb der EU mit Sitz in Straßburg. Er hat die Europäische "
   "Menschenrechtskonvention geschaffen.")
mc("Wer beschließt im ordentlichen Gesetzgebungsverfahren der EU die Gesetze gemeinsam?", ["Europäisches Parlament und Rat der EU",
   "Kommission und Gerichtshof", "Europäische Zentralbank und Bundestag", "Europäischer Rat und Europarat"], 0,
   "Die Kommission schlägt vor, Parlament und Rat entscheiden gleichberechtigt.")
match("Ordne die Rechtsakte der EU zu.",
      [["Verordnung", "gilt unmittelbar in allen Mitgliedstaaten"],
       ["Richtlinie", "gibt ein Ziel vor, das die Staaten in eigene Gesetze umsetzen müssen"]],
      "Beispiel Verordnung: Datenschutz-Grundverordnung (DSGVO). Richtlinien lassen den Staaten Spielraum bei der Umsetzung.")
mc("Welche bekannte EU-Verordnung regelt den Schutz persönlicher Daten?", ["die Datenschutz-Grundverordnung (DSGVO)",
   "das Jugendschutzgesetz", "der Vertrag von Rom", "die Straßenverkehrs-Ordnung"], 0,
   "Sie gilt seit 2018 in allen EU-Staaten unmittelbar.")
multi("Welche Vorteile der EU spüren Jugendliche im Alltag?", ["Reisen ohne Passkontrolle an vielen Grenzen", "Bezahlen mit dem Euro in vielen Ländern",
      "Austauschprogramme wie Erasmus+", "Telefonieren im EU-Ausland ohne Roaming-Aufschläge", "kostenlose Flüge für alle"], [0, 1, 2, 3],
      "Kostenlose Flüge gibt es nicht. Seit 2017 sind Roaming-Aufschläge innerhalb der EU weitgehend abgeschafft.")
short("Wie heißt das EU-Programm, das Schüler, Auszubildende und Studierende bei Aufenthalten im europäischen Ausland fördert?",
      ["Erasmus+", "Erasmus", "Erasmus plus"], "Erasmus ist nach dem Gelehrten Erasmus von Rotterdam benannt.")
mc("Welche Institution ist für die Geldpolitik im Euroraum zuständig?", ["die Europäische Zentralbank", "die Europäische Kommission",
   "das Europäische Parlament", "die Bundesregierung"], 0, "Die EZB hat ihren Sitz in Frankfurt am Main und soll vor allem die Preise stabil halten.")
mc("Wo hat der Gerichtshof der Europäischen Union seinen Sitz?", ["in Luxemburg", "in Karlsruhe", "in Den Haag", "in Paris"], 0,
   "In Den Haag sitzen internationale Gerichte, die nicht zur EU gehören, z. B. der Internationale Gerichtshof der UN.")
mc("Wie sieht die Flagge der Europäischen Union aus?", ["zwölf goldene Sterne im Kreis auf blauem Grund", "ein roter Adler auf Weiß",
   "27 Sterne auf rotem Grund", "ein blaues Kreuz auf Gelb"], 0,
   "Die Zahl Zwölf steht für Vollkommenheit und Einheit, nicht für die Zahl der Mitglieder.")
tf("Die zwölf Sterne der Europaflagge stehen für die zwölf Gründungsstaaten.", False,
   "Falsch. Es gab sechs Gründungsstaaten. Die Zwölf ist ein Symbol für Vollkommenheit und bleibt unabhängig von der Mitgliederzahl.")
mc("Welche Melodie ist die Europahymne?", ["„Ode an die Freude“ aus Beethovens 9. Sinfonie", "die deutsche Nationalhymne",
   "die Marseillaise", "ein Popsong"], 0, "Die Hymne wird ohne offiziellen Text gespielt.")
short("Wie lautet das Motto der EU? (drei Wörter, deutsch)", ["In Vielfalt geeint", "in Vielfalt geeint"],
      "Das Motto drückt aus, dass die Staaten zusammenarbeiten und dabei ihre Kulturen und Sprachen behalten.")
mc("Woran erinnert der Europatag am 9. Mai?", ["an die Erklärung des französischen Außenministers Robert Schuman von 1950",
   "an das Ende des Dreißigjährigen Krieges", "an den Mauerfall", "an die Gründung der UN"], 0,
   "Schuman schlug vor, die Kohle- und Stahlproduktion Frankreichs und Deutschlands gemeinsam zu verwalten.")
tf("Die Europäische Union erhielt 2012 den Friedensnobelpreis.", True,
   "Richtig. Gewürdigt wurde ihr Beitrag zu Frieden, Versöhnung, Demokratie und Menschenrechten in Europa.")
mc("Welche Bedingungen muss ein Staat erfüllen, um der EU beitreten zu können (Kopenhagener Kriterien)?",
   ["stabile Demokratie und Rechtsstaat, funktionierende Marktwirtschaft und Übernahme des EU-Rechts", "eine Küste am Mittelmeer",
    "eine Monarchie", "mindestens 50 Millionen Einwohner"], 0,
   "Über einen Beitritt müssen alle Mitgliedstaaten einstimmig entscheiden.")
mc("Welcher Staat hat die EU als bisher einziger durch Austritt verlassen?", ["das Vereinigte Königreich", "Norwegen", "die Schweiz",
   "Island"], 0, "Norwegen, die Schweiz und Island waren nie EU-Mitglieder, arbeiten aber eng mit der EU zusammen.")
mc("Was ist eine Europäische Bürgerinitiative?", ["Mindestens eine Million EU-Bürger aus mehreren Staaten können die Kommission "
   "auffordern, einen Gesetzesvorschlag zu prüfen.", "eine Initiative zur Wahl des Bundestages", "eine Partei", "ein Gericht"], 0,
   "Sie ist ein Instrument direkter Beteiligung auf europäischer Ebene.")
tf("Jeder Staatsangehörige eines EU-Landes ist zugleich Unionsbürger.", True,
   "Richtig. Die Unionsbürgerschaft ergänzt die nationale Staatsangehörigkeit, sie ersetzt sie nicht.")
mc("Was bedeutet Subsidiarität in der EU?", ["Die EU soll nur handeln, wenn ein Ziel auf europäischer Ebene besser erreicht werden "
   "kann als durch die Mitgliedstaaten.", "Die EU regelt alles.", "Nur große Staaten dürfen mitbestimmen.", "Die EU zahlt alle Schulden."], 0,
   "So sollen Entscheidungen möglichst bürgernah getroffen werden.")
multi("Welche Herausforderungen werden in der EU immer wieder kontrovers diskutiert?", ["Migration und Asylpolitik", "Klimaschutz und Energie",
      "gemeinsame Sicherheits- und Verteidigungspolitik", "Verteilung der Finanzen", "die Farbe der Europaflagge"], [0, 1, 2, 3],
      "Über die Flagge wird nicht gestritten. Bei den anderen Themen haben die Staaten oft unterschiedliche Interessen.")
mc("Welche Aussage über deutsches Recht und EU-Recht ist richtig?", ["EU-Recht hat in seinem Anwendungsbereich grundsätzlich Vorrang vor nationalem Recht.",
   "EU-Recht gilt in Deutschland nicht.", "Nur Thüringen muss EU-Recht beachten.", "Deutsches Recht ist der EU egal."], 0,
   "Damit EU-Recht überall gleich wirkt, geht es nationalem Recht vor. Das Bundesverfassungsgericht hat sich aber Grenzen vorbehalten.")
mc("Wie viele Sterne hat die Europaflagge?", ["12", "27", "6", "15"], 0, "Es sind immer zwölf Sterne, egal wie viele Mitglieder die EU hat.")
tf("Bei der Europawahl wählen die Bürger in jedem Mitgliedstaat eigene Abgeordnete für das Europäische Parlament.", True,
   "Richtig. Deutschland stellt als bevölkerungsreichster Staat die meisten Abgeordneten.")
mc("Was ist die Eurozone?", ["die Gruppe der EU-Staaten, die den Euro als Währung eingeführt haben", "ein Gebiet ohne Grenzen",
   "ein Freizeitpark", "die Gruppe aller europäischen Staaten"], 0, "Die Euro-Staaten haben eine gemeinsame Geldpolitik durch die EZB.")
free("Welche Bedeutung hat die Europäische Union für dein eigenes Leben? Nenne mindestens zwei Beispiele und bewerte sie.",
     "Ich kann in den Ferien ohne Geldwechsel nach Italien fahren und dort mit dem Handy ohne Zusatzkosten telefonieren. Später könnte "
     "ich mit Erasmus+ im Ausland studieren. Das finde ich gut, weil es viele Möglichkeiten eröffnet.",
     ["Mindestens zwei konkrete Beispiele werden genannt.", "Eine Bewertung ist erkennbar."])
free("Sollte die EU weitere Staaten aufnehmen? Nenne ein Argument dafür und eines dagegen und bilde dir ein Urteil.",
     "Dafür spricht, dass neue Mitglieder Frieden und Demokratie in Europa stärken können. Dagegen spricht, dass Entscheidungen mit "
     "mehr Staaten schwieriger werden. Ich finde, Staaten sollten aufgenommen werden, wenn sie die Bedingungen wirklich erfüllen.",
     ["Ein Pro-Argument ist genannt.", "Ein Kontra-Argument ist genannt.", "Ein begründetes Urteil ist erkennbar."])
mc("Was bedeutet „Brexit“?", ["der Austritt des Vereinigten Königreichs aus der EU", "ein britisches Frühstück",
   "der Beitritt Großbritanniens", "eine Währung"], 0, "Das Wort setzt sich aus „Britain“ und „exit“ (Ausgang) zusammen.")
tf("Die Mitglieder der Europäischen Kommission werden direkt von den Bürgern gewählt.", False,
   "Falsch. Die Kommission wird von den Regierungen vorgeschlagen und muss vom Europäischen Parlament bestätigt werden.")

# ------------------------------------------------------------------ Sozialstaat und sozialer Wandel
topic("sozialstaat")
cloze("Art. 20 Abs. 1 GG: „Die Bundesrepublik Deutschland ist ein demokratischer und ___ Bundesstaat.“", [["sozialer"]],
      "Aus diesem Satz ergibt sich das Sozialstaatsprinzip. Der Staat soll für soziale Sicherheit und Gerechtigkeit sorgen.")
mc("Was ist das Ziel des Sozialstaats?", ["soziale Sicherheit und Gerechtigkeit für alle, besonders für Menschen in Not",
   "dass alle genau gleich viel verdienen", "dass der Staat alle Firmen besitzt", "dass es keine Steuern gibt"], 0,
   "Der Sozialstaat soll Menschen gegen Lebensrisiken wie Krankheit, Arbeitslosigkeit oder Armut im Alter absichern.")
multi("Welche fünf Zweige hat die gesetzliche Sozialversicherung in Deutschland?", ["Krankenversicherung", "Rentenversicherung",
      "Unfallversicherung", "Arbeitslosenversicherung", "Pflegeversicherung", "Haftpflichtversicherung", "Handyversicherung"],
      [0, 1, 2, 3, 4], "Haftpflicht- oder Handyversicherungen sind private Versicherungen und gehören nicht zur Sozialversicherung.")
short("Welcher Reichskanzler führte in den 1880er-Jahren die ersten Sozialversicherungen in Deutschland ein?", ["Bismarck",
      "Otto von Bismarck", "Otto Bismarck"], "Bismarck wollte die Arbeiter absichern und zugleich die Arbeiterbewegung schwächen.")
order("Bringe die Einführung der Sozialversicherungszweige in die richtige zeitliche Reihenfolge.",
      ["Krankenversicherung (1883)", "Unfallversicherung (1884)", "Invaliditäts- und Altersversicherung, heute Rente (1889)",
       "Arbeitslosenversicherung (1927)", "Pflegeversicherung (1995)"],
      "Die Pflegeversicherung ist der jüngste Zweig der Sozialversicherung.")
match("Ordne die Lebensrisiken der passenden Sozialversicherung zu.",
      [["Krankheit", "Krankenversicherung"], ["Alter", "Rentenversicherung"], ["Unfall bei der Arbeit oder auf dem Schulweg", "Unfallversicherung"],
       ["Verlust des Arbeitsplatzes", "Arbeitslosenversicherung"], ["Pflegebedürftigkeit", "Pflegeversicherung"]],
      "Die Sozialversicherung sichert die großen Lebensrisiken ab.")
tf("Schülerinnen und Schüler sind auf dem Schulweg und in der Schule gesetzlich unfallversichert.", True,
   "Richtig. Die gesetzliche Unfallversicherung gilt auch für Kinder in Kitas, Schüler und Studierende.")
mc("Wer bezahlt die Beiträge zur gesetzlichen Unfallversicherung für Arbeitnehmer?", ["allein die Arbeitgeber", "allein die Arbeitnehmer",
   "nur die Rentner", "die Europäische Union"], 0,
   "Bei Kranken-, Renten-, Arbeitslosen- und Pflegeversicherung teilen sich Arbeitnehmer und Arbeitgeber die Beiträge weitgehend.")
short("Wie nennt man das Prinzip, nach dem die Starken die Schwachen unterstützen und alle füreinander einstehen?",
      ["Solidaritätsprinzip", "Solidarprinzip", "Solidarität", "das Solidaritätsprinzip"],
      "In der gesetzlichen Krankenversicherung zahlen Gutverdienende höhere Beiträge, bekommen aber dieselben medizinischen Leistungen.")
match("Ordne die Prinzipien der sozialen Sicherung zu.",
      [["Versicherungsprinzip", "Leistungen gibt es für vorher gezahlte Beiträge."],
       ["Versorgungsprinzip", "Leistungen für besondere Opfer oder Dienste, bezahlt aus Steuern"],
       ["Fürsorgeprinzip", "Hilfe bei Bedürftigkeit, unabhängig von früheren Beiträgen"],
       ["Subsidiaritätsprinzip", "Zuerst hilft man sich selbst und die Familie, dann der Staat."]],
      "Der deutsche Sozialstaat kombiniert alle diese Prinzipien.")
mc("Was bedeutet das Subsidiaritätsprinzip im Sozialstaat?", ["Der Staat hilft erst, wenn sich jemand nicht selbst oder mit Hilfe der Familie helfen kann.",
   "Der Staat zahlt immer zuerst.", "Nur Reiche bekommen Hilfe.", "Jeder bekommt gleich viel Geld."], 0,
   "Hilfe zur Selbsthilfe hat Vorrang vor staatlicher Unterstützung.")
short("Wie nennt man das Verfahren, bei dem die heutigen Beitragszahler die Renten der heutigen Rentner finanzieren?",
      ["Generationenvertrag", "Umlageverfahren", "der Generationenvertrag", "das Umlageverfahren"],
      "Die Beiträge werden nicht angespart, sondern sofort an die Rentner ausgezahlt.")
mc("Warum gerät die gesetzliche Rentenversicherung durch den demografischen Wandel unter Druck?",
   ["Es gibt immer mehr ältere Menschen im Verhältnis zu den Beitragszahlern.", "Weil es zu viele Kinder gibt.",
    "Weil niemand mehr arbeitet.", "Weil Renten verboten werden."], 0,
   "Steigende Lebenserwartung und weniger Geburten verschieben das Verhältnis zwischen Jung und Alt.")
short("Wie nennt man die Veränderung der Altersstruktur einer Bevölkerung, z. B. durch weniger Geburten und höhere Lebenserwartung?",
      ["demografischer Wandel", "demographischer Wandel", "der demografische Wandel"],
      "Die Bevölkerungspyramide Deutschlands ähnelt heute eher einer Urne als einer Pyramide.")
mc("Welche Form hat die Bevölkerungsgrafik (Alterspyramide) Deutschlands heute eher?", ["Urne (oben breiter als unten)",
   "klassische Pyramide mit breitem Fuß", "Glocke mit sehr vielen Kindern", "Kreis"], 0,
   "Es gibt viele Menschen mittleren und höheren Alters und vergleichsweise wenige Kinder.")
mc("Was ist soziale Ungleichheit?", ["die ungleiche Verteilung von z. B. Einkommen, Vermögen, Bildung und Chancen in einer Gesellschaft",
   "dass Menschen unterschiedliche Hobbys haben", "dass es verschiedene Schuhgrößen gibt", "dass Menschen unterschiedlich groß sind"], 0,
   "Soziale Ungleichheit betrifft Güter und Chancen, die in einer Gesellschaft als wertvoll gelten.")
match("Ordne die Armutsbegriffe zu.",
      [["absolute Armut", "Menschen fehlt das Nötigste zum Überleben, z. B. Nahrung und sauberes Wasser."],
       ["relative Armut", "Menschen haben deutlich weniger als der Durchschnitt in ihrer Gesellschaft."]],
      "In Deutschland spricht man meist von relativer Armut bzw. Armutsgefährdung.")
mc("Wann gilt jemand in der EU-Statistik als armutsgefährdet?", ["wenn sein Einkommen unter 60 Prozent des mittleren Einkommens liegt",
   "wenn er kein Auto besitzt", "wenn er unter 18 ist", "wenn er zur Miete wohnt"], 0,
   "Gemeint ist das bedarfsgewichtete Nettoeinkommen im Vergleich zum Median der Bevölkerung.")
multi("Welche Gruppen sind in Deutschland statistisch besonders häufig armutsgefährdet?", ["Alleinerziehende", "Arbeitslose",
      "Familien mit vielen Kindern", "Menschen mit sehr hohem Einkommen"], [0, 1, 2],
      "Menschen mit hohem Einkommen sind per Definition nicht armutsgefährdet.")
mc("Welche staatliche Leistung bekommen Eltern in Deutschland für ihre Kinder, unabhängig vom Einkommen?", ["Kindergeld", "Rente",
   "Arbeitslosengeld", "Wohngeld"], 0, "Kindergeld wird in der Regel bis zum 18. Geburtstag gezahlt, in Ausbildung oder Studium auch länger.")
short("Wie heißt die staatliche Förderung für Schüler (in bestimmten Fällen) und Studierende nach dem Bundesausbildungsförderungsgesetz?",
      ["BAföG", "Bafög", "BAfoeG", "Bafoeg"],
      "Beim Studium ist BAföG zur Hälfte ein Zuschuss und zur Hälfte ein zinsloses Darlehen.")
match("Ordne den Sozialleistungen ihren Zweck zu.",
      [["Kindergeld", "Unterstützung von Familien mit Kindern"], ["Wohngeld", "Zuschuss zur Miete bei geringem Einkommen"],
       ["Elterngeld", "Ausgleich für Einkommen, wenn Eltern ihr Baby betreuen"], ["BAföG", "Förderung der Ausbildung"]],
      "Diese Leistungen werden vor allem aus Steuern bezahlt.")
mc("Wer bekommt Arbeitslosengeld (I)?", ["wer vorher eine bestimmte Zeit versicherungspflichtig gearbeitet hat und arbeitslos wird",
   "jeder Mensch ab Geburt", "nur Beamte", "nur Rentner"], 0,
   "Arbeitslosengeld ist eine Versicherungsleistung. Wer keinen Anspruch (mehr) hat und bedürftig ist, bekommt Grundsicherung.")
tf("Die Grundsicherung für Arbeitsuchende soll das Existenzminimum sichern, wenn Menschen ihren Lebensunterhalt nicht selbst bestreiten können.", True,
   "Richtig. Sie wird aus Steuern finanziert und folgt dem Fürsorgeprinzip.")
mc("Was ist das „soziokulturelle Existenzminimum“?", ["das, was man neben Essen und Wohnen für eine bescheidene Teilhabe am gesellschaftlichen Leben braucht",
   "ein Luxusurlaub", "ein Mindestalter", "ein Höchstlohn"], 0,
   "Das Bundesverfassungsgericht leitet es aus der Menschenwürde und dem Sozialstaatsprinzip ab.")
short("Wie heißt die Wirtschaftsordnung der Bundesrepublik, die freien Markt mit sozialem Ausgleich verbindet?", ["soziale Marktwirtschaft",
      "Soziale Marktwirtschaft", "die soziale Marktwirtschaft"],
      "Als Vater der sozialen Marktwirtschaft gilt Ludwig Erhard, Wirtschaftsminister und später Bundeskanzler.")
mc("Wer gilt als „Vater der sozialen Marktwirtschaft“?", ["Ludwig Erhard", "Otto von Bismarck", "Karl Marx", "Konrad Zuse"], 0,
   "Ludwig Erhard prägte als Wirtschaftsminister die Wirtschaftspolitik der jungen Bundesrepublik.")
tf("In Deutschland gibt es einen gesetzlichen Mindestlohn.", True,
   "Richtig. Seit 2015 gibt es einen allgemeinen gesetzlichen Mindestlohn. Seine Höhe wird regelmäßig angepasst.")
mc("Was bedeutet eine progressive Einkommensteuer?", ["Wer mehr verdient, zahlt einen höheren Prozentsatz an Steuern.",
   "Alle zahlen genau denselben Betrag.", "Nur Arme zahlen Steuern.", "Die Steuer sinkt mit steigendem Einkommen."], 0,
   "Die Steuerprogression ist ein Instrument der Umverteilung im Sozialstaat.")
short("Wie nennt man es, wenn der Staat über Steuern und Sozialleistungen Einkommen von Wohlhabenderen zu Bedürftigeren verschiebt?",
      ["Umverteilung", "die Umverteilung", "Einkommensumverteilung"],
      "Wie stark umverteilt werden soll, ist politisch umstritten.")
mc("Welcher Bereich ist der größte Ausgabenposten im deutschen Sozialbudget?", ["Alterssicherung (Renten und Pensionen)",
   "Schulbücher", "Sportvereine", "Feuerwerk"], 0, "Den zweitgrößten Bereich bilden die Ausgaben für Gesundheit.")
mc("Was versteht man unter sozialem Wandel?", ["langfristige Veränderungen in der Gesellschaft, z. B. in Familie, Arbeit und Altersstruktur",
   "das Wechseln einer Schulklasse", "eine Wanderung", "einen Regierungswechsel an einem Tag"], 0,
   "Beispiele sind Digitalisierung, Alterung der Gesellschaft, Zuwanderung und neue Familienformen.")
multi("Welche Entwicklungen sind Beispiele für sozialen Wandel in Deutschland?", ["mehr Single-Haushalte", "Digitalisierung der Arbeitswelt",
      "höhere Lebenserwartung", "mehr Vielfalt der Familienformen", "Abschaffung der Schulpflicht"], [0, 1, 2, 3],
      "Die Schulpflicht besteht weiterhin.")
mc("Was ist ein typisches Merkmal der Arbeitswelt im Wandel?", ["Viele Tätigkeiten werden digitalisiert und neue Berufe entstehen.",
   "Es gibt keine Maschinen mehr.", "Alle arbeiten in der Landwirtschaft.", "Niemand braucht mehr Ausbildung."], 0,
   "Lebenslanges Lernen wird wichtiger, weil sich Anforderungen schnell ändern.")
tf("Heute arbeiten in Deutschland die meisten Erwerbstätigen im Dienstleistungsbereich.", True,
   "Richtig. Früher arbeiteten die meisten Menschen in der Landwirtschaft, später in der Industrie. Heute dominiert der Dienstleistungssektor.")
match("Ordne die Wirtschaftssektoren zu.",
      [["primärer Sektor", "Landwirtschaft und Rohstoffgewinnung"], ["sekundärer Sektor", "Industrie und Handwerk"],
       ["tertiärer Sektor", "Dienstleistungen"]],
      "Den Wandel von der Agrar- über die Industrie- zur Dienstleistungsgesellschaft nennt man Strukturwandel.")
mc("Was bedeutet Chancengleichheit in der Bildung?", ["Alle sollen unabhängig von der Herkunft ihrer Eltern die gleichen Bildungschancen haben.",
   "Alle bekommen dieselben Noten.", "Nur Kinder reicher Eltern gehen aufs Gymnasium.", "Alle müssen denselben Beruf lernen."], 0,
   "Studien zeigen, dass der Bildungserfolg in Deutschland noch stark vom Elternhaus abhängt.")
mc("Welche Organisationen helfen neben dem Staat Menschen in Not (freie Wohlfahrtspflege)?", ["z. B. Caritas, Diakonie, Arbeiterwohlfahrt und Rotes Kreuz",
   "nur die Bundeswehr", "nur Banken", "nur Fußballvereine"], 0,
   "Diese Verbände betreiben z. B. Kindergärten, Pflegeheime und Beratungsstellen. Das entspricht dem Subsidiaritätsprinzip.")
tf("Der Sozialstaat wird überwiegend aus Sozialversicherungsbeiträgen und Steuern finanziert.", True,
   "Richtig. Beiträge finanzieren die Sozialversicherungen, Steuern z. B. Kindergeld oder Grundsicherung.")
mc("Ein Ziel des Sozialstaats ist, dass Menschen am Leben in der Gesellschaft teilhaben können. Welche Maßnahme dient direkt der Teilhabe von Kindern "
   "aus Familien mit wenig Geld?", ["Leistungen für Bildung und Teilhabe, z. B. Zuschüsse für Klassenfahrten und Schulmaterial",
   "höhere Preise für Schulbücher", "Abschaffung der Schulbusse", "Eintrittsgelder für Schulen"], 0,
   "Das sogenannte Bildungs- und Teilhabepaket unterstützt Kinder aus Familien mit geringem Einkommen.")
mc("Was ist ein Interessenkonflikt bei der Zukunft der Rente?", ["Jüngere wollen niedrige Beiträge, Ältere wollen ausreichende Renten.",
   "Alle wollen genau dasselbe.", "Rentner zahlen die höchsten Beiträge.", "Es gibt keinen Konflikt."], 0,
   "Diskutierte Lösungen sind z. B. ein späteres Rentenalter, höhere Beiträge, mehr Steuerzuschüsse oder private Vorsorge.")
multi("Welche Vorschläge werden in der politischen Debatte zur Sicherung der Renten genannt?", ["längere Lebensarbeitszeit",
      "mehr private oder betriebliche Vorsorge", "höhere Beiträge oder Steuerzuschüsse", "mehr Erwerbstätigkeit, z. B. durch Zuwanderung",
      "Abschaffung aller Renten"], [0, 1, 2, 3],
      "Jeder dieser Vorschläge hat Vor- und Nachteile und wird von Interessengruppen unterschiedlich bewertet.")
tf("Die Krankenversicherung ist in Deutschland für fast alle Menschen Pflicht, entweder gesetzlich oder privat.", True,
   "Richtig. Seit 2009 gibt es eine allgemeine Krankenversicherungspflicht.")
mc("Welche Folge kann Kinderarmut für Kinder haben?", ["geringere Chancen bei Bildung, Gesundheit und Freizeitaktivitäten",
   "mehr Taschengeld", "bessere Noten automatisch", "keine Folgen"], 0,
   "Deshalb gilt die Bekämpfung von Kinderarmut als wichtige Aufgabe des Sozialstaats.")
free("Ist es gerecht, dass Menschen mit hohem Einkommen einen höheren Steuersatz zahlen als Menschen mit niedrigem Einkommen? Begründe.",
     "Ich finde das gerecht, weil starke Schultern mehr tragen können und der Staat damit Schulen und soziale Leistungen für alle "
     "bezahlt. Man darf Leistung aber nicht so stark belasten, dass sich Arbeit nicht mehr lohnt.",
     ["Eine Position ist erkennbar.", "Sie wird begründet.", "Ein Gegenargument wird berücksichtigt."])
free("Wie wirkt sich der demografische Wandel auf deine Generation aus? Nenne zwei mögliche Folgen.",
     "Meine Generation muss vermutlich höhere Beiträge zahlen und länger arbeiten, weil es mehr Rentner gibt. Gleichzeitig werden "
     "Fachkräfte gesucht, sodass junge Menschen gute Chancen auf dem Arbeitsmarkt haben.",
     ["Zwei Folgen werden genannt.", "Die Folgen sind nachvollziehbar mit dem demografischen Wandel verknüpft."], meinung=False)
mc("Was gehört NICHT zu den Leistungen des Sozialstaats?", ["ein kostenloses neues Auto für jeden", "Rente im Alter",
   "Krankenversicherung", "Kindergeld"], 0, "Der Sozialstaat sichert Grundbedürfnisse und Lebensrisiken ab, keine Luxusgüter.")
mc("Was ist mit „Bürgerversicherung“ und „Kopfpauschale“ in der Debatte um die Krankenversicherung gemeint?",
   ["zwei unterschiedliche Vorschläge zur Finanzierung der Krankenversicherung", "zwei Krankenhäuser", "zwei Parteien", "zwei Medikamente"], 0,
   "Bei solchen Vorschlägen vertreten Interessengruppen unterschiedliche Vorstellungen über die Zukunft des Sozialsystems.")
tf("Beamte zahlen nicht in die gesetzliche Rentenversicherung ein, sondern erhalten eine Pension vom Staat.", True,
   "Richtig. Die Beamtenversorgung folgt dem Versorgungsprinzip und wird aus Steuern bezahlt.")
mc("Wie heißt die Bundesbehörde, die u. a. Arbeitslosengeld auszahlt und bei der Jobsuche hilft?", ["Bundesagentur für Arbeit",
   "Bundesamt für Verfassungsschutz", "Bundesrechnungshof", "Bundeskartellamt"], 0,
   "Vor Ort sind die Agenturen für Arbeit und die Jobcenter Ansprechpartner. Sie bieten auch Berufsberatung für Schüler an.")

# ------------------------------------------------------------------ Sozialisation, Identität und soziale Rollen
topic("sozialisation")
short("Wie nennt man den Prozess, in dem ein Mensch in die Normen, Werte und Rollen seiner Gesellschaft hineinwächst?", ["Sozialisation", "soziale Sozialisation"],
      "Sozialisation ist das lebenslange Hineinwachsen in eine Gesellschaft: Man lernt Normen, Werte, Sprache und Rollen und entwickelt dabei zugleich die eigene Persönlichkeit.",
      "Das Wort kommt von „sozial“.")
mc("Wie lässt sich die Soziologie als Wissenschaft am besten kennzeichnen?", ["Sie untersucht das Zusammenleben von Menschen, soziales Handeln und gesellschaftliche Strukturen.",
   "Sie erforscht ausschließlich die Seele des einzelnen Menschen.", "Sie erforscht die Entstehung von Gesteinen.", "Sie verfasst die Gesetze des Staates."], 0,
   "Soziologie ist eine Sozialwissenschaft, die soziales Handeln, Gruppen, Institutionen und Gesellschaft empirisch und theoretisch untersucht. Das Innenleben des Einzelnen ist eher Gegenstand der Psychologie.")
mc("Welche Sozialisationsinstanz prägt Kinder in den ersten Lebensjahren in der Regel am stärksten?", ["die Familie", "der Betrieb", "das Militär", "die Universität"], 0,
   "Die Familie ist die Instanz der primären Sozialisation. Hier lernt das Kind Sprache, Grundwerte und erste Verhaltensregeln.")
match("Ordne die Sozialisationsphasen ihrer Beschreibung zu.",
      [["primäre Sozialisation", "frühe Prägung in der Familie"], ["sekundäre Sozialisation", "Einflüsse von Schule und Gleichaltrigen"],
       ["tertiäre Sozialisation", "Anpassung im Erwachsenenalter, z. B. an Beruf und Ruhestand"]],
      "Die Einteilung ist ein Hilfsmittel; die Phasen gehen ineinander über und Sozialisation endet nie ganz.")
multi("Welche der folgenden Gruppen gelten als Sozialisationsinstanzen?", ["Familie", "Schule", "Peer Group (Gleichaltrige)", "Medien", "ein Sonnenaufgang"],
      [0, 1, 2, 3], "Zu den klassischen Instanzen zählen Familie, Schule, Peer Group und Medien. Ein Naturereignis ist keine soziale Instanz.")
mc("Was versteht man unter einer Peer Group?", ["eine Gruppe Gleichaltriger oder Gleichgestellter, die sich gegenseitig stark beeinflusst",
   "eine Gruppe von Lehrkräften", "eine staatliche Behörde für Jugendfragen", "die Verwandten väterlicherseits"], 0,
   "In der Jugend gewinnt die Peer Group an Gewicht: Freunde prägen Kleidung, Sprache, Musikgeschmack und Einstellungen.")
tf("Sozialisation endet mit dem Eintritt ins Erwachsenenalter.", False,
   "Falsch. Sozialisation dauert ein Leben lang, z. B. beim Berufseinstieg, bei der Familiengründung oder im Ruhestand.")
cloze("Die Familie gilt als Instanz der ___ Sozialisation, die Schule und die Peer Group werden der ___ Sozialisation zugeordnet.",
      [["primären", "primäre", "primar", "primaeren"], ["sekundären", "sekundäre", "sekundar", "sekundaeren"]],
      "Primär bedeutet „zuerst“, sekundär „danach“.")
mc("Was bezeichnet der Begriff „Identität“ in der Soziologie und Psychologie?", ["das Bild, das ein Mensch von sich selbst hat: Wer bin ich und wohin gehöre ich?",
   "den Ausweis, den man bei Behörden vorzeigt", "die Staatsangehörigkeit", "die Körpergröße und das Gewicht"], 0,
   "Identität meint das Selbstbild eines Menschen, das sich im Austausch mit anderen entwickelt und verändern kann.")
mc("Wer unterschied bei der Identität zwischen „I“ und „Me“?", ["George Herbert Mead", "Karl Marx", "Max Weber", "Niklas Luhmann"], 0,
   "Der amerikanische Sozialpsychologe Mead beschrieb das „Me“ als verinnerlichte Erwartungen der anderen und das „I“ als spontane, eigenständige Antwort darauf.")
mc("Was versteht Erving Goffman unter „Rollendistanz“?", ["die Fähigkeit, sich von den Erwartungen an die eigene Rolle zu lösen und sie reflektiert zu spielen",
   "den räumlichen Abstand zwischen zwei Personen", "das Verweigern jeder Rolle", "die Entfernung zwischen Wohnort und Arbeitsplatz"], 0,
   "Rollendistanz zeigt, dass Menschen Rollen nicht nur ausführen, sondern sie auch bewusst gestalten können.")
match("Ordne die Begriffe der Rollentheorie zu.",
      [["Rollenerwartung", "Was andere von der Trägerin oder dem Träger einer Rolle erwarten"],
       ["Intrarollenkonflikt", "Widerspruch innerhalb einer einzigen Rolle"],
       ["Interrollenkonflikt", "Widerspruch zwischen zwei Rollen derselben Person"],
       ["Rollenübernahme", "sich in die Sichtweise eines anderen hineinversetzen"]],
      "Rollen sind Bündel von Verhaltenserwartungen. Konflikte entstehen, wenn Erwartungen sich widersprechen.")
mc("Mia ist Schulsprecherin und zugleich Torhüterin im Verein. Wegen eines Spiels fehlt sie bei einer wichtigen Schülerratssitzung. Welche Art von Konflikt liegt vor?",
   ["Interrollenkonflikt", "Intrarollenkonflikt", "Generationenkonflikt", "kein Konflikt, da Rollen sich nie widersprechen"], 0,
   "Zwei unterschiedliche Rollen (Schulsprecherin und Spielerin) stellen gleichzeitig Anforderungen: ein Interrollenkonflikt.")
mc("Eine Lehrerin soll laut Erwartung fair zu allen sein, aber auch die Klasse zu guten Noten führen und zugleich jeden einzelnen schonen. Welcher Konflikt liegt vor?",
   ["Intrarollenkonflikt", "Interrollenkonflikt", "Rollenwechsel", "Statusgewinn"], 0,
   "Die widersprüchlichen Erwartungen betreffen eine einzige Rolle. Man nennt das Intrarollenkonflikt.")
short("Wie nennt man verbindliche Verhaltensregeln einer Gesellschaft, deren Verletzung sanktioniert werden kann?", ["Normen", "soziale Normen", "Norm"],
      "Normen legen fest, was in einer Gesellschaft erwartet wird. Sanktionen reichen von Missbilligung bis zur Strafe.",
      "Das Wort beginnt mit N.")
mc("Was ist eine Sanktion im soziologischen Sinn?", ["eine Reaktion der Gruppe auf normgerechtes oder normabweichendes Verhalten, z. B. Lob oder Strafe",
   "ausschließlich eine Geldstrafe", "ein Gesetz des Bundestages", "ein Vertrag zwischen Staaten"], 0,
   "Sanktionen können positiv (Belohnung, Anerkennung) oder negativ (Tadel, Ausschluss, Strafe) sein.")
tf("Sanktionen können auch positiv sein, z. B. Lob oder eine Auszeichnung.", True,
   "Richtig. Soziale Kontrolle arbeitet mit positiven und negativen Sanktionen.")
mc("Welche Aussage über Werte trifft zu?", ["Werte sind allgemeine Vorstellungen davon, was wünschenswert ist, z. B. Freiheit oder Gerechtigkeit.",
   "Werte sind einklagbare Rechtsvorschriften.", "Werte sind immer weltweit gleich.", "Werte betreffen nur den Geldwert."], 0,
   "Werte sind Orientierungsmaßstäbe, aus denen Normen abgeleitet werden. Sie unterscheiden sich zwischen Gesellschaften und verändern sich.")
mc("Welcher Psychologe entwarf ein Stufenmodell der psychosozialen Entwicklung mit acht Krisen, darunter „Identität gegen Identitätsdiffusion“?",
   ["Erik H. Erikson", "Jean Piaget", "Lawrence Kohlberg", "Stanley Milgram"], 0,
   "Eriksons Modell beschreibt, welche Entwicklungsaufgabe in welcher Lebensphase im Vordergrund steht. Die Jugendphase ist bei ihm die Zeit der Identitätsfindung.")
mc("Wofür ist Jean Piaget vor allem bekannt?", ["für ein Modell der kognitiven Entwicklung des Kindes in Stufen", "für Experimente zum Gehorsam gegenüber Autoritäten",
   "für eine Theorie der Weltgesellschaft", "für die Einführung der Sozialversicherung"], 0,
   "Piaget unterschied u. a. die sensomotorische, präoperationale, konkret-operationale und formal-operationale Stufe.")
mc("Welche Entwicklung beschreibt Lawrence Kohlberg?", ["die Entwicklung des moralischen Urteilens in Stufen", "die Entwicklung der Sprache", "die Entstehung von Staaten",
   "die Verteilung des Einkommens"], 0,
   "Kohlberg unterschied präkonventionelle, konventionelle und postkonventionelle Moral. Beispiele werden meist über Dilemma-Geschichten geprüft.")
match("Ordne die Forscher ihrem Schwerpunkt zu.",
      [["Piaget", "kognitive Entwicklung"], ["Kohlberg", "moralische Entwicklung"], ["Erikson", "psychosoziale Entwicklung (Identität)"],
       ["Mead", "Identität durch Rollenübernahme"]],
      "Alle vier prägen bis heute die Sozialisations- und Entwicklungstheorie.")
order("Bringe die Entwicklungsstufen nach Piaget in die zeitliche Reihenfolge.",
      ["sensomotorische Stufe", "präoperationale Stufe", "konkret-operationale Stufe", "formal-operationale Stufe"],
      "Die Stufen bauen aufeinander auf, vom Handeln mit den Sinnen bis zum abstrakten Denken im Jugendalter.")
order("Ordne die Stufen der Moralentwicklung nach Kohlberg von früh nach spät.",
      ["präkonventionelle Ebene (Strafe und Belohnung)", "konventionelle Ebene (Erwartungen der Gruppe, Gesetze)", "postkonventionelle Ebene (selbst gewählte ethische Prinzipien)"],
      "Auf der postkonventionellen Ebene begründen Menschen ihr Handeln mit allgemeinen Prinzipien wie Gerechtigkeit oder Menschenrechten.")
mc("Was wollte Stanley Milgram mit seinem Experiment der 1960er-Jahre untersuchen?", ["wie weit Menschen autoritären Anweisungen gehorchen, auch wenn sie anderen Schmerz zufügen sollen",
   "wie Kinder Sprache lernen", "wie Gruppen Wahlen entscheiden", "wie sich Einkommen verteilt"], 0,
   "Viele Versuchspersonen verabreichten (vermeintlich) starke Stromstöße, weil eine Autorität es verlangte. Das Experiment gilt wegen der Belastung der Teilnehmenden als ethisch umstritten.")
mc("Was zeigte das Asch-Experiment zum Konformitätsdruck?", ["Viele Menschen schlossen sich einem offensichtlich falschen Gruppenurteil an.",
   "Alle Versuchspersonen widersprachen sofort der Gruppe.", "Gruppen entscheiden immer richtig.", "Menschen lernen nur durch Belohnung."], 0,
   "Solomon Asch ließ Linienlängen vergleichen. Obwohl die richtige Lösung klar war, passte sich ein erheblicher Teil der Probanden der falschen Mehrheit an.")
tf("Das Stanford-Prison-Experiment wird heute wegen methodischer und ethischer Mängel stark kritisiert.", True,
   "Richtig. Kritisiert werden u. a. fehlende Kontrolle, Beeinflussung der Wärter durch die Versuchsleitung und die Belastung der Teilnehmenden.")
short("Wie heißt der Wissenschaftler, der das Gehorsamsexperiment mit den vermeintlichen Stromstößen durchführte?", ["Milgram", "Stanley Milgram"],
      "Stanley Milgram führte die Versuche ab 1961 an der Yale-Universität durch.")
mc("Was bedeutet Konformität?", ["die Anpassung des eigenen Verhaltens oder Urteils an Erwartungen einer Gruppe", "die bewusste Verweigerung jeder Regel", "ein Gesetz über die Gleichstellung",
   "eine besondere Form der Wahl"], 0,
   "Konformität kann Zusammenleben erleichtern, kann aber auch dazu führen, dass Einzelne gegen die eigene Überzeugung handeln.")
mc("Was bezeichnet man als Devianz?", ["Abweichung von geltenden gesellschaftlichen Normen", "die Zustimmung zu allen Regeln", "ein Wahlsystem", "eine Form der Familie"], 0,
   "Was als abweichend gilt, hängt von Zeit und Gesellschaft ab. Nicht jede Devianz ist strafbar.")
mc("Welche Bedeutung hat das Aufwachsen im Zeitalter der Digitalität für die Sozialisation?", ["Soziale Netzwerke und Messenger werden zu zusätzlichen Räumen für Kontakt, Selbstdarstellung und Orientierung.",
   "Digitale Medien haben keinerlei Einfluss auf Jugendliche.", "Die Familie verliert dadurch ihre gesamte Bedeutung.", "Es gibt keine Chancen, nur Risiken."], 0,
   "Digitale Medien bieten Chancen wie Vernetzung und Information, bergen aber Risiken wie Vergleichsdruck, Cybermobbing und Desinformation.")
multi("Welche Risiken werden mit der digitalen Sozialisation Jugendlicher diskutiert?", ["Vergleichsdruck durch idealisierte Selbstdarstellung", "Cybermobbing",
      "Weitergabe von Desinformation", "Gefahr, übermäßig viel Zeit am Bildschirm zu verbringen", "automatische Verbesserung aller Schulnoten"], [0, 1, 2, 3],
      "Die letzte Option ist keine nachgewiesene Folge. Digitale Medien haben Chancen und Risiken; entscheidend ist der kompetente Umgang (Medienkompetenz).")
mc("Was versteht man unter „Medienkompetenz“?", ["Medien sachgerecht, kritisch und verantwortungsvoll zu nutzen und zu gestalten", "möglichst viele Geräte zu besitzen",
   "alle Medien zu meiden", "den Beruf Journalist auszuüben"], 0,
   "Medienkompetenz umfasst Wissen, Bewerten und verantwortliches Handeln. Sie wird in Schule und Familie gefördert.")
mc("Welcher Unterschied besteht zwischen Sozialisation und Erziehung?", ["Erziehung ist bewusste, zielgerichtete Beeinflussung; Sozialisation umfasst auch unbeabsichtigte Prägung.",
   "Es gibt keinen Unterschied, beide Begriffe sind identisch.", "Sozialisation geschieht nur in der Schule.", "Erziehung geschieht nur im Erwachsenenalter."], 0,
   "Vieles lernen Kinder durch Beobachtung und Nachahmung, ohne dass jemand es bewusst beabsichtigt. Das gehört zur Sozialisation, nicht nur zur Erziehung.")
mc("Welchen Wandel zeigt die Rolle der Familie als Sozialisationsinstanz in den letzten Jahrzehnten?", ["Neben der Kernfamilie gibt es mehr Patchwork-, Ein-Eltern- und Regenbogenfamilien.",
   "Es gibt heute nur noch Großfamilien in einem Haushalt.", "Die Familie ist verboten worden.", "Alle Familien sind kinderlos."], 0,
   "Familienformen sind vielfältiger geworden. Zugleich übernehmen Kitas, Ganztagsschulen und Medien mehr Aufgaben der Sozialisation.")
mc("Was bedeutet der Begriff „Geschlechterrolle“?", ["gesellschaftliche Erwartungen an Verhalten und Eigenschaften, die an das Geschlecht geknüpft werden",
   "das biologische Geschlecht eines Menschen", "ein Theaterstück", "ein Gesetz über Wahlen"], 0,
   "Geschlechterrollen werden sozialisiert und können sich wandeln. Das Grundgesetz verlangt in Art. 3 die Gleichberechtigung von Frauen und Männern.")
mc("Was ist mit „Intersektionalität“ gemeint (erhöhtes Niveau)?", ["Das Zusammenwirken mehrerer Merkmale wie Geschlecht, Herkunft oder Klasse, die gemeinsam Benachteiligung oder Privilegien prägen.",
   "eine Kreuzung von zwei Straßen", "die Teilung eines Staates", "ein Verfahren der Bundestagswahl"], 0,
   "Der Begriff geht auf Kimberlé Crenshaw zurück. Er macht deutlich, dass sich Diskriminierungsformen überschneiden können.")
mc("Worin unterscheiden sich Sozialisationsbedingungen in offenen und geschlossenen Gesellschaften typischerweise?", ["In offenen Gesellschaften gibt es mehr Wahlmöglichkeiten und Meinungsvielfalt; in geschlossenen werden Werte stärker staatlich vorgegeben.",
   "In offenen Gesellschaften gibt es keine Regeln.", "In geschlossenen Gesellschaften gibt es mehr freie Medien.", "Es gibt keine Unterschiede."], 0,
   "Offene Gesellschaften sind pluralistisch, mit Meinungs- und Pressefreiheit. In geschlossenen Systemen werden Schule und Medien oft stärker zur Vermittlung staatlicher Ideologie genutzt.")
tf("Die Shell-Jugendstudie untersucht regelmäßig Einstellungen und Wertvorstellungen von Jugendlichen in Deutschland.", True,
   "Richtig. Sie ist eine große repräsentative Studie zu Lebenslagen, Werten und politischen Einstellungen junger Menschen.")
mc("Was ist der „Thüringen-Monitor“?", ["eine regelmäßige Untersuchung zu politischen Einstellungen und politischer Kultur in Thüringen", "eine Wetterkarte", "ein Bildschirm im Landtag",
   "ein Gesetzentwurf"], 0,
   "Der Thüringen-Monitor erhebt Meinungen der Bevölkerung zu Demokratie, Politik und Gesellschaft und wird im Auftrag der Landesregierung veröffentlicht.")
mc("Was bezeichnet man als „politische Sozialisation“?", ["den Prozess, in dem Menschen politische Einstellungen, Werte und Verhaltensweisen erwerben", "die Wahl des Bundespräsidenten",
   "die Gründung einer Partei", "die Arbeit des Landtags"], 0,
   "Politische Sozialisation findet in Familie, Schule, Peer Group und Medien statt. Eltern prägen oft die ersten politischen Orientierungen.")
mc("Welche politische Entscheidung wirkt unmittelbar auf die Sozialisation von Kindern?", ["die gesetzliche Schulpflicht", "die Höhe der Zölle für Stahl", "die Zahl der Bundestagswahlkreise",
   "der Zinssatz der Zentralbank"], 0,
   "Mit der Schulpflicht legt der Staat fest, dass alle Kinder in einer wichtigen Sozialisationsinstanz aufwachsen.")
cloze("Der Soziologe George Herbert ___ beschrieb Identität als Ergebnis von ___ (sich in die Sicht anderer hineinversetzen).",
      [["Mead"], ["Rollenübernahme", "Rollenuebernahme", "Perspektivübernahme", "Perspektivuebernahme"]],
      "Durch die Übernahme der Rolle des „generalisierten Anderen“ lernt das Kind, die Erwartungen der Gesellschaft zu verstehen.")
tf("Geschlossene Gesellschaften zeichnen sich durch Meinungs- und Pressefreiheit aus.", False,
   "Falsch. Das ist ein Kennzeichen offener Gesellschaften.")
mc("Welche Aussage über Rollen ist richtig?", ["Menschen übernehmen im Laufe des Tages mehrere Rollen, z. B. Schülerin, Freundin, Tochter.", "Jeder Mensch hat genau eine Rolle.",
   "Rollen sind unveränderlich.", "Rollen gibt es nur im Theater."], 0,
   "Das Rollenbündel einer Person ändert sich mit der Lebensphase und mit dem sozialen Umfeld.")
short("Wie nennt man die Gesamtheit der Rollen, die eine Person innehat?", ["Rollenset", "Rollenbündel", "Rollensatz", "Rollenensemble"],
      "Der Begriff Rollenset geht auf den Soziologen Robert K. Merton zurück. Jede Position ist mit einem Bündel von Rollen verbunden.", exact=False)
free("Beschreibe, welche Sozialisationsinstanz deine Einstellungen zur Politik bisher am stärksten geprägt hat, und begründe deine Einschätzung.",
     "Bei mir hat vor allem die Familie geprägt, weil wir am Tisch oft über Nachrichten sprechen. Seit der Oberstufe wächst der Einfluss von Schule und Freundeskreis, weil wir dort andere Meinungen hören.",
     ["Mindestens eine Sozialisationsinstanz wird genannt.", "Die Einschätzung wird mit einem Beispiel begründet.", "Andere Einflüsse werden mindestens kurz berücksichtigt."])
free("Erörtere, ob soziale Medien die Identitätsbildung Jugendlicher eher fördern oder eher erschweren.",
     "Soziale Medien können helfen, Gleichgesinnte zu finden und sich auszuprobieren. Sie erschweren aber die Identitätsbildung, wenn sie zum ständigen Vergleich mit perfekt inszenierten Profilen führen.",
     ["Eine Chance und ein Risiko werden genannt.", "Es wird ein begründetes Gesamturteil formuliert."])

# ------------------------------------------------------------------ Sozialer Wandel und Transformation moderner Gesellschaften
topic("sozialer_wandel")
short("Wie nennt man tiefgreifende und dauerhafte Veränderungen der Struktur einer Gesellschaft, z. B. von Wirtschaft, Werten und Lebensformen?", ["sozialer Wandel", "Sozialer Wandel", "gesellschaftlicher Wandel"],
      "Sozialer Wandel meint grundlegende Veränderungen der Sozialstruktur, der Institutionen, der Werte und des Handelns. Er kann schnell oder langsam, geplant oder ungeplant ablaufen.")
multi("Welche Merkmale kennzeichnen sozialen Wandel?", ["Er verändert Strukturen, Institutionen oder Werte einer Gesellschaft.", "Er ist dauerhaft und nicht nur kurzfristig.",
      "Er kann sowohl gewollt als auch ungewollte Folgen haben.", "Er findet immer in allen Gesellschaften gleich schnell statt.", "Er betrifft nur einzelne Personen."], [0, 1, 2],
      "Sozialer Wandel verläuft nicht überall gleich. Er unterscheidet sich von persönlichen Veränderungen einzelner Menschen.")
mc("Was bezeichnet man als gesellschaftliche Transformation?", ["einen tiefgreifenden Umbau von Wirtschaft, Politik und Gesellschaft", "den Wechsel eines Ministers",
   "eine Wahl in einer Gemeinde", "die Änderung eines Gesetzesparagrafen"], 0,
   "Beispiele sind die Industrialisierung, die Digitalisierung oder die Transformation der ostdeutschen Gesellschaft nach 1990.")
mc("Welche Folge hatte der Strukturwandel in Ostdeutschland nach 1990?", ["Viele Industriebetriebe wurden stillgelegt oder privatisiert; es entstand zeitweise hohe Arbeitslosigkeit.",
   "Alle Betriebe wurden unverändert weitergeführt.", "Die Wirtschaft schrumpfte nicht.", "Es gab keinerlei Abwanderung."], 0,
   "Der Übergang von der Plan- zur Marktwirtschaft brachte neue Chancen, aber auch Brüche in Erwerbsbiografien und Abwanderung in manchen Regionen.")
match("Ordne die Gesellschaftsbegriffe der passenden Beschreibung zu.",
      [["Industriegesellschaft", "Mehrheit arbeitet in Fabriken und Produktion"], ["Dienstleistungsgesellschaft", "Mehrheit arbeitet im tertiären Sektor"],
       ["Wissensgesellschaft", "Wissen und Bildung sind zentrale Ressourcen"], ["Risikogesellschaft", "Gesellschaft muss mit selbst erzeugten Risiken umgehen"]],
      "Die Begriffe betonen jeweils einen anderen Aspekt der modernen Gesellschaft. Der Begriff Risikogesellschaft geht auf Ulrich Beck zurück.")
mc("Wer prägte den Begriff „Risikogesellschaft“ (1986)?", ["Ulrich Beck", "Karl Marx", "Max Weber", "Jürgen Habermas"], 0,
   "Beck beschrieb, dass moderne Gesellschaften Risiken wie Umweltzerstörung oder Technikfolgen selbst erzeugen. Der Reaktorunfall von Tschernobyl (1986) war ein wichtiger Anlass.")
mc("Was versteht man unter Individualisierung?", ["die Herauslösung des Einzelnen aus traditionellen Bindungen und die wachsende Pflicht, das eigene Leben selbst zu gestalten",
   "die Abschaffung aller Gesetze", "die Verteilung gleicher Einkommen", "die Rückkehr zur Großfamilie"], 0,
   "Individualisierung bringt mehr Wahlfreiheit, aber auch mehr Verantwortung und Unsicherheit, z. B. bei Berufs- und Familienentscheidungen.")
mc("Welcher Soziologe wird mit dem Konzept der Individualisierung besonders verbunden?", ["Ulrich Beck", "Auguste Comte", "Émile Durkheim", "Talcott Parsons"], 0,
   "Beck beschrieb, wie Klassen- und Familienbindungen an Verbindlichkeit verlieren und Lebensläufe offener werden.")
mc("Was ist mit „Säkularisierung“ gemeint?", ["Rückgang des gesellschaftlichen Einflusses der Religion", "die Zunahme der Bevölkerung", "ein Wahlverfahren", "der Zusammenschluss von Firmen"], 0,
   "In Deutschland ist die Zahl der Kirchenmitglieder gesunken. Das gilt als Beispiel für Säkularisierung, auch wenn Religion weiter eine Rolle spielt.")
mc("Was bedeutet Pluralisierung der Lebensformen?", ["Es gibt mehr unterschiedliche Formen des Zusammenlebens, z. B. Alleinlebende, Patchworkfamilien, Paare ohne Trauschein.",
   "Alle Menschen leben in gleichen Familien.", "Es gibt weniger Menschen.", "Die Ehe wurde abgeschafft."], 0,
   "Die Vielfalt von Lebensentwürfen ist ein Kennzeichen moderner Gesellschaften.")
mc("Was erklärt Ronald Inglehart in seiner Theorie des Wertewandels?", ["Mit wachsendem Wohlstand und Sicherheit gewinnen postmaterialistische Werte wie Selbstentfaltung an Bedeutung.",
   "Nur materielle Werte sind wichtig.", "Werte ändern sich nie.", "Werte werden durch Wahlen festgelegt."], 0,
   "Inglehart unterschied materialistische (Sicherheit, Ordnung, Wohlstand) und postmaterialistische Werte (Mitbestimmung, Umweltschutz, Selbstverwirklichung).")
match("Ordne die Werte den Wertetypen nach Inglehart zu.",
      [["Schutz vor Kriminalität und Aufrechterhaltung von Ordnung", "materialistisch"], ["Mehr Mitsprache am Arbeitsplatz und in der Gemeinde", "postmaterialistisch"]],
      "Materialistische Werte betreffen Sicherheit und Versorgung, postmaterialistische die Selbstverwirklichung und Teilhabe. Die Zuordnung ist ein Modell, in der Realität mischen sich beide Orientierungen.")
mc("Welcher dieser Werte gilt nach Inglehart als postmaterialistisch?", ["Schutz der Umwelt", "stabile Preise", "Wirtschaftswachstum", "starke Verteidigung"], 0,
   "Inglehart ordnete Umweltschutz, Mitbestimmung und Selbstentfaltung dem postmaterialistischen Wertetyp zu.")
mc("Welches Ereignis löste in Deutschland 2011 den Beschluss zum beschleunigten Atomausstieg aus?", ["die Reaktorkatastrophe von Fukushima", "die Wiedervereinigung", "der Mauerfall", "die Einführung des Euro"], 0,
   "Der Beschluss gilt als Beispiel dafür, wie ein Ereignis in Verbindung mit gesellschaftlichem Wertewandel politische Entscheidungen verändern kann.")
tf("Die Zahl der Kirchenmitglieder in Deutschland ist über Jahrzehnte gesunken.", True,
   "Richtig. Das zeigt sich u. a. an Kirchenaustritten und ist ein Beispiel für Säkularisierung.")
mc("Welche Folge kann die Alterung der Gesellschaft für den Arbeitsmarkt haben?", ["Es können Fachkräfte fehlen.", "Es gibt zu viele Arbeitskräfte für jede Stelle.", "Die Arbeitslosigkeit sinkt auf Null.", "Berufe verschwinden vollständig."], 0,
   "Wenn mehr Menschen in den Ruhestand gehen als nachrücken, entsteht in vielen Branchen Fachkräftemangel.")
tf("Werte und Normen einer Gesellschaft sind unveränderlich.", False,
   "Falsch. Werte und Normen wandeln sich, z. B. die Einstellung zu Gleichberechtigung, Umweltschutz oder Familienformen.")
mc("Was beschreibt der demografische Wandel in Deutschland?", ["eine alternde Gesellschaft bei niedriger Geburtenrate und längerer Lebenserwartung", "ein starkes Wachstum der Geburtenzahl",
   "sinkende Lebenserwartung", "eine Abnahme der Zahl älterer Menschen"], 0,
   "Der Anteil Älterer an der Bevölkerung steigt. Das stellt u. a. Rentensystem, Pflege und Arbeitsmarkt vor Herausforderungen.")
mc("Was bezeichnet die Geburtenrate (zusammengefasste Geburtenziffer)?", ["die durchschnittliche Zahl der Kinder, die eine Frau im Laufe ihres Lebens zur Welt bringt", "die Zahl der Geburten pro Tag in Deutschland",
   "die Zahl der Eheschließungen", "den Anteil der Kinder an der Bevölkerung"], 0,
   "Zur Erhaltung der Bevölkerungszahl ohne Zuwanderung wären etwa 2,1 Kinder pro Frau nötig; Deutschland liegt deutlich darunter.")
mc("Welche Altersgruppe wächst im demografischen Wandel in Deutschland anteilig besonders?", ["die über 65-Jährigen", "die unter 10-Jährigen", "die 15- bis 25-Jährigen", "alle Gruppen gleich stark"], 0,
   "Die Babyboomer-Jahrgänge kommen in das Rentenalter. Dadurch steigt der Anteil Älterer.")
short("Wie nennt man die Form des Bevölkerungsdiagramms, bei der die Altersgruppen als waagerechte Balken übereinander dargestellt werden?", ["Alterspyramide", "Bevölkerungspyramide", "Alterspyramide (Bevölkerungspyramide)"],
      "Die Form der Alterspyramide zeigt den Altersaufbau. In Deutschland ähnelt sie heute eher einer „Urne“ als einer Pyramide.")
mc("Welcher Bereich wird durch Digitalisierung besonders stark verändert?", ["Arbeitswelt, Kommunikation und Konsum", "nur die Landwirtschaft", "nur die Kunst", "nichts davon"], 0,
   "Automatisierung, Homeoffice, Plattformarbeit und Onlinehandel zeigen, wie Digitalisierung viele Bereiche betrifft.")
multi("Welche Chancen werden mit der Digitalisierung der Arbeitswelt verbunden?", ["flexiblere Arbeitszeit und Arbeitsorte", "neue Berufe", "Entlastung von Routinetätigkeiten",
      "automatische Abschaffung aller Arbeit", "Wegfall jeder Qualifikation"], [0, 1, 2],
      "Digitalisierung bringt aber auch Risiken wie den Wegfall von Tätigkeiten oder Überlastung durch ständige Erreichbarkeit.")
mc("Was bezeichnet der Begriff „Globalisierung“?", ["die weltweite Vernetzung von Wirtschaft, Politik, Kultur und Kommunikation", "die Abschaffung aller Staaten", "den Rückgang des Welthandels",
   "eine Umweltschutzmaßnahme"], 0,
   "Globalisierung ist ein vielschichtiger Prozess. Sie kann Wohlstand fördern, aber auch Ungleichheit und Abhängigkeiten verstärken.")
mc("Wie nannte der Soziologe Jean Fourastié den Wandel von der Landwirtschaft über die Industrie zum Dienstleistungssektor?", ["Drei-Sektoren-Hypothese", "Zwei-Klassen-Theorie", "Gesellschaftsvertrag", "Evolutionstheorie"], 0,
   "Nach der Hypothese verlagert sich die Beschäftigung vom primären (Landwirtschaft) über den sekundären (Industrie) zum tertiären Sektor (Dienstleistungen).")
match("Ordne die Wirtschaftssektoren ihren Beispielen zu.",
      [["primärer Sektor", "Landwirtschaft"], ["sekundärer Sektor", "Automobilproduktion"], ["tertiärer Sektor", "Pflege und Handel"], ["quartärer Sektor", "Informations- und Wissensberufe"]],
      "Der quartäre Sektor wird je nach Autor unterschiedlich abgegrenzt; oft sind Informationsberufe und Forschung gemeint.")
mc("Was ist mit „Urbanisierung“ gemeint?", ["Zunahme der städtischen Bevölkerung und Ausbreitung städtischer Lebensweisen", "Abwanderung aus der Stadt aufs Land", "Abriss von Hochhäusern", "ein Gesetz zur Stadtplanung"], 0,
   "Weltweit leben heute mehr Menschen in Städten als auf dem Land. In Deutschland wachsen vor allem große Städte, während manche ländlichen Regionen schrumpfen.")
mc("Was bedeutet der Begriff „Mobilität“ in der Sozialstruktur?", ["Bewegung zwischen sozialen Positionen oder Orten", "ein bestimmtes Auto", "das Tempo eines Zuges", "den Wert einer Währung"], 0,
   "Man unterscheidet z. B. räumliche und soziale Mobilität. Aufstieg oder Abstieg in der Gesellschaft sind Formen vertikaler Mobilität.")
mc("Wie unterscheidet sich Modernisierung von Fortschritt?", ["Modernisierung beschreibt Veränderungsprozesse; ob sie „besser“ sind, ist eine Wertung.", "Beides ist ein Gesetz.", "Modernisierung ist immer schlecht.",
   "Fortschritt ist nur Technik."], 0,
   "Begriffe wie „Fortschritt“ enthalten ein Werturteil. In der Soziologie wird zwischen beschreibender Analyse und Bewertung unterschieden.")
mc("Welche Theorie erklärt sozialen Wandel mit dem Widerspruch zwischen Produktivkräften und Produktionsverhältnissen?", ["die Theorie von Karl Marx", "die Theorie von Max Weber", "die Systemtheorie von Luhmann", "die Theorie von Inglehart"], 0,
   "Nach Marx treiben Klassenkonflikte die Geschichte voran. Er erwartete den Übergang vom Kapitalismus zu einer klassenlosen Gesellschaft.")
mc("Was ist ein zentraler Gedanke von Max Weber zum gesellschaftlichen Wandel?", ["Rationalisierung: Immer mehr Lebensbereiche werden nach Regeln, Berechnung und Bürokratie organisiert.",
   "Die Gesellschaft wird immer irrationaler.", "Es gibt nur Klassenkämpfe.", "Wandel kommt nur durch Kriege."], 0,
   "Weber beschrieb die Rationalisierung als Kennzeichen der Moderne, etwa in Wirtschaft und Verwaltung. Seine Studie zur „protestantischen Ethik“ erklärt kulturelle Einflüsse auf den Kapitalismus.")
mc("Wofür steht der Begriff „Anomie“ bei Émile Durkheim?", ["Zustand, in dem verbindliche Normen schwach sind oder fehlen", "eine Wahlform", "ein Naturgesetz", "ein Bündnis"], 0,
   "Durkheim sah in Anomie eine mögliche Folge raschen sozialen Wandels, wenn alte Normen nicht mehr greifen und neue noch nicht gefestigt sind.")
mc("Was versteht man unter „Strukturwandel“ in der Wirtschaft?", ["dauerhafte Verschiebung der Anteile von Branchen und Beschäftigung, z. B. weg von Kohle und Stahl", "den Umzug einer Firma in ein neues Gebäude",
   "eine Preiserhöhung", "ein Streik"], 0,
   "Strukturwandel zeigt sich etwa im Ruhrgebiet oder in den Braunkohlerevieren. Er erfordert oft Umschulung und neue Perspektiven für die Region.")
tf("Sozialer Wandel kann auch ungeplante Nebenfolgen haben.", True,
   "Richtig. Politische Maßnahmen oder technische Neuerungen haben oft Wirkungen, die vorher nicht beabsichtigt oder erwartet wurden.")
mc("Welcher Begriff beschreibt das Auseinanderfallen von technischer Entwicklung und gesellschaftlicher Anpassung nach William Ogburn?", ["kultureller Rückstand (Cultural Lag)", "Gewaltenteilung", "Anomie", "Globalisierung"], 0,
   "Nach Ogburn entwickelt sich die technische Kultur schneller als Normen, Gesetze und Gewohnheiten; es entsteht ein „Rückstand“.")
mc("Wie hat sich die Erwerbstätigkeit von Frauen in Deutschland seit den 1970er-Jahren entwickelt?", ["Sie ist deutlich gestiegen, oft allerdings in Teilzeit.", "Sie ist gesunken.", "Sie ist vollständig verboten worden.", "Sie ist unverändert."], 0,
   "Die Erwerbsbeteiligung der Frauen ist gewachsen. Ungleichheiten bestehen aber z. B. bei Teilzeit, Einkommen und Führungspositionen.")
mc("Was versteht man unter „Gender Pay Gap“?", ["den durchschnittlichen Verdienstunterschied zwischen Frauen und Männern", "einen Unterschied in der Körpergröße", "ein Wahlgesetz", "die Zahl der Kinder pro Familie"], 0,
   "Man unterscheidet den unbereinigten Gap (Gesamtunterschied) und den bereinigten (bei vergleichbarer Tätigkeit und Qualifikation).")
mc("Welchen Zusammenhang zeigen Statistiken zum Wandel der Haushaltsgrößen in Deutschland?", ["Der Anteil der Ein-Personen-Haushalte ist stark gestiegen.", "Es gibt nur noch Haushalte mit zehn Personen.",
   "Die Zahl der Haushalte sinkt.", "Es gibt keine Veränderung."], 0,
   "Heute besteht ein großer Teil der Haushalte in Deutschland aus nur einer Person. Das hängt mit Individualisierung, Alterung und Urbanisierung zusammen.")
mc("Welche Aussage über Migration und sozialen Wandel ist zutreffend?", ["Migration verändert die Bevölkerungsstruktur und trägt zur kulturellen Vielfalt bei.", "Migration ist ein neues Phänomen des 21. Jahrhunderts.",
   "Migration hat keinerlei gesellschaftliche Wirkung.", "Migration wird nur durch Gesetze ausgelöst."], 0,
   "Migration gibt es seit Jahrhunderten. In Deutschland haben z. B. Gastarbeiter, Spätaussiedler und Geflüchtete die Gesellschaft verändert.")
mc("Was ist mit „Generationenvertrag“ in der gesetzlichen Rentenversicherung gemeint?", ["Die aktuell Erwerbstätigen finanzieren mit ihren Beiträgen die Renten der Älteren.", "ein schriftlicher Vertrag jeder Familie",
   "Jeder spart nur für sich selbst.", "Der Staat zahlt alle Renten aus Zöllen."], 0,
   "Das Umlageverfahren beruht auf diesem Prinzip. Der demografische Wandel belastet es, weil weniger Beitragszahler mehr Rentner finanzieren.")
mc("Welche Entwicklung kennzeichnet die Wissensgesellschaft?", ["Bildung, Information und Innovation werden zu zentralen Ressourcen für Wirtschaft und Gesellschaft.", "Wissen verliert an Bedeutung.",
   "Es gibt nur noch körperliche Arbeit.", "Schulen werden abgeschafft."], 0,
   "In der Wissensgesellschaft steigen die Anforderungen an Bildung und lebenslanges Lernen.")
mc("Welches Instrument dient der Zukunftsplanung, indem mehrere mögliche Entwicklungen durchgespielt werden?", ["Szenariotechnik", "Zensus", "Volksentscheid", "Sitzverteilung"], 0,
   "Bei der Szenariotechnik werden z. B. ein positives, ein negatives und ein wahrscheinliches Zukunftsbild entwickelt und verglichen.")
order("Ordne die Phasen der gesellschaftlichen Entwicklung nach dem Dominieren der Sektoren in Deutschland von früh nach spät.",
      ["Agrargesellschaft", "Industriegesellschaft", "Dienstleistungsgesellschaft", "Wissens- und Informationsgesellschaft"],
      "Die Übergänge verlaufen fließend und überlagern sich; die Reihenfolge beschreibt den jeweils prägenden Schwerpunkt.")
order("Bringe die Schritte einer Szenariotechnik in sinnvolle Reihenfolge.",
      ["Thema und Zeitraum festlegen", "Einflussfaktoren sammeln", "mögliche Zukunftsbilder entwerfen", "Szenarien vergleichen und bewerten"],
      "So entsteht eine strukturierte Grundlage für Diskussion und Entscheidungen.")
tf("Transformationsprozesse betreffen immer nur die Wirtschaft, nicht die Gesellschaft.", False,
   "Falsch. Wirtschaftlicher Wandel wirkt auf Arbeit, Familie, Politik und Werte, also auf die gesamte Gesellschaft.")
tf("Auf erhöhtem Anforderungsniveau werden auch unterschiedliche Theorien des sozialen Wandels analysiert und verglichen.", True,
   "Richtig. Man vergleicht z. B. marxistische, funktionalistische und modernisierungstheoretische Erklärungen.")
cloze("Nach Ulrich Beck lebt die moderne Gesellschaft in einer ___ Gesellschaft und erlebt gleichzeitig eine ___ der Lebensläufe.",
      [["Risikogesellschaft", "Risiko-Gesellschaft", "Risikogesellschaft."], ["Individualisierung", "individualisierung"]],
      "Beck verband die Risiken der Moderne mit einer zunehmenden Eigenverantwortung des Einzelnen.")
free("Wie hat die Digitalisierung dein eigenes Leben verändert? Nenne eine Chance und ein Risiko.",
     "Durch das Smartphone kann ich schnell Informationen finden und mit Freunden in Kontakt bleiben. Ein Risiko ist, dass ich mich leicht ablenken lasse und wenig Schlaf bekomme.",
     ["Eine Chance und ein Risiko werden genannt.", "Die Beispiele stammen aus dem eigenen Leben."], meinung=False)
free("Soll der Staat Regionen, die vom Strukturwandel betroffen sind, besonders unterstützen? Begründe.",
     "Ich finde ja, weil Menschen dort ohne eigenes Verschulden ihre Arbeit verlieren. Förderung kann neue Jobs schaffen. Sie sollte aber zeitlich begrenzt und gezielt sein.",
     ["Eine Position ist erkennbar.", "Es wird mit einem Argument begründet.", "Ein Gegenargument oder eine Bedingung wird genannt."])
mc("Welche Reaktion ist ein Beispiel für Anpassung an sozialen Wandel im Bildungswesen?", ["mehr digitale Lernangebote und lebenslanges Lernen", "Abschaffung der Schulpflicht", "Rückkehr zu reinem Auswendiglernen",
   "Verbot von Büchern"], 0,
   "Bildungseinrichtungen reagieren auf Digitalisierung und veränderte Qualifikationsanforderungen.")

# ------------------------------------------------------------------ Soziale Ungleichheit und Sozialstruktur
topic("ungleichheit")
short("Wie nennt man die ungleiche Verteilung von Einkommen, Bildung, Macht oder Ansehen zwischen Gruppen in der Gesellschaft?", ["soziale Ungleichheit", "Soziale Ungleichheit"],
      "Soziale Ungleichheit liegt vor, wenn wertvolle Güter und Lebenschancen dauerhaft ungleich verteilt sind und die Unterschiede mit der Stellung in der Gesellschaft zusammenhängen.")
mc("Welche Aussage über soziale Ungleichheit stimmt?", ["Sie meint systematische Unterschiede in den Lebenschancen, die an gesellschaftliche Merkmale gebunden sind.",
   "Sie meint nur Unterschiede im Aussehen.", "Sie gibt es nur in Entwicklungsländern.", "Sie wird durch das Grundgesetz verboten."], 0,
   "Nicht jeder Unterschied ist soziale Ungleichheit. Entscheidend ist, dass Vorteile und Nachteile dauerhaft mit Positionen wie Bildung, Einkommen oder Herkunft verknüpft sind.")
multi("Welche Merkmale gelten als Dimensionen sozialer Ungleichheit?", ["Einkommen und Vermögen", "Bildung", "Macht und Ansehen", "Gesundheit", "Haarfarbe"], [0, 1, 2, 3],
      "Neben Geld spielen Bildung, Prestige, Macht, Gesundheit, Geschlecht und Herkunft eine Rolle. Haarfarbe ist kein gesellschaftlich begründetes Ungleichheitsmerkmal.")
match("Ordne die Begriffe ihrer Bedeutung zu.",
      [["Einkommen", "regelmäßig zufließende Geldbeträge"], ["Vermögen", "angesammelter Besitz, z. B. Immobilien und Ersparnisse"],
       ["Prestige", "gesellschaftliches Ansehen"], ["Bildungskapital", "Abschlüsse und Kompetenzen"]],
      "Einkommen ist ein Fluss, Vermögen ein Bestand. Beides ist in Deutschland ungleich verteilt, das Vermögen sogar stärker.")
tf("In Deutschland ist das Vermögen ungleicher verteilt als das Einkommen.", True,
   "Richtig. Ein kleiner Teil der Bevölkerung besitzt einen großen Teil des Gesamtvermögens.")
mc("Was gibt der Gini-Koeffizient an?", ["das Ausmaß der Ungleichverteilung, z. B. von Einkommen", "die Höhe der Arbeitslosigkeit", "die Zahl der Schüler je Klasse", "die Inflationsrate"], 0,
   "Der Wert liegt zwischen 0 (alle haben gleich viel) und 1 (eine Person besitzt alles). Je höher der Wert, desto ungleicher die Verteilung.")
mc("Welcher Gini-Wert bedeutet vollständige Gleichverteilung?", ["0", "1", "0,5", "100"], 0,
   "Bei 0 hat jede Person dasselbe Einkommen; bei 1 hat eine Person das gesamte Einkommen.")
mc("Was zeigt eine Lorenzkurve?", ["wie viel Prozent des Einkommens oder Vermögens auf welchen Anteil der Bevölkerung entfallen", "den Verlauf der Temperatur", "die Sitzverteilung im Bundestag",
   "die Zahl der Geburten"], 0,
   "Je stärker die Kurve von der Gleichverteilungsgeraden abweicht, desto größer die Ungleichheit.")
mc("Wie wird relative Armut in Deutschland und der EU üblicherweise gemessen?", ["Wer weniger als 60 Prozent des mittleren Einkommens (Median) zur Verfügung hat, gilt als armutsgefährdet.",
   "Wer weniger als 1 Euro am Tag hat.", "Wer keine Wohnung besitzt.", "Wer keine Hochschule besucht."], 0,
   "Die Armutsgefährdungsschwelle liegt bei 60 Prozent des Medians des Nettoäquivalenzeinkommens. Sie misst Abstand zum Durchschnitt, nicht das Existenzminimum.")
mc("Was ist der Unterschied zwischen absoluter und relativer Armut?", ["Absolute Armut: Grundbedürfnisse sind nicht gedeckt; relative Armut: deutlich weniger als der gesellschaftliche Durchschnitt.",
   "Es gibt keinen Unterschied.", "Absolute Armut gibt es nur in Europa.", "Relative Armut betrifft nur Reiche."], 0,
   "In Deutschland spricht man meist von relativer Armut bzw. Armutsgefährdung.")
mc("Welches Risiko für Armut ist in Deutschland besonders hoch?", ["Alleinerziehende und Familien mit mehreren Kindern", "Beamte mit Pension", "Spitzenverdiener", "Hochschulprofessoren"], 0,
   "Hohe Armutsgefährdung betrifft auch Menschen ohne Berufsabschluss und Langzeitarbeitslose.")
mc("Wie nennt man die Bewegung eines Menschen in eine höhere oder niedrigere soziale Position?", ["vertikale soziale Mobilität", "horizontale Wanderung", "Migration", "Globalisierung"], 0,
   "Aufstieg und Abstieg sind vertikale Mobilität. Ein Wechsel auf gleicher Ebene (z. B. Berufswechsel ohne Statusänderung) ist horizontale Mobilität.")
mc("Wie nennt man den Vergleich der sozialen Position von Eltern und Kindern?", ["intergenerationale Mobilität", "intragenerationale Mobilität", "internationale Mobilität", "interne Wahl"], 0,
   "Intergenerational heißt „zwischen den Generationen“. Der Vergleich innerhalb eines Lebenslaufs heißt intragenerational.")
mc("Was versteht man unter Chancengleichheit?", ["Alle sollen unabhängig von Herkunft und Geschlecht gleiche Zugangschancen haben.", "Alle sollen am Ende gleich viel besitzen.", "Nur Leistung zählt, Herkunft ist egal und darf nie gefördert werden.",
   "Jeder bekommt dieselbe Note."], 0,
   "Chancengleichheit bedeutet gleiche Startbedingungen, nicht gleiche Ergebnisse. Sie ist ein Ziel der Bildungs- und Sozialpolitik.")
mc("Worin unterscheiden sich Chancengleichheit und Ergebnisgleichheit?", ["Bei Chancengleichheit zählt der gleiche Zugang, bei Ergebnisgleichheit das gleiche Resultat.", "Es gibt keinen Unterschied.",
   "Chancengleichheit gilt nur bei Wahlen.", "Ergebnisgleichheit betrifft nur den Sport."], 0,
   "Über das richtige Maß streiten Gerechtigkeitstheorien und politische Lager.")
mc("Was besagt das Leistungsprinzip (Meritokratie)?", ["Soziale Positionen sollen nach Leistung und Qualifikation vergeben werden.", "Soziale Positionen werden vererbt.", "Alle erhalten dasselbe.", "Positionen werden ausgelost."], 0,
   "Kritik: Leistung ist schwer messbar und hängt auch von Startbedingungen ab, z. B. vom Elternhaus.")
mc("Was zeigen die PISA-Studien für Deutschland seit 2000 in Bezug auf Bildung?", ["Der Bildungserfolg hängt in Deutschland vergleichsweise stark von der sozialen Herkunft ab.", "Die Herkunft hat keinen Einfluss.",
   "Alle Schüler erreichen gleiche Ergebnisse.", "Nur Schulen im Ausland sind betroffen."], 0,
   "Die Studien wurden Anlass für Reformen. Auch neuere Untersuchungen zeigen weiter einen Zusammenhang zwischen Elternhaus und Bildungschancen.")
match("Ordne die Theoretiker ihrem Ansatz zu.",
      [["Karl Marx", "Klassen nach Besitz an Produktionsmitteln"], ["Max Weber", "Klasse, Stand und Partei als Ungleichheitsdimensionen"],
       ["Pierre Bourdieu", "ökonomisches, kulturelles und soziales Kapital sowie Habitus"], ["Theodor Geiger", "Schichtmodell der deutschen Gesellschaft"]],
      "Die Ansätze zeigen, dass Ungleichheit unterschiedlich erklärt werden kann: ökonomisch, mehrdimensional oder kulturell.")
mc("Welche zwei Hauptklassen unterscheidet Karl Marx in der kapitalistischen Gesellschaft?", ["Bourgeoisie (Besitzer von Produktionsmitteln) und Proletariat (Lohnarbeiter)", "Adel und Klerus", "Stadt- und Landbevölkerung", "Beamte und Angestellte"], 0,
   "Nach Marx beruht die Klassenlage auf dem Verhältnis zu den Produktionsmitteln.")
mc("Was sind Produktionsmittel im Sinne von Marx?", ["Fabriken, Maschinen, Land und andere Mittel zur Herstellung von Gütern", "Konsumgüter wie Kleidung", "Lebensmittel", "Taschengeld"], 0,
   "Wer die Produktionsmittel besitzt, kann die Arbeit anderer nutzen, so die marxistische Analyse.")
mc("Wofür stehen die „Kapitalarten“ bei Pierre Bourdieu?", ["ökonomisches, kulturelles, soziales und symbolisches Kapital", "nur Geld und Gold", "Kapital von Banken", "Kapital der Parteien"], 0,
   "Bourdieu erweiterte den Kapitalbegriff: Bildung, Beziehungen und Ansehen sind ebenfalls Ressourcen, die Chancen eröffnen.")
mc("Was ist mit „kulturellem Kapital“ bei Bourdieu gemeint?", ["Bildung, Wissen, Sprachstil, Titel und Geschmack", "Geld in der Tasche", "Gebäude", "Immobilienbesitz"], 0,
   "Kulturelles Kapital wird in der Familie weitergegeben und zahlt sich z. B. in der Schule aus.")
mc("Was versteht Bourdieu unter „Habitus“?", ["verinnerlichte Denk-, Wahrnehmungs- und Handlungsmuster, die durch das soziale Umfeld geprägt sind", "die Kleidung bei einer Prüfung",
   "ein bestimmter Beruf", "eine Wahlkampfrede"], 0,
   "Der Habitus wirkt oft unbewusst und trägt zur Reproduktion von Ungleichheit bei.")
mc("Was bezeichnet „soziales Kapital“?", ["nützliche Beziehungen und Netzwerke", "staatliche Sozialleistungen", "gespartes Geld", "ein Schulabschluss"], 0,
   "Wer über gute Kontakte verfügt, hat z. B. leichter Zugang zu Praktika oder Jobs.")
mc("Welches Bild beschreibt das Schichtungsmodell von Bolte für die Bundesrepublik der 1960er-Jahre?", ["Zwiebel- bzw. Urnenform", "Pyramide mit breiter Spitze", "Uhrglas", "Quadrat"], 0,
   "Das Modell zeigt eine breite Mitte und schmale obere und untere Ränder. Es soll die Mittelschichtgesellschaft veranschaulichen.")
mc("Welche Aussage kennzeichnet ein Schichtmodell?", ["Es ordnet Menschen nach vertikaler Stellung, meist nach Einkommen, Bildung und Beruf.", "Es teilt Menschen nach Lebensstilen und Werten ein.",
   "Es zeigt Parteienverteilung.", "Es zeigt Wetterlagen."], 0,
   "Milieumodelle beziehen dagegen Werte und Lebensstile ein. Beide Ansätze ergänzen sich.")
mc("Wodurch unterscheiden sich Milieus (z. B. Sinus-Milieus) von Schichten?", ["Milieus fassen Menschen mit ähnlichen Werten, Einstellungen und Lebensstilen zusammen, nicht nur nach Einkommen.",
   "Milieus bestehen nur aus Politikern.", "Milieus sind Regionen.", "Es gibt keinen Unterschied."], 0,
   "Milieuforschung wird u. a. in Marketing, Politikberatung und Sozialwissenschaft genutzt.")
mc("Was beschreibt das Konzept der „sozialen Lagen“ (z. B. nach Hradil)?", ["Gruppen mit ähnlichen Lebensbedingungen, die aus mehreren Merkmalen wie Geld, Bildung, Alter, Geschlecht und Wohnort entstehen",
   "eine Landkarte", "ein Parteiprogramm", "ein Gesetz"], 0,
   "Das Modell soll die Vielfalt der modernen Ungleichheit besser abbilden als das einfache Oben-unten-Schema.")
mc("Was meint Ulrich Beck mit „Fahrstuhleffekt“?", ["Das Wohlstandsniveau steigt für alle Schichten, die Abstände zwischen ihnen bleiben aber bestehen.", "Alle werden gleich reich.",
   "Alle werden arm.", "Aufzüge ersetzen Treppen."], 0,
   "Wenn alle im „Fahrstuhl“ nach oben fahren, bleibt die relative Ungleichheit bestehen.")
tf("In Deutschland gilt der Bildungsabschluss als eine der wichtigsten Voraussetzungen für sozialen Aufstieg.", True,
   "Richtig. Bildung beeinflusst Beruf, Einkommen und Gesundheit.")
mc("Welche Maßnahme kann Bildungsungleichheit verringern?", ["frühe Förderung, z. B. in Kita und Grundschule, und Unterstützung benachteiligter Schüler", "höhere Gebühren für Schulbücher",
   "Verkürzung der Schulzeit für alle", "Abschaffung der Schulpflicht"], 0,
   "Auch Ganztagsangebote und individuelle Förderung werden diskutiert.")
mc("Was bedeutet „Glasdecke“ (Glass Ceiling) im Berufsleben?", ["unsichtbare Hürden, die z. B. Frauen den Aufstieg in Führungspositionen erschweren", "eine Fensterart", "ein Gesetz", "eine Prüfung"], 0,
   "Der Begriff verweist auf strukturelle Hindernisse, die nicht offen verboten sind, aber wirksam bleiben.")
tf("Diskriminierung aufgrund der Herkunft kann zu sozialer Ungleichheit beitragen.", True,
   "Richtig. Das Allgemeine Gleichbehandlungsgesetz (AGG) schützt vor Benachteiligung aus Gründen der ethnischen Herkunft, des Geschlechts, der Religion, einer Behinderung, des Alters oder der sexuellen Identität.")
mc("Wie heißt das Gesetz, das Benachteiligungen z. B. bei Arbeit und Wohnungssuche verbietet?", ["Allgemeines Gleichbehandlungsgesetz (AGG)", "Bürgerliches Gesetzbuch", "Strafprozessordnung", "Parteiengesetz"], 0,
   "Das AGG gilt seit 2006 und setzt europäische Richtlinien um.")
mc("Welche Folgen kann Kinderarmut haben?", ["schlechtere Bildungs- und Gesundheitschancen sowie weniger Teilhabe", "höhere Schulnoten garantiert", "keine Folgen", "bessere Berufschancen"], 0,
   "Frühe Benachteiligung wirkt oft langfristig und kann sich auf spätere Lebensläufe auswirken.")
mc("Was ist mit „Teilhabe“ im Zusammenhang mit Armut gemeint?", ["die Möglichkeit, am gesellschaftlichen, kulturellen und politischen Leben mitzuwirken", "die Höhe der Miete", "ein Parteieintritt", "der Besitz eines Autos"], 0,
   "Wer sich Vereinsbeiträge, Ausflüge oder Bücher nicht leisten kann, ist von Teilhabe eingeschränkt.")
mc("Welche Gruppe ist im Durchschnitt in Deutschland stärker von Altersarmut bedroht?", ["Menschen mit unterbrochenen Erwerbsbiografien und geringen Einkommen, häufig Frauen", "Menschen mit hohem Einkommen",
   "Beamte mit Pension", "Schüler"], 0,
   "Teilzeit und Familienzeiten wirken sich auf Rentenansprüche aus.")
order("Ordne die Stufen der Einkommensverteilung nach Quintilen vom ärmsten zum reichsten Fünftel.",
      ["unterstes Fünftel", "zweites Fünftel", "mittleres Fünftel", "viertes Fünftel", "oberstes Fünftel"],
      "Quintile teilen die Bevölkerung nach Einkommen in fünf gleich große Gruppen. Vergleiche zeigen, wie viel jedes Fünftel vom Gesamteinkommen erhält.")
order("Bringe die Schritte der Auswertung einer Statistik zur Ungleichheit in sinnvolle Reihenfolge.",
      ["Thema und Quelle der Statistik klären", "Zahlen und Darstellung beschreiben", "Auffälligkeiten und Zusammenhänge erklären", "Aussagekraft und Grenzen beurteilen"],
      "So werden Daten nicht nur abgelesen, sondern auch kritisch eingeordnet.")
cloze("Die Armutsgefährdungsschwelle liegt bei ___ Prozent des ___ (mittleres Einkommen, das die Bevölkerung in zwei gleich große Hälften teilt).",
      [["60", "60 %", "sechzig"], ["Medians", "Median", "Medianeinkommens", "Medianeinkommen"]],
      "Der Median ist weniger anfällig für sehr hohe Einkommen als der Durchschnitt.")
cloze("Ein Gini-Koeffizient von 0 bedeutet ___ Gleichverteilung, ein Wert von 1 bedeutet ___ Ungleichheit.",
      [["vollständige", "völlige", "volle", "komplette", "vollkommene"], ["maximale", "größtmögliche", "extreme", "absolute", "vollständige"]],
      "Reale Gesellschaften liegen dazwischen.")
tf("Die soziale Herkunft spielt in Deutschland für den Zugang zum Gymnasium keine Rolle mehr.", False,
   "Falsch. Studien zeigen, dass Kinder aus Akademikerfamilien deutlich häufiger das Gymnasium besuchen als Kinder aus anderen Familien, auch bei gleicher Leistung.")
tf("Klassische Theorien wie die von Marx erklären Ungleichheit hauptsächlich über Besitz an Produktionsmitteln.", True,
   "Richtig. Neuere Modelle berücksichtigen zusätzlich Bildung, Lebensstil, Geschlecht und Herkunft.")
multi("Welche Aussagen zu Bourdieus Theorie sind richtig?", ["Kapital kann auch kulturell oder sozial sein.", "Der Habitus ist von der Herkunft geprägt.",
      "Bildungssysteme können soziale Unterschiede fortsetzen.", "Es gibt nur ökonomisches Kapital.", "Ungleichheit hängt ausschließlich von der Haarfarbe ab."], [0, 1, 2],
      "Bourdieu zeigte, wie kulturelle Unterschiede soziale Ungleichheit stabilisieren können.")
mc("Welche Kritik wird an einfachen Klassenmodellen für die heutige Gesellschaft geäußert?", ["Sie erfassen die Vielfalt von Lebensstilen, Geschlecht und Herkunft kaum.", "Sie sind zu modern.", "Sie wurden nie genutzt.", "Sie sind verboten."], 0,
   "Deshalb werden Milieus, soziale Lagen und intersektionale Ansätze ergänzt.")
mc("Welches Ziel hat das Sozialstaatsprinzip im Hinblick auf Ungleichheit?", ["übermäßige Ungleichheit mindern und soziale Sicherheit schaffen", "jede Ungleichheit verbieten", "Armut ignorieren", "Vermögen abschaffen"], 0,
   "Art. 20 GG nennt Deutschland einen „sozialen Bundesstaat“. Wie weit der Ausgleich gehen soll, ist politisch umstritten.")
mc("Wie nennt man Steuern, bei denen der Steuersatz mit höherem Einkommen steigt?", ["progressive Steuern", "regressive Steuern", "Kopfsteuern", "Zölle"], 0,
   "Die deutsche Einkommensteuer ist progressiv. Dadurch soll die Belastung nach Leistungsfähigkeit verteilt werden.")
short("Wie nennt man die Verteilung von Einkommen und Vermögen von oben nach unten durch Steuern und Sozialleistungen?", ["Umverteilung", "Redistribution", "Umverteilung durch den Staat"],
      "Umverteilung kann Ungleichheit verringern, ist aber ein Streitthema, weil sie in Freiheit und Eigentum eingreift.")
free("Erörtere, ob Bildung der wichtigste Schlüssel gegen soziale Ungleichheit ist.",
     "Bildung ist sehr wichtig, weil sie Berufschancen und Einkommen verbessert. Sie reicht aber nicht allein, weil auch Vermögen, Netzwerke und Diskriminierung wirken.",
     ["Eine Position wird erkennbar.", "Mindestens zwei Argumente werden genannt.", "Eine Einschränkung oder Gegenposition wird berücksichtigt."])
free("Wie lässt sich Kinderarmut in Deutschland verringern? Nenne und bewerte eine Maßnahme.",
     "Eine Möglichkeit ist eine höhere und leichter erhältliche Förderung für Kinder in einkommensschwachen Familien. Das hilft schnell, kostet aber viel und muss gut zielen, damit es ankommt.",
     ["Eine Maßnahme wird genannt.", "Die Maßnahme wird begründet bewertet."], meinung=False)
mc("Welche Aussage über Sinus-Milieus trifft zu?", ["Sie ordnen Menschen nach Grundorientierung und sozialer Lage ein.", "Sie bilden die Sitzverteilung im Bundestag ab.", "Sie sind ein Gesetz.", "Sie zeigen die Höhe des Wassers."], 0,
   "Sinus-Milieus sind ein Marktforschungsmodell, das in der politischen Bildung und Sozialforschung verwendet wird.")
mc("Welche Folge kann hohe Vermögensungleichheit haben?", ["Vermögen kann vererbt werden und Chancen unabhängig von eigener Leistung beeinflussen.", "Alle haben dieselben Chancen.", "Das Vermögen verschwindet.", "Es gibt keinen Einfluss."], 0,
   "Vererbung und Schenkung sind ein wichtiges Thema in Debatten über Chancengerechtigkeit.")

# ------------------------------------------------------------------ Sozialpolitik, Gerechtigkeit und Sozialstaat im Vergleich
topic("sozialpolitik")
cloze("Nach Art. 20 Abs. 1 GG ist Deutschland ein demokratischer und ___ Bundesstaat. Dieses Staatsziel heißt deshalb Sozialstaatsprinzip.", [["sozialer"]],
      "Das Sozialstaatsprinzip ist ein Staatsziel. Es verpflichtet den Staat zu sozialer Sicherheit und sozialem Ausgleich, ohne konkrete Leistungen vorzuschreiben.")
tf("Das Sozialstaatsprinzip ist durch die Ewigkeitsklausel (Art. 79 Abs. 3 GG) vor einer Abschaffung geschützt.", True,
   "Richtig. Die in Art. 20 GG genannten Grundsätze dürfen nicht geändert werden, auch nicht mit Zweidrittelmehrheit.")
mc("Wer führte in Deutschland ab 1883 die ersten Sozialversicherungen ein?", ["Reichskanzler Otto von Bismarck", "Konrad Adenauer", "Friedrich Ebert", "Helmut Kohl"], 0,
   "Bismarck wollte u. a. der Arbeiterbewegung den Wind aus den Segeln nehmen. Es entstanden Kranken-, Unfall- und Rentenversicherung.")
order("Ordne die Zweige der Sozialversicherung nach ihrer Einführung in Deutschland.",
      ["Krankenversicherung (1883)", "Unfallversicherung (1884)", "Rentenversicherung (1889)", "Arbeitslosenversicherung (1927)", "Pflegeversicherung (1995)"],
      "Die Pflegeversicherung ist die jüngste Säule des deutschen Sozialversicherungssystems.")
match("Ordne die Prinzipien der Sozialpolitik ihrer Bedeutung zu.",
      [["Solidarprinzip", "Die Gemeinschaft trägt Risiken gemeinsam."], ["Äquivalenzprinzip", "Leistungen hängen von den gezahlten Beiträgen ab."],
       ["Subsidiaritätsprinzip", "Zuerst helfen kleine Einheiten, dann größere."], ["Fürsorgeprinzip", "Hilfe nach Bedürftigkeit aus Steuermitteln."]],
      "In der deutschen Sozialpolitik wirken mehrere Prinzipien nebeneinander.")
mc("Wie werden die Sozialversicherungsbeiträge in Deutschland überwiegend aufgebracht?", ["von Arbeitnehmern und Arbeitgebern gemeinsam (paritätisch)", "allein vom Staat", "allein von Arbeitslosen", "ausschließlich von Rentnern"], 0,
   "Für die Unfallversicherung zahlt allein der Arbeitgeber. Bei der Krankenversicherung gibt es zusätzlich einkommensabhängige Zusatzbeiträge.")
mc("Welches Verfahren nutzt die gesetzliche Rentenversicherung in Deutschland?", ["das Umlageverfahren", "das Kapitaldeckungsverfahren", "das Losverfahren", "das Verfahren der Steuerprogression"], 0,
   "Die laufenden Beiträge der Beschäftigten finanzieren direkt die Renten der heutigen Rentner.")
mc("Was ist der Unterschied zwischen Umlage- und Kapitaldeckungsverfahren?", ["Beim Umlageverfahren werden laufende Beiträge sofort ausgezahlt, beim Kapitaldeckungsverfahren wird für jeden Einzelnen Kapital angespart.",
   "Es gibt keinen Unterschied.", "Das Umlageverfahren benötigt keine Beiträge.", "Das Kapitaldeckungsverfahren wird nur vom Staat betrieben."], 0,
   "Das Umlageverfahren ist stark vom Verhältnis zwischen Beitragszahlern und Rentnern abhängig. Kapitaldeckung hängt von den Entwicklungen auf den Finanzmärkten ab.")
mc("Wer führte 1957 die dynamische Rente ein, die sich an die Lohnentwicklung koppelt?", ["die Regierung unter Konrad Adenauer", "die Regierung unter Willy Brandt", "die Regierung unter Helmut Schmidt", "die Weimarer Regierung"], 0,
   "Die Rentenreform von 1957 machte aus der Rente ein Einkommen, das mit den Löhnen steigt, und stärkte den Generationenvertrag.")
mc("Wie nennt man das Prinzip, dass gesetzlich Versicherte unabhängig von der Höhe ihrer Beiträge die gleiche Gesundheitsversorgung erhalten?", ["Solidarprinzip", "Äquivalenzprinzip", "Wettbewerbsprinzip", "Eigentumsprinzip"], 0,
   "Die Gesunden zahlen für die Kranken, die Besserverdienenden für die weniger gut Verdienenden.")
mc("Was bedeutet das Subsidiaritätsprinzip in der Sozialpolitik?", ["Die größere Einheit (z. B. der Staat) hilft erst, wenn die kleinere (Familie, Gemeinde, Verband) es nicht leisten kann.",
   "Der Staat übernimmt zuerst alle Aufgaben.", "Hilfe wird nur gegen Bezahlung geleistet.", "Alle Hilfe kommt aus dem Ausland."], 0,
   "Wohlfahrtsverbände wie Caritas, Diakonie oder AWO sind Ausdruck dieses Prinzips.")
multi("Welche Leistungen gehören zur gesetzlichen Sozialversicherung?", ["Krankenversicherung", "Rentenversicherung", "Arbeitslosenversicherung", "Pflegeversicherung", "Kfz-Haftpflichtversicherung"], [0, 1, 2, 3],
      "Die Kfz-Haftpflicht ist eine private Pflichtversicherung, nicht Teil der Sozialversicherung.")
mc("Aus welchem Gesetzbuch ergeben sich die Regeln zu den Sozialleistungen in Deutschland?", ["dem Sozialgesetzbuch (SGB)", "dem Handelsgesetzbuch", "dem Strafgesetzbuch", "dem Bundeswahlgesetz"], 0,
   "Das SGB ist in zwölf Bücher gegliedert, z. B. SGB V (Krankenversicherung), SGB VI (Rentenversicherung), SGB II (Grundsicherung für Arbeitsuchende).")
mc("Welche Aussage über die Versicherungspflicht ist richtig?", ["Wer abhängig beschäftigt ist und unter bestimmten Grenzen verdient, ist in der gesetzlichen Sozialversicherung pflichtversichert.", "Versicherung ist völlig freiwillig.",
   "Nur Beamte sind versichert.", "Nur Selbstständige müssen zahlen."], 0,
   "Beamte und viele Selbstständige sind anders abgesichert. Es gibt Grenzen und Sonderregelungen.")
mc("Was ist die Beitragsbemessungsgrenze?", ["Das Einkommen, bis zu dem Beiträge erhoben werden.", "Der Höchstbetrag der Rente.", "Die Grenze des Bürgergeldes.", "Der Mindestlohn."], 0,
   "Einkommen oberhalb der Grenze wird bei der Beitragsberechnung nicht mehr berücksichtigt.")
mc("Welche Aufgabe hat die gesetzliche Unfallversicherung?", ["Schutz bei Arbeits- und Wegeunfällen sowie Berufskrankheiten", "Schutz vor Arbeitslosigkeit", "Altersvorsorge", "Absicherung von Autounfällen in der Freizeit"], 0,
   "Träger sind u. a. die Berufsgenossenschaften und die Unfallkassen.")
mc("Welche Sozialleistung deckt in Deutschland das Existenzminimum, wenn kein ausreichendes Einkommen vorhanden ist?", ["Grundsicherung (z. B. Sozialhilfe oder Grundsicherung für Arbeitsuchende)", "Kindergeld", "Wohnungsbauprämie", "Erbschaftsteuer"], 0,
   "Diese steuerfinanzierten Leistungen folgen dem Fürsorgeprinzip. Das Bundesverfassungsgericht leitet ein Grundrecht auf ein menschenwürdiges Existenzminimum aus Art. 1 und Art. 20 GG ab.")
tf("Das Bundesverfassungsgericht hat ein Grundrecht auf Gewährleistung eines menschenwürdigen Existenzminimums anerkannt.", True,
   "Richtig. Die Höhe darf aber der Gesetzgeber im Rahmen des Sozialstaatsprinzips ausgestalten.")
mc("Welche Bedeutung hat das Prinzip „Fördern und Fordern“ in der Arbeitsmarktpolitik?", ["Hilfen und Pflichten der Leistungsberechtigten gehören zusammen.", "Es gibt nur Pflichten.", "Es gibt nur Geld ohne Gegenleistung.", "Es betrifft nur Beamte."], 0,
   "Der Gedanke prägt seit den Hartz-Reformen (2003 bis 2005) die Grundsicherung für Arbeitsuchende, wird aber politisch unterschiedlich bewertet.")
mc("Was bedeutet Generationengerechtigkeit?", ["Lasten und Chancen sollen fair zwischen heutigen und künftigen Generationen verteilt werden.", "Alle Generationen erhalten dasselbe Einkommen.",
   "Nur die Jungen sind wichtig.", "Nur die Alten sind wichtig."], 0,
   "Sie spielt z. B. in der Renten-, Schulden- und Klimapolitik eine Rolle.")
match("Ordne die Gerechtigkeitsvorstellungen ihrer Kernidee zu.",
      [["Leistungsgerechtigkeit", "Wer mehr leistet, soll mehr erhalten."], ["Bedarfsgerechtigkeit", "Wer mehr braucht, soll mehr Hilfe bekommen."],
       ["Chancengerechtigkeit", "Alle sollen gleiche Startchancen haben."], ["Generationengerechtigkeit", "Lasten sollen zwischen Jung und Alt fair verteilt sein."]],
      "Die Konzepte können sich widersprechen, was die politische Debatte prägt.")
mc("Welche Grundidee verfolgt John Rawls mit dem „Schleier des Nichtwissens“?", ["Regeln für die Gesellschaft sollten so gewählt werden, als wüsste man nicht, welche Position man selbst einnimmt.", "Alle Menschen müssen gleich viel besitzen.",
   "Gesetze werden gewürfelt.", "Nur Reiche entscheiden."], 0,
   "Rawls schloss daraus, dass vernünftige Menschen Grundfreiheiten für alle und Ungleichheiten nur zugunsten der am schlechtesten Gestellten akzeptieren würden.")
mc("Welcher Philosoph begründete die Theorie der Gerechtigkeit als Fairness (1971)?", ["John Rawls", "Immanuel Kant", "Karl Marx", "Thomas Hobbes"], 0,
   "„A Theory of Justice“ gilt als einflussreiches Werk der politischen Philosophie des 20. Jahrhunderts.")
mc("Welcher Gerechtigkeitsbegriff steht im Mittelpunkt, wenn man fordert, dass Beitragszahlungen sich in der Rentenhöhe widerspiegeln?", ["Leistungs- bzw. Beitragsgerechtigkeit", "Bedarfsgerechtigkeit", "Generationengerechtigkeit allein", "Verfahrensgerechtigkeit"], 0,
   "Die gesetzliche Rente folgt zu großen Teilen dem Äquivalenzprinzip.")
mc("Wie unterscheidet Gøsta Esping-Andersen drei Typen von Wohlfahrtsstaaten?", ["liberal, konservativ-korporatistisch und sozialdemokratisch", "monarchisch, republikanisch und föderal", "nördlich, südlich und westlich", "großer, mittlerer und kleiner Staat"], 0,
   "Die Typologie vergleicht, wie stark der Staat vom Markt unabhängig macht (Dekommodifizierung) und wie er Schichtung prägt.")
match("Ordne die Länder den Typen von Wohlfahrtsstaaten nach Esping-Andersen zu.",
      [["USA", "liberal"], ["Deutschland", "konservativ-korporatistisch"], ["Schweden", "sozialdemokratisch"]],
      "Typische Beispiele: liberal (USA), konservativ-korporatistisch (Deutschland), sozialdemokratisch (Skandinavien). Reale Staaten sind Mischformen.")
mc("Was kennzeichnet einen liberalen Wohlfahrtsstaat?", ["geringere staatliche Leistungen, starke Rolle des Marktes und privater Vorsorge", "sehr hohe Leistungen für alle", "kein Staat", "reine Planwirtschaft"], 0,
   "Der Staat greift vor allem bei Bedürftigkeit ein. Private Vorsorge und Marktlösungen haben großes Gewicht.")
mc("Was kennzeichnet nach Esping-Andersen sozialdemokratische Wohlfahrtsstaaten?", ["umfassende, steuerfinanzierte Leistungen für alle (universalistisch)", "nur Leistungen für Beamte", "keine Leistungen", "allein Familienversorgung"], 0,
   "Typische Beispiele sind Schweden oder Dänemark mit hohem Steuer- und Abgabenniveau.")
mc("Worin unterscheidet sich das Bismarck-Modell vom Beveridge-Modell?", ["Bismarck: beitragsfinanzierte Versicherung für Beschäftigte; Beveridge: steuerfinanzierte Grundversorgung für alle.",
   "Beide sind identisch.", "Bismarck: nur private Versicherung; Beveridge: keine Versicherung.", "Beveridge stammt aus dem 14. Jahrhundert."], 0,
   "Deutschland folgt eher dem Bismarck-Modell, Großbritannien (NHS) eher dem Beveridge-Modell.")
mc("Welches Land hat mit dem National Health Service (NHS) ein überwiegend steuerfinanziertes Gesundheitssystem?", ["Großbritannien", "Deutschland", "Italien vor 1900", "Russland"], 0,
   "Der NHS wurde 1948 gegründet und folgt dem Beveridge-Gedanken.")
mc("Was ist die sogenannte „Rente mit 67“?", ["die schrittweise Anhebung des regulären Renteneintrittsalters auf 67 Jahre", "ein neuer Beitragssatz", "eine private Zusatzrente", "eine Lotterie"], 0,
   "Die Anhebung erfolgt seit 2012 stufenweise und soll die Rentenversicherung angesichts der Alterung entlasten.")
mc("Wie nennt man die Säulen der Alterssicherung in Deutschland?", ["gesetzliche, betriebliche und private Vorsorge", "Bundestag, Bundesrat, Bundesregierung", "Wasser, Luft, Erde", "Kinder-, Jugend-, Erwachsenenrente"], 0,
   "Die gesetzliche Rente gilt als wichtigste Säule, betriebliche und private Vorsorge sollen sie ergänzen.")
mc("Was bezeichnet der Begriff „Sozialquote“?", ["den Anteil der Sozialausgaben am Bruttoinlandsprodukt", "den Anteil der Arbeitslosen", "den Anteil der Rentner", "den Anteil der Steuern aus Tabak"], 0,
   "Sie zeigt, wie viel der Wirtschaftsleistung für soziale Sicherung ausgegeben wird.")
mc("Wie werden Wohngeld und Mietpreisbremse unterschieden?", ["Wohngeld ist ein Zuschuss zur Miete, die Mietpreisbremse begrenzt Mietsteigerungen bei Neuvermietung.", "Beides ist dasselbe.",
   "Wohngeld erhöht die Miete.", "Die Mietpreisbremse zahlt Miete."], 0,
   "Beide Instrumente sind Antworten auf Wohnungsnot, wirken aber unterschiedlich. Wie wirksam sie sind, ist politisch umstritten.")
mc("Welche Folge kann Wohnungsnot in Großstädten haben?", ["Verdrängung einkommensschwacher Haushalte und steigende Wohnkostenbelastung", "Sinkende Mieten überall", "Abschaffung des Mietrechts", "Mehr Leerstand in allen Städten"], 0,
   "Wohnungsnot ist ein Beispiel für ein sozialpolitisches Problem, bei dem Markt und Staat zusammenwirken.")
tf("Die Krankenversicherung ist in Deutschland in der Regel verpflichtend.", True,
   "Richtig. Seit 2009 gibt es eine allgemeine Krankenversicherungspflicht, entweder gesetzlich oder privat.")
mc("Was ist ein Argument für mehr Eigenverantwortung in der Sozialpolitik?", ["Es kann Anreize zur Eigenvorsorge und Arbeit stärken und den Staat entlasten.", "Es führt automatisch zu Gleichheit.",
   "Es schafft die Armut ab.", "Es verbietet Sozialversicherung."], 0,
   "Das Gegenargument: Nicht alle können Risiken allein tragen, deshalb braucht es Solidarität.")
mc("Was ist ein Argument für einen starken Sozialstaat?", ["Er kann Risiken wie Krankheit und Arbeitslosigkeit abfedern und sozialen Zusammenhalt stärken.", "Er verursacht keine Kosten.", "Er macht jede Eigenverantwortung unnötig.",
   "Er verbietet Märkte."], 0,
   "Kritik: hohe Abgaben, mögliche Fehlanreize und Grenzen der Finanzierbarkeit.")
tf("Im Spannungsfeld von Freiheit und Sicherheit gilt: Mehr staatliche Absicherung kann Freiheit einschränken, wenn sie hohe Abgaben erfordert.", True,
   "Das ist ein zentrales Argument in sozialpolitischen Kontroversen. Gleichzeitig kann Absicherung Freiheit erst ermöglichen, weil sie Existenzangst nimmt.")
multi("Welche Vorschläge werden in der Debatte um die Zukunft der Rente genannt?", ["längere Lebensarbeitszeit", "höhere Beiträge", "höhere Steuerzuschüsse", "mehr private Vorsorge", "Abschaffung aller Renten"], [0, 1, 2, 3],
      "Alle Vorschläge haben Vor- und Nachteile. Die Abschaffung aller Renten wird nicht ernsthaft verfolgt.")
mc("Welche Gruppe bleibt von der gesetzlichen Rentenversicherung in der Regel ausgenommen und wird nach dem Versorgungsprinzip abgesichert?", ["Beamte", "Angestellte", "Arbeiter", "Auszubildende"], 0,
   "Beamte erhalten im Ruhestand eine Pension aus dem Haushalt des Dienstherrn.")
mc("Mia ist alleinerziehend und verliert ihren Job. Welche Absicherung greift zuerst, wenn sie zuvor versicherungspflichtig beschäftigt war?", ["das Arbeitslosengeld aus der Arbeitslosenversicherung", "das Kindergeld als einziges Einkommen", "die Beamtenpension", "ein Studienkredit"], 0,
   "Arbeitslosengeld I ist eine Versicherungsleistung nach dem Äquivalenzprinzip. Reicht es nicht, kommen ergänzende Leistungen infrage.")
short("Wie nennt man Organisationen wie Caritas, Diakonie oder AWO, die soziale Dienste anbieten?", ["Wohlfahrtsverbände", "freie Wohlfahrtspflege", "Wohlfahrtsverband", "Verbände der freien Wohlfahrtspflege"],
      "Sie erfüllen soziale Aufgaben neben dem Staat und werden oft öffentlich finanziert.")
order("Bringe die Schritte der Analyse eines sozialpolitischen Problems in eine sinnvolle Reihenfolge.",
      ["Problem und Betroffene beschreiben", "Ursachen und Zahlen untersuchen", "Handlungsmöglichkeiten sammeln", "Vor- und Nachteile abwägen und urteilen"],
      "So lässt sich z. B. Kinderarmut oder Wohnungsnot methodisch bearbeiten.")
tf("In Deutschland werden alle Sozialleistungen ausschließlich aus Sozialversicherungsbeiträgen finanziert.", False,
   "Falsch. Ein großer Teil kommt aus Steuern, z. B. Kindergeld, Sozialhilfe und Zuschüsse zur Rentenversicherung.")
free("Soll der Staat die Absicherung eher ausbauen oder stärker auf Eigenverantwortung setzen? Entwickle eine begründete Position.",
     "Ich halte ein Gleichgewicht für sinnvoll: Der Staat sollte die Grundrisiken wie Krankheit und Pflege absichern, aber Anreize für Arbeit und Vorsorge lassen. Zu hohe Abgaben können die Freiheit einschränken.",
     ["Eine Position ist erkennbar.", "Freiheit und Sicherheit werden in Beziehung gesetzt.", "Mindestens ein Gegenargument wird beachtet."])
free("Nenne zwei Gründe, warum die Finanzierung der gesetzlichen Rente vor Herausforderungen steht.",
     "Erstens leben die Menschen länger und beziehen länger Rente. Zweitens gibt es weniger Beitragszahler, weil die Geburtenzahlen niedriger sind als bei den Rentnern.",
     ["Zwei Gründe werden genannt.", "Die Gründe passen zum demografischen Wandel oder zur Finanzierung."], meinung=False)
cloze("Die gesetzliche Rente wird im ___verfahren finanziert; die Beiträge der heute Erwerbstätigen zahlen die Renten der ___.",
      [["Umlage", "Umlageverfahren", "Umlage-"], ["Rentner", "Rentnerinnen und Rentner", "heutigen Rentner", "Älteren", "älteren Menschen"]],
      "Dieses Prinzip heißt auch Generationenvertrag.")
short("Wie nennt man den gesetzlichen Mindestbetrag je Stunde, den Arbeitgeber zahlen müssen?", ["Mindestlohn", "gesetzlicher Mindestlohn", "der Mindestlohn"],
      "Der Mindestlohn wurde 2015 in Deutschland bundesweit eingeführt. Die Höhe wird regelmäßig durch eine Kommission vorgeschlagen.")

# ------------------------------------------------------------------ Herrschaftsformen, Demokratietheorien und politische Grundströmungen
topic("demokratietheorien")
mc("Was bedeutet das Wort „Demokratie“ wörtlich?", ["Herrschaft des Volkes", "Herrschaft eines Einzelnen", "Herrschaft der Besten", "Herrschaft des Gesetzes allein"], 0,
   "Das Wort stammt aus dem Griechischen: demos = Volk, kratein = herrschen.")
match("Ordne die Herrschaftsformen ihrer Beschreibung zu.",
      [["Monarchie", "Herrschaft eines Monarchen, oft erblich"], ["Oligarchie", "Herrschaft einer kleinen Gruppe"], ["Theokratie", "Herrschaft mit religiöser Legitimation"],
       ["Demokratie", "Herrschaft, die vom Volk ausgeht"]],
      "Herrschaftsformen unterscheiden sich darin, wer herrscht und wie die Herrschaft legitimiert wird.")
mc("Was kennzeichnet eine Diktatur?", ["Machtkonzentration bei einer Person oder Gruppe ohne wirksame Kontrolle und ohne freie Wahlen", "freie Wahlen und Gewaltenteilung", "Herrschaft der Mehrheit nach Verfassung", "eine Regierung nach Losverfahren"], 0,
   "Diktaturen schränken meist Grundrechte, Opposition und Pressefreiheit stark ein.")
mc("Welcher Unterschied besteht zwischen autoritären und totalitären Regimen?", ["Totalitäre Regime wollen auch das Denken und Privatleben der Menschen kontrollieren; autoritäre beschränken sich eher auf die politische Macht.",
   "Autoritäre Regime sind immer Demokratien.", "Es gibt keinen Unterschied.", "Totalitäre Regime haben freie Medien."], 0,
   "Der Nationalsozialismus und der Stalinismus gelten als Beispiele totalitärer Herrschaft mit umfassendem Ideologieanspruch.")
mc("Was versteht man unter einem hybriden Regime?", ["eine Mischform mit demokratischen und autoritären Elementen", "eine reine Monarchie", "eine direkte Demokratie", "eine Räterepublik"], 0,
   "In hybriden Regimen finden Wahlen statt, doch Opposition, Medien oder Justiz werden eingeschränkt.")
match("Ordne die Herrschaftstypen nach Max Weber zu.",
      [["legale Herrschaft", "Gehorsam gegenüber gesetzten Regeln"], ["traditionale Herrschaft", "Gehorsam aus Gewohnheit und Herkommen"],
       ["charismatische Herrschaft", "Gehorsam gegenüber einer außergewöhnlichen Führungsperson"]],
      "In der Realität treten die Typen oft gemischt auf. Moderne Demokratien beruhen vor allem auf legaler Herrschaft.")
mc("Wer entwickelte die Lehre von der Gewaltenteilung, die in modernen Verfassungen wirkt?", ["Montesquieu", "Karl Marx", "Niccolò Machiavelli", "Thomas Hobbes"], 0,
   "In „Vom Geist der Gesetze“ (1748) forderte Montesquieu die Trennung von Legislative, Exekutive und Judikative.")
mc("Welche Staatsphilosophen begründeten den Gesellschaftsvertrag?", ["Hobbes, Locke und Rousseau", "Marx, Engels und Lenin", "Platon, Aristoteles und Sokrates", "Smith, Ricardo und Keynes"], 0,
   "Nach der Vorstellung eines Gesellschaftsvertrags geben Menschen Teile ihrer Freiheit an einen Staat ab, der dafür Schutz und Ordnung sichert.")
mc("Was vertritt Thomas Hobbes in seinem „Leviathan“ (1651)?", ["Ein starker Staat ist nötig, um den Krieg aller gegen alle zu verhindern.", "Die Menschen sind immer friedlich.", "Der Staat soll abgeschafft werden.", "Alle Macht gehört der Kirche."], 0,
   "Hobbes sah im Naturzustand Unsicherheit und rechtfertigte daher eine starke Staatsgewalt.")
mc("Was fordert John Locke für den Staat?", ["Schutz der natürlichen Rechte auf Leben, Freiheit und Eigentum; Herrschaft nur mit Zustimmung der Regierten", "unbegrenzte Macht des Königs", "Abschaffung des Eigentums", "Herrschaft des Militärs"], 0,
   "Locke gilt als wichtiger Vordenker des Liberalismus und der konstitutionellen Demokratie.")
mc("Welche Idee steht im Mittelpunkt der Identitätstheorie der Demokratie (Jean-Jacques Rousseau)?", ["Regierende und Regierte sollen identisch sein; der Gemeinwille (volonté générale) bestimmt.", "Konkurrenz der Eliten um Stimmen", "Herrschaft einer Partei", "Verteilung der Macht auf mehrere Parlamente"], 0,
   "Rousseau betonte die Volkssouveränität und lehnte die Repräsentation ab. Kritiker sehen die Gefahr, dass der „Gemeinwille“ Minderheiten übergeht.")
mc("Welche Aussage kennzeichnet die Konkurrenztheorie der Demokratie (Joseph Schumpeter)?", ["Demokratie ist ein Wettbewerb von Eliten bzw. Parteien um die Stimmen der Wähler.", "Alle entscheiden direkt jeden Sachverhalt.",
   "Eine einzige Partei führt das Volk.", "Es gibt keine Wahlen."], 0,
   "Das Volk entscheidet vor allem durch Wahlen, wer regiert. Kritik: Der Bürger werde zum bloßen Zuschauer.")
mc("Wofür steht die Konsenstheorie (z. B. deliberative Demokratie nach Jürgen Habermas)?", ["Politische Entscheidungen sollen durch vernünftige Beratung und Argumente aller Betroffenen zustande kommen.",
   "Entscheidungen fallen durch Los.", "Eine Elite bestimmt alles.", "Der Stärkste setzt sich durch."], 0,
   "Habermas betont den herrschaftsfreien Diskurs. Kritik: Der Anspruch sei in großen, komplexen Gesellschaften schwer erfüllbar.")
mc("Welche Theorie betont, dass in der Demokratie viele Interessengruppen und Verbände miteinander konkurrieren und sich ausgleichen (Ernst Fraenkel)?", ["Pluralismustheorie", "Identitätstheorie", "Elitentheorie", "Rätetheorie"], 0,
   "Fraenkel sprach vom „Neopluralismus“. Gemeinwohl entsteht im Ausgleich der Interessen nach fairen Regeln, nicht vorab.")
match("Ordne die Demokratietheorien ihrem Kernaspekt zu.",
      [["Identitätstheorie", "Volkswille und Gemeinwille"], ["Konkurrenztheorie", "Wettbewerb um Wählerstimmen"], ["Pluralismustheorie", "Ausgleich vieler Interessen"],
       ["deliberative Demokratietheorie", "Beratung und Argumentation"]],
      "Jede Theorie hebt einen Aspekt hervor, die Wirklichkeit enthält meist mehrere.")
mc("Was ist ein typischer Kritikpunkt an der Identitätstheorie?", ["Der Gemeinwille kann zur Unterdrückung von Minderheiten missbraucht werden.", "Sie lässt zu wenig Beteiligung zu.", "Sie kennt keine Volkssouveränität.", "Sie lehnt Gleichheit ab."], 0,
   "Daher wird in repräsentativen Demokratien der Minderheitenschutz durch Grundrechte und Verfassungsgerichte gesichert.")
mc("Was kritisiert man häufig an der reinen Konkurrenztheorie?", ["Sie reduziert Bürgerbeteiligung auf den Wahlakt.", "Sie verlangt ständige Volksabstimmungen.", "Sie schafft Parteien ab.", "Sie verbietet Wahlen."], 0,
   "Partizipatorische Ansätze fordern deshalb mehr Mitwirkung im Alltag, etwa durch Bürgerbeteiligung.")
mc("Was kennzeichnet die partizipatorische Demokratietheorie?", ["Möglichst viele Bürger sollen aktiv an politischen Entscheidungen mitwirken.", "Nur Experten entscheiden.", "Der Staat entscheidet allein.", "Politik findet nur in Wahllokalen statt."], 0,
   "Beteiligung gilt als Lernprozess, der Bürger zu informierten und engagierten Mitgliedern macht.")
mc("Wie lässt sich die Demokratie nach dem Grundgesetz am besten kennzeichnen?", ["repräsentative, parlamentarische Demokratie mit Gewaltenteilung, Grundrechten und wenigen direktdemokratischen Elementen", "reine direkte Demokratie",
   "Rätedemokratie", "Präsidialdiktatur"], 0,
   "Auf Bundesebene gibt es bisher keine bundesweiten Volksentscheide, außer bei einer Neugliederung der Länder (Art. 29 GG) und beim Beschluss einer neuen Verfassung (Art. 146 GG).")
mc("Welche Grundströmung politischen Denkens stellt die individuelle Freiheit in den Mittelpunkt?", ["Liberalismus", "Sozialismus", "Konservatismus", "Anarchismus"], 0,
   "Der Liberalismus betont Freiheitsrechte, Rechtsstaat und begrenzte Staatsmacht. Wichtige Vertreter sind Locke, Mill und Kant.")
mc("Was ist ein Kennzeichen des Konservatismus?", ["Wertschätzung bewährter Traditionen und vorsichtige, schrittweise Reform", "Forderung nach vollständiger Umwälzung", "Ablehnung jeder Ordnung", "Abschaffung des Eigentums"], 0,
   "Edmund Burke gilt als Begründer des modernen Konservatismus. Er kritisierte die Französische Revolution.")
mc("Welche Grundidee verbindet der Sozialismus?", ["mehr soziale Gleichheit und kollektive oder soziale Kontrolle über wirtschaftliche Macht", "uneingeschränkte Marktfreiheit", "Herrschaft eines Monarchen", "Rückkehr zur Zunft"], 0,
   "Unter Sozialismus werden sehr unterschiedliche Ansätze gefasst, von demokratischem Sozialismus bis zu Planwirtschaft.")
mc("Welches Ziel verfolgt der Anarchismus?", ["eine Gesellschaft ohne staatliche Herrschaft, die auf freiwilliger Zusammenarbeit beruht", "eine Diktatur", "ein starker Staat", "eine Monarchie"], 0,
   "Anarchismus bedeutet „ohne Herrschaft“ und wird häufig fälschlich mit Chaos gleichgesetzt.")
match("Ordne die Strömungen ihrer zentralen Wertorientierung zu.",
      [["Liberalismus", "Freiheit des Einzelnen"], ["Sozialismus", "soziale Gleichheit und Solidarität"], ["Konservatismus", "Bewahrung und Ordnung"], ["Anarchismus", "Herrschaftsfreiheit"]],
      "Die Strömungen sind Orientierungsmuster; in Parteien und Programmen mischen sie sich.")
mc("Wer verfasste gemeinsam mit Friedrich Engels das „Kommunistische Manifest“ (1848)?", ["Karl Marx", "Adam Smith", "John Stuart Mill", "Edmund Burke"], 0,
   "Das Manifest rief zur Überwindung des Kapitalismus durch die Arbeiterklasse auf.")
mc("Wer begründete mit „Der Wohlstand der Nationen“ (1776) die klassische Volkswirtschaftslehre und den ökonomischen Liberalismus?", ["Adam Smith", "Karl Marx", "Jean-Jacques Rousseau", "Max Weber"], 0,
   "Smith beschrieb die „unsichtbare Hand“ des Marktes, die durch eigennütziges Handeln zum Gesamtnutzen führen könne.")
mc("Was bedeutet Pluralismus in der Demokratie?", ["Vielfalt von Meinungen, Interessen und Lebensformen wird anerkannt und geschützt.", "Es gibt nur eine Wahrheit.", "Es gibt nur eine Partei.", "Es herrschen Verbote."], 0,
   "Pluralismus ist ein Wesenselement der freiheitlichen demokratischen Grundordnung.")
mc("Welche Bedeutung hat das Prinzip der Volkssouveränität?", ["Alle Staatsgewalt geht vom Volk aus (Art. 20 Abs. 2 GG).", "Ein König regiert.", "Die Verwaltung entscheidet allein.", "Gerichte wählen die Regierung."], 0,
   "Das Volk übt die Staatsgewalt in Wahlen und Abstimmungen und durch besondere Organe aus.")
mc("Welche Aufgabe haben Parteien nach Art. 21 GG?", ["Sie wirken bei der politischen Willensbildung des Volkes mit.", "Sie ersetzen das Parlament.", "Sie sprechen Recht.", "Sie führen die Verwaltung."], 0,
   "Parteien bündeln Interessen, stellen Personal für Wahlen und verbinden Gesellschaft und Staat.")
mc("Was bedeutet „wehrhafte Demokratie“ im Grundgesetz?", ["Die Demokratie schützt sich mit Instrumenten wie Parteiverbot, Verwirkung von Grundrechten und Ewigkeitsklausel gegen ihre Gegner.",
   "Die Armee regiert.", "Jeder darf alles.", "Demokratie wird durch Waffen verteidigt."], 0,
   "Das Grundgesetz zog Lehren aus dem Scheitern der Weimarer Republik.")
mc("Wer entscheidet über ein Parteiverbot in Deutschland?", ["das Bundesverfassungsgericht", "der Bundestag", "die Bundesregierung", "der Bundespräsident"], 0,
   "Antragsberechtigt sind Bundestag, Bundesrat und Bundesregierung. Das Bundesverfassungsgericht entscheidet (Art. 21 Abs. 2 und 4 GG).")
multi("Welche Instrumente gehören zur wehrhaften Demokratie?", ["Parteiverbot (Art. 21 GG)", "Verwirkung von Grundrechten (Art. 18 GG)", "Ewigkeitsklausel (Art. 79 Abs. 3 GG)", "Abschaffung des Wahlrechts", "Verbot der Presse"],
      [0, 1, 2], "Die letzten beiden Optionen widersprechen dem Grundgesetz.")
mc("Worin besteht die Grenze der Meinungsfreiheit nach Art. 5 Abs. 2 GG?", ["in den allgemeinen Gesetzen, den Jugendschutzbestimmungen und dem Recht der persönlichen Ehre", "Es gibt keine Grenze.", "in der Zustimmung der Regierung", "nur in der Höhe der Strafe"], 0,
   "Grundrechte gelten nicht schrankenlos. Bei Konflikten wird abgewogen.")
tf("Grundrechte können in bestimmten Fällen durch Gesetz eingeschränkt werden, aber nicht in ihrem Wesensgehalt.", True,
   "Richtig. Art. 19 Abs. 2 GG: „In keinem Fall darf ein Grundrecht in seinem Wesensgehalt angetastet werden.“")
mc("Was bezeichnet man als Populismus?", ["eine Politikform, die „das Volk“ gegen „die Eliten“ stellt und komplexe Probleme stark vereinfacht", "jede Politik, die beliebt ist", "die Arbeit der Verwaltung", "ein Wahlgesetz"], 0,
   "Populismus tritt in verschiedenen politischen Richtungen auf. Als Merkmale gelten Antielitismus und der Anspruch, allein für den „wahren Volkswillen“ zu sprechen.")
mc("Welches Merkmal gilt als typisch für populistische Rhetorik?", ["Anspruch, den „wahren Volkswillen“ allein zu vertreten", "Betonung von Gewaltenteilung", "ausführliche Abwägung vieler Positionen", "Anerkennung von Minderheitenrechten"], 0,
   "Der Politikwissenschaftler Jan-Werner Müller beschreibt diesen Alleinvertretungsanspruch als Kern des Populismus.")
mc("Warum gilt Pluralismus als Gegenstück zu extremistischen Ideologien?", ["Extremismus erkennt nur eine „richtige“ Ordnung an und lehnt Vielfalt und Minderheitenrechte ab.", "Extremismus fördert Vielfalt.", "Pluralismus verbietet Meinungen.", "Beide meinen dasselbe."], 0,
   "Extremismus richtet sich gegen die freiheitliche demokratische Grundordnung, auch wenn er sich auf das Volk beruft.")
mc("Welche Aussage zu den Weimarer Erfahrungen trifft zu?", ["Das Grundgesetz stärkte Kanzler, Parteien und Verfassungsgericht, um Instabilität und Machtmissbrauch zu verhindern.", "Das Grundgesetz kopierte die Weimarer Verfassung unverändert.", "Es führte direkte Volkswahl des Präsidenten ein.", "Es schaffte Parteien ab."], 0,
   "Beispiele: konstruktives Misstrauensvotum, Fünf-Prozent-Klausel, schwächere Stellung des Bundespräsidenten.")
mc("Welche Aussage zu Karl Popper und der „offenen Gesellschaft“ ist richtig?", ["Popper verteidigte eine Gesellschaft, in der Regierungen ohne Gewalt abgewählt werden können, und warnte vor geschlossenen, ideologischen Systemen.", "Popper forderte eine Diktatur der Weisen.",
   "Popper lehnte jede Kritik ab.", "Popper verfasste das Grundgesetz."], 0,
   "Popper beschrieb Demokratie als Verfahren, mit dem Regierungen friedlich abgelöst werden können.")
mc("Welche Aussage über Demokratieindizes (z. B. des Economist oder von Freedom House) ist richtig?", ["Sie messen anhand von Kriterien wie Wahlen, Freiheitsrechten und Pressefreiheit, wie demokratisch Staaten sind.",
   "Sie zeigen das Wetter.", "Sie sind Gesetze.", "Sie bestimmen Wahlergebnisse."], 0,
   "Die Ergebnisse hängen von der Auswahl der Kriterien ab und werden daher kritisch eingeordnet.")
mc("Was versteht man unter einer „illiberalen Demokratie“?", ["Staaten mit Wahlen, aber eingeschränktem Rechtsstaat, geschwächten Medien und beschnittenen Minderheitenrechten", "eine direkte Demokratie", "ein Land ohne Wahlen", "eine liberale Marktwirtschaft"], 0,
   "Der Begriff wird in der Forschung kritisch diskutiert, weil Demokratie ohne Rechtsstaat und Grundrechte nach üblichem Verständnis unvollständig ist.")
tf("Nach dem Grundgesetz ist die Bundesrepublik Deutschland eine repräsentative Demokratie, in der das Volk überwiegend durch Wahlen Einfluss nimmt.", True,
   "Richtig. Art. 20 Abs. 2 GG nennt Wahlen und Abstimmungen als Wege der Ausübung der Staatsgewalt, praktisch überwiegen Wahlen.")
tf("Der Begriff „Gewaltenteilung“ bedeutet, dass Gewalt in der Politik aufgeteilt ist.", False,
   "Falsch. Gemeint ist die Aufteilung der Staatsgewalt auf Gesetzgebung, Vollziehung und Rechtsprechung, nicht von körperlicher Gewalt.")
cloze("Nach Art. 20 Abs. 2 GG geht alle Staatsgewalt vom ___ aus; sie wird in Wahlen und ___ ausgeübt.", [["Volke", "Volk"], ["Abstimmungen", "Abstimmung"]],
      "Der Satz legt das Prinzip der Volkssouveränität fest.")
cloze("Die drei Gewalten sind Legislative, ___ und Judikative.", [["Exekutive"]], "Exekutive = ausführende Gewalt: Regierung und Verwaltung.")
order("Ordne die Schritte der Prüfung einer politischen These bzw. eines Programms in sinnvoller Reihenfolge.",
      ["Aussage und Quelle klären", "Interessen der Beteiligten bestimmen", "mit Grundgesetz und Verfassungsprinzipien abgleichen", "begründet urteilen"],
      "Programmaussagen werden vor dem Hintergrund der Verfassungsgrundsätze und unterschiedlicher Interessen beurteilt.")
free("Beurteile: Würden mehr Volksentscheide auf Bundesebene die Demokratie in Deutschland stärken?",
     "Mehr Volksentscheide könnten die Beteiligung erhöhen und Politik näher an die Bürger bringen. Sie bergen aber Risiken wie Vereinfachung komplexer Fragen und Gefährdung von Minderheitenrechten. Ich würde sie nur mit klaren Regeln einführen.",
     ["Eine Position ist erkennbar.", "Chancen und Risiken werden genannt.", "Die Position wird begründet."])
free("Ordne eine der Demokratietheorien (Identitäts-, Konkurrenz-, Konsenstheorie) einem aktuellen Beispiel zu und erkläre die Zuordnung.",
     "Ein Bürgerrat, in dem zufällig ausgewählte Menschen über eine Frage beraten, passt zur Konsenstheorie, weil dort Argumente und Verständigung im Mittelpunkt stehen.",
     ["Eine Theorie wird genannt.", "Ein passendes Beispiel wird genannt.", "Die Zuordnung wird begründet."], meinung=False)

# ------------------------------------------------------------------ Regierungssysteme, Wahlsysteme, Partizipation und Medien
topic("regierungssysteme")
mc("Was kennzeichnet ein parlamentarisches Regierungssystem?", ["Die Regierung wird vom Parlament gewählt oder getragen und ist von dessen Vertrauen abhängig.", "Das Staatsoberhaupt leitet die Regierung und wird direkt vom Volk gewählt.",
   "Es gibt kein Parlament.", "Die Regierung wird vom Gericht ernannt."], 0,
   "Beispiele: Deutschland, Großbritannien, Italien. Das Parlament kann die Regierung stürzen, und die Regierung kann unter Bedingungen das Parlament auflösen lassen.")
mc("Was kennzeichnet ein präsidentielles Regierungssystem wie das der USA?", ["Der Präsident ist zugleich Staatsoberhaupt und Regierungschef und wird unabhängig vom Kongress gewählt.", "Der Präsident wird vom Parlament gewählt und kann abgewählt werden.",
   "Es gibt keinen Präsidenten.", "Der Präsident ist ein Monarch."], 0,
   "Präsident und Kongress sind getrennt legitimiert. Dadurch entstehen „checks and balances“ (gegenseitige Kontrolle).")
mc("Was kennzeichnet ein semipräsidentielles System wie das Frankreichs?", ["Ein direkt gewählter Präsident mit starken Rechten steht neben einem Premierminister, der vom Parlamentsvertrauen abhängt.",
   "Der Präsident hat keine Macht.", "Der Premierminister wird vom Volk gewählt und ist Staatsoberhaupt.", "Es gibt kein Parlament."], 0,
   "Das Vertrauen der Nationalversammlung ist für die Regierung nötig. Der Präsident bestimmt wichtige Politikfelder wie Außen- und Sicherheitspolitik wesentlich mit.")
match("Ordne die Staaten dem Regierungssystem zu.",
      [["Deutschland", "parlamentarisches System"], ["USA", "präsidentielles System"], ["Frankreich", "semipräsidentielles System"]],
      "Die Zuordnung orientiert sich an der Stellung von Staatsoberhaupt, Regierung und Parlament.")
mc("Wie lange beträgt die reguläre Amtszeit des US-Präsidenten?", ["vier Jahre", "zwei Jahre", "fünf Jahre", "sechs Jahre"], 0,
   "Eine Wiederwahl ist nur einmal möglich (22. Zusatzartikel). Insgesamt sind also höchstens zwei Amtszeiten erlaubt.")
mc("Aus welchen beiden Kammern besteht der Kongress der USA?", ["Senat und Repräsentantenhaus", "Bundestag und Bundesrat", "Oberhaus und Unterhaus", "Nationalrat und Ständerat"], 0,
   "Der Senat vertritt die Bundesstaaten (je zwei Senatoren), das Repräsentantenhaus die Bevölkerung nach Größe der Staaten.")
mc("Wie wird der US-Präsident formal gewählt?", ["durch Wahlleute (Electoral College), die in den Bundesstaaten bestimmt werden", "durch das Parlament", "durch den Obersten Gerichtshof", "durch direkte Mehrheit aller Wähler im Land ohne Wahlleute"], 0,
   "Daher kann ein Kandidat die Mehrheit der Wahlleute gewinnen, ohne landesweit die meisten Stimmen erhalten zu haben.")
mc("Was bedeutet „Checks and Balances“ im politischen System der USA?", ["gegenseitige Kontrolle und Begrenzung der Gewalten", "Bankensystem", "Wahlkampfspenden", "ein Verfahren der Steuerberechnung"], 0,
   "Beispiele: Veto des Präsidenten, Zustimmungsrechte des Senats, Normenkontrolle durch den Supreme Court, Amtsenthebungsverfahren (Impeachment).")
mc("Was ist ein Impeachment-Verfahren?", ["ein Verfahren zur Amtsenthebung hoher Amtsträger", "eine Wahl", "eine Volksabstimmung", "ein Gesetz"], 0,
   "In den USA erhebt das Repräsentantenhaus die Anklage, der Senat entscheidet.")
mc("Was bezeichnet man in Frankreich als „Cohabitation“?", ["Präsident und Premierminister gehören verschiedenen politischen Lagern an.", "ein gemeinsamer Wohnsitz", "eine Wahlkoalition", "eine Volksabstimmung"], 0,
   "Das System bleibt arbeitsfähig, verlangt aber Kompromisse zwischen Präsident und Parlamentsmehrheit.")
mc("Welches Wahlsystem gilt bei Wahlen zum britischen Unterhaus?", ["Mehrheitswahl in Einerwahlkreisen", "reine Verhältniswahl", "Losverfahren", "Ernennung durch den Monarchen"], 0,
   "Wer im Wahlkreis die meisten Stimmen erhält, gewinnt den Sitz („first past the post“).")
match("Ordne die Merkmale dem Wahlsystem zu.",
      [["Mehrheitswahl", "Sieger im Wahlkreis erhält das Mandat"], ["Verhältniswahl", "Sitze richten sich nach dem Stimmenanteil der Parteien"]],
      "Die Wahlsysteme haben unterschiedliche Folgen: Mehrheitswahl begünstigt große Parteien und klare Mehrheiten, Verhältniswahl bildet die Vielfalt der Stimmen genauer ab.")
mc("Welche Wirkung wird der Mehrheitswahl häufig zugeschrieben?", ["Sie begünstigt Zwei-Parteien-Systeme und klare Regierungsmehrheiten.", "Sie führt immer zu vielen kleinen Parteien.", "Sie bildet jeden Stimmenanteil exakt ab.", "Sie verbietet Parteien."], 0,
   "Politikwissenschaftler sprechen vom Duverger-Gesetz. Es beschreibt eine Tendenz, kein Naturgesetz.")
mc("Welche Wirkung wird der Verhältniswahl häufig zugeschrieben?", ["Mehr Parteien im Parlament und häufiger Koalitionen", "immer Alleinregierungen", "Verbot kleiner Parteien", "keine Wahlbeteiligung"], 0,
   "Dafür bildet sie den Wählerwillen genauer ab. Nachteil: Regierungsbildung kann komplizierter sein.")
mc("Wie lässt sich das Wahlsystem zum Bundestag beschreiben?", ["personalisierte Verhältniswahl", "reine Mehrheitswahl", "Losverfahren", "Ständewahl"], 0,
   "Mit der Erststimme wird eine Person im Wahlkreis gewählt, mit der Zweitstimme eine Landesliste. Das Verhältnis der Zweitstimmen bestimmt die Sitzverteilung.")
mc("Was bewirkt die Fünf-Prozent-Klausel bei Bundestagswahlen?", ["Parteien unter fünf Prozent der Zweitstimmen ziehen grundsätzlich nicht in den Bundestag ein.", "Mehr als fünf Parteien sind verboten.", "Jede Partei erhält fünf Sitze.",
   "Es dürfen nur fünf Prozent wählen."], 0,
   "Sie soll Zersplitterung des Parlaments verhindern. Ausnahme: Grundmandatsklausel bei mindestens drei gewonnenen Direktmandaten.")
mc("Was versteht man unter „konstruktivem Misstrauensvotum“ (Art. 67 GG)?", ["Der Bundestag kann den Kanzler nur abwählen, indem er gleichzeitig mit Mehrheit einen Nachfolger wählt.", "Der Bundestag kann den Kanzler jederzeit ohne Nachfolger stürzen.",
   "Das Volk wählt den Kanzler ab.", "Der Bundespräsident entlässt den Kanzler."], 0,
   "Das soll Regierungslosigkeit wie in der Weimarer Republik verhindern. Es wurde 1982 erfolgreich eingesetzt (Schmidt → Kohl); 1972 scheiterte ein Versuch gegen Brandt.")
mc("Was geschieht bei der Vertrauensfrage nach Art. 68 GG?", ["Der Bundeskanzler beantragt, dass ihm der Bundestag das Vertrauen ausspricht.", "Die Bürger bewerten die Regierung.", "Der Bundesrat stimmt über den Kanzler ab.", "Der Bundespräsident befragt den Kanzler."], 0,
   "Verliert der Kanzler die Abstimmung, kann der Bundespräsident auf seinen Vorschlag den Bundestag auflösen.")
mc("Welche Rolle hat der Bundespräsident im parlamentarischen System Deutschlands?", ["überwiegend repräsentative Aufgaben, wenige politische Befugnisse", "Er leitet die Regierung.", "Er erlässt allein Gesetze.", "Er ist Oberbefehlshaber im Frieden."], 0,
   "Der Bundespräsident wird von der Bundesversammlung gewählt, nicht direkt vom Volk. Das entspricht den Lehren aus der Weimarer Republik.")
mc("Wer wählt den Bundeskanzler?", ["der Bundestag", "das Volk direkt", "der Bundesrat", "der Bundespräsident allein"], 0,
   "Der Bundespräsident schlägt vor, der Bundestag wählt ohne Aussprache mit der Mehrheit seiner Mitglieder (Art. 63 GG).")
mc("Welches System hat die Schweiz in Bezug auf die Regierung?", ["Direktorialsystem mit einem siebenköpfigen Bundesrat und starken direktdemokratischen Elementen", "Monarchie", "präsidentielles System wie die USA", "Einparteienstaat"], 0,
   "Der Bundesrat wird vom Parlament gewählt und ist kollegial. Volksinitiativen und Referenden sind häufig.")
mc("Welche Besonderheit hat das politische System Großbritanniens?", ["Es gibt keine einheitliche geschriebene Verfassung; die Monarchie ist rein repräsentativ.", "Es gibt keinen Premierminister.", "Der König regiert absolut.", "Es gibt kein Parlament."], 0,
   "Die britische Verfassung besteht aus Gesetzen, Gerichtsurteilen und Konventionen. Das Parlament ist souverän („Westminster-Modell“).")
mc("Welcher Unterschied besteht zwischen einem Staatsoberhaupt und einem Regierungschef?", ["Das Staatsoberhaupt repräsentiert den Staat; der Regierungschef leitet die Regierungsgeschäfte.", "Es gibt keinen Unterschied.",
   "Der Regierungschef repräsentiert nur.", "Beides ist immer dieselbe Person."], 0,
   "In den USA sind beide Ämter in einer Person vereint, in Deutschland getrennt (Bundespräsident und Bundeskanzler).")
cloze("In Deutschland sind das Amt des Staatsoberhaupts (Bundes___) und des Regierungschefs (Bundes___) getrennt.", [["präsident", "praesident"], ["kanzler"]],
      "Diese Trennung ist typisch für parlamentarische Demokratien.")
tf("Im präsidentiellen System der USA kann das Parlament den Präsidenten jederzeit durch ein Misstrauensvotum abwählen.", False,
   "Falsch. Nur durch das Amtsenthebungsverfahren (Impeachment) und nur bei schweren Vergehen.")
match("Ordne die Formen politischer Beteiligung zu.",
      [["Wahl", "konventionelle Beteiligung"], ["Mitarbeit in einer Partei", "konventionelle Beteiligung in einer Organisation"],
       ["Online-Petition", "digitale Beteiligung"], ["Demonstration", "Protestform"]],
      "Konventionelle Beteiligung läuft in etablierten Verfahren, nicht-konventionelle Formen sind z. B. Protest, Boykott oder Online-Kampagnen.")
multi("Welche der Formen zählen zu nicht-konventioneller politischer Partizipation?", ["Demonstration", "Boykott von Produkten", "Online-Kampagne", "Stimmabgabe bei der Bundestagswahl", "Unterschriftensammlung für ein Bürgerbegehren"], [0, 1, 2],
      "Die Stimmabgabe ist klassische konventionelle Partizipation. Bürgerbegehren sind ein rechtlich geregeltes Verfahren der direkten Demokratie.")
mc("Was ist ein Bürgerrat?", ["eine zufällig ausgewählte Gruppe von Bürgern, die zu einem Thema berät und Empfehlungen ausspricht", "ein Teil des Bundesrates", "eine Partei", "eine Behörde für Ausweise"], 0,
   "Bürgerräte sollen die Bevölkerung abbilden. Ihre Empfehlungen sind meist nicht bindend.")
mc("Worin besteht ein Unterschied zwischen Volksbegehren und Volksentscheid auf Landesebene?", ["Das Volksbegehren sammelt Unterstützung für ein Gesetz, der Volksentscheid stimmt darüber ab.", "Sie sind identisch.", "Volksbegehren sind verboten.",
   "Der Volksentscheid findet vor dem Volksbegehren statt."], 0,
   "In den Ländern gibt es unterschiedliche Regeln. In Thüringen sind Volksbegehren und Volksentscheid in der Landesverfassung vorgesehen.")
mc("Welches Recht erlaubt es jedem, sich schriftlich mit Bitten oder Beschwerden an Behörden oder Volksvertretungen zu wenden?", ["das Petitionsrecht (Art. 17 GG)", "das Streikrecht", "das Wahlrecht", "das Briefgeheimnis"], 0,
   "Jeder kann Petitionen einreichen, auch Minderjährige. Der Petitionsausschuss des Bundestages prüft sie.")
mc("Welche Chance und welches Risiko verbindet man mit E-Demokratie?", ["Chance: leichtere Beteiligung; Risiko: Manipulation und digitale Spaltung", "Chance: Wegfall von Wahlen; Risiko: keines", "Chance: weniger Information; Risiko: mehr Teilnahme", "Es gibt keine Chancen."], 0,
   "Digitale Tools können Beteiligung erleichtern, aber nicht alle haben gleichen Zugang. Zudem sind Sicherheit und Desinformation Probleme.")
mc("Was ist ein Argument für mehr direkte Demokratie?", ["Bürger können unmittelbar über Sachfragen entscheiden und fühlen sich ernster genommen.", "Entscheidungen werden immer besser.", "Minderheiten sind immer geschützt.", "Parlamente werden überflüssig."], 0,
   "Gegenargumente: komplexe Themen, Einfluss von Kampagnen und Gefahr, dass Minderheiten überstimmt werden.")
mc("Was ist ein Argument gegen reine direkte Demokratie in großen Staaten?", ["Komplexe Themen lassen sich schwer auf Ja-oder-Nein-Fragen verkürzen.", "Sie ist zu teuer, weil Abgeordnete fehlen.", "Sie ist immer verboten.", "Sie hat keine Befürworter."], 0,
   "Zudem können Mehrheiten Rechte von Minderheiten verletzen, wenn der Schutz nicht verfassungsrechtlich abgesichert ist.")
mc("Was versteht man unter Medialisierung der Politik?", ["Politik richtet sich zunehmend nach den Regeln und Logiken der Medien.", "Politiker lesen keine Zeitung mehr.", "Medien werden abgeschafft.", "Medien entscheiden Wahlen rechtlich."], 0,
   "Politische Kommunikation wird kürzer, bildlicher und stärker auf Aufmerksamkeit ausgerichtet.")
mc("Was bedeutet Personalisierung von Politik?", ["Persönlichkeit und Auftreten von Kandidaten gewinnen gegenüber Inhalten an Bedeutung.", "Jeder Bürger erhält einen eigenen Abgeordneten.", "Parteien werden verboten.", "Nur Einzelne dürfen wählen."], 0,
   "Wahlkämpfe konzentrieren sich oft auf Spitzenkandidaten. Das kann Aufmerksamkeit erhöhen, aber Inhalte in den Hintergrund drängen.")
mc("Was versteht man unter Agenda-Setting?", ["Medien beeinflussen, welche Themen als wichtig wahrgenommen werden.", "Die Tagesordnung im Bundestag wird festgelegt.", "Ein Parteitag wird vorbereitet.", "Termine werden gestrichen."], 0,
   "Medien bestimmen nicht, was Menschen denken, aber stark, worüber sie nachdenken.")
mc("Wie nennt man Personen oder Institutionen, die entscheiden, welche Nachrichten veröffentlicht werden?", ["Gatekeeper (Schleusenwärter)", "Whistleblower", "Lobbyisten", "Moderatoren"], 0,
   "Redaktionen wählen aus der Informationsflut aus. In sozialen Netzwerken übernehmen Algorithmen teilweise diese Rolle.")
mc("Was bezeichnet der Begriff „Filterblase“?", ["Nutzer sehen durch Algorithmen vor allem Inhalte, die ihren bisherigen Interessen und Ansichten entsprechen.", "eine Wasserfilteranlage", "eine Zeitungsredaktion", "eine Partei"], 0,
   "Das kann die Wahrnehmung anderer Sichtweisen verringern. Wie stark der Effekt tatsächlich ist, ist in der Forschung umstritten.")
mc("Was ist eine „Echokammer“ in sozialen Medien?", ["ein Umfeld, in dem ähnliche Meinungen verstärkt wiederholt werden und abweichende kaum vorkommen", "ein schalldichter Raum", "ein Forum für Streit", "ein Sendeformat im Fernsehen"], 0,
   "Echokammern können Polarisierung verstärken, wenn kaum Kontakt mit anderen Sichtweisen besteht.")
mc("Welche Aufgabe haben Medien in der Demokratie nach klassischer Vorstellung?", ["informieren, Kritik und Kontrolle üben und zur Meinungsbildung beitragen", "Regierungsentscheidungen fällen", "Gesetze beschließen", "Wahlen durchführen"], 0,
   "Man spricht von der „vierten Gewalt“, obwohl Medien rechtlich keine Staatsgewalt sind.")
tf("Medien werden in der Demokratie häufig „vierte Gewalt“ genannt, sind aber keine Staatsgewalt im Sinne des Grundgesetzes.", True,
   "Richtig. Der Begriff bezieht sich auf ihre Kontrollfunktion.")
mc("Was ist Framing in der politischen Kommunikation?", ["die Einordnung eines Themas in einen bestimmten Deutungsrahmen, der die Wahrnehmung beeinflusst", "das Einrahmen von Bildern", "ein Wahlverfahren", "ein Verfahren der Stimmenauszählung"], 0,
   "Dieselbe Maßnahme kann als „Entlastung“ oder „Kürzung“ beschrieben werden, je nach Interessen.")
mc("Welche Maßnahme hilft bei der Prüfung von Informationen aus sozialen Netzwerken?", ["Quelle prüfen, mehrere Medien vergleichen und Faktencheck-Angebote nutzen", "nur die erste Meldung glauben", "nur Videos ansehen", "Kommentare zählen"], 0,
   "Quellenkritik ist ein Kernbestandteil der Medienkompetenz.")
mc("Wie nennt man bewusst verbreitete falsche Informationen, die täuschen sollen?", ["Desinformation", "Berichterstattung", "Bildung", "Kommentar"], 0,
   "Davon unterscheidet man Fehlinformation (ohne Täuschungsabsicht) und Propaganda (systematische Beeinflussung).")
mc("Welches Gericht entscheidet in Streitigkeiten zwischen Verfassungsorganen im Bund?", ["das Bundesverfassungsgericht", "der Bundesgerichtshof", "das Landgericht", "der Europäische Gerichtshof"], 0,
   "Solche Organstreitverfahren gehören zu den Aufgaben des Bundesverfassungsgerichts in Karlsruhe.")
order("Ordne die Schritte vom Wahlkampf zur Regierungsbildung nach der Bundestagswahl in eine sinnvolle Reihenfolge.",
      ["Wahl des Bundestages", "Koalitionsverhandlungen der Parteien", "Wahl des Bundeskanzlers im Bundestag", "Ernennung der Bundesminister durch den Bundespräsidenten"],
      "Der Bundestag tritt spätestens 30 Tage nach der Wahl zusammen. Der Kanzler wird gewählt und die Minister werden auf seinen Vorschlag ernannt.")
tf("Bei Bundestagswahlen gilt das aktive Wahlrecht ab 18 Jahren.", True,
   "Richtig. Bei Europawahlen dürfen in Deutschland bereits 16-Jährige wählen.")
free("Soll das Wahlalter bei Bundestagswahlen auf 16 Jahre gesenkt werden? Begründe.",
     "Ich bin dafür, weil auch 16-Jährige von politischen Entscheidungen betroffen sind und sich informieren können. Dagegen spricht, dass Reife und Erfahrung unterschiedlich sind. Eine bessere politische Bildung könnte helfen.",
     ["Eine Position ist erkennbar.", "Mindestens ein Argument wird genannt.", "Ein Gegenargument wird beachtet."])
free("Vergleiche kurz zwei Regierungssysteme (z. B. Deutschland und USA) in zwei Punkten.",
     "In Deutschland wird der Kanzler vom Bundestag gewählt und kann abgewählt werden, in den USA wird der Präsident getrennt vom Kongress gewählt. In Deutschland sind Staatsoberhaupt und Regierungschef getrennt, in den USA nicht.",
     ["Zwei Vergleichspunkte werden genannt.", "Die Aussagen sind fachlich richtig."], meinung=False)
cloze("Bei einer ___wahl entscheidet im Wahlkreis die Stimmenmehrheit; bei einer ___wahl richtet sich die Sitzverteilung nach dem Stimmenanteil.", [["Mehrheits", "Mehrheit"], ["Verhältnis", "Verhältnis-"]],
      "Das deutsche System verbindet beide Prinzipien zur personalisierten Verhältniswahl.")

# ------------------------------------------------------------------ Die Europäische Union: Institutionen, Politik und Zukunft
topic("eu_oberstufe")
mc("Welches Hauptmotiv stand am Beginn der europäischen Einigung nach 1945?", ["dauerhaft Frieden sichern und Wiederaufbau durch wirtschaftliche Zusammenarbeit fördern", "Eroberung neuer Kolonien", "Abschaffung aller Grenzen weltweit", "Bildung einer Weltregierung"], 0,
   "Der Schuman-Plan von 1950 wollte Kohle und Stahl unter gemeinsame Kontrolle stellen, damit ein Krieg zwischen Frankreich und Deutschland „nicht nur undenkbar, sondern materiell unmöglich“ wird.")
order("Ordne diese Stationen der europäischen Integration zeitlich.",
      ["Montanunion (EGKS) 1951", "Römische Verträge 1957", "Vertrag von Maastricht 1992", "Einführung des Euro-Bargelds 2002", "Vertrag von Lissabon 2009"],
      "Der Weg führte von einer Wirtschaftsgemeinschaft zur politischen Union mit gemeinsamer Währung.")
mc("Wer gilt als Initiator des Plans zur Montanunion?", ["der französische Außenminister Robert Schuman", "Winston Churchill", "Konrad Adenauer allein", "Willy Brandt"], 0,
   "Der Schuman-Plan wurde am 9. Mai 1950 vorgestellt. Der 9. Mai ist heute „Europatag“.")
mc("Welche Sechs gründeten 1951 die Montanunion?", ["Belgien, Frankreich, Italien, Luxemburg, Niederlande und die Bundesrepublik Deutschland", "Deutschland, Österreich, Polen, Spanien, Schweden, Irland",
   "Frankreich, Spanien, Portugal, Griechenland, Italien, Malta", "Großbritannien, Frankreich, USA, Deutschland, Italien, Kanada"], 0,
   "Diese sechs Staaten gründeten später auch EWG und Euratom (1957).")
mc("Welcher Vertrag schuf 1992/93 die Europäische Union mit den Euro-Konvergenzkriterien?", ["der Vertrag von Maastricht", "der Vertrag von Versailles", "der Vertrag von Rom", "der Vertrag von Lissabon"], 0,
   "Maastricht begründete die Europäische Union mit drei Säulen und leitete die Wirtschafts- und Währungsunion ein.")
mc("Was bedeutet der Vertrag von Lissabon (in Kraft seit 2009) vor allem?", ["Er ist die aktuelle vertragliche Grundlage der EU; er stärkte das Europäische Parlament und schuf das Amt des Präsidenten des Europäischen Rates.", "Er löste die EU auf.", "Er führte den Euro ein.", "Er gründete die NATO."], 0,
   "Die Grundrechtecharta wurde rechtsverbindlich.")
mc("Wie viele Mitgliedstaaten hat die EU nach dem Austritt Großbritanniens (2020)?", ["27", "28", "25", "30"], 0,
   "Großbritannien verließ die EU zum 31. Januar 2020. Dies war der erste Austritt eines Mitgliedstaats.")
mc("Welcher Artikel des EU-Vertrags regelt den Austritt eines Mitgliedstaats?", ["Art. 50 EUV", "Art. 1 GG", "Art. 20 GG", "Art. 5 EUV"], 0,
   "Der Austritt erfolgt nach Mitteilung und Verhandlung eines Austrittsabkommens.")
mc("Welche Werte nennt Art. 2 des EU-Vertrags als Grundlage der Union?", ["Menschenwürde, Freiheit, Demokratie, Gleichheit, Rechtsstaatlichkeit und Menschenrechte", "Profit, Wachstum und Wettbewerb", "Tradition und Gehorsam", "militärische Stärke"], 0,
   "Diese Werte sind gemeinsam für alle Mitgliedstaaten; ihre Verletzung kann Verfahren auslösen.")
match("Ordne die EU-Institutionen ihrer Aufgabe zu.",
      [["Europäischer Rat", "legt politische Leitlinien fest (Staats- und Regierungschefs)"], ["Rat der EU", "Vertreter der Regierungen, beschließt Gesetze mit"],
       ["Europäische Kommission", "schlägt Gesetze vor und überwacht die Verträge"], ["Europäisches Parlament", "direkt gewählte Vertretung der Bürger"]],
      "Die Institutionen arbeiten im Zusammenspiel; die Kommission hat das Initiativrecht.")
mc("Wer wählt das Europäische Parlament?", ["die Bürgerinnen und Bürger der EU in allgemeinen, unmittelbaren Wahlen", "die Regierungen allein", "der Europäische Rat", "der Gerichtshof"], 0,
   "Die Wahl findet alle fünf Jahre statt. Das Parlament hat 720 Abgeordnete (seit der Wahl 2024).")
mc("Wo hat der Europäische Gerichtshof (EuGH) seinen Sitz?", ["Luxemburg", "Brüssel", "Straßburg", "Frankfurt"], 0,
   "Der EuGH sichert die einheitliche Auslegung des EU-Rechts. Er entscheidet auch über Klagen gegen Mitgliedstaaten.")
mc("Wo hat die Europäische Zentralbank (EZB) ihren Sitz?", ["Frankfurt am Main", "Brüssel", "Paris", "Luxemburg"], 0,
   "Die EZB steuert die Geldpolitik des Euroraums und soll vor allem Preisstabilität sichern.")
mc("Welche Aufgabe hat die Europäische Kommission?", ["Sie schlägt Rechtsakte vor, führt sie aus und wacht als „Hüterin der Verträge“ über die Einhaltung des EU-Rechts.", "Sie entscheidet allein über Gesetze.", "Sie ist das Parlament der Länder.", "Sie führt Krieg."], 0,
   "Ihr Sitz ist Brüssel. Die Kommissionsmitglieder werden von den Mitgliedstaaten vorgeschlagen und vom Parlament bestätigt.")
mc("Wie läuft das ordentliche Gesetzgebungsverfahren der EU grundsätzlich ab?", ["Die Kommission schlägt vor; Europäisches Parlament und Rat der EU beschließen gemeinsam.", "Der Europäische Rat beschließt allein.", "Der EuGH formuliert Gesetze.", "Das Volk entscheidet per Referendum."], 0,
   "Das Parlament ist seit Lissabon in den meisten Bereichen gleichberechtigt mit dem Rat beteiligt.")
order("Ordne die Schritte des vereinfachten ordentlichen Gesetzgebungsverfahrens.",
      ["Vorschlag der Kommission", "Beratung und Änderungswünsche im Europäischen Parlament", "Beschluss des Rates der EU", "Verkündung und Inkrafttreten"],
      "Wenn Parlament und Rat sich nicht einigen, gibt es weitere Lesungen und einen Vermittlungsausschuss.")
mc("Was ist der Unterschied zwischen einer EU-Verordnung und einer EU-Richtlinie?", ["Eine Verordnung gilt unmittelbar in allen Mitgliedstaaten; eine Richtlinie muss erst in nationales Recht umgesetzt werden.",
   "Beide gelten nicht.", "Eine Richtlinie gilt unmittelbar; eine Verordnung ist nur Empfehlung.", "Es gibt keinen Unterschied."], 0,
   "Beispiel Verordnung: Datenschutz-Grundverordnung (DSGVO). Richtlinien lassen den Staaten Spielraum bei der Umsetzung.")
mc("Was bedeutet der Vorrang des Unionsrechts?", ["Im Konfliktfall geht das EU-Recht entgegenstehendem nationalem Recht vor.", "Nationale Gesetze gehen immer vor.", "EU-Recht gilt nicht für Staaten.", "Gerichte dürfen EU-Recht nicht anwenden."], 0,
   "Dieser Grundsatz wurde vom EuGH entwickelt und prägt das Verhältnis von EU und Mitgliedstaaten.")
mc("Was besagt das Subsidiaritätsprinzip in der EU?", ["Die EU wird nur tätig, wenn Ziele auf nationaler oder regionaler Ebene nicht ausreichend erreicht werden können.", "Die EU entscheidet alles.", "Staaten dürfen nichts entscheiden.", "Nur Gerichte entscheiden."], 0,
   "Das Prinzip soll Entscheidungen möglichst bürgernah halten.")
mc("Was bezeichnet die qualifizierte Mehrheit im Rat der EU?", ["mindestens 55 % der Mitgliedstaaten, die zusammen mindestens 65 % der EU-Bevölkerung vertreten", "einfache Mehrheit der Parlamentarier", "Zustimmung aller Staaten", "Zustimmung von zwei Staaten"], 0,
   "Das Verfahren bündelt Staatenzahl und Bevölkerungsgröße. Für einige sensible Bereiche ist Einstimmigkeit nötig.")
match("Ordne die Grundfreiheiten des Binnenmarkts den Beispielen zu.",
      [["freier Warenverkehr", "Ein Händler verkauft Waren ohne Zölle in einem anderen EU-Land."], ["Personenfreizügigkeit", "Jonas arbeitet in einem anderen EU-Staat."],
       ["Dienstleistungsfreiheit", "Ein Handwerksbetrieb arbeitet vorübergehend im Nachbarland."], ["freier Kapitalverkehr", "Ben überweist Geld problemlos innerhalb der EU."]],
      "Der Binnenmarkt garantiert die „vier Freiheiten“: Waren, Personen, Dienstleistungen und Kapital.")
mc("Was regelt das Schengener Abkommen?", ["Den Wegfall systematischer Grenzkontrollen zwischen den teilnehmenden Staaten.", "Die Einführung des Euro.", "Die Gründung der NATO.", "Eine gemeinsame Armee."], 0,
   "Das Abkommen wurde 1985 unterzeichnet und trat 1995 in Kraft. Zeitweise können Kontrollen jedoch wieder eingeführt werden.")
mc("Welche Länder gehören zur Eurozone?", ["EU-Staaten, die den Euro als Währung eingeführt haben", "alle Staaten in Europa", "nur Deutschland und Frankreich", "alle Staaten der Welt"], 0,
   "Nicht alle EU-Staaten haben den Euro, z. B. Polen oder Schweden nutzen eigene Währungen.")
mc("Welche Aufgabe hat der Stabilitäts- und Wachstumspakt?", ["Er begrenzt Staatsdefizit und Schuldenstand, um die Stabilität der Währungsunion zu sichern.", "Er legt Löhne fest.", "Er verbietet Handel.", "Er regelt das Wahlrecht."], 0,
   "Die Grenzwerte sind 3 % des BIP für das jährliche Defizit und 60 % für den Schuldenstand.")
mc("Welche Kriterien müssen Beitrittskandidaten erfüllen (Kopenhagener Kriterien)?", ["politische (Demokratie, Rechtsstaat), wirtschaftliche (funktionierende Marktwirtschaft) und die Übernahme des EU-Rechts", "nur eine große Armee",
   "nur ein hohes Einkommen", "nur eine gemeinsame Sprache"], 0,
   "Die Kriterien wurden 1993 in Kopenhagen beschlossen.")
mc("Welche Aufgabe hat die Europäische Bürgerinitiative?", ["Eine Million Unterschriften aus mindestens sieben Mitgliedstaaten können die Kommission auffordern, einen Rechtsakt vorzuschlagen.", "Sie ersetzt die Wahlen.", "Sie ist ein Gericht.", "Sie verwaltet den Haushalt."], 0,
   "Sie ist ein Instrument direkter Beteiligung auf EU-Ebene, verpflichtet die Kommission aber nicht zum Handeln.")
mc("Was versteht man unter dem „demokratischen Defizit“ der EU?", ["Kritik, dass EU-Entscheidungen den Bürgern zu fern und ihre Legitimation unzureichend sei", "ein Haushaltsloch", "die Zahl der Wahlen", "ein Streik"], 0,
   "Befürworter verweisen darauf, dass das Parlament gestärkt wurde. Kritiker bemängeln u. a. die Rolle des Rates und die geringe Wahlbeteiligung.")
multi("Welche aktuellen Herausforderungen für die EU werden häufig genannt?", ["Migration und Asylpolitik", "Rechtsstaatlichkeit in einzelnen Mitgliedstaaten", "sicherheitspolitische Bedrohungen", "Klimaschutz und Energieversorgung", "zu viele Feiertage"], [0, 1, 2, 3],
      "Die letzte Option ist kein politisches Hauptproblem. Weitere Themen sind Wettbewerbsfähigkeit, Erweiterung und Euroskepsis.")
mc("Welche Folgen des russischen Angriffskriegs auf die Ukraine (seit 2022) beschäftigen die EU besonders?", ["Sicherheits- und Energiepolitik, Sanktionen und Aufnahme von Geflüchteten", "den Rückgang des Welthandels allein", "die Abschaffung des Euro", "die Auflösung der EU"], 0,
   "Die EU beschloss Sanktionspakete und unterstützt die Ukraine; das Land ist seit 2022 offizieller Beitrittskandidat.")
mc("Was bedeutet GASP?", ["Gemeinsame Außen- und Sicherheitspolitik", "Gemeinsame Agrarstrukturpolitik", "Gesamteuropäische Arbeitsstatistik", "Gesellschaft für Atomsicherheit"], 0,
   "In der GASP gilt meist Einstimmigkeit. Der Hohe Vertreter koordiniert sie.")
mc("Wie lässt sich die EU als globaler Akteur charakterisieren?", ["als große Wirtschafts- und Handelsmacht mit begrenzten Möglichkeiten in der Sicherheits- und Militärpolitik", "als Militärmacht ohne Handel", "als bedeutungsloser Akteur", "als Weltregierung"], 0,
   "Die EU nutzt Handel, Entwicklungspolitik und Regulierung. In der Sicherheitspolitik sind die Mitgliedstaaten oft uneinig.")
mc("Was beschreibt der Begriff „Brüssel-Effekt“?", ["Die EU-Regeln setzen faktisch Standards auch außerhalb der EU, weil Unternehmen sich an den großen Markt anpassen.", "Ein Wetterphänomen in Belgien", "Ein Hotelstreit", "Eine Steuer"], 0,
   "Die DSGVO ist ein Beispiel, an dem sich auch Unternehmen außerhalb der EU orientieren.")
tf("Der Euro ist die Währung aller 27 Mitgliedstaaten der EU.", False,
   "Falsch. Nicht alle Mitgliedstaaten haben den Euro eingeführt; mehrere behalten eigene Währungen.")
tf("Der Europäische Rat und der Rat der Europäischen Union sind dasselbe Gremium.", False,
   "Falsch. Der Europäische Rat besteht aus den Staats- und Regierungschefs und gibt Impulse; der Rat der EU besteht aus Fachministern und beschließt Gesetze.")
tf("Der Europäische Gerichtshof gehört nicht zum Europarat.", True,
   "Richtig. Der EuGH ist ein Organ der EU in Luxemburg. Der Europarat ist eine eigene Organisation in Straßburg, zu der auch der Europäische Gerichtshof für Menschenrechte gehört.")
mc("Wie heißt die Organisation mit Sitz in Straßburg, der der Europäische Gerichtshof für Menschenrechte angehört?", ["Europarat", "Europäische Union", "NATO", "OSZE"], 0,
   "Der Europarat wurde 1949 gegründet und hat viel mehr Mitglieder als die EU. Er schützt Menschenrechte, die Europäische Menschenrechtskonvention ist sein wichtigstes Dokument.")
mc("Welche Auszeichnung erhielt die EU 2012?", ["den Friedensnobelpreis", "den Literaturnobelpreis", "den Nobelpreis für Physik", "keinen Preis"], 0,
   "Das Nobelkomitee würdigte die Rolle der EU für Frieden, Versöhnung, Demokratie und Menschenrechte in Europa.")
mc("Welche Rolle spielt die Grundrechtecharta der EU?", ["Sie schützt Grundrechte der Unionsbürger, wenn EU-Recht angewendet wird.", "Sie ersetzt das Grundgesetz vollständig.", "Sie regelt den Euro.", "Sie ist ein Wahlgesetz."], 0,
   "Sie wurde 2000 proklamiert und ist seit dem Vertrag von Lissabon rechtsverbindlich.")
mc("Welche Bedeutung hat das Programm Erasmus+ für die europäische Identität?", ["Es ermöglicht Auslandsaufenthalte für Lernen und Studium und fördert Begegnung zwischen jungen Europäern.", "Es ist ein Handelsabkommen.", "Es ist ein militärisches Bündnis.", "Es regelt den Euro."], 0,
   "Solche Programme sollen das Zugehörigkeitsgefühl zur Union stärken.")
mc("Welche Alltagsregel zeigt europäische Normen?", ["Roaming-Regeln, die zusätzliche Handykosten im EU-Ausland weitgehend abschaffen", "Landesweite Feiertage", "die Schulpflicht in Deutschland", "das Wahlalter bei Kommunalwahlen"], 0,
   "EU-Recht prägt den Alltag, z. B. bei Verbraucherschutz, Datenschutz und Reisen.")
mc("Was meint „differenzierte Integration“ („Europa der zwei Geschwindigkeiten“)?", ["Einige Staaten vertiefen die Zusammenarbeit schneller, andere folgen später oder nicht.", "Alle Staaten tun immer das Gleiche.", "Die EU löst sich auf.", "Staaten dürfen nur langsam fahren."], 0,
   "Beispiele sind der Euro und der Schengenraum, an denen nicht alle EU-Staaten teilnehmen.")
mc("Welche Zukunftsvision verfolgt ein „Bundesstaat Europa“?", ["Die EU entwickelt sich zu einem Staat mit starken gemeinsamen Institutionen, die Mitgliedstaaten behalten begrenzte Zuständigkeiten.", "Die EU wird aufgelöst.",
   "Die EU wird zu einer Monarchie.", "Staaten geben ihre Selbstständigkeit nie ab."], 0,
   "Diskutiert werden auch ein Staatenbund (Zusammenarbeit souveräner Staaten) und ein „Europa à la carte“.")
match("Ordne die Zukunftsszenarien der EU ihrer Kernidee zu.",
      [["Bundesstaat", "weitgehende Übertragung von Zuständigkeiten auf die EU"], ["Staatenbund", "Zusammenarbeit souveräner Staaten"], ["Kerneuropa", "kleinere Gruppe vertieft die Integration"],
       ["Rückbau", "Zuständigkeiten gehen an die Nationalstaaten zurück"]],
      "Die Szenarien sind Denkmodelle für die Zukunftsdiskussion.")
mc("Welche Aufgabe hat der Europäische Auswärtige Dienst?", ["Er unterstützt die gemeinsame Außenpolitik und den Hohen Vertreter für Außen- und Sicherheitspolitik.", "Er verwaltet Schulen.", "Er zahlt Renten.", "Er prüft Autos."], 0,
   "Er ist eine Art diplomatischer Dienst der EU mit Vertretungen in vielen Ländern.")
mc("Welches Ziel verfolgt die gemeinsame Agrarpolitik (GAP)?", ["Einkommen der Landwirte stützen, Versorgung sichern und ländliche Räume fördern", "Autoproduktion fördern", "den Handel mit Rüstung", "das Bildungswesen vereinheitlichen"], 0,
   "Sie ist ein großer Posten im EU-Haushalt und wird wegen Kosten und Umweltwirkungen diskutiert.")
mc("Woraus finanziert sich der EU-Haushalt überwiegend?", ["aus Beiträgen der Mitgliedstaaten und Eigenmitteln wie Zöllen", "aus Kirchensteuern", "aus Krediten bei Banken allein", "aus Lotterieeinnahmen"], 0,
   "Der Haushalt macht nur einen kleinen Teil der Wirtschaftsleistung der EU aus.")
cloze("Der erste Mitgliedstaat, der die EU verließ, war ___ (im Jahr ___).", [["Großbritannien", "das Vereinigte Königreich", "Vereinigtes Königreich", "UK"], ["2020"]],
      "Der Austritt wird als Brexit bezeichnet.")
cloze("Das Europäische Parlament wird alle ___ Jahre direkt gewählt; sein Hauptsitz ist ___.", [["fünf", "5"], ["Straßburg", "Strasbourg"]],
      "Das Parlament tagt in Straßburg, Ausschüsse und Zusatztagungen finden in Brüssel statt.")
short("Wie heißt die Währung, die in der Eurozone gilt?", ["Euro", "der Euro"], "Der Euro wurde 1999 als Buchgeld und 2002 als Bargeld eingeführt.")
free("Beurteile: Sollte die EU in der Außen- und Sicherheitspolitik stärker mit Mehrheit statt einstimmig entscheiden?",
     "Mehrheitsentscheidungen würden die EU handlungsfähiger machen, weil ein einzelner Staat nicht blockieren könnte. Andererseits könnten kleinere Staaten sich übergangen fühlen. Ich würde sie nur für klar abgegrenzte Bereiche einführen.",
     ["Eine Position ist erkennbar.", "Vorteile und Nachteile werden genannt.", "Die Position wird begründet."])
free("Welche Elemente deines Alltags sind von EU-Regeln geprägt? Nenne zwei Beispiele.",
     "Beim Reisen im Schengenraum gibt es keine Grenzkontrollen, und beim Handy gelten EU-Regeln zu Roaming. Auch der Datenschutz im Internet folgt der DSGVO.",
     ["Zwei Beispiele werden genannt.", "Die Beispiele sind zutreffend."], meinung=False)

# ------------------------------------------------------------------ Internationale Beziehungen: Konflikte, UNO, NATO und globale Herausforderungen
topic("internationale_bez")
mc("Wie unterscheiden sich Konflikt und Krieg?", ["Ein Konflikt ist ein Interessengegensatz; Krieg ist ein organisierter, mit Waffengewalt ausgetragener Konflikt.", "Beides ist dasselbe.", "Krieg ist ein friedlicher Streit.", "Konflikte gibt es nur zwischen Staaten."], 0,
   "Nicht jeder Konflikt führt zu Gewalt. Konflikte lassen sich oft durch Verhandlungen, Vermittlung oder Recht friedlich bearbeiten.")
mc("Was bedeutet „negativer Frieden“ nach Johan Galtung?", ["Abwesenheit von direkter Gewalt, z. B. Krieg", "Frieden ohne Regeln", "Frieden, der schlecht ist", "dauerhaftes Chaos"], 0,
   "Beim positiven Frieden kommen soziale Gerechtigkeit und Abbau struktureller Gewalt hinzu.")
mc("Was versteht man unter „struktureller Gewalt“ bei Galtung?", ["Gewalt, die in gesellschaftlichen Strukturen liegt, z. B. durch Armut und ungleiche Chancen", "Gewalt mit Waffen", "Gewalt durch Naturkatastrophen", "Gewalt durch Schiedsrichter"], 0,
   "Strukturelle Gewalt schädigt Menschen, ohne dass es eine Person gibt, die direkt Gewalt ausübt.")
mc("Was kennzeichnet einen „erweiterten Sicherheitsbegriff“?", ["Sicherheit umfasst nicht nur militärische Bedrohungen, sondern auch Umwelt, Wirtschaft, Gesundheit und Cybersicherheit.", "Sicherheit meint nur Streitkräfte.", "Sicherheit gibt es nicht.", "Sicherheit betrifft nur Polizei."], 0,
   "Nach dem Ende des Kalten Krieges wurde Sicherheit breiter verstanden, z. B. auch als Schutz vor Klimafolgen oder Pandemien.")
match("Ordne die Theorien der Internationalen Beziehungen ihrer Grundannahme zu.",
      [["Realismus", "Staaten streben nach Macht und Sicherheit in einem anarchischen System."], ["Liberalismus/Institutionalismus", "Zusammenarbeit und Institutionen fördern Frieden."],
       ["Konstruktivismus", "Ideen, Normen und Identitäten prägen das Handeln der Staaten."]],
      "Jede Theorie betont andere Faktoren: Macht, Institutionen oder Ideen.")
mc("Was beschreibt das „Sicherheitsdilemma“?", ["Wenn ein Staat aufrüstet, um sicherer zu sein, fühlen sich andere bedroht und rüsten ebenfalls auf.", "Ein Staat ist immer sicher.", "Rüstung schafft Frieden ohne Nebenwirkungen.", "Verträge sind unnötig."], 0,
   "Das Dilemma kann zu Rüstungsspiralen führen, obwohl niemand Krieg will.")
mc("Welcher Wissenschaftler gilt als wichtiger Vertreter des klassischen Realismus?", ["Hans Morgenthau", "Karl Marx", "Immanuel Kant", "Adam Smith"], 0,
   "Morgenthau sah Macht als zentralen Begriff der internationalen Politik.")
mc("Welche Idee von Immanuel Kant („Zum ewigen Frieden“, 1795) wird für die Friedensforschung genutzt?", ["Republikanische Staaten, ein Völkerbund und Weltbürgerrecht können Frieden fördern.", "Nur Krieg schafft Ordnung.", "Staaten brauchen keine Gesetze.", "Kriege sind natürlich."], 0,
   "Daraus entwickelte sich u. a. die Theorie des „demokratischen Friedens“: Demokratien führen selten Krieg gegeneinander.")
mc("Wie wird eine Weltordnung mit einer dominierenden Supermacht bezeichnet?", ["unipolar", "bipolar", "multipolar", "anarchisch"], 0,
   "Die Zeit nach 1990 wurde zeitweise als unipolar (USA) beschrieben. Heute sprechen viele von zunehmender Multipolarität.")
mc("Wie nennt man die Weltordnung zur Zeit des Kalten Krieges zwischen USA und Sowjetunion?", ["bipolar", "unipolar", "multipolar", "föderal"], 0,
   "Zwei Blöcke standen sich gegenüber: NATO und Warschauer Pakt.")
mc("Wann wurde die UNO gegründet?", ["1945", "1919", "1989", "2001"], 0,
   "Die Charta der Vereinten Nationen trat am 24. Oktober 1945 in Kraft. Der Völkerbund (1919) war der Vorläufer.")
mc("Wo befindet sich der Hauptsitz der UNO?", ["New York", "Genf", "Brüssel", "Den Haag"], 0,
   "Wichtige Nebensitze sind Genf, Wien und Nairobi. Der Internationale Gerichtshof sitzt in Den Haag.")
mc("Wie viele ständige Mitglieder mit Vetorecht hat der UN-Sicherheitsrat?", ["fünf", "drei", "zehn", "fünfzehn"], 0,
   "Ständige Mitglieder sind die USA, Russland, China, Frankreich und Großbritannien. Hinzu kommen zehn nichtständige Mitglieder, die für zwei Jahre gewählt werden.")
multi("Welche Staaten sind ständige Mitglieder des UN-Sicherheitsrats?", ["USA", "Russland", "China", "Frankreich", "Deutschland"], [0, 1, 2, 3],
      "Deutschland ist kein ständiges Mitglied, strebt aber seit Langem eine Reform des Sicherheitsrats an.")
mc("Welche Folge hat das Veto eines ständigen Mitglieds im Sicherheitsrat?", ["Die Resolution kommt nicht zustande, auch wenn die übrigen Mitglieder zustimmen.", "Die Resolution gilt trotzdem.", "Die Vollversammlung wird aufgelöst.", "Das Mitglied verliert den Sitz."], 0,
   "Das Vetorecht wird kritisiert, weil es den Sicherheitsrat bei Konflikten blockieren kann, an denen ein ständiges Mitglied beteiligt ist.")
mc("Welche Aufgabe hat die UN-Generalversammlung?", ["Sie ist das Beratungsorgan, in dem jeder Mitgliedstaat eine Stimme hat.", "Sie ist ein Gericht.", "Sie ist eine Armee.", "Sie ist ein Verwaltungsgericht."], 0,
   "Ihre Beschlüsse sind meist Empfehlungen. Sie wählt u. a. nichtständige Mitglieder des Sicherheitsrats.")
mc("Welche Aufgabe haben UN-Friedensmissionen („Blauhelme“)?", ["Waffenstillstände überwachen und Friedensprozesse sichern, meist mit Zustimmung der Konfliktparteien", "Länder erobern", "Wahlen manipulieren", "Handel verbieten"], 0,
   "Die Soldaten und Polizisten werden von Mitgliedstaaten gestellt. Der Sicherheitsrat erteilt das Mandat.")
mc("Was legt das Gewaltverbot in Art. 2 Abs. 4 der UN-Charta fest?", ["Staaten dürfen keine Gewalt gegen die territoriale Unversehrtheit oder politische Unabhängigkeit anderer Staaten anwenden.", "Staaten dürfen immer Gewalt anwenden.",
   "Gewalt ist nur Frauen verboten.", "Gewalt darf nur der Papst erlauben."], 0,
   "Ausnahmen sind das Recht auf Selbstverteidigung (Art. 51) und Maßnahmen, die der Sicherheitsrat beschließt.")
mc("Was ist die Allgemeine Erklärung der Menschenrechte (1948)?", ["eine Resolution der UN-Generalversammlung, die grundlegende Rechte aller Menschen formuliert", "ein Strafgesetzbuch", "ein Militärvertrag", "ein Handelsabkommen"], 0,
   "Sie wurde am 10. Dezember 1948 angenommen und ist rechtlich zunächst nicht bindend, prägte aber spätere Verträge.")
mc("Wann wurde die NATO gegründet?", ["1949", "1939", "1969", "1991"], 0,
   "Der Nordatlantikvertrag wurde am 4. April 1949 in Washington unterzeichnet. Die Bundesrepublik trat 1955 bei.")
mc("Was regelt Artikel 5 des Nordatlantikvertrags?", ["Ein bewaffneter Angriff auf einen Bündnispartner gilt als Angriff auf alle; sie leisten Beistand.", "Alle Mitglieder zahlen gleich viel.", "Mitglieder dürfen nie Truppen entsenden.", "Es gibt keinen Beistand."], 0,
   "Der Bündnisfall wurde bisher einmal ausgerufen, nach den Terroranschlägen vom 11. September 2001.")
mc("Welcher Zusammenschluss war das militärische Bündnis des Ostblocks im Kalten Krieg?", ["der Warschauer Pakt", "die NATO", "die EU", "die OECD"], 0,
   "Er wurde 1955 gegründet und 1991 aufgelöst.")
mc("Wie unterscheidet sich die NATO von der UNO?", ["Die NATO ist ein regionales Verteidigungsbündnis; die UNO ist eine weltweite Organisation zur Friedenssicherung.", "Beide sind identisch.", "Die UNO ist ein Militärbündnis.", "Die NATO umfasst alle Staaten."], 0,
   "Die NATO beruht auf kollektiver Verteidigung, die UNO auf kollektiver Sicherheit.")
mc("Welche Organisation, der auch Russland und die USA angehören, setzt sich für Sicherheit und Zusammenarbeit in Europa ein?", ["die OSZE", "die NATO", "die EU", "die WTO"], 0,
   "Die OSZE (Organisation für Sicherheit und Zusammenarbeit in Europa) geht auf die KSZE-Schlussakte von Helsinki (1975) zurück und hat ihren Sitz in Wien.")
mc("Wofür steht NGO?", ["nichtstaatliche Organisation", "nationale Gerichtsorganisation", "Netzwerk für Gemeindeorganisation", "nordische Gesundheitsorganisation"], 0,
   "Beispiele sind Amnesty International, Greenpeace oder Ärzte ohne Grenzen. Sie beeinflussen internationale Politik, ohne Staaten zu sein.")
match("Ordne die Akteure der internationalen Politik zu.",
      [["Staat", "zwischenstaatlicher Akteur mit Gebiet und Gewaltmonopol"], ["UNO", "internationale Organisation von Staaten"], ["Amnesty International", "nichtstaatliche Organisation (NGO)"], ["multinationaler Konzern", "Wirtschaftsakteur"]],
      "Internationale Politik wird von staatlichen, zwischenstaatlichen und nichtstaatlichen Akteuren gestaltet.")
mc("Welches Gericht in Den Haag entscheidet über Streitigkeiten zwischen Staaten?", ["der Internationale Gerichtshof (IGH)", "der Internationale Strafgerichtshof (IStGH)", "das Bundesverfassungsgericht", "der Europäische Gerichtshof"], 0,
   "Der IGH ist das Hauptrechtsorgan der UNO. Der IStGH verfolgt dagegen Einzelpersonen wegen Völkermordes, Kriegsverbrechen und Verbrechen gegen die Menschlichkeit.")
mc("Was ist die Aufgabe des Internationalen Strafgerichtshofs (IStGH)?", ["Einzelpersonen wegen schwerster Verbrechen wie Völkermord und Kriegsverbrechen zur Verantwortung ziehen", "Handelsstreitigkeiten schlichten", "Wahlen überwachen", "Staatsgrenzen festlegen"], 0,
   "Grundlage ist das Römische Statut von 1998. Nicht alle Staaten sind Vertragsparteien.")
mc("Was bedeutet „Responsibility to Protect“ (Schutzverantwortung)?", ["Die Staatengemeinschaft soll Menschen vor Völkermord und Kriegsverbrechen schützen, wenn ein Staat dazu nicht willens oder fähig ist.", "Staaten dürfen immer eingreifen.", "Staaten schützen nur ihr Eigentum.", "Nur die NATO darf handeln."], 0,
   "Das Konzept wurde 2005 von den UN-Mitgliedstaaten angenommen. Seine Anwendung ist umstritten, weil es mit staatlicher Souveränität kollidieren kann.")
mc("Welches Dilemma entsteht oft bei einer humanitären Intervention?", ["Schutz bedrohter Menschen steht gegen Souveränität und das Risiko weiterer Gewalt.", "Kosten stehen gegen Gewinne.", "Wetter gegen Klima.", "Kein Dilemma."], 0,
   "Solche Abwägungen sind typisch für die Debatten im Sicherheitsrat und in der politischen Ethik.")
mc("Welche Länder und Regionen gelten als Beispiele für anhaltende Konfliktregionen?", ["Naher Osten, Ukraine, Sahel-Zone", "Island und Norwegen", "Luxemburg und Liechtenstein", "Malta und Zypern allein"], 0,
   "Konfliktlinien verlaufen oft entlang von Machtinteressen, Ressourcen, Identitäten und ungelösten Grenzfragen.")
mc("Was bezeichnet man als Kalter Krieg?", ["die Konfrontation zwischen Ost- und Westblock nach 1945 ohne direkten Krieg der Supermächte", "einen Winterkrieg", "einen Atomwaffentest", "eine Handelsmesse"], 0,
   "Er endete mit dem Zerfall der Sowjetunion 1991. Stellvertreterkriege fanden dennoch in verschiedenen Regionen statt.")
mc("Welches Prinzip steckt hinter Abschreckung im Atomzeitalter?", ["Wer angreift, muss mit vernichtender Vergeltung rechnen und lässt deshalb den Angriff.", "Wer Waffen besitzt, wird immer angegriffen.", "Atomwaffen gelten als Kriegsmittel ohne Folgen.", "Abschreckung bedeutet Abrüstung."], 0,
   "Das Gleichgewicht des Schreckens stabilisierte den Kalten Krieg, blieb aber riskant.")
mc("Was regelt der Atomwaffensperrvertrag (1968)?", ["Er soll die Verbreitung von Atomwaffen verhindern und Abrüstung fördern.", "Er verbietet Atomkraftwerke.", "Er erlaubt allen Staaten Atomwaffen.", "Er regelt den Uranhandel."], 0,
   "Nicht alle Staaten haben ihn unterzeichnet. Er ist Grundlage der internationalen Nichtverbreitungspolitik.")
mc("Welches Ziel hat das Pariser Klimaabkommen (2015)?", ["die Erderwärmung deutlich unter 2 Grad, möglichst auf 1,5 Grad, zu begrenzen", "die Abschaffung des Welthandels", "die Einführung einer Weltwährung", "ein Verbot von Autos"], 0,
   "Die Staaten legen eigene Klimabeiträge (NDCs) fest, die regelmäßig überprüft werden.")
mc("Welches Problem erschwert internationale Klimapolitik besonders?", ["Das Trittbrettfahrerproblem: Alle profitieren vom Klimaschutz, aber jeder Staat scheut Kosten.", "Es gibt keine Wissenschaft.", "Es gibt zu viel Gemeinsamkeit.", "Zu viele Regeln."], 0,
   "Klima ist ein globales öffentliches Gut. Verträge ohne Sanktionen setzen auf freiwillige Beiträge.")
mc("Was sind die Ziele für nachhaltige Entwicklung (SDGs)?", ["17 Ziele der UNO bis 2030, z. B. keine Armut, Bildung und Klimaschutz", "ein Rüstungsprogramm", "Ziele der NATO", "Wahlregeln der EU"], 0,
   "Die Agenda 2030 wurde 2015 beschlossen und gilt für alle Staaten.")
mc("Was regelt die Genfer Flüchtlingskonvention (1951)?", ["Rechte von Flüchtlingen und das Verbot, sie in Verfolgerstaaten zurückzuschicken (Non-Refoulement)", "den Warenverkehr", "den Handel mit Rüstungsgütern", "die Besteuerung"], 0,
   "Als Flüchtling gilt, wer wegen Rasse, Religion, Nationalität, politischer Überzeugung oder Zugehörigkeit zu einer sozialen Gruppe verfolgt wird.")
mc("Was ist ein Beispiel für Ressourcenkonflikte?", ["Streit um Wasser, Rohstoffe oder Ackerland", "Streit um Urlaub", "Streit um Fernsehsender", "Streit um Moden"], 0,
   "Knappheit kann bestehende Spannungen verschärfen, vor allem wenn Institutionen fehlen, die gerecht verteilen.")
mc("Welche Chance und welches Risiko verbindet sich mit künstlicher Intelligenz als globalem Thema?", ["Chance: Fortschritte in Medizin und Wirtschaft; Risiko: Missbrauch, Überwachung und Wettrüsten", "Chance: kein Risiko", "Risiko: keine Chance", "Beides ist unbedeutend"], 0,
   "Internationale Regeln für KI werden diskutiert, z. B. in der EU und bei der UNO.")
mc("Was ist die WTO?", ["die Welthandelsorganisation, die Regeln für den internationalen Handel setzt und Streitschlichtung anbietet", "eine Weltwetterorganisation", "ein Militärbündnis", "eine Hilfsorganisation"], 0,
   "Sie hat ihren Sitz in Genf.")
mc("Welche Aufgabe haben Weltbank und Internationaler Währungsfonds?", ["Entwicklungsfinanzierung (Weltbank) und Stabilisierung der Währungs- und Zahlungsfähigkeit (IWF)", "Wahlen überwachen", "Armeen führen", "Gerichtsurteile fällen"], 0,
   "Beide wurden 1944 in Bretton Woods gegründet.")
mc("Welche Gruppen von Staaten treffen sich regelmäßig zu Gipfeltreffen der wichtigsten Volkswirtschaften?", ["G7 und G20", "NATO und WTO", "EU und OSZE", "UNO und IWF"], 0,
   "Die G20 umfasst große Industrie- und Schwellenländer, die zusammen den Großteil der Weltwirtschaft ausmachen.")
tf("Die Vereinten Nationen verfügen über eine eigene ständige Armee.", False,
   "Falsch. Friedenstruppen werden von den Mitgliedstaaten bereitgestellt.")
tf("Die NATO ist eine Organisation der EU.", False,
   "Falsch. Die NATO ist ein eigenständiges Bündnis; nicht alle NATO-Mitglieder sind EU-Mitglieder (z. B. USA, Türkei) und nicht alle EU-Mitglieder sind in der NATO.")
tf("Der Internationale Strafgerichtshof verfolgt Staaten, nicht Einzelpersonen.", False,
   "Falsch. Er verfolgt Einzelpersonen, die schwerste Verbrechen begangen haben.")
tf("Nach dem Völkerrecht ist die Anwendung militärischer Gewalt zwischen Staaten grundsätzlich verboten.", True,
   "Richtig. Ausnahmen sind Selbstverteidigung und Beschlüsse des Sicherheitsrats.")
order("Ordne die Eskalationsstufen eines Konflikts von niedrig nach hoch.",
      ["Meinungsverschiedenheit", "Verhärtung der Positionen", "Drohungen und Sanktionen", "begrenzte Gewalt", "offener Krieg"],
      "Modelle der Konfliktforschung beschreiben, wie sich Konflikte steigern und in welchen Stadien Vermittlung möglich ist.")
order("Ordne den Weg einer UN-Sicherheitsratsresolution.",
      ["Entwurf wird eingebracht", "Beratung im Sicherheitsrat", "Abstimmung", "Annahme ohne Veto oder Ablehnung"],
      "Für Beschlüsse sind mindestens neun Stimmen nötig, und keines der ständigen Mitglieder darf ein Veto einlegen.")
cloze("Die NATO ist ein Bündnis der kollektiven ___; die UNO beruht auf dem Prinzip der kollektiven ___.", [["Verteidigung"], ["Sicherheit"]],
      "Bei kollektiver Verteidigung schützen sich die Mitglieder gegenseitig gegen Angriffe von außen; bei kollektiver Sicherheit wirken alle Mitglieder gegen einen Friedensbrecher in den eigenen Reihen.")
short("Wie heißt das Recht, das das Verhältnis zwischen Staaten und internationalen Organisationen regelt?", ["Völkerrecht", "das Völkerrecht"], "Das Völkerrecht beruht auf Verträgen und Gewohnheitsrecht, hat aber keine zentrale Durchsetzungsinstanz.")
free("Soll Deutschland mehr Verantwortung in internationalen Konflikten übernehmen, auch militärisch? Begründe deine Position.",
     "Ich finde, Deutschland sollte Verantwortung übernehmen, weil es als große Volkswirtschaft Sicherheit mitgestaltet. Der Einsatz von Militär sollte aber das letzte Mittel sein und ein klares Mandat haben.",
     ["Eine Position ist erkennbar.", "Es werden Argumente genannt.", "Ein Gegenargument oder eine Bedingung wird genannt."])
free("Nenne drei persönliche Handlungsmöglichkeiten im Kontext globaler Probleme wie dem Klimawandel und bewerte ihre Wirkung.",
     "Ich kann weniger Fleisch essen, Bahn statt Flugzeug nutzen und mich in einer Umweltgruppe engagieren. Die ersten beiden wirken direkt, aber klein; politisches Engagement kann größere Wirkung haben.",
     ["Drei Möglichkeiten werden genannt.", "Die Wirkung wird bewertet."], meinung=False)

# ------------------------------------------------------------------ Ausgabe

# 0.1.53: Themen für Klasse 7 (Schulen, die Sozialkunde früher beginnen), abgeleitet aus Klassenbuch-Einträgen
topic("fallanalyse")
FAHRRAD = "Fall: Ben leiht Mia sein Fahrrad für den Nachmittag. Mia stellt es ohne Schloss vor den Supermarkt. Als sie zurückkommt, ist es weg. Ben will, dass Mia ihm das Rad ersetzt. Mia sagt: „Ich habe es ja nicht gestohlen.“"
PAUSE = "Fall: In der großen Pause wollen die 7a und die 7b gleichzeitig auf dem einzigen Fußballplatz spielen. Die 7a war zuerst da. Die 7b sagt, sie habe gestern schon verzichtet. Die Hausordnung sagt: „Spielflächen sind gerecht zu teilen.“"
FOTO = "Fall: Lea fotografiert Tom beim Stolpern im Sportunterricht und stellt das Bild in den Klassenchat. Viele lachen. Tom möchte, dass das Bild gelöscht wird. Lea findet: „War doch nur Spaß.“"
order("Bringe die Schritte einer Fallanalyse in die richtige Reihenfolge.", ["Fall beschreiben", "Beteiligte und Interessen nennen", "Regeln prüfen", "Lösung beurteilen"], "Erst muss klar sein, was passiert ist. Dann schaut man auf die Beteiligten, auf die Regeln und bildet sich am Ende ein Urteil.", "Bevor du urteilst, musst du alles andere wissen.")
mc("Womit beginnt jede Fallanalyse?", ["mit der Frage, was genau passiert ist", "mit dem eigenen Urteil", "mit einer Strafe", "mit der Meinung der Mehrheit"], 0, "Zuerst klärt man den Sachverhalt, also die Tatsachen. Ein Urteil ohne Tatsachen wäre ein Vorurteil.", "Denke an eine Detektivin: Was tut sie zuerst?")
mc("Was ist ein „Sachverhalt“?", ["das, was tatsächlich passiert ist", "die Meinung eines Beteiligten", "eine Strafe", "ein Gesetz"], 0, "Der Sachverhalt beschreibt die Tatsachen eines Falls ohne Wertung.", "In dem Wort steckt „Sache“.")
multi("Welche Fragen helfen, den Sachverhalt zu klären?", ["Wer war beteiligt?", "Was ist passiert?", "Wann und wo war das?", "Wer ist mir sympathischer?", "Welche Strafe fände ich lustig?"], [0, 1, 2], "W-Fragen wie wer, was, wann und wo klären die Tatsachen. Sympathie gehört nicht dazu.", "Es sind typische W-Fragen nach Tatsachen.")
tf("In der Fallbeschreibung soll man schon schreiben, wen man für schuldig hält.", False, "Falsch. Die Beschreibung bleibt sachlich. Die Beurteilung kommt erst am Ende.", "Beschreiben und beurteilen sind zwei verschiedene Schritte.")
match("Ordne jedem Schritt die passende Frage zu.", [["Fall beschreiben", "Was ist passiert?"], ["Beteiligte und Interessen nennen", "Wer will was und warum?"], ["Regeln prüfen", "Welche Gesetze oder Absprachen gelten?"], ["Lösung beurteilen", "Welche Lösung ist gerecht und durchführbar?"]], "Jeder Schritt beantwortet eine eigene Frage.", "Suche in den Fragen nach Wörtern, die zum Schritt passen.")
short("Wie nennt man das, was eine Person in einem Streit erreichen möchte? (ein Wort, Einzahl)", ["Interesse", "Ziel", "Anliegen"], "Interessen sind Wünsche und Ziele, die hinter dem Verhalten stehen.", "Es beginnt mit „Int…“.")
mc(FAHRRAD + "\n\nWer sind die Beteiligten?", ["Ben und Mia", "nur Ben", "der Supermarkt und Ben", "nur der unbekannte Dieb"], 0, "Ben und Mia streiten miteinander. Der Dieb hat auch etwas getan, ist aber unbekannt und im Streit nicht dabei.", "Wer streitet hier mit wem?")
mc(FAHRRAD + "\n\nWelches Interesse hat Ben?", ["Er möchte sein Rad ersetzt bekommen.", "Er möchte Mia ein neues Rad schenken.", "Er möchte den Supermarkt schließen lassen.", "Er möchte künftig nie mehr Rad fahren."], 0, "Ben hat sein Rad verloren und möchte einen Ausgleich für den Schaden.", "Lies den Satz, der mit „Ben will“ beginnt.")
mc(FAHRRAD + "\n\nWelche Tatsache ist für die Beurteilung besonders wichtig?", ["Das Rad war nicht abgeschlossen.", "Es war Nachmittag.", "Der Laden war ein Supermarkt.", "Ben und Mia sind gleich alt."], 0, "Wer etwas ausleiht, soll sorgfältig damit umgehen. Ohne Schloss war das Rad leicht zu stehlen.", "Was hätte Mia anders machen können?")
tf(FAHRRAD + "\n\nAussage: Der Text nennt die Farbe des Fahrrads.", False, "Falsch. Davon steht nichts im Fall. In einer Fallanalyse darf man nichts dazuerfinden.", "Suche im Text nach einer Farbe.")
mc(FAHRRAD + "\n\nWelche Regel passt zu diesem Fall?", ["Mit geliehenen Sachen muss man sorgfältig umgehen.", "Wer zuerst kommt, mahlt zuerst.", "In der Schule herrscht Handyverbot.", "Rechts hat Vorfahrt."], 0, "Beim Leihen gilt: Man passt auf die Sache auf und gibt sie zurück. Das steht auch so im Bürgerlichen Gesetzbuch.", "Es geht um eine geliehene Sache.")
mc(FAHRRAD + "\n\nWelche Lösung nimmt beide Interessen ernst?", ["Mia beteiligt sich am Ersatz und sie melden den Diebstahl gemeinsam.", "Ben bekommt nichts und soll still sein.", "Mia muss Ben zehn Räder kaufen.", "Beide reden nie wieder miteinander."], 0, "Ben bekommt einen Ausgleich, und Mia wird nicht übermäßig belastet. Außerdem kann die Polizei nach dem Rad suchen.", "Suche eine Lösung, mit der beide leben können.")
mc(PAUSE + "\n\nWorum geht es in dem Konflikt?", ["um die Nutzung des Fußballplatzes", "um eine schlechte Note", "um ein gestohlenes Fahrrad", "um die Länge der Pause"], 0, "Beide Klassen wollen denselben Platz zur selben Zeit nutzen.", "Was wollen beide Klassen haben?")
mc(PAUSE + "\n\nMit welchem Argument begründet die 7a ihren Anspruch?", ["Sie war zuerst da.", "Sie hat gestern verzichtet.", "Sie hat mehr Schüler.", "Die Lehrerin hat es erlaubt."], 0, "Im Text steht: „Die 7a war zuerst da.“ Die anderen Gründe gehören zur 7b oder stehen gar nicht im Text.", "Achte auf 7a und 7b.")
mc(PAUSE + "\n\nMit welchem Argument begründet die 7b ihren Anspruch?", ["Sie hat gestern schon verzichtet.", "Sie war zuerst da.", "Sie spielt besser.", "Der Platz gehört ihr."], 0, "Die 7b verweist auf gestern. Sie findet, heute sei sie an der Reihe.", "Lies den dritten Satz des Falls.")
short(PAUSE + "\n\nWo steht die Regel, die hier gilt? (ein Wort)", ["Hausordnung", "in der Hausordnung"], "Der Fall nennt die Hausordnung: „Spielflächen sind gerecht zu teilen.“", "Es ist eine Ordnung, die für das ganze Schulhaus gilt.")
multi(PAUSE + "\n\nWelche Lösungen passen zur Hausordnung?", ["Die Klassen wechseln sich täglich ab.", "Jede Klasse spielt die halbe Pause.", "Es werden gemischte Mannschaften gebildet.", "Die stärkere Klasse vertreibt die andere.", "Nur die 7a darf immer spielen."], [0, 1, 2], "Abwechseln, Zeit teilen oder zusammen spielen ist gerecht. Vertreiben oder ein dauerndes Vorrecht verstößt gegen die Regel.", "Bei welchen Lösungen kommen beide Klassen dran?")
mc(FOTO + "\n\nWelches Interesse hat Tom?", ["Das Bild soll gelöscht werden.", "Das Bild soll auch andere Klassen erreichen.", "Lea soll noch mehr Bilder machen.", "Der Sportunterricht soll ausfallen."], 0, "Tom fühlt sich bloßgestellt und möchte, dass das Bild verschwindet.", "Lies den Satz, der mit „Tom möchte“ beginnt.")
mc(FOTO + "\n\nWelches Recht von Tom ist betroffen?", ["das Recht am eigenen Bild", "das Wahlrecht", "das Recht auf Eigentum", "das Streikrecht"], 0, "Bilder von Personen darf man grundsätzlich nur mit deren Einwilligung verbreiten. Das nennt man Recht am eigenen Bild.", "Es geht um ein Foto von ihm.")
tf(FOTO + "\n\nAussage: Weil Lea es als Spaß meinte, ist das Verbreiten des Bildes erlaubt.", False, "Falsch. Es kommt auf Toms Einwilligung an. Eine gute Absicht ersetzt sie nicht.", "Hat Tom zugestimmt?")
order(FOTO + "\n\nOrdne die Schritte der Fallanalyse.", ["Lea stellt ein Foto von Tom in den Chat.", "Tom will das Löschen, Lea meint es als Spaß.", "Das Recht am eigenen Bild schützt Tom.", "Lea löscht das Bild und entschuldigt sich."], "Zuerst der Fall, dann die Interessen, dann die Regel und zuletzt die Lösung.", "Fall, Interessen, Regel, Lösung.")
mc("Welcher Satz ist eine Tatsache?", ["Das Rad stand ohne Schloss vor dem Laden.", "Mia ist eine schlechte Freundin.", "Ben übertreibt total.", "So etwas macht man einfach nicht."], 0, "Eine Tatsache kann man überprüfen. Die anderen Sätze sind Wertungen.", "Welchen Satz könnte ein Zeuge bestätigen?")
mc("Welcher Satz ist eine Wertung?", ["Das war total unfair.", "Der Streit begann um 9:30 Uhr.", "Drei Schüler waren dabei.", "Der Ball flog gegen die Scheibe."], 0, "„Unfair“ ist ein Urteil. Uhrzeit, Anzahl und Ablauf lassen sich überprüfen.", "Welches Wort drückt eine Meinung aus?")
match("Tatsache oder Wertung? Ordne zu.", [["Die Scheibe ist zerbrochen.", "Tatsache: kann man überprüfen"], ["Paul ist immer so rücksichtslos.", "Wertung: drückt eine Meinung aus"]], "Der Schaden ist sichtbar. „Rücksichtslos“ ist ein Urteil über Paul.", "Was könnte man auf einem Foto sehen?")
mc("Warum hört man bei einem Fall immer beide Seiten an?", ["Jede Seite kennt Tatsachen, die der anderen fehlen.", "Damit das Gespräch länger dauert.", "Weil immer beide gleich schuldig sind.", "Damit niemand entscheiden muss."], 0, "Nur mit beiden Darstellungen bekommt man ein vollständiges Bild. Dieser Grundsatz gilt auch vor Gericht.", "Was fehlt, wenn nur einer erzählt?")
cloze("Eine Person, die einen Vorfall gesehen hat und davon berichten kann, heißt ___.", [["Zeuge", "Zeugin", "Augenzeuge", "Augenzeugin"]], "Zeuginnen und Zeugen helfen, den Sachverhalt zu klären.", "Es beginnt mit „Z“.")
mc("Zwei Zeugen erzählen denselben Unfall unterschiedlich. Was ist am wahrscheinlichsten?", ["Sie haben Verschiedenes gesehen oder sich anders erinnert.", "Einer lügt auf jeden Fall.", "Der Unfall ist nie passiert.", "Beide sind schuld."], 0, "Wahrnehmung und Erinnerung sind nie vollständig. Deshalb vergleicht man mehrere Aussagen.", "Standen beide an derselben Stelle?")
multi("Was gehört in den Schritt „Regeln prüfen“?", ["Gesetze", "Schulordnung", "Absprachen zwischen den Beteiligten", "die Haarfarbe der Beteiligten", "das Wetter von morgen"], [0, 1, 2], "Geprüft wird, was erlaubt, verboten oder abgemacht war.", "Was sagt dir, ob etwas erlaubt ist?")
mc("Was bedeutet es, eine Lösung zu „beurteilen“?", ["mit Gründen sagen, ob sie gut und gerecht ist", "sie auswendig lernen", "sie sofort ablehnen", "sie nur abschreiben"], 0, "Ein Urteil braucht Gründe und Maßstäbe, zum Beispiel Gerechtigkeit und Durchführbarkeit.", "In dem Wort steckt „Urteil“.")
multi("Welche Maßstäbe helfen, eine Lösung zu beurteilen?", ["Ist sie gerecht?", "Hält sie sich an die Regeln?", "Lässt sie sich umsetzen?", "Klingt sie möglichst kompliziert?"], [0, 1, 2], "Gerechtigkeit, Regeltreue und Umsetzbarkeit sind gute Maßstäbe.", "Eine gute Lösung muss nicht kompliziert sein.")
tf("Zu einem Fall kann es mehrere gut begründete Lösungen geben.", True, "Richtig. Wichtig ist, dass die Lösung begründet ist und zu Tatsachen und Regeln passt.", "Denke an den Streit um den Fußballplatz.")
mc("Ein Ball zerbricht eine Scheibe. Was untersucht man mit der Frage nach der Absicht?", ["ob es mit Vorsatz oder aus Versehen geschah", "wie teuer die Scheibe war", "wer den Ball gekauft hat", "wie groß die Scheibe war"], 0, "Absicht und Versehen werden unterschiedlich beurteilt. Den Schaden muss man trotzdem klären.", "Absicht heißt: Wollte die Person das?")
short("Eine Lösung, bei der beide Seiten etwas nachgeben, heißt …", ["Kompromiss"], "Beim Kompromiss bekommt niemand alles, aber jeder etwas.", "Es beginnt mit „Kom…“.")
match("Ordne die Begriffe zu.", [["Ursache", "warum etwas passiert ist"], ["Folge", "was danach daraus entsteht"], ["Interesse", "was jemand erreichen möchte"], ["Regel", "was erlaubt oder verboten ist"]], "Mit diesen vier Begriffen lässt sich fast jeder Fall ordnen.", "Was kommt vor und was nach dem Ereignis?")
mc("Fall: Jonas kommt dreimal zu spät, weil sein Bus ausfällt. Er bekommt Ärger. Was ist die Ursache für das Zuspätkommen?", ["Der Bus fällt aus.", "Jonas bekommt Ärger.", "Es gibt eine Schulordnung.", "Die Stunde hat begonnen."], 0, "Die Ursache liegt vor dem Ereignis. Der Ärger ist die Folge.", "Frage: Warum kommt er zu spät?")
mc("Fall: Jonas kommt dreimal zu spät, weil sein Bus ausfällt. Er bekommt Ärger. Was ist die Folge?", ["Jonas bekommt Ärger.", "Der Bus fällt aus.", "Jonas wohnt weit weg.", "Der Bus ist alt."], 0, "Der Ärger entsteht durch das Zuspätkommen, ist also die Folge.", "Was passiert danach?")
multi("Fall: Emma findet in der Umkleide ein Handy und nimmt es mit nach Hause, „um es sicher aufzubewahren“. Welche Fragen sind für die Analyse wichtig?", ["Wollte Emma es zurückgeben?", "Hat sie jemandem davon erzählt?", "Welche Regel gilt für Fundsachen?", "Welche Hülle hat das Handy?", "Mag ich Emma?"], [0, 1, 2], "Absicht, Verhalten und Regeln sind wichtig. Hülle und Sympathie ändern nichts am Fall.", "Welche Antworten würden dein Urteil verändern?")
mc("Emma findet in der Schule ein Handy. Was ist der richtige Umgang damit?", ["im Sekretariat oder bei einer Lehrkraft abgeben", "behalten, denn wer findet, dem gehört es", "verkaufen", "liegen lassen und niemandem etwas sagen"], 0, "Fundsachen gehören weiter der Person, die sie verloren hat. Man gibt sie ab.", "Wem gehört eine verlorene Sache?")
tf("„Wer etwas findet, darf es behalten“ ist eine Regel im deutschen Recht.", False, "Falsch. Fundsachen muss man melden oder abgeben. Nur eine Kleinigkeit bis 10 Euro muss man nicht extra beim Amt melden, behalten darf man sie trotzdem nicht einfach.", "Gibt es dafür Fundbüros?")
order("Ordne den Fall zeitlich.", ["Zwei Schüler schubsen sich im Flur.", "Eine Lehrerin geht dazwischen.", "Beide schildern, was passiert ist.", "Sie vereinbaren eine Wiedergutmachung."], "Ein Fall wird in der Reihenfolge beschrieben, in der er passiert ist.", "Was muss passiert sein, bevor jemand dazwischengeht?")
cloze("Wer sich in die Lage der anderen Person versetzt, wechselt die ___.", [["Perspektive", "Sichtweise", "Sicht"]], "Der Perspektivwechsel hilft, Interessen zu verstehen, auch wenn man sie nicht teilt.", "Man sieht den Fall mit anderen Augen.")
mc("Was ist ein Perspektivwechsel?", ["den Fall aus Sicht der anderen Person betrachten", "den Sitzplatz tauschen", "die eigene Meinung verschweigen", "den Fall vergessen"], 0, "Wer beide Sichtweisen kennt, findet leichter eine gerechte Lösung.", "Perspektive heißt Blickwinkel.")
multi("Was sollte man in einer Fallanalyse vermeiden?", ["Tatsachen dazuerfinden", "nur eine Seite anhören", "sofort eine Schuld festlegen", "nach Regeln fragen", "Gründe nennen"], [0, 1, 2], "Erfinden, Einseitigkeit und schnelle Urteile machen eine Analyse ungerecht.", "Zwei der fünf Punkte gehören unbedingt dazu.")
mc("Wer entscheidet bei einem Streit vor Gericht?", ["eine Richterin oder ein Richter", "die Polizei", "die lauteste Partei", "der Bürgermeister"], 0, "Gerichte entscheiden unabhängig. Die Polizei ermittelt nur, sie spricht kein Urteil.", "Die Person trägt eine Robe.")
match("Ordne jeder Person ihre Aufgabe zu.", [["Polizei", "ermittelt, was passiert ist"], ["Zeugin", "berichtet, was sie gesehen hat"], ["Richter", "spricht das Urteil"], ["Rechtsanwältin", "vertritt eine Seite"]], "Vor Gericht hat jeder eine eigene Aufgabe.", "Wer war beim Vorfall dabei?")
mc("Fall: In der 7c fehlen 20 Euro aus der Klassenkasse. Alle verdächtigen Max, weil er neu ist. Welcher Fehler passiert hier?", ["Es wird ein Vorurteil statt einer Tatsache benutzt.", "Es werden zu viele Zeugen befragt.", "Die Regeln werden zu genau geprüft.", "Der Fall wird zu sachlich beschrieben."], 0, "Dass Max neu ist, beweist nichts. Zuerst müssen Tatsachen gesammelt werden.", "Ist „neu sein“ ein Beweis?")
tf("Solange nichts bewiesen ist, gilt jemand vor Gericht als unschuldig.", True, "Richtig. Das nennt man Unschuldsvermutung. Sie gilt in Strafverfahren.", "Wer beschuldigt, muss es beweisen.")
free("Untersuche den Fall in vier Schritten: „Zwei Freundinnen teilen sich ein Referat. Eine hat fast alles gemacht, beide bekommen dieselbe Note.“", "1. Fall: Zwei Schülerinnen haben ein Referat gehalten, eine hat fast alles gemacht, beide bekommen dieselbe Note. 2. Interessen: Die eine will, dass ihre Arbeit gesehen wird, die andere will ihre gute Note behalten. 3. Regel: Bei Gruppenarbeit sollen alle mitarbeiten. 4. Lösung: Beide sprechen mit der Lehrkraft, künftig wird aufgeschrieben, wer was macht. Das ist gerecht, weil die Leistung sichtbar wird.", ["Alle vier Schritte sind erkennbar.", "Beide Interessen sind genannt.", "Die Lösung ist begründet."])
free("Denke dir einen kleinen Streitfall aus der Schule aus. Beschreibe ihn sachlich in drei Sätzen, ohne zu werten.", "Anna sitzt seit August am Fenster. Heute setzt sich Luis vor der Stunde auf diesen Platz. Anna fordert ihn auf, aufzustehen, Luis bleibt sitzen.", ["Drei Sätze mit Tatsachen", "Keine wertenden Wörter wie „unfair“ oder „gemein“"], meinung=False)

topic("regeln")
mc("Im Straßenverkehr gilt an vielen Kreuzungen rechts vor links. Welche Funktion hat die Regel vor allem?", ["Sie gibt Sicherheit und verhindert Unfälle.", "Sie macht das Fahren teurer.", "Sie belohnt schnelle Fahrer.", "Sie sorgt für schöneres Wetter."], 0, "Weil alle dieselbe Regel kennen, weiß jeder, wer zuerst fährt.", "Was würde ohne die Regel an der Kreuzung passieren?")
match("Ordne jeder Funktion ein Beispiel zu.", [["Schutz", "Helmpflicht auf dem Mofa"], ["Orientierung", "Man begrüßt sich zu Beginn der Stunde."], ["Gerechtigkeit", "Jeder bekommt gleich viel Redezeit."], ["Ordnung", "In der Mensa stellt man sich an."]], "Regeln können verschiedene Aufgaben erfüllen: schützen, orientieren, Gerechtigkeit schaffen und ordnen.", "Beginne mit dem Helm.")
multi("Welche Funktionen haben Regeln?", ["Sie schützen Menschen.", "Sie geben Orientierung.", "Sie verhindern oder lösen Konflikte.", "Sie machen alle Menschen gleich.", "Sie schaffen jede Freiheit ab."], [0, 1, 2], "Regeln schützen, orientieren und beugen Streit vor. Sie begrenzen Freiheit, schaffen sie aber nicht ab.", "Zwei Aussagen übertreiben stark.")
mc("Was ist eine Regel?", ["eine Vorgabe, wie man sich verhalten soll", "ein Wunsch ohne Bedeutung", "ein zufälliges Ereignis", "eine Meinung über andere"], 0, "Regeln sagen, was erlaubt, geboten oder verboten ist.", "Denke an Spielregeln.")
short("Wie heißt die Folge, wenn jemand gegen eine Regel verstößt? (Fachwort, Einzahl)", ["Sanktion", "Strafe", "Konsequenz"], "Eine Sanktion ist eine Reaktion auf einen Regelverstoß, zum Beispiel ein Nachsitzen oder ein Bußgeld.", "Das Fachwort beginnt mit „Sank…“.")
tf("Sanktionen können auch positiv sein, zum Beispiel ein Lob.", True, "Richtig. In der Sozialkunde heißen auch Belohnungen Sanktionen, nämlich positive Sanktionen.", "Auf Verhalten kann man auch mit Anerkennung reagieren.")
match("Positive oder negative Sanktion? Ordne zu.", [["Lob vor der Klasse", "positive Sanktion"], ["Bußgeld für zu schnelles Fahren", "negative Sanktion"]], "Positive Sanktionen belohnen, negative Sanktionen bestrafen.", "Worüber freut man sich?")
mc("Worin unterscheiden sich Gesetze von anderen Regeln?", ["Sie werden vom Staat gemacht und gelten für alle.", "Sie gelten nur in der Familie.", "Man darf sie freiwillig einhalten.", "Sie sind nie aufgeschrieben."], 0, "Gesetze beschließt ein Parlament. Verstöße kann der Staat verfolgen.", "Wer beschließt Gesetze?")
match("Wo gilt welche Regel?", [["Gesetz", "im ganzen Staat"], ["Hausordnung", "in einem Gebäude wie der Schule"], ["Familienregel", "zu Hause"], ["Spielregel", "während eines Spiels"]], "Jede Regel hat einen Bereich, in dem sie gilt.", "Der größte Bereich gehört zum Gesetz.")
mc("Welche Regel ist ein Gesetz?", ["Diebstahl ist verboten.", "Am Tisch wird nicht geschmatzt.", "Sonntags gibt es Kuchen.", "Wer würfelt, ist dran."], 0, "Diebstahl steht im Strafgesetzbuch. Die anderen Beispiele sind Bräuche oder Spielregeln.", "Bei welchem Verstoß käme die Polizei?")
mc("Welche Regel ist eine Höflichkeitsregel?", ["Man sagt „bitte“ und „danke“.", "Man muss Steuern zahlen.", "Bei Rot bleibt man stehen.", "Man darf nicht stehlen."], 0, "Höflichkeitsregeln stehen in keinem Gesetz, machen das Zusammenleben aber angenehmer.", "Gegen welche Regel darf man verstoßen, ohne bestraft zu werden?")
short("Regeln, die nirgends stehen und an die sich trotzdem fast alle halten, nennt man … Regeln.", ["ungeschriebene", "ungeschrieben", "ungeschriebene Regeln"], "Zum Beispiel: Man drängelt sich nicht vor. Das steht selten irgendwo, ist aber allgemein bekannt.", "Das Gegenteil von „geschriebene“.")
multi("Welche Regeln sind meist ungeschrieben?", ["In der Schlange nicht vordrängeln", "Älteren im Bus einen Platz anbieten", "Beim Gähnen die Hand vor den Mund halten", "Höchstgeschwindigkeit 50 in der Stadt", "Schulpflicht"], [0, 1, 2], "Tempolimit und Schulpflicht stehen in Gesetzen und Verordnungen. Die anderen lernt man durch Erziehung.", "Was steht in einem Gesetz?")
tf("Ohne Regeln hätte jeder mehr Freiheit und niemand einen Nachteil.", False, "Falsch. Ohne Regeln würden sich oft die Stärkeren durchsetzen. Regeln schützen auch die Freiheit der Schwächeren.", "Wer gewinnt einen Streit ohne Regeln?")
cloze("Meine Freiheit endet dort, wo die Freiheit der ___ beginnt.", [["anderen", "Anderen", "anderen Menschen"]], "Dieser Gedanke erklärt, warum Regeln Freiheit begrenzen und zugleich schützen.", "Wer lebt noch mit mir zusammen?")
mc("Eine Klasse stellt die Regel auf: „Wer spricht, wird nicht unterbrochen.“ Welche Funktion hat sie vor allem?", ["Alle werden gehört, das ist gerecht.", "Die Stunde wird kürzer.", "Die Lehrkraft muss nichts sagen.", "Nur die Lauten dürfen reden."], 0, "Die Regel sichert jedem Redezeit und Respekt.", "Wem hilft die Regel besonders?")
mc("Warum halten sich Menschen eher an Regeln, die sie mitbestimmt haben?", ["Sie kennen den Sinn und fühlen sich verantwortlich.", "Sie haben dann keine Wahl.", "Mitbestimmte Regeln haben keine Folgen.", "Sie müssen sie auswendig lernen."], 0, "Wer beteiligt ist, versteht die Gründe und akzeptiert die Regel leichter.", "Wie geht es dir mit Klassenregeln, die ihr selbst beschlossen habt?")
multi("Was macht eine gute Regel aus?", ["Sie ist verständlich.", "Sie gilt für alle gleich.", "Sie hat einen erkennbaren Sinn.", "Sie ist möglichst lang.", "Nur einer kennt sie."], [0, 1, 2], "Gute Regeln sind klar, gerecht und begründet. Außerdem müssen alle sie kennen.", "Stell dir vor, du müsstest dich daran halten.")
mc("Welche Klassenregel ist am besten formuliert?", ["Wir lassen andere ausreden.", "Man sollte irgendwie nett sein, wenn es geht.", "Keiner darf nie nicht laut sein.", "Tom muss leise sein, alle anderen nicht."], 0, "Sie ist kurz, klar und gilt für alle.", "Welche Regel versteht man sofort?")
order("Eine Klasse gibt sich neue Regeln. Ordne die Schritte.", ["Probleme sammeln", "Vorschläge für Regeln machen", "über die Vorschläge abstimmen", "die Regeln aufhängen und einhalten"], "Zuerst muss klar sein, welches Problem die Regel lösen soll.", "Worüber kann man erst abstimmen, wenn es da ist?")
mc("Was ist eine Norm?", ["eine allgemein anerkannte Regel für das Verhalten", "ein besonders teures Produkt", "eine Strafe", "eine Gruppe von Menschen"], 0, "Normen sind Erwartungen, wie man sich verhalten soll. Gesetze sind besonders strenge Normen.", "„Normal“ kommt vom selben Wort.")
match("Wie verbindlich ist die Norm? Ordne zu.", [["Muss-Norm", "Gesetz, zum Beispiel: nicht stehlen"], ["Soll-Norm", "Sitte, zum Beispiel: pünktlich sein"], ["Kann-Norm", "Brauch, zum Beispiel: zum Geburtstag gratulieren"]], "Je verbindlicher die Norm, desto strenger die Reaktion auf einen Verstoß.", "Muss, soll und kann sind unterschiedlich streng.")
mc("Welche Norm ist am verbindlichsten?", ["die Muss-Norm", "die Kann-Norm", "die Soll-Norm", "alle sind gleich verbindlich"], 0, "Muss-Normen sind Gesetze. Verstöße werden vom Staat verfolgt.", "Bei welcher hat man keine Wahl?")
tf("Regeln können sich im Lauf der Zeit ändern.", True, "Richtig. Zum Beispiel durften Lehrkräfte früher Kinder schlagen. Heute haben Kinder ein Recht auf gewaltfreie Erziehung.", "War in der Schule vor 100 Jahren alles wie heute?")
mc("Welches Recht haben Kinder in Deutschland seit dem Jahr 2000 ausdrücklich im Gesetz?", ["das Recht auf gewaltfreie Erziehung", "das Recht auf ein eigenes Auto", "das Recht, nicht zur Schule zu gehen", "das Recht, den Bundestag zu wählen"], 0, "Es steht im Bürgerlichen Gesetzbuch. Körperliche Strafen sind unzulässig.", "Es schützt Kinder zu Hause.")
mc("Rot an der Fußgängerampel: Warum soll man stehen bleiben, auch wenn gerade kein Auto kommt?", ["Man könnte sich irren und ist Vorbild für Kinder.", "Weil die Ampel sonst kaputtgeht.", "Weil Autos immer Vorrang haben.", "Es gibt keinen Grund."], 0, "Die Regel schützt gerade dann, wenn man etwas übersieht. Kleine Kinder ahmen das Verhalten nach.", "Wer schaut dir vielleicht zu?")
multi("Welche Regeln dienen vor allem dem Schutz?", ["Anschnallpflicht im Auto", "Rauchverbot in der Schule", "Badeverbot bei Gewitter", "Beim Skat gibt man links herum.", "Man unterschreibt Briefe mit einem Gruß."], [0, 1, 2], "Sie schützen Leben und Gesundheit. Die anderen ordnen ein Spiel oder zeigen Höflichkeit.", "Wo geht es um Gesundheit?")
mc("Welche Funktion haben Fußballregeln vor allem?", ["Sie machen ein faires Spiel für beide Mannschaften möglich.", "Sie sorgen dafür, dass immer die Heimmannschaft gewinnt.", "Sie machen das Spiel langsamer.", "Sie ersetzen das Training."], 0, "Gleiche Regeln für beide Seiten bedeuten Fairness.", "Denke an den Schiedsrichter.")
cloze("Regeln geben ___: Man weiß, was man von anderen erwarten kann.", [["Orientierung", "Sicherheit", "Verlässlichkeit"]], "Wer die Regeln kennt, kann das Verhalten anderer einschätzen.", "Auch ein Kompass gibt das.")
mc("Lara leiht sich Geld und verspricht, es am Montag zurückzugeben. Welche Art Regel ist das?", ["eine Absprache zwischen zwei Personen", "ein Bundesgesetz", "eine Hausordnung", "ein Naturgesetz"], 0, "Absprachen gelten zwischen denen, die sie getroffen haben. Verlässlichkeit ist dabei wichtig.", "Wie viele Personen sind beteiligt?")
tf("Ein Naturgesetz wie die Schwerkraft ist eine soziale Regel.", False, "Falsch. Naturgesetze gelten immer von selbst. Soziale Regeln machen Menschen, und man kann gegen sie verstoßen.", "Kannst du gegen die Schwerkraft verstoßen?")
mc("Wer beschließt die Gesetze für ganz Deutschland?", ["der Bundestag", "die Polizei", "die Gerichte", "die Schulen"], 0, "Der Bundestag beschließt Bundesgesetze, bei vielen wirkt der Bundesrat mit.", "Das Parlament sitzt in Berlin.")
short("Wie heißt die Verfassung der Bundesrepublik Deutschland?", ["Grundgesetz", "das Grundgesetz", "GG"], "Das Grundgesetz von 1949 steht über allen anderen Gesetzen.", "Es ist das Gesetz, auf dem alles gründet.")
mc("Was passiert, wenn eine Schulregel einem Gesetz widerspricht?", ["Das Gesetz geht vor.", "Die Schulregel geht vor.", "Beide gelten nicht mehr.", "Die Klasse stimmt ab."], 0, "Gesetze stehen über Hausordnungen. Eine Schule darf nichts erlauben, was verboten ist.", "Welche Regel gilt für mehr Menschen?")
order("Ordne die Regeln nach ihrem Geltungsbereich, vom kleinsten zum größten.", ["Familienregel", "Schulordnung", "Thüringer Schulgesetz", "Grundgesetz"], "Familie, Schule, Land und Bund: Der Bereich wird immer größer.", "Beginne zu Hause.")
multi("Was kann passieren, wenn Regeln dauernd ohne Folgen gebrochen werden?", ["Immer weniger Menschen halten sich daran.", "Das Vertrauen sinkt.", "Es gibt mehr Streit.", "Alle werden automatisch fairer."], [0, 1, 2], "Regeln wirken nur, wenn sie beachtet und Verstöße ernst genommen werden.", "Stell dir ein Spiel vor, in dem alle schummeln.")
mc("Mila bricht eine Hausregel, um einem verletzten Kind schnell zu helfen: Sie rennt durch den Flur. Wie beurteilt man das am besten?", ["Hier ist Helfen wichtiger, der Regelbruch hat einen guten Grund.", "Regeln gelten nie.", "Sie muss die Schule verlassen.", "Sie hätte warten sollen, bis die Pause vorbei ist."], 0, "Regeln haben einen Zweck. In Notfällen kann ein wichtigeres Ziel vorgehen.", "Was ist im Notfall wichtiger?")
tf("Das Rennverbot im Schulflur soll Zusammenstöße und Verletzungen verhindern.", True, "Richtig. Die Regel hat eine Schutzfunktion.", "Was kann beim Rennen um die Ecke passieren?")
match("Welche Regel löst welches Problem?", [["Handys bleiben im Unterricht aus.", "Ablenkung"], ["Wir melden uns.", "Durcheinanderreden"], ["Müll kommt in den Eimer.", "Verschmutzung"], ["Kein Rennen im Flur", "Zusammenstöße"]], "Hinter jeder sinnvollen Regel steckt ein Problem, das sie lösen soll.", "Frage dich: Was passiert ohne die Regel?")
mc("Was ist ein Ritual?", ["eine Handlung, die regelmäßig gleich abläuft", "eine Strafe", "ein Gesetz des Bundestags", "ein Streit"], 0, "Rituale wie das Kerzenausblasen am Geburtstag geben Sicherheit und Gemeinschaft.", "Denke an Geburtstage.")
mc("In einer WhatsApp-Gruppe gilt: „Keine Nachrichten nach 21 Uhr.“ Wen schützt die Regel?", ["alle, die schlafen oder Ruhe haben wollen", "nur die Person, die die Gruppe gegründet hat", "den Handyhersteller", "niemanden"], 0, "Die Regel sichert Ruhezeiten und verhindert Streit.", "Was machen viele nach 21 Uhr?")
multi("Welche Folgen sind für einen kleinen Regelverstoß in der Klasse angemessen?", ["ein klärendes Gespräch", "den Schaden wiedergutmachen", "sich entschuldigen", "die Person wochenlang auslachen", "alle bestrafen, die daneben saßen"], [0, 1, 2], "Eine Folge soll zum Verstoß passen und niemanden bloßstellen. Unbeteiligte zu bestrafen ist ungerecht.", "Was hilft, dass es besser wird?")
short("Regeln sollen für alle gleich gelten. Welcher Wert steckt dahinter? (ein Wort)", ["Gerechtigkeit", "Gleichheit", "Gleichberechtigung", "Fairness"], "Wenn Regeln für manche nicht gelten, empfinden das die anderen als ungerecht.", "Justitia mit der Waage steht dafür.")
tf("„Alle Menschen sind vor dem Gesetz gleich“ steht im Grundgesetz.", True, "Richtig. Das ist Artikel 3 Absatz 1 des Grundgesetzes.", "Es ist einer der ersten Artikel.")
mc("Warum gibt es in fast jeder Gruppe Regeln, auch wenn niemand sie aufgeschrieben hat?", ["Weil Menschen wissen wollen, was die anderen erwarten.", "Weil es Pflicht ist, Regeln zu haben.", "Weil sonst niemand sprechen könnte.", "Weil Regeln immer Geld bringen."], 0, "Regeln entstehen von selbst, weil sie das Verhalten vorhersehbar machen.", "Denke an deine Freundesgruppe.")
cloze("Mit 14 Jahren wird man in Deutschland ___mündig: Ab dann kann man für Straftaten vor Gericht kommen.", [["straf"]], "Ab 14 gilt das Jugendstrafrecht. Jüngere Kinder können nicht bestraft werden.", "Es geht um Strafe.")
free("Schreibe drei Regeln für eine gute Klassenfahrt auf und erkläre bei jeder, welche Funktion sie hat.", "1. Wir gehen nur zu dritt los: Das schützt uns. 2. Ab 22 Uhr ist Ruhe: So können alle schlafen. 3. Jeder hilft beim Aufräumen: Das ist gerecht.", ["Drei verständliche Regeln", "Zu jeder Regel ist eine Funktion genannt, zum Beispiel Schutz, Ordnung oder Gerechtigkeit."])
free("Welche Regel in deinem Alltag findest du besonders sinnvoll und welche würdest du ändern? Begründe beides.", "Sinnvoll finde ich, dass beim Essen keine Handys am Tisch liegen, weil wir dann miteinander reden. Ändern würde ich die Regel, dass man in der Hofpause immer raus muss, weil es im Winter oft sehr kalt ist.", ["Beide Regeln sind genannt.", "Zu beiden gibt es eine Begründung."])

topic("entscheiden")
INSEL = "Stell dir vor: Eure Gruppe strandet auf einer einsamen Insel. Es gibt eine Quelle, wenig Holz und Früchte für drei Tage. Einige wollen zuerst ein Floß bauen, andere eine Hütte."
DORF = "Ein Dorf hat 50.000 Euro übrig. Die Jugendlichen wünschen sich einen Skaterplatz, die Feuerwehr ein neues Tor und einige Familien einen Spielplatz. In einer Dorfversammlung wird beraten."
mc("Zwei Gruppen geben beide etwas nach und einigen sich. Wie heißt das?", ["Kompromiss", "Mehrheit", "Streik", "Verbot"], 0, "Beim Kompromiss bekommt niemand alles, aber alle bekommen etwas.", "Es beginnt mit „Kom…“.")
mc(INSEL + "\n\nWas sollte die Gruppe zuerst tun?", ["klären, was zum Überleben am dringendsten ist", "sofort losstreiten", "alle Früchte auf einmal essen", "sich trennen und nicht mehr reden"], 0, "Gemeinsame Ziele und Prioritäten helfen, bevor man über einzelne Vorschläge streitet.", "Was brauchen alle, egal ob Floß oder Hütte?")
order(INSEL + "\n\nOrdne die Bedürfnisse nach Dringlichkeit, das wichtigste zuerst.", ["Trinkwasser", "Essen", "Spiele gegen Langeweile"], "Ohne Wasser überlebt man nur wenige Tage, ohne Essen deutlich länger. Spiele sind schön, aber nicht lebensnotwendig.", "Woran stirbt man am schnellsten?")
mc(INSEL + "\n\nWelcher Vorschlag ist ein Kompromiss?", ["Erst eine kleine Hütte bauen, dann mit dem restlichen Holz am Floß arbeiten", "Nur das Floß bauen", "Nur die Hütte bauen", "Das Holz verbrennen"], 0, "Beide Seiten bekommen einen Teil von dem, was sie wollen.", "Wo kommen beide Wünsche vor?")
multi(INSEL + "\n\nWelche Regeln helfen der Gruppe?", ["Früchte werden gleich verteilt.", "Jeder übernimmt eine Aufgabe.", "Bei Streit reden alle nacheinander.", "Der Stärkste bekommt alles.", "Wer krank ist, bekommt kein Wasser."], [0, 1, 2], "Gerechte Verteilung, geteilte Arbeit und faire Gespräche halten die Gruppe zusammen.", "Mit welchen Regeln würdest du dort leben wollen?")
multi(DORF + "\n\nWer hat hier ein eigenes Interesse?", ["die Jugendlichen", "die Feuerwehr", "Familien mit Kindern", "ein Dorf in einem anderen Land"], [0, 1, 2], "Jede Gruppe wünscht sich etwas anderes für dasselbe Geld.", "Wer wird im Text genannt?")
mc(DORF + "\n\nWarum gibt es einen Konflikt?", ["Das Geld reicht nicht für alle Wünsche.", "Niemand hat einen Wunsch.", "Alle wollen dasselbe Tor.", "Die Versammlung ist verboten."], 0, "Knappes Geld bedeutet, dass man auswählen und Prioritäten setzen muss.", "50.000 Euro, aber drei Wünsche.")
mc(DORF + "\n\nWas ist ein gutes Argument für den Spielplatz?", ["Er wird von vielen Kindern jeden Tag genutzt.", "Skater sind doof.", "Ich will das einfach.", "Das war schon immer so."], 0, "Ein gutes Argument nennt einen Grund, den andere nachprüfen können.", "Welcher Satz nennt einen sachlichen Grund?")
order("Ordne den Ablauf einer Versammlung.", ["Thema vorstellen", "Vorschläge und Argumente sammeln", "über die Vorschläge abstimmen", "das Ergebnis bekannt geben"], "Erst informieren, dann beraten, dann abstimmen und zuletzt das Ergebnis mitteilen.", "Worüber stimmt man ab? Das muss vorher da sein.")
short("Wie nennt man es, wenn alle ihre Stimme für oder gegen einen Vorschlag abgeben?", ["Abstimmung", "abstimmen", "Abstimmen"], "Bei einer Abstimmung wird über eine Sache entschieden, bei einer Wahl über Personen.", "Darin steckt das Wort „Stimme“.")
match("Wahl oder Abstimmung? Ordne zu.", [["Die Klasse bestimmt ihren Klassensprecher.", "Wahl: Es geht um eine Person."], ["Die Klasse entscheidet über das Ausflugsziel.", "Abstimmung: Es geht um eine Sache."]], "Wahlen entscheiden über Personen, Abstimmungen über Sachfragen.", "Person oder Sache?")
mc("In einer Klasse mit 25 Kindern stimmen 13 für Zoo und 12 für Kino. Welche Mehrheit hat der Zoo?", ["die absolute Mehrheit, mehr als die Hälfte", "keine Mehrheit", "Einstimmigkeit", "eine Zweidrittelmehrheit"], 0, "Die Hälfte von 25 ist 12,5. Mit 13 Stimmen hat der Zoo mehr als die Hälfte.", "Rechne: Wie viel ist die Hälfte von 25?")
mc("Zoo 10 Stimmen, Kino 8, Schwimmbad 7. Welche Aussage stimmt?", ["Der Zoo hat die meisten Stimmen, aber nicht mehr als die Hälfte.", "Der Zoo hat die absolute Mehrheit.", "Das Kino hat gewonnen.", "Alle haben gleich viele Stimmen."], 0, "Von 25 Stimmen wären 13 mehr als die Hälfte. 10 Stimmen sind nur die einfache Mehrheit.", "Zähle alle Stimmen zusammen.")
match("Ordne die Mehrheiten zu.", [["einfache Mehrheit", "mehr Stimmen als jeder andere Vorschlag"], ["absolute Mehrheit", "mehr als die Hälfte der Stimmen"], ["Zweidrittelmehrheit", "mindestens zwei Drittel der Stimmen"], ["Einstimmigkeit", "alle stimmen zu"]], "Je wichtiger eine Entscheidung ist, desto größer ist oft die nötige Mehrheit.", "Einstimmig heißt: mit einer Stimme.")
short("Alle 25 Kinder stimmen für denselben Vorschlag. Die Entscheidung ist …", ["einstimmig"], "Einstimmig heißt, dass alle dafür sind und niemand dagegen.", "Alle sprechen mit einer Stimme.")
mc("30 Personen stimmen ab. Wie viele Stimmen braucht man für eine Zweidrittelmehrheit?", ["20", "15", "16", "10"], 0, "Ein Drittel von 30 ist 10, zwei Drittel sind 20.", "Teile 30 durch 3.")
mc("Was bedeutet „Enthaltung“ bei einer Abstimmung?", ["weder dafür noch dagegen stimmen", "zweimal abstimmen", "dagegen stimmen", "das Ergebnis geheim halten"], 0, "Wer sich enthält, trifft keine Entscheidung für eine Seite.", "Man hält sich heraus.")
tf("Bei einer geheimen Abstimmung kann man ohne Angst vor den anderen entscheiden.", True, "Richtig. Niemand sieht, wie man gestimmt hat. Das schützt vor Gruppendruck.", "Warum gibt es Wahlkabinen?")
mc("Welcher Nachteil kann bei Mehrheitsentscheidungen entstehen?", ["Die Wünsche der Minderheit werden übergangen.", "Es gibt nie ein Ergebnis.", "Alle müssen gleicher Meinung sein.", "Es dauert immer Jahre."], 0, "Deshalb schützt man in einer Demokratie auch die Rechte von Minderheiten.", "Was ist mit denen, die verloren haben?")
short("Die Gruppe, die bei einer Abstimmung weniger Stimmen hat, heißt …", ["Minderheit"], "Das Gegenteil der Minderheit ist die Mehrheit.", "Das Gegenteil von „Mehrheit“.")
tf("Eine Mehrheit darf beschließen, dass ein Kind aus der Klasse nicht mehr mitreden darf.", False, "Falsch. Grundrechte und Menschenwürde gelten für alle. Auch eine Mehrheit darf sie nicht abschaffen.", "Gibt es Rechte, über die man nicht abstimmen kann?")
cloze("Wer zu einer Minderheit gehört, hat trotzdem die gleichen ___ wie alle anderen.", [["Rechte", "Grundrechte"]], "Demokratie bedeutet Mehrheitsentscheidung und Minderheitenschutz.", "Sie stehen im Grundgesetz.")
match("Welche Art zu entscheiden ist das?", [["Eine Person bestimmt allein.", "Befehl"], ["Alle reden, bis jeder zustimmt.", "Konsens"], ["Die meisten Stimmen zählen.", "Mehrheitsentscheidung"], ["Eine Münze wird geworfen.", "Losentscheid"]], "Jede Art hat Vor- und Nachteile. Der Konsens dauert lange, wird aber von allen getragen.", "Konsens bedeutet Übereinstimmung.")
mc("Was ist der Unterschied zwischen Konsens und Kompromiss?", ["Beim Konsens stimmen alle überein, beim Kompromiss geben alle etwas nach.", "Es gibt keinen Unterschied.", "Beim Konsens entscheidet das Los.", "Beim Kompromiss gewinnt eine Seite alles."], 0, "Ein Konsens ist eine Lösung, hinter der wirklich alle stehen. Beim Kompromiss verzichtet jeder auf einen Teil.", "Wo muss man auf etwas verzichten?")
multi("Welche Vorteile hat ein Kompromiss?", ["Beide Seiten bekommen etwas.", "Der Streit kann enden.", "Man kann weiter zusammenarbeiten.", "Eine Seite bekommt alles."], [0, 1, 2], "Bekommt eine Seite alles, ist es kein Kompromiss.", "Wie geht es beiden Seiten danach?")
mc("Geschwister streiten um eine Orange. Eins braucht die Schale zum Backen, das andere den Saft. Welche Lösung ist am besten?", ["Eins bekommt die Schale, das andere den Saft.", "Die Orange wird halbiert.", "Niemand bekommt etwas.", "Das ältere Kind bekommt alles."], 0, "Wer nach den Interessen fragt, findet manchmal eine Lösung, bei der beide alles bekommen, was sie brauchen.", "Wofür brauchen beide die Orange wirklich?")
short("Ein Beispiel zeigt: Beide bekommen, was sie brauchen. Wie nennt man so eine Lösung auf Englisch? „Win-…-Situation“", ["Win", "Win-Win", "Win-Win-Situation"], "Win-win heißt: Beide gewinnen.", "Das englische Wort für „gewinnen“ kommt zweimal vor.")
match("Position oder Interesse? Ordne zu.", [["„Ich will das Fenster auf!“", "Position: was jemand fordert"], ["Ich brauche frische Luft, weil mir schwindlig ist.", "Interesse: warum jemand es will"]], "Hinter jeder Position steckt ein Interesse. Wer es kennt, findet leichter eine Lösung.", "In welchem Satz steht ein Grund?")
mc("Eine will das Fenster öffnen, ein anderer friert. Welche Lösung berücksichtigt beide Interessen?", ["Das Fenster im Nebenraum öffnen oder kurz stoßlüften", "Das Fenster bleibt immer offen.", "Das Fenster bleibt immer zu.", "Wer lauter ist, gewinnt."], 0, "Es gibt frische Luft, und niemand muss lange frieren.", "Suche einen Weg ohne Verlierer.")
multi("Was gehört zu einer fairen Diskussion?", ["andere ausreden lassen", "Gründe nennen", "nachfragen, wenn man etwas nicht versteht", "persönlich beleidigen", "so laut wie möglich sprechen"], [0, 1, 2], "Fair heißt: zuhören, begründen, nachfragen und beim Thema bleiben.", "Wie möchtest du behandelt werden?")
mc("Was macht eine Gesprächsleitung (Moderation)?", ["Sie erteilt das Wort und achtet auf die Regeln.", "Sie entscheidet allein.", "Sie spricht am meisten.", "Sie schreibt die Noten."], 0, "Die Moderation bleibt neutral und sorgt dafür, dass alle zu Wort kommen.", "Denke an eine Talkshow.")
tf("Ein guter Moderator setzt vor allem seine eigene Meinung durch.", False, "Falsch. Die Moderation ist neutral und leitet nur das Gespräch.", "Neutral heißt: für keine Seite.")
mc("Welcher Satz ist ein begründetes Argument?", ["Wir sollten in den Zoo, weil der Eintritt für Klassen günstiger ist.", "Zoo ist besser, Punkt.", "Ihr habt keine Ahnung.", "Kino war gestern."], 0, "Ein Argument besteht aus einer Behauptung und einer Begründung, oft mit „weil“.", "Achte auf ein kleines Wort, das Gründe einleitet.")
order("Ordne die Teile eines guten Arguments.", ["Behauptung: Wir brauchen mehr Fahrradständer.", "Begründung: Viele Räder stehen im Weg.", "Beispiel: Gestern lagen acht Räder am Eingang."], "Behauptung, Begründung, Beispiel: So überzeugt ein Argument.", "Alle drei Wörter beginnen mit B, das Beispiel kommt zum Schluss.")
cloze("Wer in einer Demokratie Macht bekommt, erhält sie durch ___ auf Zeit.", [["Wahlen", "Wahl", "eine Wahl"]], "Durch regelmäßige Wahlen kann man Entscheidungsträger wieder abwählen.", "Alle vier Jahre passiert das im Bund.")
mc("Wer entscheidet in einer Gemeinde normalerweise über einen neuen Spielplatz?", ["der gewählte Gemeinderat", "der Bundestag", "die Polizei", "das Gericht"], 0, "Der Gemeinde- oder Stadtrat vertritt die Bürgerinnen und Bürger und beschließt über das Geld der Gemeinde.", "Das Gremium sitzt im Rathaus.")
match("Wer entscheidet worüber?", [["Klassenrat", "Regeln und Ausflüge der Klasse"], ["Gemeinderat", "Spielplatz im Ort"], ["Landtag", "Schulgesetz in Thüringen"], ["Bundestag", "Gesetze für ganz Deutschland"]], "Je größer der Bereich, desto höher die Ebene, auf der entschieden wird.", "Schule ist in Deutschland Ländersache.")
mc("Was ist ein Klassenrat?", ["eine Runde, in der die Klasse eigene Themen bespricht und entscheidet", "ein Raum für Lehrkräfte", "eine Klassenarbeit", "ein Elternabend"], 0, "Im Klassenrat übt man Demokratie: Themen sammeln, diskutieren, abstimmen.", "Wer nimmt daran teil? Die Klasse.")
match("Ordne die Aufgaben im Klassenrat zu.", [["Leitung", "führt durch die Tagesordnung"], ["Protokoll", "schreibt Beschlüsse auf"], ["Zeitwache", "achtet auf die Uhr"], ["Regelwache", "achtet auf die Gesprächsregeln"]], "Verteilte Aufgaben machen den Klassenrat erfolgreich.", "Wer schreibt mit?")
tf("Ein Protokoll hilft, damit später niemand über das Beschlossene streitet.", True, "Richtig. Im Protokoll steht, was beschlossen wurde und wer was erledigt.", "Erinnern sich nach zwei Wochen alle an dasselbe?")
multi("Eine Klasse entscheidet über ihren Wandertag. Was sollte sie vorher klären?", ["Wie viel darf er kosten?", "Können alle mitmachen?", "Wie kommt man hin?", "Wer ist am beliebtesten?"], [0, 1, 2], "Kosten, Teilhabe und Anreise entscheiden, ob ein Vorschlag umsetzbar ist.", "Drei Fragen betreffen den Ausflug selbst.")
mc("Ein Vorschlag gewinnt, aber drei Kinder können ihn nicht bezahlen. Was ist fair?", ["gemeinsam nach einer günstigeren Lösung oder Unterstützung suchen", "die drei bleiben eben zu Hause", "die drei auslachen", "nichts sagen"], 0, "Eine gute Entscheidung berücksichtigt auch die Folgen für Einzelne.", "Wie bleiben alle dabei?")
mc("Warum ist es sinnvoll, vor der Abstimmung zu diskutieren?", ["Alle kennen dann die Vor- und Nachteile.", "Damit die Abstimmung ausfällt.", "Damit nur einer redet.", "Weil Abstimmen verboten ist."], 0, "Wer die Argumente kennt, entscheidet überlegter und ändert vielleicht seine Meinung.", "Was weiß man nach der Diskussion mehr?")
order("Ordne die Schritte einer gemeinsamen Entscheidung.", ["Problem benennen", "Lösungen sammeln", "Vor- und Nachteile abwägen", "entscheiden", "prüfen, ob die Lösung funktioniert"], "Auch nach der Entscheidung schaut man noch einmal, ob sie gut war.", "Am Anfang steht das Problem, am Ende die Kontrolle.")
short("In einer Demokratie geht alle Staatsgewalt vom … aus.", ["Volke", "Volk"], "So steht es in Artikel 20 des Grundgesetzes. Demokratie bedeutet „Herrschaft des Volkes“.", "„Demos“ ist griechisch für …")
tf("Nach einer fairen Abstimmung sollten auch diejenigen das Ergebnis akzeptieren, die verloren haben.", True, "Richtig. Sie dürfen aber weiter für ihre Meinung werben und später neu abstimmen lassen.", "Was wäre, wenn sich nur die Gewinner daran hielten?")
mc("Auf der Insel bestimmt einer allein und niemand darf widersprechen. Wie nennt man eine solche Herrschaft in einem Staat?", ["Diktatur", "Demokratie", "Klassenrat", "Föderalismus"], 0, "In einer Diktatur hat eine Person oder kleine Gruppe die ganze Macht, ohne freie Wahlen.", "Das Wort hängt mit „diktieren“ zusammen.")
mc("Welches Interesse vertreten Umweltschützer am ehesten, wenn ein Wald für eine Straße gefällt werden soll?", ["Der Wald soll erhalten bleiben.", "Die Straße soll breiter werden.", "Der Verkehr soll schneller fließen.", "Es soll mehr Parkplätze geben."], 0, "Verschiedene Gruppen haben verschiedene Interessen. Politik muss sie abwägen.", "Was möchten sie schützen?")
free("Das Inselspiel: Deine Gruppe hat nur Platz für fünf Gegenstände auf der Insel. Welche nimmst du mit und wie würdet ihr euch einigen?", "Ich nehme ein Messer, eine Plane, einen Topf, ein Feuerzeug und Verbandszeug mit. Zuerst schreibt jeder seine Liste, dann begründen wir unsere Wahl und stimmen über die Gegenstände ab, bei denen wir uns nicht einig sind.", ["Fünf Gegenstände sind genannt.", "Der Weg zur Einigung ist beschrieben, zum Beispiel beraten, begründen, abstimmen."])
free(DORF + "\n\nMache einen Vorschlag, wie das Dorf das Geld verwenden soll, und begründe ihn.", "Ich schlage vor, zuerst das Tor der Feuerwehr zu reparieren, weil das für die Sicherheit aller wichtig ist. Mit dem restlichen Geld kann eine gemeinsame Fläche mit Spielgeräten und einer kleinen Rampe entstehen, die Kinder und Jugendliche nutzen.", ["Der Vorschlag ist klar.", "Mindestens ein Grund ist genannt.", "Die Interessen von mehr als einer Gruppe kommen vor."])


def main(out):
    pack = {"subject": "sozialkunde", "version": 1, "title": "Sozialkunde Klasse 7 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Sozialkunde für den Erwerb der allgemeinen Hochschulreife, Gymnasium Thüringen 2012 "
                      "(Klassenstufen 9/10) und Lehrplan Sozialkunde Klassenstufen 11/12 (Qualifikationsphase, Erprobungsfassung 2026)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/sozialkunde.json")
