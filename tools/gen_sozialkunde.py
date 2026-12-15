"""Erzeugt mathewelt/backend/mathewelt/packs/sozialkunde.json (Sozialkunde, Gymnasium Thüringen, Klasse 9/10).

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


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"sok-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


TOPICS = [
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

# ------------------------------------------------------------------ Ausgabe


def main(out):
    pack = {"subject": "sozialkunde", "version": 1, "title": "Sozialkunde Klasse 9/10 (Gymnasium Thüringen)",
            "source": "Lehrplan Sozialkunde für den Erwerb der allgemeinen Hochschulreife, Gymnasium Thüringen 2012 "
                      "(Klassenstufen 9/10)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/sozialkunde.json")
