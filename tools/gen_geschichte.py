"""Erzeugt mathewelt/backend/mathewelt/packs/geschichte.json (Geschichte, Gymnasium Thüringen, Klasse 5 bis 12).

Aufruf: python tools/gen_geschichte.py mathewelt/backend/mathewelt/packs/geschichte.json

Grundlage ist der Lehrplan Geschichte Gymnasium Thüringen (Erprobungsfassung, Stand 14.08.2026), Abschnitt 2.2.2,
Lernbereiche I bis VII der Klassenstufen 7/8. Dazu kommen zwei Wiederholungsthemen aus Klasse 5/6 (Römer, Mittelalter;
das Mittelalter stand im alten Plan von 2012 noch in Klasse 7/8).
Klasse 9 und 10 (Abschnitte 2.3.2 und 2.4.2): Der Lehrplan trennt die beiden Klassen, deshalb haben diese Themen
grade "9" bzw. "10". Klasse 9: Zwischenkriegszeit, Weimarer Republik, Nationalsozialismus und Zweiter Weltkrieg.
Klasse 10: Nachkriegszeit, Kalter Krieg, die beiden deutschen Staaten und die Friedliche Revolution 1989/90.

Klasse 11/12 (Qualifikationsphase, Abschnitt 4.2 des Lehrplans, Lernbereiche I bis IV): acht Themen, grade "11/12".

Jahreszahlen fragt year() ab: Die Zahl muss genau stimmen (strict, keine Tippfehler-Toleranz). Umstrittene Zahlen
(Opferzahlen, Bevölkerungsverluste, Datum des Thesenanschlags an der Tür) werden bewusst nicht abgefragt.
Alle Texte sind für Lernorbit selbst geschrieben; Zitate nur aus gemeinfreien Quellen mit kurzer Angabe.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"ges-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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


def year(q, y, explain, hint="Gib nur die Jahreszahl ein."):
    """Jahreszahl: Die Zahl muss genau stimmen, keine Toleranz."""
    add("short", q, explain, hint, answers=[str(y)], strict=True)


def cloze(q, gaps, explain, hint=""):
    add("cloze", q, explain, hint, gaps=gaps)


def match(q, pairs, explain, hint=""):
    add("match", q, explain, hint, pairs=pairs)


def order(q, items, explain, hint=""):
    add("order", q, explain, hint, items=items)


def free(q, model, criteria):
    cur["n"] += 1
    T.append({"id": f"ges-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
              "model": model, "criteria": criteria})


TOPICS = [
    {"id": "roemer", "name": "Das Römische Reich (Wiederholung)", "grade": "5/6"},
    {"id": "mittelalter", "name": "Leben im Mittelalter (Wiederholung)", "grade": "5/6"},
    {"id": "neuzeit", "name": "Renaissance, Humanismus, Erfindungen und Entdeckungen", "grade": "7/8"},
    {"id": "reformation", "name": "Reformation und Dreißigjähriger Krieg", "grade": "7/8"},
    {"id": "absolutismus", "name": "Absolutismus in Frankreich und Thüringen", "grade": "7/8"},
    {"id": "aufklaerung", "name": "Aufklärung und Reformabsolutismus", "grade": "7/8"},
    {"id": "revolution", "name": "Französische Revolution", "grade": "7/8"},
    {"id": "napoleon", "name": "Napoleon und die Preußischen Reformen", "grade": "7/8"},
    {"id": "industrialisierung", "name": "Industrialisierung und Soziale Frage", "grade": "7/8"},
    {"id": "nationalstaat", "name": "Wiener Kongress, Vormärz und Revolution 1848/49", "grade": "7/8"},
    {"id": "kaiserreich", "name": "Reichsgründung und Deutsches Kaiserreich", "grade": "7/8"},
    {"id": "imperialismus", "name": "Imperialismus und Erster Weltkrieg", "grade": "7/8"},
    # ---- Klasse 9 und 10 (Lehrplan 2026, Abschnitte 2.3.2 und 2.4.2)
    {"id": "zwischenkrieg", "name": "Europa und die Welt in der Zwischenkriegszeit", "grade": "9"},
    {"id": "weimar", "name": "Weimarer Republik: Revolution, Verfassung und Krisenjahre 1918–1923", "grade": "9"},
    {"id": "weimarkrise", "name": "Weimarer Republik: Goldene Zwanziger, Krise und Untergang 1924–1933", "grade": "9"},
    {"id": "nsdiktatur", "name": "NS-Diktatur: Machtübernahme, Ideologie, Propaganda und Terror", "grade": "9"},
    {"id": "holocaust", "name": "Verfolgung, Holocaust und Widerstand", "grade": "9"},
    {"id": "weltkrieg2", "name": "NS-Außenpolitik und Zweiter Weltkrieg", "grade": "9"},
    {"id": "nachkrieg", "name": "Deutschland nach 1945: Besatzungszeit und doppelte Staatsgründung", "grade": "10"},
    {"id": "kalterkrieg", "name": "Kalter Krieg: Supermächte zwischen Konfrontation und Entspannung", "grade": "10"},
    {"id": "teilung", "name": "Zwei deutsche Staaten 1949–1989: Demokratie und Diktatur im Vergleich", "grade": "10"},
    {"id": "einheit", "name": "Friedliche Revolution 1989/90 und Deutsche Einheit", "grade": "10"},
    {"id": "reformrev", "name": "Aufklärung, Revolution und Reform: Europa auf dem Weg in die Moderne", "grade": "11/12"},
    {"id": "nation", "name": "Nation und Nationalismus im „langen 19. Jahrhundert“: von 1815 bis zur Reichsgründung und zum Kaiserreich", "grade": "11/12"},
    {"id": "imperkrieg", "name": "Imperialismus, Erster Weltkrieg und Neuordnung 1919: Ursachen, Verlauf und Folgen", "grade": "11/12"},
    {"id": "weimarq", "name": "Weimarer Republik: Chancen, Belastungen und Scheitern der ersten deutschen Demokratie", "grade": "11/12"},
    {"id": "diktaturen", "name": "Demokratie und Diktatur im 20. Jahrhundert: Sowjetunion, Faschismus in Italien und Totalitarismustheorien", "grade": "11/12"},
    {"id": "nsq", "name": "Nationalsozialistische Herrschaft, Holocaust, Widerstand und Erinnerungskultur", "grade": "11/12"},
    {"id": "kriegq", "name": "Kalter Krieg und bipolare Weltordnung: von 1945 bis zum Ende des Ost-West-Konflikts", "grade": "11/12"},
    {"id": "dtstaaten", "name": "Zwei deutsche Staaten, Friedliche Revolution und Transformation nach 1990", "grade": "11/12"},
]

# ------------------------------------------------------------------ Römisches Reich (Wiederholung)
topic("roemer")
year("Der Sage nach wurde Rom von Romulus gegründet. In welchem Jahr v. Chr. war das laut der Sage? Gib nur die Zahl ein.", 753,
     "Die Sage nennt 753 v. Chr. Merkspruch: „Sieben – fünf – drei, Rom schlüpft aus dem Ei.“",
     "Merkspruch: „… Rom schlüpft aus dem Ei.“")
mc("Wer sind der Sage nach die Zwillinge, die von einer Wölfin gesäugt wurden?", ["Romulus und Remus", "Castor und Pollux",
   "Caesar und Augustus", "Hannibal und Hasdrubal"], 0,
   "Romulus und Remus wurden der Sage nach ausgesetzt und von einer Wölfin gerettet. Romulus gab Rom seinen Namen.")
mc("An welchem Fluss liegt Rom?", ["Tiber", "Po", "Rhein", "Nil"], 0,
   "Rom entstand auf Hügeln am Tiber. Der Fluss war wichtig für Handel und Verkehr.")
match("Ordne die Begriffe der römischen Republik zu.",
      [["Senat", "Rat der erfahrenen Adligen und ehemaligen Beamten"], ["Konsuln", "zwei Beamte an der Spitze, je ein Jahr im Amt"],
       ["Patrizier", "Angehörige der adligen Familien"], ["Plebejer", "das einfache Volk, z. B. Bauern und Handwerker"],
       ["Volkstribun", "Vertreter, der die Plebejer schützen sollte"]],
      "In der Republik regierten keine Könige. Macht wurde auf mehrere Ämter verteilt und zeitlich begrenzt.")
short("Wie viele Konsuln standen gleichzeitig an der Spitze der römischen Republik? (Zahl)", ["2", "zwei"],
      "Zwei Konsuln, damit keiner allein die ganze Macht hatte. Jeder konnte den anderen blockieren.")
mc("Warum war die Amtszeit der römischen Konsuln auf ein Jahr begrenzt?",
   ["Niemand sollte zu lange zu viel Macht haben.", "Die Konsuln wollten möglichst schnell wieder Bauern sein.",
    "Ein Jahr war genau so lang wie ein Krieg.", "Die Götter erlaubten nur ein Jahr."], 0,
   "Nach der Zeit der Könige wollten die Römer keine Alleinherrschaft mehr. Deshalb begrenzten sie Ämter (Annuität).")
mc("Was bedeutet das lateinische „res publica“?", ["die öffentliche Sache", "der König des Volkes", "die Stadt der Götter",
   "das große Heer"], 0, "Von „res publica“ kommt unser Wort Republik: Der Staat ist eine Sache aller Bürger.")
short("Wie hieß der karthagische Feldherr, der mit Elefanten über die Alpen nach Italien zog?", ["Hannibal"],
      "Hannibal überquerte im Zweiten Punischen Krieg (ab 218 v. Chr.) die Alpen. Am Ende siegte trotzdem Rom.")
mc("Gegen welche Stadt führte Rom die Punischen Kriege?", ["Karthago", "Athen", "Alexandria", "Troja"], 0,
   "Karthago lag in Nordafrika (heute Tunesien). Die Römer nannten die Karthager „Punier“.")
year("In welchem Jahr v. Chr. wurde Gaius Julius Caesar ermordet? Gib nur die Zahl ein.", 44,
     "Caesar wurde an den Iden des März 44 v. Chr. im Senat erstochen. Die Täter wollten die Republik retten.")
mc("Warum wurde Caesar von Senatoren ermordet?", ["Sie fürchteten, dass er König werden und die Republik beenden wollte.",
   "Er hatte einen Krieg gegen Gallien verloren.", "Er wollte das Christentum verbieten.", "Er hatte die Stadt Rom angezündet."], 0,
   "Caesar hatte sich zum Diktator auf Lebenszeit machen lassen. Viele Senatoren sahen darin das Ende der Republik.")
short("Welchen Grenzfluss überschritt Caesar 49 v. Chr. mit seinem Heer und begann damit einen Bürgerkrieg?", ["Rubikon", "Rubicon"],
      "„Den Rubikon überschreiten“ sagt man heute noch, wenn man eine Entscheidung trifft, die man nicht mehr zurücknehmen kann.")
mc("Wer war der erste römische Kaiser?", ["Augustus", "Caesar", "Nero", "Konstantin"], 0,
   "Octavian erhielt 27 v. Chr. den Ehrennamen Augustus. Er nannte sich „Erster Bürger“ (princeps), herrschte aber allein.",
   "Nach ihm ist der Monat August benannt.")
tf("Caesar war der erste römische Kaiser.", False,
   "Falsch. Caesar war Diktator. Erster Kaiser wurde sein Adoptivsohn Octavian, genannt Augustus. Der Name Caesar wurde aber zum Titel (Kaiser).")
mc("Von welchem Namen kommt das deutsche Wort „Kaiser“?", ["Caesar", "Augustus", "Konsul", "Imperator"], 0,
   "Nach Caesar nannten sich die Herrscher „Caesar“. Daraus wurden „Kaiser“ und im Russischen „Zar“.")
order("Bringe die Abschnitte der römischen Geschichte in die richtige Reihenfolge.",
      ["Königszeit", "Republik", "Kaiserzeit", "Teilung in West- und Ostrom", "Ende des Weströmischen Reiches"],
      "Rom war zuerst Königreich, dann Republik, dann Kaiserreich. 395 wurde das Reich geteilt, 476 endete Westrom.")
match("Ordne die römischen Bauwerke ihrer Aufgabe zu.",
      [["Aquädukt", "Wasserleitung"], ["Thermen", "öffentliches Bad"], ["Forum", "Markt- und Versammlungsplatz"],
       ["Amphitheater", "Arena für Gladiatorenkämpfe"], ["Limes", "befestigte Grenze"]],
      "Viele dieser Bauwerke gab es in allen großen Städten des Reiches.")
mc("Was war der Limes?", ["eine befestigte Grenzanlage mit Wall, Palisaden und Wachtürmen", "eine römische Wasserleitung",
   "ein Tempel für Jupiter", "eine Straße von Rom nach Athen"], 0,
   "Der obergermanisch-raetische Limes zog sich über 500 km durch Süddeutschland. Er ist heute UNESCO-Welterbe.")
tf("Der Limes war eine völlig undurchlässige Mauer, an der es keinen Kontakt zwischen Römern und Germanen gab.", False,
   "Falsch. An Durchgängen wurde gehandelt und kontrolliert. Römer und Germanen tauschten Waren wie Glas, Wein, Felle und Bernstein.")
year("In welchem Jahr n. Chr. besiegten Germanen unter Arminius drei römische Legionen (Varusschlacht)?", 9,
     "Im Jahr 9 n. Chr. vernichtete Arminius die Legionen des Varus. Danach gab Rom das Ziel auf, Germanien bis zur Elbe zu erobern.")
short("Wie hieß der Cheruskerfürst, der 9 n. Chr. die Römer schlug? (lateinischer Name)", ["Arminius", "Armin"],
      "Arminius hatte selbst im römischen Heer gedient. Im 19. Jahrhundert machte man daraus den „Hermann“ (Hermannsdenkmal).")
mc("Was war eine Legion?", ["eine große Einheit des römischen Heeres", "ein Ehrentitel für Senatoren", "ein römisches Schiff",
   "ein Wagenrennen im Circus"], 0, "Eine Legion hatte mehrere tausend schwer bewaffnete Soldaten, die Legionäre.")
match("Welche deutschen Städte haben römische Wurzeln? Ordne den lateinischen Namen zu.",
      [["Colonia Claudia Ara Agrippinensium", "Köln"], ["Augusta Treverorum", "Trier"], ["Castra Regina", "Regensburg"],
       ["Mogontiacum", "Mainz"], ["Augusta Vindelicum", "Augsburg"]],
      "Viele Städte an Rhein und Donau gehen auf römische Lager oder Siedlungen zurück.")
match("Woher kommen diese deutschen Wörter? Ordne das lateinische Ursprungswort zu.",
      [["Mauer", "murus"], ["Fenster", "fenestra"], ["Keller", "cellarium"], ["Wein", "vinum"], ["Straße", "(via) strata"]],
      "Die Germanen übernahmen mit dem Steinbau und dem Weinanbau auch die lateinischen Wörter dafür.")
mc("Was bedeutet „Romanisierung“?", ["Die Menschen in den Provinzen übernahmen römische Sprache, Lebensweise und Kultur.",
   "Alle Bewohner mussten nach Rom umziehen.", "Die Römer übernahmen die germanische Sprache.", "Rom wurde zur Hauptstadt Germaniens."], 0,
   "In den Provinzen entstanden Städte, Straßen und Bäder nach römischem Vorbild. Viele sprachen Latein.")
short("Wie hieß das Familienoberhaupt in einer römischen Familie? (lateinisch)", ["pater familias", "paterfamilias"],
      "Der pater familias hatte große Macht über Frau, Kinder und Sklaven, sogar über ihr Leben.")
tf("Römische Frauen durften in der Volksversammlung abstimmen und Konsul werden.", False,
   "Falsch. Frauen hatten keine politischen Rechte. Sie konnten aber z. B. Besitz erben und waren im Haushalt wichtig.")
mc("Welche Stellung hatten Sklaven im Römischen Reich?", ["Sie galten als Besitz ihres Herrn und hatten keine Bürgerrechte.",
   "Sie waren gleichberechtigte Bürger.", "Sie durften den Senat wählen.", "Es gab im Römischen Reich keine Sklaven."], 0,
   "Sklaven waren oft Kriegsgefangene. Manche wurden freigelassen und hießen dann Freigelassene.")
short("Wie hieß der Gladiator, der um 73 v. Chr. einen großen Sklavenaufstand anführte?", ["Spartacus", "Spartakus"],
      "Spartacus besiegte mehrere römische Heere, bevor der Aufstand 71 v. Chr. niedergeschlagen wurde.")
year("In welchem Jahr n. Chr. verschüttete der Vesuv die Stadt Pompeji?", 79,
     "79 n. Chr. begruben Asche und Bimsstein Pompeji. Ausgrabungen zeigen deshalb sehr genau, wie Römer lebten.")
mc("Warum ist Pompeji für die Geschichtswissenschaft so wertvoll?", ["Die Asche hat Häuser, Gegenstände und Wandbilder fast unverändert erhalten.",
   "Dort wurden alle Bücher der Römer gefunden.", "Pompeji war die Hauptstadt des Reiches.", "Die Stadt ist bis heute bewohnt."], 0,
   "Pompeji ist eine gegenständliche Quelle: Man sieht Bäckereien, Wohnhäuser und sogar Inschriften an Wänden.")
match("Ordne die römischen Götter ihrem Bereich zu.",
      [["Jupiter", "Göttervater, Himmel und Blitz"], ["Mars", "Krieg"], ["Neptun", "Meer"], ["Venus", "Liebe"], ["Merkur", "Handel und Boten"]],
      "Die Römer übernahmen viele Götter der Griechen und gaben ihnen lateinische Namen, z. B. Zeus → Jupiter.")
mc("Welcher Kaiser förderte das Christentum und ließ es im Römischen Reich erlauben?", ["Konstantin", "Nero", "Augustus", "Caesar"], 0,
   "Unter Konstantin (Mailänder Vereinbarung 313) durften Christen ihren Glauben frei ausüben.")
year("In welchem Jahr n. Chr. erlaubten die Kaiser Konstantin und Licinius den Christen die freie Ausübung ihres Glaubens (Mailänder Vereinbarung)?", 313,
     "313 endeten die Verfolgungen. Später, unter Kaiser Theodosius, wurde das Christentum sogar Staatsreligion.")
order("Bringe die Entwicklung des Christentums im Römischen Reich in die richtige Reihenfolge.",
      ["Wirken von Jesus in Palästina", "Christen werden zeitweise verfolgt", "Konstantin erlaubt das Christentum",
       "Das Christentum wird unter Theodosius Staatsreligion"],
      "Aus einer verfolgten Minderheit wurde in rund 350 Jahren die Religion des ganzen Reiches.")
mc("Warum wurden Christen in der römischen Kaiserzeit zeitweise verfolgt?", ["Sie weigerten sich, dem Kaiser wie einem Gott zu opfern.",
   "Sie wollten Rom erobern.", "Sie zahlten keine Steuern für Straßen.", "Sie sprachen kein Latein."], 0,
   "Christen glaubten nur an einen Gott. Das Opfer für den Kaiser galt aber als Zeichen der Treue zum Staat.")
year("In welchem Jahr wurde das Römische Reich endgültig in ein West- und ein Ostreich geteilt?", 395,
     "Nach dem Tod von Kaiser Theodosius 395 erbten seine beiden Söhne je eine Hälfte des Reiches.")
year("In welchem Jahr wurde der letzte weströmische Kaiser abgesetzt?", 476,
     "476 setzte der germanische Heerführer Odoaker den jungen Kaiser Romulus Augustulus ab. Das gilt als Ende Westroms.")
tf("Mit dem Ende Westroms 476 ging auch das Oströmische Reich unter.", False,
   "Falsch. Ostrom mit der Hauptstadt Konstantinopel bestand noch fast 1000 Jahre, bis 1453.")
short("Wie hieß die Hauptstadt des Oströmischen Reiches? (heute Istanbul)", ["Konstantinopel", "Byzanz", "Constantinopel"],
      "Konstantin gründete die Stadt 330 neu an der Stelle von Byzanz. Heute heißt sie Istanbul.")
mc("Welches Ereignis gilt meist als Beginn der Völkerwanderung?", ["der Vorstoß der Hunnen nach Europa um 375",
   "die Gründung Roms", "die Varusschlacht", "der Bau des Limes"], 0,
   "Die Hunnen aus Zentralasien drängten die Goten nach Westen. Viele Völker zogen daraufhin ins Römische Reich.")
multi("Welche Gründe trugen zum Untergang des Weströmischen Reiches bei? (mehrere richtig)",
      ["Angriffe germanischer Völker während der Völkerwanderung", "Kämpfe um den Kaiserthron und Bürgerkriege",
       "hohe Kosten für Heer und Grenzschutz", "die Erfindung des Buchdrucks", "die Entdeckung Amerikas"], [0, 1, 2],
      "Mehrere Ursachen wirkten zusammen. Buchdruck und Amerika gehören in eine viel spätere Zeit.")
cloze("Rom war zuerst ein ___, regiert von Königen. Danach folgte die ___, in der Senat und Konsuln regierten. "
      "Mit Augustus begann die ___.",
      [["Königreich", "Königtum"], ["Republik", "res publica"], ["Kaiserzeit", "Kaiserreich", "Prinzipat"]],
      "Königszeit, Republik und Kaiserzeit sind die drei großen Abschnitte bis zur Reichsteilung.")
cloze("Die Germanen besiegten die Römer im Jahr ___ n. Chr. Ihr Anführer hieß ___.", [["9"], ["Arminius", "Armin", "Hermann"]],
      "Nach dieser Niederlage blieben Rhein und Donau, später der Limes, die Grenze.")
mc("Woher stammen die Nachrichten über die Germanen vor allem?", ["von römischen Schriftstellern wie Tacitus",
   "aus germanischen Geschichtsbüchern", "aus Tagebüchern von Arminius", "aus Zeitungen"], 0,
   "Die Germanen schrieben fast nichts auf. Wir kennen sie vor allem aus römischer Sicht – das muss man beim Lesen beachten.",
   "Die Germanen hatten kaum eine Schriftkultur.")
tf("Die Römer bauten ein großes Straßennetz durch ihr ganzes Reich.", True,
   "Richtig. Die Straßen dienten vor allem dem schnellen Truppenmarsch, aber auch Händlern und Boten.")
mc("Welche Sprache sprach man im Westen des Römischen Reiches?", ["Latein", "Griechisch", "Germanisch", "Arabisch"], 0,
   "Aus dem Latein entwickelten sich Italienisch, Französisch, Spanisch, Portugiesisch und Rumänisch.")
multi("Was haben wir bis heute von den Römern übernommen? (mehrere richtig)", ["lateinische Lehnwörter in der deutschen Sprache",
      "die lateinische Schrift (unser Alphabet)", "Grundlagen des Rechts", "das Telefon", "das Internet"], [0, 1, 2],
      "Das römische Recht beeinflusst bis heute viele Gesetzbücher in Europa.")
mc("Was war ein Kastell?", ["ein befestigtes Militärlager am Limes", "ein Badehaus", "ein Tempel", "ein Theater"], 0,
   "Das Wort kommt vom lateinischen „castellum“. Das Kastell Saalburg im Taunus wurde nachgebaut und ist heute ein Museum.")
mc("Was war das Kolosseum in Rom?", ["ein riesiges Amphitheater für Gladiatorenkämpfe und Tierhetzen", "der Sitz des Senats",
   "ein Hafen am Tiber", "die größte Bibliothek"], 0, "Das Kolosseum fasste rund 50.000 Zuschauer. „Brot und Spiele“ sollten das Volk zufrieden halten.")
free("Beschreibe in 2 bis 3 Sätzen, wie Römer und Germanen am Limes miteinander lebten.",
     "Am Limes gab es nicht nur Kampf, sondern auch Handel. Germanen tauschten Felle, Bernstein oder Vieh gegen römische Waren wie "
     "Wein, Glas und Schmuck. Manche Germanen dienten sogar im römischen Heer.",
     ["Handel oder Austausch genannt", "mindestens ein Beispiel für Waren oder Kontakte"])

# ------------------------------------------------------------------ Mittelalter (Wiederholung)
topic("mittelalter")
mc("Welchen Zeitraum bezeichnet man ungefähr als Mittelalter?", ["etwa 500 bis 1500 n. Chr.", "etwa 3000 bis 500 v. Chr.",
   "etwa 1500 bis 1800 n. Chr.", "etwa 1800 bis 1900 n. Chr."], 0,
   "Das Mittelalter liegt zwischen Antike und Neuzeit. Die Grenzen sind fließend, deshalb sagt man „etwa“.")
order("Bringe die Epochen in die richtige Reihenfolge.", ["Urgeschichte", "Antike", "Mittelalter", "Neuzeit"],
      "Der Name „Mittelalter“ entstand später: Gelehrte der Renaissance sahen es als „mittlere Zeit“ zwischen Antike und ihrer eigenen Zeit.")
year("In welchem Jahr wurde Karl der Große in Rom zum Kaiser gekrönt?", 800,
     "Am Weihnachtstag 800 krönte Papst Leo III. Karl in Rom. Damit gab es im Westen wieder einen Kaiser.")
mc("Wie nennt man die Herrschaftsform, bei der der König ohne feste Hauptstadt von Pfalz zu Pfalz zog?", ["Reisekönigtum",
   "Stadtkönigtum", "Wahlkönigtum", "Erbkönigtum"], 0,
   "Der König musste überall im Reich Recht sprechen und zeigen, dass er herrscht. In den Pfalzen machte er Station.")
short("Wie hießen die Burgen und Höfe, in denen der reisende König mit seinem Gefolge wohnte?", ["Pfalzen", "Pfalz", "Kaiserpfalz", "Kaiserpfalzen", "Königspfalz", "Königspfalzen"],
      "Eine Pfalz war ein Wohn- und Wirtschaftshof. Gut erhalten ist zum Beispiel die Kaiserpfalz in Goslar.")
year("In welchem Jahr wurde Otto I. in Rom zum Kaiser gekrönt?", 962,
     "Mit Otto I. beginnt die lange Verbindung von deutschem Königtum und Kaiserkrone.")
mc("Wie lautet die Dreiteilung der mittelalterlichen Ständegesellschaft?", ["Geistliche – Adel – Bauern",
   "Kaiser – Bürger – Sklaven", "Händler – Handwerker – Ritter", "Arme – Mittelschicht – Reiche"], 0,
   "Man sagte: Die Geistlichen beten, die Adligen kämpfen und schützen, die Bauern arbeiten.")
match("Ordne den Ständen ihre Aufgabe nach mittelalterlicher Vorstellung zu.",
      [["Geistliche (Klerus)", "beten für das Seelenheil aller"], ["Adel", "kämpfen und schützen"], ["Bauern", "arbeiten und ernähren alle"]],
      "Man nannte die Stände auch Lehrstand, Wehrstand und Nährstand. Die Ordnung galt als von Gott gewollt.")
tf("Im Mittelalter galt die Ständeordnung als gottgewollt.", True,
   "Richtig. Man wurde in seinen Stand hineingeboren, und ein Aufstieg war sehr schwer.")
match("Ordne die Begriffe des Lehnswesens zu.",
      [["Lehnsherr", "vergibt Land und Schutz"], ["Vasall", "erhält das Land und schuldet Treue und Kriegsdienst"],
       ["Lehen", "das verliehene Land oder Amt"]],
      "Lehnsherr und Vasall waren durch einen Treueid gegenseitig verpflichtet.")
mc("Was musste ein Vasall seinem Lehnsherrn leisten?", ["Treue, Rat und Kriegsdienst", "nur eine einmalige Geldzahlung",
   "nichts, das Lehen war ein Geschenk", "er musste ihm Bücher abschreiben"], 0,
   "Dafür bekam er ein Lehen, meist Land mit Bauern, von dessen Erträgen er lebte.")
mc("Was war die Grundherrschaft?", ["Ein Grundherr besaß Land und hatte Macht über die Bauern, die es bewirtschafteten.",
   "Bauern besaßen ihr eigenes Land und waren völlig frei.", "Der König verteilte jedes Jahr neue Felder.",
   "Eine Stadt verwaltete das Umland."], 0, "Die abhängigen Bauern bekamen Schutz, mussten aber Abgaben leisten und Frondienste verrichten.")
match("Ordne die Begriffe aus dem Leben der Bauern zu.",
      [["Frondienst", "unbezahlte Arbeit auf dem Land des Grundherrn"], ["Zehnt", "Abgabe von etwa einem Zehntel der Ernte an die Kirche"],
       ["Hörige", "abhängige Bauern, die an das Land gebunden waren"], ["Allmende", "Weide und Wald, die alle im Dorf nutzen durften"]],
      "Die Bauern trugen die Hauptlast. Sie machten über 90 % der Bevölkerung aus.")
mc("Was ist die Dreifelderwirtschaft?", ["Ein Feld trägt Wintergetreide, eines Sommergetreide, eines liegt brach – jedes Jahr wird gewechselt.",
   "Ein Bauer besitzt genau drei Felder.", "Man erntet dreimal im Jahr.", "Drei Bauern teilen sich einen Pflug."], 0,
   "Durch das Brachjahr konnte sich der Boden erholen. Die Erträge stiegen im Vergleich zur Zweifelderwirtschaft.")
short("Wie heißt die Mönchsregel, die Benedikt von Nursia aufschrieb? Kurzform auf Latein: „Bete und …“", ["ora et labora", "arbeite", "labora"],
      "„Ora et labora“ – bete und arbeite. Der Tag der Mönche war zwischen Gebet und Arbeit genau eingeteilt.")
multi("Welche Aufgaben erfüllten Klöster im Mittelalter? (mehrere richtig)", ["Bücher abschreiben und Wissen bewahren",
      "Kranke pflegen und Arme versorgen", "Schulen für Kinder betreiben", "Fabriken mit Dampfmaschinen betreiben",
      "neue Pflanzen und Anbaumethoden verbreiten"], [0, 1, 2, 4],
      "Klöster waren Orte des Glaubens, der Bildung, der Pflege und der Landwirtschaft. Dampfmaschinen gab es erst viel später.")
short("Wie heißt der Raum im Kloster, in dem Mönche Bücher abschrieben?", ["Skriptorium", "Schreibstube", "Scriptorium"],
      "Ein Buch abzuschreiben dauerte oft Monate. Deshalb waren Bücher sehr wertvoll.")
short("Wie heißt der Vorsteher eines Klosters?", ["Abt", "Äbtissin", "Abt oder Äbtissin"],
      "Ein Mönchskloster leitet ein Abt, ein Frauenkloster eine Äbtissin.")
match("Ordne die Teile einer mittelalterlichen Burg ihrer Aufgabe zu.",
      [["Bergfried", "höchster Turm, letzte Zuflucht"], ["Palas", "Wohn- und Festsaalgebäude"], ["Zugbrücke", "hochklappbarer Zugang über den Graben"],
       ["Zinnen", "Mauerzacken, hinter denen Verteidiger Deckung fanden"], ["Burgkapelle", "Raum für den Gottesdienst"]],
      "Burgen dienten zum Schutz, als Wohnsitz und als Zeichen der Macht.")
mc("Bei welcher Thüringer Stadt liegt die Wartburg?", ["Eisenach", "Erfurt", "Jena", "Gera"], 0,
   "Die Wartburg über Eisenach ist UNESCO-Welterbe. Dort wohnten im Mittelalter die Landgrafen von Thüringen.")
mc("Welche Heilige lebte im 13. Jahrhundert auf der Wartburg und half Armen und Kranken?", ["Elisabeth von Thüringen",
   "Hildegard von Bingen", "Jeanne d’Arc", "Katharina von Bora"], 0,
   "Elisabeth war Landgräfin. Sie gründete später in Marburg ein Hospital und wurde nach ihrem Tod heiliggesprochen.")
tf("Auf der Wartburg lebten im Hochmittelalter die Landgrafen von Thüringen.", True,
   "Richtig. Die Ludowinger bauten die Wartburg zu ihrem Herrschaftssitz aus.")
mc("Welcher Satz beschreibt, warum viele Menschen im Mittelalter in die Städte zogen?", ["„Stadtluft macht frei“: Wer lange genug in der Stadt lebte, war nicht mehr Höriger.",
   "In der Stadt musste niemand arbeiten.", "Der König verbot das Leben auf dem Land.", "Nur in Städten gab es Kirchen."], 0,
   "Nach einer Frist von „Jahr und Tag“ konnte ein entlaufener Höriger nicht mehr zurückgefordert werden.")
match("Ordne die Begriffe der mittelalterlichen Stadt zu.",
      [["Zunft", "Vereinigung der Handwerker eines Berufs"], ["Gilde", "Vereinigung der Kaufleute"], ["Patrizier", "reiche Familien der Oberschicht, oft im Rat"],
       ["Stadtrat", "Gremium, das die Stadt regierte"], ["Marktrecht", "Erlaubnis, regelmäßig Markt abzuhalten"]],
      "Städte hatten eigene Rechte und regierten sich oft selbst.")
mc("Welche Besonderheit hat die Krämerbrücke in Erfurt?", ["Sie ist auf ganzer Länge mit bewohnten Häusern bebaut.",
   "Sie ist die längste Brücke Europas.", "Sie besteht aus Gold.", "Sie wurde von den Römern gebaut."], 0,
   "Auf der Krämerbrücke verkauften Händler früher Waren. Sie ist eine der längsten durchgehend bebauten Brücken Europas.")
tf("Die Alte Synagoge in Erfurt gehört zu den ältesten erhaltenen Synagogen Europas.", True,
   "Richtig. Teile stammen aus der Zeit um 1100. Zusammen mit der Mikwe gehört sie zum UNESCO-Welterbe.")
mc("Was ist eine Mikwe?", ["ein jüdisches Ritualbad", "ein christliches Kloster", "ein Marktplatz", "eine Burgmauer"], 0,
   "Das Wasser einer Mikwe stammt aus natürlichen Quellen oder Grundwasser. Erfurt hat eine mittelalterliche Mikwe.")
mc("Welche Berufe durften Juden im Mittelalter oft ausüben, als ihnen viele Zünfte verschlossen waren?",
   ["Geldverleih und Handel", "Ritter und Burgherr", "Bischof", "Zunftmeister der Bäcker"], 0,
   "Christen war das Zinsnehmen von der Kirche verboten. Juden wurden in den Geldverleih gedrängt – das schürte oft Neid und Hass.")
tf("Juden lebten im Mittelalter immer sicher und gleichberechtigt in den Städten.", False,
   "Falsch. Sie standen oft unter dem Schutz des Königs gegen Geld, wurden aber immer wieder verfolgt und vertrieben, z. B. während der Pest.")
year("In welchem Jahr rief Papst Urban II. zum ersten Kreuzzug auf?", 1095,
     "1095 rief der Papst in Clermont dazu auf, Jerusalem zu „befreien“. Viele folgten dem Ruf „Gott will es!“.")
year("In welchem Jahr eroberten die Kreuzfahrer Jerusalem?", 1099,
     "1099 nahmen die Kreuzfahrer Jerusalem ein und töteten dabei sehr viele Muslime und Juden.")
multi("Welche Folgen hatten die Kreuzzüge? (mehrere richtig)", ["Verfolgung und Ermordung von Juden in Städten am Rhein",
      "Kontakt mit der arabischen Kultur und Wissenschaft", "Handel mit Waren wie Gewürzen und Seide nahm zu",
      "Christen und Muslime lebten danach dauerhaft in Frieden", "Amerika wurde entdeckt"], [0, 1, 2],
      "1096 töteten Kreuzfahrer viele Juden in Speyer, Worms und Mainz. Zugleich lernten Europäer Wissen und Waren aus dem Orient kennen.")
year("In welchem Jahr ging König Heinrich IV. nach Canossa, um den Papst um Lösung vom Bann zu bitten?", 1077,
     "Der „Gang nach Canossa“ war ein Höhepunkt des Investiturstreits zwischen Kaiser und Papst.")
mc("Worum ging es im Investiturstreit?", ["Wer darf Bischöfe in ihr Amt einsetzen – der König oder der Papst?",
   "Wer darf Steuern in den Städten eintreiben?", "Welche Sprache in der Kirche gesprochen wird.", "Wer die Kreuzzüge bezahlen muss."], 0,
   "Investitur heißt Einsetzung. Das Wormser Konkordat 1122 brachte einen Kompromiss.")
mc("Welche Krankheit tötete Mitte des 14. Jahrhunderts einen großen Teil der Menschen in Europa?", ["die Pest", "die Grippe",
   "die Pocken", "die Masern"], 0, "Die Pest („Schwarzer Tod“) wurde durch Bakterien übertragen, oft über Flöhe von Ratten.")
tf("Während der Pest wurden in vielen Städten Juden fälschlich beschuldigt, Brunnen vergiftet zu haben.", True,
   "Richtig. Auf diese Lügen folgten Pogrome. Auch in Erfurt wurde 1349 die jüdische Gemeinde ausgelöscht. Dabei wurde der Erfurter Schatz versteckt.")
short("Wie hieß der Städtebund der Kaufleute an Nord- und Ostsee im Mittelalter?", ["Hanse", "die Hanse", "Hansa"],
      "Zur Hanse gehörten u. a. Lübeck, Hamburg und Bremen. Daher heißen sie bis heute „Hansestädte“.")
mc("Wie wurde ein Junge im Mittelalter Ritter?", ["Er diente als Page und Knappe und erhielt dann den Ritterschlag.",
   "Er kaufte sich ein Pferd auf dem Markt.", "Er bestand eine Prüfung an der Universität.", "Er wurde vom Volk gewählt."], 0,
   "Mit etwa 7 Jahren kam ein Junge als Page an einen Hof, mit 14 wurde er Knappe, mit etwa 21 Ritter.")
order("Bringe die Ausbildung zum Ritter in die richtige Reihenfolge.", ["Page", "Knappe", "Ritterschlag", "Ritter"],
      "Über viele Jahre lernte der Junge Reiten, Kämpfen und höfisches Benehmen.")
cloze("Die Bauern mussten dem ___ Abgaben zahlen und ___ leisten. Der Kirche zahlten sie den ___.",
      [["Grundherrn", "Grundherr", "Grundherren"], ["Frondienste", "Frondienst", "Fron"], ["Zehnt", "Zehnten", "Kirchenzehnt"]],
      "So lebten Adel und Kirche von der Arbeit der Bauern.")
cloze("Im Kloster lebten ___ nach der Regel des heiligen ___. Ihr Leitspruch hieß „Bete und ___“.",
      [["Mönche", "Nonnen", "Mönche und Nonnen"], ["Benedikt", "Benedikt von Nursia"], ["arbeite"]],
      "Die Benediktsregel stammt aus dem 6. Jahrhundert und gilt in vielen Klöstern bis heute.")
order("Bringe diese Ereignisse in die richtige zeitliche Reihenfolge.",
      ["Kaiserkrönung Karls des Großen", "Kaiserkrönung Ottos I.", "Gang nach Canossa", "Eroberung Jerusalems im ersten Kreuzzug", "große Pestwelle in Europa"],
      "800 – 962 – 1077 – 1099 – ab 1347.")
mc("Woraus bestand die Kleidung eines einfachen Bauern im Mittelalter meist?", ["aus grobem Leinen oder Wolle", "aus Seide",
   "aus Baumwolle aus Amerika", "aus Kunststoff"], 0,
   "Seide war sehr teuer und kam aus dem Orient. Baumwolle aus Amerika gab es noch nicht.")
tf("Im Mittelalter konnten die meisten Menschen lesen und schreiben.", False,
   "Falsch. Lesen und Schreiben konnten vor allem Geistliche. Erst mit Städten und Schulen lernten es auch mehr Bürger.")
mc("Was bedeutet „Reichsinsignien“?", ["die Herrschaftszeichen des Kaisers wie Krone, Zepter und Reichsapfel",
   "die Grenzen des Reiches", "die Gesetze des Reiches", "die Wappen aller Städte"], 0,
   "Wer die Insignien besaß, zeigte, dass er rechtmäßig herrschte. Die Reichskrone liegt heute in Wien.")
match("Ordne die Herrscher ihrer Zeit zu.",
      [["Karl der Große", "um 800"], ["Otto I.", "um 960"], ["Heinrich IV.", "um 1077"], ["Friedrich I. Barbarossa", "um 1170"]],
      "Barbarossa („Rotbart“) regierte im 12. Jahrhundert. Der Sage nach schläft er im Kyffhäuser in Thüringen.")
mc("Welcher Kaiser schläft der Sage nach im Kyffhäuser-Gebirge?", ["Friedrich I. Barbarossa", "Karl der Große", "Otto I.", "Napoleon"], 0,
   "Die Sage erzählt, er werde eines Tages zurückkehren und das Reich erneuern. Das Kyffhäuserdenkmal erinnert daran.")
free("Vergleiche den Tagesablauf eines Bauernkindes im Mittelalter mit deinem eigenen. Nenne zwei Unterschiede.",
     "Ein Bauernkind ging meist nicht zur Schule, sondern musste schon früh auf dem Feld, im Stall oder im Haushalt mithelfen. "
     "Ich gehe zur Schule und habe Freizeit. Außerdem gab es kein elektrisches Licht, deshalb richtete sich der Tag nach der Sonne.",
     ["zwei Unterschiede genannt (z. B. Arbeit statt Schule, kein Strom, wenig Freizeit)", "Vergleich mit dem eigenen Leben"])

# ------------------------------------------------------------------ Renaissance, Humanismus, Erfindungen, Entdeckungen
topic("neuzeit")
mc("Was bedeutet das Wort „Renaissance“?", ["Wiedergeburt", "Erfindung", "Entdeckung", "Glaubensspaltung"], 0,
   "Gemeint ist die Wiedergeburt der antiken Kunst und Bildung. Die Renaissance begann im 14./15. Jahrhundert in Italien.")
mc("In welchem Land begann die Renaissance?", ["Italien", "England", "Schweden", "Russland"], 0,
   "Reiche Handelsstädte wie Florenz und Venedig förderten Künstler und Gelehrte. Überall standen dort noch Bauten der Römer.")
mc("Welche reiche Familie förderte in Florenz viele Künstler der Renaissance?", ["die Medici", "die Fugger", "die Habsburger", "die Hohenzollern"], 0,
   "Die Medici waren Bankiers. Als Mäzene bezahlten sie Künstler wie Botticelli und Michelangelo.")
short("Wie heißt der lateinische Leitspruch der Humanisten, der „zurück zu den Quellen“ bedeutet?", ["ad fontes"],
      "Die Humanisten wollten die Texte der Antike im Original lesen, statt sich nur auf spätere Auslegungen zu verlassen.")
mc("Was stand für die Humanisten im Mittelpunkt?", ["der Mensch mit seinen Fähigkeiten, gebildet durch das Studium der Antike",
   "nur das Leben nach dem Tod", "der Kampf gegen alle Bücher", "die Rückkehr zur Jungsteinzeit"], 0,
   "„Humanus“ heißt menschlich. Der Mensch sollte seine Begabungen durch Bildung entfalten.")
short("Wie hieß der bekannteste Humanist aus den Niederlanden, der eine griechische Ausgabe des Neuen Testaments herausgab?",
      ["Erasmus von Rotterdam", "Erasmus"], "Erasmus’ Ausgabe von 1516 nutzte auch Luther für seine Übersetzung.")
match("Ordne die Künstler und Gelehrten der Renaissance ihrem Werk zu.",
      [["Leonardo da Vinci", "Mona Lisa"], ["Michelangelo", "Deckenfresken der Sixtinischen Kapelle"], ["Albrecht Dürer", "Selbstbildnisse und Holzschnitte aus Nürnberg"],
       ["Nikolaus Kopernikus", "heliozentrisches Weltbild"], ["Johannes Gutenberg", "Buchdruck mit beweglichen Lettern"]],
      "Typisch für die Renaissance: Menschen wurden genau und lebensnah dargestellt, und man erforschte die Natur.")
mc("Was ist das Besondere an Leonardo da Vinci?", ["Er war Maler, Erfinder, Ingenieur und Naturforscher zugleich.",
   "Er entdeckte Amerika.", "Er schrieb die 95 Thesen.", "Er war König von Frankreich."], 0,
   "Leonardo gilt als „Universalgenie“. Er zeichnete Flugmaschinen und untersuchte den Körperbau des Menschen.")
mc("Was besagt das heliozentrische Weltbild?", ["Die Sonne steht im Mittelpunkt, die Erde kreist um sie.",
   "Die Erde steht im Mittelpunkt, die Sonne kreist um sie.", "Die Erde ist eine Scheibe.", "Der Mond ist der Mittelpunkt."], 0,
   "„Helios“ ist griechisch für Sonne. Kopernikus begründete dieses Weltbild, Galilei unterstützte es mit dem Fernrohr.")
match("Ordne die Weltbilder zu.",
      [["geozentrisch", "Erde im Mittelpunkt"], ["heliozentrisch", "Sonne im Mittelpunkt"]],
      "Im Mittelalter galt das geozentrische Weltbild nach Ptolemäus. Kopernikus stellte es infrage.")
tf("Die meisten Gelehrten des Mittelalters hielten die Erde für eine Scheibe.", False,
   "Falsch. Gebildete Menschen wussten seit der Antike, dass die Erde eine Kugel ist. Strittig war, ob sie oder die Sonne im Mittelpunkt steht.")
mc("Warum kam Galileo Galilei mit der Kirche in Konflikt?", ["Er vertrat das heliozentrische Weltbild.",
   "Er wollte einen neuen Papst wählen.", "Er hatte Amerika entdeckt.", "Er übersetzte die Bibel ins Deutsche."], 0,
   "1633 musste Galilei vor einem Kirchengericht seine Lehre widerrufen. Er stand danach unter Hausarrest.")
short("Welcher Mainzer erfand um 1450 den Buchdruck mit beweglichen Metalllettern?", ["Gutenberg", "Johannes Gutenberg", "Johannes Gensfleisch"],
      "Gutenberg druckte unter anderem eine prachtvolle Bibel. Bücher wurden dadurch viel schneller und billiger.")
mc("Welche Folge hatte der Buchdruck?", ["Wissen und neue Ideen verbreiteten sich schnell und billig.",
   "Bücher wurden teurer als vorher.", "Nur noch Mönche konnten lesen.", "Handschriften wurden wertvoller und häufiger."], 0,
   "Ohne den Buchdruck hätten sich auch Luthers Schriften nicht so schnell verbreitet.")
cloze("Gutenberg setzte einzelne ___ aus Metall zu Zeilen zusammen. Seine Werkstatt lag in ___.",
      [["Lettern", "Buchstaben", "Typen", "Letter"], ["Mainz"]],
      "Die Lettern konnten immer wieder neu zusammengesetzt werden – das war der entscheidende Vorteil.")
year("In welchem Jahr erreichte Christoph Kolumbus Amerika?", 1492,
     "Am 12. Oktober 1492 landete Kolumbus auf einer Insel der Bahamas. Er glaubte, in Indien zu sein.")
mc("Welches Ziel hatte Kolumbus eigentlich?", ["Er wollte auf dem Westweg nach Indien segeln.", "Er wollte Amerika erobern.",
   "Er wollte den Nordpol erreichen.", "Er wollte Afrika umrunden."], 0,
   "Weil er dachte, in Indien zu sein, nannte er die Menschen dort „Indios“. Daher kommt das Wort „Indianer“.")
mc("In wessen Auftrag segelte Kolumbus?", ["im Auftrag des spanischen Königspaares", "im Auftrag des Papstes",
   "im Auftrag der Hanse", "im Auftrag des deutschen Kaisers"], 0, "Isabella von Kastilien und Ferdinand von Aragón finanzierten die Fahrt.")
short("Nach welchem Seefahrer wurde Amerika benannt? (Vorname)", ["Amerigo", "Amerigo Vespucci"],
      "Amerigo Vespucci erkannte, dass es sich um einen neuen Kontinent handelt. Ein Kartenzeichner benannte ihn 1507 nach ihm.")
year("In welchem Jahr erreichte Vasco da Gama auf dem Seeweg um Afrika Indien?", 1498,
     "Damit hatten die Portugiesen einen direkten Seeweg zu den Gewürzen Indiens gefunden.")
mc("Wessen Expedition umsegelte als erste die ganze Erde (1519 bis 1522)?", ["die Expedition Ferdinand Magellans",
   "die Expedition von Kolumbus", "die Expedition Vasco da Gamas", "die Expedition von Marco Polo"], 0,
   "Magellan selbst starb unterwegs auf den Philippinen. Nur ein Schiff unter Juan Sebastián Elcano kam zurück.")
order("Bringe die Entdeckungsfahrten in die richtige Reihenfolge.",
      ["Kolumbus erreicht Amerika", "Vasco da Gama erreicht Indien", "Magellans Expedition beginnt die Weltumsegelung"],
      "1492 – 1498 – 1519.")
multi("Warum suchten Europäer im 15. Jahrhundert einen Seeweg nach Indien? (mehrere richtig)",
      ["Gewürze, Seide und Edelsteine waren sehr wertvoll.", "Der Landweg war lang und durch Zwischenhändler teuer.",
       "Nach der Eroberung Konstantinopels 1453 kontrollierte das Osmanische Reich wichtige Handelswege.",
       "In Europa gab es keine Schiffe.", "Man wollte vor der Pest nach Indien fliehen."], [0, 1, 2],
      "Wer einen direkten Seeweg fand, konnte riesige Gewinne machen.")
year("In welchem Jahr eroberten die Osmanen Konstantinopel?", 1453,
     "Damit endete das Oströmische (Byzantinische) Reich. Viele griechische Gelehrte flohen nach Italien.")
match("Ordne die Hilfsmittel der Seefahrer ihrer Aufgabe zu.",
      [["Kompass", "zeigt die Himmelsrichtung"], ["Astrolabium", "bestimmt mit den Sternen die geografische Breite"],
       ["Karavelle", "wendiges Segelschiff für Entdeckungsfahrten"], ["Logleine", "misst die Geschwindigkeit des Schiffes"]],
      "Erst mit solchen Hilfsmitteln wagten sich Seefahrer weit auf den offenen Ozean.")
mc("Was ist der „Erdapfel“ von Martin Behaim (1492, Nürnberg)?", ["der älteste erhaltene Globus", "eine Kartoffelsorte",
   "ein Fernrohr", "ein Segelschiff"], 0, "Amerika fehlt auf diesem Globus noch – er entstand kurz bevor Kolumbus zurückkehrte.")
short("Welcher Spanier eroberte ab 1519 das Reich der Azteken in Mexiko?", ["Cortés", "Hernán Cortés", "Cortez", "Hernando Cortés"],
      "Mit wenigen hundert Soldaten, einheimischen Verbündeten und durch eingeschleppte Krankheiten besiegte er die Azteken.")
short("Welcher Spanier eroberte das Reich der Inka in Südamerika?", ["Pizarro", "Francisco Pizarro"],
      "Pizarro nahm den Inka-Herrscher Atahualpa gefangen und ließ ihn trotz Lösegeld töten.")
match("Ordne die Hochkulturen Amerikas ihrem Gebiet zu.",
      [["Azteken", "Mexiko (Hauptstadt Tenochtitlan)"], ["Inka", "Anden in Südamerika (Hauptstadt Cusco)"], ["Maya", "Halbinsel Yucatán und Mittelamerika"]],
      "Diese Kulturen hatten große Städte, Tempel und Kalender, lange bevor die Europäer kamen.")
mc("Was war die Hauptursache dafür, dass so viele Ureinwohner Amerikas nach der Ankunft der Europäer starben?",
   ["eingeschleppte Krankheiten wie Pocken, gegen die sie nicht immun waren", "eine Eiszeit", "Vulkanausbrüche", "Hungersnöte durch Kartoffeln"], 0,
   "Dazu kamen Kriege, Zwangsarbeit und Gewalt. Ganze Völker wurden ausgelöscht.")
mc("Welcher spanische Geistliche klagte die Grausamkeit gegen die Ureinwohner Amerikas öffentlich an?", ["Bartolomé de Las Casas",
   "Hernán Cortés", "Martin Luther", "Amerigo Vespucci"], 0,
   "Las Casas schrieb 1542 einen Bericht über die Verbrechen der Eroberer. Er setzte sich für die Rechte der Ureinwohner ein.")
mc("Was versteht man unter dem „Dreieckshandel“?", ["Waren aus Europa nach Afrika, versklavte Menschen nach Amerika, Rohstoffe wie Zucker nach Europa",
   "Handel zwischen drei deutschen Städten", "Handel mit dreieckigen Münzen", "Handel zwischen Indien, China und Japan"], 0,
   "Millionen Afrikanerinnen und Afrikaner wurden verschleppt und auf Plantagen versklavt. Das ist ein großes Verbrechen der europäischen Geschichte.")
multi("Welche Pflanzen kamen nach der Entdeckung Amerikas nach Europa? (mehrere richtig)", ["Kartoffel", "Tomate", "Mais",
      "Weizen", "Roggen"], [0, 1, 2], "Weizen und Roggen gab es in Europa schon seit der Jungsteinzeit. Kartoffel, Tomate und Mais stammen aus Amerika.")
mc("Was regelte der Vertrag von Tordesillas 1494?", ["Spanien und Portugal teilten die neu entdeckten Gebiete unter sich auf.",
   "Die Reformation wurde beendet.", "Amerika wurde unabhängig.", "England erhielt Indien."], 0,
   "Eine Linie im Atlantik trennte die Gebiete. Deshalb spricht man in Brasilien bis heute Portugiesisch.")
mc("Was bedeutet „Europäisierung der Welt“?", ["Europäer verbreiteten ihre Herrschaft, Religion und Lebensweise auf andere Kontinente.",
   "Alle Menschen zogen nach Europa.", "Europa wurde ein einziger Staat.", "Europa wurde von Amerika erobert."], 0,
   "Für die Europäer brachte das Reichtum, für viele Völker Unterdrückung, Ausbeutung und Tod.")
short("Wie hieß der Augsburger Kaufmann, der als reichster Mann seiner Zeit galt und Kaiser Karl V. die Wahl finanzierte?",
      ["Jakob Fugger", "Fugger", "Jakob Fugger der Reiche"],
      "Jakob Fugger lieh Fürsten riesige Summen. Dafür bekam er Rechte an Bergwerken, z. B. an Silber- und Kupferminen.")
mc("Was ist die Fuggerei in Augsburg?", ["die älteste noch bestehende Sozialsiedlung der Welt", "ein Bergwerk", "eine Burg", "eine Universität"], 0,
   "Jakob Fugger gründete sie 1521 für bedürftige Augsburger. Die Jahresmiete ist bis heute sehr gering.")
match("Ordne die Begriffe des Frühkapitalismus zu.",
      [["Monopol", "ein Händler beherrscht allein den Markt für eine Ware"], ["Verlagssystem", "Kaufmann liefert Rohstoffe, Heimarbeiter fertigen, Kaufmann verkauft"],
       ["Kapital", "Geld oder Besitz, das man einsetzt, um Gewinn zu erzielen"], ["Bank", "verleiht Geld gegen Zinsen und wickelt Zahlungen ab"]],
      "Im Frühkapitalismus ging es zunehmend darum, mit eingesetztem Geld Gewinn zu machen.")
tf("Im Verlagssystem arbeiteten die Handwerker meist zu Hause und bekamen Rohstoffe und Lohn vom Kaufmann.", True,
   "Richtig. Der Kaufmann (Verleger) „legte vor“, die Heimarbeiter waren von ihm abhängig.")
mc("Woher stammt der Begriff „Neuzeit“ als Epochenbezeichnung?", ["Gelehrte sahen ihre eigene Zeit als neu gegenüber dem „finsteren“ Mittelalter.",
   "Kolumbus nannte so sein Schiff.", "So hieß eine Zeitung im Jahr 1500.", "Der Papst legte den Begriff fest."], 0,
   "Epochenbegriffe werden im Nachhinein vergeben. Die Grenze um 1500 ist eine Vereinbarung, kein festes Datum.")
mc("Welches Ereignis wird NICHT als möglicher Beginn der Neuzeit genannt?", ["die Krönung Karls des Großen",
   "die Entdeckung Amerikas 1492", "die Erfindung des Buchdrucks", "der Beginn der Reformation 1517"], 0,
   "Karls Krönung im Jahr 800 gehört ins frühe Mittelalter. Die anderen Ereignisse liegen um 1500.")
order("Bringe die Ereignisse um 1500 in die richtige Reihenfolge.",
      ["Gutenberg druckt mit beweglichen Lettern", "Konstantinopel wird erobert", "Kolumbus erreicht Amerika", "Gründung der Fuggerei"],
      "um 1450 – 1453 – 1492 – 1521.")
cloze("Nach Kopernikus steht die ___ im Mittelpunkt. Dieses Weltbild heißt ___.",
      [["Sonne"], ["heliozentrisch", "heliozentrisches Weltbild", "heliozentrische"]],
      "Vorher hatte man die Erde im Mittelpunkt gesehen (geozentrisches Weltbild).")
tf("Der Begriff „Indianer“ geht auf einen Irrtum von Kolumbus zurück.", True,
   "Richtig. Er glaubte, Indien erreicht zu haben. Heute sagt man oft „indigene Völker“ oder nennt die einzelnen Völker beim Namen.")
mc("Welche Haltung zeigt sich typisch in Kunst und Denken der Renaissance?", ["Neugier, Forschen und Vertrauen auf die Fähigkeiten des Menschen",
   "Ablehnung jeder Neuerung", "Verbot aller antiken Texte", "Kunst nur ohne Menschen"], 0,
   "Künstler untersuchten Anatomie und Perspektive. Gelehrte prüften Wissen selbst, statt es nur zu übernehmen.")
free("Erkläre, warum die Entdeckungsfahrten für die Europäer und für die Menschen in Amerika ganz unterschiedliche Folgen hatten.",
     "Für die Europäer brachten sie Reichtum durch Gold, Silber und neue Waren, neues Wissen und Macht. Für die Menschen in Amerika "
     "bedeuteten sie Eroberung, Krankheiten, Zwangsarbeit und den Tod von sehr vielen Menschen. Ihre Kulturen wurden zerstört.",
     ["Folgen für Europäer (z. B. Reichtum, Handel, Macht)", "Folgen für die Menschen in Amerika (z. B. Krankheiten, Gewalt, Tod)"])
short("Wie hieß das größte Schiff, mit dem Kolumbus 1492 nach Westen segelte?", ["Santa María", "Santa Maria"],
      "Dazu kamen die kleineren Karavellen Niña und Pinta.")
mc("Mit welchem Gerät beobachtete Galileo Galilei die Monde des Jupiter?", ["mit einem Fernrohr", "mit einem Mikroskop", "mit einem Kompass",
   "mit einer Sonnenuhr"], 0, "Galilei baute ein Fernrohr nach und richtete es als einer der Ersten auf den Himmel.")
tf("Michelangelo schuf die berühmte Marmorfigur des David in Florenz.", True,
   "Richtig. Der David (fertig 1504) zeigt einen Menschen mit genau beobachtetem Körperbau – typisch für die Renaissance.")

# ------------------------------------------------------------------ Reformation und Dreißigjähriger Krieg
topic("reformation")
mc("Was bedeutet das Wort „Reformation“?", ["Umgestaltung, Erneuerung", "Zerstörung", "Entdeckung", "Wiedergeburt"], 0,
   "Luther wollte die Kirche erneuern. Daraus entstand eine eigene, die evangelische Kirche.")
year("In welchem Jahr veröffentlichte Martin Luther seine 95 Thesen?", 1517,
     "Am 31. Oktober 1517 schickte Luther die Thesen an den Erzbischof von Mainz. Deshalb ist der 31. Oktober Reformationstag.")
mc("Wogegen richteten sich Luthers 95 Thesen vor allem?", ["gegen den Ablasshandel", "gegen den Kaiser", "gegen die Bauern",
   "gegen den Buchdruck"], 0, "Luther meinte: Vergebung der Sünden kann man nicht kaufen, sie ist ein Geschenk Gottes.")
mc("Was war ein Ablassbrief?", ["eine Urkunde, die gegen Geld den Erlass von Sündenstrafen versprach", "ein Brief an den Kaiser",
   "eine Steuerquittung", "eine Einladung zum Reichstag"], 0,
   "Mit dem Geld wurde unter anderem der Neubau des Petersdoms in Rom bezahlt.")
short("Wie hieß der Dominikanermönch, der für den Ablass warb?", ["Tetzel", "Johann Tetzel"],
      "Ihm wird der Spruch zugeschrieben: „Wenn das Geld im Kasten klingt, die Seele aus dem Fegefeuer springt.“")
match("Ordne die Orte aus Luthers Leben zu.",
      [["Eisleben", "Geburts- und Sterbeort"], ["Erfurt", "Studium und Eintritt ins Augustinerkloster"],
       ["Wittenberg", "Professor an der Universität, 95 Thesen"], ["Worms", "Reichstag vor Kaiser Karl V."], ["Wartburg", "Versteck und Bibelübersetzung"]],
      "Viele Lutherorte liegen in Thüringen und Sachsen-Anhalt.")
mc("In welcher Thüringer Stadt studierte Luther und trat ins Augustinerkloster ein?", ["Erfurt", "Weimar", "Gotha", "Jena"], 0,
   "Luther studierte ab 1501 an der Universität Erfurt. 1505 trat er dort ins Augustinerkloster ein.")
mc("Was soll Luther 1505 bei Stotternheim (nahe Erfurt) dazu gebracht haben, Mönch zu werden?",
   ["ein schweres Gewitter, in dem er Todesangst hatte", "ein Brief des Papstes", "der Tod des Kaisers", "ein Schiffbruch"], 0,
   "Er soll gelobt haben: „Hilf du, heilige Anna, ich will ein Mönch werden!“ – so erzählte er es später selbst.")
year("In welchem Jahr musste sich Luther auf dem Reichstag zu Worms vor Kaiser Karl V. verantworten?", 1521,
     "Luther weigerte sich zu widerrufen. Der Kaiser verhängte daraufhin die Reichsacht über ihn.")
mc("Was bedeutete die Reichsacht für Luther?", ["Er war vogelfrei: Jeder durfte ihn gefangen nehmen oder töten.",
   "Er wurde Bischof.", "Er bekam eine Belohnung.", "Er durfte nur noch in Worms wohnen."], 0,
   "Ein Geächteter stand außerhalb jedes Schutzes. Seine Schriften wurden verboten (Wormser Edikt).")
mc("Wer ließ Luther nach dem Reichstag zum Schein „entführen“ und auf der Wartburg verstecken?", ["Kurfürst Friedrich der Weise von Sachsen",
   "Kaiser Karl V.", "Papst Leo X.", "Johann Tetzel"], 0, "Friedrich der Weise war Luthers Landesherr und schützte ihn.")
short("Unter welchem Decknamen lebte Luther auf der Wartburg?", ["Junker Jörg", "Junker Georg"],
      "Luther ließ sich Haare und Bart wachsen und trat als Ritter auf, damit ihn niemand erkannte.")
mc("Was tat Luther auf der Wartburg?", ["Er übersetzte das Neue Testament ins Deutsche.", "Er schrieb die 95 Thesen.",
   "Er führte den Bauernkrieg an.", "Er baute die Burg um."], 0,
   "In nur etwa elf Wochen übersetzte er das Neue Testament aus dem Griechischen. Es erschien 1522 als „Septembertestament“.")
mc("Warum war Luthers Bibelübersetzung so wichtig?", ["Viele Menschen konnten die Bibel nun selbst in ihrer Sprache lesen oder vorlesen lassen.",
   "Sie war die erste Bibel überhaupt.", "Sie war nur für Priester gedacht.", "Sie war auf Latein."], 0,
   "Sie half auch, eine gemeinsame deutsche Schriftsprache zu verbreiten.")
cloze("Luther wohnte auf der ___ bei Eisenach und nannte sich dort Junker ___. Er übersetzte das Neue Testament aus dem ___ ins Deutsche.",
      [["Wartburg"], ["Jörg", "Georg"], ["Griechischen", "Griechisch"]],
      "Die Lutherstube auf der Wartburg kann man heute besichtigen.")
match("Ordne Luthers Grundsätze ihrer Bedeutung zu.",
      [["allein die Schrift", "nur die Bibel ist Maßstab des Glaubens"], ["allein durch Gnade", "Gott vergibt aus Liebe, nicht für Geld oder Leistungen"],
       ["allein durch den Glauben", "der Mensch wird durch seinen Glauben gerettet"]],
      "Auf Latein: sola scriptura, sola gratia, sola fide.")
tf("Luther wollte ursprünglich eine eigene neue Kirche gründen.", False,
   "Falsch. Luther wollte die bestehende Kirche erneuern. Erst als Papst und Kaiser ihn ablehnten, entstand eine eigene Kirche.")
short("Wie heißt die ehemalige Nonne, die Luther 1525 heiratete?", ["Katharina von Bora", "Katharina", "Katharina Luther"],
      "Mit der Heirat zeigte Luther, dass Pfarrer heiraten dürfen – anders als katholische Priester.")
short("Wie hieß Luthers wichtigster Mitarbeiter, ein Gelehrter, den man „Lehrer Deutschlands“ nannte?", ["Melanchthon", "Philipp Melanchthon"],
      "Melanchthon formulierte 1530 das Augsburger Bekenntnis und kümmerte sich um Schulen und Universitäten.")
year("In welchem Jahr endete der Bauernkrieg mit der Schlacht bei Frankenhausen in Thüringen?", 1525,
     "Bei Frankenhausen am Kyffhäuser wurden die Bauern vernichtend geschlagen. Das Panorama-Museum erinnert daran.")
short("Welcher Prediger führte die aufständischen Bauern in Thüringen an und wurde 1525 hingerichtet?", ["Thomas Müntzer", "Müntzer", "Münzer", "Thomas Münzer"],
      "Müntzer wirkte in Mühlhausen. Er wollte eine gerechte Ordnung mit Gewalt durchsetzen und wurde nach der Schlacht hingerichtet.")
mc("Wie hießen die Forderungen der Bauern, die 1525 in Memmingen aufgeschrieben wurden?", ["Zwölf Artikel", "95 Thesen",
   "Zehn Gebote", "Wormser Edikt"], 0,
   "Sie forderten u. a. die freie Wahl des Pfarrers, das Ende der Leibeigenschaft und gerechte Abgaben.")
mc("Wie stand Luther zum Bauernaufstand?", ["Er verurteilte den Aufstand scharf und stellte sich auf die Seite der Fürsten.",
   "Er führte die Bauern an.", "Er war neutral und schwieg.", "Er bezahlte die Waffen der Bauern."], 0,
   "Luther wollte keine Gewalt gegen die Obrigkeit. Viele Bauern fühlten sich von ihm verraten.")
mc("Woher kommt der Name „Protestanten“?", ["von der Protestation evangelischer Fürsten auf dem Reichstag zu Speyer 1529",
   "von einem Protest der Bauern", "von Luthers Nachnamen", "von einem Wort des Papstes"], 0,
   "Die evangelischen Stände protestierten gegen einen Beschluss, der die Reformation wieder einschränken sollte.")
year("In welchem Jahr wurde der Augsburger Religionsfrieden geschlossen?", 1555,
     "Der Augsburger Religionsfrieden erkannte die lutherische Konfession im Reich neben der katholischen an.")
mc("Was regelte der Augsburger Religionsfrieden („cuius regio, eius religio“)?", ["Der Landesherr bestimmt die Religion seiner Untertanen.",
   "Jeder Mensch darf seine Religion frei wählen.", "Alle müssen katholisch werden.", "Der Papst bestimmt den Kaiser."], 0,
   "Wer den anderen Glauben hatte, durfte auswandern. Echte Glaubensfreiheit für jeden Einzelnen gab es noch nicht.")
match("Ordne die Reformatoren ihrer Stadt zu.",
      [["Martin Luther", "Wittenberg"], ["Huldrych Zwingli", "Zürich"], ["Johannes Calvin", "Genf"]],
      "Die Reformation breitete sich in vielen Teilen Europas mit unterschiedlichen Richtungen aus.")
mc("Wie reagierte die katholische Kirche auf die Reformation?", ["Sie erneuerte sich auf dem Konzil von Trient und versuchte, Gebiete zurückzugewinnen (Gegenreformation).",
   "Sie löste sich auf.", "Sie übernahm alle Lehren Luthers.", "Sie verbot den Papst."], 0,
   "Das Konzil von Trient (1545–1563) schaffte Missstände ab und bekräftigte die katholische Lehre. Der Jesuitenorden half dabei.")
short("Wie heißt der katholische Orden, den Ignatius von Loyola gründete und der in der Gegenreformation wichtig war?", ["Jesuiten", "Jesuitenorden", "Gesellschaft Jesu"],
      "Die Jesuiten gründeten viele Schulen und Universitäten.")
multi("Welche Ursachen hatte die Reformation? (mehrere richtig)", ["Unzufriedenheit mit Missständen in der Kirche, z. B. dem Ablasshandel",
      "Der Buchdruck verbreitete Luthers Schriften schnell.", "Viele Fürsten wollten mehr Macht gegenüber Kaiser und Papst.",
      "Die Französische Revolution", "Die Erfindung der Dampfmaschine"], [0, 1, 2],
      "Glaube, Technik und Politik wirkten zusammen. Revolution und Dampfmaschine kamen erst viel später.")
order("Bringe die Ereignisse der Reformation in die richtige Reihenfolge.",
      ["Luther veröffentlicht die 95 Thesen", "Reichstag zu Worms", "Luther übersetzt auf der Wartburg das Neue Testament",
       "Schlacht bei Frankenhausen", "Augsburger Religionsfrieden"],
      "1517 – 1521 – 1521/22 – 1525 – 1555.")
tf("Luther starb in Eisleben, der Stadt, in der er auch geboren wurde.", True,
   "Richtig. Luther wurde 1483 in Eisleben geboren und starb dort 1546.")
year("In welchem Jahr begann der Dreißigjährige Krieg?", 1618,
     "Er begann 1618 mit dem Prager Fenstersturz und dauerte bis 1648.")
year("In welchem Jahr endete der Dreißigjährige Krieg mit dem Westfälischen Frieden?", 1648,
     "Verhandelt wurde in Münster und Osnabrück. Es war einer der ersten großen europäischen Friedenskongresse.")
mc("Welches Ereignis löste den Dreißigjährigen Krieg aus?", ["der Prager Fenstersturz", "der Thesenanschlag", "die Varusschlacht",
   "der Sturm auf die Bastille"], 0,
   "Protestantische Adlige warfen 1618 kaiserliche Beamte aus einem Fenster der Prager Burg. Die Männer überlebten.")
match("Ordne die Personen des Dreißigjährigen Krieges zu.",
      [["Albrecht von Wallenstein", "Feldherr des Kaisers"], ["Gustav II. Adolf", "König von Schweden"], ["Johann von Tilly", "Feldherr der Katholischen Liga"]],
      "Gustav II. Adolf fiel 1632 in der Schlacht bei Lützen. Wallenstein wurde 1634 ermordet.")
mc("Warum wurde der Dreißigjährige Krieg zu einem europäischen Krieg?", ["Andere Mächte wie Schweden und Frankreich griffen ein, um ihren Einfluss zu vergrößern.",
   "Alle Länder Europas waren katholisch.", "Amerika griff an.", "Es ging nur um Thüringen."], 0,
   "Das katholische Frankreich kämpfte sogar auf der Seite der Protestanten – es ging zunehmend um Macht, nicht nur um Glauben.")
multi("Welche Folgen hatte der Dreißigjährige Krieg für Deutschland? (mehrere richtig)", ["Viele Dörfer und Städte waren zerstört.",
      "Die Bevölkerung ging durch Gewalt, Hunger und Seuchen stark zurück.", "Die einzelnen Landesfürsten wurden mächtiger, der Kaiser schwächer.",
      "Deutschland wurde ein einheitlicher Nationalstaat.", "Es gab danach keine Kriege mehr in Europa."], [0, 1, 2],
      "Einige Gebiete verloren einen großen Teil ihrer Bewohner. Das Reich blieb in viele Einzelstaaten zersplittert.")
mc("Was bestimmte der Westfälische Frieden 1648 unter anderem?", ["Neben Katholiken und Lutheranern wurden auch Calvinisten (Reformierte) anerkannt.",
   "Alle Fürsten mussten katholisch werden.", "Der Kaiser bekam die alleinige Macht.", "Schweden musste alle Gebiete abgeben."], 0,
   "Außerdem schieden die Schweiz und die Niederlande endgültig aus dem Reich aus.")
tf("Im Westfälischen Frieden wurde die Unabhängigkeit der Schweiz und der Niederlande vom Reich anerkannt.", True,
   "Richtig. Beide Länder waren schon vorher weitgehend selbstständig. 1648 wurde das völkerrechtlich bestätigt.")
cloze("Der Dreißigjährige Krieg dauerte von ___ bis ___. Der Friedensschluss heißt ___ Frieden.",
      [["1618"], ["1648"], ["Westfälischer", "Westfälische", "Westfälischen"]],
      "30 Jahre Krieg – 1618 bis 1648.")
mc("Welche Thüringer Stadt erinnert mit einem großen Rundgemälde an den Bauernkrieg?", ["Bad Frankenhausen", "Weimar", "Suhl", "Altenburg"], 0,
   "Das Panorama-Museum in Bad Frankenhausen zeigt das riesige Gemälde von Werner Tübke.")
mc("Welche Rolle spielte der Buchdruck für die Reformation?", ["Flugblätter und Schriften Luthers verbreiteten sich in hoher Zahl im ganzen Reich.",
   "Er spielte keine Rolle, weil niemand lesen konnte.", "Der Papst ließ alle Druckereien schließen.", "Es gab ihn erst nach der Reformation."], 0,
   "Flugblätter mit Bildern erreichten auch Menschen, die nicht lesen konnten – sie wurden vorgelesen oder erklärt.")
tf("Die Wartburg ist heute UNESCO-Welterbe.", True, "Richtig. Seit 1999 – wegen ihrer Bedeutung für die deutsche Geschichte, auch durch Luther.")
mc("Welcher Feiertag erinnert an Luthers Thesen und ist in Thüringen gesetzlicher Feiertag?", ["Reformationstag am 31. Oktober",
   "Tag der Deutschen Einheit am 3. Oktober", "Allerheiligen am 1. November", "Pfingstmontag"], 0,
   "Der Reformationstag ist in Thüringen und anderen ostdeutschen Ländern Feiertag.")
free("Erkläre, warum Luthers Kritik am Ablass auch für die Fürsten interessant war.",
     "Mit dem Ablass floss viel Geld aus Deutschland nach Rom. Wenn Fürsten die Reformation einführten, blieb das Geld im Land, und "
     "sie konnten Kirchenbesitz übernehmen. Außerdem wurden sie unabhängiger von Papst und Kaiser.",
     ["Geldabfluss nach Rom oder Kirchenbesitz genannt", "mehr Macht oder Unabhängigkeit der Fürsten genannt"])
mc("Wo liegt Martin Luther begraben?", ["in der Schlosskirche zu Wittenberg", "auf der Wartburg", "im Erfurter Dom", "im Petersdom in Rom"], 0,
   "Luther wurde 1546 in der Schlosskirche zu Wittenberg beigesetzt, an deren Tür er der Überlieferung nach seine Thesen anschlug.",
   "Es ist die Stadt, in der er als Professor lehrte.")
short("Wie hieß der Kaiser, vor dem sich Luther 1521 in Worms verantworten musste?", ["Karl V.", "Karl der Fünfte", "Kaiser Karl V."],
      "Karl V. herrschte über ein riesiges Reich mit Spanien und seinen Kolonien. Er wollte die Einheit des Glaubens erhalten.",
      "Er war gleichzeitig König von Spanien.")
mc("Welcher schwedische König fiel 1632 in der Schlacht bei Lützen?", ["Gustav II. Adolf", "Karl XII.", "Friedrich der Große", "Christian IV."], 0,
   "Gustav II. Adolf griff 1630 auf der Seite der Protestanten in den Krieg ein. Lützen liegt bei Leipzig.",
   "Sein Vorname ist ein Doppelname.")
order("Bringe die Ereignisse von 1555 bis 1648 in die richtige Reihenfolge.",
      ["Augsburger Religionsfrieden", "Prager Fenstersturz", "Tod Gustav II. Adolfs bei Lützen", "Westfälischer Frieden"],
      "1555 – 1618 – 1632 – 1648.", "Der Religionsfrieden liegt vor dem Krieg.")

# ------------------------------------------------------------------ Absolutismus in Frankreich und Thüringen
topic("absolutismus")
mc("Woher kommt der Begriff „Absolutismus“?", ["vom lateinischen „legibus absolutus“: von den Gesetzen losgelöst",
   "vom französischen Wort für Sonne", "vom Namen eines Königs", "vom lateinischen Wort für Krieg"], 0,
   "Der absolute Herrscher stand über den Gesetzen. Er musste niemanden um Zustimmung fragen.", "Denke an „absolut“ = losgelöst.")
mc("Welcher französische König gilt als Musterbeispiel eines absolutistischen Herrschers?", ["Ludwig XIV.", "Ludwig XVI.", "Napoleon I.", "Karl der Große"], 0,
   "Ludwig XIV. regierte von 1643 bis 1715. Ab 1661 regierte er selbst, ohne ersten Minister.", "Man nannte ihn den Sonnenkönig.")
short("Welchen Beinamen hatte Ludwig XIV.?", ["Sonnenkönig", "der Sonnenkönig", "Roi Soleil"],
      "Ludwig wählte die Sonne als Zeichen: Wie die Sonne im Mittelpunkt steht, sollte sich alles um den König drehen.",
      "Er wählte ein Himmelsgestirn als Symbol.")
mc("Welcher Satz wird Ludwig XIV. zugeschrieben, auch wenn er ihn wohl nie so gesagt hat?", ["„Der Staat bin ich.“",
   "„Ich bin der erste Diener meines Staates.“", "„Freiheit, Gleichheit, Brüderlichkeit.“", "„Ich kam, sah und siegte.“"], 0,
   "„L’État, c’est moi“ fasst das Selbstverständnis absoluter Herrscher gut zusammen. Den „ersten Diener des Staates“ nannte sich Friedrich II. von Preußen.")
mc("Was bedeutet „Gottesgnadentum“?", ["Der König glaubt, seine Macht direkt von Gott erhalten zu haben, und ist nur Gott verantwortlich.",
   "Der König wird vom Volk gewählt.", "Der Papst setzt jeden König ab.", "Der König muss jedes Jahr in die Kirche gehen."], 0,
   "Wer sich gegen den König stellte, stellte sich damit auch gegen Gott – so jedenfalls die Begründung.")
short("In welchem Schloss vor den Toren von Paris ließ Ludwig XIV. seinen prachtvollen Hof einrichten?", ["Versailles", "Schloss Versailles"],
      "Ab 1682 war Versailles der Sitz von König und Regierung. Tausende Adlige lebten dort.", "Der Name beginnt mit V.")
mc("Warum holte Ludwig XIV. viele Adlige an seinen Hof nach Versailles?", ["So konnte er sie kontrollieren und sie wurden von seiner Gunst abhängig.",
   "Sie sollten dort als Gärtner arbeiten.", "Der Adel hatte keine eigenen Häuser mehr.", "Sie mussten dort zur Schule gehen."], 0,
   "Statt in ihren Provinzen Macht aufzubauen, kämpften die Adligen in Versailles um die Aufmerksamkeit des Königs.")
mc("Was war das „Lever“ in Versailles?", ["die feierliche Zeremonie beim Aufstehen des Königs", "ein Festessen am Abend",
   "eine Jagd im Schlosspark", "ein Gottesdienst in der Kapelle"], 0,
   "Adlige durften dabei helfen, dem König das Hemd zu reichen. Das galt als große Ehre.", "Das französische „lever“ heißt aufstehen.")
short("Wie heißt der berühmte Saal im Schloss Versailles, dessen Wand mit vielen Spiegeln verkleidet ist?", ["Spiegelsaal", "Spiegelgalerie", "Galerie des Glaces"],
      "Im Spiegelsaal wurde 1871 übrigens das Deutsche Kaiserreich ausgerufen.")
match("Ordne die Stützen der absolutistischen Herrschaft zu.",
      [["stehendes Heer", "Soldaten, die auch im Frieden ständig unter Waffen stehen"], ["Beamte", "bezahlte Fachleute, die im Auftrag des Königs verwalten"],
       ["Merkantilismus", "Wirtschaftspolitik, die dem Staat viel Geld bringen soll"], ["Staatskirche", "Kirche, die die Macht des Königs als gottgewollt verkündet"],
       ["Hofstaat", "prunkvolles Leben des Adels um den König"]],
      "Heer, Verwaltung, Wirtschaft, Kirche und Hof sicherten die Macht des Königs.")
mc("Was ist ein „stehendes Heer“?", ["ein Heer, das auch in Friedenszeiten dauerhaft besteht", "ein Heer, das nur stehend kämpft",
   "ein Heer aus Bauern, das nur im Krieg gerufen wird", "die Wachen vor dem Schloss"], 0,
   "Früher warb man Söldner meist nur für einen Krieg an. Ein stehendes Heer war teuer, aber immer einsatzbereit.")
short("Wie heißt die Wirtschaftspolitik des Absolutismus, bei der möglichst viel ausgeführt und wenig eingeführt werden sollte?", ["Merkantilismus"],
      "Das Wort kommt vom lateinischen „mercator“ (Kaufmann). Ziel war ein voller Staatsschatz.", "Das Wort beginnt mit M.")
short("Wie hieß der Finanzminister Ludwigs XIV., nach dem der Merkantilismus in Frankreich auch benannt wird?", ["Colbert", "Jean-Baptiste Colbert", "Jean Baptiste Colbert"],
      "Man spricht in Frankreich auch vom „Colbertismus“.")
multi("Welche Maßnahmen gehörten zum Merkantilismus? (mehrere richtig)", ["hohe Zölle auf eingeführte Fertigwaren",
      "Gründung von Manufakturen", "Bau von Straßen und Kanälen", "Abschaffung aller Steuern", "freier Handel ohne Zölle"], [0, 1, 2],
      "Fertigwaren sollten im eigenen Land hergestellt und teuer ins Ausland verkauft werden. Billige Rohstoffe holte man herein.")
mc("Was ist eine Manufaktur?", ["ein Großbetrieb, in dem viele Arbeiter mit Arbeitsteilung von Hand Waren herstellen",
   "eine Fabrik mit Dampfmaschinen", "ein Bauernhof", "ein Kloster"], 0,
   "„Manus“ heißt Hand. In Manufakturen arbeiteten viele Menschen, jeder machte nur einen Arbeitsschritt.", "Denke an das lateinische Wort für Hand.")
tf("In einer Manufaktur wurde bereits mit Dampfmaschinen produziert.", False,
   "Falsch. In Manufakturen wurde von Hand gearbeitet, aber arbeitsteilig. Dampfmaschinen kamen erst mit der Industrialisierung.")
mc("Warum war Arbeitsteilung in der Manufaktur ein Vorteil?", ["Jeder Arbeiter wurde in seinem Schritt schnell und geübt, so entstanden mehr Waren.",
   "Die Arbeiter konnten früher nach Hause gehen.", "Man brauchte keine Rohstoffe mehr.", "Die Waren wurden dadurch teurer."], 0,
   "So konnten große Mengen gleicher Waren, z. B. Spiegel, Teppiche oder Porzellan, hergestellt werden.")
tf("Der Merkantilismus sollte vor allem dem Staat und dem König Geld bringen.", True,
   "Richtig. Mit dem Geld bezahlte der König Heer, Beamte und Hof.")
mc("Welche Abgaben trugen im Frankreich Ludwigs XIV. vor allem?", ["Bauern und Bürger des Dritten Standes", "die Bischöfe", "der hohe Adel",
   "der König selbst"], 0, "Adel und Geistlichkeit waren von den meisten Steuern befreit. Die Last lag auf dem Dritten Stand.")
year("In welchem Jahr starb Ludwig XIV.?", 1715,
     "Ludwig XIV. starb 1715 nach 72 Jahren auf dem Thron. Er hinterließ einen hoch verschuldeten Staat.")
mc("Welche Folge hatte die teure Politik Ludwigs XIV. (Kriege, Versailles)?", ["Frankreich war am Ende seiner Herrschaft hoch verschuldet.",
   "Frankreich wurde der reichste Staat ohne Schulden.", "Die Steuern wurden abgeschafft.", "Der Adel musste alle Kriege bezahlen."], 0,
   "Die Schulden belasteten auch seine Nachfolger – eine der Ursachen der Französischen Revolution.")
year("In welchem Jahr hob Ludwig XIV. das Edikt von Nantes auf, das den Hugenotten Glaubensfreiheit gesichert hatte?", 1685,
     "Mit dem Edikt von Fontainebleau 1685 wurde der protestantische Glaube in Frankreich verboten.")
short("Wie nannte man die französischen Protestanten?", ["Hugenotten", "Hugenotte"],
      "Die Hugenotten waren Calvinisten. Viele flohen nach 1685 ins Ausland.", "Der Name beginnt mit H.")
mc("Welcher deutsche Staat nahm nach 1685 viele Hugenotten auf?", ["Brandenburg-Preußen", "Bayern", "Österreich", "Spanien"], 0,
   "Mit dem Edikt von Potsdam lud der Große Kurfürst die Hugenotten ein. Sie brachten Handwerk und Wissen mit.")
tf("Nach der Vertreibung der Hugenotten verlor Frankreich viele geschickte Handwerker und Kaufleute.", True,
   "Richtig. Das schadete der französischen Wirtschaft, andere Länder profitierten.")
mc("Welcher Baustil prägte die Schlösser des Absolutismus?", ["Barock", "Romanik", "Gotik", "Bauhaus"], 0,
   "Barock ist prunkvoll, mit viel Gold, Schwung, Stuck und großen Gärten. Bauhaus entstand erst 1919 in Weimar.", "Er folgte auf die Renaissance.")
mc("Wie sieht ein typischer Barockgarten aus?", ["streng geometrisch, mit geschnittenen Hecken, Achsen und Wasserspielen",
   "wild und naturbelassen", "nur aus Gemüsebeeten", "ganz ohne Wege"], 0,
   "Selbst die Natur sollte zeigen: Der Herrscher bringt Ordnung in alles.")
mc("Was sollte ein Herrscherporträt wie das bekannte Bild Ludwigs XIV. im Krönungsmantel zeigen?", ["Macht, Reichtum und Würde des Königs",
   "wie der König wirklich im Alltag aussah", "dass der König arm war", "dass der König Bauer war"], 0,
   "Hermelinmantel, Lilien, Zepter und Krone sind Herrschaftszeichen. Das Bild ist eine Inszenierung, kein Schnappschuss.")
match("Ordne die Herrschaftszeichen auf Herrscherporträts zu.",
      [["Krone", "Zeichen der Königswürde"], ["Zepter", "Stab als Zeichen der Herrschaft"], ["Hermelinmantel", "Pelz, der nur Herrschern zustand"],
       ["Lilie", "Wappenblume der französischen Könige"]],
      "Wer ein Herrscherbild „liest“, achtet auf Haltung, Kleidung und solche Symbole.")
tf("Das Thüringer Gebiet war im 17. und 18. Jahrhundert in viele kleine Fürstentümer aufgeteilt.", True,
   "Richtig. Man spricht von Kleinstaaterei. Fast jeder Fürst baute sich eine eigene Residenz.")
mc("Warum gibt es in Thüringen so viele Schlösser auf engem Raum?", ["Viele kleine Fürstentümer hatten jeweils eine eigene Residenz.",
   "Ludwig XIV. ließ sie alle bauen.", "Sie waren Burgen gegen die Römer.", "Es waren Fabriken."], 0,
   "Gotha, Weimar, Rudolstadt, Meiningen, Altenburg, Sondershausen und viele andere Orte waren Residenzstädte.")
short("Wie heißt das große Barockschloss in Gotha, das Herzog Ernst der Fromme ab 1643 bauen ließ?", ["Friedenstein", "Schloss Friedenstein"],
      "Der Name erinnert an den Wunsch nach Frieden mitten im Dreißigjährigen Krieg.", "Der Name enthält das Wort „Frieden“.")
mc("In welcher Stadt liegt die Heidecksburg, Residenz der Fürsten von Schwarzburg-Rudolstadt?", ["Rudolstadt", "Erfurt", "Gera", "Eisenach"], 0,
   "Die Heidecksburg hat prächtige Säle im Stil des Rokoko.")
mc("Welches Schloss bei Weimar ließ sich Herzog Ernst August als Lustschloss nach französischem Vorbild bauen?", ["Schloss Belvedere",
   "Schloss Versailles", "Wartburg", "Schloss Sanssouci"], 0,
   "„Belvedere“ heißt „schöne Aussicht“. Viele Fürsten ahmten Versailles im Kleinen nach.")
mc("Was bedeutet „Rezeption des französischen Vorbilds“ bei deutschen Fürsten?", ["Sie ahmten Hofleben, Mode, Sprache und Schlossbau Frankreichs nach.",
   "Sie bekämpften alles Französische.", "Sie zogen alle nach Paris.", "Sie wurden von Frankreich regiert."], 0,
   "An vielen Höfen sprach man Französisch, man trug französische Mode und baute Gärten wie in Versailles.")
tf("An vielen deutschen Fürstenhöfen sprach man im 18. Jahrhundert Französisch.", True,
   "Richtig. Französisch war die Sprache des Adels und der Diplomatie in Europa.")
mc("Was machte die kleinen Thüringer Residenzen oft besonders?", ["Sie förderten Kunst, Theater, Musik und Bildung.",
   "Sie hatten die größten Armeen Europas.", "Sie besaßen Kolonien in Amerika.", "Sie hatten keine Schlösser."], 0,
   "Viele Theater, Orchester, Bibliotheken und Museen in Thüringen gehen auf diese Höfe zurück.")
short("Welcher Herzog führte im Herzogtum Sachsen-Gotha schon 1642 eine Schulpflicht für Kinder ein? (Beiname)", ["Ernst der Fromme", "der Fromme", "Ernst I."],
      "Ernst I. von Sachsen-Gotha wollte nach den Zerstörungen des Krieges das Land durch Bildung und gute Verwaltung wieder aufbauen.")
mc("Welcher Kurfürst von Sachsen ahmte Ludwig XIV. mit prunkvollen Bauten in Dresden nach?", ["August der Starke", "Friedrich der Weise",
   "Otto der Große", "Heinrich der Löwe"], 0, "Unter August dem Starken entstand der Dresdner Zwinger. In Meißen wurde 1710 die erste europäische Porzellanmanufaktur gegründet.")
mc("Wer regierte Frankreich, als Ludwig XIV. 1643 mit vier Jahren König wurde?", ["seine Mutter Anna mit Kardinal Mazarin", "Napoleon",
   "Ludwig XVI.", "der Kaiser in Wien"], 0, "Erst nach Mazarins Tod 1661 übernahm Ludwig selbst die Regierung.")
order("Bringe die Ereignisse aus dem Leben Ludwigs XIV. in die richtige Reihenfolge.",
      ["Ludwig wird als Kind König", "Ludwig regiert nach Mazarins Tod selbst", "Hof und Regierung ziehen nach Versailles",
       "Aufhebung des Edikts von Nantes", "Tod Ludwigs XIV."],
      "1643 – 1661 – 1682 – 1685 – 1715.", "Er starb im 18. Jahrhundert.")
order("Ordne die Stände Frankreichs nach ihrem Rang, beginnend mit dem höchsten.", ["Geistlichkeit (Klerus)", "Adel", "Dritter Stand"],
      "Der erste Stand war der Klerus, der zweite der Adel. Alle anderen – Bauern, Handwerker, Bürger – bildeten den Dritten Stand.")
cloze("Der absolutistische Herrscher stützte sich auf ein stehendes ___, auf bezahlte ___ und auf die Einnahmen aus dem ___.",
      [["Heer", "Militär"], ["Beamte", "Beamten"], ["Merkantilismus", "Handel"]],
      "Alles diente dem Ziel, die Macht des Königs zu sichern.")
cloze("Ludwig XIV. nannte man ___. Sein prächtiges Schloss stand in ___.", [["Sonnenkönig", "den Sonnenkönig"], ["Versailles"]],
      "Versailles wurde zum Vorbild für Schlösser in ganz Europa.")
cloze("Der Herrscher sah seine Macht als von Gott gegeben an. Das nennt man ___.", [["Gottesgnadentum"]],
      "Bis heute steht auf manchen alten Münzen „Dei gratia“ – von Gottes Gnaden.")
match("Ordne die Begriffe aus der Welt der Fürstenhöfe zu.",
      [["Residenz", "Wohn- und Regierungssitz eines Fürsten"], ["Hofzeremoniell", "genaue Regeln für das Verhalten am Hof"],
       ["Mätresse", "Geliebte eines Fürsten mit oft großem Einfluss"], ["Untertan", "Mensch, der dem Herrscher untergeordnet ist"]],
      "Die Begriffe beschreiben die Welt der Höfe im Zeitalter des Absolutismus.")
tf("Im Absolutismus konnten die Untertanen über die Steuern mitbestimmen.", False,
   "Falsch. In Frankreich wurden die Generalstände zwischen 1614 und 1789 gar nicht einberufen. Der König entschied allein.")
mc("Wer zog die Steuern ein und setzte die Befehle des Königs in Frankreichs Provinzen durch?", ["Intendanten, vom König eingesetzte Beamte",
   "gewählte Bürgermeister", "die Bischöfe", "Zünfte"], 0, "Die Intendanten waren vom König abhängig und konnten jederzeit abgesetzt werden.")
mc("Welche Waren stellten französische Manufakturen zum Beispiel her?", ["Wandteppiche, Spiegel und Porzellan", "Autos und Fahrräder",
   "Computer", "Dampflokomotiven"], 0, "Die Gobelin-Manufaktur in Paris war berühmt für Wandteppiche.")
free("Erkläre, wie Ludwig XIV. den Adel an sich band und warum das seine Macht stärkte.",
     "Ludwig holte den Adel an seinen Hof nach Versailles. Dort lebten die Adligen in seiner Nähe, kämpften um seine Gunst und Ämter "
     "und konnten in ihren Provinzen keine eigene Macht mehr aufbauen. So konnten sie den König nicht mehr gefährden.",
     ["Hof von Versailles bzw. Hofleben genannt", "Kontrolle oder Abhängigkeit des Adels erklärt"])

# ------------------------------------------------------------------ Aufklärung und Reformabsolutismus
topic("aufklaerung")
mc("Was wollten die Aufklärer vor allem?", ["Die Menschen sollten selbst mit ihrem Verstand denken, statt blind Autoritäten zu folgen.",
   "Alle Bücher sollten verboten werden.", "Der König sollte noch mehr Macht bekommen.", "Man sollte zurück ins Mittelalter."], 0,
   "Vernunft, Freiheit und Toleranz waren die Leitgedanken der Aufklärung im 18. Jahrhundert.", "Denke an das Bild „Licht ins Dunkel bringen“.")
short("Welcher Philosoph aus Königsberg schrieb 1784: „Aufklärung ist der Ausgang des Menschen aus seiner selbstverschuldeten Unmündigkeit.“?",
      ["Kant", "Immanuel Kant"], "Kant forderte: „Habe Mut, dich deines eigenen Verstandes zu bedienen!“", "Vorname: Immanuel.")
short("Wie lautet Kants lateinischer Wahlspruch der Aufklärung? „Sapere …!“", ["aude", "sapere aude"],
      "„Sapere aude“ heißt: Wage es, weise zu sein – also: Habe Mut, dich deines eigenen Verstandes zu bedienen.")
mc("Was meint Kant mit „Unmündigkeit“?", ["das Unvermögen, sich seines Verstandes ohne Anleitung eines anderen zu bedienen",
   "dass man noch nicht sprechen kann", "dass man keinen Mund hat", "dass man arm ist"], 0,
   "„Selbstverschuldet“ ist sie, wenn es nicht am Verstand fehlt, sondern am Mut, ihn zu benutzen. (Kant, 1784)")
mc("Welche Lehre stammt von Montesquieu?", ["die Gewaltenteilung", "das heliozentrische Weltbild", "der Merkantilismus", "das Gottesgnadentum"], 0,
   "In „Vom Geist der Gesetze“ (1748) forderte Montesquieu, die Staatsgewalt auf drei Bereiche zu verteilen.")
match("Ordne die drei Staatsgewalten ihrer Aufgabe zu.",
      [["Legislative", "beschließt Gesetze"], ["Exekutive", "führt Gesetze aus, regiert"], ["Judikative", "spricht Recht"]],
      "Wenn die Gewalten getrennt sind und sich kontrollieren, kann niemand seine Macht missbrauchen.", "Lateinisch „lex“ = Gesetz, „ius“ = Recht.")
mc("Warum forderte Montesquieu die Gewaltenteilung?", ["Damit keine Person oder Gruppe alle Macht hat und sie missbrauchen kann.",
   "Damit der König mehr Macht bekommt.", "Damit es mehr Beamte gibt.", "Damit die Kirche den Staat regiert."], 0,
   "Im Absolutismus lagen alle drei Gewalten beim König. Genau das kritisierten die Aufklärer.")
match("Ordne die Aufklärer ihren Ideen zu.",
      [["Montesquieu", "Gewaltenteilung"], ["Rousseau", "Volkssouveränität: Alle Macht geht vom Volk aus"],
       ["Locke", "natürliche Rechte auf Leben, Freiheit und Eigentum"], ["Voltaire", "Toleranz und Kritik an Kirche und Willkür"],
       ["Kant", "Mut zum eigenen Denken"]],
      "Ihre Ideen beeinflussten die Amerikanische und die Französische Revolution und unsere heutigen Verfassungen.")
mc("Was bedeutet „Volkssouveränität“?", ["Die Staatsgewalt geht vom Volk aus.", "Der König gehört dem Volk.",
   "Das Volk muss dem König gehorchen.", "Nur Adlige dürfen wählen."], 0,
   "Rousseau begründete das im „Gesellschaftsvertrag“ (1762). Im Grundgesetz steht heute: „Alle Staatsgewalt geht vom Volke aus.“")
mc("Was ist mit „Naturrechten“ oder „Menschenrechten“ gemeint?", ["Rechte, die jeder Mensch von Geburt an hat und die ihm niemand nehmen darf",
   "Rechte, die nur Adlige besitzen", "Gesetze über Tiere und Pflanzen", "Rechte, die der König jedes Jahr neu verteilt"], 0,
   "Nach John Locke gehören Leben, Freiheit und Eigentum dazu. Der Staat soll diese Rechte schützen.")
tf("Die Aufklärer meinten, alle Menschen seien von Natur aus frei und gleich.", True,
   "Richtig. Daraus folgte Kritik an der Ständegesellschaft, in der Geburt über Rechte entschied.")
mc("Was ist die „Encyclopédie“ von Diderot und d’Alembert?", ["ein großes Lexikon, das das Wissen der Zeit für viele zugänglich machen sollte",
   "eine Bibelübersetzung", "ein Gesetzbuch des Königs", "eine Zeitung über den Hof"], 0,
   "Das Wissen sollte nicht nur Gelehrten gehören. Die Kirche und der König versuchten zeitweise, das Werk zu verbieten.")
tf("Die Aufklärer forderten Toleranz, also das Dulden anderer Meinungen und Religionen.", True,
   "Richtig. Ein bekanntes Beispiel ist Lessings „Nathan der Weise“ mit der Ringparabel.")
short("Welcher Dichter schrieb das Drama „Nathan der Weise“, in dem es um religiöse Toleranz geht?", ["Lessing", "Gotthold Ephraim Lessing"],
      "In der Ringparabel geht es darum, dass Judentum, Christentum und Islam sich in guten Taten beweisen sollen.", "Vorname: Gotthold Ephraim.")
mc("Welcher jüdische Philosoph war mit Lessing befreundet und gilt als ein Vorbild für die Figur des Nathan?", ["Moses Mendelssohn",
   "Immanuel Kant", "Voltaire", "Martin Luther"], 0, "Moses Mendelssohn setzte sich für Bildung und Gleichberechtigung der Juden ein.")
mc("Was versteht man unter „aufgeklärtem Absolutismus“ (Reformabsolutismus)?", ["Ein Herrscher regiert allein, führt aber Reformen im Sinne der Aufklärung durch.",
   "Das Volk wählt den König.", "Der Herrscher lehnt alle Ideen der Aufklärung ab.", "Mehrere Könige regieren gemeinsam."], 0,
   "Die Macht blieb beim Herrscher – aber er sollte zum Wohl des Staates und der Untertanen handeln.")
short("Welcher preußische König nannte sich „erster Diener des Staates“?", ["Friedrich II.", "Friedrich der Große", "Friedrich II", "Friedrich der Zweite"],
      "Friedrich II. regierte von 1740 bis 1786. Man nennt ihn auch Friedrich den Großen oder den „Alten Fritz“.")
year("In welchem Jahr wurde Friedrich II. König von Preußen?", 1740,
     "Friedrich II. kam 1740 auf den Thron und regierte 46 Jahre lang bis 1786.")
multi("Welche Reformen führte Friedrich II. in Preußen ein? (mehrere richtig)", ["Er schränkte die Folter weitgehend ein.",
      "Er förderte den Anbau der Kartoffel.", "Er gewährte weitgehende religiöse Toleranz.", "Er führte das Wahlrecht für alle ein.",
      "Er schaffte den Adel ab."], [0, 1, 2],
      "Wahlrecht und Abschaffung des Adels gab es nicht – Friedrich blieb ein absoluter Herrscher.")
mc("Was meinte Friedrich II. mit dem Satz, in seinem Staat solle „jeder nach seiner Façon selig werden“?", ["Jeder darf seine Religion selbst wählen.",
   "Jeder muss lutherisch werden.", "Jeder muss Soldat werden.", "Jeder darf seine Kleidung frei wählen, aber nicht seine Religion."], 0,
   "Das war religiöse Toleranz. In Preußen fanden z. B. Hugenotten und andere Glaubensflüchtlinge Aufnahme.")
short("Wie heißt das Schloss Friedrichs II. in Potsdam, dessen Name „ohne Sorge“ bedeutet?", ["Sanssouci", "Schloss Sanssouci"],
      "Dort empfing Friedrich auch den französischen Aufklärer Voltaire.", "Der Name ist französisch.")
tf("Friedrich II. führte trotz aufgeklärter Ideen mehrere Kriege, um Preußen zu vergrößern.", True,
   "Richtig. Er eroberte Schlesien von Österreich und behauptete es im Siebenjährigen Krieg (1756–1763).")
mc("Um welches Gebiet stritten Preußen und Österreich in den Schlesischen Kriegen?", ["Schlesien", "Thüringen", "Bayern", "Sachsen"], 0,
   "Schlesien war reich an Bodenschätzen und Menschen. Maria Theresia wollte es zurückgewinnen, doch Preußen behielt es.")
mc("Welche Herrscherin regierte zur gleichen Zeit wie Friedrich II. in Österreich?", ["Maria Theresia", "Katharina die Große",
   "Elisabeth von Thüringen", "Königin Luise"], 0, "Maria Theresia regierte von 1740 bis 1780 und führte selbst Reformen in Schule und Verwaltung durch.")
mc("Welcher österreichische Kaiser, Sohn Maria Theresias, erließ 1781 ein Toleranzpatent?", ["Joseph II.", "Franz Joseph", "Karl V.", "Leopold I."], 0,
   "Joseph II. ging mit Reformen besonders weit. Das Toleranzpatent gewährte Protestanten und Orthodoxen mehr Rechte.")
mc("Welche Herrscherin galt in Russland als aufgeklärte Monarchin und stand mit Voltaire in Briefkontakt?", ["Katharina II.", "Maria Theresia",
   "Marie Antoinette", "Anna Amalia"], 0, "Katharina II. (die Große) regierte ab 1762. Die Lage der leibeigenen Bauern blieb trotzdem sehr hart.")
order("Bringe die Ereignisse des 18. Jahrhunderts in die richtige Reihenfolge.",
      ["Friedrich II. wird König von Preußen", "Montesquieu veröffentlicht „Vom Geist der Gesetze“", "Ende des Siebenjährigen Krieges",
       "Unabhängigkeitserklärung der USA", "Kant beantwortet die Frage „Was ist Aufklärung?“"],
      "1740 – 1748 – 1763 – 1776 – 1784.")
mc("Welches Dokument von 1776 berief sich auf Ideen der Aufklärung wie gleiche Rechte auf Leben, Freiheit und Glück?",
   ["die Unabhängigkeitserklärung der USA", "der Westfälische Frieden", "die Zwölf Artikel", "das Edikt von Nantes"], 0,
   "Die 13 Kolonien sagten sich von Großbritannien los. Ihre Erklärung wurde ein Vorbild für die Französische Revolution.")
year("In welchem Jahr wurde die Unabhängigkeitserklärung der Vereinigten Staaten verkündet?", 1776,
     "Am 4. Juli 1776 erklärten die 13 Kolonien ihre Unabhängigkeit. Der 4. Juli ist heute Nationalfeiertag der USA.")
tf("Die Ideen der Aufklärung galten damals tatsächlich schon für alle Menschen, auch für Frauen und Sklaven.", False,
   "Falsch. Frauen, Sklaven und Arme blieben oft ausgeschlossen. Die Forderung nach gleichen Rechten für alle wurde erst später erkämpft.")
mc("Welche Herzogin machte Weimar zu einem Zentrum von Kunst und Bildung, nach der heute eine berühmte Bibliothek benannt ist?",
   ["Anna Amalia", "Maria Theresia", "Elisabeth", "Katharina"], 0,
   "Herzogin Anna Amalia holte den Dichter Wieland als Erzieher an den Hof. Die Herzogin Anna Amalia Bibliothek ist heute weltberühmt.")
short("Welcher Dichter kam 1775 nach Weimar und wurde dort auch Minister von Herzog Carl August?", ["Goethe", "Johann Wolfgang von Goethe", "Johann Wolfgang Goethe"],
      "Goethe lebte über 50 Jahre in Weimar. Zusammen mit Schiller, Herder und Wieland prägte er die „Weimarer Klassik“.", "Er schrieb den „Faust“.")
match("Ordne die Dichter und Denker der Weimarer Zeit zu.",
      [["Goethe", "Dichter des „Faust“ und Minister in Weimar"], ["Schiller", "Dichter des „Wilhelm Tell“, Professor in Jena"],
       ["Herder", "Theologe und Sprachforscher, Generalsuperintendent in Weimar"], ["Wieland", "Prinzenerzieher am Weimarer Hof"]],
      "Weimar war um 1800 eine kleine Stadt, aber ein geistiges Zentrum Europas.")
mc("Welcher Thüringer Ort trägt wegen Goethe, Schiller und anderen heute den Titel UNESCO-Welterbe „Klassisches Weimar“?", ["Weimar", "Suhl", "Gera", "Nordhausen"], 0,
   "Zum Welterbe gehören z. B. Goethes Wohnhaus, Schillers Wohnhaus und die Anna-Amalia-Bibliothek.")
tf("An der Universität Jena lehrten um 1800 viele bedeutende Gelehrte, darunter Friedrich Schiller.", True,
   "Richtig. Schiller hielt 1789 in Jena seine berühmte Antrittsvorlesung als Professor für Geschichte.")
cloze("Montesquieu teilte die Staatsgewalt in die gesetzgebende ___, die ausführende ___ und die rechtsprechende ___.",
      [["Legislative", "Gesetzgebung"], ["Exekutive", "Regierung"], ["Judikative", "Rechtsprechung"]],
      "Diese Gewaltenteilung ist bis heute Grundlage demokratischer Staaten.")
cloze("Kant schrieb 1784: „Habe Mut, dich deines eigenen ___ zu bedienen!“", [["Verstandes", "Verstands"]],
      "Der Satz gilt als Wahlspruch der Aufklärung.")
cloze("Friedrich II. von Preußen nannte sich den ersten ___ des Staates. Sein Schloss in Potsdam heißt ___.",
      [["Diener"], ["Sanssouci"]], "Er wollte zeigen, dass auch der König für den Staat arbeitet.")
mc("Warum nennt man das 18. Jahrhundert auch das „Zeitalter der Vernunft“?", ["Viele Menschen wollten die Welt mit dem Verstand und durch Forschung erklären.",
   "In dieser Zeit gab es keine Kriege.", "Alle Menschen konnten lesen.", "Damals wurde die Schule erfunden."], 0,
   "Naturwissenschaften, Philosophie und Bildung erlebten einen großen Aufschwung.")
mc("Wo trafen sich im 18. Jahrhundert gebildete Bürger, um über neue Ideen zu sprechen und Zeitungen zu lesen?", ["in Kaffeehäusern, Salons und Lesegesellschaften",
   "nur in Kirchen", "nur auf Burgen", "in Fabriken"], 0, "So entstand eine bürgerliche Öffentlichkeit, in der über Politik und Gesellschaft diskutiert wurde.")
mc("Welcher Satz passt NICHT zu den Ideen der Aufklärung?", ["„Der Untertan soll nicht fragen, sondern gehorchen.“",
   "„Alle Menschen sind von Natur aus gleich.“", "„Andere Religionen sollen geduldet werden.“", "„Die Macht im Staat muss geteilt werden.“"], 0,
   "Blinder Gehorsam widerspricht dem Ziel der Aufklärung, selbst zu denken.")
tf("Friedrich II. von Preußen führte Wahlen und ein Parlament ein.", False,
   "Falsch. Friedrich regierte weiter allein. Reformen kamen „von oben“, nicht durch Mitbestimmung des Volkes.")
match("Ordne die Begriffe der Aufklärung zu.",
      [["Toleranz", "Duldung anderer Meinungen und Religionen"], ["Vernunft", "Fähigkeit, selbst nachzudenken und zu urteilen"],
       ["Zensur", "staatliche Kontrolle und Verbot von Schriften"], ["Mündigkeit", "selbstständig und verantwortlich handeln können"]],
      "Viele Schriften der Aufklärer wurden zensiert – trotzdem verbreiteten sich ihre Ideen.")
mc("Warum war die Aufklärung für absolutistische Herrscher gefährlich?", ["Sie stellte die unbeschränkte Macht des Königs und die Ständeordnung infrage.",
   "Sie forderte mehr Macht für den König.", "Sie wollte Versailles vergrößern.", "Sie lehnte Bücher ab."], 0,
   "Wenn Macht vom Volk ausgeht, kann sie nicht allein von Gott kommen.")
year("In welchem Jahr endete der Siebenjährige Krieg?", 1763,
     "Der Krieg dauerte von 1756 bis 1763. Preußen konnte Schlesien behalten.", "Sieben Jahre nach 1756.")
mc("Welcher preußische König hatte vor Friedrich II. ein großes stehendes Heer aufgebaut und hieß deshalb „Soldatenkönig“?",
   ["Friedrich Wilhelm I.", "Friedrich Wilhelm IV.", "Wilhelm II.", "Friedrich III."], 0,
   "Friedrich Wilhelm I. war Friedrichs II. Vater. Er war sparsam und liebte besonders große Soldaten, die „Langen Kerls“.")
free("Erkläre, was Kant mit dem Satz „Habe Mut, dich deines eigenen Verstandes zu bedienen!“ meint, und nenne ein Beispiel aus deinem Leben.",
     "Man soll nicht einfach glauben, was andere sagen, sondern selbst nachdenken und sich eine eigene Meinung bilden. Dazu braucht man "
     "manchmal Mut. Beispiel: Ich prüfe eine Nachricht im Internet selbst, bevor ich sie weiterschicke.",
     ["selbst denken statt blind folgen erklärt", "passendes Beispiel genannt"])
short("Wie nennt man die Blütezeit der Literatur um 1800 in Weimar mit Goethe und Schiller?", ["Weimarer Klassik", "Klassik", "deutsche Klassik"],
      "Goethe und Schiller arbeiteten ab 1794 eng zusammen. Ihr Denkmal steht vor dem Nationaltheater in Weimar.")
mc("Wie heißt das Werk Rousseaus von 1762, in dem er die Volkssouveränität begründet?", ["Der Gesellschaftsvertrag", "Vom Geist der Gesetze",
   "Nathan der Weise", "Die 95 Thesen"], 0, "„Vom Geist der Gesetze“ stammt von Montesquieu, „Nathan der Weise“ von Lessing.")

# ------------------------------------------------------------------ Französische Revolution
topic("revolution")
mc("Was versteht man unter einer Revolution?", ["einen grundlegenden, meist schnellen Umsturz der politischen und gesellschaftlichen Ordnung",
   "einen normalen Regierungswechsel nach einer Wahl", "eine kleine Reform eines Gesetzes", "einen Krieg zwischen zwei Ländern"], 0,
   "Das Wort kommt vom lateinischen „revolvere“ (umwälzen). Eine Revolution verändert die Verhältnisse von Grund auf.")
year("In welchem Jahr begann die Französische Revolution?", 1789,
     "1789 traten die Generalstände zusammen, der Dritte Stand erklärte sich zur Nationalversammlung und die Bastille wurde gestürmt.")
multi("Welche Ursachen hatte die Französische Revolution? (mehrere richtig)", ["Der Staat war hoch verschuldet.",
      "Nach einer Missernte stiegen die Brotpreise stark.", "Der Dritte Stand trug die Steuerlast, hatte aber kaum Rechte.",
      "Die Ideen der Aufklärung verbreiteten sich.", "Frankreich hatte gerade eine Demokratie eingeführt."], [0, 1, 2, 3],
      "Mehrere Ursachen kamen zusammen: Finanzkrise, Hunger, ungerechte Ständeordnung und neue Ideen.")
mc("Wie viel Prozent der Bevölkerung gehörten ungefähr zum Dritten Stand?", ["etwa 98 %", "etwa 50 %", "etwa 10 %", "etwa 2 %"], 0,
   "Geistliche und Adel zusammen machten nur etwa 2 % aus, besaßen aber viel Land und waren von den meisten Steuern befreit.")
mc("Was zeigt die bekannte Karikatur, in der ein alter Bauer einen Geistlichen und einen Adligen auf dem Rücken trägt?",
   ["Der Dritte Stand muss die Last der beiden privilegierten Stände tragen.", "Bauern waren besonders stark.",
    "Adlige halfen den Bauern bei der Arbeit.", "Alle Stände waren gleichberechtigt."], 0,
   "Karikaturen übertreiben, um Kritik deutlich zu machen. Diese Karikatur kritisiert die Ungerechtigkeit der Ständegesellschaft.",
   "Achte darauf, wer trägt und wer getragen wird.")
mc("Welcher König regierte Frankreich zu Beginn der Revolution?", ["Ludwig XVI.", "Ludwig XIV.", "Napoleon I.", "Karl X."], 0,
   "Ludwig XVI. rief 1789 die Generalstände ein, weil der Staat kein Geld mehr hatte.", "Nicht der Sonnenkönig, sondern ein späterer Ludwig.")
mc("Warum rief Ludwig XVI. 1789 die Generalstände ein?", ["Er brauchte Zustimmung zu neuen Steuern, weil der Staat fast bankrott war.",
   "Er wollte abdanken.", "Er wollte die Demokratie einführen.", "Er wollte Krieg gegen England beschließen."], 0,
   "Die Generalstände waren seit 1614 nicht mehr zusammengekommen.")
mc("Worüber stritten die Stände bei den Generalständen 1789 zuerst?", ["ob nach Ständen oder nach Köpfen abgestimmt wird",
   "wer König werden soll", "welche Farbe die Fahne hat", "wo das Treffen stattfindet"], 0,
   "Bei Abstimmung nach Ständen hätten Klerus und Adel den Dritten Stand immer 2 : 1 überstimmen können.")
short("Wie nannten sich die Abgeordneten des Dritten Standes, als sie sich im Juni 1789 als Vertretung des ganzen Volkes erklärten?",
      ["Nationalversammlung", "Nationalversammlung Frankreichs", "Assemblée nationale"],
      "Damit beanspruchten sie, für die ganze Nation zu sprechen – ein revolutionärer Schritt.")
mc("Was schworen die Abgeordneten beim Ballhausschwur am 20. Juni 1789?", ["nicht auseinanderzugehen, bis Frankreich eine Verfassung hat",
   "den König sofort hinzurichten", "nie wieder Steuern zu zahlen", "nach Amerika auszuwandern"], 0,
   "Weil ihr Sitzungssaal verschlossen war, trafen sie sich in einer Halle für Ballspiele.")
mc("Welches Ereignis am 14. Juli 1789 gilt als Symbol der Revolution?", ["der Sturm auf die Bastille", "die Hinrichtung des Königs",
   "die Krönung Napoleons", "der Ballhausschwur"], 0,
   "Die Bastille war ein Gefängnis und Zeichen königlicher Willkür. Der 14. Juli ist heute Nationalfeiertag Frankreichs.")
short("Wie hieß das Pariser Gefängnis, das am 14. Juli 1789 gestürmt wurde?", ["Bastille", "die Bastille"],
      "Die Aufständischen suchten dort vor allem Waffen und Schießpulver.", "Der Name beginnt mit B.")
mc("Was beschloss die Nationalversammlung in der Nacht vom 4. auf den 5. August 1789?", ["die Abschaffung der Vorrechte des Adels und der Feudalabgaben",
   "die Hinrichtung des Königs", "den Krieg gegen Österreich", "die Wiedereinführung des Absolutismus"], 0,
   "Damit endete die alte Feudalordnung auf dem Papier. Die Bauern wurden von vielen Lasten befreit.")
year("In welchem Jahr wurde die Erklärung der Menschen- und Bürgerrechte in Frankreich verkündet?", 1789,
     "Am 26. August 1789. Artikel 1 beginnt: „Die Menschen werden frei und gleich an Rechten geboren und bleiben es.“")
multi("Welche Rechte stehen in der Erklärung der Menschen- und Bürgerrechte von 1789? (mehrere richtig)", ["Freiheit",
      "Eigentum", "Sicherheit", "Widerstand gegen Unterdrückung", "Vorrechte für den Adel"], [0, 1, 2, 3],
      "Diese „natürlichen Rechte“ sollte jeder Mensch haben. Vorrechte nach Geburt sollten abgeschafft sein.")
short("Wie lautet der Wahlspruch der Französischen Revolution? „Freiheit, Gleichheit, …“", ["Brüderlichkeit", "Fraternité"],
      "„Liberté, Égalité, Fraternité“ ist bis heute der Wahlspruch Frankreichs.")
mc("Warum zogen im Oktober 1789 Tausende Pariser Frauen nach Versailles?", ["Sie protestierten gegen Hunger und hohe Brotpreise und holten den König nach Paris.",
   "Sie wollten im Schloss wohnen.", "Sie wollten den König krönen.", "Sie flohen vor einem Krieg."], 0,
   "Der König musste mit seiner Familie nach Paris umziehen und stand nun unter der Aufsicht des Volkes.")
short("Wie hieß die Frau, die 1791 eine „Erklärung der Rechte der Frau und Bürgerin“ schrieb?", ["Olympe de Gouges", "de Gouges", "Gouges"],
      "Sie forderte gleiche Rechte für Frauen. 1793 wurde sie hingerichtet.", "Vorname: Olympe.")
tf("Die Erklärung der Menschenrechte von 1789 gab Frauen sofort das Wahlrecht.", False,
   "Falsch. Frauen erhielten in Frankreich erst 1944 das Wahlrecht. Olympe de Gouges kritisierte genau diesen Ausschluss.")
mc("Welche Staatsform legte die Verfassung von 1791 fest?", ["konstitutionelle Monarchie: Der König bleibt, ist aber an die Verfassung gebunden",
   "absolute Monarchie", "Diktatur", "Kaiserreich"], 0,
   "Der König behielt die ausführende Gewalt. Gesetze beschloss eine gewählte Versammlung.")
tf("Nach der Verfassung von 1791 durften nur Männer mit einem gewissen Steueraufkommen wählen.", True,
   "Richtig. Es war ein Zensuswahlrecht. Arme Männer und alle Frauen blieben ausgeschlossen.")
mc("Was geschah bei der „Flucht nach Varennes“ im Juni 1791?", ["Der König versuchte zu fliehen, wurde erkannt und nach Paris zurückgebracht.",
   "Die Revolutionäre flohen vor dem König.", "Napoleon floh aus Ägypten.", "Die Adligen flohen nach Amerika."], 0,
   "Danach vertrauten viele Franzosen dem König nicht mehr. Die Forderung nach einer Republik wurde lauter.")
year("In welchem Jahr wurde Frankreich zur Republik erklärt?", 1792,
     "Im September 1792 schaffte der neu gewählte Nationalkonvent die Monarchie ab.")
year("In welchem Jahr wurde Ludwig XVI. hingerichtet?", 1793,
     "Am 21. Januar 1793 wurde er als „Bürger Louis Capet“ mit der Guillotine hingerichtet.")
short("Wie heißt das Fallbeil, mit dem in der Revolution Todesurteile vollstreckt wurden?", ["Guillotine"],
      "Benannt ist es nach dem Arzt Guillotin, der eine „gleiche“ und schnelle Hinrichtungsart für alle forderte.")
mc("Wer war der führende Kopf während der Schreckensherrschaft 1793/94?", ["Robespierre", "Napoleon", "Ludwig XVI.", "Lafayette"], 0,
   "Robespierre leitete den Wohlfahrtsausschuss. Tausende angebliche Feinde der Revolution wurden hingerichtet. 1794 wurde er selbst hingerichtet.")
short("Wie nennt man die Zeit 1793/94, in der viele angebliche Gegner der Revolution hingerichtet wurden?", ["Schreckensherrschaft", "Terreur", "Terrorherrschaft", "Jakobinerherrschaft"],
      "Die Revolution, die mit Menschenrechten begonnen hatte, wandte sich gegen ihre eigenen Ideale.")
match("Ordne die Gruppen der Revolution zu.",
      [["Jakobiner", "radikaler politischer Klub um Robespierre"], ["Girondisten", "gemäßigte Republikaner"],
       ["Sansculotten", "einfache Pariser Handwerker und Arbeiter ohne Kniebundhosen"], ["Emigranten", "geflohene Adlige im Ausland"]],
      "„Sans culottes“ heißt „ohne Kniebundhosen“ – sie trugen lange Hosen statt der Mode des Adels.")
match("Ordne die Symbole der Revolution zu.",
      [["Trikolore", "blau-weiß-rote Fahne"], ["Marseillaise", "Revolutionslied, heute Nationalhymne"], ["Jakobinermütze", "rote Mütze als Zeichen der Freiheit"],
       ["Marianne", "Frauengestalt, die die Republik verkörpert"]],
      "Viele dieser Symbole stehen bis heute für Frankreich.")
order("Bringe die Ereignisse der Französischen Revolution in die richtige Reihenfolge.",
      ["Eröffnung der Generalstände", "Ballhausschwur", "Sturm auf die Bastille", "Erklärung der Menschen- und Bürgerrechte",
       "Hinrichtung Ludwigs XVI."],
      "Mai 1789 – Juni 1789 – Juli 1789 – August 1789 – Januar 1793.", "Alles bis auf das letzte Ereignis geschah 1789.")
order("Bringe die Staatsformen Frankreichs in die richtige Reihenfolge.",
      ["absolute Monarchie", "konstitutionelle Monarchie", "Republik", "Kaiserreich unter Napoleon"],
      "Bis 1791 – 1791 – 1792 – 1804.")
year("In welchem Jahr übernahm Napoleon durch einen Staatsstreich die Macht und beendete damit die Revolution?", 1799,
     "Am 9. November 1799 stürzte Napoleon das Direktorium. Er erklärte: „Die Revolution ist beendet.“")
mc("Warum erklärte Frankreich 1792 Österreich den Krieg?", ["Man fürchtete, die Monarchen Europas würden die Revolution niederschlagen.",
   "Österreich hatte Paris angezündet.", "Frankreich wollte Kolonien in Asien.", "Napoleon war Kaiser von Österreich."], 0,
   "Die Revolutionäre wollten ihre Revolution verteidigen und verbreiten. Der Krieg verschärfte die Lage im Inneren.")
mc("Was war die Mainzer Republik von 1793?", ["ein kurzlebiger Freistaat nach französischem Vorbild auf deutschem Boden",
   "eine Stadt in Frankreich", "ein Kloster", "ein Königreich der Habsburger"], 0,
   "Sie gilt als erster Versuch, auf deutschem Boden eine Republik nach demokratischen Grundsätzen zu errichten. Sie bestand nur wenige Monate.")
cloze("Am 14. ___ 1789 stürmten Pariser die ___. Dieser Tag ist heute französischer ___.",
      [["Juli"], ["Bastille"], ["Nationalfeiertag", "Feiertag"]], "Der 14. Juli heißt in Frankreich „Fête nationale“.")
cloze("Frankreichs Gesellschaft bestand aus drei Ständen: dem ___ (erster Stand), dem ___ (zweiter Stand) und dem Dritten Stand.",
      [["Klerus", "Geistlichen", "Geistlichkeit"], ["Adel"]], "Nur der Dritte Stand zahlte die meisten Steuern.")
cloze("Die Revolution hatte den Wahlspruch: Freiheit, ___, Brüderlichkeit.", [["Gleichheit"]],
      "Freiheit, Gleichheit, Brüderlichkeit – „Liberté, Égalité, Fraternité“.")
tf("Die Erklärung der Menschen- und Bürgerrechte von 1789 beeinflusst bis heute moderne Verfassungen.", True,
   "Richtig. Auch das deutsche Grundgesetz schützt Grundrechte wie Freiheit und Gleichheit vor dem Gesetz.")
tf("Ludwig XVI. war ein besonders sparsamer König, der keine Schulden hatte.", False,
   "Falsch. Frankreich war hoch verschuldet, auch wegen der Kriege und der Unterstützung der Amerikanischen Revolution.")
mc("Welche Schrift des Abbé Sieyès fragte 1789, was der Dritte Stand sei, und antwortete „alles“?", ["„Was ist der Dritte Stand?“",
   "„Vom Geist der Gesetze“", "„Der Gesellschaftsvertrag“", "„Was ist Aufklärung?“"], 0,
   "Sieyès argumentierte: Der Dritte Stand ist die Nation, aber bisher politisch nichts.")
mc("Wie nannte man die Hefte, in denen die Franzosen 1789 ihre Beschwerden und Wünsche aufschrieben?", ["Beschwerdehefte (Cahiers de doléances)",
   "Flugblätter", "Thesen", "Verfassungen"], 0, "Sie sind wichtige Quellen: Man erfährt, was einfache Menschen damals bedrückte.")
mc("Welche bleibende Neuerung führte die Revolution in Maß und Gewicht ein?", ["das metrische System mit Meter und Kilogramm",
   "die Elle als einheitliches Maß", "das Pfund als einzige Einheit", "die Meile"], 0,
   "Vorher gab es in Frankreich hunderte verschiedene Maße. Das metrische System gilt heute fast weltweit.")
mc("Welche Königin wurde im Oktober 1793 hingerichtet?", ["Marie Antoinette", "Maria Theresia", "Katharina II.", "Königin Luise"], 0,
   "Marie Antoinette war die Frau Ludwigs XVI. und Tochter Maria Theresias. Sie war beim Volk sehr unbeliebt.")
mc("Warum nennt man die Französische Revolution eine Zäsur (Einschnitt)?", ["Sie beendete die Ständegesellschaft und verbreitete Ideen wie Menschenrechte und Volkssouveränität.",
   "Sie veränderte nur die Mode.", "Danach blieb alles wie vorher.", "Sie betraf nur die Stadt Paris."], 0,
   "Nach 1789 ließen sich die Ideen von Freiheit und Gleichheit nicht mehr aus Europa verdrängen.")
tf("Nach dem Sturz Robespierres 1794 regierte ab 1795 ein Direktorium aus fünf Männern.", True,
   "Richtig. Das Direktorium war schwach und wurde 1799 von Napoleon gestürzt.")
match("Ordne die Daten den Ereignissen zu.",
      [["14. Juli 1789", "Sturm auf die Bastille"], ["26. August 1789", "Erklärung der Menschen- und Bürgerrechte"],
       ["21. Januar 1793", "Hinrichtung Ludwigs XVI."], ["9. November 1799", "Staatsstreich Napoleons"]],
      "Diese vier Daten rahmen die Revolution von 1789 bis 1799 ein.")
free("Erkläre mit eigenen Worten, warum der Dritte Stand 1789 unzufrieden war. Nenne zwei Gründe.",
     "Der Dritte Stand war mit fast allen Menschen die größte Gruppe, musste aber fast alle Steuern zahlen und hatte kaum politische Rechte. "
     "Adel und Geistliche hatten Vorrechte. Außerdem stiegen 1789 die Brotpreise nach einer Missernte, viele Menschen hungerten.",
     ["Steuerlast oder fehlende Rechte genannt", "zweiter Grund (z. B. Hunger, Vorrechte von Adel und Klerus, Aufklärung)"])
mc("Was ist ein Privileg?", ["ein Vorrecht, das nur bestimmte Personen oder Gruppen haben", "eine Steuer für alle", "ein Gefängnis", "eine Wahl"], 0,
   "Adel und Geistlichkeit hatten Privilegien, z. B. Steuerfreiheit. Die Revolution schaffte sie ab.", "Lateinisch „privus“ = einzeln, „lex“ = Gesetz.")

# ------------------------------------------------------------------ Napoleon und die Preußischen Reformen
topic("napoleon")
mc("Auf welcher Insel wurde Napoleon Bonaparte 1769 geboren?", ["Korsika", "Elba", "Sankt Helena", "Sizilien"], 0,
   "Korsika war kurz zuvor französisch geworden. Auf Elba und Sankt Helena lebte Napoleon später in der Verbannung.")
mc("Wodurch wurde Napoleon in den Revolutionskriegen bekannt?", ["durch Siege als junger General, z. B. in Italien", "als Dichter",
   "als Arzt", "als Bischof"], 0, "Seine militärischen Erfolge machten ihn populär. 1799 nutzte er das für einen Staatsstreich.")
year("In welchem Jahr krönte sich Napoleon selbst zum Kaiser der Franzosen?", 1804,
     "Am 2. Dezember 1804 setzte er sich in der Kathedrale Notre-Dame in Paris selbst die Krone auf. Der Papst war anwesend.")
mc("Warum setzte sich Napoleon die Kaiserkrone selbst auf, statt sie vom Papst aufsetzen zu lassen?", ["Er wollte zeigen, dass er seine Macht sich selbst verdankt.",
   "Der Papst war krank.", "Er hatte die Krone selbst geschmiedet.", "Der Papst weigerte sich zu kommen."], 0,
   "Anders als Karl der Große wollte Napoleon nicht von der Kirche abhängig erscheinen.")
mc("Welches Gesetzbuch ließ Napoleon 1804 einführen?", ["den Code civil (Code Napoléon)", "das Wormser Edikt", "die Goldene Bulle", "das Sozialistengesetz"], 0,
   "Der Code civil sicherte Gleichheit vor dem Gesetz, Schutz des Eigentums und Zivilehe. Er galt auch in vielen deutschen Gebieten.")
multi("Was regelte der Code civil? (mehrere richtig)", ["Gleichheit aller Männer vor dem Gesetz", "Schutz des Privateigentums",
      "Ehe vor einem staatlichen Standesbeamten (Zivilehe)", "volle Gleichberechtigung von Frauen", "Vorrechte für den Adel"], [0, 1, 2],
      "Frauen waren im Code civil ihren Ehemännern untergeordnet. Adelsvorrechte gab es nicht mehr.")
tf("Napoleon bewahrte einige Errungenschaften der Revolution, regierte aber selbst ohne echte Mitbestimmung des Volkes.", True,
   "Richtig. Gleichheit vor dem Gesetz blieb, aber Napoleon herrschte als Alleinherrscher mit Zensur und Polizei.")
mc("Wie nennt man die Schlacht bei Austerlitz 1805, in der Napoleon Österreich und Russland besiegte?", ["Dreikaiserschlacht", "Völkerschlacht",
   "Varusschlacht", "Schlacht auf dem Lechfeld"], 0, "Drei Kaiser waren beteiligt: Napoleon, Franz II. von Österreich und Zar Alexander I. von Russland.")
year("In welchem Jahr endete das Heilige Römische Reich Deutscher Nation?", 1806,
     "Nach der Gründung des Rheinbunds legte Kaiser Franz II. 1806 die Kaiserkrone nieder. Das Reich hatte rund 850 Jahre bestanden.")
short("Wie hieß der Bund deutscher Staaten, der sich 1806 unter Napoleons Schutz stellte?", ["Rheinbund", "der Rheinbund"],
      "Die Mitglieder mussten Napoleon Soldaten stellen. Auch die Thüringer Fürstentümer traten bei.", "Benannt nach einem großen Fluss.")
mc("Was geschah beim Reichsdeputationshauptschluss 1803?", ["Geistliche Gebiete und viele kleine Herrschaften wurden größeren Staaten zugeschlagen.",
   "Napoleon wurde Kaiser.", "Preußen wurde aufgelöst.", "Die Reformation begann."], 0,
   "Man nennt das Säkularisation (Enteignung geistlicher Gebiete) und Mediatisierung. Aus über 300 Herrschaften wurden deutlich weniger Staaten.")
match("Ordne die Begriffe aus der Zeit Napoleons zu.",
      [["Säkularisation", "Verstaatlichung von Kirchenbesitz und geistlichen Gebieten"], ["Mediatisierung", "kleine Herrschaften verlieren ihre Selbstständigkeit"],
       ["Rheinbund", "Bündnis deutscher Staaten unter Napoleons Schutz"], ["Kontinentalsperre", "Handelsverbot mit Großbritannien"]],
      "Napoleon veränderte die Landkarte Deutschlands grundlegend.")
year("In welchem Jahr besiegte Napoleon Preußen bei Jena und Auerstedt?", 1806,
     "Am 14. Oktober 1806 wurde das preußische Heer an einem Tag zweimal geschlagen – bei Jena und bei Auerstedt in Thüringen.")
mc("In welchem heutigen Bundesland liegen die Schlachtfelder von Jena und Auerstedt?", ["Thüringen", "Bayern", "Brandenburg", "Sachsen"], 0,
   "Bei Cospeda nahe Jena erinnert heute ein Museum an die Doppelschlacht.")
mc("Welche Folge hatte der Frieden von Tilsit 1807 für Preußen?", ["Preußen verlor etwa die Hälfte seines Gebietes und musste hohe Zahlungen leisten.",
   "Preußen wurde größer.", "Preußen wurde Kaiserreich.", "Preußen bekam Kolonien."], 0,
   "Die Niederlage war ein Schock. Sie zeigte, dass Preußen sich grundlegend erneuern musste.")
mc("Welche preußische Königin traf Napoleon 1807 in Tilsit und bat um mildere Friedensbedingungen?", ["Luise", "Maria Theresia", "Anna Amalia", "Marie Antoinette"], 0,
   "Königin Luise war beim Volk sehr beliebt. Ihr Bittgang hatte jedoch kaum Erfolg.")
mc("Was war das Ziel der Kontinentalsperre?", ["Großbritannien wirtschaftlich zu schwächen, indem der Handel mit Europa verboten wurde",
   "Europa vor Seuchen zu schützen", "den Handel mit Amerika zu fördern", "Russland zu stärken"], 0,
   "Zur See konnte Napoleon Großbritannien militärisch nicht besiegen. Die Sperre schadete aber auch vielen Staaten auf dem Festland.")
mc("In welcher Thüringer Stadt traf Napoleon 1808 beim Fürstenkongress auch Goethe?", ["Erfurt", "Weimar", "Jena", "Gotha"], 0,
   "Beim Erfurter Fürstenkongress 1808 zeigte Napoleon seine Macht vor vielen Fürsten. Er unterhielt sich dort mit Goethe.")
order("Bringe die Ereignisse der napoleonischen Zeit in die richtige Reihenfolge.",
      ["Staatsstreich Napoleons", "Kaiserkrönung", "Schlacht bei Jena und Auerstedt", "Russlandfeldzug", "Völkerschlacht bei Leipzig", "Schlacht bei Waterloo"],
      "1799 – 1804 – 1806 – 1812 – 1813 – 1815.")
year("In welchem Jahr zog Napoleon mit einer riesigen Armee gegen Russland?", 1812,
     "Die Russen zogen sich zurück und verbrannten Vorräte. Im Winter musste die Armee unter schrecklichen Verlusten umkehren.")
mc("Warum scheiterte Napoleons Russlandfeldzug?", ["Riesige Entfernungen, fehlende Vorräte und der harte Winter zermürbten die Armee.",
   "Napoleon verlor gleich in der ersten Woche.", "Russland hatte eine größere Flotte.", "Die Soldaten wollten nicht nach Moskau."], 0,
   "Die Russen mieden lange die Entscheidungsschlacht. Moskau brannte, als Napoleon es erreichte.")
short("Wie nennt man die Schlacht bei Leipzig im Oktober 1813, in der Napoleon von einer großen Koalition besiegt wurde?", ["Völkerschlacht", "Völkerschlacht bei Leipzig"],
      "Soldaten aus vielen Völkern kämpften dort. Das Völkerschlachtdenkmal in Leipzig wurde 1913 eingeweiht.")
year("In welchem Jahr fand die Völkerschlacht bei Leipzig statt?", 1813,
     "Im Oktober 1813 besiegten Preußen, Österreich, Russland und Schweden Napoleon bei Leipzig.")
mc("Wie nennt man die Kriege gegen Napoleon 1813 bis 1815 in Deutschland?", ["Befreiungskriege", "Bauernkriege", "Schlesische Kriege", "Punische Kriege"], 0,
   "Viele Freiwillige kämpften mit, z. B. im Lützower Freikorps. Dabei wuchs ein deutsches Nationalgefühl.")
short("Bei welchem Ort in Belgien wurde Napoleon 1815 endgültig besiegt?", ["Waterloo"],
      "Britische Truppen unter Wellington und Preußen unter Blücher besiegten ihn am 18. Juni 1815.", "Bis heute sagt man „sein Waterloo erleben“.")
match("Ordne die Orte aus Napoleons Leben zu.",
      [["Korsika", "Geburtsort"], ["Elba", "erste Verbannung 1814"], ["Sankt Helena", "letzte Verbannung, Tod 1821"], ["Paris", "Kaiserkrönung in Notre-Dame"]],
      "Von Elba kehrte Napoleon 1815 noch einmal für „hundert Tage“ zurück.")
tf("Napoleon kehrte 1815 von Elba zurück und herrschte noch einmal etwa hundert Tage.", True,
   "Richtig. Die „Herrschaft der Hundert Tage“ endete mit der Niederlage bei Waterloo.")
mc("Welche Folgen hatte Napoleons Herrschaft für Deutschland? (die beste Antwort)", ["Das alte Reich endete, viele Kleinstaaten verschwanden und moderne Gesetze wurden eingeführt.",
   "Deutschland wurde sofort ein einheitlicher Nationalstaat.", "Alles blieb wie im Mittelalter.", "Deutschland wurde eine Kolonie Russlands."], 0,
   "Napoleon brachte Unterdrückung und Krieg, aber auch Modernisierung. Gegen ihn entstand zugleich ein deutsches Nationalgefühl.")
mc("Warum begann Preußen nach 1807 mit großen Reformen?", ["Die Niederlage gegen Napoleon zeigte, dass Staat und Heer veraltet waren.",
   "Napoleon befahl es Preußen.", "Der König wollte abdanken.", "Es gab eine Revolution in Berlin."], 0,
   "Man wollte die Menschen zu Mitwirkenden im Staat machen – eine „Revolution von oben“ statt von unten.")
match("Ordne die preußischen Reformer ihrem Bereich zu.",
      [["Freiherr vom Stein", "Bauernbefreiung und Städteordnung"], ["Hardenberg", "Gewerbefreiheit"], ["Scharnhorst", "Heeresreform"],
       ["Wilhelm von Humboldt", "Bildungsreform"]],
      "Gemeinsam versuchten sie, Preußen zu modernisieren, ohne die Monarchie abzuschaffen.")
mc("Was bewirkte das Oktoberedikt von 1807 („Bauernbefreiung“)?", ["Die Erbuntertänigkeit der Bauern wurde aufgehoben, sie wurden persönlich frei.",
   "Alle Bauern bekamen kostenlos Land.", "Bauern mussten mehr Frondienst leisten.", "Die Bauern wurden zu Soldaten."], 0,
   "Ab 1810 gab es keine Gutsuntertänigkeit mehr. Für ihr Land mussten die Bauern aber oft Teile abgeben oder zahlen.")
mc("Was brachte die Städteordnung von 1808?", ["Selbstverwaltung: Bürger wählten Stadtverordnete, die über städtische Angelegenheiten entschieden.",
   "Der König ernannte alle Bürgermeister selbst.", "Die Städte wurden abgeschafft.", "Nur Adlige durften in Städten wohnen."], 0,
   "Bürger sollten Verantwortung für ihre Stadt übernehmen. Die kommunale Selbstverwaltung gibt es bis heute.")
mc("Was bedeutete die Gewerbefreiheit?", ["Jeder durfte ein Gewerbe ausüben, ohne Mitglied einer Zunft zu sein.",
   "Gewerbe wurden verboten.", "Nur der Staat durfte Waren herstellen.", "Steuern wurden abgeschafft."], 0,
   "Der Zunftzwang wurde aufgehoben. Das förderte später die Industrialisierung.")
tf("Mit der Heeresreform wurden in Preußen die harten Prügelstrafen für Soldaten abgeschafft und Bürgerliche konnten Offizier werden.", True,
   "Richtig. Der Soldat sollte ein „Bürger in Uniform“ sein, der sein Land aus Überzeugung verteidigt. Ab 1813/14 galt die allgemeine Wehrpflicht.")
mc("Welche Universität wurde 1810 nach den Ideen Wilhelm von Humboldts gegründet?", ["die Universität in Berlin", "die Universität in Erfurt",
   "die Sorbonne in Paris", "die Universität in Oxford"], 0, "Lehre und Forschung sollten verbunden sein. Heute heißt sie Humboldt-Universität.")
mc("Was brachte das Edikt von 1812 für Juden in Preußen?", ["Sie wurden weitgehend zu gleichberechtigten Staatsbürgern.", "Sie wurden ausgewiesen.",
   "Sie durften nicht mehr in Städten leben.", "Sie mussten Soldat werden, bekamen aber keine Rechte."], 0,
   "Das Emanzipationsedikt gab Juden viele Bürgerrechte. Vom Staatsdienst blieben sie aber weitgehend ausgeschlossen.")
cloze("1806 besiegte Napoleon Preußen in der Doppelschlacht bei Jena und ___.", [["Auerstedt", "Auerstädt"]],
      "Beide Orte liegen in Thüringen. Die Schlacht fand am 14. Oktober 1806 statt.")
cloze("Napoleon wurde 1813 in der ___ bei ___ besiegt.", [["Völkerschlacht"], ["Leipzig"]], "Die Völkerschlacht war eine der größten Schlachten vor dem 20. Jahrhundert.")
cloze("Die preußischen Reformer Stein und ___ führten die Bauernbefreiung und die ___ ein.",
      [["Hardenberg"], ["Gewerbefreiheit", "Städteordnung"]], "Die Reformen sollten Preußen nach der Niederlage modernisieren.")
year("In welchem Jahr wurde Napoleon bei Waterloo endgültig besiegt?", 1815,
     "Danach wurde er auf die ferne Atlantikinsel Sankt Helena verbannt, wo er 1821 starb.")
tf("Das Heilige Römische Reich bestand nach 1806 als Rheinbund weiter.", False,
   "Falsch. Das Reich endete 1806. Der Rheinbund war ein neues Bündnis unter Napoleons Schutz.")
mc("Was ist eine Hegemonie?", ["die Vorherrschaft eines Staates über andere", "ein Friedensvertrag", "ein Gesetzbuch", "eine Wahl"], 0,
   "Napoleon strebte nach Hegemonie in Europa: Er setzte Verwandte als Könige ein und machte Staaten von sich abhängig.")
mc("Wie sicherte Napoleon seine Herrschaft in eroberten Ländern?", ["Er setzte Verwandte und Vertraute als Herrscher ein.",
   "Er ließ dort freie Wahlen abhalten.", "Er zog sich sofort zurück.", "Er gab die Länder dem Papst."], 0,
   "Sein Bruder Jérôme wurde z. B. König von Westfalen, Joseph König von Spanien.")
mc("Warum wuchs in Deutschland nach 1806 der Widerstand gegen Napoleon?", ["wegen hoher Abgaben, Einquartierungen und Soldaten, die für Napoleon kämpfen mussten",
   "weil Napoleon alle Kirchen schloss", "weil er die deutsche Sprache verbot", "weil er Goethe verhaften ließ"], 0,
   "Viele Menschen litten unter den Lasten der Besatzung. So entstand eine nationale Bewegung.")
short("Wie hieß der preußische General, der 1815 bei Waterloo mit seinen Truppen entscheidend eingriff? (Nachname)", ["Blücher", "Gebhard Leberecht von Blücher"],
      "Wegen seines Draufgängertums nannten ihn seine Soldaten „Marschall Vorwärts“.")
match("Ordne die Jahreszahlen zu.",
      [["1804", "Kaiserkrönung Napoleons"], ["1806", "Ende des Heiligen Römischen Reiches"], ["1807", "Oktoberedikt in Preußen"],
       ["1812", "Russlandfeldzug"], ["1815", "Waterloo"]],
      "In nur elf Jahren veränderte sich Europa grundlegend.")
free("Beurteile kurz: War Napoleon eher ein Vollender oder ein Zerstörer der Französischen Revolution? Begründe mit je einem Argument.",
     "Vollender: Er sicherte mit dem Code civil die Gleichheit vor dem Gesetz und den Schutz des Eigentums und verbreitete diese Ideen in Europa. "
     "Zerstörer: Er herrschte als Kaiser allein, schränkte die Freiheit durch Zensur ein und führte viele Kriege.",
     ["Argument für „Vollender“ (z. B. Code civil)", "Argument für „Zerstörer“ (z. B. Alleinherrschaft, Zensur, Kriege)", "eigenes Urteil"])
mc("Wie hieß der österreichische Kaiser, der 1806 die Krone des Heiligen Römischen Reiches niederlegte?", ["Franz II.", "Joseph II.", "Karl V.", "Wilhelm I."], 0,
   "Franz II. hatte sich schon 1804 zum Kaiser von Österreich erklärt. Als solcher hieß er Franz I.", "Er war der letzte Kaiser des alten Reiches.")

# ------------------------------------------------------------------ Industrialisierung und Soziale Frage
topic("industrialisierung")
mc("Was versteht man unter der „Industriellen Revolution“?", ["den Übergang von Handarbeit zur Massenproduktion mit Maschinen in Fabriken",
   "einen Aufstand von Arbeitern gegen den König", "die Erfindung des Buchdrucks", "den Bau von Burgen"], 0,
   "Sie veränderte Arbeit, Wohnen und Leben der Menschen so grundlegend, dass man von einer Revolution spricht.")
mc("In welchem Land begann die Industrialisierung?", ["England (Großbritannien)", "Deutschland", "Russland", "Italien"], 0,
   "Großbritannien hatte Kohle und Eisen, Kapital, Kolonien als Märkte und Rohstoffquellen sowie viele Arbeitskräfte.", "Ein Inselstaat.")
multi("Warum begann die Industrialisierung in England? (mehrere richtig)", ["reiche Vorkommen an Kohle und Eisenerz",
      "viel Kapital aus Handel und Kolonien", "viele Arbeitskräfte, weil die Bevölkerung wuchs", "England hatte keine Flüsse und Häfen",
      "England war in viele Kleinstaaten zersplittert"], [0, 1, 2],
      "Dazu kamen gute Verkehrswege über Flüsse, Kanäle und Häfen sowie ein Binnenmarkt ohne Zollgrenzen.")
short("Welcher Schotte verbesserte die Dampfmaschine so, dass sie in Fabriken eingesetzt werden konnte?", ["James Watt", "Watt"],
      "Watt erhielt 1769 ein Patent. Nach ihm ist die Einheit der Leistung benannt: Watt.", "Nach ihm ist eine physikalische Einheit benannt.")
mc("Warum war die Dampfmaschine so wichtig für die Industrialisierung?", ["Sie lieferte überall gleichmäßige Kraft, unabhängig von Wasser, Wind oder Muskelkraft.",
   "Sie war leise und brauchte keinen Brennstoff.", "Sie ersetzte die Schrift.", "Sie diente nur zum Heizen von Wohnungen."], 0,
   "Fabriken mussten nun nicht mehr an Flüssen liegen. Die Dampfmaschine trieb Webstühle, Pumpen, Lokomotiven und Schiffe an.")
match("Ordne die Erfindungen ihrer Wirkung zu.",
      [["Spinnmaschine", "stellte viel schneller Garn her"], ["mechanischer Webstuhl", "webte Stoff mit Maschinenkraft"],
       ["Dampfmaschine", "lieferte Antriebskraft für Fabriken"], ["Lokomotive", "transportierte Güter und Menschen schnell über Land"]],
      "Die Textilindustrie war in England der erste Industriezweig.")
mc("Welcher Wirtschaftszweig wurde in England als erster industrialisiert?", ["die Textilindustrie", "die Autoindustrie", "die Computerindustrie",
   "die Flugzeugindustrie"], 0, "Baumwolle aus den Kolonien wurde in Fabriken zu Garn und Stoff verarbeitet.")
year("In welchem Jahr fuhr die erste deutsche Eisenbahn von Nürnberg nach Fürth?", 1835,
     "Die Lokomotive hieß „Adler“ und kam aus England. Die Strecke war nur etwa 6 km lang.")
short("Wie hieß die Lokomotive der ersten deutschen Eisenbahn 1835?", ["Adler", "der Adler"],
      "Der „Adler“ wurde in England gebaut. Auch der Lokführer kam aus England.", "Ein Raubvogel.")
mc("Welche Bedeutung hatte die Eisenbahn für die Industrialisierung in Deutschland?", ["Sie brauchte viel Kohle und Eisen und transportierte Waren schnell – sie war der „Motor“ der Industrialisierung.",
   "Sie spielte keine Rolle.", "Sie verdrängte die Industrie.", "Sie fuhr nur für Ausflüge."], 0,
   "Bau und Betrieb der Bahnen kurbelten Bergbau, Eisen- und Maschinenbau an. Man nennt sie deshalb den Leitsektor.")
year("In welchem Jahr wurde der Deutsche Zollverein gegründet?", 1834,
     "Am 1. Januar 1834 fielen die Zollgrenzen zwischen vielen deutschen Staaten. Auch die Thüringer Staaten waren dabei.")
mc("Warum förderte der Deutsche Zollverein die Industrialisierung?", ["Waren konnten ohne Zölle zwischen den Mitgliedsstaaten gehandelt werden.",
   "Er verbot den Handel.", "Er führte neue Grenzen ein.", "Er schaffte die Eisenbahn ab."], 0,
   "Vorher gab es viele Zollgrenzen in Deutschland. Ein großer gemeinsamer Markt machte Handel billiger.")
tf("Deutschland begann später als England mit der Industrialisierung.", True,
   "Richtig. In Deutschland setzte sie verstärkt erst ab etwa 1835/1840 ein, auch weil Deutschland in viele Staaten mit Zollgrenzen zerteilt war.")
mc("Welches Gebiet wurde wegen Kohle und Stahl zum größten Industriegebiet Deutschlands?", ["das Ruhrgebiet", "der Schwarzwald", "die Lüneburger Heide", "das Allgäu"], 0,
   "Zechen, Hochöfen und Stahlwerke prägten das Ruhrgebiet. Bekannt ist z. B. die Firma Krupp in Essen.")
mc("Welcher Thüringer Unternehmer gründete 1846 in Jena eine Werkstatt für Feinmechanik und Optik?", ["Carl Zeiss", "Alfred Krupp", "Werner von Siemens", "August Borsig"], 0,
   "Zusammen mit dem Physiker Ernst Abbe und dem Glaschemiker Otto Schott machte Zeiss Jena zu einem Zentrum der Optik.")
mc("Was tat Ernst Abbe für die Arbeiter der Zeiss-Werke in Jena?", ["Er führte früh den Achtstundentag und andere soziale Leistungen ein.",
   "Er verbot Pausen.", "Er stellte nur Kinder ein.", "Er schloss das Werk."], 0,
   "Abbe gründete die Carl-Zeiss-Stiftung. Die Arbeiter bekamen z. B. Urlaub, Pension und ab 1900 den Achtstundentag.")
match("Ordne die Unternehmer ihrem Unternehmen zu.",
      [["Alfred Krupp", "Stahlwerk in Essen"], ["August Borsig", "Lokomotivbau in Berlin"], ["Werner von Siemens", "Elektrotechnik"],
       ["Carl Zeiss", "Optik in Jena"]],
      "Viele bekannte Firmen entstanden im 19. Jahrhundert.")
mc("Was versteht man unter der „Sozialen Frage“?", ["die Not der Arbeiter in der Industrialisierung und die Frage, wie man sie lösen kann",
   "eine Umfrage unter Fabrikbesitzern", "die Frage, wer König wird", "eine Prüfungsfrage an Schulen"], 0,
   "Lange Arbeitszeiten, niedrige Löhne, Kinderarbeit und Wohnungsnot waren große Probleme.")
multi("Welche Probleme hatten Fabrikarbeiter im 19. Jahrhundert? (mehrere richtig)", ["Arbeitszeiten von oft 12 bis 16 Stunden am Tag",
      "keine Absicherung bei Krankheit, Unfall oder Alter", "enge, feuchte Wohnungen in Mietskasernen", "bezahlter Urlaub von sechs Wochen",
      "Kinderarbeit"], [0, 1, 2, 4],
      "Wer krank oder verletzt war, verlor oft Lohn und Arbeit. Bezahlten Urlaub gab es für die meisten nicht.")
mc("Warum ließen Fabrikbesitzer gern Kinder arbeiten?", ["Kinder bekamen weniger Lohn und konnten an engen Stellen in Maschinen arbeiten.",
   "Kinder waren stärker als Erwachsene.", "Es war gesetzlich vorgeschrieben.", "Kinder wollten nicht zur Schule."], 0,
   "Viele Familien waren auf den Lohn der Kinder angewiesen. Preußen schränkte die Kinderarbeit 1839 erstmals ein.")
tf("Preußen verbot 1839 Fabrikarbeit für Kinder unter neun Jahren.", True,
   "Richtig. Ein Grund war auch, dass das Militär klagte, junge Männer seien zu krank für den Dienst.")
mc("Was ist eine Mietskaserne?", ["ein großes, eng bebautes Mietshaus mit vielen kleinen Wohnungen und dunklen Hinterhöfen",
   "eine Kaserne für Soldaten", "ein Schloss", "ein Bauernhof"], 0, "In Großstädten wie Berlin lebten Arbeiterfamilien oft zu vielen in einem Raum.")
short("Wie nennt man das Wachstum der Städte durch Zuzug vom Land?", ["Verstädterung", "Urbanisierung"],
      "Menschen zogen in die Städte, weil es dort Arbeit in den Fabriken gab.")
match("Ordne die Begriffe der Industrialisierung zu.",
      [["Proletariat", "Arbeiter, die nur ihre Arbeitskraft besitzen"], ["Bourgeoisie", "Bürgertum, das die Fabriken besitzt"],
       ["Pauperismus", "Massenarmut vor und zu Beginn der Industrialisierung"], ["Akkordlohn", "Bezahlung nach Stückzahl"]],
      "Die Begriffe Proletariat und Bourgeoisie benutzten vor allem Marx und Engels.")
short("Welcher Aufstand armer Heimweber fand 1844 in Schlesien statt?", ["Weberaufstand", "schlesischer Weberaufstand"],
      "Die Weber litten unter niedrigen Preisen und der Konkurrenz der Maschinen. Der Aufstand wurde vom Militär niedergeschlagen.")
mc("Wer schrieb 1848 das „Kommunistische Manifest“?", ["Karl Marx und Friedrich Engels", "Otto von Bismarck", "Ferdinand Lassalle und August Bebel", "Adolph Kolping"], 0,
   "Marx und Engels forderten, dass die Arbeiter die Herrschaft übernehmen und Privateigentum an Fabriken abgeschafft wird.")
mc("Was ist das Ziel des Kommunismus nach Marx?", ["eine klassenlose Gesellschaft, in der die Fabriken allen gemeinsam gehören",
   "eine Gesellschaft mit einem König an der Spitze", "die Rückkehr zur Ständegesellschaft", "dass nur Unternehmer wählen dürfen"], 0,
   "Marx meinte, das sei nur durch eine Revolution der Arbeiter zu erreichen.")
match("Ordne die Lösungsansätze der Sozialen Frage zu.",
      [["Adolph Kolping", "katholische Gesellenvereine für junge Handwerker"], ["Johann Hinrich Wichern", "evangelische Innere Mission, Rauhes Haus"],
       ["Ernst Abbe", "Unternehmer mit sozialen Leistungen für Arbeiter"], ["Otto von Bismarck", "staatliche Sozialversicherung"],
       ["Karl Marx", "Revolution der Arbeiter"]],
      "Kirche, Unternehmer, Staat und Arbeiterbewegung suchten unterschiedliche Lösungen.")
mc("Wie wollten Gewerkschaften die Lage der Arbeiter verbessern?", ["Arbeiter schlossen sich zusammen, um gemeinsam höhere Löhne und kürzere Arbeitszeiten zu fordern.",
   "Sie wollten Fabriken anzünden.", "Sie halfen nur Unternehmern.", "Sie verboten Streiks."], 0,
   "Ein wichtiges Mittel war der Streik: Alle legen gemeinsam die Arbeit nieder.")
mc("In welcher Thüringer Stadt wurde 1869 die Sozialdemokratische Arbeiterpartei gegründet?", ["Eisenach", "Weimar", "Meiningen", "Erfurt"], 0,
   "Die Gründer waren August Bebel und Wilhelm Liebknecht. Man spricht von den „Eisenachern“.")
mc("In welcher Thüringer Stadt schlossen sich 1875 die beiden Arbeiterparteien zusammen?", ["Gotha", "Jena", "Suhl", "Gera"], 0,
   "Aus dem Zusammenschluss in Gotha entstand die Partei, die sich ab 1890 SPD nannte.")
order("Bringe die Entwicklung der Arbeiterparteien in die richtige Reihenfolge.",
      ["Lassalle gründet den Allgemeinen Deutschen Arbeiterverein", "Gründung der Sozialdemokratischen Arbeiterpartei in Eisenach",
       "Vereinigung in Gotha", "Die Partei nennt sich SPD"],
      "1863 – 1869 – 1875 – 1890.")
mc("Was ist eine Genossenschaft?", ["ein Zusammenschluss, bei dem Mitglieder gemeinsam einkaufen, sparen oder wirtschaften",
   "eine Fabrik eines einzelnen Besitzers", "ein Gefängnis", "eine Kirche"], 0,
   "Konsum- und Kreditgenossenschaften (z. B. nach Raiffeisen) halfen Arbeitern und Bauern, sich selbst zu helfen.")
order("Bringe die Erfindungen und Ereignisse in die richtige Reihenfolge.",
      ["Watts Patent für die verbesserte Dampfmaschine", "erste öffentliche Eisenbahn zwischen Stockton und Darlington",
       "Gründung des Deutschen Zollvereins", "erste deutsche Eisenbahn Nürnberg–Fürth"],
      "1769 – 1825 – 1834 – 1835.")
tf("Maschinenstürmer zerstörten in England Maschinen, weil sie fürchteten, ihre Arbeit zu verlieren.", True,
   "Richtig. Man nennt sie auch Ludditen. Die Maschinen machten viele Handweber arbeitslos.")
mc("Wie veränderte sich die Arbeit durch die Fabrik im Vergleich zum Handwerk?", ["Die Maschine und die Fabrikuhr bestimmten den Arbeitstakt, die Arbeit wurde stark eingeteilt.",
   "Jeder Arbeiter stellte ein ganzes Produkt allein her.", "Man arbeitete nur noch zu Hause.", "Die Arbeitszeit wurde viel kürzer."], 0,
   "Strenge Fabrikordnungen regelten Pünktlichkeit und Verhalten, mit Strafen bei Verstößen.")
mc("Was regelte eine Fabrikordnung?", ["Arbeitszeiten, Pausen, Verhalten und Strafen der Arbeiter", "die Preise der Waren", "die Wahlen zum Parlament",
   "den Lehrplan der Schulen"], 0, "Fabrikordnungen sind wichtige Quellen über den Arbeitsalltag.")
cloze("Die Industrialisierung begann in ___. Dort verbesserte James ___ die Dampfmaschine.", [["England", "Großbritannien"], ["Watt"]],
      "Die Dampfmaschine wurde zum Symbol der Industrialisierung.")
cloze("1835 fuhr die erste deutsche Eisenbahn von ___ nach ___.", [["Nürnberg"], ["Fürth"]], "Die Lokomotive hieß „Adler“.")
cloze("Marx und Engels nannten die Arbeiter ___ und die Fabrikbesitzer ___.", [["Proletariat", "Proletarier"], ["Bourgeoisie", "Kapitalisten"]],
      "Nach ihrer Lehre stehen sich diese zwei Klassen feindlich gegenüber.")
tf("Durch die Industrialisierung wurde die Umwelt kaum belastet.", False,
   "Falsch. Rauch aus Schloten, verschmutzte Flüsse und Abraumhalden belasteten Umwelt und Gesundheit stark.")
mc("Welche Thüringer Region war im 19. Jahrhundert für Glas- und Spielzeugherstellung in Heimarbeit bekannt?", ["der Thüringer Wald (z. B. Lauscha, Sonneberg)",
   "die Ostsee", "das Ruhrgebiet", "die Alpen"], 0,
   "In Lauscha wird bis heute Christbaumschmuck aus Glas gefertigt. Sonneberg war ein Zentrum der Spielzeugindustrie.")
year("In welchem Jahr erschien das Kommunistische Manifest?", 1848,
     "Es erschien im Februar 1848 in London, kurz vor den Revolutionen in Europa.")
mc("Was ist ein Vorteil der Industrialisierung, der bis heute wirkt?", ["Viele Waren wurden billiger und für mehr Menschen erschwinglich.",
   "Alle Menschen wurden sofort reich.", "Es gab keine Arbeit mehr.", "Die Städte wurden kleiner."], 0,
   "Die Industrialisierung brachte langfristig mehr Wohlstand, aber zunächst auch große Not. Man muss beides betrachten.")
free("Beurteile die Industrialisierung: Nenne je eine Chance und ein Problem für die Menschen im 19. Jahrhundert.",
     "Chance: Es entstanden neue Arbeitsplätze, Waren wurden billiger und die Eisenbahn machte das Reisen schneller. "
     "Problem: Die Arbeiter mussten sehr lange für wenig Lohn arbeiten, Kinder arbeiteten in Fabriken und die Wohnungen waren eng und ungesund.",
     ["eine Chance genannt", "ein Problem genannt", "kurze Abwägung"])
short("Wie nennt man es, wenn Arbeiter gemeinsam die Arbeit niederlegen, um bessere Bedingungen durchzusetzen?", ["Streik", "Streiken", "Arbeitsniederlegung"],
      "Der Streik ist bis heute ein wichtiges Mittel der Gewerkschaften.", "Ein kurzes Wort mit S.")
mc("Für wen gründete Johann Hinrich Wichern 1833 in Hamburg das „Rauhe Haus“?", ["für verwahrloste und arme Kinder und Jugendliche",
   "für reiche Kaufleute", "für Soldaten", "für Fabrikbesitzer"], 0,
   "Wichern wollte Not durch christliche Nächstenliebe lindern. Von ihm stammt übrigens auch der Adventskranz.")
tf("Die Bevölkerung in Deutschland wuchs im 19. Jahrhundert stark an.", True,
   "Richtig. Bessere Ernährung und Medizin ließen die Bevölkerung wachsen. Viele Menschen suchten Arbeit in den Städten oder wanderten nach Amerika aus.")

# ------------------------------------------------------------------ Wiener Kongress, Vormärz und Revolution 1848/49
topic("nationalstaat")
year("In welchem Jahr endete der Wiener Kongress, auf dem Europa nach Napoleon neu geordnet wurde?", 1815,
     "Der Kongress tagte von 1814 bis 1815. Man sagte spöttisch: „Der Kongress tanzt, aber er kommt nicht vorwärts.“")
short("Wie hieß der österreichische Staatskanzler, der den Wiener Kongress leitete?", ["Metternich", "Klemens von Metternich", "Fürst Metternich"],
      "Metternich wollte die alte Ordnung wiederherstellen und jede Revolution verhindern.", "Sein Name beginnt mit M.")
match("Ordne die Grundsätze des Wiener Kongresses zu.",
      [["Restauration", "Wiederherstellung der Ordnung vor der Revolution"], ["Legitimität", "die alten Herrscherhäuser kehren rechtmäßig zurück"],
       ["Solidarität", "die Monarchen helfen sich gegen Revolutionen"], ["Gleichgewicht", "keine Großmacht soll Europa beherrschen"]],
      "Die Fürsten wollten Ruhe und Ordnung – die Wünsche der Völker nach Freiheit und Einheit beachteten sie kaum.")
mc("Was wurde 1815 statt eines deutschen Nationalstaats gegründet?", ["der Deutsche Bund, ein lockerer Staatenbund",
   "das Deutsche Kaiserreich", "die Bundesrepublik", "der Rheinbund"], 0,
   "Im Deutschen Bund blieben die Einzelstaaten selbstständig. Gemeinsames Organ war der Bundestag in Frankfurt, eine Versammlung von Gesandten der Fürsten.")
tf("Der Deutsche Bund von 1815 war ein einheitlicher Staat mit einem gewählten Parlament.", False,
   "Falsch. Er war ein Bund souveräner Fürsten und freier Städte. Ein vom Volk gewähltes Parlament gab es nicht.")
match("Ordne die politischen Begriffe zu.",
      [["Nation", "Gemeinschaft von Menschen mit gemeinsamer Sprache, Kultur und Geschichte"], ["Nationalismus", "übersteigerte Betonung der eigenen Nation"],
       ["Liberalismus", "Forderung nach Freiheit des Einzelnen, Verfassung und Parlament"], ["Konservatismus", "Bewahren der bestehenden Ordnung"]],
      "Diese Begriffe prägen die politischen Auseinandersetzungen im 19. Jahrhundert.")
mc("Was forderten die Liberalen im 19. Jahrhundert?", ["eine Verfassung, Grundrechte und ein gewähltes Parlament", "die Rückkehr zum Absolutismus",
   "die Abschaffung aller Gesetze", "die Herrschaft der Kirche"], 0, "Liberal kommt vom lateinischen „liber“ = frei.")
short("In welcher Thüringer Universitätsstadt wurde 1815 die Urburschenschaft gegründet?", ["Jena"],
      "Studenten, die in den Befreiungskriegen gekämpft hatten, forderten Einheit und Freiheit für Deutschland.", "Universitätsstadt an der Saale.")
year("In welchem Jahr fand das Wartburgfest der Studenten statt?", 1817,
     "Am 18. Oktober 1817 feierten rund 500 Studenten auf der Wartburg den Jahrestag der Völkerschlacht und 300 Jahre Reformation.")
mc("Wofür demonstrierten die Studenten beim Wartburgfest 1817?", ["für nationale Einheit und Freiheit", "für den Absolutismus", "für Napoleon",
   "für die Teilung Deutschlands"], 0, "Am Abend verbrannten einige Studenten Bücher und Symbole, die sie als reaktionär ansahen.")
short("Welche Farben hatte die Fahne der Burschenschaft, die heute die deutschen Nationalfarben sind?", ["Schwarz-Rot-Gold", "schwarz rot gold", "Schwarz, Rot, Gold"],
      "Die Farben gehen auf die Uniformen des Lützower Freikorps zurück: schwarzer Stoff, rote Aufschläge, goldene Knöpfe.")
mc("Was bestimmten die Karlsbader Beschlüsse von 1819?", ["Zensur der Presse, Überwachung der Universitäten und Verbot der Burschenschaften",
   "die Gründung eines deutschen Parlaments", "Pressefreiheit für alle", "die Abschaffung des Adels"], 0,
   "Anlass war der Mord an dem Schriftsteller Kotzebue durch einen Studenten. Metternich nutzte das, um die Opposition zu unterdrücken.")
mc("Was bedeutet „Zensur“?", ["Der Staat prüft und verbietet Zeitungen, Bücher oder Bilder vor oder nach dem Erscheinen.",
   "Lehrer geben Schulnoten.", "Zeitungen dürfen alles drucken.", "Bürger wählen ihre Regierung."], 0,
   "Viele Schriftsteller umgingen die Zensur mit Andeutungen, Fabeln oder Karikaturen.")
year("In welchem Jahr fand das Hambacher Fest statt?", 1832,
     "Im Mai 1832 zogen Zehntausende Menschen zur Ruine des Hambacher Schlosses in der Pfalz und forderten Einheit, Freiheit und Volkssouveränität.")
tf("Beim Hambacher Fest 1832 wehten viele schwarz-rot-goldene Fahnen.", True,
   "Richtig. Das Hambacher Schloss gilt als „Wiege der deutschen Demokratie“.")
mc("Wie nennt man die Zeit von 1815 bis März 1848?", ["Vormärz (oder Biedermeier)", "Gründerzeit", "Barock", "Weimarer Republik"], 0,
   "„Vormärz“ betont die politische Opposition vor der Märzrevolution, „Biedermeier“ den Rückzug vieler Bürger ins Private.")
mc("Was ist typisch für das „Biedermeier“?", ["Viele Bürger zogen sich ins häusliche Familienleben zurück und mieden die Politik.",
   "Alle Bürger kämpften auf Barrikaden.", "Der Adel wurde abgeschafft.", "Man baute Schlösser im Barockstil."], 0,
   "Hausmusik, gemütliche Wohnzimmer und Spaziergänge – Politik war wegen der Zensur gefährlich.")
mc("Was waren die „Göttinger Sieben“?", ["Professoren, die 1837 gegen die Aufhebung einer Verfassung protestierten und entlassen wurden",
   "sieben Fürsten, die einen Bund gründeten", "sieben Studenten auf der Wartburg", "sieben Zeitungen in Göttingen"], 0,
   "Darunter waren die Brüder Jacob und Wilhelm Grimm. Der Protest machte sie in ganz Deutschland bekannt.")
short("Wer dichtete 1841 auf Helgoland das „Lied der Deutschen“, dessen dritte Strophe heute Nationalhymne ist?", ["Hoffmann von Fallersleben", "August Heinrich Hoffmann von Fallersleben", "Fallersleben"],
      "Die dritte Strophe beginnt mit „Einigkeit und Recht und Freiheit“. Hoffmann verlor wegen seiner politischen Gedichte seine Professur.")
mc("Welcher Dichter verspottete die Verhältnisse in Deutschland mit „Deutschland. Ein Wintermärchen“?", ["Heinrich Heine", "Johann Wolfgang von Goethe",
   "Friedrich Schiller", "Martin Luther"], 0, "Heine lebte in Paris im Exil, weil seine Schriften in Deutschland verboten waren.")
mc("Welches Ereignis löste im März 1848 die Revolution in den deutschen Staaten aus?", ["die Februarrevolution in Paris", "der Tod Napoleons",
   "die Reichsgründung", "der Wiener Kongress"], 0, "Die Nachricht vom Sturz des französischen Königs verbreitete sich schnell und ermutigte viele Deutsche.")
multi("Was forderten die Menschen in den Märzforderungen 1848? (mehrere richtig)", ["Pressefreiheit", "ein deutsches Nationalparlament",
      "Volksbewaffnung (Bürgerwehren)", "Schwurgerichte", "mehr Macht für Metternich"], [0, 1, 2, 3],
      "Metternich musste im März 1848 fliehen. Viele Fürsten gaben zunächst nach und setzten liberale „Märzminister“ ein.")
mc("Was geschah am 18. März 1848 in Berlin?", ["Es kam zu Barrikadenkämpfen zwischen Bürgern und Soldaten.", "Der König wurde hingerichtet.",
   "Napoleon zog in Berlin ein.", "Das Kaiserreich wurde gegründet."], 0,
   "Hunderte Menschen starben. Danach ließ König Friedrich Wilhelm IV. die Truppen aus Berlin abziehen und versprach Reformen.")
short("In welcher Frankfurter Kirche tagte ab Mai 1848 die erste deutsche Nationalversammlung?", ["Paulskirche", "in der Paulskirche"],
      "Die Paulskirche gilt heute als Symbol der deutschen Demokratie.", "Sie ist nach einem Apostel benannt.")
year("In welchem Jahr trat die Frankfurter Nationalversammlung zum ersten Mal zusammen?", 1848,
     "Am 18. Mai 1848 versammelten sich die gewählten Abgeordneten in der Paulskirche.")
mc("Warum nannte man die Frankfurter Nationalversammlung auch „Professorenparlament“?", ["Viele Abgeordnete waren Professoren, Juristen und Beamte.",
   "Nur Professoren durften wählen.", "Sie tagte in einer Universität.", "Sie bestand nur aus Studenten."], 0,
   "Arbeiter, Bauern und Handwerker waren kaum vertreten. Frauen durften weder wählen noch gewählt werden.")
match("Ordne die Lösungen der deutschen Frage zu.",
      [["großdeutsche Lösung", "Deutschland mit den deutschsprachigen Gebieten Österreichs"], ["kleindeutsche Lösung", "Deutschland ohne Österreich, unter Führung Preußens"]],
      "Weil Österreich seine nichtdeutschen Gebiete nicht abtrennen wollte, setzte sich in Frankfurt die kleindeutsche Lösung durch.")
mc("Was beschloss die Nationalversammlung 1849?", ["eine Reichsverfassung mit Grundrechten und einem Kaiser an der Spitze",
   "die Rückkehr zum Absolutismus", "die Abschaffung aller Fürsten und eine Republik", "den Anschluss an Frankreich"], 0,
   "Die Verfassung sah eine konstitutionelle Monarchie vor. Viele Grundrechte stehen ähnlich heute im Grundgesetz.")
mc("Wie reagierte der preußische König Friedrich Wilhelm IV. auf das Angebot der Kaiserkrone 1849?", ["Er lehnte ab, weil er keine Krone vom Volk annehmen wollte.",
   "Er nahm sie begeistert an.", "Er gab sie an Österreich weiter.", "Er ließ sich vom Papst krönen."], 0,
   "Er sah sich als König von Gottes Gnaden. Eine Krone aus der Hand eines gewählten Parlaments lehnte er ab.")
tf("Die Revolution von 1848/49 erreichte sofort einen einheitlichen deutschen Nationalstaat.", False,
   "Falsch. Die Revolution scheiterte. Die Fürsten schlugen die letzten Aufstände 1849 mit Militär nieder, z. B. in Baden.")
multi("Warum scheiterte die Revolution von 1848/49? (mehrere richtig)", ["Die Fürsten gewannen mit ihren Armeen wieder die Oberhand.",
      "Der preußische König lehnte die Kaiserkrone ab.", "Die Revolutionäre waren sich uneinig, z. B. über Monarchie oder Republik.",
      "Napoleon griff Frankfurt an.", "Es gab kein Interesse an Freiheitsrechten."], [0, 1, 2],
      "Napoleon war schon 1821 gestorben. Das Interesse an Freiheit war groß – aber die Gegner waren stärker und die Bewegung gespalten.")
mc("Welche Folge hatte das Scheitern der Revolution für viele Demokraten?", ["Viele wurden verfolgt und wanderten aus, oft nach Amerika.",
   "Sie wurden Minister.", "Sie erhielten Orden vom König.", "Sie zogen auf die Wartburg."], 0,
   "Man nennt sie in den USA die „Forty-Eighters“. Einige wurden dort bekannte Politiker.")
order("Bringe die Ereignisse von 1815 bis 1849 in die richtige Reihenfolge.",
      ["Wiener Kongress", "Wartburgfest", "Karlsbader Beschlüsse", "Hambacher Fest", "Märzrevolution", "Ablehnung der Kaiserkrone durch Friedrich Wilhelm IV."],
      "1814/15 – 1817 – 1819 – 1832 – 1848 – 1849.")
cloze("1817 trafen sich Studenten zum ___ bei Eisenach. 1832 folgte das ___ Fest in der Pfalz.",
      [["Wartburgfest"], ["Hambacher"]], "Beide Feste waren Ausdruck der nationalen und liberalen Bewegung.")
cloze("Die erste deutsche Nationalversammlung tagte 1848 in der ___ in ___.", [["Paulskirche"], ["Frankfurt", "Frankfurt am Main"]],
      "Gewählt hatten nur Männer, Frauen hatten kein Wahlrecht.")
cloze("Auf dem Wiener Kongress wollten die Fürsten die alte Ordnung wiederherstellen. Das nennt man ___.", [["Restauration"]],
      "Restauration kommt vom lateinischen „restaurare“ – wiederherstellen.")
mc("Welche Mittel nutzten Menschen im Vormärz, um trotz Zensur politische Kritik zu äußern?", ["Karikaturen, politische Lieder und Gedichte, Flugblätter",
   "Fernsehsendungen", "Internetforen", "Radiointerviews"], 0, "Viele Karikaturen zeigten z. B. den „deutschen Michel“ mit Schlafmütze oder einen Maulkorb für Denker.")
mc("Was zeigt eine Karikatur aus dem Vormärz, auf der Menschen einen Maulkorb tragen?", ["Kritik an der Zensur: Man darf seine Meinung nicht sagen.",
   "Werbung für Hundefutter", "eine Anleitung für Ärzte", "Lob für die Regierung"], 0,
   "Der „Denkerclub“ ist eine bekannte Karikatur aus der Zeit nach den Karlsbader Beschlüssen: Die Mitglieder tragen Maulkörbe.")
short("Wie nannte man die neuen, liberalen Minister, die die Fürsten im März 1848 einsetzten?", ["Märzminister"],
      "Mit liberalen Ministern wollten die Fürsten die Revolution beruhigen.")
tf("Der Deutsche Bund hatte seinen Sitz in Frankfurt am Main.", True,
   "Richtig. Dort tagte die Bundesversammlung, eine Versammlung von Gesandten der Fürsten und freien Städte.")
mc("Welche Folge hatte der Wiener Kongress für Preußen?", ["Preußen bekam Gebiete am Rhein und in Westfalen.", "Preußen wurde aufgelöst.",
   "Preußen wurde Teil Frankreichs.", "Preußen verlor alle Gebiete im Westen."], 0,
   "So erhielt Preußen auch das spätere Ruhrgebiet mit seinen Kohlevorkommen – wichtig für die Industrialisierung.")
match("Ordne die Orte den Ereignissen zu.",
      [["Wien", "Kongress zur Neuordnung Europas"], ["Wartburg", "Fest der Burschenschaften 1817"], ["Hambach", "Fest für Freiheit und Einheit 1832"],
       ["Frankfurt", "Nationalversammlung in der Paulskirche"], ["Karlsbad", "Beschlüsse zur Unterdrückung der Opposition"]],
      "Diese Orte stehen für die Geschichte der deutschen Einheits- und Freiheitsbewegung.")
mc("Was verstand man im 19. Jahrhundert unter der „deutschen Frage“?", ["Wie und in welchen Grenzen ein deutscher Nationalstaat entstehen soll",
   "welche Sprache in Deutschland gesprochen wird", "wer der beste deutsche Dichter ist", "ob Deutschland Kolonien braucht"], 0,
   "Strittig war vor allem: mit oder ohne Österreich – und als Monarchie oder Republik?")
tf("Die Grundrechte der Paulskirchenverfassung von 1849 sind ein Vorbild für das heutige Grundgesetz.", True,
   "Richtig. Auch die Weimarer Verfassung von 1919 griff darauf zurück.")
free("Erkläre, warum die Farben Schwarz-Rot-Gold für die deutsche Geschichte wichtig sind.",
     "Die Farben stammen aus den Befreiungskriegen und wurden von den Burschenschaften und auf dem Wartburgfest und Hambacher Fest benutzt. "
     "Sie standen für die Forderung nach Einheit und Freiheit. Heute sind sie die Farben der Bundesrepublik und stehen für Demokratie.",
     ["Herkunft (Befreiungskriege oder Burschenschaft) genannt", "Bedeutung Einheit und Freiheit bzw. Demokratie genannt"])
cloze("Die dritte Strophe des „Liedes der Deutschen“ beginnt mit: „Einigkeit und Recht und ___“.", [["Freiheit"]],
      "Hoffmann von Fallersleben dichtete das Lied 1841. Die dritte Strophe ist heute die Nationalhymne.")
tf("Frauen durften 1848 die Abgeordneten der Frankfurter Nationalversammlung mitwählen.", False,
   "Falsch. Nur Männer durften wählen. Frauen wie Louise Otto-Peters forderten aber schon damals mehr Rechte für Frauen.")
mc("Welche Brüder, bekannt für ihre Märchensammlung, gehörten zu den „Göttinger Sieben“?", ["Jacob und Wilhelm Grimm", "Alexander und Wilhelm von Humboldt",
   "Romulus und Remus", "Carl und Ernst Zeiss"], 0, "Die Brüder Grimm sammelten Märchen und arbeiteten an einem großen deutschen Wörterbuch.")

# ------------------------------------------------------------------ Reichsgründung und Deutsches Kaiserreich
topic("kaiserreich")
short("Wer wurde 1862 preußischer Ministerpräsident und später erster Reichskanzler?", ["Bismarck", "Otto von Bismarck"],
      "Otto von Bismarck prägte die deutsche Politik fast drei Jahrzehnte lang.", "Vorname: Otto.")
mc("Was meinte Bismarck 1862 mit seiner Aussage, die großen Fragen der Zeit würden nicht durch Reden, sondern „durch Eisen und Blut“ entschieden?",
   ["Die deutsche Einheit sollte mit militärischer Macht erreicht werden.", "Deutschland sollte mehr Eisen herstellen.",
    "Das Parlament sollte über alles entscheiden.", "Kriege sollten verboten werden."], 0,
   "Bismarck setzte nicht auf Parlamentsbeschlüsse wie 1848, sondern auf das preußische Heer.")
order("Bringe die Einigungskriege in die richtige Reihenfolge.",
      ["Deutsch-Dänischer Krieg", "Deutscher Krieg zwischen Preußen und Österreich", "Deutsch-Französischer Krieg"],
      "1864 – 1866 – 1870/71.", "Der Krieg gegen Frankreich kam zuletzt.")
mc("Welche Folge hatte der Krieg von 1866 zwischen Preußen und Österreich?", ["Der Deutsche Bund wurde aufgelöst und Österreich schied aus Deutschland aus.",
   "Österreich übernahm die Führung in Deutschland.", "Preußen wurde aufgelöst.", "Frankreich wurde Teil Deutschlands."], 0,
   "Nach der Schlacht bei Königgrätz gründete Preußen 1867 den Norddeutschen Bund. Damit war der Weg zur kleindeutschen Lösung frei.")
year("An welchem Tag im Januar wurde 1871 das Deutsche Kaiserreich ausgerufen? Gib nur die Tageszahl ein.", 18,
     "Am 18. Januar 1871 wurde König Wilhelm I. von Preußen im Spiegelsaal von Versailles zum Deutschen Kaiser ausgerufen.",
     "Gib nur die Zahl des Tages ein.")
year("In welchem Jahr wurde das Deutsche Kaiserreich gegründet?", 1871,
     "Die Gründung geschah noch während des Krieges gegen Frankreich, im besetzten Versailles.")
short("In welchem Saal wurde 1871 das Deutsche Kaiserreich ausgerufen?", ["Spiegelsaal", "Spiegelsaal von Versailles", "Spiegelgalerie"],
      "Ausgerechnet im Schloss Ludwigs XIV. – für Frankreich eine schwere Demütigung.")
mc("Wer wurde 1871 der erste Deutsche Kaiser?", ["Wilhelm I.", "Wilhelm II.", "Friedrich III.", "Friedrich Wilhelm IV."], 0,
   "Wilhelm I. war König von Preußen. Bismarck wurde Reichskanzler.")
mc("Warum nennt man die Reichsgründung 1871 eine „Revolution von oben“?", ["Die Einheit wurde von den Fürsten und dem Militär geschaffen, nicht vom Volk.",
   "Das Volk stürzte alle Fürsten.", "Die Einheit kam durch eine Wahl zustande.", "Der Kaiser wurde vom Parlament gewählt."], 0,
   "Anders als 1848 entstand der Nationalstaat durch Kriege und Verträge der Fürsten. Das Volk war bei der Ausrufung nicht beteiligt.")
mc("Welches Gebiet musste Frankreich 1871 an das Deutsche Reich abtreten?", ["Elsass-Lothringen", "Bayern", "Schlesien", "die Normandie"], 0,
   "Frankreich musste außerdem hohe Kriegsentschädigungen zahlen. Der Verlust schürte in Frankreich den Wunsch nach Revanche.")
mc("Was zeigt das bekannte Gemälde „Die Proklamierung des Deutschen Kaiserreiches“ von Anton von Werner?", ["Fürsten und Offiziere jubeln dem neuen Kaiser zu, Bismarck steht im Mittelpunkt.",
   "Arbeiter und Bauern feiern auf einem Marktplatz.", "Abgeordnete stimmen in einem Parlament ab.", "Frauen wählen den Kaiser."], 0,
   "Das Bild wurde später gemalt und mehrmals verändert. Es ist eine Inszenierung, die die Reichsgründung als Werk von Fürsten und Militär feiert.")
tf("Anton von Werners Gemälde der Kaiserproklamation zeigt die Szene genau so, wie sie sich wirklich abgespielt hat.", False,
   "Falsch. Historiengemälde sind Darstellungen mit einer Absicht. In der bekanntesten Fassung ist Bismarck z. B. in weißer Uniform hervorgehoben gemalt – er trug damals eine blaue.")
match("Ordne die Verfassungsorgane des Kaiserreichs zu.",
      [["Kaiser", "ernennt und entlässt den Reichskanzler, Oberbefehl über das Heer"], ["Reichskanzler", "leitet die Regierung, nur dem Kaiser verantwortlich"],
       ["Reichstag", "vom Volk gewähltes Parlament, beschließt Gesetze und Haushalt"], ["Bundesrat", "Vertretung der Fürsten und freien Städte"]],
      "Der Reichstag konnte den Kanzler nicht absetzen. Die Macht lag vor allem bei Kaiser und Kanzler.")
mc("Wer durfte im Kaiserreich den Reichstag wählen?", ["Männer ab 25 Jahren", "alle Bürger ab 18 Jahren", "nur Adlige", "nur Steuerzahler über 40"], 0,
   "Das Wahlrecht war allgemein, gleich und geheim – aber nur für Männer. Frauen durften erst ab 1918 wählen.")
tf("Im Kaiserreich konnte der Reichstag den Reichskanzler absetzen.", False,
   "Falsch. Nur der Kaiser konnte den Kanzler ernennen und entlassen. Das Parlament hatte deshalb begrenzte Macht.")
mc("Was war das Dreiklassenwahlrecht in Preußen?", ["Die Stimmen wurden nach Steuerzahlung gewichtet – Reiche hatten viel mehr Einfluss.",
   "Jeder hatte drei Stimmen.", "Es gab drei Kaiser.", "Nur drei Klassen einer Schule durften wählen."], 0,
   "Eine kleine Gruppe reicher Steuerzahler wählte genauso viele Wahlmänner wie die große Masse der Armen.")
short("Wie nennt man Bismarcks Konflikt mit der katholischen Kirche in den 1870er-Jahren?", ["Kulturkampf", "der Kulturkampf"],
      "Bismarck sah in den Katholiken und der Zentrumspartei eine Gefahr, weil sie auch dem Papst folgten.", "Kultur + Kampf.")
multi("Welche Maßnahmen gehörten zum Kulturkampf? (mehrere richtig)", ["Einführung der Zivilehe vor dem Standesamt",
      "staatliche Aufsicht über die Schulen", "Verbot des Jesuitenordens", "Verbot aller evangelischen Kirchen", "Abschaffung des Papstes"], [0, 1, 2],
      "Viele dieser Gesetze wurden später zurückgenommen. Die Zivilehe und die staatliche Schulaufsicht gibt es bis heute.")
short("Wie hieß das Gesetz von 1878, mit dem Bismarck die Sozialdemokratie bekämpfte?", ["Sozialistengesetz", "das Sozialistengesetz"],
      "Sozialdemokratische Vereine, Versammlungen und Zeitungen wurden verboten. Bei Wahlen durften die Sozialdemokraten aber antreten.")
tf("Trotz des Sozialistengesetzes gewann die Sozialdemokratie immer mehr Wählerstimmen.", True,
   "Richtig. Das Gesetz erreichte sein Ziel nicht. Es wurde 1890 nicht mehr verlängert.")
mc("Welche Doppelstrategie verfolgte Bismarck gegenüber der Arbeiterbewegung?", ["Er unterdrückte die Sozialdemokratie und führte zugleich Sozialversicherungen ein.",
   "Er unterstützte alle Streiks.", "Er gründete selbst die SPD.", "Er schaffte alle Fabriken ab."], 0,
   "Man nennt das „Zuckerbrot und Peitsche“: Die Arbeiter sollten mit dem Staat versöhnt und von der SPD weggeholt werden.")
order("Bringe Bismarcks Sozialversicherungen in die Reihenfolge ihrer Einführung.",
      ["Krankenversicherung", "Unfallversicherung", "Invaliditäts- und Altersversicherung"],
      "1883 – 1884 – 1889. Diese Versicherungen sind Grundlage unseres heutigen Sozialstaats.")
year("In welchem Jahr wurde die gesetzliche Krankenversicherung für Arbeiter eingeführt?", 1883,
     "Arbeiter und Arbeitgeber zahlten Beiträge. Bei Krankheit gab es ärztliche Hilfe und Krankengeld.")
mc("Warum gilt Bismarcks Sozialgesetzgebung als wichtiger Schritt?", ["Der Staat übernahm erstmals Verantwortung für die Absicherung der Arbeiter.",
   "Sie machte alle Arbeiter reich.", "Sie schaffte die Arbeit ab.", "Sie galt nur für Adlige."], 0,
   "Die Leistungen waren anfangs gering. Trotzdem war Deutschland damit Vorreiter in der Welt.")
mc("Was war ein Ziel von Bismarcks Außenpolitik nach 1871?", ["Frankreich isolieren und den Frieden durch Bündnisse sichern",
   "möglichst viele Kriege führen", "Frankreich erobern", "Russland angreifen"], 0,
   "Bismarck nannte Deutschland „saturiert“ (gesättigt): Es brauche kein neues Land mehr.")
match("Ordne Bismarcks Bündnisse zu.",
      [["Zweibund 1879", "Deutsches Reich und Österreich-Ungarn"], ["Dreibund 1882", "Deutsches Reich, Österreich-Ungarn und Italien"],
       ["Rückversicherungsvertrag 1887", "geheimer Vertrag mit Russland"]],
      "Mit diesem komplizierten Bündnissystem wollte Bismarck einen Zweifrontenkrieg verhindern.")
mc("Welche Rolle spielte Bismarck auf dem Berliner Kongress 1878?", ["Er vermittelte als „ehrlicher Makler“ zwischen den Großmächten.",
   "Er erklärte Russland den Krieg.", "Er wurde zum Kaiser gekrönt.", "Er trat zurück."], 0,
   "Es ging um die Lage auf dem Balkan nach einem Krieg zwischen Russland und dem Osmanischen Reich.")
short("Wie nennt man das Jahr 1888, in dem nacheinander drei Kaiser regierten?", ["Dreikaiserjahr", "das Dreikaiserjahr"],
      "Wilhelm I. starb, sein Sohn Friedrich III. regierte nur 99 Tage, dann folgte Wilhelm II.")
year("In welchem Jahr entließ Wilhelm II. Bismarck als Reichskanzler?", 1890,
     "Wilhelm II. wollte selbst regieren. Die britische Karikatur „Der Lotse geht von Bord“ zeigt den Abschied Bismarcks.")
mc("Was zeigt die berühmte Karikatur „Der Lotse geht von Bord“ (1890)?", ["Bismarck verlässt das „Staatsschiff“, während Wilhelm II. von oben zusieht.",
   "Bismarck wird Kapitän eines Kriegsschiffes.", "Wilhelm II. geht in Rente.", "Ein Schiff geht unter."], 0,
   "Der Lotse steht für den erfahrenen Bismarck. Die Karikatur fragt: Wer steuert nun das Schiff Deutschland sicher?")
mc("Was versteht man unter Militarismus im Kaiserreich?", ["Das Militär hatte ein sehr hohes Ansehen und prägte Denken und Alltag der Gesellschaft.",
   "Das Militär war abgeschafft.", "Soldaten durften nicht in der Öffentlichkeit auftreten.", "Nur Frauen dienten im Heer."], 0,
   "Uniformen genossen großen Respekt. Wer Reserveoffizier war, hatte besonderes Ansehen.")
short("Wie nennt man den Schuster Wilhelm Voigt, der 1906 in einer Hauptmannsuniform ein Rathaus besetzte?", ["Hauptmann von Köpenick", "der Hauptmann von Köpenick"],
      "Soldaten und Beamte gehorchten der Uniform ohne Nachfrage. Die Geschichte zeigt, wie stark der Gehorsam gegenüber dem Militär war.")
mc("Welches Denkmal in Thüringen erinnert an Kaiser Wilhelm I. und die Sage von Barbarossa?", ["das Kyffhäuserdenkmal", "das Hermannsdenkmal",
   "das Völkerschlachtdenkmal", "das Brandenburger Tor"], 0,
   "Es wurde 1890 bis 1896 gebaut. Es verbindet die Barbarossa-Sage mit dem neuen Kaiserreich: Wilhelm I. als Erfüller des alten Kaisertraums.")
match("Ordne die Nationaldenkmäler ihrem Thema zu.",
      [["Kyffhäuserdenkmal", "Barbarossa und Kaiser Wilhelm I."], ["Hermannsdenkmal", "Arminius und die Varusschlacht"],
       ["Völkerschlachtdenkmal", "Sieg über Napoleon 1813"], ["Niederwalddenkmal", "Germania am Rhein, Erinnerung an die Reichsgründung"]],
      "Nationaldenkmäler sollten das Nationalgefühl stärken. Sie sagen viel über die Zeit aus, in der sie gebaut wurden.")
mc("Welche Stellung hatten Juden rechtlich im Kaiserreich seit 1871?", ["Sie waren rechtlich gleichgestellte Staatsbürger.",
   "Sie durften nicht wählen.", "Sie durften nicht in Städten wohnen.", "Sie mussten das Land verlassen."], 0,
   "Die rechtliche Gleichstellung (Emanzipation) war erreicht. Im Alltag erlebten Juden aber Vorurteile und Ausgrenzung.")
tf("Im Kaiserreich verbreitete sich ein neuer Antisemitismus, der Juden als angebliche „Rasse“ ausgrenzte.", True,
   "Richtig. Ab etwa 1879 gründeten sich antisemitische Vereine und Parteien. Diese Judenfeindschaft war gefährlich und bereitete den Boden für spätere Verbrechen.")
mc("Was versteht man unter „Emanzipation der Juden“?", ["die rechtliche Gleichstellung von Juden mit den anderen Bürgern",
   "die Auswanderung aller Juden", "den Bau von Synagogen", "die Gründung jüdischer Schulen"], 0,
   "Die Emanzipation geschah schrittweise im 19. Jahrhundert, in Preußen z. B. mit dem Edikt von 1812.")
multi("Was zeigt den Fortschritt im Kaiserreich? (mehrere richtig)", ["Ausbau von Elektrizität und Straßenbahnen in den Städten",
      "weltweit führende Forschung in Chemie, Physik und Medizin", "Erfindung des Automobils durch Carl Benz", "Wahlrecht für Frauen",
      "Abschaffung des Militärs"], [0, 1, 2],
      "Frauenwahlrecht gab es erst ab 1918, das Militär war mächtiger denn je.")
match("Ordne die Forscher und Erfinder ihrer Leistung zu.",
      [["Robert Koch", "entdeckte den Erreger der Tuberkulose"], ["Wilhelm Conrad Röntgen", "entdeckte die nach ihm benannten Strahlen"],
       ["Carl Benz", "baute ein Automobil mit Benzinmotor"], ["Werner von Siemens", "Pionier der Elektrotechnik"]],
      "Deutsche Wissenschaft und Technik hatten um 1900 Weltruf.")
mc("Was zeigt die „Rückständigkeit“ des Kaiserreichs?", ["Frauen durften nicht wählen, und Adel und Militär hatten große Vorrechte.",
   "Es gab keine Eisenbahn.", "Niemand konnte lesen.", "Es gab keine Fabriken."], 0,
   "Wirtschaft und Technik waren sehr modern, die politische Ordnung blieb dagegen in vielem obrigkeitsstaatlich.")
cloze("Am 18. Januar ___ wurde im ___ von Versailles das Deutsche Kaiserreich ausgerufen. Erster Kaiser wurde ___.",
      [["1871"], ["Spiegelsaal"], ["Wilhelm I.", "Wilhelm I", "Wilhelm der Erste", "Wilhelm"]],
      "Reichskanzler wurde Otto von Bismarck.")
cloze("Bismarck bekämpfte die Sozialdemokratie mit dem ___. Gleichzeitig führte er 1883 die ___ ein.",
      [["Sozialistengesetz"], ["Krankenversicherung"]], "Diese Doppelstrategie nennt man „Zuckerbrot und Peitsche“.")
cloze("Der Reichskanzler war nur dem ___ verantwortlich, nicht dem ___.", [["Kaiser"], ["Reichstag", "Parlament"]],
      "Deshalb nennt man das Kaiserreich eine konstitutionelle Monarchie mit starker Stellung des Monarchen.")
mc("Welche Frau setzte sich im 19. Jahrhundert besonders für Bildung und Rechte von Frauen ein und gründete 1865 den Allgemeinen Deutschen Frauenverein?",
   ["Louise Otto-Peters", "Königin Luise", "Marie Antoinette", "Anna Amalia"], 0,
   "Die Frauenbewegung forderte Bildung, Berufstätigkeit und später das Wahlrecht für Frauen.")
free("Erkläre, warum man das Kaiserreich als Staat „zwischen Fortschritt und Rückständigkeit“ beschreibt. Nenne je ein Beispiel.",
     "Fortschritt: Industrie, Technik und Wissenschaft waren weltweit führend, es gab die Sozialversicherungen und Erfindungen wie das Auto. "
     "Rückständigkeit: Frauen durften nicht wählen, der Kaiser hatte viel Macht, das Parlament wenig, und Militär und Adel hatten Vorrechte.",
     ["Beispiel für Fortschritt", "Beispiel für Rückständigkeit"])
mc("Welche Partei vertrat im Kaiserreich vor allem die Katholiken?", ["das Zentrum", "die SPD", "die Konservativen", "die Grünen"], 0,
   "Das Zentrum wurde im Kulturkampf sogar stärker, weil die Katholiken zusammenhielten.", "Der Name klingt nach „Mitte“.")
short("Mit welchem Beinamen wird Otto von Bismarck oft bezeichnet? Der … Kanzler", ["Eiserne Kanzler", "eiserne", "Eiserner Kanzler", "eiserner"],
      "Der Beiname spielt auf seine harte Politik und seine Rede von „Eisen und Blut“ an.")
mc("Woran erinnerte im Kaiserreich der jährlich gefeierte Sedantag?", ["an den Sieg über Frankreich 1870 bei Sedan", "an die Reformation",
   "an den Sturm auf die Bastille", "an die Gründung Roms"], 0,
   "Am 2. September gab es Paraden und Schulfeiern. Der Tag sollte das Nationalgefühl stärken – und richtete sich gegen Frankreich.")

# ------------------------------------------------------------------ Imperialismus und Erster Weltkrieg
topic("imperialismus")
mc("Was versteht man unter Imperialismus?", ["das Streben von Staaten, ihre Herrschaft über andere Länder und Völker auszudehnen",
   "die Herrschaft eines Kaisers über ein kleines Land", "eine Kunstrichtung", "den Handel ohne Zölle"], 0,
   "Das Wort kommt vom lateinischen „imperium“ (Herrschaft, Reich). Die Zeit von etwa 1880 bis 1914 nennt man Zeitalter des Imperialismus.")
multi("Welche Motive hatten die europäischen Staaten für den Imperialismus? (mehrere richtig)", ["Rohstoffe und Absatzmärkte für die Industrie",
      "Macht und Ansehen als Großmacht", "Sendungsbewusstsein: der falsche Glaube, die eigene Kultur sei überlegen", "Schutz der Kolonien vor dem Klimawandel",
      "Wunsch der Kolonisierten nach europäischer Herrschaft"], [0, 1, 2],
      "Wirtschaftliche, politische und rassistische Motive wirkten zusammen. Die Menschen in den Kolonien wurden nicht gefragt.")
mc("Welcher Staat besaß um 1914 das größte Kolonialreich?", ["Großbritannien", "Deutschland", "Italien", "Belgien"], 0,
   "Man sagte, im britischen Weltreich gehe die Sonne nie unter. Indien galt als „Kronjuwel“.")
short("Wie hieß die Konferenz 1884/85 in Berlin, auf der die Großmächte Regeln für die Aufteilung Afrikas festlegten?", ["Kongokonferenz", "Berliner Konferenz", "Afrikakonferenz", "Berliner Kongokonferenz"],
      "Afrikanische Vertreter waren nicht eingeladen. Die Grenzen wurden oft mit dem Lineal auf der Karte gezogen.")
mc("Warum verlaufen viele Grenzen in Afrika schnurgerade?", ["Die Kolonialmächte zogen sie auf Landkarten, ohne Rücksicht auf Völker und Landschaften.",
   "Dort gibt es keine Berge und Flüsse.", "Die Afrikaner wollten gerade Grenzen.", "Die Grenzen folgen Eisenbahnlinien."], 0,
   "Völker wurden getrennt oder mit verfeindeten Gruppen zusammengelegt. Das führt bis heute zu Konflikten.")
match("Ordne die ehemaligen deutschen Kolonien dem heutigen Staat zu.",
      [["Deutsch-Südwestafrika", "Namibia"], ["Deutsch-Ostafrika", "vor allem Tansania"], ["Kamerun", "Kamerun"], ["Togo", "Togo und Teile Ghanas"]],
      "Deutschland erwarb seine Kolonien vor allem ab 1884. Nach dem Ersten Weltkrieg verlor es alle.")
year("In welchem Jahr erwarb das Deutsche Reich seine ersten Kolonien in Afrika?", 1884,
     "1884 stellte Bismarck Gebiete in Südwestafrika, Togo und Kamerun unter den „Schutz“ des Reiches.")
mc("Was geschah in Deutsch-Südwestafrika zwischen 1904 und 1908?", ["Deutsche Truppen schlugen Aufstände der Herero und Nama nieder und töteten dabei sehr viele Menschen.",
   "Die Herero gründeten einen eigenen Staat mit deutscher Hilfe.", "Es herrschte völliger Frieden.", "Deutschland gab die Kolonie freiwillig ab."], 0,
   "Viele Herero wurden in die Wüste getrieben, wo sie verdursteten. Die Bundesregierung hat diese Verbrechen 2021 als Völkermord anerkannt.")
tf("Die Bundesregierung hat die Verbrechen an den Herero und Nama als Völkermord anerkannt.", True,
   "Richtig. Das geschah 2021. Die Aufarbeitung der Kolonialgeschichte ist bis heute nicht abgeschlossen.")
short("Wie hieß der große Aufstand 1905 bis 1907 in Deutsch-Ostafrika gegen die Kolonialherrschaft?", ["Maji-Maji-Aufstand", "Maji Maji", "Maji-Maji"],
      "Die Aufständischen glaubten an ein Wasser („maji“), das sie vor Kugeln schützen sollte. Der Aufstand wurde brutal niedergeschlagen.")
multi("Welche Folgen hatte der Imperialismus für die Menschen in den Kolonien? (mehrere richtig)", ["Zwangsarbeit und Verlust von Land",
      "Zerstörung von Kulturen und Herrschaftsordnungen", "Gewalt bis hin zu Völkermord", "vollständige Gleichberechtigung mit den Europäern",
      "freie Wahlen in allen Kolonien"], [0, 1, 2],
      "Die Kolonialherren behandelten die Menschen nicht als gleichwertig. Folgen wirken teilweise bis heute nach.")
mc("Mit welcher falschen Behauptung rechtfertigten Europäer häufig ihre Kolonialherrschaft?", ["Sie seien anderen „Rassen“ überlegen und müssten sie „zivilisieren“.",
   "Die Kolonien hätten sie um Hilfe gebeten.", "Sie wollten den Menschen dort ihr Land schenken.", "Es gebe in Afrika keine Menschen."], 0,
   "Dieser Rassismus war falsch und diente dazu, Ausbeutung und Gewalt zu rechtfertigen.")
mc("Was meinte der Politiker Bernhard von Bülow 1897 mit dem Wunsch nach einem „Platz an der Sonne“?", ["Deutschland sollte auch Kolonien und Weltgeltung bekommen.",
   "Deutschland brauchte mehr Freibäder.", "Deutschland sollte nach Süden umziehen.", "Die Deutschen sollten mehr Urlaub machen."], 0,
   "Damit begann die „Weltpolitik“ unter Wilhelm II.: Deutschland wollte gleichrangig neben Großbritannien stehen.")
mc("Wie unterschied sich die Außenpolitik Wilhelms II. von der Bismarcks?", ["Wilhelm II. betrieb ehrgeizige „Weltpolitik“ und rüstete die Flotte auf, statt den Frieden durch Bündnisse abzusichern.",
   "Wilhelm II. löste das Heer auf.", "Es gab keinen Unterschied.", "Wilhelm II. verbündete sich eng mit Frankreich."], 0,
   "Der Rückversicherungsvertrag mit Russland wurde 1890 nicht verlängert. Russland näherte sich Frankreich an.")
mc("Warum verschlechterte sich das Verhältnis zwischen Deutschland und Großbritannien vor 1914?", ["Deutschland baute eine große Kriegsflotte, die Großbritanniens Vorherrschaft auf See bedrohte.",
   "Großbritannien wollte Deutschland erobern.", "Deutschland verkaufte keine Waren mehr.", "Großbritannien verbot die deutsche Sprache."], 0,
   "Es entstand ein Wettrüsten zur See. Der Flottenbau wurde von Admiral Tirpitz geplant.")
match("Ordne die Bündnisse vor dem Ersten Weltkrieg zu.",
      [["Dreibund", "Deutsches Reich, Österreich-Ungarn, Italien"], ["Triple Entente", "Frankreich, Großbritannien, Russland"]],
      "Italien wechselte 1915 die Seiten und kämpfte gegen seine früheren Verbündeten.")
mc("Warum nannte man den Balkan vor 1914 das „Pulverfass Europas“?", ["Dort trafen viele Völker, Nationalismus und Interessen der Großmächte aufeinander.",
   "Dort wurde Schießpulver erfunden.", "Dort gab es die meisten Fabriken.", "Dort lebten keine Menschen."], 0,
   "Österreich-Ungarn und Russland stritten um Einfluss. Serbien wollte alle Südslawen in einem Staat vereinen.")
year("In welchem Jahr begann der Erste Weltkrieg?", 1914,
     "Nach dem Attentat von Sarajevo im Juni 1914 führte die Julikrise Ende Juli und Anfang August 1914 zum Krieg.")
short("In welcher Stadt wurde am 28. Juni 1914 der österreichische Thronfolger Franz Ferdinand ermordet?", ["Sarajevo", "Sarajewo"],
      "Der Attentäter Gavrilo Princip gehörte zu einer serbisch-nationalistischen Gruppe.", "Hauptstadt des heutigen Bosnien-Herzegowina.")
mc("Was versteht man unter dem „Blankoscheck“ von 1914?", ["Deutschland sicherte Österreich-Ungarn bedingungslose Unterstützung gegen Serbien zu.",
   "Ein Scheck ohne Betrag für den Kaiser.", "England bezahlte Frankreichs Krieg.", "Russland verzichtete auf Krieg."], 0,
   "Mit dieser Zusage stärkte Deutschland Österreich-Ungarn den Rücken – das machte einen großen Krieg wahrscheinlicher.")
order("Bringe die Ereignisse vom Sommer 1914 in die richtige Reihenfolge.",
      ["Attentat von Sarajevo", "Österreich-Ungarn erklärt Serbien den Krieg", "Deutschland erklärt Russland den Krieg",
       "Deutsche Truppen marschieren in Belgien ein, Großbritannien tritt in den Krieg ein"],
      "28. Juni – 28. Juli – 1. August – 4. August 1914.")
multi("Welche Ursachen hatte der Erste Weltkrieg? (mehrere richtig)", ["Wettrüsten und Militarismus", "Nationalismus",
      "Bündnissysteme, die viele Staaten in den Krieg hineinzogen", "Rivalität der Großmächte um Kolonien und Einfluss", "die Französische Revolution"], [0, 1, 2, 3],
      "Das Attentat von Sarajevo war der Anlass, aber nicht die tiefere Ursache des Krieges.")
mc("Was ist der Unterschied zwischen Anlass und Ursache eines Krieges?", ["Der Anlass ist der Auslöser, die Ursachen sind die tieferen Gründe.",
   "Beides bedeutet dasselbe.", "Die Ursache ist immer ein Attentat.", "Der Anlass liegt immer Jahrzehnte zurück."], 0,
   "Beim Ersten Weltkrieg war das Attentat der Anlass. Nationalismus, Wettrüsten und Bündnisse waren Ursachen.")
mc("Was sah der deutsche Schlieffenplan vor?", ["Frankreich schnell über Belgien zu besiegen, um dann gegen Russland zu kämpfen",
   "zuerst England zu erobern", "nur auf See zu kämpfen", "sich hinter Festungen zu verteidigen"], 0,
   "Ein Zweifrontenkrieg sollte so vermieden werden. Der Plan scheiterte an der Marne im September 1914.")
mc("Wie veränderte sich der Krieg im Westen nach dem Herbst 1914?", ["Er wurde zum Stellungskrieg in Schützengräben.", "Er endete sofort.",
   "Er wurde nur noch mit Pferden geführt.", "Er verlagerte sich nach Amerika."], 0,
   "Von der Nordsee bis zur Schweiz zogen sich Grabensysteme. Jahrelang bewegte sich die Front kaum.")
tf("Viele Soldaten glaubten im August 1914, der Krieg werde bis Weihnachten vorbei sein.", True,
   "Richtig. Stattdessen dauerte er über vier Jahre.")
match("Ordne die neuen Waffen des Ersten Weltkriegs zu.",
      [["Maschinengewehr", "feuert sehr schnell viele Schüsse"], ["Giftgas", "chemische Waffe, die Lunge und Augen schädigt"],
       ["Panzer", "gepanzertes Kettenfahrzeug, erstmals 1916 eingesetzt"], ["U-Boot", "greift Schiffe unter Wasser an"], ["Flugzeug", "zur Aufklärung und für Luftangriffe"]],
      "Durch diese Technik wurde der Erste Weltkrieg zum ersten modernen, industriellen Krieg.")
short("Wie heißt die Stadt in Frankreich, um die 1916 monatelang mit gewaltigen Verlusten gekämpft wurde?", ["Verdun"],
      "Verdun steht für die „Materialschlacht“: Millionen Granaten verwüsteten das Land, ohne dass sich die Front stark verschob.", "Beginnt mit V.")
mc("Was bedeutet „Materialschlacht“?", ["Eine Schlacht, in der riesige Mengen an Munition und Waffen eingesetzt werden, um den Gegner zu zermürben.",
   "Eine Schlacht um Rohstofflager.", "Ein Kampf mit Holzschwertern.", "Ein Wettbewerb in Fabriken."], 0,
   "Der Mensch schien gegenüber der Technik kaum noch zu zählen.")
mc("Warum nennt man den Ersten Weltkrieg einen „modernen“ oder „totalen“ Krieg?", ["Ganze Gesellschaften, Industrie und neue Technik wurden in den Krieg einbezogen.",
   "Er wurde nur von Berufssoldaten geführt.", "Er dauerte nur wenige Tage.", "Es gab keine Fabriken."], 0,
   "Auch die „Heimatfront“ war wichtig: Frauen arbeiteten in Rüstungsfabriken, Lebensmittel wurden knapp.")
short("Wie nennt man den Hungerwinter 1916/17 in Deutschland, in dem viele Menschen fast nur noch eine bestimmte Rübe zu essen hatten?", ["Steckrübenwinter", "Kohlrübenwinter"],
      "Wegen der britischen Seeblockade und schlechter Ernten fehlten Lebensmittel. Steckrüben wurden zum Ersatz für Kartoffeln.")
tf("Während des Krieges arbeiteten viele Frauen in Fabriken und anderen Berufen, die vorher Männern vorbehalten waren.", True,
   "Richtig. Sie ersetzten die Männer, die an der Front waren – etwa als Straßenbahnschaffnerinnen oder in Munitionsfabriken.")
mc("Was sind Feldpostbriefe?", ["Briefe zwischen Soldaten an der Front und ihren Angehörigen zu Hause", "Befehle der Generäle",
   "Zeitungen der Regierung", "Briefe an den Kaiser"], 0,
   "Feldpostbriefe sind wichtige Quellen für die Erfahrungen einfacher Soldaten. Sie wurden aber teilweise kontrolliert (zensiert).")
mc("Warum muss man Feldpostbriefe als Quelle kritisch lesen?", ["Sie wurden teilweise zensiert, und viele Soldaten wollten ihre Familien nicht beunruhigen.",
   "Sie sind alle erfunden.", "Sie wurden erst 2000 geschrieben.", "Soldaten konnten nicht schreiben."], 0,
   "Was nicht im Brief steht, kann genauso wichtig sein wie das, was drinsteht.")
mc("Woran erinnern Kriegerdenkmäler, die es in vielen Thüringer Dörfern gibt?", ["an die gefallenen Soldaten aus dem Ort", "an die Gründung des Dorfes",
   "an Erfindungen", "an berühmte Dichter"], 0, "Oft stehen dort die Namen aller Gefallenen. Die Art der Gestaltung verrät, wie man damals an den Krieg erinnern wollte.")
year("In welchem Jahr traten die USA in den Ersten Weltkrieg ein?", 1917,
     "Im April 1917 erklärten die USA Deutschland den Krieg – auch wegen des uneingeschränkten U-Boot-Krieges.")
mc("Warum traten die USA 1917 in den Krieg ein?", ["Deutschland führte einen uneingeschränkten U-Boot-Krieg, bei dem auch amerikanische Schiffe versenkt wurden.",
   "Die USA wurden von Frankreich angegriffen.", "Die USA wollten Kolonien in Europa.", "Deutschland hatte die USA besetzt."], 0,
   "Dazu kam ein abgefangenes deutsches Telegramm, das Mexiko zum Krieg gegen die USA bewegen wollte.")
mc("Was geschah 1917 in Russland?", ["Der Zar wurde gestürzt, später übernahmen die Bolschewiki unter Lenin die Macht.",
   "Russland trat dem Dreibund bei.", "Russland eroberte Berlin.", "Napoleon zog nach Moskau."], 0,
   "Nach der Februarrevolution folgte im Herbst die Oktoberrevolution. Russland schied 1918 aus dem Krieg aus.")
mc("Warum gilt 1917 als „Epochenjahr“?", ["Die USA traten in den Krieg ein und in Russland begann mit der Revolution ein kommunistischer Staat.",
   "Der Krieg endete.", "Das Kaiserreich wurde gegründet.", "Die Reformation begann."], 0,
   "Mit den USA und der Sowjetunion traten zwei Mächte hervor, die das 20. Jahrhundert prägen sollten.")
short("Wie hieß der Anführer der Bolschewiki in der Russischen Revolution 1917?", ["Lenin", "Wladimir Lenin", "Wladimir Iljitsch Lenin"],
      "Lenin war mit deutscher Hilfe aus dem Schweizer Exil nach Russland gereist. Deutschland hoffte, Russland so aus dem Krieg zu drängen.")
year("In welchem Jahr endete der Erste Weltkrieg mit einem Waffenstillstand?", 1918,
     "Der Waffenstillstand wurde am 11. November 1918 in einem Eisenbahnwagen bei Compiègne unterzeichnet.")
tf("Kurz vor Kriegsende, am 9. November 1918, wurde in Deutschland die Republik ausgerufen.", True,
   "Richtig. Kaiser Wilhelm II. dankte ab und floh in die Niederlande. Das Kaiserreich war zu Ende.")
order("Bringe die Ereignisse von 1884 bis 1918 in die richtige Reihenfolge.",
      ["Kongokonferenz in Berlin", "Bismarcks Entlassung", "Aufstand der Herero und Nama", "Attentat von Sarajevo", "Kriegseintritt der USA", "Waffenstillstand von Compiègne"],
      "1884/85 – 1890 – 1904 – 1914 – 1917 – 1918.")
cloze("Am 28. Juni 1914 wurde der österreichische Thronfolger ___ in ___ ermordet.", [["Franz Ferdinand", "Erzherzog Franz Ferdinand"], ["Sarajevo", "Sarajewo"]],
      "Das Attentat war der Anlass für die Julikrise.")
cloze("Im Westen wurde der Krieg zum ___: Die Soldaten lagen in ___ einander gegenüber.", [["Stellungskrieg", "Grabenkrieg"], ["Schützengräben", "Gräben", "Schützengraben"]],
      "Zwischen den Gräben lag das „Niemandsland“.")
cloze("Der Erste Weltkrieg dauerte von ___ bis ___.", [["1914"], ["1918"]], "Über vier Jahre – viel länger, als 1914 fast alle erwartet hatten.")
mc("Welcher US-Präsident schlug 1918 „Vierzehn Punkte“ für einen gerechten Frieden vor?", ["Woodrow Wilson", "Abraham Lincoln", "George Washington", "Theodore Roosevelt"], 0,
   "Wilson forderte u. a. das Selbstbestimmungsrecht der Völker und einen Völkerbund.")
mc("Wie nennt man den Ersten Weltkrieg oft wegen seiner Folgen für das ganze 20. Jahrhundert?", ["„Urkatastrophe des 20. Jahrhunderts“",
   "„Krieg der Könige“", "„Hundertjähriger Krieg“", "„Kalter Krieg“"], 0,
   "Aus ihm gingen Revolutionen, neue Staaten und Konflikte hervor, die später zum Zweiten Weltkrieg beitrugen.")
free("Erkläre den Unterschied zwischen Anlass und Ursachen des Ersten Weltkriegs mit Beispielen.",
     "Der Anlass war das Attentat von Sarajevo auf den österreichischen Thronfolger am 28. Juni 1914. Die Ursachen lagen tiefer: "
     "Nationalismus, das Wettrüsten (z. B. der Flottenbau), die Bündnissysteme und die Konkurrenz der Großmächte um Kolonien.",
     ["Attentat von Sarajevo als Anlass genannt", "mindestens zwei Ursachen genannt"])


# ================================================================== Klasse 9 und 10
# ------------------------------------------------------------------ Zwischenkriegszeit (Klasse 9, LB I)
topic("zwischenkrieg")
mc("Welchen Zeitraum bezeichnet man als „Zwischenkriegszeit“?", ["1918 bis 1939", "1871 bis 1914", "1945 bis 1949", "1914 bis 1918"], 0,
   "Gemeint sind die gut 20 Jahre zwischen dem Ende des Ersten Weltkriegs 1918 und dem Beginn des Zweiten Weltkriegs 1939.",
   "Zwischen welchen beiden Kriegen?")
mc("Wie nennt man die Friedensverträge, die 1919/20 in Orten rund um Paris mit den Verlierern des Ersten Weltkriegs geschlossen wurden?",
   ["Pariser Vorortverträge", "Wiener Kongressakte", "Römische Verträge", "Westfälischer Frieden"], 0,
   "Die Verträge wurden in Schlössern bei Paris unterzeichnet, z. B. in Versailles, Saint-Germain und Trianon.",
   "Die Orte liegen am Rand von Paris.")
match("Ordne die Pariser Vorortverträge dem jeweiligen Verliererstaat zu.",
      [["Versailles", "Deutsches Reich"], ["Saint-Germain", "Österreich"], ["Trianon", "Ungarn"], ["Neuilly", "Bulgarien"],
       ["Sèvres", "Osmanisches Reich"]],
      "Jeder Verlierer bekam einen eigenen Vertrag. Die Verlierer durften an den Verhandlungen nicht teilnehmen.",
      "Versailles kennst du schon aus der Reichsgründung 1871.")
tf("Die besiegten Staaten verhandelten 1919 gleichberechtigt mit den Siegern über die Friedensverträge.", False,
   "Falsch. Die Sieger legten die Bedingungen fest. Deutschland durfte nur schriftlich Einwände erheben. Viele Deutsche sprachen deshalb von einem „Diktatfrieden“.", "Denke an den Begriff „Diktatfrieden“.")
mc("Welcher Grundsatz des US-Präsidenten Wilson sollte bei der Neuordnung Europas nach 1918 eine wichtige Rolle spielen?",
   ["das Selbstbestimmungsrecht der Völker", "das Gottesgnadentum der Könige", "das Recht des Stärkeren", "die Herrschaft der Kolonialmächte"], 0,
   "Jedes Volk sollte selbst über seinen Staat bestimmen dürfen. In der Praxis wurde der Grundsatz aber nicht überall angewandt, z. B. durften Österreich und Deutschland sich nicht zusammenschließen.",
   "Es steht in Wilsons „Vierzehn Punkten“.")
multi("Welche Staaten entstanden nach dem Ersten Weltkrieg neu oder wieder als unabhängige Staaten? (mehrere richtig)",
      ["Polen", "Tschechoslowakei", "Jugoslawien (zuerst Königreich der Serben, Kroaten und Slowenen)", "Frankreich", "Spanien"], [0, 1, 2],
      "Mit dem Zerfall Österreich-Ungarns, des Russischen und des Osmanischen Reiches entstanden in Mittel- und Osteuropa viele neue Staaten. Frankreich und Spanien gab es schon lange.",
      "Denke an Mittel- und Osteuropa.")
mc("Welcher Vielvölkerstaat zerfiel 1918 in mehrere Nationalstaaten?", ["Österreich-Ungarn", "Großbritannien", "die Schweiz", "Frankreich"], 0,
   "Aus Österreich-Ungarn gingen u. a. Österreich, Ungarn und die Tschechoslowakei hervor. Gebiete kamen auch an Polen, Rumänien, Italien und Jugoslawien.",
   "Er hatte einen Kaiser in Wien.")
multi("Welche Großreiche gingen infolge des Ersten Weltkriegs unter? (mehrere richtig)",
      ["Österreich-Ungarn", "das Osmanische Reich", "das Russische Zarenreich", "das Britische Weltreich", "die USA"], [0, 1, 2],
      "Das Zarenreich endete mit der Revolution 1917, Österreich-Ungarn 1918, das Osmanische Reich bis 1922. Großbritannien blieb Weltmacht.", "Welche Kaiser und Sultane verloren ihren Thron?")
tf("Polen war vor 1918 über 120 Jahre lang zwischen Russland, Preußen und Österreich aufgeteilt und kein eigener Staat.", True,
   "Richtig. Nach den Teilungen im 18. Jahrhundert gab es keinen polnischen Staat mehr. 1918 entstand Polen neu.", "Denke an die drei Teilungen Polens im 18. Jahrhundert.")
short("Wie hieß die internationale Organisation, die 1920 gegründet wurde, um Kriege durch Verhandlungen zu verhindern?",
      ["Völkerbund", "der Völkerbund"],
      "Der Völkerbund hatte seinen Sitz in Genf. Er war ein Vorläufer der heutigen Vereinten Nationen (UNO).", "Ein Bund der Völker.")
mc("In welcher Stadt hatte der Völkerbund seinen Sitz?", ["Genf", "New York", "Paris", "Berlin"], 0,
   "Der Völkerbund tagte in Genf in der Schweiz. Die heutige UNO hat ihren Hauptsitz dagegen in New York.", "Die Stadt liegt in der Schweiz.")
mc("Warum war der Völkerbund von Anfang an geschwächt?", ["Die USA traten ihm nie bei und er hatte keine eigenen Truppen.",
   "Er durfte keine Versammlungen abhalten.", "Nur Deutschland war Mitglied.", "Er wurde schon 1921 wieder aufgelöst."], 0,
   "Der US-Senat lehnte den Beitritt ab. Ohne Armee konnte der Völkerbund Angreifer kaum stoppen, z. B. Italien in Äthiopien 1935.", "Welches mächtige Land fehlte, und womit hätte man Angreifer stoppen können?")
match("Ordne die Begriffe zur Demokratie und Diktatur zu.",
      [["Gewaltenteilung", "Gesetzgebung, Regierung und Gerichte sind getrennt."], ["Pressefreiheit", "Zeitungen dürfen die Regierung kritisieren."],
       ["Einparteienstaat", "Nur eine Partei ist erlaubt."], ["Zensur", "Der Staat kontrolliert, was veröffentlicht wird."],
       ["Geheimpolizei", "überwacht und verfolgt Gegner der Regierung"]],
      "Die ersten beiden sind Kennzeichen einer Demokratie, die letzten drei typisch für eine Diktatur.", "Überlege bei jedem Begriff: Schützt er die Freiheit oder schränkt er sie ein?")
mc("Was ist ein Kennzeichen einer Demokratie?", ["freie, geheime Wahlen zwischen mehreren Parteien", "Herrschaft einer einzigen Partei",
   "Verbot von Kritik an der Regierung", "Gerichte, die der Regierung gehorchen müssen"], 0,
   "In einer Demokratie geht die Staatsgewalt vom Volk aus. Das Volk kann die Regierung in freien Wahlen abwählen.", "In einer Demokratie hat das Volk die Wahl.")
mc("Was ist eine Diktatur?", ["eine Herrschaft, in der eine Person oder Gruppe ohne Kontrolle durch Wahlen, Parlament und freie Gerichte regiert",
   "eine Regierung, die alle vier Jahre gewählt wird", "ein Staat ohne Regierung", "ein Bündnis mehrerer Staaten"], 0,
   "Das Wort kommt vom lateinischen „dictator“. In einer Diktatur fehlen Gewaltenteilung und gesicherte Grundrechte.",
   "Denke an das Gegenteil von Demokratie.")
mc("Was bedeutet „totalitär“?", ["Der Staat will alle Lebensbereiche der Menschen kontrollieren und sie nach seiner Ideologie formen.",
   "Der Staat ist besonders klein.", "Alle Bürger dürfen mitbestimmen.", "Der Staat mischt sich nie in das Leben der Menschen ein."], 0,
   "Totalitäre Diktaturen wollen nicht nur Gehorsam, sondern die „ganze“ (totale) Zustimmung: in Schule, Freizeit, Arbeit und Familie.",
   "Das Wort „total“ steckt darin.")
cloze("In einer Demokratie sind die drei Gewalten getrennt: die gesetzgebende Gewalt (___), die ausführende Gewalt (___) und die rechtsprechende Gewalt (Gerichte).",
      [["Parlament", "Legislative", "Volksvertretung"], ["Regierung", "Exekutive"]],
      "Die Gewaltenteilung geht auf Montesquieu zurück. Sie verhindert, dass eine Stelle die ganze Macht hat.",
      "Wer macht die Gesetze, wer führt sie aus?")
short("Wie hieß der Politiker, der ab 1922 in Italien an die Macht kam und eine faschistische Diktatur errichtete?",
      ["Mussolini", "Benito Mussolini"],
      "Benito Mussolini wurde 1922 Ministerpräsident. Er ließ sich „Duce“ (Führer) nennen.", "Vorname: Benito.")
year("In welchem Jahr fand der „Marsch auf Rom“ statt, nach dem Mussolini Regierungschef wurde?", 1922,
     "Im Oktober 1922 zogen faschistische Anhänger nach Rom. Der König gab nach und ernannte Mussolini zum Ministerpräsidenten.")
mc("Was bedeutet der Titel „Duce“, den Mussolini trug?", ["Führer", "König", "Kaiser", "Präsident"], 0,
   "Das italienische Wort kommt vom lateinischen „dux“ (Anführer). Hitler übernahm später den Titel „Führer“.", "Hitler trug einen gleichbedeutenden deutschen Titel.")
mc("Woher kommt der Begriff „Faschismus“?", ["vom lateinischen „fasces“, dem Rutenbündel mit Beil der römischen Amtsdiener",
   "vom Namen eines italienischen Königs", "vom englischen Wort „fast“", "von einer Stadt in Sizilien"], 0,
   "Das Rutenbündel stand im alten Rom für die Macht der Beamten. Mussolini nutzte es als Symbol für Einheit und Stärke.",
   "Es hat mit dem alten Rom zu tun.")
short("Wie wurden Mussolinis bewaffnete Anhänger nach der Farbe ihrer Kleidung genannt?", ["Schwarzhemden", "die Schwarzhemden", "Camicie nere"],
      "Die Schwarzhemden schüchterten politische Gegner mit Gewalt ein, besonders Sozialisten und Gewerkschafter.", "Welche Farbe hatten ihre Hemden?")
multi("Welche Merkmale kennzeichneten den italienischen Faschismus? (mehrere richtig)",
      ["Führerkult um Mussolini", "Verbot anderer Parteien", "Verherrlichung von Gewalt, Krieg und Nation", "freie Wahlen zwischen vielen Parteien",
       "unabhängige Presse"], [0, 1, 2],
      "Der Faschismus lehnte Demokratie, Liberalismus und Sozialismus ab und stellte die Nation über den einzelnen Menschen.", "Zwei Antworten beschreiben eine Demokratie.")
tf("Mussolini errichtete seine Diktatur nicht sofort 1922, sondern baute sie in den folgenden Jahren schrittweise aus.", True,
   "Richtig. Ab 1925/26 wurden andere Parteien verboten und die Presse zensiert. Der König blieb formal Staatsoberhaupt.")
mc("Welches Land überfiel das faschistische Italien 1935?", ["Abessinien (Äthiopien)", "Frankreich", "Spanien", "Schweden"], 0,
   "Italien führte einen brutalen Kolonialkrieg, auch mit Giftgas. Der Völkerbund verhängte nur schwache Strafmaßnahmen.",
   "Ein Land in Ostafrika.")
short("Wie hieß der Diktator, der ab Ende der 1920er-Jahre die Sowjetunion allein beherrschte?", ["Stalin", "Josef Stalin", "Josef Wissarionowitsch Stalin", "Joseph Stalin"],
      "Stalin setzte sich nach Lenins Tod 1924 im Machtkampf durch. Er herrschte bis zu seinem Tod 1953.", "Der Name bedeutet etwa „der Stählerne“.")
year("In welchem Jahr wurde die Sowjetunion (UdSSR) gegründet?", 1922,
     "Im Dezember 1922 schlossen sich Sowjetrussland und weitere Sowjetrepubliken zur Union der Sozialistischen Sowjetrepubliken zusammen.")
mc("Wofür steht die Abkürzung UdSSR?", ["Union der Sozialistischen Sowjetrepubliken", "Union der Staaten Südrusslands",
   "Unabhängiger deutsch-sowjetischer Staatsrat", "Union der sozialen Staaten Russlands"], 0,
   "„Sowjet“ ist das russische Wort für „Rat“. Die Sowjetunion bestand bis 1991.", "„Sowjet“ heißt „Rat“.")
mc("Was versteht man unter „Stalinismus“?", ["Stalins Herrschaftssystem mit Terror, Personenkult und totaler Kontrolle durch die Partei",
   "eine Kunstrichtung der 1920er-Jahre", "eine demokratische Reformbewegung", "die Wirtschaftspolitik der USA"], 0,
   "Merkmale waren u. a. Massenverhaftungen, Arbeitslager, Schauprozesse und die Verehrung Stalins als unfehlbarer Führer.", "Der Begriff ist nach einem Diktator benannt.")
short("Wie heißt das System von Straf- und Arbeitslagern in der Sowjetunion, in das Millionen Menschen verschleppt wurden?", ["Gulag", "GULag", "Gulag-System"],
      "Gulag ist die Abkürzung für die „Hauptverwaltung der Lager“. Viele Häftlinge starben an Hunger, Kälte und Zwangsarbeit.", "Fünf Buchstaben, beginnt mit G.")
mc("Was bedeutet „Kollektivierung der Landwirtschaft“ unter Stalin?", ["Bauern mussten ihr Land und Vieh in staatlich gelenkte Großbetriebe (Kolchosen) einbringen.",
   "Jeder Bauer bekam mehr eigenes Land.", "Die Landwirtschaft wurde abgeschafft.", "Bauern durften ihre Ernte frei verkaufen."], 0,
   "Die Zwangskollektivierung ab 1929 wurde mit Gewalt durchgesetzt. Sie führte zu schweren Hungersnöten, besonders 1932/33 in der Ukraine.", "„Kollektiv“ bedeutet Gemeinschaft.")
short("Wie hießen die landwirtschaftlichen Großbetriebe in der Sowjetunion, in die die Bauern gezwungen wurden?", ["Kolchosen", "Kolchose", "Kolchos"],
      "In der Kolchose gehörte das Land der Gemeinschaft, die Abgaben bestimmte aber der Staat. Daneben gab es staatliche Güter (Sowchosen).", "Beginnt mit „Kol…“.")
mc("Was waren die „Fünfjahrpläne“ in der Sowjetunion?", ["staatliche Pläne, die festlegten, was die Wirtschaft in fünf Jahren produzieren sollte",
   "Wahlperioden des Parlaments", "Schulreformen", "Verträge mit den USA"], 0,
   "Ab 1928 wurde vor allem die Schwerindustrie mit großer Härte aufgebaut. Man nennt das Planwirtschaft.")
mc("Was waren die „Schauprozesse“ der 1930er-Jahre in der Sowjetunion?", ["öffentliche Gerichtsverfahren, in denen Angeklagte unter Druck erfundene Verbrechen gestanden",
   "Theateraufführungen über die Revolution", "Kunstausstellungen", "Sportwettkämpfe"], 0,
   "Die Urteile standen vorher fest. Die Prozesse sollten Angst verbreiten und angebliche „Volksfeinde“ vorführen.", "Die Urteile standen schon vorher fest.")
tf("Unter Stalin wurden in der „Großen Säuberung“ (1936–1938) auch viele Kommunisten und Offiziere verhaftet und erschossen.", True,
   "Richtig. Der Terror richtete sich nicht nur gegen Gegner, sondern gegen jeden, den Stalin für gefährlich hielt – auch alte Weggefährten.")
mc("Was ist ein „Personenkult“?", ["die übertriebene Verehrung eines Herrschers, z. B. durch Bilder, Lieder und Denkmäler überall",
   "ein religiöses Fest", "ein Verein für Familienforschung", "ein Wahlverfahren"], 0,
   "Stalin wurde als weiser „Vater der Völker“ dargestellt. Auch Mussolini und Hitler ließen sich so verehren.", "Es geht um die Verehrung einer einzelnen Person.")
match("Ordne die Diktatoren ihrem Land zu.", [["Mussolini", "Italien"], ["Stalin", "Sowjetunion"], ["Hitler", "Deutschland"], ["Franco", "Spanien"]],
      "In der Zwischenkriegszeit wurden viele europäische Demokratien zu Diktaturen.")
multi("Welche Mittel nutzten Diktaturen der Zwischenkriegszeit, um ihre Herrschaft zu sichern? (mehrere richtig)",
      ["Propaganda in Zeitungen, Radio und auf Plakaten", "Terror durch Geheimpolizei und Lager", "Personenkult um den Führer",
       "unabhängige Gerichte", "Wahlen mit echter Auswahl"], [0, 1, 2],
      "Propaganda und Terror ergänzten sich: Die einen sollten überzeugt, die anderen eingeschüchtert werden.", "Zwei Antworten gehören zur Demokratie.")
mc("Was ist Propaganda?", ["die gezielte, einseitige Beeinflussung von Menschen, um sie für eine politische Idee zu gewinnen",
   "eine neutrale Nachricht", "eine wissenschaftliche Untersuchung", "ein Gesetzbuch"], 0,
   "Propaganda arbeitet mit Vereinfachungen, Feindbildern, Wiederholung und starken Gefühlen.", "Sie ist nicht neutral.")
order("In welcher Reihenfolge geht man bei der Analyse eines Propagandaplakats sinnvoll vor?",
      ["Plakat beschreiben (Bild, Text, Farben)", "Entstehung klären (Wer? Wann? Für wen?)", "Gestaltungsmittel und Botschaft deuten",
       "Wirkungsabsicht beurteilen"],
      "Erst genau hinsehen, dann den Zusammenhang klären, dann deuten und erst am Ende bewerten.", "Am Anfang steht das genaue Beschreiben.")
tf("Zeitgenössische Fotografien zeigen die Wirklichkeit immer neutral und vollständig.", False,
   "Falsch. Fotos können gestellt, ausgewählt oder nachträglich verändert sein. In der Sowjetunion wurden z. B. in Ungnade gefallene Personen aus Fotos entfernt.", "Wer wählt aus, was fotografiert wird?")
mc("Welches Land stieg nach dem Ersten Weltkrieg zur führenden Wirtschaftsmacht der Welt auf?", ["die USA", "Großbritannien", "Russland", "Österreich"], 0,
   "Die USA waren vom Krieg nicht zerstört worden. Europäische Staaten schuldeten ihnen viel Geld für Kriegskredite.")
mc("Warum gingen die USA wirtschaftlich gestärkt aus dem Ersten Weltkrieg hervor?", ["Sie hatten Waffen und Kredite an Europa geliefert und ihr Land war nicht zerstört.",
   "Sie hatten Kolonien in Afrika erobert.", "Sie bekamen Elsass-Lothringen.", "Sie hatten den ganzen Krieg allein gewonnen."], 0,
   "Aus einem Schuldnerland wurde ein Gläubigerland: Viele europäische Staaten waren nun bei den USA verschuldet.", "Wo wurde im Ersten Weltkrieg gekämpft – und wo nicht?")
short("Welcher amerikanische Unternehmer führte 1913 die Fließbandarbeit in der Autoproduktion ein?", ["Henry Ford", "Ford"],
      "Durch das Fließband wurde das „Model T“ so billig, dass sich auch Arbeiter ein Auto leisten konnten.", "Eine Automarke trägt bis heute seinen Namen.")
mc("Wie nennt man die 1920er-Jahre in den USA wegen des wirtschaftlichen Aufschwungs und des neuen Lebensstils?", ["„Roaring Twenties“", "„Dark Ages“",
   "„Gilded Cage“", "„Cold War“"], 0,
   "Jazz, Kino, Radio und Autos prägten den Alltag vieler Menschen. Der Aufschwung stand aber auf unsicheren Füßen.", "„roaring“ = brüllend, tosend.")
mc("Was war die „Prohibition“ in den USA (1920–1933)?", ["das Verbot von Herstellung und Verkauf alkoholischer Getränke", "ein Verbot von Autos",
   "das Wahlrecht für Frauen", "ein Einwanderungsgesetz"], 0,
   "Das Verbot förderte Schmuggel und organisierte Kriminalität. 1933 wurde es wieder aufgehoben.")
mc("Was geschah im Oktober 1929 an der New Yorker Börse?", ["Die Aktienkurse brachen dramatisch ein (Börsenkrach).", "Die Börse wurde gegründet.",
   "Alle Aktien stiegen auf das Doppelte.", "Die Börse wurde nach Europa verlegt."], 0,
   "Der Börsenkrach löste die Weltwirtschaftskrise aus. In Deutschland sprach man vom „Schwarzen Freitag“, weil die Nachricht wegen der Zeitverschiebung am Freitag ankam.", "Das Ereignis löste die Weltwirtschaftskrise aus.")
year("In welchem Jahr begann mit dem New Yorker Börsenkrach die Weltwirtschaftskrise?", 1929,
     "Banken brachen zusammen, Firmen gingen pleite, Millionen Menschen wurden arbeitslos – in den USA und in Europa.")
mc("Warum griff die Krise aus den USA schnell auf Deutschland über?", ["Amerikanische Banken forderten ihre kurzfristigen Kredite aus Deutschland zurück.",
   "Deutschland hatte den USA den Krieg erklärt.", "Die USA kauften deutsche Fabriken auf.", "Es gab keinen Handel zwischen beiden Ländern."], 0,
   "Die deutsche Wirtschaft war in den 1920er-Jahren stark von US-Krediten abhängig. Als diese fehlten, stürzte sie ab.", "Woher kam das Geld für den deutschen Aufschwung in den 1920er-Jahren?")
short("Wie hieß das Wirtschafts- und Sozialprogramm, mit dem US-Präsident Franklin D. Roosevelt ab 1933 die Krise bekämpfte?", ["New Deal", "der New Deal"],
      "Der Staat schuf Arbeit (z. B. Straßen- und Staudammbau), regulierte Banken und führte eine Sozialversicherung ein – die USA blieben dabei eine Demokratie.",
      "Zwei englische Wörter: „neue Verteilung (der Karten)“.")
tf("Die USA kehrten nach dem Ersten Weltkrieg zu einer Politik des Isolationismus zurück und mischten sich politisch kaum in Europa ein.", True,
   "Richtig. Die USA traten dem Völkerbund nicht bei. Wirtschaftlich blieben sie aber eng mit Europa verbunden.", "Die USA traten dem Völkerbund nicht bei.")
order("Bringe die Ereignisse der Zwischenkriegszeit in die richtige Reihenfolge.",
      ["Unterzeichnung des Versailler Vertrags", "Gründung des Völkerbunds", "Marsch auf Rom", "Börsenkrach in New York", "Beginn des New Deal"],
      "1919 – 1920 – 1922 – 1929 – 1933.", "Der Friedensvertrag steht am Anfang.")
cloze("Nach dem Ersten Weltkrieg entstand mit Polen, der ___ und Jugoslawien eine Reihe neuer Staaten. Zur Sicherung des Friedens wurde 1920 der ___ gegründet.",
      [["Tschechoslowakei", "CSR", "ČSR"], ["Völkerbund"]],
      "Viele der neuen Staaten hatten große Minderheiten. Das führte zu Spannungen.", "Ein Staat aus Tschechen und Slowaken; eine Organisation in Genf.")
cloze("In Italien errichtete ___ eine faschistische Diktatur, in der Sowjetunion herrschte ___.",
      [["Mussolini", "Benito Mussolini"], ["Stalin", "Josef Stalin", "Joseph Stalin"]],
      "Beide Diktaturen waren totalitär, hatten aber unterschiedliche Ideologien: Faschismus und Kommunismus.", "Der „Duce“ und der „Stählerne“.")
mc("Was unterscheidet die Ideologie des Faschismus von der des Kommunismus?", ["Der Faschismus stellt die Nation in den Mittelpunkt, der Kommunismus die klassenlose Gesellschaft.",
   "Beide sind demokratisch.", "Der Kommunismus verehrte den König.", "Es gibt keinen Unterschied in der Ideologie."], 0,
   "Trotz unterschiedlicher Ziele ähnelten sich die Herrschaftsmethoden: Einparteienstaat, Terror, Propaganda und Personenkult.", "Nation gegen Klasse.")
tf("In den 1930er-Jahren waren in Europa mehr Staaten Diktaturen als Demokratien.", True,
   "Richtig. Neben Italien, Deutschland und der Sowjetunion wurden u. a. auch Polen, Ungarn, Portugal und Spanien autoritär regiert. Demokratien blieben z. B. Großbritannien, Frankreich, die Schweiz und die skandinavischen Länder.")
free("Vergleiche Demokratie und Diktatur. Nenne je zwei Merkmale und erkläre einen wichtigen Unterschied.",
     "Demokratie: freie Wahlen, Gewaltenteilung, Grundrechte wie Meinungs- und Pressefreiheit, mehrere Parteien. Diktatur: eine Partei oder ein Führer, "
     "Zensur, Geheimpolizei, keine unabhängigen Gerichte. Wichtigster Unterschied: In der Demokratie kann das Volk die Regierung kontrollieren und abwählen, in der Diktatur nicht.",
     ["zwei Merkmale der Demokratie", "zwei Merkmale der Diktatur", "Unterschied erklärt (z. B. Kontrolle und Abwählbarkeit der Macht)"])

# ------------------------------------------------------------------ Weimarer Republik: Entstehung und Krisenjahre (Klasse 9, LB II)
topic("weimar")
mc("Womit begann im Herbst 1918 die Revolution in Deutschland?", ["mit dem Aufstand der Matrosen in Kiel", "mit dem Sturm auf die Bastille",
   "mit einem Generalstreik in München 1923", "mit der Kaiserkrönung in Versailles"], 0,
   "Die Matrosen weigerten sich, zu einer aussichtslosen letzten Seeschlacht auszulaufen. Von Kiel aus breitete sich die Revolution über ganz Deutschland aus.",
   "Es begann bei der Marine an der Ostsee.")
short("Wie heißen die Gremien, die im November 1918 in vielen Städten von Arbeitern und Soldaten gebildet wurden und die Macht übernahmen?",
      ["Arbeiter- und Soldatenräte", "Räte", "Arbeiterräte", "Soldatenräte", "Arbeiter und Soldatenräte"],
      "Die Räte übernahmen vielerorts die Verwaltung. Umstritten war, ob Deutschland eine Räterepublik oder eine parlamentarische Demokratie werden sollte.",
      "Auf Russisch heißen sie „Sowjets“.")
year("An welchem Tag im November 1918 wurde in Berlin die Republik ausgerufen? Gib nur die Tageszahl ein.", 9,
     "Am 9. November 1918 rief Philipp Scheidemann (SPD) vom Reichstag aus die Republik aus. Wenig später rief Karl Liebknecht eine „freie sozialistische Republik“ aus.",
     "Gib nur die Zahl des Tages ein.")
match("Ordne zu: Wer rief am 9. November 1918 was aus?",
      [["Philipp Scheidemann (SPD)", "die „deutsche Republik“ vom Balkon des Reichstags"], ["Karl Liebknecht (Spartakusbund)", "die „freie sozialistische Republik“ am Berliner Schloss"]],
      "Schon am ersten Tag zeigte sich der Streit: parlamentarische Demokratie oder Räterepublik nach russischem Vorbild?")
mc("Was geschah mit Kaiser Wilhelm II. im November 1918?", ["Seine Abdankung wurde verkündet und er ging ins Exil in die Niederlande.",
   "Er wurde zum Reichspräsidenten gewählt.", "Er führte die Armee in eine neue Offensive.", "Er blieb bis 1933 Kaiser."], 0,
   "Reichskanzler Max von Baden gab die Abdankung am 9. November bekannt. Wilhelm II. lebte bis 1941 in den Niederlanden.", "Er verließ Deutschland.")
short("Wie hieß der SPD-Politiker, der im November 1918 die Regierungsgeschäfte übernahm und 1919 erster Reichspräsident wurde?",
      ["Friedrich Ebert", "Ebert"],
      "Friedrich Ebert war gelernter Sattler. Er wollte Ordnung und eine gewählte Nationalversammlung statt einer Räterepublik.", "Vorname: Friedrich.")
mc("Wie hieß die Übergangsregierung aus SPD und USPD ab dem 10. November 1918?", ["Rat der Volksbeauftragten", "Reichsrat", "Bundesrat", "Politbüro"], 0,
   "Je drei Mitglieder von SPD und USPD bildeten den Rat. Vorsitzender war Friedrich Ebert.", "Die Mitglieder waren „Beauftragte des Volkes“.")
mc("Was vereinbarten Friedrich Ebert und General Groener am 10. November 1918?", ["Die Oberste Heeresleitung unterstützt die neue Regierung, die Regierung lässt die alten Offiziere im Amt.",
   "Das Heer wird sofort aufgelöst.", "Der Kaiser kehrt zurück.", "Deutschland wird eine Räterepublik."], 0,
   "Ebert sicherte sich so die Hilfe des Militärs gegen einen Umsturz von links. Die alten, oft republikfeindlichen Offiziere blieben aber in ihren Stellungen.", "Ebert brauchte die Hilfe des Militärs.")
match("Ordne die Ziele den politischen Richtungen von 1918/19 zu.",
      [["Mehrheits-SPD", "parlamentarische Demokratie mit gewählter Nationalversammlung"], ["Spartakusbund / KPD", "Räterepublik nach sowjetischem Vorbild"],
       ["Konservative und Monarchisten", "Rückkehr zur Monarchie"]],
      "Die Mehrheits-SPD setzte sich durch. Der Konflikt mit der radikalen Linken führte aber zu blutigen Kämpfen.")
mc("Was geschah im Januar 1919 in Berlin beim sogenannten Spartakusaufstand?", ["Linke Aufständische wurden von Regierungstruppen und Freikorps blutig niedergeschlagen.",
   "Der Kaiser wurde wieder eingesetzt.", "Die Nationalversammlung wurde gewählt und blieb friedlich.", "Frankreich besetzte Berlin."], 0,
   "Danach wurden Rosa Luxemburg und Karl Liebknecht von Freikorps-Offizieren ermordet.", "Das Ereignis ist nach dem Spartakusbund benannt.")
short("Wie hieß die bekannte Sozialistin, die im Januar 1919 zusammen mit Karl Liebknecht ermordet wurde?", ["Rosa Luxemburg", "Luxemburg"],
      "Rosa Luxemburg war Mitbegründerin der KPD. Sie hatte die Diktatur Lenins kritisiert: „Freiheit ist immer Freiheit der Andersdenkenden.“", "Vorname: Rosa.")
mc("Was waren die Freikorps?", ["Freiwilligenverbände aus ehemaligen Soldaten, oft republikfeindlich", "Parteien im Reichstag",
   "Gewerkschaften der Arbeiter", "Hilfsorganisationen für Kriegsversehrte"], 0,
   "Die Regierung setzte Freikorps gegen Aufstände ein. Viele ihrer Mitglieder lehnten die Demokratie aber selbst ab.", "Sie waren nicht Teil der regulären Armee.")
year("In welchem Jahr durften Frauen in Deutschland zum ersten Mal an einer landesweiten Wahl teilnehmen?", 1919,
     "Bei der Wahl zur Nationalversammlung am 19. Januar 1919 durften Frauen erstmals wählen und gewählt werden. Das Frauenwahlrecht war im November 1918 eingeführt worden.")
short("In welcher Thüringer Stadt tagte 1919 die Nationalversammlung, die der ersten deutschen Republik ihren Namen gab?", ["Weimar"],
      "Die Abgeordneten tagten im Nationaltheater in Weimar – fern vom unruhigen Berlin und in der Stadt von Goethe und Schiller.", "Die Stadt von Goethe und Schiller.")
mc("Warum tagte die Nationalversammlung 1919 in Weimar und nicht in Berlin?", ["In Berlin gab es Unruhen und Straßenkämpfe; Weimar stand zudem für die Kultur der Klassik.",
   "Berlin war von Frankreich besetzt.", "Weimar war die Hauptstadt Preußens.", "Der Kaiser lebte in Weimar."], 0,
   "Weimar galt als ruhiger und sicherer Ort. Der „Geist von Weimar“ sollte den Neuanfang prägen.", "Denke an Unruhen in der Hauptstadt.")
year("In welchem Jahr wurde aus mehreren kleinen Freistaaten das Land Thüringen gebildet?", 1920,
     "Am 1. Mai 1920 schlossen sich sieben thüringische Kleinstaaten zum Land Thüringen zusammen. Hauptstadt wurde Weimar.",
     "Gib nur die Jahreszahl ein. Es war kurz nach der Revolution.")
mc("Welche Stadt gehörte 1920 NICHT zum neuen Land Thüringen, sondern zur preußischen Provinz Sachsen?",
   ["Erfurt", "Weimar", "Gera", "Meiningen"], 0,
   "Erfurt war seit 1802/1815 preußisch. Erst 1945 kam es zu Thüringen und wurde 1950 Landeshauptstadt.", "Die heutige Landeshauptstadt.")
mc("Welcher Tag gilt als Datum der Weimarer Reichsverfassung (Verfassungstag)?", ["11. August 1919", "9. November 1918", "30. Januar 1933", "18. Januar 1871"], 0,
   "Reichspräsident Ebert unterzeichnete die Verfassung am 11. August 1919. Der Tag wurde in der Republik als Verfassungstag gefeiert.", "Der Tag liegt im Sommer 1919.")
match("Ordne die Verfassungsorgane der Weimarer Republik ihrer Aufgabe zu.",
      [["Reichstag", "vom Volk gewähltes Parlament, beschließt Gesetze"], ["Reichspräsident", "vom Volk direkt gewähltes Staatsoberhaupt mit großer Macht"],
       ["Reichskanzler", "leitet die Regierung, braucht das Vertrauen des Reichstags"], ["Reichsrat", "Vertretung der Länder"]],
      "Anders als im Kaiserreich war der Kanzler nun vom Vertrauen des Parlaments abhängig.", "Achte darauf, wer vom Volk gewählt wurde.")
short("Für wie viele Jahre wurde der Reichspräsident in der Weimarer Republik gewählt? (Zahl)", ["7", "sieben"],
      "Die lange Amtszeit und die direkte Wahl durch das Volk machten den Reichspräsidenten zu einer Art „Ersatzkaiser“.", "Mehr als bei einem Reichstag.")
mc("Was erlaubte der Artikel 48 der Weimarer Verfassung?", ["Der Reichspräsident konnte im Notfall ohne den Reichstag Notverordnungen erlassen und Grundrechte außer Kraft setzen.",
   "Der Reichstag konnte den Präsidenten absetzen.", "Frauen durften wählen.", "Die Länder durften eigene Armeen haben."], 0,
   "Der Artikel war für Krisen gedacht. Ab 1930 regierten die Kanzler fast nur noch mit Notverordnungen – das höhlte die Demokratie aus.",
   "Es geht um Notfälle.")
multi("Welche Bestimmungen der Weimarer Verfassung gelten heute als Schwächen? (mehrere richtig)",
      ["die große Macht des Reichspräsidenten durch Notverordnungen (Art. 48)", "das Recht des Präsidenten, den Reichstag aufzulösen",
       "ein Verhältniswahlrecht ohne Sperrklausel, das viele kleine Parteien ins Parlament brachte", "das Wahlrecht für Frauen", "die Garantie von Grundrechten"],
      [0, 1, 2],
      "Frauenwahlrecht und Grundrechte waren große Fortschritte. Die Väter und Mütter des Grundgesetzes zogen 1949 aus den Schwächen Lehren, z. B. mit der Fünf-Prozent-Hürde.", "Zwei Antworten waren klare Fortschritte.")
tf("Die Weimarer Verfassung enthielt einen Katalog von Grundrechten, z. B. Meinungsfreiheit und Gleichheit vor dem Gesetz.", True,
   "Richtig. Der zweite Hauptteil der Verfassung regelte die Grundrechte und Grundpflichten der Deutschen.")
cloze("In der Weimarer Republik durften alle Männer und ___ ab ___ Jahren wählen.", [["Frauen"], ["20", "zwanzig"]],
      "Im Kaiserreich durften nur Männer ab 25 Jahren den Reichstag wählen.", "Ein Fortschritt für die Hälfte der Bevölkerung.")
short("Wie heißt die SPD-Politikerin, die 1919 als erste Frau in einem deutschen Parlament eine Rede hielt?", ["Marie Juchacz", "Juchacz"],
      "Marie Juchacz gründete 1919 auch die Arbeiterwohlfahrt (AWO).", "Vorname: Marie.")
mc("Welche Parteien bildeten die „Weimarer Koalition“, die die Republik von Anfang an trug?", ["SPD, Zentrum und DDP", "KPD und NSDAP",
   "DNVP und NSDAP", "CDU und FDP"], 0,
   "Diese drei Parteien hatten 1919 eine große Mehrheit. Bereits 1920 verloren sie diese Mehrheit und gewannen sie nie wieder zurück.", "Die Parteien, die die Verfassung ausarbeiteten.")
year("In welchem Jahr wurde der Versailler Vertrag unterzeichnet?", 1919,
     "Am 28. Juni 1919 unterschrieben deutsche Vertreter im Spiegelsaal von Versailles – am selben Ort, an dem 1871 das Kaiserreich ausgerufen worden war.")
multi("Welche Bestimmungen enthielt der Versailler Vertrag für Deutschland? (mehrere richtig)",
      ["Abtretung von Elsass-Lothringen an Frankreich", "Begrenzung des Heeres auf 100 000 Mann", "Zahlung von Reparationen", "Verlust aller Kolonien",
       "Anschluss Österreichs an Deutschland"], [0, 1, 2, 3],
      "Ein Zusammenschluss mit Österreich wurde ausdrücklich verboten. Deutschland verlor rund ein Siebtel seines Gebiets.", "Eine Antwort wurde im Vertrag ausdrücklich verboten.")
mc("Was regelte der Artikel 231 des Versailler Vertrags?", ["Deutschland und seine Verbündeten wurden als Urheber des Krieges für alle Schäden verantwortlich gemacht.",
   "Deutschland durfte eine große Luftwaffe aufbauen.", "Deutschland wurde Mitglied im Völkerbund.", "Das Saargebiet kam an Deutschland zurück."], 0,
   "Viele Deutsche empfanden diesen „Kriegsschuldartikel“ als Demütigung. Er diente als Begründung für die Reparationen.", "Er wird auch „Kriegsschuldartikel“ genannt.")
short("Wie nennt man die Zahlungen, die Deutschland nach dem Versailler Vertrag für Kriegsschäden leisten musste?", ["Reparationen", "Reparationszahlungen", "Reparation"],
      "Die Höhe wurde 1921 auf 132 Milliarden Goldmark festgelegt und später mehrfach gesenkt.", "Das Wort kommt von „reparieren“ (wiederherstellen).")
match("Ordne die Gebiete zu, die Deutschland nach dem Versailler Vertrag abgeben oder unter fremde Verwaltung stellen musste.",
      [["Elsass-Lothringen", "an Frankreich"], ["Westpreußen und Posen", "größtenteils an Polen"], ["Saargebiet", "15 Jahre unter Verwaltung des Völkerbunds"],
       ["Danzig", "Freie Stadt unter dem Schutz des Völkerbunds"], ["Eupen-Malmedy", "an Belgien"]],
      "Durch den „Polnischen Korridor“ wurde Ostpreußen vom übrigen Reich getrennt.", "Elsass-Lothringen hatte Deutschland 1871 von Frankreich bekommen.")
mc("Was besagte die „Dolchstoßlegende“?", ["Das deutsche Heer sei „im Felde unbesiegt“ gewesen und von Revolutionären in der Heimat verraten worden.",
   "Ein Soldat habe den Kaiser erstochen.", "Frankreich habe Deutschland heimlich unterstützt.", "Der Krieg sei durch ein Messerduell entschieden worden."], 0,
   "Die Legende war falsch: Die Heeresleitung selbst hatte 1918 den Waffenstillstand gefordert, weil der Krieg militärisch verloren war. Die Lüge belastete die Demokratie schwer.",
   "Ein „Stoß in den Rücken“.")
tf("Die Dolchstoßlegende entsprach den Tatsachen, denn das deutsche Heer hätte den Krieg 1918 noch gewinnen können.", False,
   "Falsch. Die Oberste Heeresleitung um Hindenburg und Ludendorff hatte selbst erkannt, dass der Krieg verloren war, und auf einen Waffenstillstand gedrängt.")
mc("Warum belastete der Versailler Vertrag die junge Demokratie?", ["Viele Deutsche gaben den demokratischen Politikern, die ihn unterschreiben mussten, die Schuld daran.",
   "Er verbot alle Parteien.", "Er setzte den Kaiser wieder ein.", "Er hatte keine Folgen für Deutschland."], 0,
   "Rechte Gegner beschimpften die Politiker als „Novemberverbrecher“. Die Republik wurde so mit der Niederlage verbunden.", "Wer musste den Vertrag unterschreiben?")
short("Wie hieß der Putschversuch rechter Militärs und Freikorps im März 1920 in Berlin, der an einem Generalstreik scheiterte?", ["Kapp-Putsch", "Kapp Putsch", "Kapp-Lüttwitz-Putsch", "Kapputsch"],
      "Die Reichswehr weigerte sich, die Regierung zu schützen. Erst ein Generalstreik der Arbeiter und Beamten brachte den Putsch zum Scheitern.", "Benannt nach Wolfgang Kapp.")
mc("Welcher Außenminister wurde 1922 von Rechtsextremisten ermordet?", ["Walther Rathenau", "Gustav Stresemann", "Friedrich Ebert", "Otto von Bismarck"], 0,
   "Rathenau war Jude und hatte als Außenminister Verträge geschlossen. Rechte Terroristen hassten ihn. Hunderttausende demonstrierten danach für die Republik.",
   "Er war Jude und Industrieller.")
tf("In den ersten Jahren der Weimarer Republik gab es zahlreiche politische Morde, vor allem durch rechtsextreme Täter.", True,
   "Richtig. Opfer waren z. B. Matthias Erzberger (1921) und Walther Rathenau (1922). Viele rechte Täter wurden von den Gerichten milde bestraft.")
mc("Warum besetzten französische und belgische Truppen im Januar 1923 das Ruhrgebiet?", ["Deutschland war mit Reparationslieferungen (z. B. Kohle und Holz) im Rückstand.",
   "Deutschland hatte Frankreich angegriffen.", "Das Ruhrgebiet gehörte schon zu Frankreich.", "Sie wollten dort Kolonien gründen."], 0,
   "Frankreich wollte sich die Reparationen selbst holen. Die Reichsregierung rief zum „passiven Widerstand“ auf.", "Es ging um Reparationen.")
mc("Was bedeutete der „passive Widerstand“ im Ruhrgebiet 1923?", ["Die Arbeiter streikten und folgten den Anweisungen der Besatzer nicht; der Staat bezahlte sie weiter.",
   "Die Bevölkerung kämpfte mit Waffen gegen die Besatzer.", "Alle Deutschen verließen das Ruhrgebiet.", "Die Regierung trat zurück."], 0,
   "Um die Streikenden zu bezahlen, ließ die Regierung immer mehr Geld drucken. Das heizte die Inflation enorm an.", "„Passiv“ heißt: ohne Gewalt, durch Nichtstun.")
short("Wie nennt man die extreme Geldentwertung in Deutschland 1923, bei der Preise sich täglich vervielfachten?", ["Hyperinflation", "Inflation", "Hochinflation"],
      "Im November 1923 kostete ein US-Dollar über 4 Billionen Mark. Ersparnisse waren wertlos, Löhne wurden täglich ausgezahlt.", "„Inflation“ mit einer Vorsilbe.")
multi("Wer litt besonders unter der Inflation von 1923? (mehrere richtig)", ["Sparer, deren Ersparnisse wertlos wurden",
      "Rentner und Menschen mit festem Einkommen", "Arbeiter, deren Lohn bis zum Einkauf schon weniger wert war", "Menschen mit hohen Schulden in Mark",
      "Besitzer von Sachwerten wie Fabriken und Häusern"], [0, 1, 2],
      "Wer Schulden hatte oder Sachwerte besaß, konnte sogar profitieren. Viele Menschen aus dem Mittelstand verloren dagegen ihr Vertrauen in die Republik.", "Wer Geld gespart hatte, verlor es.")
mc("Was geschah am 8./9. November 1923 in München?", ["Hitler und Ludendorff versuchten einen Putsch, der von der Polizei gestoppt wurde.",
   "Die Republik wurde ausgerufen.", "Die Nationalversammlung tagte dort.", "Die Rentenmark wurde eingeführt."], 0,
   "Der Hitlerputsch scheiterte. Hitler wurde 1924 zu fünf Jahren Festungshaft verurteilt, kam aber schon nach wenigen Monaten Ende 1924 wieder frei. In der Haft schrieb er „Mein Kampf“.", "Ein Putschversuch in Bayern.")
short("Wie hieß die neue Währung, mit der die Inflation im November 1923 beendet wurde?", ["Rentenmark", "die Rentenmark"],
      "Für eine Rentenmark musste man eine Billion Papiermark geben. 1924 folgte die Reichsmark.", "„Rente“ + „Mark“.")
order("Bringe die Ereignisse von 1918 bis 1923 in die richtige Reihenfolge.",
      ["Matrosenaufstand in Kiel", "Ausrufung der Republik", "Wahl zur Nationalversammlung", "Unterzeichnung des Versailler Vertrags", "Kapp-Putsch",
       "Ruhrbesetzung", "Hitlerputsch in München"],
      "Nov. 1918 – Nov. 1918 – Jan. 1919 – Juni 1919 – März 1920 – Jan. 1923 – Nov. 1923.", "Die Revolution kam vor der Wahl.")
mc("Warum nennt man 1923 das „Krisenjahr“ der Weimarer Republik?", ["Ruhrbesetzung, Hyperinflation und Umsturzversuche von links und rechts trafen zusammen.",
   "In diesem Jahr endete die Republik.", "In diesem Jahr begann der Erste Weltkrieg.", "Die Wirtschaft wuchs so stark wie nie."], 0,
   "Trotzdem überstand die Republik das Jahr. Danach folgte eine Phase der Stabilisierung.", "Mehrere Krisen kamen auf einmal.")
cloze("Am 9. November 1918 rief ___ die Republik aus. Erster Reichspräsident wurde ___.",
      [["Philipp Scheidemann", "Scheidemann"], ["Friedrich Ebert", "Ebert"]],
      "Beide gehörten der SPD an.", "Beide waren SPD-Politiker.")
cloze("Der Versailler Vertrag verbot Deutschland die allgemeine ___. Auch eine eigene ___ zum Kampf in der Luft durfte es nicht haben.",
      [["Wehrpflicht"], ["Luftwaffe", "Luftstreitkräfte", "Luftstreitmacht"]],
      "Das Heer wurde auf 100 000 Berufssoldaten begrenzt. Panzer und U-Boote waren ebenfalls verboten.", "Pflicht zum Dienst in der Armee …")
mc("Auf wie viele Soldaten begrenzte der Versailler Vertrag das deutsche Heer?", ["100 000", "1 000 000", "10 000", "500 000"], 0,
   "Dazu kamen 15 000 Mann bei der Marine. Vor dem Krieg war das Heer schon in Friedenszeiten um ein Vielfaches größer gewesen.", "Eine Zahl mit fünf Nullen.")
mc("Was bedeutet der Ausdruck „Republik ohne Republikaner“?", ["Viele Menschen in Verwaltung, Justiz, Militär und Bevölkerung lehnten die Demokratie innerlich ab.",
   "Es gab keine Parteien.", "Die Republik hatte keinen Präsidenten.", "Alle Deutschen waren überzeugte Demokraten."], 0,
   "Beamte, Richter und Offiziere stammten oft noch aus dem Kaiserreich und sehnten die alte Ordnung zurück.", "Eine Republik braucht Menschen, die sie unterstützen.")
free("Erkläre, warum der Versailler Vertrag eine schwere Belastung für die Weimarer Republik war. Nenne mindestens zwei Bestimmungen.",
     "Bestimmungen: Gebietsabtretungen (z. B. Elsass-Lothringen), Reparationen, Begrenzung des Heeres auf 100 000 Mann, Kriegsschuldartikel 231. "
     "Belastung: Viele Deutsche empfanden den Vertrag als Demütigung („Diktatfrieden“) und gaben den demokratischen Politikern die Schuld. "
     "Rechte Gegner nutzten das mit der Dolchstoßlegende gegen die Republik; die Reparationen belasteten zudem die Wirtschaft.",
     ["mindestens zwei Bestimmungen genannt", "Folge für die Haltung zur Demokratie erklärt"])

# ------------------------------------------------------------------ Weimarer Republik: Goldene Zwanziger und Untergang (Klasse 9, LB II)
topic("weimarkrise")
mc("Wie nennt man die Jahre von etwa 1924 bis 1929, in denen sich die Weimarer Republik vorübergehend stabilisierte?", ["die „Goldenen Zwanziger“",
   "die „Gründerjahre“", "das „Krisenjahr“", "der „Vormärz“"], 0,
   "Nach der Inflation erholte sich die Wirtschaft, und in Kultur und Wissenschaft erlebte Deutschland eine Blütezeit.", "Ein Edelmetall steckt im Namen.")
short("Welcher Politiker war 1923 kurz Reichskanzler und danach bis 1929 Außenminister und gilt als wichtigster Außenpolitiker der Republik?",
      ["Gustav Stresemann", "Stresemann"],
      "Stresemann (DVP) beendete 1923 den passiven Widerstand und setzte auf Verständigung mit Frankreich.", "Vorname: Gustav.")
mc("Was regelte der Dawes-Plan von 1924?", ["Die Reparationen wurden an die Leistungsfähigkeit Deutschlands angepasst; dazu kamen Kredite aus den USA.",
   "Deutschland musste keine Reparationen mehr zahlen.", "Frankreich trat das Elsass an Deutschland ab.", "Deutschland durfte wieder ein großes Heer aufbauen."], 0,
   "Die jährlichen Zahlungen stiegen langsam an. Amerikanische Kredite kurbelten die deutsche Wirtschaft an – machten sie aber auch abhängig.",
   "Benannt nach einem amerikanischen Bankier.")
mc("Was erkannte Deutschland im Vertrag von Locarno 1925 an?", ["seine Westgrenze zu Frankreich und Belgien", "seine Ostgrenze zu Polen als endgültig",
   "die Monarchie in Großbritannien", "den Verlust aller Rechte im Völkerbund"], 0,
   "Deutschland verzichtete auf eine gewaltsame Änderung der Westgrenze. Die Ostgrenze zu Polen erkannte es dagegen nicht als endgültig an.",
   "Es ging um die Grenze zu Frankreich.")
year("In welchem Jahr wurde Deutschland in den Völkerbund aufgenommen?", 1926,
     "Mit der Aufnahme 1926 war Deutschland wieder als gleichberechtigte Großmacht anerkannt. 1933 trat das NS-Regime wieder aus.")
mc("Wofür erhielten Gustav Stresemann und der französische Außenminister Aristide Briand 1926 den Friedensnobelpreis?",
   ["für ihre Politik der Verständigung zwischen Deutschland und Frankreich", "für die Erfindung des Radios", "für den Bau des Bauhauses", "für die Beendigung der Inflation"], 0,
   "Nach Jahrhunderten der „Erbfeindschaft“ setzten beide auf Ausgleich. Stresemann starb 1929 – ein großer Verlust für die Republik.", "Es war der Friedensnobelpreis.")
tf("Gustav Stresemann starb im Oktober 1929, kurz vor Beginn der Weltwirtschaftskrise.", True,
   "Richtig. Viele Historiker sehen in seinem Tod einen schweren Verlust, weil er zu den wenigen Politikern gehörte, die über Parteigrenzen hinweg Ansehen hatten.")
short("Wie hieß die Kunst- und Designschule, die 1919 in Weimar gegründet wurde und weltberühmt ist?", ["Bauhaus", "das Bauhaus", "Staatliches Bauhaus"],
      "Gründer war der Architekt Walter Gropius. 1925 zog das Bauhaus nach Dessau, 1932 nach Berlin; 1933 löste es sich unter dem Druck der Nationalsozialisten auf.",
      "Ein Haus zum Bauen …")
mc("Was war typisch für den Stil des Bauhauses?", ["schlichte, klare Formen, die zweckmäßig und für viele erschwinglich sein sollten",
   "verschnörkelte Verzierungen wie im Barock", "Fachwerkhäuser im mittelalterlichen Stil", "goldene Kuppeln und Säulen"], 0,
   "Leitsatz war: Die Form folgt der Funktion. Viele Möbel und Häuser von heute sind davon beeinflusst.", "„Form folgt Funktion.“")
mc("Warum musste das Bauhaus 1925 Weimar verlassen?", ["Die neue rechtsgerichtete Thüringer Landesregierung kürzte ihm die Mittel.",
   "Das Gebäude war abgebrannt.", "Die Lehrer wollten nach Amerika.", "Der Kaiser hatte es verboten."], 0,
   "Konservative und völkische Kreise lehnten die moderne Kunst ab. Die Stadt Dessau nahm das Bauhaus auf.", "Moderne Kunst war bei rechten Politikern unbeliebt.")
match("Ordne die Neuerungen der „Goldenen Zwanziger“ zu.",
      [["Rundfunk", "ab 1923 erste regelmäßige Radiosendungen in Deutschland"], ["Kino", "Stummfilme, ab 1929 auch Tonfilme"],
       ["„Neue Frau“", "berufstätig, selbstbewusst, mit Bubikopf"], ["Jazz und Charleston", "neue Musik und Tänze aus Amerika"]],
      "Vor allem in Berlin entstand eine lebendige Großstadtkultur. Auf dem Land änderte sich das Leben viel langsamer.", "Vieles davon kam aus Amerika oder war ganz neu.")
tf("Die „Goldenen Zwanziger“ waren für alle Deutschen eine Zeit des Wohlstands.", False,
   "Falsch. Die Arbeitslosigkeit blieb relativ hoch, viele Bauern waren verschuldet, und der Aufschwung hing stark von amerikanischen Krediten ab.", "Denke an Bauern, Arbeitslose und die US-Kredite.")
mc("Welcher Film des Regisseurs Fritz Lang (1927) zeigt eine Großstadt der Zukunft und gilt als Klassiker?", ["Metropolis", "Casablanca", "Titanic", "Der blaue Engel"], 0,
   "Der Stummfilm zeigt eine Stadt, in der Reiche oben und Arbeiter unten leben. Er gehört heute zum Weltdokumentenerbe der UNESCO.", "Das Wort bedeutet „Großstadt“.")
multi("Welche Fortschritte brachte die Weimarer Republik? (mehrere richtig)", ["Wahlrecht für Frauen", "Achtstundentag in vielen Bereichen",
      "Arbeitslosenversicherung ab 1927", "Abschaffung aller Steuern", "Verbot von Gewerkschaften"], [0, 1, 2],
      "Die Republik baute den Sozialstaat aus. Das zeigt: Sie hatte durchaus Chancen und Leistungen.", "Zwei Antworten waren keine Fortschritte.")
mc("Welcher Politiker wurde 1925 nach dem Tod Friedrich Eberts zum Reichspräsidenten gewählt?", ["Paul von Hindenburg", "Gustav Stresemann",
   "Adolf Hitler", "Heinrich Brüning"], 0,
   "Hindenburg war im Ersten Weltkrieg Chef der Obersten Heeresleitung gewesen. Er war Monarchist und kein überzeugter Demokrat.", "Ein Generalfeldmarschall.")
year("In welchem Jahr begann die Weltwirtschaftskrise, die Deutschland besonders hart traf?", 1929,
     "Nach dem New Yorker Börsenkrach im Oktober 1929 zogen US-Banken ihre Kredite aus Deutschland ab. Firmen gingen pleite, die Arbeitslosigkeit stieg rasant.")
mc("Wie viele Menschen waren in Deutschland Anfang 1932 offiziell arbeitslos?", ["über 6 Millionen", "etwa 100 000", "etwa 500 000", "über 30 Millionen"], 0,
   "Dazu kamen viele, die nicht gemeldet waren oder nur kurz arbeiten durften. Not und Verzweiflung trieben viele Menschen zu radikalen Parteien.",
   "Es war eine Zahl in Millionen.")
mc("Woran zerbrach im März 1930 die letzte Regierung mit einer Mehrheit im Reichstag (Große Koalition unter Hermann Müller)?",
   ["am Streit über die Finanzierung der Arbeitslosenversicherung", "am Streit über die Kolonien", "an einem Krieg mit Polen", "an der Frage der Monarchie"], 0,
   "Die Parteien konnten sich nicht einigen, ob die Beiträge erhöht oder die Leistungen gekürzt werden sollten. Danach gab es keine parlamentarische Mehrheitsregierung mehr.", "Es ging um Geld für Arbeitslose.")
short("Wie nennt man die Regierungen ab 1930, die nicht mehr vom Reichstag getragen wurden, sondern sich auf den Reichspräsidenten und Notverordnungen stützten?",
      ["Präsidialkabinette", "Präsidialkabinett", "Präsidialregierungen", "Präsidialregierung"],
      "Die Kanzler Brüning, Papen und Schleicher regierten mit Notverordnungen nach Artikel 48. Der Reichstag verlor an Bedeutung.", "Sie hingen vom Präsidenten ab.")
match("Ordne die Reichskanzler der Endphase der Republik in ihrer Amtszeit zu.",
      [["Heinrich Brüning", "1930 bis 1932, harte Sparpolitik"], ["Franz von Papen", "1932, „Kabinett der Barone“"], ["Kurt von Schleicher", "Dezember 1932 bis Januar 1933"],
       ["Adolf Hitler", "ab 30. Januar 1933"]],
      "Innerhalb von weniger als drei Jahren regierten vier Kanzler – Zeichen der tiefen Krise.", "Brüning kam zuerst, Hitler zuletzt.")
mc("Welche Politik verfolgte Reichskanzler Brüning in der Weltwirtschaftskrise?", ["eine strenge Sparpolitik mit Kürzungen von Löhnen, Gehältern und Sozialleistungen",
   "hohe Staatsausgaben für neue Arbeitsplätze", "die Einführung des Euro", "die Verstaatlichung aller Fabriken"], 0,
   "Brüning wollte u. a. zeigen, dass Deutschland die Reparationen nicht zahlen kann. Die Sparpolitik verschärfte aber die Not – man nannte ihn den „Hungerkanzler“.", "Man nannte ihn „Hungerkanzler“.")
order("Bringe die Ergebnisse der NSDAP bei Reichstagswahlen in die zeitliche Reihenfolge.",
      ["Mai 1928: 2,6 %", "September 1930: 18,3 %", "Juli 1932: 37,3 %", "November 1932: 33,1 %"],
      "Mit der Wirtschaftskrise stieg die NSDAP von einer Splitterpartei zur stärksten Partei auf. Im November 1932 verlor sie wieder Stimmen.",
      "Vor der Krise war die NSDAP eine kleine Partei.")
tf("Die NSDAP erreichte bei einer freien Reichstagswahl nie die absolute Mehrheit.", True,
   "Richtig. Ihr bestes Ergebnis in einer freien Wahl waren 37,3 % im Juli 1932. Hitler kam nicht durch einen Wahlsieg, sondern durch die Ernennung durch Hindenburg an die Macht.", "Das beste Ergebnis lag bei 37,3 %.")
mc("In welchem Land der Weimarer Republik war 1930 erstmals ein Nationalsozialist Minister in einer Landesregierung?", ["Thüringen", "Bayern", "Hamburg", "Preußen"], 0,
   "Wilhelm Frick wurde 1930 in Thüringen Innen- und Volksbildungsminister. Er nutzte das Amt, um Schulen und Polizei im Sinne der NSDAP zu beeinflussen.",
   "Unser Bundesland.")
short("Wie hieß der Nationalsozialist, der 1930 in Thüringen Innen- und Volksbildungsminister wurde?", ["Wilhelm Frick", "Frick"],
      "Frick war 1933 bis 1943 Reichsinnenminister und wurde 1946 in Nürnberg als Hauptkriegsverbrecher verurteilt und hingerichtet.", "Vorname: Wilhelm.")
mc("Warum wählten in der Weltwirtschaftskrise immer mehr Menschen radikale Parteien wie NSDAP und KPD?", ["Sie hatten das Vertrauen in die Demokratie verloren und hofften auf einfache Lösungen.",
   "Die anderen Parteien waren verboten.", "Es gab nur noch diese beiden Parteien.", "Sie wurden dafür bezahlt."], 0,
   "Massenarbeitslosigkeit, Angst vor dem Abstieg und ständige Neuwahlen ließen viele an der Republik zweifeln.")
multi("Welche Parteien lehnten die Weimarer Demokratie grundsätzlich ab? (mehrere richtig)", ["NSDAP", "KPD", "DNVP (in großen Teilen)", "SPD", "DDP"], [0, 1, 2],
      "SPD und DDP gehörten zu den Stützen der Republik. NSDAP und KPD wollten sie beseitigen, die DNVP strebte eine autoritäre Ordnung an.",
      "Wer gehörte zur Weimarer Koalition?")
mc("Was war die SA?", ["die paramilitärische Kampftruppe der NSDAP, die politische Gegner einschüchterte und angriff",
   "die Armee der Weimarer Republik", "eine Gewerkschaft", "eine Partei der Mitte"], 0,
   "SA steht für „Sturmabteilung“. Saalschlachten und Straßenkämpfe mit Kommunisten gehörten zum Alltag der späten Republik.", "„Sturmabteilung“.")
mc("Wer gewann die Reichspräsidentenwahl 1932 gegen Adolf Hitler?", ["Paul von Hindenburg", "Ernst Thälmann", "Gustav Stresemann", "Friedrich Ebert"], 0,
   "Hindenburg wurde im zweiten Wahlgang wiedergewählt – auch mit den Stimmen von SPD-Anhängern, die Hitler verhindern wollten.", "Er war schon seit 1925 Reichspräsident.")
year("In welchem Jahr ernannte Reichspräsident Hindenburg Adolf Hitler zum Reichskanzler?", 1933,
     "Am 30. Januar 1933 wurde Hitler Reichskanzler einer Koalitionsregierung aus NSDAP und DNVP.")
mc("Warum ernannte Hindenburg Hitler im Januar 1933 zum Reichskanzler?", ["Konservative Berater glaubten, Hitler „einrahmen“ und für ihre Ziele benutzen zu können.",
   "Die NSDAP hatte die absolute Mehrheit gewonnen.", "Hitler war vom Volk direkt zum Kanzler gewählt worden.", "Das Ausland hatte es verlangt."], 0,
   "Franz von Papen meinte, man habe sich Hitler „engagiert“. Diese Fehleinschätzung hatte katastrophale Folgen.", "Konservative Politiker glaubten, Hitler kontrollieren zu können.")
multi("Welche Ursachen trugen zum Scheitern der Weimarer Republik bei? (mehrere richtig)",
      ["die Belastung durch den Versailler Vertrag und die Dolchstoßlegende", "die Weltwirtschaftskrise mit Massenarbeitslosigkeit",
       "Schwächen der Verfassung wie die Notverordnungen nach Artikel 48", "viele Gegner der Demokratie in Militär, Justiz und Verwaltung",
       "das Frauenwahlrecht"], [0, 1, 2, 3],
      "Historiker betonen, dass mehrere Ursachen zusammenwirkten. Das Scheitern war nicht unvermeidlich – es gab Handlungsspielräume.", "Eine Antwort war ein Fortschritt, keine Ursache.")
match("Ordne die Ursachen für das Scheitern der Weimarer Republik dem passenden Bereich zu.",
      [["Weltwirtschaftskrise", "wirtschaftliche Ursache"], ["Artikel 48", "verfassungsrechtliche Ursache"], ["Dolchstoßlegende", "geistig-ideologische Ursache"],
       ["Versailler Vertrag", "außenpolitische Belastung"]],
      "Wer Ursachen ordnet, kann besser erklären und abwägen, welche besonders schwer wogen.")
mc("Was sagt man über die Justiz der Weimarer Republik, wenn man sie als „auf dem rechten Auge blind“ bezeichnet?",
   ["Rechte Gewalttäter wurden oft milde, linke dagegen hart bestraft.", "Die Richter waren alle Kommunisten.", "Es gab keine Gerichte.", "Richter durften nur rechts sitzen."], 0,
   "Statistiken der 1920er-Jahre zeigen, dass Morde von rechts meist viel milder bestraft wurden als Taten von links.", "Gemeint ist eine ungleiche Behandlung.")
cloze("Ab 1930 regierten die Reichskanzler mit ___ des Reichspräsidenten nach Artikel ___ der Verfassung.",
      [["Notverordnungen", "Notverordnung"], ["48"]],
      "So wurde der Reichstag immer mehr ausgeschaltet – schon vor 1933.", "Die Zahl kennst du schon.")
cloze("Die Wirtschaftskrise begann 1929 mit dem Börsenkrach in ___. In Deutschland waren 1932 über ___ Millionen Menschen arbeitslos.",
      [["New York", "New York City"], ["6", "sechs"]],
      "Die Krise erfasste die ganze Welt, Deutschland aber besonders stark.", "Eine Stadt in den USA; eine einstellige Zahl.")
cloze("Am 30. Januar ___ ernannte Reichspräsident ___ Adolf Hitler zum Reichskanzler.",
      [["1933"], ["Hindenburg", "Paul von Hindenburg"]],
      "Die Nationalsozialisten nannten das „Machtergreifung“, heute spricht man oft von „Machtübertragung“ oder „Machtübergabe“.", "Das Jahr der „Machtübertragung“; der Reichspräsident.")
mc("Warum sprechen viele Historiker heute eher von „Machtübertragung“ statt von „Machtergreifung“?",
   ["Hitler wurde von Hindenburg legal zum Kanzler ernannt; konservative Eliten halfen ihm an die Macht.",
    "Hitler hatte Berlin mit Waffengewalt erobert.", "Die Wähler hatten Hitler direkt zum Kanzler gewählt.", "Der Begriff „Machtergreifung“ ist zu lang."], 0,
   "„Machtergreifung“ war ein Propagandabegriff der NSDAP. Er verschleiert die Verantwortung derer, die Hitler den Weg geebnet haben.",
   "Wer hat Hitler ernannt?")
mc("Was zeigt eine Statistik der Reichstagswahlen von 1919 bis 1932 vor allem?", ["Die Parteien der Mitte verloren, die republikfeindlichen Parteien am Rand gewannen.",
   "Die Weimarer Koalition wurde immer stärker.", "Es gab bei allen Wahlen die gleichen Ergebnisse.", "Nur noch eine Partei trat an."], 0,
   "Man spricht von einer „Polarisierung“: Die Wähler wanderten zu den Rändern, eine stabile Mehrheit für die Demokratie fehlte.", "Denke an die Wahlergebnisse von NSDAP und KPD.")
mc("Welche Quelle eignet sich besonders, um die politische Stimmung in der Weimarer Republik zu untersuchen?", ["Wahlplakate der Parteien",
   "ein Kochbuch aus dem Mittelalter", "eine römische Münze", "ein heutiger Spielfilm über Dinosaurier"], 0,
   "Wahlplakate zeigen Feindbilder, Versprechen und Ängste. Man muss sie aber als Werbung einer Partei kritisch lesen.")
tf("Karikaturen sind neutrale Abbildungen der Wirklichkeit.", False,
   "Falsch. Karikaturen übertreiben bewusst und vertreten eine Meinung. Man muss Zeichner, Zeitung und Entstehungszeit berücksichtigen.", "Karikaturen übertreiben.")
order("Bringe die Ereignisse von 1924 bis 1933 in die richtige Reihenfolge.",
      ["Dawes-Plan", "Vertrag von Locarno", "Aufnahme in den Völkerbund", "Börsenkrach in New York", "Bruch der Großen Koalition", "Ernennung Hitlers zum Reichskanzler"],
      "1924 – 1925 – 1926 – 1929 – 1930 – 1933.", "Die Phase der Stabilisierung kommt vor der Krise.")
mc("Welcher Plan von 1929 legte die Reparationen neu fest und wurde von rechten Parteien mit einer großen Kampagne bekämpft?", ["der Young-Plan", "der Dawes-Plan", "der Marshallplan", "der Schlieffenplan"], 0,
   "Der Young-Plan senkte die Zahlungen, sie sollten aber bis 1988 laufen. Die Kampagne dagegen machte Hitler in ganz Deutschland bekannt.",
   "Benannt nach dem Amerikaner Owen D. Young.")
mc("Welcher deutsche Physiker erhielt 1921 den Nobelpreis und lebte in den 1920er-Jahren in Berlin?", ["Albert Einstein", "Robert Koch", "Wilhelm Röntgen", "Isaac Newton"], 0,
   "Einstein war Jude und Pazifist. 1933 kehrte er von einer Reise in die USA nicht mehr nach Deutschland zurück.", "Berühmt für die Relativitätstheorie.")
tf("Die Weimarer Republik hatte keinerlei Chancen und war von Anfang an zum Scheitern verurteilt.", False,
   "Falsch. Diese Sicht ist zu einfach. Die Republik überstand die Krisen bis 1923, brachte Frauenwahlrecht, Sozialstaat und kulturelle Blüte. Ihr Ende war das Ergebnis von Entscheidungen, nicht Schicksal.", "Denke an Frauenwahlrecht, Sozialstaat und Kultur.")
short("Welcher Kommunist trat 1932 ebenfalls bei der Reichspräsidentenwahl an und führte die KPD?", ["Ernst Thälmann", "Thälmann"],
      "Thälmann wurde 1933 verhaftet und 1944 im KZ Buchenwald ermordet. In der DDR wurde er später als Held verehrt.", "Vorname: Ernst.")
mc("Wie veränderte sich die Zahl der Sitzungstage des Reichstags zwischen 1930 und 1932?", ["Sie ging stark zurück, während die Zahl der Notverordnungen stieg.",
   "Sie stieg stark an.", "Sie blieb genau gleich.", "Der Reichstag tagte täglich."], 0,
   "1932 trat der Reichstag nur noch an wenigen Tagen zusammen. Regiert wurde mit Notverordnungen – die parlamentarische Demokratie war schon vor 1933 ausgehöhlt.",
   "Wer regierte in dieser Zeit wirklich?")
tf("In der späten Weimarer Republik wurde der Reichstag mehrmals vorzeitig aufgelöst, sodass es 1932 zwei Reichstagswahlen gab.", True,
   "Richtig. Im Juli und im November 1932 wurde gewählt. Die vielen Wahlkämpfe heizten die Stimmung und die Gewalt auf der Straße weiter an.",
   "Denke an die Wahlergebnisse der NSDAP von 1932.")
mc("Was war ein Ziel von Stresemanns Außenpolitik?", ["die Revision des Versailler Vertrags auf friedlichem Weg durch Verhandlungen",
   "ein schneller Krieg gegen Frankreich", "der Austritt aus allen Verträgen", "die Rückkehr des Kaisers"], 0,
   "Stresemann wollte Deutschland schrittweise wieder zu einer gleichberechtigten Macht machen – durch Verständigung statt Gewalt.",
   "Er erhielt dafür den Friedensnobelpreis.")
free("Diskutiere: Woran ist die Weimarer Republik vor allem gescheitert? Nenne mindestens drei Ursachen und begründe, welche du für besonders wichtig hältst.",
     "Ursachen: Belastungen durch Versailler Vertrag und Dolchstoßlegende; Weltwirtschaftskrise mit über 6 Millionen Arbeitslosen; Schwächen der Verfassung "
     "(Art. 48, Präsident mit großer Macht, Splitterparteien); demokratiefeindliche Eliten in Justiz, Militär und Verwaltung; Radikalisierung durch NSDAP und KPD; "
     "Entscheidungen Hindenburgs und konservativer Berater. Gewichtung mit Begründung, z. B. dass die Krise allein nicht reichte, sondern Hitler bewusst an die Macht gebracht wurde.",
     ["mindestens drei Ursachen genannt", "eine Ursache begründet gewichtet"])

# ------------------------------------------------------------------ NS-Diktatur: Errichtung, Ideologie, Propaganda, Terror (Klasse 9, LB III)
topic("nsdiktatur")
mc("Was geschah in der Nacht vom 27. auf den 28. Februar 1933 in Berlin?", ["Das Reichstagsgebäude brannte.", "Die Berliner Mauer wurde gebaut.",
   "Hitler wurde zum Kaiser gekrönt.", "Die Olympischen Spiele wurden eröffnet."], 0,
   "Die Nationalsozialisten behaupteten sofort, die Kommunisten steckten dahinter, und nutzten den Brand, um ihre Gegner zu verfolgen.",
   "Ein Feuer in einem berühmten Gebäude.")
mc("Was bewirkte die „Reichstagsbrandverordnung“ vom 28. Februar 1933?", ["Wichtige Grundrechte wie Meinungs-, Presse- und Versammlungsfreiheit wurden außer Kraft gesetzt.",
   "Der Reichstag wurde neu aufgebaut.", "Die Feuerwehr erhielt mehr Geld.", "Alle politischen Gefangenen wurden freigelassen."], 0,
   "Die Verordnung „zum Schutz von Volk und Staat“ erlaubte Verhaftungen ohne Gerichtsverfahren. Sie galt bis 1945 und war eine Grundlage des NS-Terrors.",
   "Es ging um die Grundrechte.")
short("Wie heißt das Gesetz vom März 1933, mit dem der Reichstag der Regierung Hitler erlaubte, Gesetze ohne das Parlament zu erlassen?",
      ["Ermächtigungsgesetz", "das Ermächtigungsgesetz", "Gesetz zur Behebung der Not von Volk und Reich"],
      "Damit entmachtete sich das Parlament selbst. Die Regierung durfte nun sogar Gesetze beschließen, die von der Verfassung abwichen.", "Die Regierung wurde „ermächtigt“.")
mc("Welche Partei stimmte im Reichstag als einzige anwesende Partei gegen das Ermächtigungsgesetz?", ["SPD", "Zentrum", "DNVP", "NSDAP"], 0,
   "Die KPD-Abgeordneten waren bereits verhaftet oder geflohen. Der SPD-Vorsitzende Otto Wels sagte: „Freiheit und Leben kann man uns nehmen, die Ehre nicht.“ (Rede vom 23. März 1933)",
   "Die älteste Partei Deutschlands.")
tf("Bei der Abstimmung über das Ermächtigungsgesetz standen bewaffnete SA- und SS-Männer im und vor dem Sitzungssaal.", True,
   "Richtig. Die Abgeordneten wurden eingeschüchtert. Die Abstimmung war daher alles andere als frei.", "Wie frei konnten die Abgeordneten entscheiden?")
short("Mit welchem Begriff bezeichneten die Nationalsozialisten die Ausrichtung aller Länder, Verbände und Organisationen auf die NS-Ideologie?",
      ["Gleichschaltung", "die Gleichschaltung"],
      "Länder, Gewerkschaften, Parteien, Vereine und Medien wurden aufgelöst oder unter Kontrolle der NSDAP gebracht.", "Alles wurde „gleich geschaltet“.")
multi("Welche Maßnahmen gehörten 1933 zur Gleichschaltung? (mehrere richtig)", ["Zerschlagung der Gewerkschaften am 2. Mai 1933",
      "Verbot bzw. Selbstauflösung aller anderen Parteien", "Einsetzung von Reichsstatthaltern in den Ländern", "Einführung freier Wahlen",
      "Gründung unabhängiger Zeitungen"], [0, 1, 2],
      "Ab Juli 1933 war die NSDAP die einzige erlaubte Partei. Deutschland war ein Einparteienstaat.", "Zwei Antworten passen zu einer Demokratie.")
mc("Was ersetzte die Gewerkschaften nach ihrer Zerschlagung 1933?", ["die Deutsche Arbeitsfront (DAF)", "der Deutsche Gewerkschaftsbund (DGB)",
   "die SPD", "der Völkerbund"], 0,
   "In der DAF waren Arbeitgeber und Arbeitnehmer zusammengefasst. Streiks waren verboten, Löhne legte der Staat fest.", "Eine „Front“ für alle Arbeitenden.")
year("In welchem Jahr fanden in vielen deutschen Universitätsstädten öffentliche Bücherverbrennungen statt?", 1933,
     "Am 10. Mai 1933 verbrannten Studenten Bücher jüdischer, politisch linker und anderer unerwünschter Autoren, z. B. von Heinrich Heine, Erich Kästner und Kurt Tucholsky.")
mc("Welcher Satz Heinrich Heines aus dem Jahr 1821 wird oft im Zusammenhang mit den Bücherverbrennungen zitiert?",
   ["„Dort, wo man Bücher verbrennt, verbrennt man auch am Ende Menschen.“", "„Ich denke, also bin ich.“", "„Wissen ist Macht.“", "„Der Mensch ist frei geboren.“"], 0,
   "Der Satz stammt aus Heines Drama „Almansor“ (1821). Er wirkt heute wie eine Vorahnung der NS-Verbrechen.", "Es geht um Bücher und Menschen.")
mc("Was geschah am 30. Juni 1934 („Röhm-Putsch“)?", ["Hitler ließ die Führung der SA und weitere Gegner ohne Gerichtsverfahren ermorden.",
   "Die SA übernahm die Regierung.", "Die Reichswehr wurde aufgelöst.", "Hitler trat zurück."], 0,
   "Hitler schaltete den SA-Chef Ernst Röhm als möglichen Rivalen aus und gewann so die Unterstützung der Reichswehr. Die Morde wurden nachträglich für „rechtens“ erklärt.", "Es ging gegen die eigene SA.")
mc("Was änderte sich nach dem Tod Hindenburgs im August 1934?", ["Hitler vereinte die Ämter des Reichspräsidenten und Reichskanzlers als „Führer und Reichskanzler“.",
   "Es fanden freie Wahlen statt.", "Der Kaiser kehrte zurück.", "Die Weimarer Verfassung wurde wieder voll gültig."], 0,
   "Die Soldaten mussten nun einen Eid auf Hitler persönlich schwören, nicht mehr auf die Verfassung.", "Zwei Ämter wurden zu einem.")
order("Bringe die Schritte zur Errichtung der NS-Diktatur in die richtige Reihenfolge.",
      ["Ernennung Hitlers zum Reichskanzler", "Reichstagsbrandverordnung", "Ermächtigungsgesetz", "Zerschlagung der Gewerkschaften",
       "Verbot neuer Parteien", "Morde an der SA-Führung", "Hitler wird „Führer und Reichskanzler“"],
      "30.1.1933 – 28.2.1933 – 23./24.3.1933 – 2.5.1933 – 14.7.1933 – 30.6.1934 – 2.8.1934.", "Innerhalb von nur 18 Monaten war die Diktatur errichtet.")
match("Ordne die Begriffe der NS-Ideologie zu.",
      [["Volksgemeinschaft", "angeblich geschlossene Gemeinschaft aller „arischen“ Deutschen, aus der andere ausgeschlossen wurden"],
       ["Führerprinzip", "Alle Macht geht vom Führer aus, Befehle gelten von oben nach unten."],
       ["Lebensraum im Osten", "Ziel, Gebiete in Osteuropa zu erobern und zu besiedeln"],
       ["Antisemitismus", "Hass und Feindschaft gegen Jüdinnen und Juden"]],
      "Die NS-Ideologie war rassistisch, antidemokratisch und auf Krieg ausgerichtet.", "Lies die Begriffe genau – sie verraten oft schon die Bedeutung.")
mc("Worauf beruhte die NS-„Rassenlehre“?", ["auf der falschen und unwissenschaftlichen Behauptung, Menschen gehörten unterschiedlich wertvollen „Rassen“ an",
   "auf Forschungsergebnissen, die heute noch gelten", "auf dem Grundgesetz", "auf der Idee der Gleichheit aller Menschen"], 0,
   "Die Wissenschaft hat klar gezeigt: Es gibt keine menschlichen „Rassen“. Die Lehre diente nur dazu, Ausgrenzung und Mord zu rechtfertigen.", "Die Wissenschaft kennt keine menschlichen „Rassen“.")
tf("Die Nationalsozialisten lehnten Demokratie, Parlamentarismus und Gleichberechtigung aller Menschen ab.", True,
   "Richtig. An die Stelle von Wahlen und Gewaltenteilung trat das Führerprinzip.", "Denke an das Führerprinzip.")
short("Wie hieß der Minister für „Volksaufklärung und Propaganda“ im NS-Staat?", ["Joseph Goebbels", "Goebbels", "Josef Goebbels"],
      "Goebbels kontrollierte Presse, Rundfunk, Film und Kultur. Er setzte die Medien gezielt zur Beeinflussung ein.", "Vorname: Joseph.")
mc("Was war der „Volksempfänger“?", ["ein billiges Radio, mit dem möglichst viele Menschen die NS-Propaganda hören sollten",
   "ein Briefkasten für Beschwerden", "ein Bahnhof in Berlin", "ein Wahlzettel"], 0,
   "Das Gerät konnte vor allem deutsche Sender empfangen. Ab 1939 war das Hören ausländischer Sender verboten und wurde hart bestraft.",
   "Ein Gerät für zu Hause.")
multi("Welche Mittel nutzte die NS-Propaganda? (mehrere richtig)", ["Rundfunk und Wochenschau im Kino", "Massenveranstaltungen wie die Reichsparteitage in Nürnberg",
      "Plakate mit Feindbildern", "Führerkult um Hitler", "freie, kritische Zeitungen"], [0, 1, 2, 3],
      "Kritische Zeitungen gab es nicht mehr: Die Presse war gleichgeschaltet und zensiert.", "Eine Antwort gab es im NS-Staat nicht mehr.")
mc("Warum nutzten die Nationalsozialisten die Olympischen Spiele 1936 in Berlin für ihre Propaganda?", ["Sie wollten der Welt ein friedliches, weltoffenes Deutschland vorspielen.",
   "Sie wollten den Sport abschaffen.", "Sie wollten zeigen, dass jüdische Sportler bevorzugt werden.", "Sie hatten keine Propaganda-Absichten."], 0,
   "Während der Spiele wurden z. B. antisemitische Schilder vorübergehend entfernt. Danach ging die Verfolgung verschärft weiter.", "Die Welt schaute nach Berlin.")
short("Wie hieß die Geheime Staatspolizei des NS-Staates (Abkürzung)?", ["Gestapo"],
      "Die Gestapo konnte Menschen ohne Gerichtsurteil festnehmen und in Konzentrationslager bringen. Viele Verhaftungen gingen auf Denunziationen aus der Bevölkerung zurück.",
      "Ge-Sta-Po.")
mc("Was war die SS?", ["eine Organisation der NSDAP, die Polizei, Konzentrationslager und später Vernichtungslager kontrollierte",
   "die Armee der Weimarer Republik", "eine Jugendorganisation", "eine Gewerkschaft"], 0,
   "SS steht für „Schutzstaffel“. Unter Heinrich Himmler wurde sie zum wichtigsten Instrument des Terrors.", "„Schutzstaffel“.")
mc("Was ist eine Denunziation?", ["die Anzeige eines Mitmenschen bei den Behörden, oft aus niedrigen Beweggründen", "eine Abstimmung im Parlament",
   "ein Gerichtsurteil", "eine Propagandarede"], 0,
   "Der Terror funktionierte auch, weil Nachbarn, Kollegen oder Bekannte andere anzeigten. Die Angst davor sorgte für Schweigen.", "Jemand verrät einen anderen.")
short("Wie hießen die Lager, in denen die Nationalsozialisten politische Gegner und andere Verfolgte ab 1933 ohne Gerichtsurteil einsperrten (Abkürzung KZ)?",
      ["Konzentrationslager", "Konzentrationslagern", "KZ", "KZs"],
      "Eines der ersten großen Lager war Dachau bei München (März 1933). Häftlinge wurden gequält, mussten Zwangsarbeit leisten, viele wurden ermordet.", "KZ = K… lager.")
mc("Wo befand sich das Konzentrationslager Buchenwald, das 1937 errichtet wurde?", ["auf dem Ettersberg bei Weimar", "bei München", "in Berlin-Mitte",
   "in Hamburg am Hafen"], 0,
   "In Buchenwald waren bis 1945 rund 280 000 Menschen inhaftiert, Zehntausende kamen um. Heute ist es eine Gedenkstätte – ein wichtiger Erinnerungsort in Thüringen.",
   "Ganz in der Nähe der Stadt von Goethe und Schiller.")
mc("Welche Organisation sollte alle Jungen im NS-Staat erfassen?", ["die Hitlerjugend (HJ)", "die Freie Deutsche Jugend (FDJ)", "die Pfadfinder", "der Sportverein"], 0,
   "Ab 1936 war die HJ „Staatsjugend“, ab 1939 wurde die Mitgliedschaft Pflicht. Jüngere Jungen kamen ins „Deutsche Jungvolk“.", "Sie trug Hitlers Namen.")
short("Wie hieß die Organisation für Mädchen im NS-Staat? (Abkürzung)", ["BDM", "Bund Deutscher Mädel"],
      "Im Bund Deutscher Mädel sollten Mädchen zu gesunden, gehorsamen künftigen Müttern erzogen werden.", "Bund Deutscher …")
mc("Welches Frauenbild verbreiteten die Nationalsozialisten?", ["Frauen sollten vor allem Mütter vieler Kinder sein und sich um Haushalt und Familie kümmern.",
   "Frauen sollten gleichberechtigt Politikerinnen werden.", "Frauen sollten keine Kinder bekommen.", "Frauen sollten Offizierinnen werden."], 0,
   "Für vier oder mehr Kinder gab es das „Mutterkreuz“. Im Krieg wurden Frauen trotzdem in großer Zahl als Arbeitskräfte gebraucht.", "Denke an das „Mutterkreuz“.")
mc("Warum sank die Arbeitslosigkeit nach 1933 schnell?", ["vor allem durch Aufrüstung, Staatsaufträge, Arbeitsdienst und die Wehrpflicht – finanziert mit hohen Schulden",
   "weil die Weltwirtschaftskrise in Deutschland nie stattgefunden hatte", "weil alle Fabriken geschlossen wurden", "weil Frauen mehr arbeiten sollten"], 0,
   "Der Aufschwung beruhte auf Rüstung und Schulden. Er sollte den Krieg vorbereiten. Frauen und Juden wurden zudem aus der Statistik verdrängt.", "Womit bereitete das Regime den Krieg vor?")
mc("Was war das Ziel des „Vierjahresplans“ von 1936?", ["Wirtschaft und Armee sollten in vier Jahren kriegsbereit sein.", "die Abschaffung der Steuern in vier Jahren",
   "der Bau von vier neuen Städten", "die Einführung der Demokratie"], 0,
   "Hermann Göring leitete den Plan. Deutschland sollte von Rohstoffimporten unabhängig werden.", "Wofür brauchte man eine starke Rüstungsindustrie?")
tf("Die Reichsautobahnen wurden vor allem gebaut, um die Arbeitslosigkeit zu beseitigen; sie waren der Hauptgrund für den Rückgang der Arbeitslosigkeit.", False,
   "Falsch. Das ist ein verbreiteter Mythos. Im Autobahnbau arbeiteten vergleichsweise wenige Menschen. Entscheidend waren die Aufrüstung und andere Staatsaufträge.", "Es ist ein verbreiteter Mythos.")
mc("Was war „Kraft durch Freude“ (KdF)?", ["eine NS-Organisation, die Urlaubsreisen, Ausflüge und Freizeit für Arbeiter organisierte",
   "ein Sportverein für Profis", "eine Widerstandsgruppe", "ein Gesetz gegen Arbeitslosigkeit"], 0,
   "Billige Reisen sollten die Arbeiter für das Regime gewinnen. Auch die Freizeit wurde so kontrolliert.", "Es ging um Freizeit und Urlaub.")
tf("Viele Menschen, die für den „KdF-Wagen“ (den späteren VW Käfer) sparten, bekamen bis 1945 nie ein Auto.", True,
   "Richtig. Das Werk produzierte im Krieg Militärfahrzeuge. Das gesparte Geld der Kunden floss in die Kriegswirtschaft.")
mc("Was bedeutete die „Volksgemeinschaft“ für Menschen, die die Nationalsozialisten als „gemeinschaftsfremd“ bezeichneten?",
   ["Sie wurden ausgegrenzt, entrechtet und verfolgt.", "Sie bekamen besondere Förderung.", "Sie durften als Erste wählen.", "Für sie änderte sich nichts."], 0,
   "Die Volksgemeinschaft versprach Zusammenhalt – aber nur für die „Zugehörigen“. Ausgrenzung war ihr fester Bestandteil.", "Nicht alle gehörten zur „Gemeinschaft“.")
mc("Welche Rolle spielte der Hitlergruß im Alltag?", ["Er war Pflicht für Beamte und Schüler und wurde zum Zeichen der Unterwerfung unter das Regime.",
   "Er war verboten.", "Er war nur im Sport üblich.", "Er wurde nur von Ausländern benutzt."], 0,
   "Wer ihn verweigerte, machte sich verdächtig. So drang die Diktatur bis in kleinste Alltagssituationen vor.")
cloze("Am 30. Januar 1933 wurde ___ Reichskanzler. Mit dem ___ vom März 1933 schaltete er das Parlament aus.",
      [["Hitler", "Adolf Hitler"], ["Ermächtigungsgesetz"]], "Damit begann die Diktatur, die bis 1945 dauerte.", "Ein Gesetz, das „ermächtigt“.")
cloze("Die NS-Diktatur stützte sich auf zwei Säulen: Verführung durch ___ und Einschüchterung durch ___.",
      [["Propaganda"], ["Terror", "Gewalt"]],
      "Daneben spielten auch Zustimmung, Anpassung und Vorteile für viele Deutsche eine Rolle.", "Goebbels war für die erste Säule zuständig.")
cloze("Die Jugendorganisation für Jungen hieß ___, die für Mädchen ___.",
      [["Hitlerjugend", "HJ"], ["Bund Deutscher Mädel", "BDM"]],
      "Die Jugend sollte von klein auf im Sinne der NS-Ideologie erzogen werden.", "Die Abkürzungen lauten HJ und BDM.")
mc("Was war das Hauptziel der NS-Erziehung in der Schule?", ["Kinder zu gehorsamen, körperlich starken Anhängern des Regimes zu erziehen",
   "Kinder zu kritischem Denken anzuleiten", "möglichst viele Fremdsprachen zu lernen", "Demokratie zu üben"], 0,
   "Rassenkunde und Sport wurden wichtiger, Lehrkräfte mussten sich dem NS-Lehrerbund anschließen. Jüdische Kinder wurden zunehmend ausgeschlossen.")
mc("Was zeigen Fotos von jubelnden Menschenmengen bei NS-Veranstaltungen?", ["Sie zeigen Zustimmung, sind aber oft inszeniert und sagen nichts über alle Deutschen aus.",
   "Sie beweisen, dass alle Deutschen Nationalsozialisten waren.", "Sie sind völlig wertlos als Quelle.", "Sie wurden heimlich von Gegnern aufgenommen."], 0,
   "Bei Bildquellen muss man fragen: Wer hat fotografiert, mit welcher Absicht, und was ist nicht zu sehen?")
match("Ordne die Personen ihrer Funktion im NS-Staat zu.",
      [["Joseph Goebbels", "Propagandaminister"], ["Heinrich Himmler", "Reichsführer SS und Chef der Polizei"], ["Hermann Göring", "Oberbefehlshaber der Luftwaffe, Leiter des Vierjahresplans"],
       ["Rudolf Heß", "„Stellvertreter des Führers“ in der Partei"]],
      "Der NS-Staat war kein streng geordneter Apparat: Viele Stellen konkurrierten miteinander um die Gunst Hitlers.", "Himmler leitete die SS.")
mc("Wie bezeichnet man es, wenn Menschen in einer Diktatur sich anpassen, ohne überzeugt zu sein, um Nachteile zu vermeiden?",
   ["Mitläufertum oder Anpassung", "Widerstand", "Emigration", "Revolution"], 0,
   "Zwischen begeisterter Zustimmung und Widerstand gab es viele Abstufungen. Die meisten Deutschen passten sich an.", "Sie „laufen mit“.")
tf("Der Film „Triumph des Willens“ von Leni Riefenstahl über den Reichsparteitag 1934 ist eine neutrale Dokumentation.", False,
   "Falsch. Der Film ist Propaganda: Er inszeniert Hitler als Heilsbringer und die Massen als geschlossene Gemeinschaft.", "Der Film wurde im Auftrag der Partei gedreht.")
mc("Was war der „Reichsarbeitsdienst“ (RAD)?", ["ein Pflichtdienst für junge Männer (später auch Frauen), z. B. bei Bau- und Landarbeiten",
   "eine Gewerkschaft", "eine Arbeitslosenversicherung", "ein freiwilliger Sportkurs"], 0,
   "Ab 1935 war der Arbeitsdienst Pflicht. Er diente auch der ideologischen Schulung und militärischen Vorbereitung.")
short("Wie heißt das Gesetz vom 14. Juli 1933, das die NSDAP zur einzigen erlaubten Partei machte? (Gesetz gegen die … von Parteien)",
      ["Neubildung", "Gesetz gegen die Neubildung von Parteien"],
      "Wer eine andere Partei gründen oder weiterführen wollte, wurde mit Zuchthaus bedroht. Deutschland war nun ein Einparteienstaat.", "Es verbot, Parteien neu zu „bilden“.")
mc("Welche Wahl fand am 5. März 1933 statt?", ["die letzte Reichstagswahl mit mehreren Parteien, die schon unter Terror und Behinderung stattfand",
   "die erste freie Wahl nach dem Krieg", "eine Wahl zum Kaiser", "eine Volksabstimmung über den Völkerbund"], 0,
   "Trotz Terror gegen SPD und KPD erreichte die NSDAP nur 43,9 %. Für die Mehrheit brauchte sie weiter die DNVP.",
   "Wenige Tage nach dem Reichstagsbrand.")
tf("Die NSDAP gewann bei der Reichstagswahl im März 1933 allein die absolute Mehrheit.", False,
   "Falsch. Sie kam auf 43,9 %. Erst zusammen mit der DNVP hatte sie eine knappe Mehrheit.", "Denke an die Zahl 43,9 %.")
mc("Was war die Inszenierung beim „Tag von Potsdam“ am 21. März 1933?", ["Hitler und Hindenburg reichten sich in der Garnisonkirche die Hand – das neue Regime knüpfte an Preußen an.",
   "Hitler wurde verhaftet.", "Der Reichstag wurde aufgelöst und der Kaiser zurückgeholt.", "Die Olympischen Spiele begannen."], 0,
   "Die Feier sollte konservative Bürger beruhigen: Das neue Regime stehe in der Tradition des alten Preußen.", "Ein symbolischer Handschlag.")
order("Bringe die Ebenen der NS-Jugendorganisationen für Jungen nach dem Alter in die richtige Reihenfolge.",
      ["Deutsches Jungvolk (10 bis 14 Jahre)", "Hitlerjugend (14 bis 18 Jahre)", "Reichsarbeitsdienst", "Wehrmacht"],
      "Vom 10. Lebensjahr an sollte der Lebensweg junger Männer fast vollständig vom Staat bestimmt werden.", "Die Jüngsten kommen zuerst.")
free("Erkläre, wie es den Nationalsozialisten gelang, innerhalb von 18 Monaten eine Diktatur zu errichten. Nenne mindestens drei Schritte.",
     "Schritte: Ernennung Hitlers zum Kanzler (30.1.1933), Reichstagsbrandverordnung hebt Grundrechte auf (28.2.1933), Ermächtigungsgesetz entmachtet das Parlament (März 1933), "
     "Gleichschaltung von Ländern, Gewerkschaften und Parteien (1933), Morde an der SA-Führung (Juni 1934), Vereinigung der Ämter Präsident und Kanzler (August 1934). "
     "Mittel: Terror gegen Gegner, Propaganda, scheinbar legale Gesetze und Unterstützung durch konservative Eliten.",
     ["mindestens drei Schritte in sinnvoller Reihenfolge", "Mittel wie Terror, Propaganda oder Scheinlegalität genannt"])

# ------------------------------------------------------------------ Verfolgung, Holocaust und Widerstand (Klasse 9, LB III)
topic("holocaust")
mc("Was geschah am 1. April 1933 in ganz Deutschland?", ["SA-Männer riefen vor jüdischen Geschäften, Arztpraxen und Kanzleien zum Boykott auf.",
   "Jüdische Bürger erhielten das Wahlrecht.", "Die Synagogen wurden eröffnet.", "Juden wurden in die Regierung berufen."], 0,
   "„Deutsche! Wehrt euch! Kauft nicht bei Juden!“ stand auf Schildern. Es war die erste reichsweite Aktion gegen Juden nach der Machtübertragung.",
   "Es ging um Geschäfte.")
mc("Was bestimmte das „Gesetz zur Wiederherstellung des Berufsbeamtentums“ vom April 1933?", ["Jüdische und politisch unerwünschte Beamte wurden aus dem Dienst entlassen.",
   "Alle Beamten bekamen mehr Lohn.", "Frauen durften Beamtinnen werden.", "Beamte durften streiken."], 0,
   "Betroffen waren z. B. Lehrer, Richter und Professoren. Es war der Beginn der gesetzlichen Ausgrenzung aus dem Berufsleben.", "Es ging um den öffentlichen Dienst.")
year("In welchem Jahr wurden die „Nürnberger Gesetze“ erlassen?", 1935,
     "Im September 1935 wurden Juden zu Staatsangehörigen minderen Rechts erklärt. Ehen zwischen Juden und Nichtjuden wurden verboten.")
mc("Was legten die „Nürnberger Gesetze“ von 1935 fest?", ["Juden verloren das volle Bürgerrecht; Ehen mit nichtjüdischen Deutschen wurden verboten.",
   "Juden durften in den Reichstag gewählt werden.", "Alle Religionen wurden gleichgestellt.", "Die Stadt Nürnberg wurde Hauptstadt."], 0,
   "Wer als Jude galt, bestimmten die Nationalsozialisten nach der Religion der Großeltern – nicht danach, wie sich ein Mensch selbst sah.", "Die Gesetze machten Juden zu Bürgern minderen Rechts.")
short("Wie nennt man die von der NS-Führung gelenkten Gewalttaten gegen Juden am 9. und 10. November 1938?",
      ["Novemberpogrom", "Novemberpogrome", "Pogromnacht", "Reichspogromnacht", "Novemberpogrom 1938"],
      "Synagogen brannten, jüdische Geschäfte und Wohnungen wurden zerstört, Menschen ermordet, rund 30 000 jüdische Männer in KZ verschleppt. Die NS-Propaganda nannte es verharmlosend „Reichskristallnacht“.",
      "Ein „Pogrom“ ist eine gewalttätige Ausschreitung gegen eine Minderheit.")
mc("Warum wird heute meist der Begriff „Novemberpogrom“ statt „Reichskristallnacht“ verwendet?", ["„Kristallnacht“ verharmlost die Gewalt, weil er nur an zerbrochenes Glas denken lässt.",
   "„Kristallnacht“ ist zu lang.", "Der Begriff „Kristallnacht“ stammt aus dem Mittelalter.", "Es gab im November keine Gewalt."], 0,
   "Begriffe sind nicht neutral. Wer Geschichte darstellt, muss auf Sprache achten – das gilt besonders für NS-Begriffe.", "Welches Bild entsteht bei „Kristall“?")
tf("Nach dem Novemberpogrom mussten die jüdischen Deutschen selbst eine hohe Geldsumme als „Sühneleistung“ zahlen.", True,
   "Richtig. Die Opfer wurden zu Schuldigen erklärt: Sie sollten eine Milliarde Reichsmark zahlen und die Schäden selbst beseitigen.", "Die Opfer wurden wie Schuldige behandelt.")
multi("Welche Gruppen wurden im NS-Staat verfolgt? (mehrere richtig)", ["Jüdinnen und Juden", "Sinti und Roma", "Menschen mit Behinderungen",
      "politische Gegner wie Kommunisten und Sozialdemokraten", "homosexuelle Männer"], [0, 1, 2, 3, 4],
      "Auch Zeugen Jehovas, sogenannte „Asoziale“ und viele andere wurden verfolgt. Alle hier genannten Gruppen gehörten zu den Opfern.", "Alle genannten Gruppen waren betroffen.")
mc("Was war die sogenannte „Aktion T4“?", ["die systematische Ermordung von Menschen mit geistigen und körperlichen Behinderungen ab 1940",
   "ein Sportfest", "ein Programm zum Bau von Autobahnen", "eine Rettungsaktion für Kinder"], 0,
   "Der Name kommt von der Berliner Adresse Tiergartenstraße 4. Die Nationalsozialisten nannten den Mord verschleiernd „Euthanasie“ (griechisch: „schöner Tod“).", "Benannt nach einer Berliner Adresse.")
short("Welcher katholische Bischof von Münster protestierte 1941 öffentlich in einer Predigt gegen die Ermordung von Kranken und Menschen mit Behinderungen?",
      ["Clemens August Graf von Galen", "von Galen", "Galen", "Clemens August von Galen"],
      "Nach seiner Predigt wurde die Mordaktion offiziell gestoppt, im Verborgenen aber fortgesetzt.", "Man nannte ihn den „Löwen von Münster“.")
mc("Wie nennen Sinti und Roma den Völkermord an ihnen durch die Nationalsozialisten?", ["Porajmos (auch: Samudaripen)", "Schoah", "Pogrom", "Exodus"], 0,
   "Hunderttausende Sinti und Roma wurden in Europa ermordet. Die Bundesrepublik erkannte diesen Völkermord erst 1982 offiziell an.", "Das Wort stammt aus der Sprache der Roma (Romanes).")
short("Mit welchem hebräischen Wort wird der Völkermord an den europäischen Juden auch bezeichnet?", ["Schoah", "Shoah", "Shoa", "Schoa"],
      "Schoah bedeutet „Unheil“ oder „große Katastrophe“. Das Wort „Holocaust“ kommt aus dem Griechischen und meint „vollständig verbrannt“.", "Beginnt mit „Sch“.")
mc("Was versteht man unter dem Holocaust?", ["den systematischen Völkermord an rund sechs Millionen europäischen Juden durch das NS-Regime",
   "die Bücherverbrennung von 1933", "den Zweiten Weltkrieg insgesamt", "die Vertreibung der Deutschen nach 1945"], 0,
   "Der Holocaust war ein staatlich organisiertes, industriell durchgeführtes Verbrechen. Ziel war die Vernichtung aller Juden im deutschen Machtbereich.", "Es geht um den Völkermord an den europäischen Juden.")
mc("Was ist mit der Aussage gemeint, der Holocaust sei „singulär“, also einzigartig in der Geschichte?",
   ["Noch nie hatte ein Staat geplant, ein ganzes Volk – auch Kinder und Alte – überall in seinem Machtbereich systematisch und industriell zu ermorden.",
    "Es war der einzige Krieg im 20. Jahrhundert.", "Es gab danach nie wieder Unrecht in der Welt.", "Er betraf nur ein einziges Land."], 0,
   "Die Singularität bedeutet nicht, dass andere Völkermorde weniger schlimm sind. Sie beschreibt die Besonderheit dieses Verbrechens: Planung, Umfang, Bürokratie und Vernichtungslager.", "Achte auf Planung, Umfang und Methode.")
short("Wie hieß die Besprechung hoher NS-Beamter am 20. Januar 1942 in Berlin, auf der die Deportation und Ermordung der europäischen Juden organisiert wurde?",
      ["Wannseekonferenz", "Wannsee-Konferenz"],
      "Die Teilnehmer koordinierten die Zusammenarbeit der Behörden beim Massenmord. Das Protokoll zeigt die bürokratische Kälte des Verbrechens.", "Benannt nach einem See in Berlin.")
tf("Die Ermordung der Juden begann erst nach der Wannseekonferenz 1942.", False,
   "Falsch. Schon seit dem Überfall auf die Sowjetunion 1941 ermordeten Einsatzgruppen hinter der Front Hunderttausende Juden durch Massenerschießungen.", "Denke an die Einsatzgruppen ab 1941.")
mc("Was waren „Einsatzgruppen“?", ["Mordkommandos von SS und Polizei, die hinter der Front in Osteuropa vor allem Juden erschossen",
   "Feuerwehren in deutschen Städten", "Hilfsdienste des Roten Kreuzes", "Gruppen im Widerstand"], 0,
   "Allein bei Babyn Jar bei Kiew wurden im September 1941 an zwei Tagen über 33 000 Juden ermordet.", "Sie folgten der Wehrmacht nach Osten.")
mc("Was waren Ghettos im besetzten Osteuropa?", ["abgesperrte Stadtviertel, in die Juden unter elenden Bedingungen zusammengepfercht wurden",
   "Erholungsorte für Soldaten", "Fabriken für Autos", "Schulen für Kinder"], 0,
   "Im Warschauer Ghetto starben Zehntausende an Hunger und Krankheiten. 1943 wehrten sich die Bewohner im Ghettoaufstand.", "Abgesperrte Viertel in Städten.")
short("Wie hieß das größte deutsche Vernichtungslager im besetzten Polen, das heute zum Symbol des Holocaust geworden ist?",
      ["Auschwitz", "Auschwitz-Birkenau", "Birkenau"],
      "In Auschwitz-Birkenau wurden etwa eine Million Juden ermordet, außerdem Polen, Sinti und Roma, sowjetische Kriegsgefangene und andere.", "Der polnische Ortsname ist Oświęcim.")
mc("Was unterscheidet ein Vernichtungslager von einem Konzentrationslager?", ["In Vernichtungslagern wurden die meisten Ankommenden sofort ermordet, vor allem in Gaskammern.",
   "Es gibt keinen Unterschied.", "Vernichtungslager lagen alle in Deutschland.", "In Konzentrationslagern gab es keine Gewalt."], 0,
   "Vernichtungslager wie Treblinka, Sobibor oder Belzec dienten fast ausschließlich dem Mord. In KZs litten und starben Häftlinge an Zwangsarbeit, Hunger und Gewalt.", "Ein Lagertyp diente fast ausschließlich dem Mord.")
year("Am 27. Januar welchen Jahres befreite die Rote Armee das Lager Auschwitz?", 1945,
     "Der 27. Januar ist seit 1996 in Deutschland Gedenktag für die Opfer des Nationalsozialismus, seit 2005 auch internationaler Holocaust-Gedenktag.")
mc("Woran erinnert der Gedenktag am 27. Januar?", ["an die Opfer des Nationalsozialismus, am Tag der Befreiung von Auschwitz", "an die Gründung der Bundesrepublik",
   "an den Mauerfall", "an das Ende des Ersten Weltkriegs"], 0,
   "An diesem Tag gibt es Gedenkstunden im Bundestag und in vielen Schulen.", "Es geht um ein Lager, das an diesem Tag befreit wurde.")
year("In welchem Jahr wurde das Konzentrationslager Buchenwald befreit?", 1945,
     "Am 11. April 1945 erreichten US-Truppen das Lager. Häftlinge hatten kurz zuvor die Kontrolle übernommen. Die Gedenkstätte erinnert heute daran.")
mc("Was war das KZ Mittelbau-Dora bei Nordhausen in Thüringen?", ["ein Lager, in dem Häftlinge unter mörderischen Bedingungen in unterirdischen Stollen Raketen bauen mussten",
   "ein Erholungsheim", "eine Kaserne der US-Armee", "ein mittelalterliches Kloster"], 0,
   "In den Stollen des Kohnsteins wurde die „V2“-Rakete gebaut. Tausende Häftlinge starben an Erschöpfung, Hunger und Gewalt.", "Es ging um Raketen in einem Berg.")
mc("Warum ist die ehemalige Firma „Topf & Söhne“ in Erfurt heute ein Erinnerungsort?", ["Sie lieferte Verbrennungsöfen für Auschwitz und andere Lager – ein Beispiel für die Mitwirkung ganz normaler Firmen.",
   "Dort wurde der Widerstand vom 20. Juli geplant.", "Dort wurde die DDR gegründet.", "Dort wurden Juden versteckt."], 0,
   "Die Ingenieure wussten, wofür ihre Öfen gebraucht wurden. Der Ort zeigt: Der Holocaust war ohne viele Mitwirkende nicht möglich.",
   "Es geht um Technik für die Lager.")
short("Wie heißen die kleinen Gedenktafeln aus Messing, die im Gehweg vor den letzten Wohnorten von NS-Opfern verlegt werden?", ["Stolpersteine", "Stolperstein"],
      "Der Künstler Gunter Demnig begann 1992 mit dem Projekt. Über die Steine „stolpert“ man im Alltag – und erinnert sich an die Menschen.", "Man „stolpert“ darüber.")
short("Wie hieß das jüdische Mädchen, das sich mit seiner Familie in Amsterdam versteckte und ein weltberühmtes Tagebuch schrieb?", ["Anne Frank", "Anne", "Annelies Frank"],
      "Anne Frank wurde 1944 verraten und deportiert. Sie starb Anfang 1945 im KZ Bergen-Belsen. Ihr Vater überlebte und veröffentlichte das Tagebuch.", "Sie wurde in Frankfurt am Main geboren.")
mc("Was bedeutet „Emigration“ für die Verfolgten des NS-Regimes?", ["Sie flohen ins Ausland, um Verfolgung zu entgehen.", "Sie traten in die NSDAP ein.",
   "Sie gingen in den Widerstand.", "Sie wurden Soldaten."], 0,
   "Rund die Hälfte der deutschen Juden konnte bis 1939 auswandern. Viele Länder nahmen aber nur wenige Flüchtlinge auf.", "„emigrare“ = auswandern.")
match("Ordne die Widerstandsgruppen und -personen zu.",
      [["Weiße Rose", "Münchner Studierende um Hans und Sophie Scholl, Flugblätter"], ["Georg Elser", "Bombenanschlag im Bürgerbräukeller 1939"],
       ["Claus Schenk Graf von Stauffenberg", "Attentat auf Hitler am 20. Juli 1944"], ["Kreisauer Kreis", "Pläne für ein Deutschland nach Hitler"],
       ["Dietrich Bonhoeffer", "evangelischer Pfarrer der Bekennenden Kirche"]],
      "Widerstand kam aus ganz unterschiedlichen Gruppen: Arbeiter, Christen, Studierende, Offiziere und Einzelne.", "Die Weiße Rose war eine Gruppe von Studierenden.")
short("Wie hieß die Münchner Widerstandsgruppe, zu der Sophie und Hans Scholl gehörten?", ["Weiße Rose", "die Weiße Rose"],
      "Die Geschwister Scholl wurden im Februar 1943 beim Verteilen von Flugblättern in der Universität entdeckt und wenige Tage später hingerichtet.", "Eine Blume in einer Farbe.")
year("In welchem Jahr verübte Claus Schenk Graf von Stauffenberg das Attentat auf Hitler in der „Wolfsschanze“?", 1944,
     "Am 20. Juli 1944 explodierte die Bombe, Hitler überlebte leicht verletzt. Stauffenberg und viele Mitverschwörer wurden hingerichtet.")
mc("Was wollte Georg Elser mit seinem Anschlag am 8. November 1939 erreichen?", ["Er wollte Hitler töten, um den Krieg zu beenden.",
   "Er wollte die Weimarer Republik stürzen.", "Er wollte den Bürgerbräukeller kaufen.", "Er wollte Mitglied der SS werden."], 0,
   "Der Schreiner handelte allein. Hitler verließ den Saal 13 Minuten vor der Explosion. Elser wurde 1945 im KZ Dachau ermordet.", "Er handelte allein, kurz nach Kriegsbeginn.")
multi("Welche Formen von Widerstand und Verweigerung gab es im NS-Staat? (mehrere richtig)", ["Flugblätter verteilen", "Verfolgte verstecken",
      "Attentate auf Hitler", "Verweigerung des Hitlergrußes", "Eintritt in die SS"], [0, 1, 2, 3],
      "Schon kleine Zeichen der Verweigerung waren gefährlich. Wer Juden versteckte, riskierte sein Leben.", "Eine Antwort ist das Gegenteil von Widerstand.")
mc("Warum gab es im NS-Staat nur wenig Widerstand?", ["Terror, Überwachung, Propaganda und Zustimmung vieler Menschen machten Widerstand sehr gefährlich und selten.",
   "Alle Menschen waren mit dem Regime zufrieden.", "Widerstand war erlaubt.", "Es gab keine Gründe für Widerstand."], 0,
   "Wer Widerstand leistete, riskierte Gefängnis, KZ und den Tod – oft auch für die Familie. Das macht den Mut der Widerständler umso bemerkenswerter.", "Was riskierte, wer sich widersetzte?")
short("Welcher Unternehmer rettete rund 1200 Juden, indem er sie in seinen Fabriken beschäftigte und so vor der Deportation bewahrte?", ["Oskar Schindler", "Schindler"],
      "Schindler war zunächst NSDAP-Mitglied und Kriegsgewinnler, setzte dann aber sein Vermögen für die Rettung seiner Arbeiter ein.", "Vorname: Oskar.")
mc("Wer wird von der Gedenkstätte Yad Vashem als „Gerechter unter den Völkern“ geehrt?", ["Nichtjuden, die unter Lebensgefahr Juden vor dem Holocaust retteten",
   "alle Soldaten des Zweiten Weltkriegs", "die Mitglieder der Wannseekonferenz", "Sportler der Olympischen Spiele 1936"], 0,
   "Bisher wurden über 28 000 Menschen geehrt, darunter Oskar Schindler.", "Es geht um Retter.")
tf("Die meisten Deutschen konnten von der Ausgrenzung und Entrechtung der Juden nichts wissen.", False,
   "Falsch. Boykott, Gesetze, Pogrom, der „Judenstern“ ab 1941 und die Deportationen geschahen öffentlich. Über die Morde im Osten verbreiteten sich zudem Gerüchte und Berichte von Soldaten.", "Vieles geschah öffentlich auf der Straße.")
mc("Seit wann mussten Juden im Deutschen Reich einen gelben „Judenstern“ an der Kleidung tragen?", ["seit September 1941", "seit 1933", "seit 1871", "seit 1945"], 0,
   "Der Stern machte Juden im Alltag sofort erkennbar. Kurz darauf begannen die großen Deportationen aus Deutschland.", "Im dritten Kriegsjahr.")
order("Bringe die Stufen der Judenverfolgung in die richtige Reihenfolge.",
      ["Boykott jüdischer Geschäfte", "Nürnberger Gesetze", "Novemberpogrom", "Kennzeichnung mit dem „Judenstern“", "Wannseekonferenz"],
      "1933 – 1935 – 1938 – 1941 – 1942: Aus Ausgrenzung wurde Entrechtung, dann Gewalt und schließlich Völkermord.", "Am Anfang stand die wirtschaftliche Ausgrenzung.")
cloze("Mit den ___ Gesetzen von 1935 wurden Juden zu Bürgern minderen Rechts. Im November ___ brannten überall in Deutschland Synagogen.",
      [["Nürnberger"], ["1938"]], "Ausgrenzung und Gewalt steigerten sich Schritt für Schritt.", "Die Gesetze sind nach einer fränkischen Stadt benannt.")
cloze("Die Widerstandsgruppe ___ verteilte Flugblätter. Am 20. Juli 1944 versuchte ___, Hitler mit einer Bombe zu töten.",
      [["Weiße Rose"], ["Stauffenberg", "Claus Schenk Graf von Stauffenberg", "Claus von Stauffenberg", "Graf von Stauffenberg"]],
      "Beide Taten gelten heute als Beispiele für Mut und Gewissen in der Diktatur.", "Eine Blume; ein Offizier.")
mc("Was ist eine Gedenkstätte am Ort eines ehemaligen Konzentrationslagers?", ["ein Ort der Erinnerung an die Opfer und der historischen Bildung",
   "ein Freizeitpark", "ein Gefängnis für heutige Straftäter", "ein Militärstützpunkt"], 0,
   "Gedenkstätten wie Buchenwald oder Mittelbau-Dora bewahren Spuren der Verbrechen, erzählen Lebensgeschichten der Opfer und laden zum Nachdenken ein.",
   "Es geht ums Erinnern.")
mc("Welche Frage stellt sich der heutigen Generation beim Umgang mit dem Nationalsozialismus besonders?", ["Welche Verantwortung haben wir für das Erinnern und dafür, dass so etwas nie wieder geschieht?",
   "Wer persönlich schuld an den Taten der Großeltern ist", "Wie man die Verbrechen vergessen kann", "Ob die Verbrechen wirklich geschehen sind"], 0,
   "Nachgeborene tragen keine persönliche Schuld, aber Verantwortung: für die Erinnerung, gegen Antisemitismus und Rassismus und für die Demokratie.", "Es geht um Verantwortung, nicht um Schuld.")
mc("Was ist bei Spielfilmen über den Nationalsozialismus zu beachten?", ["Sie verbinden Fakten mit Erfindungen und wollen Gefühle wecken – man muss sie mit Quellen vergleichen.",
   "Sie zeigen immer genau, was passiert ist.", "Sie sind nie wahr und völlig wertlos.", "Sie wurden alle während des Krieges gedreht."], 0,
   "Filme wie „Schindlers Liste“ prägen unser Bild von Geschichte stark. Man sollte fragen: Was ist belegt, was ist dramatisiert?", "Filme wollen auch unterhalten.")
tf("Das Leugnen des Holocaust ist in Deutschland eine Straftat.", True,
   "Richtig. Wer den Holocaust leugnet oder verharmlost, macht sich der Volksverhetzung strafbar. Die Verbrechen sind durch unzählige Quellen belegt.")
match("Ordne die Orte und Firmen in Thüringen zu, die mit NS-Verbrechen verbunden sind.",
      [["Buchenwald", "Konzentrationslager auf dem Ettersberg bei Weimar"], ["Mittelbau-Dora", "KZ bei Nordhausen mit unterirdischer Raketenproduktion"],
       ["Topf & Söhne", "Erfurter Firma, die Verbrennungsöfen für Lager lieferte"], ["Gustloff-Werke", "Rüstungsfirma, für die Buchenwald-Häftlinge Zwangsarbeit leisten mussten"]],
      "Die Verbrechen geschahen nicht nur weit weg, sondern auch mitten in Thüringen, oft vor den Augen der Bevölkerung.", "Zwei davon sind heute große Gedenkstätten, eine Firma ist ein Erinnerungsort.")
mc("Was bedeutet der Begriff „Deportation“ im Zusammenhang mit dem Holocaust?", ["die zwangsweise Verschleppung von Menschen in Ghettos und Lager",
   "eine freiwillige Urlaubsreise", "die Auswanderung nach Amerika", "der Umzug in eine neue Wohnung"], 0,
   "Ab Oktober 1941 wurden Juden aus Deutschland in Zügen in den Osten deportiert. Fast niemand von ihnen kehrte zurück.", "„deportare“ = wegbringen.")
tf("Jüdische Kinder durften ab November 1938 keine öffentlichen Schulen mehr besuchen.", True,
   "Richtig. Nach dem Novemberpogrom wurden sie aus den „deutschen“ Schulen ausgeschlossen. Schritt für Schritt wurde ihnen jedes normale Leben genommen.",
   "Denke an die Folgen des Pogroms.")
mc("Was war das Ziel des „Arisierung“ genannten Vorgangs?", ["Jüdische Unternehmen und Vermögen sollten in nichtjüdischen Besitz übergehen – oft weit unter Wert.",
   "Jüdische Firmen sollten Staatshilfe bekommen.", "Alle Firmen sollten gleich behandelt werden.", "Arier sollten ihr Vermögen an Juden abgeben."], 0,
   "Viele Nachbarn, Konkurrenten und Firmen bereicherten sich am Eigentum der Verfolgten.", "Es ging um Besitz und Geld.")
free("Beschreibe, wie sich die Verfolgung der Juden in Deutschland von 1933 bis 1942 Schritt für Schritt verschärfte. Nenne mindestens vier Stationen.",
     "1933 Boykott jüdischer Geschäfte und Entlassung jüdischer Beamter; 1935 Nürnberger Gesetze (Entzug des vollen Bürgerrechts, Eheverbot); "
     "1938 Novemberpogrom mit brennenden Synagogen und Verschleppung in KZ; danach Ausschluss aus Wirtschaft und Schulen; 1941 Judenstern und Beginn der Deportationen; "
     "1942 Wannseekonferenz zur Organisation des Völkermords in den Vernichtungslagern. Die Entwicklung führte von Ausgrenzung über Entrechtung zur Vernichtung.",
     ["mindestens vier Stationen in richtiger Reihenfolge", "Steigerung von Ausgrenzung bis Vernichtung erkannt"])

# ------------------------------------------------------------------ NS-Außenpolitik und Zweiter Weltkrieg (Klasse 9, LB III)
topic("weltkrieg2")
mc("Was war das langfristige außenpolitische Ziel Hitlers?", ["die Eroberung von „Lebensraum im Osten“ durch Krieg", "ein dauerhafter Frieden mit allen Nachbarn",
   "der Beitritt zum Völkerbund", "die Rückgabe aller Gebiete an Polen"], 0,
   "Schon in „Mein Kampf“ und in internen Reden nannte Hitler die Eroberung Osteuropas als Ziel. Nach außen gab er sich anfangs friedlich.",
   "Denke an die NS-Ideologie.")
year("In welchem Jahr trat Deutschland aus dem Völkerbund aus?", 1933,
     "Im Oktober 1933 verließ Deutschland den Völkerbund und die Abrüstungskonferenz. Damit wollte Hitler freie Hand für die Aufrüstung.")
mc("Was beschloss die NS-Regierung im März 1935 – ein klarer Bruch des Versailler Vertrags?", ["die Wiedereinführung der allgemeinen Wehrpflicht",
   "die Abschaffung der Armee", "den Beitritt zur NATO", "die Rückgabe der Kolonien"], 0,
   "Die Westmächte protestierten nur. Hitler testete Schritt für Schritt, wie weit er gehen konnte.", "Es ging um die Armee.")
mc("Was geschah im März 1936 im Rheinland?", ["Deutsche Truppen marschierten in das entmilitarisierte Rheinland ein.", "Frankreich besetzte das Rheinland erneut.",
   "Das Rheinland wurde unabhängig.", "Es fand eine Olympiade statt."], 0,
   "Der Vertrag von Versailles hatte das Rheinland zur entmilitarisierten Zone erklärt. Frankreich und Großbritannien griffen nicht ein.", "Das Gebiet war laut Versailler Vertrag entmilitarisiert.")
match("Ordne die Schritte der NS-Außenpolitik den Jahren zu.",
      [["Austritt aus dem Völkerbund", "1933"], ["Wiedereinführung der Wehrpflicht", "1935"], ["Einmarsch ins Rheinland", "1936"],
       ["„Anschluss“ Österreichs", "1938"], ["Überfall auf Polen", "1939"]],
      "Jeder Schritt ging ein Stück weiter. Weil die Westmächte nicht entschlossen reagierten, wurde Hitler immer kühner.", "Die Schritte folgten jeweils mit ein bis zwei Jahren Abstand.")
short("Wie nennt man die Einverleibung Österreichs in das Deutsche Reich im März 1938 mit einem Wort?", ["Anschluss", "der Anschluss"],
      "Deutsche Truppen marschierten ein und wurden von vielen Österreichern bejubelt. Gegner und Juden wurden sofort verfolgt.", "Österreich wurde „angeschlossen“.")
mc("Was wurde im Münchner Abkommen vom September 1938 beschlossen?", ["Die Tschechoslowakei musste das Sudetenland an Deutschland abtreten.",
   "Deutschland gab Österreich zurück.", "Polen wurde zwischen Deutschland und der Sowjetunion geteilt.", "Deutschland trat dem Völkerbund wieder bei."], 0,
   "Großbritannien, Frankreich, Italien und Deutschland entschieden – ohne die Tschechoslowakei zu beteiligen. Man hoffte, so den Frieden zu retten.",
   "Es ging um ein Gebiet mit vielen deutschsprachigen Einwohnern.")
short("Wie nennt man die Politik des britischen Premierministers Chamberlain, Hitler durch Zugeständnisse zu beschwichtigen?", ["Appeasement", "Appeasementpolitik", "Appeasement-Politik", "Beschwichtigungspolitik"],
      "Chamberlain glaubte nach München an „Frieden für unsere Zeit“. Hitler sah darin Schwäche und bereitete weitere Eroberungen vor.", "Englisch für „Beschwichtigung“.")
mc("Welcher Schritt Hitlers im März 1939 zeigte den Westmächten, dass die Appeasement-Politik gescheitert war?", ["die Besetzung der „Rest-Tschechei“ und die Errichtung des „Protektorats Böhmen und Mähren“",
   "der Austritt aus dem Völkerbund", "die Olympischen Spiele", "der Bau der Autobahn"], 0,
   "Erstmals besetzte Deutschland ein Gebiet ohne deutschsprachige Mehrheit. Großbritannien und Frankreich gaben danach eine Garantie für Polen ab.", "Erstmals ein Gebiet ohne deutschsprachige Mehrheit.")
mc("Was vereinbarten Deutschland und die Sowjetunion im August 1939 im Hitler-Stalin-Pakt?", ["einen Nichtangriffspakt mit einem geheimen Zusatzprotokoll zur Aufteilung Osteuropas",
   "ein Bündnis gegen Italien", "die Gründung der Vereinten Nationen", "den Verzicht auf alle Kriege"], 0,
   "Im geheimen Zusatzprotokoll teilten die beiden Diktatoren Polen, das Baltikum und weitere Gebiete in Interessensphären auf.", "Ein Vertrag mit geheimem Zusatz.")
tf("Der Hitler-Stalin-Pakt überraschte die Welt, weil Nationalsozialismus und Kommunismus eigentlich verfeindete Ideologien waren.", True,
   "Richtig. Für beide Diktatoren war der Pakt ein taktisches Bündnis auf Zeit. Hitler hielt sich den Rücken frei für den Krieg gegen Polen.", "Faschismus und Kommunismus waren Gegner.")
year("In welchem Jahr begann mit dem Überfall auf Polen der Zweite Weltkrieg?", 1939,
     "Am 1. September 1939 griff die Wehrmacht Polen an. Am 3. September erklärten Großbritannien und Frankreich Deutschland den Krieg.")
mc("Welche Länder erklärten Deutschland am 3. September 1939 den Krieg?", ["Großbritannien und Frankreich", "die USA und Japan", "Italien und Spanien",
   "die Sowjetunion und China"], 0,
   "Beide hatten Polen ihre Unterstützung zugesagt. Militärisch halfen sie Polen aber kaum.", "Sie hatten Polen eine Garantie gegeben.")
tf("Im September 1939 marschierte auch die Sowjetunion in Ostpolen ein.", True,
   "Richtig. Am 17. September 1939 besetzte die Rote Armee den Osten Polens – wie im geheimen Zusatzprotokoll vereinbart.", "Denke an das geheime Zusatzprotokoll.")
mc("Was versteht man unter einem „Blitzkrieg“?", ["schnelle Angriffe mit Panzern und Flugzeugen, die den Gegner in kurzer Zeit überrennen sollten",
   "einen Krieg bei Gewitter", "einen Krieg nur auf See", "einen langen Stellungskrieg"], 0,
   "Polen, Dänemark, Norwegen, die Niederlande, Belgien und Frankreich wurden 1939/40 innerhalb weniger Wochen besiegt.", "„Blitz“ steht für Schnelligkeit.")
year("In welchem Jahr besiegte die Wehrmacht Frankreich in einem schnellen Feldzug?", 1940,
     "Im Juni 1940 unterzeichnete Frankreich den Waffenstillstand – auf Hitlers Wunsch im selben Eisenbahnwagen von Compiègne wie 1918.")
mc("Was war die „Luftschlacht um England“ 1940?", ["der gescheiterte Versuch der deutschen Luftwaffe, die Luftherrschaft über Großbritannien zu erringen",
   "ein Sieg Deutschlands, nach dem England besetzt wurde", "ein Flugwettbewerb", "eine Schlacht zwischen England und Frankreich"], 0,
   "Großbritannien unter Premierminister Winston Churchill hielt stand. Eine deutsche Landung in England fand nicht statt.", "Großbritannien wurde nicht besetzt.")
short("Wie lautete der Deckname für den deutschen Überfall auf die Sowjetunion am 22. Juni 1941?", ["Unternehmen Barbarossa", "Barbarossa", "Fall Barbarossa"],
      "Benannt nach dem mittelalterlichen Kaiser Friedrich Barbarossa. Es war der größte Angriff der Geschichte – trotz des Nichtangriffspakts.", "Ein mittelalterlicher Kaiser mit rotem Bart.")
mc("Warum nennt man den Krieg gegen die Sowjetunion einen „Vernichtungskrieg“?", ["Er zielte von Anfang an auf die Ermordung und Versklavung großer Teile der Bevölkerung, nicht nur auf militärischen Sieg.",
   "Weil dort keine Zivilisten lebten.", "Weil nur Waffen zerstört wurden.", "Weil er nur einen Tag dauerte."], 0,
   "Befehle erlaubten die Erschießung politischer Kommissare und Verbrechen an Zivilisten. Millionen sowjetische Kriegsgefangene starben durch Hunger und Misshandlung.", "Es ging nicht nur um einen militärischen Sieg.")
mc("Was geschah bei der Blockade von Leningrad (1941–1944)?", ["Die Wehrmacht schloss die Stadt ein und ließ die Bevölkerung gezielt verhungern.",
   "Die Stadt wurde kampflos übergeben.", "Die Bewohner wurden nach Deutschland eingeladen.", "Es gab dort keine Kämpfe."], 0,
   "Fast 900 Tage dauerte die Belagerung. Hunderttausende Einwohner verhungerten. Leningrad heißt heute wieder St. Petersburg.", "Die Stadt wurde fast 900 Tage eingeschlossen.")
mc("Welches Ereignis brachte die USA im Dezember 1941 in den Krieg?", ["der japanische Angriff auf den US-Stützpunkt Pearl Harbor", "der Überfall auf Polen",
   "die Luftschlacht um England", "der Bau der Berliner Mauer"], 0,
   "Am 7. Dezember 1941 griff Japan Pearl Harbor auf Hawaii an. Wenige Tage später erklärte Deutschland den USA den Krieg.", "Ein Angriff Japans auf Hawaii.")
match("Ordne die Mächte des Zweiten Weltkriegs den beiden Lagern zu.",
      [["Deutschland, Italien, Japan", "Achsenmächte"], ["USA, Sowjetunion, Großbritannien", "Alliierte (Anti-Hitler-Koalition)"]],
      "Die Achse Berlin-Rom-Tokio stand gegen eine Koalition, die trotz großer Unterschiede gemeinsam gegen Hitler kämpfte.", "Die „Achse“ Berlin–Rom–Tokio.")
short("In welcher Stadt an der Wolga wurde die 6. Armee der Wehrmacht 1942/43 eingekesselt und musste sich ergeben?", ["Stalingrad", "Wolgograd"],
      "Die Niederlage im Februar 1943 gilt als psychologische Wende des Krieges. Von rund 90 000 Gefangenen kehrten nur wenige tausend zurück.", "Die Stadt trug Stalins Namen.")
mc("Warum gilt Stalingrad als Wendepunkt des Zweiten Weltkriegs?", ["Nach der Niederlage war die Wehrmacht im Osten in der Defensive; viele Deutsche begannen am Sieg zu zweifeln.",
   "Danach endete der Krieg sofort.", "Deutschland gewann dort die Ölfelder.", "Die USA traten danach aus dem Krieg aus."], 0,
   "Die Rote Armee rückte ab 1943 immer weiter nach Westen vor.", "Was änderte sich danach an der Ostfront?")
mc("Was forderte Joseph Goebbels in seiner Rede im Berliner Sportpalast im Februar 1943?", ["den „totalen Krieg“", "sofortige Friedensverhandlungen",
   "die Abschaffung der Wehrmacht", "die Rückkehr zur Demokratie"], 0,
   "Die inszenierte Rede sollte nach Stalingrad alle Kräfte für den Krieg mobilisieren. Das Publikum war sorgfältig ausgewählt.", "Ein Wort, das „vollständig“ bedeutet.")
year("In welchem Jahr landeten die Westalliierten in der Normandie (D-Day)?", 1944,
     "Am 6. Juni 1944 landeten amerikanische, britische, kanadische und weitere Truppen an der französischen Küste. Damit entstand die „zweite Front“ im Westen.")
mc("Was bedeutet „Zwangsarbeit“ im Zweiten Weltkrieg?", ["Millionen Menschen aus besetzten Ländern, Kriegsgefangene und KZ-Häftlinge mussten unter Zwang in Deutschland arbeiten.",
   "freiwillige Arbeit von Deutschen im Urlaub", "bezahlte Arbeit von Gastarbeitern", "Arbeit nur von Soldaten"], 0,
   "Zwangsarbeiter gab es fast überall: in Fabriken, auf Bauernhöfen, in Haushalten – auch in Thüringen. Besonders schlecht wurden Menschen aus Osteuropa behandelt.")
mc("Welche Folge hatte der Luftkrieg für die deutschen Städte?", ["Viele Städte wurden durch Bombenangriffe schwer zerstört, Hunderttausende Zivilisten starben.",
   "Die Städte blieben unbeschädigt.", "Nur Militäranlagen wurden getroffen.", "Die Städte wurden größer."], 0,
   "Den Bombenkrieg gegen Städte hatte Deutschland selbst begonnen, z. B. gegen Warschau, Rotterdam und Coventry. Ab 1942 trafen die alliierten Angriffe Deutschland immer stärker.")
mc("Wie endete Adolf Hitler?", ["Er nahm sich am 30. April 1945 im Bunker unter der Reichskanzlei in Berlin das Leben.", "Er wurde in Nürnberg verurteilt.",
   "Er floh nach Südamerika und lebte dort bis ins hohe Alter.", "Er wurde 1944 beim Attentat getötet."], 0,
   "Die Rote Armee kämpfte zu dieser Zeit bereits mitten in Berlin. Gerüchte über eine Flucht sind widerlegt.", "Ende April 1945 in Berlin.")
short("An welchem Tag im Mai 1945 trat die bedingungslose Kapitulation der Wehrmacht in Kraft? Gib nur die Tageszahl ein.", ["8"],
      "Am 8. Mai 1945 endete der Krieg in Europa. Heute erinnert man an diesem Tag an die Befreiung vom Nationalsozialismus.", "Gib nur die Zahl des Tages ein.")
mc("Was sagte Bundespräsident Richard von Weizsäcker 1985 über den 8. Mai 1945?", ["Er sei ein „Tag der Befreiung“ gewesen.", "Er sei ein Tag der Schande der Alliierten gewesen.",
   "Er sei bedeutungslos.", "Er sei der Tag der Reichsgründung."], 0,
   "Die Rede war ein Meilenstein der Erinnerungskultur: Viele Deutsche hatten das Kriegsende vorher vor allem als Niederlage gesehen.", "Ein Tag der Befreiung oder der Niederlage?")
mc("Wodurch endete der Zweite Weltkrieg in Asien?", ["Japan kapitulierte im September 1945, nachdem die USA Atombomben auf Hiroshima und Nagasaki abgeworfen hatten.",
   "Japan eroberte die USA.", "China besiegte Großbritannien.", "Durch einen Friedensvertrag 1939."], 0,
   "Die Atombomben vom 6. und 9. August 1945 töteten sofort und an den Spätfolgen sehr viele Menschen. Die Kapitulation wurde am 2. September 1945 unterzeichnet.", "Zwei japanische Städte im August 1945.")
order("Bringe die Ereignisse des Zweiten Weltkriegs in die richtige Reihenfolge.",
      ["Überfall auf Polen", "Sieg über Frankreich", "Überfall auf die Sowjetunion", "Angriff auf Pearl Harbor", "Kapitulation in Stalingrad",
       "Landung in der Normandie", "Kapitulation der Wehrmacht"],
      "1939 – 1940 – Juni 1941 – Dez. 1941 – Feb. 1943 – Juni 1944 – Mai 1945.", "Der Krieg begann im Osten mit Polen.")
order("Bringe die Schritte der NS-Außenpolitik bis zum Krieg in die richtige Reihenfolge.",
      ["Austritt aus dem Völkerbund", "Wehrpflicht wird wieder eingeführt", "Einmarsch ins Rheinland", "„Anschluss“ Österreichs", "Münchner Abkommen",
       "Hitler-Stalin-Pakt"],
      "1933 – 1935 – 1936 – März 1938 – Sept. 1938 – Aug. 1939.", "Am Anfang verließ Deutschland eine internationale Organisation.")
multi("Welche Verbrechen begingen Deutsche im Zweiten Weltkrieg in den besetzten Gebieten? (mehrere richtig)", ["Massenerschießungen von Zivilisten",
      "Ermordung von Juden in Vernichtungslagern", "Verhungernlassen sowjetischer Kriegsgefangener", "Verschleppung von Menschen zur Zwangsarbeit",
      "Bau von Schulen für die Bevölkerung"], [0, 1, 2, 3],
      "Diese Verbrechen wurden von SS, Polizei und auch von Teilen der Wehrmacht begangen. Die Ausstellung zu den „Verbrechen der Wehrmacht“ löste in den 1990er-Jahren große Debatten aus.")
tf("Die Wehrmacht war an den Verbrechen im Osten nicht beteiligt; nur die SS beging Verbrechen.", False,
   "Falsch. Das ist die „Legende von der sauberen Wehrmacht“. Die Forschung hat gezeigt, dass auch Wehrmachtseinheiten an Massenmorden und Verbrechen beteiligt waren.", "Man spricht von einer „Legende“.")
mc("Was erlebte die Zivilbevölkerung in Polen unter deutscher Besatzung?", ["Terror, Vertreibung, Zwangsarbeit und die gezielte Ermordung der Eliten",
   "eine friedliche Verwaltung mit freien Wahlen", "wirtschaftlichen Aufschwung", "die Gründung einer Demokratie"], 0,
   "Polen sollte als Nation zerstört werden. Lehrer, Priester und Gebildete wurden verhaftet und ermordet, Schulen für Polen auf das Nötigste beschränkt.")
cloze("Der Zweite Weltkrieg begann am 1. September ___ mit dem Überfall auf ___.", [["1939"], ["Polen"]],
      "Hitler hatte den Angriff mit einem inszenierten „Überfall“ auf den Sender Gleiwitz begründet.", "Ein Nachbarland im Osten.")
cloze("Am 22. Juni 1941 überfiel Deutschland die ___. Im Februar 1943 kapitulierte die 6. Armee in ___.",
      [["Sowjetunion", "UdSSR"], ["Stalingrad"]], "Der Krieg im Osten forderte die meisten Opfer des gesamten Krieges.", "Ein Staat im Osten; eine Stadt an der Wolga.")
cloze("Im Münchner Abkommen 1938 musste die Tschechoslowakei das ___ abtreten. Diese Nachgiebigkeit der Westmächte nennt man ___.",
      [["Sudetenland"], ["Appeasement", "Appeasementpolitik", "Beschwichtigungspolitik"]], "Der Frieden wurde dadurch nur kurz gerettet.", "Ein Gebiet in Böhmen; ein englischer Begriff.")
mc("Welche Länder hatten im Zweiten Weltkrieg die meisten Toten zu beklagen?", ["die Sowjetunion und China", "die Schweiz und Schweden", "Spanien und Portugal",
   "Island und Irland"], 0,
   "Allein in der Sowjetunion starben Millionen Soldaten und Zivilisten. Weltweit kostete der Krieg mehr als 60 Millionen Menschen das Leben.",
   "Die Schweiz, Schweden, Spanien, Portugal und Irland waren neutral.")
mc("Was war die Wochenschau?", ["ein kurzer Nachrichtenfilm vor dem Kinofilm, im Krieg ein wichtiges Propagandamittel", "eine Zeitung, die einmal pro Woche erschien",
   "ein Fernsehprogramm", "eine Uhr für Soldaten"], 0,
   "Die Wochenschau zeigte Siege und tapfere Soldaten – Niederlagen und Verbrechen wurden verschwiegen.", "Sie lief im Kino.")
mc("Was meint die Unterscheidung zwischen „Front“ und „Heimatfront“?", ["Auch die Menschen zu Hause wurden für den Krieg eingespannt – durch Arbeit, Rationierung und Bombenangriffe.",
   "Die Heimatfront war eine Schlacht in Deutschland.", "Es gab nur Soldaten an der Front.", "Die Heimatfront war ein Propagandafilm."], 0,
   "Lebensmittel wurden über Karten zugeteilt, Frauen arbeiteten in der Rüstung, Kinder halfen als Flakhelfer.")
tf("Ende 1944 wurden mit dem „Volkssturm“ sogar Jugendliche ab 16 und ältere Männer bis 60 zum Kampf eingezogen.", True,
   "Richtig. Schlecht ausgerüstet sollten sie den Vormarsch der Alliierten aufhalten. Viele von ihnen starben noch in den letzten Kriegsmonaten.", "Es war der „Sturm“ des ganzen Volkes.")
short("Wie hieß der britische Premierminister, der ab Mai 1940 Großbritannien im Krieg gegen Hitler führte?", ["Winston Churchill", "Churchill"],
      "Churchill versprach den Briten „Blut, Mühe, Tränen und Schweiß“ und lehnte jeden Kompromiss mit Hitler ab.", "Vorname: Winston.")
mc("Wie viel Zeit verging zwischen Hitlers Ernennung zum Reichskanzler und dem Beginn des Zweiten Weltkriegs?", ["gut sechseinhalb Jahre", "zwei Monate",
   "zwanzig Jahre", "ein Jahr"], 0,
   "Von Januar 1933 bis September 1939: In dieser Zeit wurden Diktatur, Aufrüstung und Kriegsvorbereitung vorangetrieben.", "Rechne von 1933 bis 1939.")
tf("Italien unter Mussolini kämpfte im Zweiten Weltkrieg zunächst an der Seite Deutschlands.", True,
   "Richtig. Italien trat im Juni 1940 in den Krieg ein. 1943 wurde Mussolini gestürzt, und Italien schloss einen Waffenstillstand mit den Alliierten.",
   "Denke an die „Achse“ Berlin–Rom.")
mc("Wo trafen sich amerikanische und sowjetische Truppen im April 1945 erstmals?", ["an der Elbe bei Torgau", "in Paris", "in Moskau", "in Rom"], 0,
   "Am 25. April 1945 reichten sich Soldaten beider Armeen bei Torgau die Hände. Deutschland war damit in zwei Teile gespalten.", "An einem großen Fluss in Sachsen.")
mc("Welche Truppen besetzten im April 1945 zuerst Thüringen?", ["amerikanische Truppen", "sowjetische Truppen", "französische Truppen", "polnische Truppen"], 0,
   "US-Truppen eroberten Thüringen im April 1945. Im Juli 1945 übergaben sie das Land vereinbarungsgemäß an die Sowjetunion.", "Sie kamen von Westen.")
free("Beurteile, warum die Appeasement-Politik Hitler nicht aufhalten konnte. Gehe auf das Münchner Abkommen und die Folgen ein.",
     "Großbritannien und Frankreich wollten einen neuen großen Krieg vermeiden und machten Zugeständnisse (Rheinland, Anschluss Österreichs, Münchner Abkommen mit Abtretung des Sudetenlands). "
     "Hitler deutete das als Schwäche und brach schon im März 1939 das Abkommen durch die Besetzung der Tschechoslowakei. Sein Ziel war ohnehin der Krieg um Lebensraum im Osten. "
     "Beurteilung: Die Politik war verständlich, weil die Erinnerung an den Ersten Weltkrieg stark war, verkannte aber Hitlers Ziele.",
     ["Münchner Abkommen und Sudetenland erklärt", "Hitlers eigentliche Ziele berücksichtigt", "begründetes Urteil"])

# ------------------------------------------------------------------ Deutschland nach 1945: Besatzung und Gründung zweier Staaten (Klasse 10, LB I)
topic("nachkrieg")
mc("Wie nennt man die Situation in Deutschland unmittelbar nach dem Kriegsende im Mai 1945 oft?", ["„Stunde Null“", "„Goldene Zwanziger“", "„Wirtschaftswunder“",
   "„Gründerzeit“"], 0,
   "Der Begriff drückt das Gefühl eines totalen Zusammenbruchs aus. Historiker betonen aber, dass es auch viele Kontinuitäten gab – bei Menschen, Behörden und Denkweisen.",
   "Eine Uhrzeit, bei der alles wieder von vorn beginnt.")
multi("Wie sah das Leben vieler Menschen in Deutschland 1945/46 aus? (mehrere richtig)", ["Hunger und Lebensmittelkarten", "zerstörte Wohnungen in den Städten",
      "Suche nach vermissten Angehörigen", "Wohlstand und volle Geschäfte", "Urlaubsreisen ins Ausland"], [0, 1, 2],
      "Millionen Menschen waren obdachlos, Soldaten in Gefangenschaft, Familien auseinandergerissen. Der Winter 1946/47 war besonders hart („Hungerwinter“).",
      "Denke an die Folgen des Bombenkriegs.")
short("Wie nennt man die Frauen, die nach dem Krieg in den zerstörten Städten Schutt wegräumten und Ziegel säuberten?", ["Trümmerfrauen", "Trümmerfrau"],
      "Viele Männer waren gefallen oder in Gefangenschaft. Die Trümmerfrauen wurden zu einem Symbol des Wiederaufbaus.", "Sie räumten „Trümmer“.")
mc("Was war der „Schwarzmarkt“ in der Nachkriegszeit?", ["ein verbotener Handel, auf dem knappe Waren zu hohen Preisen oder im Tausch gehandelt wurden",
   "ein Markt für schwarze Kleidung", "ein staatliches Kaufhaus", "eine Börse in Frankfurt"], 0,
   "Das Geld (Reichsmark) war fast wertlos. Zigaretten wurden zu einer Art Ersatzwährung.", "Er war nicht erlaubt.")
mc("Was galt auf dem Schwarzmarkt nach 1945 oft als Ersatzwährung?", ["Zigaretten", "Goldmünzen aus Rom", "Euro", "Briefmarken aus der Kaiserzeit"], 0,
   "Für eine amerikanische Zigarette bekam man mehr als für viele Reichsmark-Scheine.")
tf("Nach dem Zweiten Weltkrieg mussten Millionen Deutsche aus den früheren Ostgebieten und aus Ost- und Mitteleuropa ihre Heimat verlassen.", True,
   "Richtig. Durch Flucht und Vertreibung kamen Millionen Menschen in die vier Besatzungszonen. Ihre Aufnahme und Eingliederung war eine riesige Aufgabe.")
short("Wie hieß die Konferenz im Sommer 1945, auf der die Siegermächte über die Zukunft Deutschlands berieten?", ["Potsdamer Konferenz", "Potsdam", "Konferenz von Potsdam"],
      "Sie fand im Schloss Cecilienhof in Potsdam statt. Teilnehmer waren die USA, die Sowjetunion und Großbritannien.", "Eine Stadt bei Berlin.")
match("Ordne die Teilnehmer der Potsdamer Konferenz 1945 ihrem Land zu.",
      [["Harry S. Truman", "USA"], ["Josef Stalin", "Sowjetunion"], ["Winston Churchill, später Clement Attlee", "Großbritannien"]],
      "Churchill verlor während der Konferenz die Wahl in Großbritannien und wurde von Attlee abgelöst. Frankreich war nicht eingeladen.")
match("Ordne die Grundsätze der Potsdamer Konferenz ihrer Bedeutung zu.",
      [["Demilitarisierung", "Auflösung der Wehrmacht, Verbot der Rüstung"], ["Denazifizierung", "Entfernung von Nationalsozialisten aus wichtigen Ämtern"],
       ["Demokratisierung", "Aufbau demokratischer Strukturen"], ["Dezentralisierung", "Aufteilung der Macht auf Länder und Gemeinden"]],
      "Man spricht von den „vier D“. Manchmal wird noch die Demontage (Abbau von Industrieanlagen) als fünftes D genannt.", "Alle Begriffe beginnen mit D.")
mc("Welche Linie wurde 1945 als neue Grenze zwischen Deutschland und Polen festgelegt (zunächst vorläufig)?", ["die Oder-Neiße-Linie", "die Mainlinie",
   "die Elbe-Saale-Linie", "der Limes"], 0,
   "Die Gebiete östlich davon kamen unter polnische bzw. sowjetische Verwaltung. Endgültig anerkannt wurde die Grenze erst 1990.", "Zwei Flüsse.")
short("In wie viele Besatzungszonen wurde Deutschland 1945 aufgeteilt? (Zahl)", ["4", "vier"],
      "Es gab eine amerikanische, eine britische, eine französische und eine sowjetische Zone. Berlin wurde in vier Sektoren geteilt.", "So viele Siegermächte gab es.")
match("Ordne die Besatzungszonen der Siegermacht zu.",
      [["Bayern, Hessen, Teile Württembergs, Bremen", "amerikanische Zone"], ["Nordrhein-Westfalen, Niedersachsen, Schleswig-Holstein, Hamburg", "britische Zone"],
       ["Rheinland-Pfalz, Saarland, Teile Badens und Württembergs", "französische Zone"], ["Thüringen, Sachsen, Sachsen-Anhalt, Brandenburg, Mecklenburg", "sowjetische Zone"]],
      "Thüringen gehörte zur Sowjetischen Besatzungszone (SBZ).", "Thüringen lag im Osten.")
tf("Thüringen wurde im April 1945 von amerikanischen Truppen besetzt und im Juli 1945 an die Sowjetunion übergeben.", True,
   "Richtig. Im Gegenzug zogen westliche Truppen in ihre Sektoren in West-Berlin ein. Viele Thüringer versuchten, vor dem Wechsel in den Westen zu gehen.")
mc("Wie nennt man die sowjetische Besatzungszone abgekürzt?", ["SBZ", "BRD", "NATO", "EWG"], 0,
   "Aus der SBZ ging 1949 die DDR hervor.", "S… B… Z…")
mc("Wer wurde in den Nürnberger Prozessen 1945/46 vor Gericht gestellt?", ["die Hauptkriegsverbrecher des NS-Regimes", "die Widerstandskämpfer des 20. Juli",
   "alle deutschen Soldaten", "die Regierungen der Alliierten"], 0,
   "Vor einem internationalen Militärgericht standen u. a. Göring, Heß und Ribbentrop. Zwölf Angeklagte wurden zum Tod verurteilt. Erstmals wurden Verbrechen gegen die Menschlichkeit angeklagt.")
mc("Warum gelten die Nürnberger Prozesse als Meilenstein des Völkerrechts?", ["Erstmals wurden führende Politiker und Militärs persönlich für Angriffskrieg und Verbrechen gegen die Menschlichkeit verurteilt.",
   "Sie dauerten nur einen Tag.", "Es gab keine Verteidiger.", "Alle Angeklagten wurden freigesprochen."], 0,
   "Daraus entwickelte sich später das Völkerstrafrecht, z. B. der Internationale Strafgerichtshof in Den Haag.")
short("Wie nennt man die Überprüfung der Deutschen auf ihre Verstrickung in den Nationalsozialismus nach 1945?", ["Entnazifizierung", "Denazifizierung"],
      "Millionen Fragebögen wurden ausgewertet. Viele Belastete wurden als „Mitläufer“ eingestuft. In der Bevölkerung nannte man die Bescheinigungen spöttisch „Persilscheine“.",
      "„Nazi“ steckt im Wort.")
mc("Was war ein „Persilschein“ in der Nachkriegszeit?", ["eine Bescheinigung, die jemanden von NS-Belastung „reinwaschen“ sollte",
   "ein Gutschein für Waschpulver", "ein Fahrschein für die Eisenbahn", "ein Ausweis für Flüchtlinge"], 0,
   "Bekannte oder Pfarrer bestätigten, dass jemand kein überzeugter Nazi gewesen sei. Der Name spielt auf ein Waschmittel an.", "Persil ist ein Waschmittel.")
mc("Was war das sowjetische „Speziallager Nr. 2“ in Buchenwald (1945–1950)?", ["ein Internierungslager, in dem Tausende ohne Gerichtsverfahren festgehalten wurden und viele starben",
   "ein Erholungsheim für Soldaten", "eine Schule", "ein Museum"], 0,
   "Inhaftiert waren NS-Funktionäre, aber auch viele Unschuldige und Jugendliche. Die Gedenkstätte Buchenwald erinnert auch an diese zweite Geschichte des Ortes.")
short("Wie hieß die Partei, die 1946 in der SBZ durch die Zwangsvereinigung von KPD und SPD entstand? (Abkürzung)", ["SED", "Sozialistische Einheitspartei Deutschlands"],
      "SED steht für Sozialistische Einheitspartei Deutschlands. Sozialdemokraten, die sich widersetzten, wurden verfolgt.", "Drei Buchstaben, mit S am Anfang.")
mc("Was bedeutete die „Bodenreform“ in der SBZ 1945?", ["Großgrundbesitzer mit mehr als 100 Hektar wurden entschädigungslos enteignet; das Land wurde an Neubauern verteilt.",
   "Alle Bauern bekamen mehr Land aus dem Westen.", "Felder wurden in Parks umgewandelt.", "Bauern durften Land frei kaufen."], 0,
   "Die Parole lautete „Junkerland in Bauernhand“. Später mussten viele Neubauern ihr Land in Genossenschaften (LPG) einbringen.", "„Junkerland in Bauernhand“.")
mc("Wie entwickelten sich die Ziele der Westmächte und der Sowjetunion in Deutschland nach 1945?", ["Sie entfernten sich immer weiter voneinander: Marktwirtschaft und Demokratie im Westen, sozialistischer Umbau im Osten.",
   "Sie blieben völlig gleich.", "Beide wollten den Kaiser zurück.", "Beide wollten Deutschland sofort vereinen."], 0,
   "Mit dem beginnenden Kalten Krieg zerbrach die Zusammenarbeit der Siegermächte. Die Teilung Deutschlands wurde wahrscheinlicher.")
short("Wie hieß das amerikanische Wiederaufbauprogramm für Europa ab 1948?", ["Marshallplan", "Marshall-Plan", "ERP", "European Recovery Program"],
      "Benannt nach US-Außenminister George C. Marshall. Die Westzonen erhielten Kredite und Waren. Die Sowjetunion lehnte für sich und ihren Machtbereich ab.",
      "Benannt nach einem US-Außenminister.")
mc("Warum lehnte die Sowjetunion den Marshallplan für sich und die Länder in ihrem Machtbereich ab?", ["Sie fürchtete amerikanischen Einfluss und eine Bindung an die westliche Marktwirtschaft.",
   "Sie hatte keine Kriegsschäden.", "Die USA hatten ihr die Teilnahme verboten.", "Sie war schon reicher als die USA."], 0,
   "So vertiefte der Marshallplan die Spaltung Europas in West und Ost.")
mc("Was war die „Bizone“ (1947)?", ["der wirtschaftliche Zusammenschluss der amerikanischen und britischen Zone", "ein Teil Berlins",
   "ein Bündnis von Frankreich und der Sowjetunion", "eine Zone mit zwei Hauptstädten"], 0,
   "1948/49 kam die französische Zone hinzu (Trizone). Daraus entstand später die Bundesrepublik.", "„Bi“ bedeutet „zwei“.")
year("In welchem Jahr wurde in den Westzonen die D-Mark eingeführt (Währungsreform)?", 1948,
     "Am 20. Juni 1948 wurde die Reichsmark abgelöst. Über Nacht füllten sich die Schaufenster, weil Händler ihre Waren nicht mehr zurückhielten.")
mc("Wie reagierte die Sowjetunion im Juni 1948 auf die Währungsreform in den Westzonen?", ["Sie sperrte alle Land- und Wasserwege nach West-Berlin (Berlin-Blockade).",
   "Sie führte ebenfalls die D-Mark ein.", "Sie zog sich aus Deutschland zurück.", "Sie trat der NATO bei."], 0,
   "Die Sowjetunion wollte die Westmächte aus Berlin drängen. Auch im Osten wurde eine eigene neue Währung eingeführt.", "Berlin lag mitten in der SBZ.")
short("Wie nennt man die Versorgung West-Berlins mit Flugzeugen während der Blockade 1948/49?", ["Luftbrücke", "Berliner Luftbrücke"],
      "Fast ein Jahr lang flogen amerikanische und britische Flugzeuge Lebensmittel, Kohle und Medikamente ein. Die Berliner nannten sie „Rosinenbomber“.", "Eine „Brücke“ durch die Luft.")
tf("Die Berlin-Blockade machte aus den einstigen Besatzern in den Augen vieler West-Berliner Schutzmächte.", True,
   "Richtig. Die Luftbrücke veränderte das Verhältnis der Westdeutschen zu den Amerikanern und Briten grundlegend.")
short("Wie heißt die Verfassung der Bundesrepublik Deutschland, die am 23. Mai 1949 verkündet wurde?", ["Grundgesetz", "das Grundgesetz", "GG"],
      "Man nannte sie bewusst nicht „Verfassung“, weil sie nur vorläufig bis zu einer Wiedervereinigung gelten sollte. Seit 1990 gilt sie für ganz Deutschland.", "Das „Grund…“ für alle Gesetze.")
mc("Wie hieß das Gremium, das 1948/49 in Bonn das Grundgesetz ausarbeitete?", ["Parlamentarischer Rat", "Volkskammer", "Reichstag", "Bundesrat"], 0,
   "Ihm gehörten 65 stimmberechtigte Mitglieder an, darunter vier Frauen. Präsident war Konrad Adenauer.", "Ein „Rat“ aus Parlamentariern.")
mc("Welche Lehre aus der Weimarer Republik zog das Grundgesetz?", ["Der Bundespräsident erhielt nur wenige Befugnisse, und es gibt kein Notverordnungsrecht wie Artikel 48.",
   "Der Präsident wurde mächtiger als je zuvor.", "Grundrechte wurden abgeschafft.", "Es gab keine Wahlen mehr."], 0,
   "Außerdem: Grundrechte stehen gleich am Anfang, der Kanzler kann nur durch ein konstruktives Misstrauensvotum gestürzt werden, und die Demokratie ist „wehrhaft“.")
short("Wer wurde 1949 der erste Bundeskanzler der Bundesrepublik Deutschland?", ["Konrad Adenauer", "Adenauer"],
      "Adenauer (CDU) war bis 1963 Kanzler. Vor 1933 war er Oberbürgermeister von Köln gewesen.", "Vorname: Konrad.")
year("In welchem Jahr wurden sowohl die Bundesrepublik Deutschland als auch die DDR gegründet?", 1949,
     "Die Bundesrepublik entstand im Mai 1949 mit dem Grundgesetz, die DDR am 7. Oktober 1949.")
mc("An welchem Tag wurde die DDR gegründet?", ["7. Oktober 1949", "23. Mai 1949", "17. Juni 1953", "13. August 1961"], 0,
   "Der 7. Oktober war in der DDR Nationalfeiertag („Tag der Republik“).", "Im Herbst 1949.")
match("Ordne die Ämter in den beiden deutschen Staaten 1949 den Personen zu.",
      [["Konrad Adenauer", "erster Bundeskanzler"], ["Theodor Heuss", "erster Bundespräsident"], ["Wilhelm Pieck", "erster Präsident der DDR"],
       ["Otto Grotewohl", "erster Ministerpräsident der DDR"]],
      "Die eigentliche Macht in der DDR lag aber nicht bei Staat und Regierung, sondern bei der SED-Führung um Walter Ulbricht.")
mc("Welche Stadt wurde vorläufiger Regierungssitz der Bundesrepublik?", ["Bonn", "Frankfurt am Main", "Berlin", "München"], 0,
   "Bonn war bewusst eine kleine Stadt – als Zeichen, dass die Teilung vorläufig sein sollte. Seit 1991 ist Berlin Hauptstadt.", "Eine Stadt am Rhein.")
tf("Die Gründung der DDR war das Ergebnis freier Wahlen der Bevölkerung in der SBZ.", False,
   "Falsch. Die Volkskammer ging aus einem Volkskongress hervor, für den nur über eine Einheitsliste abgestimmt werden konnte. Freie Wahlen gab es in der DDR erst 1990.")
order("Bringe die Ereignisse von 1945 bis 1949 in die richtige Reihenfolge.",
      ["Kapitulation der Wehrmacht", "Potsdamer Konferenz", "Gründung der SED", "Bildung der Bizone", "Währungsreform und Beginn der Berlin-Blockade",
       "Verkündung des Grundgesetzes", "Gründung der DDR"],
      "Mai 1945 – Juli/Aug. 1945 – April 1946 – Jan. 1947 – Juni 1948 – Mai 1949 – Okt. 1949.", "Erst Kriegsende, am Ende zwei Staaten.")
cloze("Nach 1945 wurde Deutschland in vier ___ aufgeteilt, die Hauptstadt Berlin in vier ___.",
      [["Besatzungszonen", "Zonen"], ["Sektoren", "Sektor"]], "Berlin lag mitten in der sowjetischen Zone.", "Für Berlin verwendete man ein anderes Wort als für Deutschland.")
cloze("Im Juni 1948 wurde in den Westzonen die ___ eingeführt. Die Sowjetunion antwortete mit der Blockade ___.",
      [["D-Mark", "Deutsche Mark", "DM"], ["Berlins", "West-Berlins", "Westberlins", "Berlin"]],
      "Die Währungsreform war ein wichtiger Schritt zur Gründung eines Weststaats.")
cloze("Die Bundesrepublik wurde am 23. Mai 1949 mit der Verkündung des ___ gegründet, die DDR am 7. ___ 1949.",
      [["Grundgesetzes", "Grundgesetz"], ["Oktober"]],
      "Damit war die Teilung Deutschlands für 40 Jahre besiegelt.", "Der Monat liegt im Herbst.")
mc("Welche Stadt wurde 1950 Landeshauptstadt Thüringens?", ["Erfurt", "Weimar", "Jena", "Gotha"], 0,
   "Von 1920 bis 1950 war Weimar Hauptstadt. 1952 wurden die Länder in der DDR aufgelöst und durch Bezirke ersetzt; seit 1990 ist Erfurt wieder Landeshauptstadt.",
   "Die heutige Landeshauptstadt.")
mc("Was ersetzte 1952 in der DDR die Länder wie Thüringen?", ["Bezirke, z. B. Erfurt, Gera und Suhl", "Kantone", "Bundesstaaten", "Provinzen der Sowjetunion"], 0,
   "Die Länder wurden aufgelöst, um die Macht in Ost-Berlin zu bündeln. Erst 1990 entstand Thüringen neu.", "Drei davon lagen auf dem Gebiet Thüringens.")
mc("Welche Quelle eignet sich besonders, um die Alltagserfahrungen der Menschen nach Kriegsende zu untersuchen?", ["Zeitzeugenberichte und Tagebücher",
   "ein Gesetzestext von 1871", "eine Karte des Römischen Reiches", "ein Schulbuch von heute über die Steinzeit"], 0,
   "Zeitzeugen erzählen aus eigener Sicht. Ihre Erinnerungen können sich mit der Zeit verändern und sollten mit anderen Quellen verglichen werden.")
tf("Ein Zeitzeugenbericht, der 60 Jahre nach dem Ereignis aufgezeichnet wurde, gibt das Erlebte immer völlig genau wieder.", False,
   "Falsch. Erinnerungen werden im Lauf des Lebens geprägt, verändert und ergänzt. Zeitzeugenberichte sind wertvoll, müssen aber kritisch geprüft werden.")
mc("Was zeigt eine Geschichtskarte zu den Besatzungszonen 1945–1949?", ["die Aufteilung Deutschlands und Berlins unter den vier Siegermächten und die neue Ostgrenze",
   "die Grenzen des Römischen Reiches", "die Bundesländer von heute", "die Kolonien des Kaiserreichs"], 0,
   "Beim Lesen einer Geschichtskarte achtet man auf Titel, Zeitraum, Legende und Maßstab.", "Achte auf Zeitraum und Thema.")
mc("Woran erinnert die Gedenkstätte Buchenwald heute?", ["an die Opfer des KZ Buchenwald 1937–1945 und an die Opfer des sowjetischen Speziallagers 1945–1950",
   "nur an die Weimarer Klassik", "an den Bau der Berliner Mauer", "an die Reformation"], 0,
   "Der Ort hat eine doppelte Geschichte. Das Gedenken an beide Lager wird klar unterschieden: Die NS-Verbrechen dürfen nicht gleichgesetzt oder relativiert werden.")
free("Erkläre, wie es zwischen 1945 und 1949 zur Gründung zweier deutscher Staaten kam. Nenne mindestens drei Schritte.",
     "Nach der Kapitulation teilten die Siegermächte Deutschland in vier Besatzungszonen. Mit dem Kalten Krieg zerbrach die Zusammenarbeit. Im Westen: Bizone 1947, "
     "Marshallplan, Währungsreform 1948, Parlamentarischer Rat und Grundgesetz (Mai 1949). Im Osten: Bodenreform, Zwangsvereinigung zur SED 1946, Berlin-Blockade, "
     "Gründung der DDR am 7. Oktober 1949. Beide Staaten wurden in die Blöcke ihrer Schutzmächte eingebunden.",
     ["mindestens drei Schritte", "Zusammenhang mit dem Gegensatz der Siegermächte erklärt"])

# ------------------------------------------------------------------ Kalter Krieg: Supermächte zwischen Konfrontation und Entspannung (Klasse 10, LB I)
topic("kalterkrieg")
mc("Was versteht man unter dem „Kalten Krieg“?", ["den Konflikt zwischen den USA und der Sowjetunion mit ihren Verbündeten, der ohne direkten Krieg zwischen den Supermächten geführt wurde",
   "einen Krieg in der Arktis", "den Zweiten Weltkrieg im Winter", "einen Handelsstreit zwischen Frankreich und England"], 0,
   "„Kalt“ bedeutet: Die Supermächte kämpften nicht direkt gegeneinander, sondern mit Wettrüsten, Propaganda, Wirtschaft und Stellvertreterkriegen.",
   "Was wäre ein „heißer“ Krieg?")
match("Ordne die Merkmale den beiden Blöcken im Kalten Krieg zu.",
      [["USA", "Demokratie und Marktwirtschaft"], ["Sowjetunion", "Einparteiendiktatur und Planwirtschaft"]],
      "Es war ein Konflikt zwischen zwei politischen und wirtschaftlichen Systemen. Beide Seiten sahen ihr System als überlegen an.")
short("Wie nannte Winston Churchill 1946 die Grenze, die Europa in einen westlichen und einen sowjetisch beherrschten Teil trennte?", ["Eiserner Vorhang", "Eiserne Vorhang", "eiserner Vorhang"],
      "In einer Rede in Fulton (USA) sprach Churchill von einem Vorhang „von Stettin an der Ostsee bis Triest an der Adria“.", "Ein Vorhang aus Metall.")
mc("Was besagte die Truman-Doktrin von 1947?", ["Die USA wollten freie Völker unterstützen, die sich gegen kommunistische Unterwerfung wehrten.",
   "Die USA wollten sich aus Europa zurückziehen.", "Die USA wollten mit der Sowjetunion ein Bündnis schließen.", "Die USA wollten alle Atomwaffen abschaffen."], 0,
   "Ziel war die „Eindämmung“ (Containment) des sowjetischen Einflusses. Der Marshallplan war ihr wirtschaftlicher Teil.", "Benannt nach dem US-Präsidenten.")
short("Mit welchem englischen Begriff bezeichnet man die US-Politik der „Eindämmung“ des Kommunismus?", ["Containment", "Containmentpolitik", "Containment-Politik"],
      "Die USA wollten verhindern, dass sich der sowjetische Einfluss weiter ausbreitet.", "Englisch „to contain“ = eindämmen.")
year("In welchem Jahr wurde das westliche Verteidigungsbündnis NATO gegründet?", 1949,
     "Zwölf Staaten gründeten im April 1949 die NATO, darunter die USA, Kanada, Großbritannien und Frankreich. Die Bundesrepublik trat 1955 bei.")
year("In welchem Jahr gründeten die Sowjetunion und ihre Verbündeten den Warschauer Pakt?", 1955,
     "Der Warschauer Pakt war die Antwort auf den NATO-Beitritt der Bundesrepublik. Die DDR gehörte von Anfang an dazu.")
match("Ordne die Bündnisse und Organisationen dem richtigen Block zu.",
      [["NATO", "westliches Militärbündnis"], ["Warschauer Pakt", "östliches Militärbündnis"], ["EWG (Europäische Wirtschaftsgemeinschaft)", "westlicher Wirtschaftsverbund"],
       ["RGW (Rat für gegenseitige Wirtschaftshilfe)", "östlicher Wirtschaftsverbund"]],
      "Beide deutschen Staaten wurden fest in die Bündnisse ihres Blocks eingebunden.")
mc("Was ist ein „Stellvertreterkrieg“?", ["ein Krieg, in dem die Supermächte nicht direkt gegeneinander kämpfen, sondern verschiedene Seiten in einem anderen Land unterstützen",
   "ein Krieg, den ein Vizepräsident führt", "ein Krieg ohne Soldaten", "ein Krieg zwischen Stellvertretern im Parlament"], 0,
   "Beispiele sind der Koreakrieg (1950–1953), der Vietnamkrieg und der Krieg in Afghanistan.")
mc("Was war das Ergebnis des Koreakriegs (1950–1953)?", ["Korea blieb geteilt in einen kommunistischen Norden und einen westlich orientierten Süden.",
   "Korea wurde vereinigt.", "Korea wurde Teil Japans.", "Die USA eroberten China."], 0,
   "Der Waffenstillstand von 1953 gilt bis heute. Einen Friedensvertrag gibt es nicht.", "Die Teilung besteht noch heute.")
mc("Was bedeutet „Wettrüsten“ im Kalten Krieg?", ["Beide Seiten bauten immer mehr und stärkere Waffen, vor allem Atomwaffen, um der anderen überlegen zu sein.",
   "Ein Wettlauf bei den Olympischen Spielen.", "Ein gemeinsames Abrüstungsprogramm.", "Ein Rennen zum Mond ohne Waffen."], 0,
   "Ab 1949 hatte auch die Sowjetunion die Atombombe. Später besaßen beide Seiten genug Waffen, um die Erde mehrfach zu zerstören.")
mc("Was bedeutet das „Gleichgewicht des Schreckens“?", ["Keine Seite griff an, weil jede wusste, dass ein Atomkrieg auch sie selbst vernichten würde.",
   "Beide Seiten hatten gleich viele Soldaten.", "Beide Seiten hatten keine Atomwaffen.", "Die Supermächte hatten Angst vor Gespenstern."], 0,
   "Die Abschreckung verhinderte einen großen Krieg – aber die Welt lebte in ständiger Angst vor der Vernichtung.", "Es geht um Abschreckung.")
short("Wie hieß der erste künstliche Erdsatellit, den die Sowjetunion 1957 ins All schoss?", ["Sputnik", "Sputnik 1"],
      "Der „Sputnik-Schock“ erschreckte die USA: Die Sowjetunion schien technisch überlegen. Der Wettlauf ins All begann.", "Russisch für „Begleiter“.")
year("In welchem Jahr landeten erstmals Menschen auf dem Mond?", 1969,
     "Am 20./21. Juli 1969 betraten die US-Astronauten Neil Armstrong und Buzz Aldrin den Mond. Die USA hatten den Wettlauf ins All damit für sich entschieden.")
mc("Was löste 1962 die Kubakrise aus?", ["Die Sowjetunion stationierte Atomraketen auf Kuba, nur rund 150 km vor der US-Küste.",
   "Kuba griff die USA an.", "Die USA besetzten Moskau.", "Die Berliner Mauer wurde gebaut."], 0,
   "Die USA verhängten eine Seeblockade. Die Welt stand am Rand eines Atomkriegs. Schließlich zog die Sowjetunion die Raketen ab, die USA ihre aus der Türkei.",
   "Eine Insel in der Karibik.")
match("Ordne die Staatschefs der Kubakrise ihrem Land zu.", [["John F. Kennedy", "USA"], ["Nikita Chruschtschow", "Sowjetunion"], ["Fidel Castro", "Kuba"]],
      "Kennedy und Chruschtschow fanden in letzter Minute einen Kompromiss.")
mc("Welche Lehre zogen die Supermächte aus der Kubakrise?", ["Sie richteten 1963 eine direkte Fernschreibverbindung („heißer Draht“) zwischen Washington und Moskau ein.",
   "Sie brachen alle Kontakte ab.", "Sie verdoppelten sofort ihre Atomraketen auf Kuba.", "Sie lösten die UNO auf."], 0,
   "Missverständnisse sollten in Krisen schnell geklärt werden. Es folgten erste Verträge, z. B. das Verbot von Atomtests in der Atmosphäre (1963).",
   "Eine Verbindung für Krisen.")
mc("Was geschah 1956 in Ungarn?", ["Ein Volksaufstand gegen die kommunistische Herrschaft wurde von sowjetischen Panzern niedergeschlagen.",
   "Ungarn trat der NATO bei.", "Ungarn wurde Teil Österreichs.", "In Ungarn fanden die Olympischen Spiele statt."], 0,
   "Der Westen griff nicht ein. Das zeigte: Die Supermächte respektierten im Ernstfall die Einflusszonen der anderen Seite.")
short("Wie nennt man den Versuch, 1968 in der Tschechoslowakei einen „Sozialismus mit menschlichem Antlitz“ zu schaffen?", ["Prager Frühling", "der Prager Frühling"],
      "Im August 1968 marschierten Truppen des Warschauer Pakts ein und beendeten die Reformen. Die DDR unterstützte die Niederschlagung politisch.", "Eine Hauptstadt und eine Jahreszeit.")
mc("Was war der Vietnamkrieg?", ["ein langer Krieg, in dem die USA Südvietnam gegen das kommunistische Nordvietnam unterstützten",
   "ein Krieg zwischen China und Japan", "ein Bürgerkrieg in Frankreich", "ein Krieg der Sowjetunion gegen die USA in Europa"], 0,
   "Die USA zogen sich 1973 zurück, 1975 eroberte der Norden den Süden. Proteste gegen den Krieg prägten eine ganze Generation auch in Westeuropa.")
mc("Was versteht man unter „Entspannungspolitik“ (Détente)?", ["eine Phase, in der beide Seiten verhandelten, Verträge schlossen und Spannungen abbauten",
   "die Abschaffung aller Armeen", "einen Urlaub der Politiker", "die Auflösung der NATO"], 0,
   "Vor allem in den 1970er-Jahren gab es Rüstungskontrollverträge wie SALT I (1972) und die KSZE-Schlussakte von Helsinki (1975).")
mc("Was regelte die KSZE-Schlussakte von Helsinki 1975?", ["Unverletzlichkeit der Grenzen in Europa, Zusammenarbeit und die Achtung der Menschenrechte",
   "die Wiedervereinigung Deutschlands", "die Auflösung des Warschauer Pakts", "den Bau der Berliner Mauer"], 0,
   "Auf die Menschenrechtsartikel beriefen sich später Bürgerrechtler im Osten, z. B. bei Ausreiseanträgen in der DDR.", "KSZE = Konferenz über Sicherheit und Zusammenarbeit in Europa.")
mc("Welches Ereignis beendete Ende 1979 die Phase der Entspannung?", ["der Einmarsch sowjetischer Truppen in Afghanistan", "die Mondlandung",
   "der Bau der Berliner Mauer", "der Koreakrieg"], 0,
   "Die USA und viele andere Staaten boykottierten daraufhin die Olympischen Spiele 1980 in Moskau. 1984 boykottierte der Ostblock die Spiele in Los Angeles.")
mc("Was beinhaltete der NATO-Doppelbeschluss von 1979?", ["Angebot von Abrüstungsverhandlungen und – falls diese scheitern – Stationierung neuer Mittelstreckenraketen in Westeuropa",
   "die Auflösung der NATO", "den Beitritt der Sowjetunion zur NATO", "den Abzug aller US-Truppen aus Europa"], 0,
   "Der Beschluss löste in der Bundesrepublik eine große Friedensbewegung mit Massenprotesten aus.", "„Doppel“ – zwei Teile.")
short("Wie hieß der sowjetische Staatschef, der ab 1985 mit Reformen das Ende des Kalten Krieges einleitete?", ["Michail Gorbatschow", "Gorbatschow", "Gorbachev", "Michail Gorbachev"],
      "Gorbatschow setzte auf Offenheit und Umbau und verzichtete darauf, die Staaten Osteuropas mit Gewalt im sowjetischen Machtbereich zu halten.", "Vorname: Michail.")
match("Ordne Gorbatschows Reformbegriffe ihrer Bedeutung zu.", [["Glasnost", "Offenheit, mehr Meinungsfreiheit"], ["Perestroika", "Umbau von Wirtschaft und Staat"]],
      "Die Reformen sollten die Sowjetunion retten. Sie beschleunigten aber ihren Zerfall.")
mc("Was regelte der INF-Vertrag von 1987 zwischen den USA und der Sowjetunion?", ["die Abschaffung aller landgestützten atomaren Mittelstreckenraketen",
   "den Bau neuer Atombomben", "die Teilung Berlins", "die Gründung der NATO"], 0,
   "Erstmals wurde eine ganze Klasse von Atomwaffen vernichtet. Ein großer Schritt zur Abrüstung.")
year("In welchem Jahr löste sich die Sowjetunion auf?", 1991,
     "Im Dezember 1991 erklärten die Sowjetrepubliken ihre Unabhängigkeit, Gorbatschow trat zurück. Damit war der Kalte Krieg endgültig vorbei.")
order("Bringe die Ereignisse des Kalten Krieges in die richtige Reihenfolge.",
      ["Truman-Doktrin", "Gründung der NATO", "Koreakrieg beginnt", "Gründung des Warschauer Pakts", "Kubakrise", "KSZE-Schlussakte von Helsinki",
       "Auflösung der Sowjetunion"],
      "1947 – 1949 – 1950 – 1955 – 1962 – 1975 – 1991.", "Am Anfang stand eine Erklärung des US-Präsidenten.")
order("Bringe die Phasen des Ost-West-Konflikts in die richtige Reihenfolge.",
      ["Entstehung der Blöcke und erste Krisen (Berlin-Blockade, Korea)", "Höhepunkt der Konfrontation (Mauerbau, Kubakrise)", "Entspannungspolitik und Verträge",
       "erneute Verschärfung („Zweiter Kalter Krieg“)", "Reformen Gorbatschows und Ende des Konflikts"],
      "Der Kalte Krieg verlief in Wellen von Konfrontation und Entspannung. Ein Längsschnitt macht diese Phasen sichtbar.", "Es beginnt mit der Blockbildung.")
cloze("Im Kalten Krieg standen sich die ___ und die ___ als Supermächte gegenüber.",
      [["USA", "Vereinigten Staaten", "Vereinigte Staaten"], ["Sowjetunion", "UdSSR"]],
      "Beide waren die großen Sieger des Zweiten Weltkriegs.", "Die beiden Sieger mit den meisten Atomwaffen.")
cloze("Das westliche Militärbündnis heißt ___, das östliche hieß ___.",
      [["NATO", "Nato"], ["Warschauer Pakt", "Warschauer Vertrag"]], "Die NATO besteht bis heute, der Warschauer Pakt löste sich 1991 auf.")
cloze("1962 brachte die ___ die Welt an den Rand eines Atomkriegs. Danach wurde der „heiße ___“ eingerichtet.",
      [["Kubakrise", "Kuba-Krise"], ["Draht"]], "Kennedy und Chruschtschow lösten die Krise durch geheime Absprachen.")
tf("Im Kalten Krieg kam es nie zu einem direkten großen Krieg zwischen den USA und der Sowjetunion.", True,
   "Richtig. Die atomare Abschreckung verhinderte ihn. In anderen Weltregionen gab es aber viele Kriege mit Millionen Toten.")
tf("Die Entspannungspolitik bedeutete, dass sich die Systeme in Ost und West einander anglichen.", False,
   "Falsch. Die Gegensätze blieben bestehen. Man wollte aber das Risiko eines Krieges senken und praktische Verbesserungen für die Menschen erreichen.")
mc("Welche Rolle spielte Deutschland im Kalten Krieg?", ["Es war geteilt und lag direkt an der Grenze der Blöcke – im Kriegsfall wäre es Hauptschlachtfeld gewesen.",
   "Es war neutral wie die Schweiz.", "Es gehörte vollständig zur NATO.", "Es spielte keine Rolle."], 0,
   "Auf deutschem Boden standen Hunderttausende Soldaten beider Seiten und viele Atomwaffen.")
mc("Was zeigt eine Karikatur, in der zwei Männer auf je einer Atombombe sitzen und sich die Hand reichen wollen?", ["die Spannung zwischen Abrüstungswunsch und Bedrohung im Kalten Krieg",
   "ein Sportereignis", "die Gründung der EU", "einen Handelsvertrag über Bananen"], 0,
   "Karikaturen bringen komplizierte Lagen mit Übertreibung auf den Punkt. Beim Deuten fragt man: Wer ist dargestellt, was ist das Problem, welche Meinung vertritt der Zeichner?")
mc("Welcher US-Präsident forderte 1987 in Berlin: „Mr. Gorbachev, tear down this wall!“?", ["Ronald Reagan", "John F. Kennedy", "Richard Nixon", "Bill Clinton"], 0,
   "Reagan sprach vor dem Brandenburger Tor. Zwei Jahre später fiel die Mauer tatsächlich.", "Er war vorher Schauspieler.")
mc("Welcher US-Präsident sagte 1963 in West-Berlin den berühmten Satz „Ich bin ein Berliner“?", ["John F. Kennedy", "Ronald Reagan", "Harry S. Truman", "Dwight D. Eisenhower"], 0,
   "Kennedy versicherte den West-Berlinern, dass die USA zu ihnen stehen. Die Rede fand vor dem Rathaus Schöneberg statt.", "Er wurde im selben Jahr ermordet.")
multi("Welche Bereiche umfasste der Systemwettbewerb zwischen Ost und West? (mehrere richtig)", ["Rüstung und Militär", "Raumfahrt", "Sport, z. B. Olympische Spiele",
      "Wirtschaft und Lebensstandard", "gemeinsame Wahlen in ganz Europa"], [0, 1, 2, 3],
      "Jede Seite wollte zeigen, dass ihr System besser ist – bis hin zu Medaillenspiegeln bei Olympia.")
mc("Was bedeutet der Begriff „bipolare Welt“?", ["eine Weltordnung mit zwei Machtzentren, um die sich die anderen Staaten gruppieren", "eine Welt mit zwei Nordpolen",
   "eine Welt ohne Staaten", "eine Welt mit nur einer Supermacht"], 0,
   "Nach 1991 sprach man von einer „unipolaren“ Welt mit den USA als einziger Supermacht, heute oft von einer „multipolaren“ Welt.", "„bi“ = zwei, „Pol“ = Zentrum.")
mc("Welche Staaten nannte man im Kalten Krieg „blockfrei“?", ["Staaten, die sich keinem der beiden Blöcke anschlossen, z. B. Indien und Jugoslawien",
   "alle Staaten der NATO", "nur die Sowjetunion", "alle Staaten Europas"], 0,
   "Die Bewegung der Blockfreien wurde 1961 gegründet. Viele frisch unabhängige Staaten in Afrika und Asien wollten sich nicht vereinnahmen lassen.")
year("In welchem Jahr zündete die Sowjetunion ihre erste Atombombe?", 1949,
     "Damit endete das amerikanische Atomwaffenmonopol von 1945. Das atomare Wettrüsten begann.", "Im selben Jahr wurden NATO, Bundesrepublik und DDR gegründet.")
mc("Wie nennt man die Lehre, dass die Sowjetunion in die Angelegenheiten sozialistischer Staaten eingreifen dürfe, wenn dort der Sozialismus gefährdet sei?",
   ["Breschnew-Doktrin", "Truman-Doktrin", "Hallstein-Doktrin", "Monroe-Doktrin"], 0,
   "Sie wurde nach dem Einmarsch in die Tschechoslowakei 1968 formuliert. Gorbatschow gab sie Ende der 1980er-Jahre auf.", "Benannt nach dem sowjetischen Parteichef ab 1964.")
tf("Die Sowjetunion schickte 1957 mit dem Satelliten Sputnik und 1961 mit Juri Gagarin den ersten Menschen ins All.", True,
   "Richtig. Gagarin umrundete am 12. April 1961 die Erde. Die USA antworteten mit dem Apollo-Programm.", "Die Sowjetunion lag im Weltraum zunächst vorn.")
mc("Was war das Ziel des US-Präsidenten Ronald Reagan in den 1980er-Jahren?", ["den Druck auf die Sowjetunion durch starke Aufrüstung zu erhöhen",
   "die NATO aufzulösen", "die Sowjetunion zu einem Verbündeten im Warschauer Pakt zu machen", "alle Truppen aus Europa abzuziehen"], 0,
   "Reagan nannte die Sowjetunion ein „Reich des Bösen“. Später verhandelte er aber mit Gorbatschow über Abrüstung.", "Es war die Zeit des „Zweiten Kalten Krieges“.")
match("Ordne die Krisen des Kalten Krieges dem Ort zu.", [["Blockade 1948/49", "Berlin"], ["Raketenkrise 1962", "Kuba"], ["Volksaufstand 1956", "Ungarn"],
      ["Einmarsch 1979", "Afghanistan"]],
      "Der Kalte Krieg war ein weltweiter Konflikt mit Krisenherden auf mehreren Kontinenten.", "Eine Krise fand in einer deutschen Stadt statt.")
mc("Welche Bedeutung hatte die Mondlandung 1969 im Kalten Krieg?", ["Sie war ein Prestigeerfolg der USA im Wettlauf mit der Sowjetunion.",
   "Sie beendete den Kalten Krieg.", "Sie war ein gemeinsames Projekt beider Supermächte.", "Sie hatte keinen Bezug zum Kalten Krieg."], 0,
   "Präsident Kennedy hatte 1961 das Ziel ausgegeben, noch in diesem Jahrzehnt einen Menschen auf den Mond zu bringen.", "Wer war im All zunächst vorn gewesen?")
tf("Nach dem Ende des Kalten Krieges traten viele ehemalige Staaten des Warschauer Pakts der NATO und der EU bei.", True,
   "Richtig. Polen, Tschechien und Ungarn traten 1999 der NATO bei, 2004 folgten weitere Staaten. 2004 wurden auch viele von ihnen Mitglied der EU.",
   "Denke an Polen oder Tschechien heute.")
free("Stelle die Politik der Supermächte im Kalten Krieg als Längsschnitt dar: Nenne je ein Beispiel für Konfrontation und für Entspannung und erkläre, warum der Konflikt endete.",
     "Konfrontation: z. B. Berlin-Blockade 1948/49, Koreakrieg, Mauerbau 1961, Kubakrise 1962, Afghanistan 1979, Wettrüsten. Entspannung: z. B. heißer Draht 1963, "
     "SALT I 1972, KSZE-Schlussakte 1975, INF-Vertrag 1987. Ende: Wirtschaftliche Schwäche der Sowjetunion, Reformen Gorbatschows (Glasnost, Perestroika), Verzicht auf Gewalt "
     "gegenüber Osteuropa, Revolutionen 1989 und Auflösung der Sowjetunion 1991.",
     ["Beispiel für Konfrontation", "Beispiel für Entspannung", "Gründe für das Ende genannt"])

# ------------------------------------------------------------------ Zwei deutsche Staaten 1949–1989 (Klasse 10, LB I)
topic("teilung")
match("Vergleiche die beiden deutschen Staaten: Ordne die Merkmale zu.",
      [["Bundesrepublik: politisches System", "parlamentarische Demokratie mit freien Wahlen"], ["DDR: politisches System", "Diktatur der SED mit Einheitslisten bei Wahlen"],
       ["Bundesrepublik: Wirtschaft", "Soziale Marktwirtschaft"], ["DDR: Wirtschaft", "zentrale Planwirtschaft"]],
      "Der Vergleich von Demokratie und Diktatur ist ein Schwerpunkt bei der Betrachtung der deutsch-deutschen Geschichte.")
short("Wie heißt das Wirtschaftssystem der Bundesrepublik, das freien Wettbewerb mit sozialem Ausgleich verbindet?", ["Soziale Marktwirtschaft", "soziale Marktwirtschaft"],
      "Als „Vater“ der Sozialen Marktwirtschaft gilt Wirtschaftsminister Ludwig Erhard.", "Markt + sozial.")
mc("Wie nennt man den schnellen wirtschaftlichen Aufschwung in der Bundesrepublik in den 1950er-Jahren?", ["Wirtschaftswunder", "Gründerkrach", "Inflation", "Planerfüllung"], 0,
   "Vollbeschäftigung, steigende Löhne und Konsum prägten die Zeit. Bald wurden sogar Arbeitskräfte aus dem Ausland angeworben („Gastarbeiter“).",
   "Es schien wie ein „Wunder“.")
mc("Was ist eine „Planwirtschaft“, wie es sie in der DDR gab?", ["Der Staat legt in Plänen fest, was, wie viel und zu welchem Preis produziert wird.",
   "Jeder Betrieb entscheidet selbst, was er herstellt.", "Preise entstehen durch Angebot und Nachfrage.", "Es gibt keine Fabriken."], 0,
   "Die Betriebe waren meist Volkseigentum (VEB). Häufige Folge: Mangel an bestimmten Waren und lange Wartezeiten.")
match("Ordne die DDR-Abkürzungen zu.",
      [["SED", "Staatspartei: Sozialistische Einheitspartei Deutschlands"], ["MfS (Stasi)", "Ministerium für Staatssicherheit"], ["FDJ", "Jugendorganisation Freie Deutsche Jugend"],
       ["LPG", "Landwirtschaftliche Produktionsgenossenschaft"], ["VEB", "Volkseigener Betrieb"]],
      "Diese Begriffe begegnen dir in Quellen zur DDR-Geschichte immer wieder.")
mc("Was bedeutete der „Führungsanspruch der SED“?", ["Die SED bestimmte alle wichtigen Entscheidungen in Staat, Wirtschaft und Gesellschaft; das stand ab 1968 sogar in der Verfassung.",
   "Die SED musste sich alle vier Jahre in freien Wahlen bewähren.", "Die SED war nur eine von vielen gleichberechtigten Parteien.", "Die SED durfte keine Minister stellen."], 0,
   "Es gab zwar andere Parteien („Blockparteien“), sie mussten sich aber der SED unterordnen.", "Wer „führte“ in der DDR?")
mc("Wie liefen Wahlen in der DDR ab?", ["Man konnte nur einer Einheitsliste der „Nationalen Front“ zustimmen; offene Stimmabgabe ohne Kabine war üblich.",
   "Man konnte zwischen vielen konkurrierenden Parteien frei wählen.", "Es gab überhaupt keine Wahlen.", "Nur Mitglieder der SED durften wählen."], 0,
   "Die offiziellen Ergebnisse lagen meist bei über 99 % Zustimmung. Wer die Kabine benutzte, machte sich verdächtig.")
short("Wie wurde das Ministerium für Staatssicherheit der DDR umgangssprachlich genannt?", ["Stasi", "die Stasi"],
      "Die Stasi überwachte die Bevölkerung mit hauptamtlichen und vielen inoffiziellen Mitarbeitern. Sie verstand sich als „Schild und Schwert der Partei“.", "Kurzform aus „Staatssicherheit“.")
mc("Was waren „Inoffizielle Mitarbeiter“ (IM) der Stasi?", ["Menschen, die heimlich über Freunde, Kollegen oder Familienmitglieder an die Stasi berichteten",
   "Lehrer an Schulen", "Soldaten der Grenztruppen", "Journalisten westlicher Zeitungen"], 0,
   "Ende der 1980er-Jahre hatte die Stasi rund 190 000 inoffizielle Mitarbeiter. Seit 1992 können Betroffene ihre Akten einsehen.", "Sie arbeiteten heimlich.")
year("In welchem Jahr kam es in der DDR zu einem landesweiten Volksaufstand, der von sowjetischen Panzern niedergeschlagen wurde?", 1953,
     "Am 17. Juni 1953 streikten und demonstrierten in vielen Städten Hunderttausende – auch in Thüringen, z. B. in Jena und Gera. Es ging zuerst um höhere Arbeitsnormen, dann um freie Wahlen.")
mc("Was löste den Aufstand vom 17. Juni 1953 aus?", ["die Erhöhung der Arbeitsnormen ohne mehr Lohn", "der Bau der Berliner Mauer", "die Wiedervereinigung",
   "der Tod von Konrad Adenauer"], 0,
   "Aus dem Protest der Bauarbeiter in Ost-Berlin wurde ein Aufstand mit Forderungen nach freien Wahlen und Einheit. In der Bundesrepublik war der 17. Juni bis 1990 Feiertag.",
   "Es ging zuerst um Arbeit und Lohn.")
year("In welchem Jahr wurde die Berliner Mauer gebaut?", 1961,
     "In der Nacht zum 13. August 1961 riegelten DDR-Grenztruppen die Sektorengrenze ab. Erst Stacheldraht, dann eine Mauer trennten Berlin bis 1989.")
mc("Warum ließ die SED-Führung 1961 die Mauer bauen?", ["Um die Massenflucht von Menschen aus der DDR in den Westen zu stoppen.",
   "Um West-Berlin vor einem Angriff zu schützen.", "Weil die Westmächte es verlangten.", "Um einen Park anzulegen."], 0,
   "Bis 1961 hatten rund 2,7 Millionen Menschen die DDR verlassen, viele junge und gut ausgebildete. Die DDR nannte die Mauer verharmlosend „antifaschistischen Schutzwall“.")
short("Wie nannte die DDR-Propaganda die Berliner Mauer?", ["antifaschistischer Schutzwall", "Antifaschistischer Schutzwall", "Schutzwall"],
      "Die Bezeichnung sollte vortäuschen, die Mauer schütze vor einem Angriff aus dem Westen. Tatsächlich sollte sie die eigene Bevölkerung einsperren.", "Ein „Wall“ zum „Schutz“ …")
tf("An der innerdeutschen Grenze und der Berliner Mauer wurden Menschen getötet, die aus der DDR fliehen wollten.", True,
   "Richtig. Grenzsoldaten hatten den Befehl, Flucht notfalls mit der Schusswaffe zu verhindern. Dazu kamen Minen und Selbstschussanlagen an der innerdeutschen Grenze.")
mc("Was ist das Besondere am Dorf Mödlareuth an der Grenze zwischen Thüringen und Bayern?", ["Es war 1949 bis 1989 durch die Grenze geteilt; heute gibt es dort ein Grenzmuseum („Little Berlin“).",
   "Dort wurde die DDR gegründet.", "Dort stand das Bauhaus.", "Dort tagte die Nationalversammlung."], 0,
   "Ab 1966 trennte sogar eine Mauer das kleine Dorf. Amerikanische Soldaten nannten es deshalb „Little Berlin“.", "Man nannte es „Klein-Berlin“.")
mc("Woran erinnert die Gedenk- und Bildungsstätte Andreasstraße in Erfurt?", ["an die politischen Häftlinge der Stasi-Untersuchungshaftanstalt und an die Friedliche Revolution in Thüringen",
   "an die Reformation", "an das Bauhaus", "an den Bau der Wartburg"], 0,
   "Im Dezember 1989 besetzten Bürgerinnen und Bürger in Erfurt als Erste die Stasi-Bezirksverwaltung. Die Gedenkstätte ist ein zentraler Erinnerungsort für die Opfer der SED-Diktatur in Thüringen.",
   "Es geht um die Staatssicherheit.")
mc("Was war die „Jugendweihe“ in der DDR?", ["eine staatliche Feier für 14-Jährige mit einem Gelöbnis auf den sozialistischen Staat",
   "eine kirchliche Taufe", "eine Sportmeisterschaft", "eine Abiturprüfung"], 0,
   "Fast alle Jugendlichen nahmen teil. Wer sich verweigerte und stattdessen zur Konfirmation ging, musste oft mit Nachteilen in Schule und Beruf rechnen.", "Mit 14 Jahren.")
mc("Welche Jugendorganisation sollte in der DDR die Jugendlichen ab 14 Jahren erfassen?", ["die FDJ (Freie Deutsche Jugend)", "die Hitlerjugend", "die Pfadfinder", "die Junge Union"], 0,
   "Jüngere Kinder waren Jung- und Thälmann-Pioniere. Die Mitgliedschaft war offiziell freiwillig, wer fehlte, hatte es aber schwer, z. B. bei der Zulassung zum Studium.",
   "Blaue Hemden, Abkürzung mit drei Buchstaben.")
multi("Was prägte den Alltag vieler Menschen in der DDR? (mehrere richtig)", ["lange Wartezeiten auf ein Auto wie den Trabant", "Mangel an manchen Waren, z. B. Südfrüchten",
      "sichere Arbeitsplätze und billige Mieten", "freie Reisen in alle Länder der Welt", "uneingeschränkte Pressefreiheit"], [0, 1, 2],
      "Der Alltag hatte viele Seiten: soziale Sicherheit auf der einen, Mangel, Kontrolle und fehlende Freiheit auf der anderen.")
tf("Viele Menschen in der DDR sahen abends heimlich oder offen Westfernsehen.", True,
   "Richtig. Fast überall in der DDR konnte man ARD und ZDF empfangen. So hatten viele ein Bild vom Leben im Westen – das den Unmut über die eigene Lage verstärkte.")
mc("Was war ein „Intershop“ in der DDR?", ["ein Laden, in dem man Westwaren nur gegen D-Mark oder andere westliche Währungen kaufen konnte",
   "ein Laden für Lebensmittel aus der Sowjetunion", "ein Kino", "ein Kaufhaus nur für Soldaten"], 0,
   "Der Staat brauchte dringend westliches Geld (Devisen). Wer Westverwandte hatte, war im Vorteil.", "Es ging um Devisen.")
short("Welcher Liedermacher wurde 1976 nach einem Konzert in Köln aus der DDR ausgebürgert, was viele Proteste auslöste?", ["Wolf Biermann", "Biermann"],
      "Zahlreiche Künstler protestierten gegen die Ausbürgerung. Viele von ihnen gerieten danach selbst unter Druck oder verließen die DDR.", "Vorname: Wolf.")
mc("Welches Symbol der kirchlichen Friedensbewegung in der DDR wurde Anfang der 1980er-Jahre vom Staat verfolgt?", ["„Schwerter zu Pflugscharen“", "der Bundesadler",
   "Hammer und Zirkel", "das Brandenburger Tor"], 0,
   "Der Aufnäher zeigte ein sowjetisches Denkmal mit einem Bibelzitat. Jugendliche, die ihn trugen, wurden von Schulen verwiesen oder die Aufnäher wurden ihnen abgenommen.")
mc("Warum spielten die evangelischen Kirchen für die Opposition in der DDR eine wichtige Rolle?", ["Sie boten Räume, in denen sich Friedens-, Umwelt- und Menschenrechtsgruppen relativ geschützt treffen konnten.",
   "Sie waren Teil der SED.", "Sie organisierten die Wahlen.", "Sie unterstützten den Mauerbau."], 0,
   "Die Kirche war die einzige große Organisation, die nicht von der SED kontrolliert wurde. In Kirchen entstanden Friedensgebete, aus denen 1989 Demonstrationen wurden.")
multi("Welche Formen von Protest und Opposition gab es in der Bundesrepublik? (mehrere richtig)", ["die Studentenbewegung von 1968", "die Friedensbewegung gegen Nachrüstung",
      "die Umwelt- und Anti-Atomkraft-Bewegung", "Kritik in freien Zeitungen", "Ausbürgerung von Liedermachern durch den Staat"], [0, 1, 2, 3],
      "In der Demokratie ist Opposition erlaubt und geschützt. Aus der Umwelt- und Friedensbewegung entstand z. B. 1980 die Partei der Grünen.")
mc("Was ist der wichtigste Unterschied zwischen Opposition in der Bundesrepublik und in der DDR?", ["In der Bundesrepublik war Kritik erlaubt und geschützt, in der DDR riskierte man Haft und berufliche Nachteile.",
   "In beiden Staaten war Opposition verboten.", "In der DDR war Kritik erwünscht, in der Bundesrepublik verboten.", "Es gab keinen Unterschied."], 0,
   "Auch in der Bundesrepublik gab es Konflikte mit dem Staat, z. B. die „Spiegel-Affäre“ 1962. Gerichte und Öffentlichkeit konnten aber die Regierung kontrollieren.")
mc("Was bedeutete „Westintegration“ unter Bundeskanzler Adenauer?", ["die feste Einbindung der Bundesrepublik in westliche Bündnisse wie NATO und Europäische Gemeinschaft",
   "die Vereinigung mit der DDR", "die Neutralität Deutschlands", "der Austritt aus allen Bündnissen"], 0,
   "Adenauer setzte auf Sicherheit und Wohlstand im Westen. Kritiker meinten, damit rücke die Wiedervereinigung in weite Ferne.", "Integration in den Westen.")
year("In welchem Jahr wurde die Bundeswehr gegründet und trat die Bundesrepublik der NATO bei?", 1955,
     "Nur zehn Jahre nach Kriegsende war die Wiederbewaffnung heftig umstritten. 1956 gründete die DDR die Nationale Volksarmee (NVA).")
short("Wie hieß der SED-Chef, der 1971 Walter Ulbricht ablöste und die DDR bis 1989 führte?", ["Erich Honecker", "Honecker"],
      "Honecker war schon für den Mauerbau verantwortlich gewesen. Er versprach eine „Einheit von Wirtschafts- und Sozialpolitik“ mit mehr Konsum und Wohnungsbau.", "Vorname: Erich.")
mc("Was sagte die „Hallstein-Doktrin“ der Bundesrepublik (1955) aus?", ["Die Bundesrepublik brach Beziehungen zu Staaten ab, die die DDR anerkannten.",
   "Die Bundesrepublik erkannte die DDR sofort an.", "Die DDR sollte der NATO beitreten.", "Berlin sollte Hauptstadt werden."], 0,
   "Die Bundesrepublik sah sich als einzige rechtmäßige Vertretung aller Deutschen (Alleinvertretungsanspruch).")
short("Welcher Bundeskanzler leitete ab 1969 die „Neue Ostpolitik“ ein?", ["Willy Brandt", "Brandt"],
      "Brandt (SPD) setzte auf „Wandel durch Annäherung“. 1971 erhielt er den Friedensnobelpreis.", "Vorname: Willy.")
mc("Was bedeutet das Motto „Wandel durch Annäherung“?", ["Durch Gespräche und Verträge mit dem Osten sollten langfristig Verbesserungen für die Menschen erreicht werden.",
   "Die Bundesrepublik sollte kommunistisch werden.", "Die DDR sollte militärisch erobert werden.", "Man sollte jeden Kontakt abbrechen."], 0,
   "Die Politik führte u. a. zu Reiseerleichterungen und Besuchsmöglichkeiten für West-Berliner im Ostteil der Stadt.")
mc("Was zeigt das berühmte Foto vom Dezember 1970, auf dem Willy Brandt in Warschau kniet?", ["Er gedenkt der Opfer des Warschauer Ghettoaufstands und bittet symbolisch um Vergebung.",
   "Er sucht etwas auf dem Boden.", "Er ist gestolpert.", "Er nimmt an einem Gottesdienst teil."], 0,
   "Der „Kniefall von Warschau“ wurde weltweit als Zeichen der Versöhnung verstanden. In der Bundesrepublik war er damals umstritten.")
mc("Was regelte der Grundlagenvertrag von 1972 zwischen Bundesrepublik und DDR?", ["gutnachbarliche Beziehungen und den Austausch „Ständiger Vertretungen“ statt Botschaften",
   "die Wiedervereinigung", "den Abriss der Mauer", "die Auflösung der DDR"], 0,
   "Die Bundesrepublik erkannte die DDR als Staat an, aber nicht als Ausland. 1973 wurden beide Staaten Mitglied der UNO.")
year("In welchem Jahr wurden beide deutsche Staaten Mitglied der Vereinten Nationen (UNO)?", 1973,
     "Im September 1973 wurden die Bundesrepublik und die DDR gleichzeitig in die UNO aufgenommen.")
tf("Erich Honecker besuchte 1987 offiziell die Bundesrepublik und wurde in Bonn von Bundeskanzler Helmut Kohl empfangen.", True,
   "Richtig. Der Besuch zeigte die Annäherung der beiden Staaten. Die Bundesregierung hielt aber am Ziel der Einheit fest.")
order("Bringe die Ereignisse der deutsch-deutschen Geschichte in die richtige Reihenfolge.",
      ["Volksaufstand in der DDR", "NATO-Beitritt der Bundesrepublik", "Bau der Berliner Mauer", "Beginn der Neuen Ostpolitik", "Grundlagenvertrag",
       "Ausbürgerung Wolf Biermanns", "Honecker besucht Bonn"],
      "1953 – 1955 – 1961 – 1969 – 1972 – 1976 – 1987.", "Am Anfang steht der 17. Juni.")
cloze("Am 13. August ___ begann der Bau der Berliner Mauer. Die DDR nannte sie „antifaschistischen ___“.",
      [["1961"], ["Schutzwall"]], "Die Mauer stand 28 Jahre lang.", "Ein „Wall“ zum Schutz …")
cloze("Die Wirtschaft der Bundesrepublik war eine Soziale ___, die der DDR eine zentrale ___.",
      [["Marktwirtschaft"], ["Planwirtschaft"]], "Beide Systeme standen im Wettbewerb um Wohlstand und Zustimmung.", "Markt gegen Plan.")
cloze("Bundeskanzler ___ prägte ab 1969 die Neue Ostpolitik mit dem Leitgedanken „Wandel durch ___“.",
      [["Willy Brandt", "Brandt"], ["Annäherung"]], "Sein Berater Egon Bahr hatte die Formel geprägt.")
mc("Wie bezeichnet die Forschung die DDR heute meist?", ["als Diktatur, in der die SED die Macht innehatte und Grundrechte nicht gesichert waren",
   "als Demokratie nach westlichem Vorbild", "als Monarchie", "als neutralen Staat ohne Bündnisse"], 0,
   "Im Alltag erlebten viele Menschen die DDR unterschiedlich. Das Urteil über das politische System ist aber eindeutig: Es fehlten freie Wahlen, Gewaltenteilung und Rechtsstaat.")
mc("Warum muss man bei Zeitzeugenberichten über den Alltag in der DDR verschiedene Stimmen vergleichen?", ["Menschen haben die DDR je nach Lebenslage sehr unterschiedlich erlebt – vom angepassten Alltag bis zur Verfolgung.",
   "Weil alle Zeitzeugen lügen.", "Weil es nur eine richtige Erinnerung gibt.", "Weil es keine Zeitzeugen mehr gibt."], 0,
   "Eine Erzieherin, ein Stasi-Häftling und ein Parteifunktionär erzählen sehr verschiedene Geschichten. Erst zusammen ergibt sich ein vielschichtiges Bild.")
mc("Was ist die Gedenkstätte Point Alpha in der Rhön?", ["ein ehemaliger US-Beobachtungsposten an der innerdeutschen Grenze zwischen Hessen und Thüringen",
   "ein Skigebiet", "ein Bergwerk", "eine Burg aus dem Mittelalter"], 0,
   "Hier standen sich NATO und Warschauer Pakt direkt gegenüber. Die Gedenkstätte zeigt die Grenzanlagen und erinnert an die Teilung.", "Ein Ort an der ehemaligen Grenze.")
mc("Was mussten DDR-Bürger tun, die auf legalem Weg dauerhaft in die Bundesrepublik übersiedeln wollten?", ["einen Ausreiseantrag stellen", "der FDJ beitreten", "an der Jugendweihe teilnehmen", "in die SED eintreten"], 0,
   "Wer einen Ausreiseantrag stellte, musste oft jahrelang warten und wurde benachteiligt. Illegale Flucht hieß in der DDR „Republikflucht“ und war strafbar.")
short("Welcher Wirtschaftsminister gilt als „Vater des Wirtschaftswunders“ und wurde 1963 Bundeskanzler?", ["Ludwig Erhard", "Erhard"],
      "Erhard hob 1948 nach der Währungsreform viele Preisbindungen auf. Sein Markenzeichen war die Zigarre.", "Vorname: Ludwig.")
mc("Welches Auto war in der DDR besonders verbreitet und musste oft über zehn Jahre im Voraus bestellt werden?", ["der Trabant", "der VW Käfer", "der Mercedes", "der Fiat 500"], 0,
   "Der „Trabi“ hatte eine Karosserie aus Kunststoff (Duroplast). Er wurde in Zwickau gebaut. Der Wartburg kam aus Eisenach in Thüringen.",
   "Der Spitzname ist „Trabi“.")
tf("In der Bundesrepublik wurden ab 1955 gezielt Arbeitskräfte aus Ländern wie Italien und der Türkei angeworben.", True,
   "Richtig. Man nannte sie „Gastarbeiter“, weil man dachte, sie würden zurückkehren. Viele blieben und prägen die Gesellschaft bis heute. Auch die DDR holte später Vertragsarbeiter, z. B. aus Vietnam.",
   "Das Wirtschaftswunder brauchte viele Arbeitskräfte.")
match("Ordne die Politiker dem richtigen deutschen Staat zu.",
      [["Walter Ulbricht", "SED-Chef der DDR bis 1971"], ["Erich Honecker", "SED-Chef der DDR 1971 bis 1989"], ["Konrad Adenauer", "Bundeskanzler 1949 bis 1963"],
       ["Helmut Schmidt", "Bundeskanzler 1974 bis 1982"]],
      "In der DDR lag die Macht beim Generalsekretär der SED, in der Bundesrepublik beim gewählten Bundeskanzler.", "Zwei sind SED-Politiker.")
free("Vergleiche die politischen Verhältnisse in der Bundesrepublik und der DDR. Gehe auf Wahlen, Grundrechte und den Umgang mit Kritik ein.",
     "Bundesrepublik: parlamentarische Demokratie, freie und geheime Wahlen mit mehreren Parteien, Grundrechte durch das Grundgesetz und unabhängige Gerichte geschützt, "
     "Kritik und Opposition erlaubt (z. B. 1968er, Friedensbewegung). DDR: Diktatur der SED mit Führungsanspruch, Wahlen mit Einheitsliste, Grundrechte nur auf dem Papier, "
     "Überwachung durch die Stasi, Kritiker wurden verhaftet oder ausgebürgert (z. B. Biermann).",
     ["Wahlen verglichen", "Grundrechte verglichen", "Umgang mit Kritik verglichen"])

# ------------------------------------------------------------------ Umbruch 1989/90: Friedliche Revolution und Deutsche Einheit (Klasse 10, LB I)
topic("einheit")
short("Wie hieß die unabhängige Gewerkschaft, die 1980 in Polen aus Streiks auf der Danziger Werft entstand?", ["Solidarność", "Solidarnosc", "Solidarität"],
      "Die Gewerkschaft mit Millionen Mitgliedern war die erste große unabhängige Massenbewegung im Ostblock. Ihr Anführer war Lech Wałęsa.", "Polnisch für „Solidarität“.")
mc("Wer führte die polnische Gewerkschaft Solidarność an und wurde später polnischer Präsident?", ["Lech Wałęsa", "Václav Havel", "Michail Gorbatschow", "Erich Honecker"], 0,
   "Wałęsa war Elektriker auf der Danziger Werft. 1983 erhielt er den Friedensnobelpreis, 1990 wurde er Staatspräsident.", "Er war Elektriker auf der Werft.")
mc("Warum war Gorbatschows Politik für die Umbrüche in Osteuropa so wichtig?", ["Er machte deutlich, dass die Sowjetunion Reformen in den Nachbarstaaten nicht mehr mit Panzern verhindern würde.",
   "Er schickte Truppen nach Polen und Ungarn.", "Er baute eine neue Mauer.", "Er unterstützte Honeckers harte Linie."], 0,
   "Anders als 1953, 1956 und 1968 griff die Sowjetunion 1989 nicht ein. Die Breschnew-Doktrin galt nicht mehr.")
tf("Die SED-Führung unter Honecker begrüßte Gorbatschows Reformen und übernahm sie in der DDR.", False,
   "Falsch. Die SED lehnte Glasnost und Perestroika ab. 1988 wurde sogar die sowjetische Zeitschrift „Sputnik“ in der DDR verboten.")
mc("Was zeigten Bürgerrechtler bei den DDR-Kommunalwahlen im Mai 1989?", ["Sie wiesen nach, dass die Wahlergebnisse gefälscht waren.", "Sie gewannen die Mehrheit.",
   "Sie stellten den Bürgermeister von Berlin.", "Sie riefen zur Wahl der SED auf."], 0,
   "Die SED verkündete fast 99 % Zustimmung. Beobachter in Wahllokalen zählten deutlich mehr Gegenstimmen. Der Wahlbetrug wurde ein Auslöser des Protests.",
   "Es ging um die Auszählung.")
mc("Welches Land öffnete 1989 als erstes seinen Teil des Eisernen Vorhangs?", ["Ungarn", "die DDR", "Rumänien", "Bulgarien"], 0,
   "Im Mai 1989 begann Ungarn, die Grenzanlagen zu Österreich abzubauen. Im September ließ es DDR-Bürger offiziell ausreisen. Tausende flohen über Ungarn in den Westen.",
   "Das Nachbarland Österreichs.")
mc("Was geschah im Sommer und Herbst 1989 in der westdeutschen Botschaft in Prag?", ["Tausende DDR-Flüchtlinge suchten dort Zuflucht und durften schließlich in den Westen ausreisen.",
   "Dort wurde die Mauer geplant.", "Dort fand die erste freie Wahl der DDR statt.", "Dort wurde der Warschauer Pakt gegründet."], 0,
   "Am 30. September 1989 verkündete Außenminister Hans-Dietrich Genscher vom Balkon der Botschaft, dass die Flüchtlinge ausreisen dürfen.", "Es war eine Botschaft in der Hauptstadt der ČSSR.")
short("Welcher Bundesaußenminister verkündete am 30. September 1989 den Flüchtlingen in der Prager Botschaft ihre Ausreise?", ["Hans-Dietrich Genscher", "Genscher"],
      "Sein Satz ging im Jubel unter. Genscher stammte selbst aus Halle an der Saale.", "Vorname: Hans-Dietrich.")
mc("Welche Gruppen gründeten sich im Herbst 1989 als Bürgerbewegungen in der DDR?", ["Neues Forum, Demokratie Jetzt, Demokratischer Aufbruch", "NSDAP und DNVP",
   "CDU und CSU aus Bayern", "Spartakusbund und USPD"], 0,
   "Das Neue Forum forderte einen offenen Dialog über die Probleme des Landes. Die SED erklärte es zunächst für staatsfeindlich.", "Eines davon hieß „Neues …“.")
short("In welcher Stadt fanden ab September 1989 die großen Montagsdemonstrationen statt, die von der Nikolaikirche ausgingen?", ["Leipzig"],
      "Nach Friedensgebeten in der Nikolaikirche zogen jeden Montag mehr Menschen über den Innenstadtring.", "Eine große Stadt in Sachsen.")
mc("Warum gilt der 9. Oktober 1989 in Leipzig als Wendepunkt?", ["Rund 70 000 Menschen demonstrierten friedlich, und die Staatsmacht griff trotz Vorbereitungen nicht ein.",
   "An diesem Tag fiel die Mauer.", "An diesem Tag trat Honecker der NATO bei.", "Die Demonstration wurde mit Panzern beendet."], 0,
   "Viele hatten eine „chinesische Lösung“ befürchtet – im Juni 1989 hatte China Proteste in Peking blutig niedergeschlagen. Nach dem 9. Oktober war die Angst gebrochen.")
short("Wie lautete der wichtigste Ruf der Demonstranten im Herbst 1989, mit dem sie ihr Recht auf Mitbestimmung einforderten? „Wir sind …“",
      ["das Volk", "Wir sind das Volk", "Volk"],
      "Der Ruf richtete sich gegen die SED, die behauptete, im Namen des Volkes zu herrschen. Später wurde daraus „Wir sind ein Volk“ – die Forderung nach Einheit.", "Vier Wörter insgesamt.")
match("Ordne die Rufe der Demonstranten von 1989/90 ihrer Bedeutung zu.",
      [["„Wir sind das Volk!“", "Forderung nach Demokratie und Mitbestimmung in der DDR"], ["„Wir sind ein Volk!“", "Forderung nach der deutschen Einheit"],
       ["„Keine Gewalt!“", "Aufruf zu friedlichem Protest"]],
      "Der Wechsel von „das“ zu „ein“ zeigt, wie sich die Ziele der Bewegung veränderten.")
mc("Was geschah am 7. Oktober 1989 in der DDR?", ["Die SED feierte den 40. Jahrestag der DDR, während es in mehreren Städten Proteste gab.",
   "Die Mauer fiel.", "Die DDR trat der Bundesrepublik bei.", "Es fanden die ersten freien Wahlen statt."], 0,
   "Gorbatschow war als Gast in Ost-Berlin. Ihm wird der Satz zugeschrieben: „Wer zu spät kommt, den bestraft das Leben.“", "Der „Geburtstag“ der DDR.")
mc("Wer löste Erich Honecker im Oktober 1989 als SED-Chef ab?", ["Egon Krenz", "Helmut Kohl", "Walter Ulbricht", "Hans Modrow"], 0,
   "Krenz sprach von einer „Wende“. Viele misstrauten ihm, weil er für die gefälschten Kommunalwahlen verantwortlich war. Schon im Dezember trat er zurück.", "Vorname: Egon.")
tf("Am 4. November 1989 demonstrierten in Ost-Berlin auf dem Alexanderplatz Hunderttausende für Meinungs-, Presse- und Reisefreiheit.", True,
   "Richtig. Es war eine der größten Demonstrationen der DDR-Geschichte. Sie war offiziell genehmigt und wurde im Fernsehen übertragen.")
year("In welchem Jahr fiel die Berliner Mauer?", 1989,
     "Am Abend des 9. November 1989 verkündete SED-Politiker Günter Schabowski versehentlich eine sofort gültige neue Reiseregelung. Tausende strömten zu den Grenzübergängen.")
mc("Wodurch kam es am 9. November 1989 zur Öffnung der Mauer?", ["Günter Schabowski verkündete auf einer Pressekonferenz missverständlich, die neue Reiseregelung gelte „sofort, unverzüglich“.",
   "Die NATO befahl die Öffnung.", "Die Mauer stürzte bei einem Sturm ein.", "Gorbatschow kam nach Berlin und öffnete sie selbst."], 0,
   "Am Grenzübergang Bornholmer Straße öffnete der verantwortliche Offizier gegen 23:30 Uhr unter dem Druck der Menge den Schlagbaum.", "Eine Pressekonferenz am Abend.")
short("Wie hieß der SED-Politiker, der am 9. November 1989 auf einer Pressekonferenz die neue Reiseregelung verkündete?", ["Günter Schabowski", "Schabowski"],
      "Auf die Frage, ab wann die Regel gelte, antwortete er: „Das tritt nach meiner Kenntnis … ist das sofort, unverzüglich.“", "Vorname: Günter.")
mc("Was war der „Zentrale Runde Tisch“ ab Dezember 1989?", ["ein Gesprächsforum, an dem Vertreter der alten Parteien und der neuen Bürgerbewegungen über die Zukunft der DDR berieten",
   "ein Möbelstück im Bundestag", "ein Treffen der NATO", "ein Gericht der Stasi"], 0,
   "Der Runde Tisch beschloss u. a. die Auflösung der Stasi und den Termin für freie Wahlen. Runde Tische gab es auch in vielen Städten und Bezirken.")
mc("In welcher Stadt besetzten Bürgerinnen und Bürger am 4. Dezember 1989 als Erste eine Bezirksverwaltung der Stasi, um die Vernichtung von Akten zu verhindern?",
   ["Erfurt", "München", "Hamburg", "Bonn"], 0,
   "Frauen der Gruppe „Frauen für Veränderung“ gaben den Anstoß. Danach wurden in vielen Städten Stasi-Dienststellen besetzt. Heute erinnert die Gedenkstätte Andreasstraße daran.",
   "Die Landeshauptstadt Thüringens.")
tf("Die Friedliche Revolution in der DDR verlief weitgehend ohne Gewalt und Blutvergießen.", True,
   "Richtig. Die Demonstranten riefen „Keine Gewalt!“, und die Staatsmacht griff letztlich nicht mit Waffen ein. Das unterscheidet 1989 z. B. vom 17. Juni 1953.")
mc("Warum spricht man von „Friedlicher Revolution“ statt nur von „Wende“?", ["Die Menschen in der DDR haben das SED-Regime selbst durch ihren Protest gestürzt; „Wende“ war ein Begriff von Egon Krenz.",
   "Weil sich gar nichts verändert hat.", "Weil die Revolution vom Westen gesteuert wurde.", "Weil es nur um eine Kursänderung der SED ging."], 0,
   "Der Begriff „Wende“ verschleiert, dass die Veränderungen von unten erkämpft wurden. Viele Bürgerrechtler lehnen ihn deshalb ab.")
short("Welcher Bundeskanzler legte im November 1989 einen Zehn-Punkte-Plan zur deutschen Einheit vor?", ["Helmut Kohl", "Kohl"],
      "Kohl (CDU) war von 1982 bis 1998 Bundeskanzler. Er gilt als „Kanzler der Einheit“.", "Vorname: Helmut.")
year("In welchem Jahr fand die erste freie Wahl zur Volkskammer der DDR statt?", 1990,
     "Am 18. März 1990 wählten die DDR-Bürger erstmals frei. Die „Allianz für Deutschland“ unter Führung der Ost-CDU gewann, die schnell die Einheit wollte.")
mc("Wer wurde nach der freien Volkskammerwahl 1990 letzter Ministerpräsident der DDR?", ["Lothar de Maizière", "Egon Krenz", "Hans Modrow", "Erich Honecker"], 0,
   "De Maizière (CDU) führte eine große Koalition und verhandelte mit der Bundesrepublik über die Einheit.", "Er war der einzige frei gewählte Regierungschef der DDR.")
mc("Was trat am 1. Juli 1990 in Kraft?", ["die Wirtschafts-, Währungs- und Sozialunion: Die D-Mark wurde in der DDR eingeführt.",
   "die deutsche Einheit", "der Bau der Mauer", "die Auflösung der NATO"], 0,
   "Löhne und Gehälter wurden 1:1 umgestellt. Viele DDR-Betriebe waren danach nicht mehr wettbewerbsfähig.", "Es ging um Geld.")
short("Wie heißt der Vertrag von 1990 zwischen den beiden deutschen Staaten und den vier Siegermächten, der die äußeren Fragen der Einheit regelte?",
      ["Zwei-plus-Vier-Vertrag", "2+4-Vertrag", "Zwei-plus-Vier", "Zwei plus Vier Vertrag", "2-plus-4-Vertrag"],
      "Deutschland erhielt die volle Souveränität, erkannte die Oder-Neiße-Grenze endgültig an und begrenzte seine Armee. Die sowjetischen Truppen zogen bis 1994 ab.",
      "Zwei deutsche Staaten plus vier Siegermächte.")
multi("Was regelte der Zwei-plus-Vier-Vertrag? (mehrere richtig)", ["die volle Souveränität des vereinten Deutschlands", "die endgültige Anerkennung der Oder-Neiße-Grenze zu Polen",
      "den Abzug der sowjetischen Truppen", "die Begrenzung der Bundeswehr", "den Austritt Deutschlands aus der NATO"], [0, 1, 2, 3],
      "Das vereinte Deutschland durfte in der NATO bleiben – ein großes Zugeständnis Gorbatschows.")
year("In welchem Jahr wurde die Deutsche Einheit vollzogen?", 1990,
     "Am 3. Oktober 1990 trat die DDR der Bundesrepublik nach Artikel 23 des Grundgesetzes bei. Der 3. Oktober ist seitdem Nationalfeiertag.")
mc("Was feiert man in Deutschland am 3. Oktober?", ["den Tag der Deutschen Einheit", "den Mauerfall", "die Gründung der DDR", "das Ende des Zweiten Weltkriegs"], 0,
   "Am 3. Oktober 1990 wurde die Einheit vollzogen. Der 9. November war als Feiertag ungeeignet, weil er auch an das Pogrom von 1938 erinnert.", "Seit 1990 ist er Feiertag.")
tf("Der 9. November wurde nicht zum Nationalfeiertag gewählt, auch weil an diesem Tag 1938 das Novemberpogrom stattfand.", True,
   "Richtig. Der 9. November ist ein „Schicksalstag“ der deutschen Geschichte: 1918 Ausrufung der Republik, 1923 Hitlerputsch, 1938 Pogrom, 1989 Mauerfall.")
match("Ordne die Ereignisse zum „Schicksalstag“ 9. November den Jahren zu.",
      [["Ausrufung der Republik", "1918"], ["Hitlerputsch in München", "1923"], ["Novemberpogrom", "1938"], ["Fall der Berliner Mauer", "1989"]],
      "Kaum ein Datum verbindet so gegensätzliche Ereignisse der deutschen Geschichte.", "Die Ereignisse liegen in zeitlicher Reihenfolge.")
mc("Wann wurde das Land Thüringen neu gegründet?", ["1990, mit der Wiedervereinigung", "1952", "1871", "1945"], 0,
   "Mit dem Ländereinführungsgesetz der DDR entstanden die ostdeutschen Länder neu. Erfurt wurde Landeshauptstadt, im Oktober 1990 wurde der erste Landtag gewählt.",
   "1952 waren die Länder aufgelöst worden.")
mc("Was war die Aufgabe der Treuhandanstalt?", ["Sie sollte die volkseigenen Betriebe der DDR privatisieren, sanieren oder schließen.",
   "Sie verwaltete die Stasi-Akten.", "Sie baute die Berliner Mauer ab.", "Sie organisierte die Volkskammerwahl."], 0,
   "Die Arbeit der Treuhand ist bis heute umstritten: Viele Betriebe wurden geschlossen, Hunderttausende Menschen verloren ihre Arbeit.", "Sie verwaltete etwas „zu treuen Händen“.")
multi("Welche Folgen hatte die Einheit für viele Menschen in Ostdeutschland? (mehrere richtig)", ["Reise- und Meinungsfreiheit", "Arbeitslosigkeit durch Betriebsschließungen",
      "Abwanderung vieler junger Menschen in den Westen", "neue Konsummöglichkeiten", "Verlust des Wahlrechts"], [0, 1, 2, 3],
      "Die Einheit brachte Freiheit und Chancen, aber auch tiefe Umbrüche in vielen Lebensläufen. Diese Erfahrungen prägen die Diskussionen bis heute.")
mc("Was geschah 1989 in der Tschechoslowakei?", ["Die „Samtene Revolution“ führte friedlich zum Ende der kommunistischen Herrschaft; Václav Havel wurde Präsident.",
   "Das Land trat der Sowjetunion bei.", "Es fand ein Bürgerkrieg statt.", "Die Mauer wurde gebaut."], 0,
   "Der Schriftsteller und Bürgerrechtler Havel war vorher mehrfach im Gefängnis gewesen.", "„Samt“ steht für weich und friedlich.")
mc("In welchem Land des Ostblocks endete die kommunistische Herrschaft 1989 gewaltsam?", ["Rumänien", "Ungarn", "Polen", "Tschechoslowakei"], 0,
   "In Rumänien gab es Kämpfe mit vielen Toten. Diktator Nicolae Ceaușescu wurde gestürzt und hingerichtet.", "Ein Land am Schwarzen Meer.")
order("Bringe die Ereignisse von 1989 bis 1990 in die richtige Reihenfolge.",
      ["Gefälschte Kommunalwahlen in der DDR", "Ungarn öffnet die Grenze für DDR-Bürger", "Montagsdemonstration mit 70 000 Menschen in Leipzig", "Fall der Mauer",
       "Erste freie Volkskammerwahl", "Währungsunion", "Tag der Deutschen Einheit"],
      "Mai 1989 – Sept. 1989 – 9. Okt. 1989 – 9. Nov. 1989 – 18. März 1990 – 1. Juli 1990 – 3. Okt. 1990.", "Am Anfang stand ein Wahlbetrug.")
order("Bringe die Umbrüche in Mittel- und Osteuropa in die richtige Reihenfolge.",
      ["Gründung der Solidarność in Polen", "Gorbatschow wird Generalsekretär der KPdSU", "Fall der Berliner Mauer", "Deutsche Einheit", "Auflösung der Sowjetunion"],
      "1980 – 1985 – 1989 – 1990 – 1991. Die Ereignisse hingen eng zusammen.", "Polen war ein Vorreiter.")
cloze("Am 9. ___ 1989 fiel die Berliner Mauer. Die deutsche Einheit wurde am 3. ___ 1990 vollzogen.",
      [["November"], ["Oktober"]], "Zwischen Mauerfall und Einheit lag nicht einmal ein Jahr.", "Zwei Herbstmonate.")
cloze("In Leipzig riefen die Demonstranten „Wir sind ___ Volk!“, später „Wir sind ___ Volk!“.",
      [["das"], ["ein"]], "Aus der Forderung nach Demokratie wurde die Forderung nach Einheit.", "Zwei kurze Wörter: ein Artikel und ein Zahlwort.")
cloze("Die erste freie Wahl in der DDR fand am 18. März ___ statt. Ab dem 1. Juli 1990 galt auch in der DDR die ___.",
      [["1990"], ["D-Mark", "Deutsche Mark", "DM"]], "Die Währungsunion war ein Schritt vor der staatlichen Einheit.")
mc("Warum gilt der Umbruch in Mittel- und Osteuropa 1989–1991 als „Epochenwende“?", ["Mit ihm endeten die Teilung Europas, der Kalte Krieg und die kommunistischen Diktaturen in Europa.",
   "Danach gab es keine Konflikte mehr auf der Welt.", "Er betraf nur Deutschland.", "Er führte zur Gründung der Sowjetunion."], 0,
   "Eine Epochenwende verändert die Ordnung der Welt grundlegend. Viele Staaten Osteuropas wurden Demokratien und später Mitglieder von EU und NATO.")
mc("Welche Bedeutung hatte die deutsche Einheit für Europa?", ["Sie war Teil der Überwindung der Teilung Europas; das vereinte Deutschland blieb fest in EU und NATO eingebunden.",
   "Sie führte zu einem neuen Krieg in Europa.", "Deutschland trat aus der EU aus.", "Sie hatte keine Bedeutung für Europa."], 0,
   "Nachbarn wie Frankreich und Großbritannien hatten anfangs Sorgen vor einem zu starken Deutschland. Die Einbindung in Europa sollte das Vertrauen sichern.")
mc("Was ermöglicht das Stasi-Unterlagen-Gesetz von 1991?", ["Betroffene können ihre Stasi-Akten einsehen und erfahren, wer sie bespitzelt hat.",
   "Die Stasi darf weiterarbeiten.", "Alle Akten mussten vernichtet werden.", "Nur Politiker dürfen die Akten lesen."], 0,
   "Die Öffnung der Akten war eine Forderung der Bürgerbewegung. Seit 2021 gehören die Unterlagen zum Bundesarchiv.", "Es geht um Akteneinsicht.")
tf("Auch in Thüringer Städten wie Erfurt, Weimar, Jena, Gera und Suhl gab es im Herbst 1989 große Demonstrationen.", True,
   "Richtig. Die Friedliche Revolution fand nicht nur in Leipzig und Berlin statt, sondern in vielen Städten und Dörfern der DDR.")
free("Erläutere Ursachen und Folgen der Friedlichen Revolution in der DDR. Nenne je mindestens zwei.",
     "Ursachen: wirtschaftliche Probleme und Mangel, fehlende Freiheit und Überwachung, gefälschte Kommunalwahlen im Mai 1989, Gorbatschows Reformpolitik und der Verzicht "
     "auf militärisches Eingreifen, Massenflucht über Ungarn und Prag, Mut der Bürgerbewegungen und Montagsdemonstrationen. Folgen: Rücktritt Honeckers, Mauerfall, "
     "freie Wahlen 1990, Währungsunion, Deutsche Einheit am 3. Oktober 1990, aber auch Arbeitslosigkeit und Abwanderung.",
     ["mindestens zwei Ursachen", "mindestens zwei Folgen"])

# >>> reformrev
topic("reformrev")
mc("Welcher Denker beschrieb den Naturzustand als „Krieg aller gegen alle“ und forderte deshalb einen starken Herrscher, dem sich alle unterwerfen?",
   ["Thomas Hobbes", "John Locke", "Montesquieu", "Immanuel Kant"], 0,
   "Hobbes („Leviathan“, 1651) hielt den Menschen im Naturzustand für gefährlich füreinander. Nur ein starker Staat könne Frieden sichern. Das passt zur Zeit des Absolutismus.", "Sein Hauptwerk heißt nach einem Meeresungeheuer.")
mc("Welcher Aufklärer verlangte, dass Staatsgewalt Eigentum und Leben der Bürger schützen muss und bei Rechtsbruch widerrufen werden darf?",
   ["John Locke", "Thomas Hobbes", "Niccolò Machiavelli", "Napoleon Bonaparte"], 0,
   "Locke sah natürliche Rechte auf Leben, Freiheit und Eigentum. Verletzt die Regierung sie, haben die Bürger ein Widerstandsrecht. Das wirkte auf die amerikanische Unabhängigkeitserklärung.", "Er schrieb Ende des 17. Jahrhunderts in England.")
match("Ordne die Denker ihrem zentralen Gedanken zu.",
      [["Montesquieu", "Gewaltenteilung in Legislative, Exekutive und Judikative"], ["Rousseau", "Volkssouveränität und Gemeinwille (volonté générale)"],
       ["Hobbes", "Unterwerfung unter einen starken Herrscher zur Friedenssicherung"], ["Kant", "Mut zum eigenen Verstandesgebrauch"]],
      "Die vier Denker prägten die Staatstheorien der Aufklärung. Besonders Montesquieu und Rousseau beeinflussten die Revolutionäre in Frankreich.")
short("Wie heißt das 1748 erschienene Hauptwerk Montesquieus, in dem er die Gewaltenteilung begründet? „Vom Geist der …“",
      ["Gesetze", "Vom Geist der Gesetze", "Geist der Gesetze"],
      "Montesquieu wollte Machtmissbrauch verhindern. Wenn eine Gewalt die andere kontrolliert, bleibt die Freiheit der Bürger geschützt.", "Es geht um Recht und Regeln.")
cloze("Kant definierte Aufklärung als den Ausgang des Menschen aus seiner selbstverschuldeten ___. Sein Wahlspruch lautet: „Habe Mut, dich deines eigenen ___ zu bedienen!“",
      [["Unmündigkeit"], ["Verstandes", "Verstands"]],
      "Kant schrieb 1784 den Aufsatz „Beantwortung der Frage: Was ist Aufklärung?“. Selbstdenken statt blinder Autoritätsgläubigkeit ist sein Kern.", "Der lateinische Spruch lautet „Sapere aude“.")
mc("Was versteht man unter dem „Ancien Régime“?",
   ["die ständisch-absolutistische Ordnung Frankreichs vor 1789", "die Regierung Napoleons", "die Verfassung der Weimarer Republik", "die Herrschaft der Jakobiner"], 0,
   "„Altes Regime“ ist der Rückblickbegriff der Revolutionäre. Er meint Ständegesellschaft, Privilegien von Adel und Klerus und die Macht des Königs.")
mc("Welche Gruppe bildete in Frankreich den Dritten Stand?",
   ["Bürger, Bauern und Handwerker, also etwa 98 Prozent der Bevölkerung", "der hohe Adel", "die Geistlichkeit", "der König und seine Familie"], 0,
   "Der Dritte Stand trug den Großteil der Steuern, hatte aber kaum politische Rechte. Sieyès fragte 1789: „Was ist der Dritte Stand? Alles.“")
mc("Welcher Konflikt führte 1789 unmittelbar zur Einberufung der Generalstände?",
   ["die Staatsverschuldung und die Finanzkrise der Krone", "ein Krieg gegen Preußen", "der Tod Ludwigs XIV.", "die Erfindung der Dampfmaschine"], 0,
   "Der König brauchte neue Steuern. Dafür musste er zum ersten Mal seit 1614 die Generalstände einberufen. Der Streit über die Abstimmung nach Köpfen oder Ständen löste die Revolution aus.")
order("Bringe die Ereignisse des Revolutionsjahres 1789 in die richtige Reihenfolge.",
      ["Eröffnung der Generalstände in Versailles", "Ballhausschwur der Nationalversammlung", "Sturm auf die Bastille", "Abschaffung der Feudalrechte in der Nacht des 4. August",
       "Erklärung der Menschen- und Bürgerrechte", "Marsch der Pariserinnen nach Versailles"],
      "Mai – 20. Juni – 14. Juli – 4. August – 26. August – 5./6. Oktober 1789. Aus dem Streit um Steuern wurde ein Umsturz der Ordnung.", "Die Menschenrechtserklärung folgte kurz nach der Abschaffung der Feudalrechte.")
year("In welchem Jahr stürmten Pariser die Bastille? Gib nur die Jahreszahl ein.", 1789,
     "Am 14. Juli 1789 fiel die Bastille als Symbol königlicher Willkür. Der Tag ist bis heute französischer Nationalfeiertag.")
mc("Was bedeutete die Nacht des 4. August 1789?",
   ["Die Nationalversammlung schaffte Feudallasten und Standesprivilegien ab.", "Der König floh ins Ausland.", "Die Bastille wurde gestürmt.", "Robespierre kam an die Macht."], 0,
   "Damit endete rechtlich die Ständegesellschaft. Die Umsetzung gegenüber den Bauern zog sich jedoch noch Jahre hin.")
mc("Was legt Artikel 1 der Erklärung der Menschen- und Bürgerrechte von 1789 fest?",
   ["Die Menschen werden frei und gleich an Rechten geboren und bleiben es.", "Der König steht über dem Gesetz.", "Nur Adlige dürfen wählen.", "Frauen erhalten das Wahlrecht."], 0,
   "Die Erklärung nennt Freiheit, Eigentum, Sicherheit und Widerstand gegen Unterdrückung als Rechte. Sie wurde Vorbild für spätere Verfassungen.")
tf("Die Erklärung der Menschen- und Bürgerrechte von 1789 gewährte Frauen und Sklaven in den Kolonien sofort volle Bürgerrechte.", False,
   "Falsch. Die Rechte galten faktisch für Männer. Olympe de Gouges verfasste 1791 eine Erklärung der Rechte der Frau und wurde 1793 hingerichtet. Die Sklaverei wurde erst 1794 vorübergehend abgeschafft.")
mc("Was war das Besondere an der französischen Verfassung von 1791?",
   ["Sie machte Frankreich zur konstitutionellen Monarchie mit Gewaltenteilung und Zensuswahlrecht.", "Sie führte eine Republik ohne Wahlen ein.", "Sie stärkte die absolute Macht des Königs.", "Sie schaffte alle Gesetze ab."], 0,
   "Der König behielt ein aufschiebendes Veto. Wählen durften nur Männer mit ausreichend Steuerleistung („Aktivbürger“).")
short("Wie nennt man ein Wahlrecht, das an Besitz oder Steuerleistung gebunden ist?", ["Zensuswahlrecht", "Dreiklassenwahlrecht", "Census"],
      "Zensuswahlrecht schließt ärmere Bürger aus. Bis ins 19. Jahrhundert war es in vielen Verfassungen üblich.", "Das Wort stammt vom lateinischen census (Vermögensschätzung).")
mc("Was bedeutete die gescheiterte Flucht Ludwigs XVI. nach Varennes im Juni 1791?",
   ["Das Vertrauen in den König schwand, und die Forderung nach einer Republik wuchs.", "Der König wurde Präsident.", "Frankreich trat dem Heiligen Römischen Reich bei.", "Napoleon wurde Kaiser."], 0,
   "Der König wurde erkannt und zurückgebracht. Für viele Franzosen war er nun ein Verräter, der mit dem Ausland paktieren wollte.")
mc("Welche Folge hatte die Kriegserklärung Frankreichs an Österreich im April 1792?",
   ["Die Revolution radikalisierte sich, und im September 1792 wurde die Republik ausgerufen.", "Der König wurde gestärkt.", "Frankreich schloss einen Frieden mit allen Nachbarn.", "Die Generalstände tagten erneut."], 0,
   "Der Krieg brachte Niederlagen, Angst vor Verrat und den Sturm auf die Tuilerien im August 1792. Daraufhin trat der Nationalkonvent zusammen.")
year("In welchem Jahr wurde Ludwig XVI. hingerichtet? Gib nur die Jahreszahl ein.", 1793,
     "Am 21. Januar 1793 wurde der König mit der Guillotine hingerichtet. Danach standen die europäischen Monarchien in einer Koalition gegen Frankreich.")
mc("Was kennzeichnete die „Terreur“ (Schreckensherrschaft) 1793/94?",
   ["Der Wohlfahrtsausschuss unter Robespierre ließ tausende vermeintliche Gegner der Revolution hinrichten.", "Der König regierte mit Hilfe der Generalstände.", "Ein Friedensvertrag beendete den Krieg.", "Es gab freie Wahlen für Frauen."], 0,
   "Die Revolutionsregierung wollte die Republik im Krieg und Bürgerkrieg retten und griff zu Terror. Sie zeigt, wie die Revolution ihre eigenen Ideale verletzen konnte.")
tf("Maximilien Robespierre wurde im Juli 1794 gestürzt und selbst mit der Guillotine hingerichtet.", True,
   "Richtig. Am 9. Thermidor (27. Juli 1794) stürzte der Konvent ihn. Damit endete die Phase der Terreur.")
mc("Wodurch gelangte Napoleon Bonaparte 1799 an die Macht?",
   ["durch den Staatsstreich des 18. Brumaire", "durch eine freie Volkswahl nach der Verfassung von 1791", "durch Erbfolge", "durch den Wiener Kongress"], 0,
   "Das Direktorium war schwach und unbeliebt. Napoleon wurde Erster Konsul, 1804 Kaiser. So endete die Revolution in einer autoritären Herrschaft.")
mc("Welche dauerhafte Wirkung hatte der Code civil von 1804?",
   ["Gleichheit vor dem Gesetz, Eigentumsschutz und Zivilehe wurden in vielen Staaten Europas Vorbild.", "Er führte die Leibeigenschaft wieder ein.", "Er schaffte das Eigentum ab.", "Er setzte die Ständeordnung wieder ein."], 0,
   "Der „Code Napoléon“ prägte das Recht in Rheinbundstaaten, linksrheinischen Gebieten, Belgien und Italien. Frauen blieben darin allerdings rechtlich benachteiligt.")
match("Ordne die politischen Leitideen ihrem Kern zu.",
      [["Liberalismus", "Freiheit des Einzelnen, Verfassung und Gewaltenteilung"], ["Konservatismus", "Bewahrung gewachsener Ordnung und Autorität"],
       ["Nationalismus", "Zusammengehörigkeit und Selbstbestimmung der Nation"], ["Sozialismus", "Gleichheit, gemeinschaftliche Verfügung über Produktionsmittel"]],
      "Die Revolution und die Industrialisierung ließen konkurrierende Ideen entstehen, die das 19. Jahrhundert prägten.")
mc("Welcher Brite gilt mit seinen „Betrachtungen über die Revolution in Frankreich“ (1790) als Wegbereiter des Konservatismus?",
   ["Edmund Burke", "Adam Smith", "Isaac Newton", "Karl Marx"], 0,
   "Burke warnte vor dem radikalen Bruch mit der Tradition. Er bevorzugte schrittweise Reformen.")
mc("Worin unterscheiden sich Reform und Revolution am deutlichsten?",
   ["Reformen verändern Bestehendes schrittweise, Revolutionen stürzen die Ordnung grundlegend und oft gewaltsam.", "Reformen sind immer gewaltsam, Revolutionen nie.", "Beide Begriffe bedeuten dasselbe.", "Revolutionen werden stets von Königen angeordnet."], 0,
   "Die Grenze ist fließend: Preußens Reformen kamen „von oben“, Frankreichs Umsturz „von unten“. Beide wollten aber Strukturen modernisieren.")
year("In welchem Jahr endete das Heilige Römische Reich Deutscher Nation? Gib nur die Jahreszahl ein.", 1806,
     "Franz II. legte am 6. August 1806 die Kaiserkrone nieder, nachdem sich 16 Fürsten im Rheinbund unter Napoleons Schutz gestellt hatten.")
mc("Was war der Rheinbund?",
   ["ein 1806 gegründeter Zusammenschluss deutscher Mittelstaaten unter dem Protektorat Napoleons", "ein Handelsverband des Mittelalters", "ein Bündnis gegen Napoleon", "die Vorstufe des Deutschen Bundes von 1815"], 0,
   "Die Mitglieder stellten Truppen für Napoleon. Dafür erhielten sie Gebiete und modernisierten ihre Verwaltung nach französischem Vorbild.")
mc("Welcher bayerische Minister trieb unter Napoleons Einfluss die Modernisierung Bayerns voran?",
   ["Maximilian von Montgelas", "Fürst Metternich", "Wilhelm von Humboldt", "Otto von Bismarck"], 0,
   "Montgelas schuf eine zentrale Verwaltung, schaffte Privilegien ab und gab Bayern 1808 eine Verfassung.")
mc("Welche Niederlage Preußens löste die Reformen aus?",
   ["Jena und Auerstedt 1806", "Waterloo 1815", "Königgrätz 1866", "Sedan 1870"], 0,
   "Der preußische Staat brach 1806 militärisch zusammen und verlor im Frieden von Tilsit 1807 etwa die Hälfte seines Gebiets. Eine Erneuerung galt als Überlebensfrage.")
match("Ordne die preußischen Reformen ihrem Inhalt zu.",
      [["Oktoberedikt 1807", "Aufhebung der Erbuntertänigkeit der Bauern"], ["Städteordnung 1808", "Selbstverwaltung der Städte durch gewählte Bürger"],
       ["Gewerbefreiheit 1810/11", "Aufhebung des Zunftzwangs"], ["Heeresreform", "Wehrpflicht statt Söldnerheer"]],
      "Die Reformen sollten Eigeninitiative und Identifikation der Untertanen mit dem Staat stärken.")
short("Wie hieß der preußische Staatsmann, nach dem zusammen mit Hardenberg die Reformen benannt werden? „Freiherr vom …“",
      ["Stein", "Freiherr vom Stein", "Karl vom Stein", "vom Stein"],
      "Stein setzte das Oktoberedikt und die Städteordnung durch. Hardenberg führte die Reformen ab 1810 fort.", "Ein kurzes Wort, das auch Mineral bedeuten kann.")
mc("Warum bezeichnet man die preußischen Reformen als „Revolution von oben“?",
   ["Staatsbeamte setzten den Wandel selbst durch, um eine Revolution von unten zu verhindern.", "Der König ließ sich stürzen.", "Das Volk erzwang sie mit Waffen.", "Sie wurden von Frankreich verboten."], 0,
   "Hardenberg schrieb 1807 sinngemäß, man müsse eine Revolution im guten Sinne durch Weisheit der Regierung bewirken, statt sie von unten zu erleiden.")
mc("Was gelang durch Wilhelm von Humboldts Bildungsreform?",
   ["Gründung der Berliner Universität 1810 und Ausbau eines einheitlichen Schulwesens", "Einführung der Schulpflicht in Frankreich", "Verbot der Universitäten", "Abschaffung der Gymnasien"], 0,
   "Humboldt wollte freie Bildung durch Einheit von Forschung und Lehre. Das Modell wurde weltweit einflussreich.")
mc("Welche Bedeutung hatte das Edikt von 1812 für die Juden in Preußen?",
   ["Sie wurden zu Staatsbürgern mit vielen, aber nicht allen Rechten.", "Sie wurden aus Preußen ausgewiesen.", "Sie erhielten volles Wahlrecht für alle Ämter.", "Es änderte nichts."], 0,
   "Staatsämter blieben ihnen vielfach verwehrt. Die volle rechtliche Gleichstellung kam erst mit der Reichsgründung 1871.")
cloze("Die Reformen in Preußen waren eine Antwort auf die Niederlage gegen ___. Sie sollten den Staat durch mehr Freiheit und Beteiligung der ___ stärken.",
      [["Napoleon", "Frankreich"], ["Bürger", "Untertanen", "Bürgerinnen und Bürger"]],
      "Modernisierung war für Preußen eine Frage des Überlebens im Zeitalter Napoleons.")
mc("Wo begann die Industrielle Revolution?",
   ["in England", "in Preußen", "in Russland", "in Spanien"], 0,
   "England hatte Kohle und Eisen, Kapital, Kolonien, Absatzmärkte und politische Stabilität. Ab etwa 1760 mechanisierte sich zuerst die Textilindustrie.")
multi("Welche Faktoren begünstigten die Industrialisierung in England? (mehrere richtig)",
      ["reiche Kohle- und Eisenvorkommen", "Kolonialhandel und Absatzmärkte", "Kapital im Bürgertum", "eine zersplitterte Zollordnung mit vielen Binnengrenzen", "ein Verbot des freien Unternehmertums"], [0, 1, 2],
      "Gerade Zollgrenzen und Zunftzwang hemmten die Entwicklung in Deutschland. Der Zollverein von 1834 half, sie zu überwinden.")
match("Ordne die Erfindung dem passenden Bereich zu.",
      [["Spinning Jenny (Hargreaves)", "Textilindustrie"], ["Dampfmaschine (Watt)", "universelle Antriebsquelle"], ["Stockton-Darlington-Bahn 1825", "Eisenbahnverkehr"], ["Telegraf", "Nachrichtenübermittlung"]],
      "Technische Neuerungen verstärkten sich gegenseitig: Dampfmaschine, Eisenbahn und Kohle gehören eng zusammen.")
year("In welchem Jahr fuhr in Deutschland die erste Eisenbahn zwischen Nürnberg und Fürth? Gib nur die Jahreszahl ein.", 1835,
     "Die „Ludwigseisenbahn“ fuhr am 7. Dezember 1835. Bald folgten Strecken in ganz Deutschland, die Wirtschaft und Nachrichtenverkehr stark veränderten.")
tf("Der Deutsche Zollverein von 1834 beseitigte Binnenzölle zwischen den beteiligten deutschen Staaten.", True,
   "Richtig. Er schuf einen großen Wirtschaftsraum unter preußischer Führung, ohne Österreich. Er erleichterte so auch das politische Zusammenwachsen.")
mc("Welches Problem ist mit dem Begriff „Soziale Frage“ im 19. Jahrhundert gemeint?",
   ["die Not der Fabrikarbeiter durch Armut, lange Arbeitszeiten und fehlende Absicherung", "die Frage nach dem Wahlrecht der Fürsten", "die Frage nach der Religion der Kaufleute", "die Planung von Eisenbahnstrecken"], 0,
   "Die Soziale Frage führte zu Gewerkschaften, Arbeiterparteien, kirchlicher Sozialarbeit und später zur staatlichen Sozialpolitik.")
mc("Welche Folge der Industrialisierung ist richtig beschrieben?",
   ["Städte wuchsen stark, und die Gesellschaft gliederte sich zunehmend in Bürgertum und Arbeiterschaft.", "Die Bevölkerung wanderte vollständig aufs Land.", "Der Adel verschwand sofort.", "Es entstanden keine Arbeitsplätze."], 0,
   "Landflucht und Verstädterung veränderten das Leben grundlegend. Neue Klassengegensätze führten zu politischen Bewegungen.")
tf("Nach der Französischen Revolution erlosch in Europa jeder Wunsch nach Verfassung und Mitbestimmung.", False,
   "Falsch. Der Wiener Kongress wollte zwar die alte Ordnung wiederherstellen, aber die Ideen von Freiheit, Gleichheit und Nation blieben lebendig und führten 1830 und 1848 zu neuen Aufständen.")
mc("Wie wird die Französische Revolution in der Forschung häufig bewertet?",
   ["als Wegbereiterin der Moderne mit Menschenrechten und Volkssouveränität, aber auch mit Gewalt und Terror", "als völlig bedeutungslos", "als rein deutsche Revolution", "als Rückkehr zum Absolutismus"], 0,
   "Eine abgewogene Bewertung benennt Errungenschaften wie Rechtsgleichheit und Volkssouveränität ebenso wie die Terreur.")
mc("Welches Problem zeigt der Revolutionsverlauf von 1789 bis 1799 besonders?",
   ["Ideale der Freiheit können in Gewalt und autoritäre Herrschaft umschlagen, wenn Institutionen schwach sind.", "Revolutionen verlaufen stets friedlich.", "Verfassungen verhindern jeden Konflikt.", "Der König bleibt immer an der Macht."], 0,
   "Vom Ballhausschwur über Terreur und Direktorium bis zu Napoleon: Der Weg zeigt, wie Radikalisierung, Krieg und Krise eine Revolution verändern.")
order("Bringe die Stationen von der Revolution zu Napoleon in die richtige Reihenfolge.",
      ["Ausrufung der Republik in Frankreich", "Hinrichtung Ludwigs XVI.", "Terreur unter Robespierre", "Direktorium", "Staatsstreich Napoleons", "Kaiserkrönung Napoleons"],
      "1792 – 1793 – 1793/94 – 1795 – 1799 – 1804. Die Republik endete in einer Alleinherrschaft.", "Die Kaiserkrönung steht am Ende.")
cloze("Montesquieu forderte die Teilung der Staatsgewalt in ___, ___ und Judikative.",
      [["Legislative", "gesetzgebende Gewalt"], ["Exekutive", "ausführende Gewalt"]],
      "Die Gewalten sollen sich gegenseitig kontrollieren. Das ist ein Grundprinzip moderner Verfassungsstaaten, auch des Grundgesetzes.", "Gesetzgebung und Ausführung.")
free("Erörtere, ob die preußischen Reformen eher als Reform oder als Revolution zu bewerten sind. Nutze mindestens zwei Argumente.",
     "Für Reform: Der Staat und seine Beamten führten die Änderungen selbst ein, die Monarchie und die Ständeordnung blieben grundsätzlich bestehen, und es gab keine Verfassung "
     "mit Volkssouveränität. Für Revolution: Die rechtliche Grundlage der Gesellschaft änderte sich tief (Bauernbefreiung, Gewerbefreiheit, Städteordnung, Wehrpflicht). "
     "Fazit: „Revolution von oben“ – tiefer Wandel ohne Systemsturz, mit Ziel der Stabilisierung des Staates.",
     ["mindestens zwei Argumente", "Begriffe Reform und Revolution unterschieden", "begründetes Urteil"])
free("Beurteile die Bedeutung der Erklärung der Menschen- und Bürgerrechte von 1789 für die Entwicklung moderner Demokratien.",
     "Die Erklärung formulierte allgemeine Rechte wie Freiheit, Gleichheit vor dem Gesetz und Eigentum, begründete Volkssouveränität und Gewaltenteilung und wirkte als Vorbild für "
     "Verfassungen in Europa und der Welt. Einschränkungen: faktisch galt sie zunächst für Männer, Frauen und Sklaven blieben ausgeschlossen. Dennoch lieferte sie den Maßstab, an dem "
     "spätere Bewegungen Rechte einforderten.",
     ["Bedeutung genannt", "Einschränkung genannt", "abgewogenes Urteil"])
# <<< reformrev
# >>> nation
topic("nation")
mc("Was kennzeichnet eine „Staatsnation“?",
   ["Die Zugehörigkeit beruht auf dem politischen Willen und der gemeinsamen Staatsbürgerschaft.", "Die Zugehörigkeit beruht allein auf gemeinsamer Abstammung.", "Sie besteht nur aus einer Religionsgemeinschaft.", "Sie hat keinen Staat."], 0,
   "Frankreich gilt als klassische Staatsnation. Ernest Renan sprach später von der Nation als „tägliches Plebiszit“. Das Gegenmodell ist die Kulturnation.", "Denke an Frankreich 1789.")
mc("Worauf stützt sich eine „Kulturnation“?",
   ["auf gemeinsame Sprache, Kultur, Geschichte und Herkunft, auch ohne gemeinsamen Staat", "auf einen gemeinsamen König", "auf einen gemeinsamen Zollverein", "auf eine gemeinsame Währung"], 0,
   "Deutschland war um 1800 politisch zersplittert, verstand sich aber über Sprache und Kultur als Einheit. Herder und Fichte prägten dieses Denken.")
short("Wie heißt der Philosoph, der 1807/08 in Berlin die „Reden an die deutsche Nation“ hielt? (Nachname)", ["Fichte", "Johann Gottlieb Fichte"],
      "Fichte rief unter französischer Besatzung zu geistiger Erneuerung und nationaler Selbstbehauptung auf. Seine Gedanken wurden später auch nationalistisch zugespitzt.", "Der Vorname lautet Johann Gottlieb.")
mc("Welche Wirkung hatten die Befreiungskriege 1813 bis 1815 auf das nationale Denken in Deutschland?",
   ["Sie stärkten das Gefühl einer gemeinsamen deutschen Nation gegen Napoleon.", "Sie beendeten jedes nationale Denken.", "Sie führten sofort zu einem deutschen Nationalstaat.", "Sie schufen eine deutsche Republik."], 0,
   "Der Sieg über Napoleon (Völkerschlacht bei Leipzig 1813) weckte die Hoffnung auf Einheit und Verfassung. Der Wiener Kongress erfüllte sie nicht.")
year("In welchem Jahr fand die Völkerschlacht bei Leipzig statt? Gib nur die Jahreszahl ein.", 1813,
     "Im Oktober 1813 besiegten Russland, Preußen, Österreich und Schweden Napoleon. Es war die größte Schlacht Europas vor dem Ersten Weltkrieg.")
mc("Was legte der Wiener Kongress 1814/15 für Deutschland fest?",
   ["einen lockeren Deutschen Bund aus 35 Fürstentümern und vier Freien Städten", "einen deutschen Einheitsstaat", "eine deutsche Republik", "die Rückkehr zum Heiligen Römischen Reich"], 0,
   "Metternich und die Siegermächte wollten Legitimität und Gleichgewicht statt nationaler Einheit. Der Bundestag in Frankfurt blieb schwach.")
mc("Was bedeutete das Prinzip der „Restauration“ in der Politik Metternichs?",
   ["die Wiederherstellung der vorrevolutionären Ordnung und der legitimen Fürsten", "die Einführung der Volkssouveränität", "die Gründung neuer Republiken", "die Abschaffung der Monarchien"], 0,
   "Metternich fürchtete liberale und nationale Bewegungen und unterdrückte sie durch Zensur und Überwachung.")
mc("Welche Forderungen vertraten die Burschenschaften beim Wartburgfest 1817?",
   ["Einheit Deutschlands und Freiheitsrechte", "Rückkehr zur Ständeordnung", "Ausweitung der Zensur", "die Kaiserkrone für Napoleon"], 0,
   "Studenten feierten auf der Wartburg bei Eisenach den Jahrestag der Reformation und der Völkerschlacht. Die Farben Schwarz-Rot-Gold wurden zum Symbol.", "Der Ort liegt in Thüringen.")
mc("Welches Ereignis nahm die Regierung 1819 zum Anlass für die Karlsbader Beschlüsse?",
   ["die Ermordung des Schriftstellers August von Kotzebue durch einen Burschenschafter", "der Sturz Napoleons", "die Gründung des Zollvereins", "die Pariser Julirevolution"], 0,
   "Die Beschlüsse verboten die Burschenschaften, verschärften Zensur und überwachten Universitäten. Sie sind ein Kennzeichen der Unterdrückung im Vormärz.")
match("Ordne die Ereignisse des Vormärz zu.",
      [["Wartburgfest", "1817"], ["Karlsbader Beschlüsse", "1819"], ["Hambacher Fest", "1832"], ["Göttinger Sieben", "1837"]],
      "Der Vormärz war geprägt von Forderungen nach Einheit und Freiheit und von obrigkeitlicher Unterdrückung.", "Die Zahlen liegen zwischen 1817 und 1837.")
mc("Was wurde auf dem Hambacher Fest 1832 öffentlich gefordert?",
   ["nationale Einheit, Volkssouveränität und Pressefreiheit", "die Rückkehr der Leibeigenschaft", "die Herrschaft eines Kaisers von Gottes Gnaden", "ein Bündnis mit Napoleon"], 0,
   "Etwa 30 000 Menschen zogen zum Hambacher Schloss in der Pfalz. Schwarz-Rot-Gold wurde massenhaft gezeigt.")
tf("Die Farben Schwarz-Rot-Gold gehen auf Freiheitsbewegungen des frühen 19. Jahrhunderts zurück und stehen heute für die Bundesrepublik Deutschland.", True,
   "Richtig. Sie standen 1848 und in der Weimarer Republik für Freiheit und Einheit. Das Kaiserreich nutzte Schwarz-Weiß-Rot.")
mc("Welche Rolle spielte der Deutsche Zollverein ab 1834?",
   ["Er schuf einen gemeinsamen Wirtschaftsraum und förderte die wirtschaftliche Einheit.", "Er schuf eine deutsche Verfassung.", "Er führte Wahlen ein.", "Er schloss Preußen aus."], 0,
   "Der Zollverein umfasste die meisten deutschen Staaten ohne Österreich. Er bereitete die kleindeutsche Lösung wirtschaftlich vor.")
mc("Welche Länder lösten im Februar und März 1848 die europäische Revolutionswelle aus?",
   ["zuerst Frankreich, dann folgten viele Staaten des Deutschen Bundes", "Spanien und Portugal allein", "Russland und die Türkei", "die USA"], 0,
   "In Paris wurde die Monarchie gestürzt. Die Märzforderungen in Deutschland lauteten Pressefreiheit, Geschworenengerichte, Volksbewaffnung und ein deutsches Parlament.")
year("In welchem Jahr trat die Frankfurter Nationalversammlung in der Paulskirche zusammen? Gib nur die Jahreszahl ein.", 1848,
     "Am 18. Mai 1848 begann das erste frei gewählte gesamtdeutsche Parlament seine Arbeit. Gewählt wurden die Abgeordneten von volljährigen, selbstständigen Männern.")
match("Ordne die Lösungsvorschläge für die deutsche Frage 1848/49 zu.",
      [["Großdeutsche Lösung", "Nationalstaat mit Österreich"], ["Kleindeutsche Lösung", "Nationalstaat ohne Österreich unter preußischer Führung"],
       ["Erbkaisertum", "erbliche Kaiserwürde für den preußischen König"], ["Republik", "Staatsoberhaupt ohne Monarchie"]],
      "Die Paulskirche entschied sich im Frühjahr 1849 für die kleindeutsche Lösung mit einem Erbkaiser.")
mc("Warum scheiterte die Revolution von 1848/49 am Ende?",
   ["Der preußische König lehnte die Kaiserkrone ab, und die alten Machtträger konnten mit ihrem Militär die Revolution niederschlagen.", "Das Volk wollte keine Veränderung.", "Der Zollverein verbot sie.", "Napoleon III. besetzte Deutschland."], 0,
   "Friedrich Wilhelm IV. verweigerte im April 1849 die „Krone aus der Gosse“, die von einem Parlament statt von Fürsten angeboten wurde. Danach griffen Truppen in Sachsen, der Pfalz und Baden ein.")
multi("Welche Ursachen trugen zum Scheitern der Revolution 1848/49 bei? (mehrere richtig)",
      ["Uneinigkeit der Revolutionäre zwischen Liberalen und Radikalen", "Fehlende eigene Machtmittel der Nationalversammlung", "Die Nationalitätenfrage, vor allem im Habsburgerreich", "Eine Mehrheit für den Anschluss an Frankreich", "Die Annahme der Verfassung durch alle Fürsten"], [0, 1, 2],
      "Das Parlament hatte weder Armee noch Verwaltung und war auf die Fürsten angewiesen. Als die Gegenkräfte stark wurden, scheiterte es.")
mc("Welche Bedeutung hat die Paulskirchenverfassung von 1849, obwohl sie nie in Kraft trat?",
   ["Ihr Grundrechtekatalog und der Gedanke eines Verfassungsstaates wirkten später weiter.", "Sie wurde sofort umgesetzt.", "Sie führte eine absolute Monarchie ein.", "Sie hatte keinerlei Wirkung."], 0,
   "Das Grundgesetz von 1949 und die Weimarer Verfassung knüpften an Ideen der Paulskirche an. Die Revolution ist deshalb mehr als nur ein Misserfolg.")
tf("Nach dem Scheitern der Revolution von 1848/49 gab es in den deutschen Einzelstaaten keinerlei Verfassungen oder Parlamente mehr.", False,
   "Falsch. In vielen Staaten, auch in Preußen (Dreiklassenwahlrecht, Verfassung von 1850), blieben Verfassungen und Parlamente bestehen, wenn auch mit eingeschränkten Rechten.")
short("Wer wurde 1862 preußischer Ministerpräsident und löste den Verfassungskonflikt mit seiner „Lückentheorie“?", ["Bismarck", "Otto von Bismarck"],
      "Bismarck regierte ohne bewilligten Haushalt. Er rechtfertigte das damit, dass die Verfassung für diesen Fall eine „Lücke“ lasse.", "Er wurde später „Eiserner Kanzler“ genannt.")
cloze("Bismarck sagte 1862 sinngemäß, die großen Fragen der Zeit würden nicht durch Reden und Mehrheitsbeschlüsse entschieden, sondern durch ___ und ___.",
      [["Eisen"], ["Blut"]],
      "Das Zitat von „Blut und Eisen“ wird oft für seine Machtpolitik angeführt. Er fiel in einer Rede vor der Budgetkommission des preußischen Abgeordnetenhauses.")
order("Bringe die Schritte zur Reichseinigung in die richtige Reihenfolge.",
      ["Deutsch-Dänischer Krieg", "Deutscher Krieg (Schlacht bei Königgrätz)", "Gründung des Norddeutschen Bundes", "Deutsch-Französischer Krieg", "Kaiserproklamation in Versailles"],
      "1864 – 1866 – 1867 – 1870/71 – 18. Januar 1871. Die Einheit wurde „von oben“ durch preußische Kriegspolitik erreicht.", "Der Norddeutsche Bund folgte auf Österreichs Niederlage.")
mc("Was war die Folge der Schlacht bei Königgrätz 1866?",
   ["Österreich schied aus Deutschland aus, Preußen führte den Norddeutschen Bund.", "Österreich führte den Deutschen Bund weiter.", "Frankreich eroberte Süddeutschland.", "Preußen wurde aufgelöst."], 0,
   "Damit setzte sich die kleindeutsche Lösung faktisch durch. Bismarck schonte Österreich bewusst, um es später nicht als Gegner zu haben.")
mc("Warum gilt die Emser Depesche 1870 als Auslöser des Deutsch-Französischen Krieges?",
   ["Bismarck kürzte sie so, dass Frankreich sich beleidigt fühlte und den Krieg erklärte.", "Sie war eine Kriegserklärung Preußens.", "Sie enthielt einen Friedensvertrag.", "Sie forderte die Kaiserkrone für Napoleon III."], 0,
   "Hintergrund war der Streit um die spanische Thronkandidatur eines Hohenzollern. Frankreich erklärte am 19. Juli 1870 den Krieg.")
year("In welchem Jahr wurde das Deutsche Kaiserreich in Versailles ausgerufen? Gib nur die Jahreszahl ein.", 1871,
     "Am 18. Januar 1871 wurde Wilhelm I. im Spiegelsaal von Versailles zum Deutschen Kaiser ausgerufen. Für Frankreich war das eine Demütigung.")
mc("Warum bezeichnet man die Reichsgründung 1871 als „Revolution von oben“?",
   ["Fürsten und Militärs setzten die Einheit durch, nicht das Volk in einer Revolution.", "Das Volk stürzte die Fürsten.", "Eine Nationalversammlung entschied alles.", "Frankreich schuf das Reich."], 0,
   "Anders als 1848 kam die Einheit durch Bismarcks Politik und Kriege. Die Fürsten blieben, und der Nationalstaat wurde monarchisch.")
mc("Welche Aussage über die Reichsverfassung von 1871 trifft zu?",
   ["Der Reichstag wurde nach allgemeinem, gleichem und geheimem Männerwahlrecht gewählt, der Kanzler war aber vom Kaiser abhängig.", "Der Kanzler wurde vom Reichstag gewählt.", "Frauen durften wählen.", "Es gab keinen Reichstag."], 0,
   "Das Kaiserreich war eine konstitutionelle Monarchie mit starker Stellung von Kaiser und Kanzler, aber ohne parlamentarische Verantwortung der Regierung.")
match("Ordne die Organe des Kaiserreichs ihrer Aufgabe zu.",
      [["Kaiser", "ernannte und entließ den Reichskanzler und war Oberbefehlshaber"], ["Reichskanzler", "leitete die Regierung, vom Kaiser abhängig"],
       ["Bundesrat", "Vertretung der Einzelstaaten"], ["Reichstag", "gewähltes Parlament mit Gesetzgebungs- und Budgetrecht"]],
      "Das Reich war ein Bundesstaat, in dem Preußen dominierte.")
mc("Was war das Ziel des Kulturkampfes in den 1870er-Jahren?",
   ["den Einfluss der katholischen Kirche und der Zentrumspartei zurückdrängen", "den Protestantismus verbieten", "die Juden ausweisen", "Schulen abschaffen"], 0,
   "Bismarck sah im politischen Katholizismus „Reichsfeinde“. Der Kampf erreichte aber das Gegenteil: Das Zentrum wuchs. Später lenkte er ein.")
mc("Mit welcher Doppelstrategie reagierte Bismarck auf die wachsende Arbeiterbewegung?",
   ["Sozialistengesetz (1878) und Sozialversicherung (1880er)", "Verbot des Reichstags", "Wahlrecht nur für Arbeiter", "Gleichbehandlung ohne Gesetze"], 0,
   "„Zuckerbrot und Peitsche“: Das Sozialistengesetz verbot die SPD-Organisationen, die Sozialversicherung sollte Arbeiter an den Staat binden.")
match("Ordne die Sozialversicherungen Bismarcks dem Jahr zu.",
      [["Krankenversicherung", "1883"], ["Unfallversicherung", "1884"], ["Invaliditäts- und Altersversicherung", "1889"]],
      "Damit entstand der erste staatliche Sozialversicherungsstaat der Welt. Das System ist Grundlage des heutigen Sozialstaates.")
tf("Das Sozialistengesetz verbot die SPD als Partei vollständig und untersagte den Sozialdemokraten, im Reichstag zu sitzen.", False,
   "Falsch. Verboten wurden Vereine, Versammlungen und Zeitungen. Sozialdemokraten durften weiter für den Reichstag kandidieren und zogen mit wachsenden Stimmen ein.")
mc("Welche Entwicklung kennzeichnete die Außenpolitik Bismarcks nach 1871?",
   ["ein kompliziertes Bündnissystem, um Frankreich zu isolieren und Krieg zu vermeiden", "eine aggressive Kolonialpolitik zur Eroberung Frankreichs", "ein Bündnis mit Frankreich gegen Russland", "der Austritt aus allen Bündnissen"], 0,
   "Das Reich galt als „saturiert“. Mit dem Dreibund (1882) und dem Rückversicherungsvertrag mit Russland (1887) wollte Bismarck das Gleichgewicht sichern.")
mc("Was bedeutet der „Wandel vom bürgerlich-liberalen zum integralen Nationalismus“?",
   ["Die Nation wurde zum höchsten Wert, andere Völker und innere „Feinde“ wurden abgewertet.", "Nationalismus wurde vollständig abgeschafft.", "Es entstand ein demokratischer Weltstaat.", "Nationale Symbole verschwanden."], 0,
   "Der frühe Nationalismus verband Nation mit Freiheit und Verfassung. Später betonte er Macht, Abgrenzung und Feindbilder. Das bereitete Imperialismus und völkischem Denken den Boden.")
mc("Welche Haltung nahmen viele nationalistische Gruppen im Kaiserreich gegenüber Minderheiten ein?",
   ["Sie forderten Anpassung oder grenzten Polen, Dänen, Elsässer und Juden aus.", "Sie schützten alle Minderheiten.", "Sie lehnten jede Nation ab.", "Sie führten Zweisprachigkeit überall ein."], 0,
   "Im Kaiserreich gab es Germanisierungspolitik in den polnischen Gebieten Preußens und Spannungen im Reichsland Elsass-Lothringen.")
tf("Die rechtliche Gleichstellung der Juden im Norddeutschen Bund (1869) und im Reich (1871) beendete den gesellschaftlichen Antisemitismus.", False,
   "Falsch. Rechtliche Emanzipation und gesellschaftliche Akzeptanz fielen auseinander. Ab 1879 verbreitete sich ein neuer, rassistisch begründeter Antisemitismus.")
mc("Was löste der Historiker Heinrich von Treitschke 1879 mit der Formel „Die Juden sind unser Unglück“ aus?",
   ["den Berliner Antisemitismusstreit", "die Gründung des Reichstags", "den Kulturkampf", "den Zollverein"], 0,
   "Aus dem Mund eines bekannten Professors wirkte die Formel hoffähig. Prominente Kritiker wie Theodor Mommsen widersprachen ihm.")
cloze("Juden strebten im 19. Jahrhundert nach rechtlicher ___ und gesellschaftlicher Gleichberechtigung. Viele übernahmen die Kultur ihrer Umgebung, was man ___ nennt.",
      [["Emanzipation", "Gleichstellung"], ["Assimilation", "Akkulturation"]],
      "Trotz dieser Anpassung wurden Juden häufig weiter ausgegrenzt. Der Antisemitismus des 19. Jahrhunderts verband alte Vorurteile mit rassistischen Ideen.")
mc("Welche Bedeutung hatte der Sedantag am 2. September im Kaiserreich?",
   ["Er erinnerte an den Sieg über Frankreich 1870 und wurde als nationaler Gedenktag begangen.", "Er war ein religiöser Feiertag.", "Er feierte die Weimarer Verfassung.", "Er erinnerte an den Mauerfall."], 0,
   "Gedenktage und Denkmäler dienten der nationalen Selbstvergewisserung und Abgrenzung gegenüber Frankreich.")
match("Ordne die Denkmäler dem Gedanken zu, an den sie erinnern.",
      [["Hermannsdenkmal", "Sieg der Germanen über die Römer im Teutoburger Wald"], ["Völkerschlachtdenkmal in Leipzig", "Sieg über Napoleon 1813"],
       ["Kyffhäuserdenkmal", "Kaiser Wilhelm I. und die Barbarossa-Sage"], ["Niederwalddenkmal", "Gründung des Kaiserreichs 1871 (Germania)"]],
      "Nationaldenkmäler verbanden Geschichte, Mythos und Gegenwart. Das Kyffhäuserdenkmal liegt in Thüringen.", "Eines der Denkmäler steht in Thüringen.")
mc("Warum sind Denkmäler und Gedenktage „Geschichtskultur“?",
   ["Sie zeigen, wie spätere Generationen die Vergangenheit deuten und für Gegenwartszwecke nutzen.", "Sie sind objektive Quellen ohne Deutung.", "Sie dienen nur dem Tourismus.", "Sie ersetzen Archive."], 0,
   "Denkmäler sind keine neutralen Abbildungen. Sie bringen Deutungen ihrer Entstehungszeit zum Ausdruck. Quellenkritik gilt auch hier.")
mc("Welches Problem hatte das Kaiserreich als Nationalstaat in der Frage der nationalen Identität?",
   ["Viele Menschen fühlten sich zunächst eher als Preußen, Bayern oder Sachsen als als „Deutsche“.", "Alle Menschen waren sich sofort einig.", "Es gab keine Regionen mehr.", "Der Föderalismus wurde abgeschafft."], 0,
   "Das Reich war föderal gegliedert. Die nationale Identität musste durch Schule, Militärdienst, Denkmäler und Feiertage erst geschaffen werden.")
tf("Die kleindeutsche Reichsgründung 1871 löste die deutsche Frage endgültig, weil alle Deutschen in einem Staat lebten.", False,
   "Falsch. Millionen Deutsche lebten weiter in Österreich-Ungarn und anderswo. Die „deutsche Frage“ blieb im Kern offen.")
mc("Welche Entwicklung kennzeichnet das Kaiserreich unter Wilhelm II. nach 1890?",
   ["„Neuer Kurs“ mit persönlichem Machtanspruch des Kaisers, Flottenbau und Weltpolitik", "Rückzug aus allen internationalen Beziehungen", "Einführung der Republik", "Auflösung der Armee"], 0,
   "Nach Bismarcks Entlassung 1890 lief der Rückversicherungsvertrag aus. Die Flottenpolitik belastete das Verhältnis zu Großbritannien.")
year("In welchem Jahr traten die Karlsbader Beschlüsse in Kraft? Gib nur die Jahreszahl ein.", 1819,
     "Sie richteten sich gegen Burschenschaften und Pressefreiheit und stehen für die Restauration unter Metternich.")
mc("Welcher Gegensatz bestimmte die deutsche Politik zwischen 1815 und 1866 besonders stark?",
   ["der Dualismus zwischen Österreich und Preußen um die Führung in Deutschland", "der Streit zwischen Bayern und Sachsen um die Kaiserkrone", "der Konflikt zwischen Frankreich und Spanien", "der Streit zwischen Dänemark und Russland"], 0,
   "Beide Großmächte rangen um Einfluss im Deutschen Bund. 1866 entschied Preußen den Streit militärisch.")
free("Beurteile, ob das Kaiserreich ein moderner Staat oder ein Obrigkeitsstaat war. Nenne je zwei Argumente.",
     "Modern: allgemeines Männerwahlrecht zum Reichstag, Rechtsstaatlichkeit, Sozialgesetzgebung, wirtschaftliche Dynamik, Parteien und Verbände. Obrigkeitsstaatlich: Kanzler vom Kaiser abhängig, "
     "keine parlamentarische Verantwortung, Dominanz Preußens und des Militärs, Ausgrenzung von „Reichsfeinden“ (Katholiken, Sozialdemokraten, Minderheiten). Das Ergebnis ist ein Mischbild mit Spannungen.",
     ["zwei Argumente für Modernität", "zwei Argumente für Obrigkeitsstaat", "begründetes Fazit"])
free("Erkläre, warum die Revolution von 1848/49 im Rückblick sowohl als gescheitert als auch als wichtig beurteilt wird.",
     "Gescheitert: Die Einheit und die Verfassung wurden nicht erreicht, die alten Mächte siegten militärisch. Wichtig: Politisierung der Öffentlichkeit, Parteien, Grundrechtekatalog der Paulskirchenverfassung, "
     "Vorbild für spätere Verfassungen, Verfassungen in Einzelstaaten.",
     ["Scheitern erklärt", "Bedeutung erklärt"])
# <<< nation
# >>> imperkrieg
topic("imperkrieg")
mc("Was versteht man unter Imperialismus im Sinne der Geschichtswissenschaft des späten 19. Jahrhunderts?",
   ["das Streben von Staaten nach Ausdehnung ihrer Herrschaft und ihres Einflusses auf andere Gebiete, besonders in Übersee", "die Herrschaft eines Kaisers im Inneren", "ein Wirtschaftssystem ohne Handel", "die Einführung der Demokratie in Kolonien"], 0,
   "Der Begriff beschreibt die Epoche von etwa 1880 bis 1914, in der die Großmächte fast die ganze Welt untereinander aufteilten.")
multi("Welche Motive trieben die europäischen Mächte zum Imperialismus? (mehrere richtig)",
      ["Zugang zu Rohstoffen und Absatzmärkten", "Prestige und Machtgleichgewicht unter den Großmächten", "Sozialdarwinismus und angebliche „Zivilisierungsmission“", "Sorge um den Schutz der Menschenrechte der Kolonisierten", "Wunsch nach Abschaffung des Handels"], [0, 1, 2],
      "Wirtschaftliche, politische und ideologische Motive vermischten sich. Die behauptete „Zivilisierungsmission“ diente oft als Rechtfertigung von Ausbeutung.")
mc("Was meinte Rudyard Kipling 1899 mit „Bürde des weißen Mannes“?",
   ["Die Idee, Europäer und US-Amerikaner hätten die Pflicht, andere Völker zu „zivilisieren“.", "Die Steuerlast der Weißen in Europa.", "Eine Warnung vor der Kolonialpolitik.", "Ein Verbot der Sklaverei."], 0,
   "Der Satz steht für das rassistische Überlegenheitsdenken, das den Imperialismus rechtfertigte. Heute wird er als Ausdruck kolonialer Überheblichkeit kritisiert.")
short("Welche Konferenz regelte 1884/85 auf Einladung Bismarcks Grundregeln für die Aufteilung Afrikas? „… Konferenz“ (Ort)", ["Berliner Konferenz", "Berlin", "Kongokonferenz", "Berliner Kongokonferenz", "Kongo-Konferenz"],
      "Die Berliner Afrika- oder Kongokonferenz legte Regeln für die „Inbesitznahme“ fest. Afrikanische Herrscher waren nicht beteiligt. Die Grenzen wurden ohne Rücksicht auf Völker gezogen.", "Sie fand in der deutschen Hauptstadt statt.")
mc("Welches Ereignis in Deutsch-Südwestafrika gilt heute als erster Völkermord des 20. Jahrhunderts, den Deutschland beging?",
   ["die Niederschlagung des Aufstands der Herero und Nama 1904–1908", "der Boxeraufstand in China", "der Maji-Maji-Krieg in Ostafrika", "die Kongogräuel unter Leopold II."], 0,
   "Nach dem Aufstand ließ General Lothar von Trotha die Herero vertreiben und in Lagern festhalten. Zehntausende starben. Deutschland hat dies 2021 offiziell als Völkermord anerkannt.")
tf("Der Maji-Maji-Aufstand 1905 bis 1907 richtete sich gegen die deutsche Kolonialherrschaft in Ostafrika.", True,
   "Richtig. Er war eine große Erhebung verschiedener Völker gegen Zwangsarbeit und Steuern. Die Niederschlagung kostete Hunderttausende das Leben, viele durch Hunger.")
mc("Welche Ziele verband Reichskanzler Bülow 1897 mit seiner Forderung nach einem „Platz an der Sonne“?",
   ["Deutschland sollte als Weltmacht auftreten und Kolonien erwerben.", "Er wollte die Kolonien abschaffen.", "Er wollte Frankreich verbünden.", "Er wollte den Sozialismus fördern."], 0,
   "„Weltpolitik“ bedeutete Anspruch auf Gleichberechtigung mit Großbritannien. Das erzeugte Misstrauen bei den anderen Mächten.")
mc("Welche Folge hatte der deutsche Flottenbau unter Admiral Tirpitz?",
   ["Er verschlechterte das Verhältnis zu Großbritannien und löste ein Wettrüsten aus.", "Er förderte ein Bündnis mit Großbritannien.", "Er beendete das Wettrüsten.", "Er führte zur Abrüstung."], 0,
   "Großbritannien sah in der Flotte eine Bedrohung seiner Seemacht. Es näherte sich Frankreich und Russland an.")
match("Ordne die Bündnisse und Absprachen der Großmächte zu.",
      [["Dreibund", "Deutsches Reich, Österreich-Ungarn, Italien"], ["Entente cordiale (1904)", "Annäherung Großbritanniens und Frankreichs"],
       ["Zweibund (1894)", "Militärbündnis Frankreichs und Russlands"], ["Triple Entente (1907)", "Frankreich, Großbritannien, Russland"]],
      "Europa teilte sich in zwei Machtblöcke. Italien blieb 1914 neutral und trat 1915 aufseiten der Entente in den Krieg ein.")
tf("Die Marokkokrisen von 1905 und 1911 verbesserten die deutsch-französischen Beziehungen und stärkten den Dreibund.", False,
   "Falsch. In beiden Krisen stellte sich Großbritannien hinter Frankreich. Deutschland erschien international isoliert und aggressiv.")
mc("Was bezeichnet man als „Pulverfass Europas“ vor 1914?",
   ["den Balkan mit Spannungen zwischen Nationalbewegungen, Österreich-Ungarn, Russland und dem Osmanischen Reich", "die Nordsee", "die Alpen", "Skandinavien"], 0,
   "Die Balkankriege 1912/13 und Serbiens Streben nach einem südslawischen Staat bedrohten Österreich-Ungarn.")
year("In welchem Jahr wurde Thronfolger Franz Ferdinand in Sarajevo ermordet? Gib nur die Jahreszahl ein.", 1914,
     "Am 28. Juni 1914 erschoss der bosnisch-serbische Nationalist Gavrilo Princip das Thronfolgerpaar. Das Attentat war der Anlass, nicht die einzige Ursache des Krieges.")
order("Bringe die Ereignisse der Julikrise 1914 in die richtige Reihenfolge.",
      ["Attentat von Sarajevo", "Deutscher „Blankoscheck“ für Österreich-Ungarn", "Österreichisches Ultimatum an Serbien", "Kriegserklärung Österreich-Ungarns an Serbien",
       "Deutsche Kriegserklärung an Russland", "Kriegseintritt Großbritanniens"],
      "28. Juni – 5./6. Juli – 23. Juli – 28. Juli – 1. August – 4. August 1914. Bündnisverpflichtungen und Mobilmachungen ließen aus einem regionalen Konflikt einen Weltkrieg werden.", "Der Anlass steht am Anfang, der britische Kriegseintritt am Ende.")
mc("Was war der „Blankoscheck“ vom Juli 1914?",
   ["die Zusage Deutschlands, Österreich-Ungarn im Konflikt mit Serbien bedingungslos zu unterstützen", "ein Kredit der USA", "ein Friedensangebot", "eine Reparationsforderung"], 0,
   "Die Berliner Führung nahm das Risiko eines größeren Krieges bewusst in Kauf. Das ist ein Kernpunkt der Debatte um die Kriegsschuld.")
mc("Welche Idee lag dem Schlieffen-Plan zugrunde?",
   ["Frankreich über Belgien schnell zu besiegen, bevor Russland voll mobilisiert ist", "Russland zuerst mit allen Truppen besiegen", "Frieden mit Belgien", "einen langen Stellungskrieg im Westen"], 0,
   "Der Plan scheiterte 1914 an der Marne. Der Einmarsch in das neutrale Belgien brachte zudem Großbritannien in den Krieg.")
mc("Was versteht man unter dem „Burgfrieden“ 1914?",
   ["Die Parteien stellten innenpolitische Streitigkeiten für die Kriegszeit zurück.", "Ein Friedensvertrag mit Frankreich.", "Ein Waffenstillstand im Westen.", "Eine Verfassungsänderung."], 0,
   "Die SPD stimmte den Kriegskrediten zu. Kaiser Wilhelm II. sagte: „Ich kenne keine Parteien mehr, ich kenne nur noch Deutsche.“")
tf("Die Kriegsbegeisterung von 1914 erfasste die gesamte Bevölkerung gleichermaßen, auch Arbeiter und Landbevölkerung.", False,
   "Falsch. Vor allem in Städten und im Bildungsbürgertum gab es Begeisterung. Auf dem Land und in der Arbeiterschaft waren Sorge und Zurückhaltung verbreitet.")
mc("Warum erstarrte der Krieg im Westen ab Ende 1914?",
   ["Maschinengewehre und Artillerie begünstigten die Verteidigung, es kam zum Stellungskrieg.", "Alle Armeen hatten keine Munition.", "Die Kämpfe endeten.", "Die Armeen wurden demobilisiert."], 0,
   "Schützengräben zogen sich von der Nordsee bis zur Schweizer Grenze. Verdun und die Somme 1916 kosteten bei geringem Geländegewinn hunderttausende Leben.")
multi("Welche Merkmale machen den Ersten Weltkrieg zum „totalen Krieg“? (mehrere richtig)",
      ["Mobilisierung der gesamten Wirtschaft und Gesellschaft", "Einsatz neuer Waffen wie Giftgas, Flugzeuge und U-Booten", "Propaganda und Zensur", "ausschließlich Kämpfe zwischen Berufssoldaten", "Verzicht auf Rüstungsproduktion"], [0, 1, 2],
      "Nicht nur Soldaten, auch die Zivilbevölkerung war betroffen: durch Hunger (Steckrübenwinter 1916/17), Zwangsarbeit, Rationierung und Luftangriffe.")
match("Ordne Schlacht oder Ereignis dem Jahr zu.",
      [["Schlacht an der Marne", "1914"], ["erster großer Giftgaseinsatz bei Ypern", "1915"], ["Schlacht um Verdun", "1916"], ["Kriegseintritt der USA", "1917"]],
      "Die Jahre zeigen die Ausweitung und Technisierung des Krieges.")
mc("Warum wird 1917 als „Epochenjahr“ bezeichnet?",
   ["Der Kriegseintritt der USA und die Russische Revolution veränderten das globale Kräfteverhältnis.", "Der Krieg endete 1917.", "Deutschland wurde Republik.", "Der Völkerbund wurde gegründet."], 0,
   "Die USA traten auch wegen des uneingeschränkten deutschen U-Boot-Krieges ein. Russland schied nach der Oktoberrevolution aus dem Krieg aus. Damit begann der Aufstieg von USA und Sowjetunion.")
mc("Welches Argument führten die USA 1917 für ihren Kriegseintritt vor allem an?",
   ["den uneingeschränkten deutschen U-Boot-Krieg", "den Wunsch nach Kolonien in Afrika", "die Annexion Belgiens", "die Schlacht von Verdun"], 0,
   "Hinzu kam das aufgefangene „Zimmermann-Telegramm“, in dem Deutschland Mexiko ein Bündnis anbot. Präsident Wilson sprach vom Krieg „für die Demokratie“.")
short("Wie hieß der Friede, den das Deutsche Reich im März 1918 mit Sowjetrussland schloss und der Russland große Gebiete abnahm? „Brest-…“", ["Brest-Litowsk", "Brest Litowsk", "Frieden von Brest-Litowsk"],
      "Der Vertrag zeigt, welche Kriegsziele die deutsche Führung im Osten verfolgte. Er wurde mit der Niederlage 1918 hinfällig.", "Ein Ort im heutigen Belarus.")
mc("Welche Rolle spielten Wilsons „14 Punkte“ vom Januar 1918?",
   ["Sie forderten Selbstbestimmung der Völker, offene Diplomatie und einen Völkerbund.", "Sie forderten die Aufteilung Deutschlands.", "Sie schrieben Reparationen vor.", "Sie gründeten die UNO."], 0,
   "Viele Deutsche hofften auf einen milden Frieden auf dieser Grundlage. Im Vertrag von Versailles wurden die Punkte nur teilweise umgesetzt.")
year("In welchem Jahr endete der Erste Weltkrieg mit dem Waffenstillstand von Compiègne? Gib nur die Jahreszahl ein.", 1918,
     "Der Waffenstillstand wurde am 11. November 1918 geschlossen. Das Kaiserreich war zuvor durch die Novemberrevolution zusammengebrochen.")
mc("Welche der folgenden Aussagen zu den Folgen des Krieges ist zutreffend?",
   ["Es gab etwa zehn Millionen gefallene Soldaten und große Zerstörungen, und mehrere Monarchien brachen zusammen.", "Alle Monarchien blieben bestehen.", "Es gab kaum Tote.", "Es änderten sich keine Grenzen."], 0,
   "Das Deutsche, das Österreich-Ungarische, das Russische und das Osmanische Reich gingen unter. Neue Staaten wie Polen, die Tschechoslowakei und Jugoslawien entstanden.")
mc("Welche Aussage über den Vertrag von Versailles (1919) ist richtig?",
   ["Deutschland musste Gebiete abtreten, Reparationen zahlen, sein Heer auf 100 000 Mann begrenzen und das Rheinland entmilitarisieren.", "Deutschland durfte seine Armee vergrößern.", "Deutschland behielt alle Kolonien.", "Deutschland bekam Gebiete in Frankreich."], 0,
   "Elsass-Lothringen fiel an Frankreich, Posen und Westpreußen an Polen. Die Bevölkerung empfand den Vertrag mehrheitlich als „Schandfrieden“.")
mc("Was legte Artikel 231 des Versailler Vertrages fest?",
   ["Deutschland und seine Verbündeten waren als Urheber für alle Verluste und Schäden verantwortlich.", "Deutschland wurde zum Völkerbund eingeladen.", "Frankreich zahlte Reparationen.", "Die Republik wurde verboten."], 0,
   "Die Alliierten begründeten damit die Reparationen. In Deutschland wurde der Artikel als „Kriegsschuldlüge“ empört abgelehnt, obwohl er juristisch Haftung für Schäden meinte.")
mc("Wodurch unterschied sich die Pariser Friedenskonferenz 1919 vom Wiener Kongress 1815?",
   ["Der Verlierer war nicht beteiligt, und das Prinzip der nationalen Selbstbestimmung spielte eine große Rolle.", "Beide verhandelten mit dem Verlierer gleichberechtigt.", "Beide beschlossen Abrüstung der Sieger.", "In Paris gab es keine Territorialfragen."], 0,
   "Der Wiener Kongress band Frankreich wieder ein und baute auf Gleichgewicht. Versailles bestrafte, ohne eine dauerhafte Ordnung zu schaffen.")
mc("Welche Schwäche hatte der Völkerbund von Anfang an?",
   ["Die USA traten nicht bei, und er verfügte über keine eigene Streitmacht.", "Er hatte eine eigene Armee.", "Er umfasste nur Deutschland.", "Er bestimmte über die Innenpolitik aller Staaten."], 0,
   "Der Senat der USA lehnte den Vertrag von Versailles ab. Deutschland und die Sowjetunion waren zunächst ausgeschlossen.")
mc("Was gilt als Begründung für die Bezeichnung „Urkatastrophe des 20. Jahrhunderts“?",
   ["Der Krieg löste Umbrüche aus, die in Revolutionen, Diktaturen und den Zweiten Weltkrieg führten.", "Er blieb ohne Folgen.", "Er war ein reiner Grenzkonflikt.", "Er verhinderte Revolutionen."], 0,
   "Der amerikanische Diplomat George F. Kennan prägte den Begriff. Er betont den Kriegsausgang als Ausgangspunkt weiterer Katastrophen.")
mc("Wer löste 1961 mit dem Buch „Griff nach der Weltmacht“ die Fischer-Kontroverse aus?",
   ["der Hamburger Historiker Fritz Fischer", "Christopher Clark", "Golo Mann", "Hans-Ulrich Wehler"], 0,
   "Fischer behauptete, das Deutsche Reich habe 1914 einen Krieg bewusst riskiert, um Weltmacht zu werden. Das führte zu einer heftigen Debatte.")
mc("Welche These vertritt Christopher Clark in „Die Schlafwandler“ (2012)?",
   ["Alle Großmächte trugen durch Fehleinschätzungen zum Ausbruch des Krieges bei.", "Nur Deutschland trug Schuld.", "Nur Serbien trug Schuld.", "Der Krieg war ein Zufall ohne Akteure."], 0,
   "Clark betont das Zusammenspiel mehrerer Akteure. Die Forschung diskutiert bis heute das Gewicht deutscher Verantwortung.")
tf("In der Geschichtswissenschaft besteht heute Einigkeit, dass allein Serbien die Alleinschuld am Ersten Weltkrieg trug.", False,
   "Falsch. Die Mehrheit der Forschung sieht mehrere Verantwortliche. Besonders umstritten ist der Anteil der deutschen und der österreichischen Führung.")
mc("Welche Kriterien eignen sich, um die Kriegsschuldfrage seriös zu beurteilen?",
   ["Handlungsspielräume, Motive und Risikobereitschaft aller beteiligten Staaten", "nur die Meinung einer Zeitung", "die Zahl der Soldaten", "die Wetterlage"], 0,
   "Historische Urteile brauchen Quellen und nachvollziehbare Kriterien. Dazu gehört die Frage, wer wann welche Entscheidungen traf.")
tf("Ein Ziel der Siegermächte 1919 war es, Deutschland dauerhaft zu schwächen und zugleich einen neuen Krieg zu verhindern.", True,
   "Richtig. Die Ziele der Sieger unterschieden sich: Frankreich wollte Sicherheit, Großbritannien Gleichgewicht, die USA eine neue Ordnung. Der Vertrag erfüllte diese Erwartungen nur teilweise.")
cloze("Die Hauptgegner im Ersten Weltkrieg waren die ___ (Deutschland, Österreich-Ungarn, Osmanisches Reich, Bulgarien) und die ___ (u. a. Frankreich, Großbritannien, Russland, später USA).",
      [["Mittelmächte"], ["Entente", "Alliierten", "Alliierte", "Entente-Mächte", "Triple Entente"]],
      "Die Entente wurde nach 1917 durch die „assoziierten Mächte“ erweitert.")
tf("Der Völkermord an den Armeniern im Osmanischen Reich fand 1915/16 während des Ersten Weltkrieges statt.", True,
   "Richtig. Hunderttausende Armenier wurden deportiert und ermordet. Der Bundestag hat die Ereignisse 2016 als Völkermord bezeichnet.")
mc("Was bedeutet „Sozialimperialismus“ in der Forschung von Hans-Ulrich Wehler?",
   ["Äußere Expansion lenkt von inneren sozialen Spannungen ab und stabilisiert die herrschende Ordnung.", "Förderung des Sozialismus in Kolonien.", "Staatliche Sozialversicherung in Kolonien.", "Abschaffung der Armut durch Kriege."], 0,
   "Die These sagt, die Führung habe Weltpolitik auch zur Stabilisierung des Obrigkeitsstaates betrieben. Sie ist umstritten.")
mc("Welche Erklärung gab Lenin 1916 für den Imperialismus?",
   ["Er sei das „höchste Stadium des Kapitalismus“, getrieben von Monopolen und Kapitalexport.", "Er sei Ergebnis der Religion.", "Er entstehe durch Klimawandel.", "Er sei Resultat der Demokratie."], 0,
   "Lenin deutete den Krieg als Folge kapitalistischer Konkurrenz. Andere Theorien (z. B. Hobson, Schumpeter) setzen andere Schwerpunkte.")
tf("Imperialismustheorien sind unterschiedliche Erklärungsmodelle, die wirtschaftliche, politische oder kulturelle Ursachen betonen.", True,
   "Richtig. Keine Theorie erklärt alle Fälle. Ein reflektierter Umgang vergleicht Theorien am konkreten Beispiel.")
mc("Welche Region wurde nach dem Zusammenbruch des Osmanischen Reiches 1918 zu einem Mandatsgebiet der Siegermächte?",
   ["u. a. Palästina, Irak und Syrien", "Spanien", "Polen", "Finnland"], 0,
   "Der Völkerbund übertrug Frankreich und Großbritannien Mandate. Die damals gezogenen Grenzen prägen den Nahen Osten bis heute.")
short("Wie hieß der Attentäter, der am 28. Juni 1914 in Sarajevo den österreichischen Thronfolger erschoss? (Nachname)", ["Princip", "Gavrilo Princip"],
      "Princip gehörte einer nationalistischen Gruppe junger Bosnier an. Er wurde wegen seines Alters nicht zum Tode verurteilt.", "Vorname: Gavrilo.")
year("In welchem Jahr wurde der Vertrag von Versailles unterzeichnet? Gib nur die Jahreszahl ein.", 1919,
     "Am 28. Juni 1919, genau fünf Jahre nach dem Attentat von Sarajevo, unterschrieben die deutschen Vertreter im Spiegelsaal von Versailles.")
cloze("Im Versailler Vertrag musste Deutschland das Elsass und ___ an Frankreich abtreten. Die Reparationen wurden 1921 auf ___ Milliarden Goldmark festgesetzt.",
      [["Lothringen"], ["132"]],
      "Die Höhe der Reparationen belastete die Weimarer Republik schwer. Sie wurden später mehrfach neu verhandelt (Dawes-Plan, Young-Plan).", "Zweiter Teil der Region „Elsass-…“.")
match("Ordne die Staaten ihrer Rolle im Ersten Weltkrieg zu.",
      [["Deutsches Reich", "Mittelmächte"], ["Frankreich", "Entente"], ["Österreich-Ungarn", "Mittelmächte (Verbündeter Deutschlands)"], ["Großbritannien", "Entente (Kriegseintritt am 4. August 1914)"]],
      "Wegen der Bündnisse weitete sich der Krieg rasch aus.")
order("Bringe die Ereignisse des Kriegsendes in die richtige Reihenfolge.",
      ["Kriegseintritt der USA", "Friede von Brest-Litowsk", "Waffenstillstand von Compiègne", "Unterzeichnung des Versailler Vertrages"],
      "1917 – März 1918 – 11. November 1918 – 28. Juni 1919.", "Die Unterzeichnung in Versailles kommt zuletzt.")
free("Erkläre, warum Zeitgenossen und Historiker den Ersten Weltkrieg als „Urkatastrophe des 20. Jahrhunderts“ bezeichnen. Nenne mindestens drei Argumente.",
     "Der Krieg zerstörte Imperien und brachte Revolutionen (Russland, Deutschland). Er verursachte Millionen Tote und Traumata, ermöglichte Radikalisierung, das Entstehen von Diktaturen und die Belastung "
     "der Weimarer Republik durch Versailles. Er veränderte das Kräfteverhältnis (USA, Sowjetunion) und schuf Konfliktlagen, die in den Zweiten Weltkrieg mündeten.",
     ["mindestens drei Argumente", "Bezug zu Folgeentwicklungen"])
free("Vergleiche den Wiener Kongress 1814/15 und die Pariser Friedensordnung 1919 in zwei Punkten.",
     "Wien: Verlierer Frankreich wurde einbezogen, Gleichgewicht und Legitimität standen im Vordergrund, Nationalbewegungen wurden unterdrückt, relativ lange Friedensperiode. "
     "Paris: Verlierer ausgeschlossen, Selbstbestimmungsrecht und Völkerbund, aber Reparationen und Kriegsschuld als Belastung, instabile neue Staaten, nur kurzer Frieden.",
     ["zwei Vergleichspunkte", "Bezug auf Beteiligte und Prinzipien"])
# <<< imperkrieg
# >>> weimarq
topic("weimarq")
mc("Welche Staatsform entstand nach der Novemberrevolution 1918 in Deutschland?",
   ["eine parlamentarische Republik mit starkem Reichspräsidenten", "eine absolute Monarchie", "eine reine Räterepublik", "ein Einparteienstaat"], 0,
   "Die Nationalversammlung tagte 1919 in Weimar. Die Verfassung sah ein Parlament, einen Reichskanzler und einen direkt gewählten Reichspräsidenten vor.")
mc("Welche Parteien bildeten die „Weimarer Koalition“ der Jahre 1919/20?",
   ["SPD, Zentrum und DDP", "NSDAP, DNVP und KPD", "KPD, USPD und DVP", "DNVP, DVP und BVP"], 0,
   "Diese Parteien standen hinter der Republik. Bei der Reichstagswahl 1920 verlor die Koalition ihre Mehrheit und bekam sie nie wieder zurück.")
mc("Welche Rechte erhielten Frauen 1918/19?",
   ["das aktive und passive Wahlrecht", "das Recht auf Wehrdienst", "ein eigener Reichsfrauentag", "volle Gleichberechtigung im Familienrecht"], 0,
   "Bei der Wahl zur Nationalversammlung im Januar 1919 durften Frauen erstmals wählen und gewählt werden. Im Familien- und Arbeitsrecht blieben sie noch lange benachteiligt.")
mc("Welche Besonderheit des Reichstagswahlrechts wird häufig als Schwäche der Weimarer Republik genannt?",
   ["das reine Verhältniswahlrecht ohne Sperrklausel, das viele Splitterparteien begünstigte", "das Mehrheitswahlrecht", "ein Zensuswahlrecht", "das Verbot von Parteien"], 0,
   "Ohne Sperrklausel wie die heutige Fünf-Prozent-Hürde zogen auch kleine Gruppen ins Parlament ein. Die Regierungsbildung wurde schwierig.")
mc("Was erlaubte Artikel 48 der Weimarer Verfassung?",
   ["Der Reichspräsident durfte bei Gefährdung der öffentlichen Sicherheit Notverordnungen erlassen und Grundrechte vorübergehend außer Kraft setzen.", "Der Reichstag konnte den Präsidenten absetzen.", "Die Länder durften Kriege führen.", "Es durften keine Gesetze erlassen werden."], 0,
   "Artikel 48 diente zunächst Ausnahmefällen. Ab 1930 regierten Präsidialkabinette immer häufiger damit am Reichstag vorbei.")
mc("Welche Rechte hatte der Reichspräsident nach der Weimarer Verfassung noch?",
   ["Er ernannte den Kanzler und konnte den Reichstag auflösen.", "Er musste vom Reichstag gewählt werden.", "Er hatte keinerlei Rechte.", "Er durfte nur repräsentieren."], 0,
   "Die starke Stellung des Präsidenten wird als „Ersatzkaiser“ kritisiert. Sie wurde im Grundgesetz bewusst abgeschwächt.")
tf("Das Grundgesetz von 1949 hat aus den Erfahrungen der Weimarer Republik Lehren gezogen, zum Beispiel durch die Fünf-Prozent-Hürde und das konstruktive Misstrauensvotum.", True,
   "Richtig. Beides soll Instabilität verhindern. Der Bundespräsident hat deutlich weniger Macht als der Reichspräsident.")
mc("Was ist die „Dolchstoßlegende“?",
   ["die falsche Behauptung, das unbesiegte Heer sei 1918 durch Verrat der Heimat „von hinten erdolcht“ worden", "ein Bericht über ein Attentat auf Ebert", "ein Theaterstück", "ein Gesetz"], 0,
   "Hindenburg und Ludendorff verbreiteten sie, um von der militärischen Niederlage abzulenken. Sie vergiftete das Klima gegen die Republik.")
short("Welcher Sozialdemokrat wurde 1919 der erste Reichspräsident der Weimarer Republik? (Nachname)", ["Ebert", "Friedrich Ebert"],
      "Ebert führte die Republik durch die Krisenjahre und starb 1925. Er wurde von rechten Kreisen heftig verleumdet.", "Vorname: Friedrich.")
mc("Was besagte das Ebert-Groener-Bündnis vom November 1918?",
   ["Die Heeresleitung sicherte der neuen Regierung Unterstützung gegen Revolutionsbestrebungen zu, im Gegenzug blieb das Offizierskorps unangetastet.", "Das Heer löste sich auf.", "Die Räte übernahmen die Armee.", "Die Armee bekam einen Rätevorsitz."], 0,
   "Das Bündnis stabilisierte die Lage, ließ aber die alte Elite in Militär, Justiz und Verwaltung weitgehend unverändert.")
match("Ordne die Krisen der Jahre 1919 bis 1923 ihrem Kern zu.",
      [["Spartakusaufstand 1919", "linksradikaler Aufstandsversuch in Berlin"], ["Kapp-Putsch 1920", "rechter Putschversuch, durch Generalstreik gescheitert"],
       ["Ruhrbesetzung 1923", "französisch-belgische Besetzung wegen ausstehender Reparationen"], ["Hitlerputsch 1923", "gescheiterter Umsturzversuch in München"]],
      "In den Anfangsjahren wurde die Republik von links und rechts bedroht. Politische Morde (z. B. an Rathenau 1922) kamen hinzu.")
mc("Warum scheiterte der Kapp-Putsch 1920?",
   ["An einem Generalstreik der Arbeiter und der Weigerung der Beamten, den Putschisten zu folgen.", "Weil die Reichswehr ihn niederschlug.", "Weil die Alliierten eingriffen.", "Weil Hindenburg zurücktrat."], 0,
   "Die Reichswehrführung verweigerte der gewählten Regierung die Unterstützung (Haltung: „Truppe schießt nicht auf Truppe“). Die Republik wurde durch die Zivilbevölkerung gerettet.")
mc("Welche Ursachen hatte die Hyperinflation 1923?",
   ["Kriegsschulden, Reparationen, Gelddrucken und der Ruhrkampf", "ein Überschuss im Staatshaushalt", "Goldfunde", "eine Währungsreform 1922"], 0,
   "Die Reichsregierung finanzierte den „passiven Widerstand“ im Ruhrgebiet mit Gelddrucken. Der Wert der Mark sank dramatisch.")
mc("Wer verlor durch die Hyperinflation 1923 besonders viel?",
   ["Sparer und Menschen mit festen Einkommen", "Besitzer von Sachwerten und Grundstücken", "Großindustrielle mit Schulden", "Staat mit hohen Schulden"], 0,
   "Schuldner wurden entlastet, Sparer und Rentner verloren ihr Vermögen. Das Vertrauen in die Republik sank.")
year("In welchem Jahr wurde mit der Einführung der Rentenmark die Hyperinflation beendet? Gib nur die Jahreszahl ein.", 1923,
     "Im November 1923 wurde die Rentenmark eingeführt, ab 1924 folgte die Reichsmark. Die Mark wurde stabilisiert.")
mc("Was beinhaltete der Dawes-Plan von 1924?",
   ["eine Neuregelung der Reparationen und amerikanische Kredite für Deutschland", "die Streichung aller Reparationen", "den Eintritt Deutschlands in die NATO", "die Abschaffung der Reichsmark"], 0,
   "Der Plan stabilisierte die Wirtschaft und die Währung. Er machte Deutschland aber abhängig von kurzfristigen Auslandskrediten.")
match("Ordne die außenpolitischen Verträge der Weimarer Republik zu.",
      [["Rapallo 1922", "Beziehungen zur Sowjetunion"], ["Locarno 1925", "Anerkennung der Westgrenzen und Verzicht auf Gewalt"], ["Völkerbundeintritt 1926", "Aufnahme Deutschlands als ständiges Ratsmitglied"], ["Young-Plan 1929", "weitere Neuregelung der Reparationen"]],
      "Gustav Stresemann prägte die Außenpolitik der Jahre 1923–1929. Er erhielt 1926 mit Aristide Briand den Friedensnobelpreis.")
short("Welcher Außenminister gilt als Architekt der Verständigungspolitik der Weimarer Republik? (Nachname)", ["Stresemann", "Gustav Stresemann"],
      "Stresemann (DVP) verband die Anerkennung der Westgrenzen mit dem Ziel, die Versailler Ordnung friedlich zu revidieren.", "Vorname: Gustav.")
tf("Die Locarno-Verträge von 1925 garantierten auch die deutsche Ostgrenze zu Polen und Tschechien.", False,
   "Falsch. Deutschland erkannte nur die Westgrenzen an. Im Osten behielt es sich Revision vor, was die Beziehungen zu Polen belastete.")
mc("Wodurch wurde die Weimarer Kultur der 1920er-Jahre besonders geprägt?",
   ["Experimentierfreude in Kunst, Film, Literatur und Architektur", "ein striktes Verbot moderner Kunst", "ein Rückzug ins Private", "die Staatskunst der Monarchie"], 0,
   "Das Bauhaus, Filme wie „Metropolis“ (1927), Kurt Tucholsky und Erich Kästner stehen für Aufbruch. Konservative und Nationalsozialisten lehnten sie als „entartet“ ab.")
mc("Warum sprechen Historiker von der „Republik ohne Republikaner“?",
   ["Ein großer Teil von Eliten und Bevölkerung lehnte die Demokratie ab oder stand ihr gleichgültig gegenüber.", "Es gab keine Wahlen.", "Es gab keine Parteien.", "Die Republik hatte keinen Präsidenten."], 0,
   "Beamte, Richter, Militär und Teile des Bürgertums trauerten dem Kaiserreich nach. Auch KPD und NSDAP bekämpften die Republik.")
mc("Welches Ereignis löste im Herbst 1929 die Weltwirtschaftskrise aus?",
   ["der Zusammenbruch der New Yorker Börse am „Schwarzen Donnerstag“", "der Vertrag von Locarno", "die Gründung des Völkerbundes", "die Hyperinflation 1923"], 0,
   "Die USA zogen kurzfristige Kredite aus Deutschland ab. Banken und Betriebe gerieten in Not, die Arbeitslosigkeit stieg auf über sechs Millionen.")
year("In welchem Jahr kam es zum Börsenkrach an der Wall Street (Schwarzer Donnerstag)? Gib nur die Jahreszahl ein.", 1929,
     "Am 24. Oktober 1929 brachen die Kurse ein. Die Krise breitete sich weltweit aus.")
mc("Warum zerbrach die letzte parlamentarische Regierung unter Hermann Müller 1930?",
   ["Die Parteien der Großen Koalition stritten über die Finanzierung der Arbeitslosenversicherung.", "Es gab einen Militärputsch.", "Hindenburg starb.", "Es gab einen Volksentscheid."], 0,
   "Danach regierte Heinrich Brüning mit Notverordnungen („Präsidialkabinett“). Der Reichstag verlor an Bedeutung.")
mc("Welche Wirtschaftspolitik verfolgte Reichskanzler Brüning in der Krise?",
   ["strenge Sparpolitik (Deflationspolitik)", "ein großes Konjunkturprogramm auf Kredit", "eine Verstaatlichung der Banken", "Zollabbau"], 0,
   "Seine Sparpolitik verschärfte die Not der Bevölkerung und trieb viele Wähler zur NSDAP und KPD. Er erhielt den Spitznamen „Hungerkanzler“.")
match("Ordne die Wahlergebnisse der NSDAP den Reichstagswahlen zu.",
      [["1928", "2,6 %"], ["September 1930", "18,3 %"], ["Juli 1932", "37,3 %"], ["November 1932", "33,1 %"]],
      "Der Aufstieg war eng mit Wirtschaftskrise und Radikalisierung verbunden. Eine absolute Mehrheit hatte die NSDAP in freien Wahlen nie.")
tf("Hitler und die NSDAP erreichten bei freien Reichstagswahlen vor 1933 jemals eine absolute Mehrheit.", False,
   "Falsch. Das beste Ergebnis lag im Juli 1932 bei 37,3 Prozent. Auch im März 1933, bei schon eingeschränkter Wahlfreiheit, erreichte sie nur 43,9 Prozent.")
multi("Welche Gruppen wählten die NSDAP besonders häufig? (mehrere richtig)",
      ["Selbstständige und Angestellte im Mittelstand", "Landwirte, vor allem in protestantischen Gebieten", "Arbeitslose und Jungwähler", "Mitglieder des katholischen Zentrums fast geschlossen", "Mitglieder der KPD fast geschlossen"], [0, 1, 2],
      "Die NSDAP war eine „Volkspartei des Protests“ mit Schwerpunkt im protestantischen Mittelstand. Katholiken und Arbeiter in SPD und KPD blieben vergleichsweise stabil.")
mc("Welche Mittel nutzte die NSDAP im Wahlkampf der frühen 1930er-Jahre?",
   ["Massenveranstaltungen, Plakate, Propaganda und Feindbilder", "nur Zeitungsinterviews", "Verzicht auf Wahlkampf", "geheime Absprachen ohne Öffentlichkeit"], 0,
   "Sie versprachen Arbeit und Brot und nutzten Rundfunk, Flugzeuge und Aufmärsche. Gewalt der SA-Schlägertrupps gehörte dazu.")
mc("Was geschah mit dem „Preußenschlag“ am 20. Juli 1932?",
   ["Reichskanzler Papen setzte die geschäftsführende preußische Regierung ab und übernahm die Macht in Preußen.", "Preußen wurde aufgelöst.", "Hitler putschte in Berlin.", "Der Kaiser kehrte zurück."], 0,
   "Der Schlag schwächte die größte demokratische Bastion im Reich und erleichterte später die Machtübernahme der Nationalsozialisten.")
mc("Welche Rolle spielte die Gruppe um Hindenburg beim Weg zum 30. Januar 1933?",
   ["Konservative Berater um Papen drängten Hindenburg, Hitler zum Kanzler zu ernennen, in der Hoffnung, ihn kontrollieren zu können.", "Sie warnten einstimmig vor Hitler.", "Sie führten Neuwahlen durch.", "Sie schafften das Amt des Kanzlers ab."], 0,
   "Die „Zähmungskonzeption“ erwies sich als fatale Fehleinschätzung. Hitler wurde Kanzler eines Kabinetts mit nur drei Nationalsozialisten.")
year("In welchem Jahr wurde Hitler zum Reichskanzler ernannt? Gib nur die Jahreszahl ein.", 1933,
     "Die Ernennung durch Reichspräsident von Hindenburg erfolgte am 30. Januar 1933. Die Nationalsozialisten nannten dies „Machtergreifung“, tatsächlich war es eine Machtübertragung mit anschließender Machtsicherung.")
tf("Die Ernennung Hitlers zum Reichskanzler erfolgte durch einen Putsch.", False,
   "Falsch. Er wurde formal verfassungsgemäß vom Reichspräsidenten ernannt. Erst danach wurde die Demokratie Schritt für Schritt zerstört.")
multi("Welche Faktoren erklären das Scheitern der Weimarer Republik? (mehrere richtig)",
      ["Belastungen durch Versailles und Inflation", "Weltwirtschaftskrise und Massenarbeitslosigkeit", "Mangelnde Unterstützung durch Eliten und Teile der Bevölkerung", "Eine zu starke Stellung des Reichstags gegenüber dem Präsidenten", "Ein allgemeines Parteienverbot"], [0, 1, 2],
      "Das Scheitern hatte mehrere Ursachen: strukturelle (Verfassung, Wahlrecht), wirtschaftliche (Krise) und politisch-kulturelle (Antidemokraten). Eine „unvermeidliche“ Entwicklung gab es nicht.")
mc("Warum ist die Aussage „Weimar scheiterte zwangsläufig“ problematisch?",
   ["Sie übersieht Handlungsspielräume und Entscheidungen einzelner Akteure, die den Ausgang beeinflussten.", "Sie ist richtig, weil nichts anders möglich war.", "Sie berücksichtigt alle Quellen.", "Sie verbietet Vergleiche."], 0,
   "Historische Entwicklungen sind offen. Entscheidungen wie das Ende der Großen Koalition 1930 oder die Ernennung Hitlers waren nicht unausweichlich.")
cloze("Der Reichstag wurde nach dem ___wahlrecht gewählt. Die Reichsregierung musste das ___ des Parlaments haben, konnte aber auch vom Reichspräsidenten ernannt werden.",
      [["Verhältnis"], ["Vertrauen"]],
      "Der Reichskanzler brauchte das Vertrauen von Reichstag und Präsident. Dieses „doppelte Vertrauen“ erleichterte später Präsidialkabinette.", "Dem Reichstag wurde ein Wahlrecht nach Anteil der Stimmen zugrunde gelegt.")
order("Bringe die Phasen der Weimarer Republik in die richtige Reihenfolge.",
      ["Revolution und Gründung der Republik", "Krisenjahre mit Hyperinflation und Putschversuchen", "Stabilisierung („Goldene Zwanziger“)", "Weltwirtschaftskrise und Präsidialkabinette", "Ernennung Hitlers zum Kanzler"],
      "1918/19 – 1919–1923 – 1924–1929 – 1929–1933 – 30. Januar 1933.", "Die Stabilisierung folgte der Hyperinflation.")
mc("Welche Rolle spielte die Presse in der Weimarer Republik?",
   ["Sie war vielfältig und politisch gespalten, teils demokratiefeindlich.", "Es gab keine Presse.", "Nur der Staat gab Zeitungen heraus.", "Es herrschte eine staatliche Zensur wie im Kaiserreich."], 0,
   "Der Medienkonzern Hugenbergs machte Stimmung gegen die Republik. Zugleich gab es kritische demokratische Blätter wie die „Weltbühne“.")
mc("Welche Bedeutung hatte die Weimarer Verfassung für die spätere Demokratie in Deutschland?",
   ["Sie führte Grundrechte und Frauenwahlrecht ein und war Vorbild und Warnung zugleich für das Grundgesetz.", "Sie war völlig bedeutungslos.", "Sie wurde unverändert 1949 übernommen.", "Sie schaffte die Grundrechte ab."], 0,
   "Das Grundgesetz knüpfte an Weimars Errungenschaften an und korrigierte ihre Schwächen. Grundrechte sind dort unmittelbar geltendes Recht.")
tf("Die Weimarer Republik stand von Anfang an auch unter dem Druck von links, denn die KPD lehnte die parlamentarische Demokratie ab und strebte eine Räterepublik an.", True,
   "Richtig. Die Feindschaft zwischen SPD und KPD erschwerte später gemeinsames Handeln gegen die NSDAP.")
mc("Was zeigt die Reichspräsidentenwahl von 1925 über die politische Kultur?",
   ["Mit Hindenburg wurde ein Monarchist und Weltkriegsmarschall gewählt, was die Republik symbolisch belastete.", "Ein Nationalsozialist gewann.", "Frauen durften nicht wählen.", "Hindenburg trat nicht an."], 0,
   "Der Kandidat der Mitte, Wilhelm Marx, unterlag knapp, weil die KPD ihren eigenen Kandidaten nicht zurückzog. Hindenburg hielt sich später formal an die Verfassung.")
mc("Wie lässt sich der Begriff „Präsidialkabinett“ erklären?",
   ["Eine Regierung, die auf das Vertrauen des Reichspräsidenten statt auf eine Parlamentsmehrheit gestützt wurde.", "Eine Regierung nur aus Präsidenten der Länder.", "Eine Regierung ohne Kanzler.", "Eine Räteregierung."], 0,
   "Ab 1930 regierten Brüning, Papen und Schleicher so. Das verschob die Macht von Parlament und Parteien zum Präsidenten.")
year("In welchem Jahr wurde der Außenminister Walther Rathenau von Rechtsextremisten ermordet? Gib nur die Jahreszahl ein.", 1922,
     "Der Mord am 24. Juni 1922 war einer von vielen politischen Morden der frühen Republik. Er führte zum „Republikschutzgesetz“.")
short("Wie heißt die Partei von Adolf Hitler mit vollem Namen abgekürzt? (Abkürzung)", ["NSDAP"],
      "Nationalsozialistische Deutsche Arbeiterpartei. Hitler übernahm 1921 die Führung der kleinen Partei in München.", "Es sind fünf Buchstaben.")
cloze("Am 30. Januar ___ wurde Hitler zum Reichskanzler ernannt. Der Reichspräsident hieß damals Paul von ___.",
      [["1933"], ["Hindenburg"]],
      "Hindenburg war Weltkriegsgeneral und seit 1925 Reichspräsident. Er starb im August 1934.")
match("Ordne die Politiker ihrer Rolle in der Weimarer Republik zu.",
      [["Friedrich Ebert", "erster Reichspräsident"], ["Gustav Stresemann", "Außenminister der Verständigungspolitik"], ["Heinrich Brüning", "Kanzler der ersten Präsidialkabinette"], ["Kurt von Schleicher", "letzter Reichskanzler vor Hitler"]],
      "Die Namen stehen für verschiedene Phasen der Republik.")
mc("Welches Ereignis ist ein Beispiel dafür, dass es 1923 auch regionale Gegenspieler zur Republik gab?",
   ["Hitler-Ludendorff-Putsch in München", "Gründung der DDR", "Machtübernahme der Räte in Berlin", "Rücktritt Eberts"], 0,
   "Am 8./9. November 1923 versuchte Hitler, die bayerische Regierung zu stürzen. Der Putsch scheiterte vor der Feldherrnhalle. Hitler wurde zu fünf Jahren Haft verurteilt, kam aber nach einigen Monaten frei.")
free("Erörtere, welche Chancen die Weimarer Republik hatte, sich dauerhaft als Demokratie zu behaupten. Nenne mindestens je zwei stabilisierende und zwei destabilisierende Faktoren.",
     "Stabilisierend: Verfassung mit Grundrechten, Frauenwahlrecht, Sozialstaat, wirtschaftliche Erholung 1924–1929, Verständigungspolitik (Locarno, Völkerbund), Kultur. Destabilisierend: Versailles und Reparationen, "
     "Dolchstoßlegende, Hyperinflation, Wahlrecht ohne Sperrklausel, Artikel 48, antidemokratische Eliten, Weltwirtschaftskrise, Radikalisierung. Fazit: Das Scheitern war nicht zwangsläufig.",
     ["zwei stabilisierende Faktoren", "zwei destabilisierende Faktoren", "begründetes Urteil"])
free("Erkläre die Bedeutung des Artikels 48 der Weimarer Verfassung für den Untergang der Republik.",
     "Artikel 48 erlaubte Notverordnungen des Reichspräsidenten ohne Parlament und die Einschränkung von Grundrechten. Ab 1930 regierten Präsidialkabinette damit vorbei am Reichstag. "
     "Nach dem Reichstagsbrand 1933 diente die Notverordnung zur Aushöhlung der Grundrechte. So wurde das Instrument zum Wegbereiter der Diktatur.",
     ["Inhalt des Artikels", "Folgen für Parlament und Demokratie"])
# <<< weimarq
# >>> diktaturen
topic("diktaturen")
mc("Welche Merkmale unterscheiden eine Demokratie von einer Diktatur am deutlichsten?",
   ["freie Wahlen, Gewaltenteilung, Grundrechte und die Möglichkeit zur Opposition", "ein Staatsoberhaupt und eine Hauptstadt", "ein Heer und eine Flagge", "ein Wirtschaftsplan und ein Haushalt"], 0,
   "Diese Kriterien eignen sich für einen kriterienorientierten Vergleich. Ob Wahlen stattfinden, sagt allein nicht viel. Entscheidend ist, ob sie frei sind und Macht kontrolliert wird.")
mc("Wodurch endete 1917 die Herrschaft des Zaren in Russland?",
   ["durch die Februarrevolution, in der Streiks und Meutereien Nikolaus II. zur Abdankung zwangen", "durch eine Wahl", "durch einen Krieg mit Japan", "durch ein Attentat von Lenin"], 0,
   "Hunger, Kriegsmüdigkeit und Arbeiterstreiks führten zum Zusammenbruch. Es bildete sich eine Provisorische Regierung neben den Räten (Sowjets).")
mc("Was geschah in der Oktoberrevolution 1917?",
   ["Die Bolschewiki unter Lenin stürzten die Provisorische Regierung und übernahmen die Macht.", "Der Zar kehrte zurück.", "Eine Nationalversammlung wählte Stalin.", "Das Land trat der Entente bei."], 0,
   "Nach dem damals in Russland geltenden Kalender fand sie im Oktober statt (7. November nach dem heutigen). Die Bolschewiki lösten 1918 die gewählte Verfassunggebende Versammlung auf.")
mc("Welche Entscheidung traf Lenin 1921 mit der „Neuen Ökonomischen Politik“ (NEP)?",
   ["Er ließ in Landwirtschaft und Kleinhandel wieder private Marktwirtschaft zu.", "Er verstaatlichte alle Bauernhöfe.", "Er schaffte den Staat ab.", "Er führte die Demokratie ein."], 0,
   "Nach dem Bürgerkrieg war die Wirtschaft zerstört, und Bauern rebellierten. Die NEP war ein pragmatischer Rückzug. Stalin beendete sie ab 1928.")
year("In welchem Jahr wurde die Sowjetunion (UdSSR) gegründet? Gib nur die Jahreszahl ein.", 1922,
     "Ende Dezember 1922 schlossen sich Russland, die Ukraine, Weißrussland und Transkaukasien zusammen. Das Land wurde als Union sozialistischer Räterepubliken von der KPdSU beherrscht.")
mc("Wer setzte sich nach Lenins Tod 1924 im Machtkampf durch?",
   ["Josef Stalin", "Leo Trotzki", "Nikita Chruschtschow", "Michail Gorbatschow"], 0,
   "Stalin war Generalsekretär der Partei und baute seine Stellung über den Parteiapparat aus. Trotzki wurde ausgeschaltet, ins Exil gezwungen und 1940 in Mexiko ermordet.")
match("Ordne die Begriffe der stalinistischen Herrschaft zu.",
      [["Fünfjahrpläne", "zentrale Planwirtschaft mit Schwerpunkt Schwerindustrie"], ["Kollektivierung", "Zusammenschluss von Bauernhöfen zu Kolchosen"],
       ["Großer Terror", "Verhaftungs- und Erschießungswellen 1936–1938"], ["GULag", "Straf- und Arbeitslager"]],
      "Der Stalinismus verband Industrialisierung mit Gewalt gegen die Bevölkerung und die Partei selbst.")
mc("Welche Folge hatte die Zwangskollektivierung der Landwirtschaft in der Sowjetunion?",
   ["Hungersnöte mit Millionen Toten, besonders 1932/33 in der Ukraine und in Kasachstan", "Wohlstand auf dem Land", "mehr private Höfe", "eine Landreform zugunsten der Großbauern"], 0,
   "Die Gewalt gegen Bauern („Entkulakisierung“) und überhöhte Ablieferungsquoten verschärften den Hunger. In der Ukraine wird er als Holodomor erinnert.")
mc("Was waren die Moskauer Schauprozesse ab 1936?",
   ["Inszenierte Gerichtsverfahren gegen angebliche Verräter und Spione, oft ehemalige Weggefährten Lenins", "freie Verfahren", "Prozesse gegen Kriegsverbrecher", "Prozesse gegen Zaren"], 0,
   "Die Angeklagten wurden zu erfundenen Geständnissen gezwungen und verurteilt. Hunderttausende fielen dem Terror zum Opfer, auch in Armee, Partei und Intelligenz.")
mc("Wie wurde in der Sowjetunion die Herrschaft Stalins inszeniert?",
   ["durch einen umfassenden Personenkult mit Denkmälern, Bildern und Propaganda", "durch einen unauffälligen Führungsstil", "durch Verzicht auf Medien", "durch freie Pressearbeit"], 0,
   "Der Personenkult stilisierte Stalin zum unfehlbaren Führer. Kritik galt als Verrat.")
tf("In der Sowjetunion unter Stalin gab es freie, geheime Wahlen mit mehreren Parteien.", False,
   "Falsch. Es gab eine Einheitspartei, und die Kandidaten wurden von der Partei bestimmt. Die Verfassung von 1936 sicherte formal viele Rechte, die in der Praxis nicht galten.")
mc("Was bezeichnet der Begriff „Faschismus“ in seiner ursprünglichen Bedeutung?",
   ["die von Mussolini in Italien begründete Bewegung und Herrschaftsform", "die Herrschaft der Räte", "eine Wirtschaftsform", "ein religiöses Bekenntnis"], 0,
   "Das Wort geht auf die „fasces“ zurück, das Rutenbündel römischer Beamter als Symbol der Macht. Später wird es auch als Oberbegriff für ähnliche Bewegungen genutzt.")
mc("Welche Ursachen halfen Mussolinis Aufstieg in Italien?",
   ["Unzufriedenheit über den „verstümmelten Sieg“ nach 1918, Wirtschaftskrise, Angst vor Kommunismus und schwache Regierungen", "ein Sieg im Krieg", "große Wirtschaftsüberschüsse", "ein stabiles Parteiensystem"], 0,
   "Viele Italiener fühlten sich nach 1919 um die Kriegsbeute betrogen. Schwarzhemden-Milizen schüchterten Gegner ein.")
year("In welchem Jahr fand der „Marsch auf Rom“ statt? Gib nur die Jahreszahl ein.", 1922,
     "Im Oktober 1922 zogen Faschisten Richtung Rom. König Viktor Emanuel III. verzichtete auf den Einsatz der Armee und ernannte Mussolini zum Ministerpräsidenten.")
mc("Welche Rolle spielte der König beim Aufstieg Mussolinis?",
   ["Er ernannte Mussolini zum Regierungschef und ermöglichte so den legalen Weg zur Macht.", "Er verbot ihn.", "Er ließ ihn verhaften.", "Er trat sofort zurück."], 0,
   "Wie in Deutschland 1933 übertrugen konservative Eliten die Macht an eine Bewegung, die sie kontrollieren wollten. Mussolini baute ab 1925 ein diktatorisches Regime auf.")
match("Ordne die Begriffe dem faschistischen Italien zu.",
      [["Duce", "Titel Mussolinis (Führer)"], ["Schwarzhemden", "Parteimiliz des Faschismus"], ["Lateranverträge 1929", "Einigung mit dem Papst, Vatikanstaat"], ["Achse Rom–Berlin 1936", "Zusammenarbeit mit NS-Deutschland"]],
      "Der Faschismus Italiens war ein Vorbild und Partner des Nationalsozialismus.")
mc("Welcher Unterschied besteht oft zwischen italienischem Faschismus und dem Nationalsozialismus?",
   ["Im NS stand eine biologisch begründete Rassenideologie im Mittelpunkt, im italienischen Faschismus ursprünglich nicht.", "Der NS war demokratisch.", "Der Faschismus war eine Räterepublik.", "Beide kannten keine Partei."], 0,
   "Italien führte erst 1938 Rassengesetze ein. Das Regime trat mit Bezug auf die römische Antike als „zweites Imperium“ auf.")
tf("Das faschistische Italien eroberte 1935/36 Abessinien (Äthiopien) und verstieß damit gegen die Prinzipien des Völkerbundes.", True,
   "Richtig. Der Völkerbund verhängte nur schwache Sanktionen. Das zeigte seine Ohnmacht und näherte Italien dem Deutschen Reich an.")
mc("Wie lautet eine zentrale Aussage der Totalitarismustheorie?",
   ["Moderne Diktaturen erfassen alle Lebensbereiche und stützen sich auf Ideologie, Einheitspartei und Terror.", "Alle Diktaturen sind gleich.", "Diktaturen verzichten auf Propaganda.", "Totalitäre Systeme sind demokratisch."], 0,
   "Totalitär bedeutet den Anspruch auf „totale“ Kontrolle über Staat, Gesellschaft und Denken. Die Theorie wurde nach 1945 von Arendt, Friedrich und Brzezinski entwickelt.")
multi("Welche der folgenden Merkmale nennen Friedrich und Brzezinski (1956) für totalitäre Herrschaft? (mehrere richtig)",
      ["eine alles bestimmende Ideologie", "eine hierarchisch geführte Massenpartei", "ein Terrorsystem mit Geheimpolizei", "Gewaltenteilung und freie Presse", "Pluralismus von Parteien"], [0, 1, 2],
      "Hinzu kommen Medienmonopol, Waffenmonopol und zentral gelenkte Wirtschaft. Freie Presse und Gewaltenteilung widersprechen dem totalitären Anspruch.")
short("Wie heißt die politische Theoretikerin, die 1951 „Elemente und Ursprünge totaler Herrschaft“ veröffentlichte? (Nachname)", ["Arendt", "Hannah Arendt"],
      "Arendt analysierte Nationalsozialismus und Stalinismus. Sie sah im Terror und in der Ideologie den Kern totaler Herrschaft.", "Vorname: Hannah.")
mc("Welche Kritik wird an der Totalitarismustheorie häufig geäußert?",
   ["Sie könne Unterschiede in Ziel, Ideologie und Wirklichkeit der Regime verwischen.", "Sie sei zu detailliert.", "Sie behandle nur Demokratien.", "Sie leugne Diktaturen."], 0,
   "Kritiker verweisen darauf, dass Nationalsozialismus und Stalinismus auf unterschiedlichen Zielen beruhten: Rassenstaat gegenüber klassenloser Gesellschaft. Ein Vergleich bedeutet keine Gleichsetzung.")
tf("Ein Vergleich von Diktaturen bedeutet automatisch, sie gleichzusetzen.", False,
   "Falsch. Vergleichen heißt Gemeinsamkeiten und Unterschiede untersuchen. Gerade dadurch werden Besonderheiten sichtbar, etwa der rassistische Vernichtungswille des Nationalsozialismus.")
mc("Was kennzeichnet ein autoritäres Regime im Gegensatz zum totalitären?",
   ["Es beschränkt vor allem die politische Opposition, erfasst aber nicht alle Lebensbereiche und verfügt über keine alles bestimmende Ideologie.", "Es hat keine Armee.", "Es ist eine Demokratie.", "Es verbietet jede Religion."], 0,
   "Beispiele sind das Spanien Francos oder das Portugal Salazars. Die Grenzen zwischen beiden Typen sind fließend.")
mc("Welche Antwort gab die Demokratie in den USA auf die Weltwirtschaftskrise?",
   ["Präsident Roosevelt setzte ab 1933 mit dem „New Deal“ auf staatliche Programme, Arbeitsbeschaffung und Sozialgesetze.", "Verbot aller Banken", "Wahlverbot", "Abschaffung des Kongresses"], 0,
   "Der New Deal zeigte, dass eine Demokratie Krisen mit Reformen bewältigen kann. Er war aber nicht frei von Kritik und nicht sofort erfolgreich.")
tf("Die USA stiegen durch den Ersten Weltkrieg vom Schuldner zum größten Gläubiger der Welt auf.", True,
   "Richtig. Die Kriegskredite an die Alliierten machten New York zum Finanzzentrum. Das erklärt, warum die US-Krise 1929 weltweit wirkte.")
mc("Welche Merkmale des Aufstiegs der USA zur Weltmacht sind richtig genannt?",
   ["industrielle Stärke, Rohstoffreichtum und Finanzkraft", "Eroberung Europas", "Kolonien in ganz Asien", "ein Einparteiensystem"], 0,
   "Seit der Jahrhundertwende gehörten die USA zu den größten Volkswirtschaften. Der Erste Weltkrieg machte sie auch politisch zur Weltmacht, auch wenn sie sich 1920 zunächst isolierten.")
cloze("Diktaturen nutzen häufig Zensur und ___, um die Bevölkerung zu beeinflussen, und eine ___, um Gegner zu überwachen und zu verfolgen.",
      [["Propaganda"], ["Geheimpolizei", "Geheimdienst", "Staatssicherheit", "Gestapo", "NKWD"]],
      "Propaganda und Überwachung sichern die Macht auch dann, wenn viele Menschen innerlich nicht überzeugt sind.")
mc("Welche Rolle spielte der Terror in der Sowjetunion unter Stalin?",
   ["Er richtete sich gegen reale und vermeintliche Gegner und erzeugte allgemeine Angst, auch in der Partei.", "Er richtete sich nur gegen Ausländer.", "Er wurde nicht angewandt.", "Er war nur eine Idee."], 0,
   "Nach heutiger Forschung wurden im Großen Terror 1937/38 mehrere Hunderttausend Menschen erschossen und viele weitere in Lager gebracht.")
mc("Welche Rolle spielte die Komintern (Kommunistische Internationale)?",
   ["Sie koordinierte weltweit die kommunistischen Parteien unter sowjetischer Führung.", "Sie war ein Handelsbündnis.", "Sie war eine Armee.", "Sie war ein Parlament."], 0,
   "Die Komintern wurde 1919 gegründet und 1943 aufgelöst. Sie band die KPD eng an Moskau.")
mc("Welche Bedeutung hatte der Hitler-Stalin-Pakt von 1939?",
   ["Deutschland und die Sowjetunion schlossen einen Nichtangriffspakt und teilten Osteuropa geheim in Interessensphären auf.", "Er war ein Verteidigungsbündnis gegen Italien.", "Er legte Reparationen fest.", "Er gründete den Völkerbund."], 0,
   "Das Geheime Zusatzprotokoll ebnete den Weg für den Überfall auf Polen und die Besetzung der baltischen Staaten. 1941 überfiel Deutschland die Sowjetunion.")
year("In welchem Jahr wurde der Hitler-Stalin-Pakt geschlossen? Gib nur die Jahreszahl ein.", 1939,
     "Der Pakt wurde am 23. August 1939 unterzeichnet, eine Woche vor Kriegsbeginn.")
order("Bringe die Ereignisse in die richtige Reihenfolge.",
      ["Oktoberrevolution in Russland", "Gründung der Sowjetunion", "Marsch auf Rom", "Beginn der Fünfjahrpläne", "Hitler-Stalin-Pakt"],
      "1917 – 1922 – Oktober 1922 – 1928 – 1939. Die Diktaturen entstanden in einer Epoche politischer Umbrüche.", "Die Gründung der UdSSR und der Marsch auf Rom fallen in dasselbe Jahr.")
mc("Welcher Zusammenhang besteht zwischen dem Ersten Weltkrieg und dem Aufstieg der Diktaturen?",
   ["Krieg, Verarmung, Revolutionen und Verunsicherung schwächten die Demokratien und stärkten radikale Bewegungen.", "Der Krieg stärkte alle Demokratien.", "Er hatte keine Wirkung.", "Er verhinderte jede Revolution."], 0,
   "Nach 1918 entstanden in Europa viele junge Demokratien. Bis 1939 wandelten sich zahlreiche von ihnen in Diktaturen um.")
mc("Welche europäischen Länder waren 1938 noch Demokratien?",
   ["u. a. Frankreich, Großbritannien, die Tschechoslowakei und die Schweiz", "Deutschland und Italien", "Spanien und Portugal", "Die Sowjetunion"], 0,
   "Die Zahl der Demokratien in Europa sank von 1920 bis 1938 deutlich. Die Tschechoslowakei war bis 1938/39 eine stabile Demokratie.")
mc("Was ist ein Merkmal von Herrschaftsinszenierung in Diktaturen?",
   ["Massenaufmärsche, Uniformen, Symbole und Rituale zur Bindung der Bevölkerung", "geheime Beratungen ohne Öffentlichkeit", "Verzicht auf Symbole", "Verbot von Fahnen"], 0,
   "Inszenierung erzeugt Zustimmung und Gemeinschaftsgefühl. Sie zeigt zugleich Macht und schüchtert ab.")
mc("Welche Quelle eignet sich besonders, um Herrschaftsinszenierung zu untersuchen?",
   ["Plakate, Filmaufnahmen und Fotografien von Aufmärschen und Feiern", "Rechnungen eines Händlers", "Steuerlisten", "Speisekarten"], 0,
   "Bei Propagandaquellen muss man fragen: Wer hat sie hergestellt, mit welcher Absicht und für welches Publikum?")
tf("Aufnahmen aus Propagandafilmen der Diktaturen zeigen die Gesellschaft so, wie sie tatsächlich war.", False,
   "Falsch. Propagandafilme sind bewusst inszeniert. Sie sagen mehr über das Selbstbild und die Absichten des Regimes als über den Alltag.")
short("Wie nannte man in der Sowjetunion die landwirtschaftlichen Großbetriebe, in denen die Bauern nach der Zwangskollektivierung arbeiten mussten?", ["Kolchose", "Kolchosen", "Kolchos"],
      "Die Kolchosen waren genossenschaftlich organisiert, standen aber unter staatlicher Kontrolle. Daneben gab es staatseigene Sowchosen.", "Das Wort kommt aus dem Russischen und bedeutet „kollektive Wirtschaft“.")
short("Wie wurde der Hunger in der Ukraine 1932/33 genannt, der heute international oft als Verbrechen erinnert wird? (ein Wort)", ["Holodomor"],
      "Das ukrainische Wort bedeutet „Tötung durch Hunger“. Der Bundestag erkannte ihn 2022 als Völkermord an.", "Es setzt sich aus „Hunger“ und „Tod“ zusammen.")
cloze("Die Bolschewiki unter ___ übernahmen 1917 die Macht in Russland. Nach dessen Tod setzte sich ___ durch.",
      [["Lenin", "Wladimir Iljitsch Lenin"], ["Stalin", "Josef Stalin", "Josef Wissarionowitsch Stalin"]],
      "Der Name „Stalin“ („der Stählerne“) ist ein Kampfname des Georgiers Dschugaschwili.")
cloze("Der Titel Mussolinis lautete ___ (italienisch für „Führer“), und seine Anhänger trugen ___ Hemden.",
      [["Duce"], ["schwarze", "schwarz", "die schwarzen"]],
      "Auch hier wurde eine Uniform als Symbol der Gemeinschaft genutzt. Die Parallele zu den SA-Braunhemden ist bewusst.")
match("Ordne die Merkmale totalitärer Herrschaft zu.",
      [["Einparteiensystem", "nur eine Partei hat die Macht"], ["Zensur", "staatliche Kontrolle von Presse und Medien"], ["Geheimpolizei", "Überwachung und Verfolgung von Gegnern"], ["Personenkult", "Verehrung des Führers"]],
      "Die Merkmale stützen sich gegenseitig und sichern die Macht.")
mc("Welche Folge hatte die Industrialisierungspolitik Stalins in den 1930er-Jahren?",
   ["Die Schwerindustrie wuchs stark, aber die Bevölkerung litt unter Mangel und Zwang.", "Die Konsumgüter wurden reichlich.", "Es gab keine Industrie.", "Es herrschte Marktwirtschaft."], 0,
   "Der rasche Aufbau von Fabriken und Städten ging mit Zwangsarbeit, niedrigen Löhnen und Hungersnöten einher.")
mc("Warum ist die Bezeichnung „Zivilisationsbruch“ im Zusammenhang mit Diktaturen und Krieg von Bedeutung?",
   ["Sie drückt aus, dass der Massenmord grundlegende Werte menschlichen Zusammenlebens verletzte.", "Sie bedeutet Wirtschaftswachstum.", "Sie beschreibt eine Erfindung.", "Sie ist ein Verwaltungsbegriff."], 0,
   "Der Historiker Dan Diner prägte den Begriff mit Blick auf den Holocaust. Er betont den radikalen Bruch mit den Normen der Zivilisation.")
tf("Alle europäischen Staaten, die nach 1918 Demokratien wurden, blieben bis 1939 demokratisch.", False,
   "Falsch. Italien, Spanien, Portugal, Polen, Ungarn und andere wurden zu autoritären oder faschistischen Regimen. Nur wenige Demokratien blieben stabil.")
mc("Was spricht dafür, den Faschismus als europäisches Phänomen zu betrachten?",
   ["Ähnliche Bewegungen traten in vielen Ländern auf, etwa in Italien, Deutschland, Spanien und Rumänien.", "Er trat nur in Italien auf.", "Er war ein amerikanisches Phänomen.", "Er entstand erst nach 1945."], 0,
   "Die Zwischenkriegszeit kannte viele autoritäre und faschistische Bewegungen. Die Ursachen lagen in Krisen, Nationalismus und Antikommunismus.")
free("Vergleiche das stalinistische Regime in der Sowjetunion und das faschistische Regime in Italien in drei Punkten (Gemeinsamkeiten und Unterschiede).",
     "Gemeinsamkeiten: Einparteiherrschaft, Führerkult, Propaganda, Terror und Überwachung, Ausschaltung der Opposition. Unterschiede: Ideologie (klassenlose Gesellschaft versus Nation und Staatskult), "
     "Wirtschaft (staatliche Planwirtschaft versus Zusammenarbeit mit Privatwirtschaft), Ausmaß des Terrors (in der UdSSR viel höher), Rolle von Kirche und Monarchie in Italien.",
     ["mindestens drei Punkte", "Gemeinsamkeiten und Unterschiede"])
free("Beurteile, ob die Totalitarismustheorie für den Vergleich von Nationalsozialismus und Stalinismus nützlich ist. Nenne mindestens ein Argument dafür und eines dagegen.",
     "Dafür: Sie macht gemeinsame Herrschaftstechniken sichtbar (Einheitspartei, Terror, Ideologie, Propaganda, Überwachung). Dagegen: Sie kann Unterschiede in Zielen und Ausmaß verwischen, "
     "z. B. den rassistischen Vernichtungsplan des NS; sie war im Kalten Krieg auch politisch benutzt. Fazit: nützlich als Vergleichsrahmen, nicht als Gleichsetzung.",
     ["Argument dafür", "Argument dagegen", "begründetes Fazit"])
# <<< diktaturen
# >>> nsq
topic("nsq")
order("Bringe die Schritte der nationalsozialistischen Machtsicherung 1933/34 in die richtige Reihenfolge.",
      ["Reichstagsbrand", "Reichstagsbrandverordnung", "Ermächtigungsgesetz", "Verbot aller anderen Parteien", "Röhm-Putsch", "Tod Hindenburgs und Vereinigung von Kanzler- und Präsidentenamt"],
      "27. Februar – 28. Februar – 23./24. März – Juli 1933 – 30. Juni 1934 – 2. August 1934. Innerhalb von 18 Monaten war die Demokratie beseitigt.", "Der Tod Hindenburgs steht am Ende.")
mc("Was bewirkte die Reichstagsbrandverordnung vom 28. Februar 1933?",
   ["Sie setzte wichtige Grundrechte außer Kraft und ermöglichte Verhaftungen politischer Gegner.", "Sie verbot die NSDAP.", "Sie stärkte den Reichstag.", "Sie schuf neue Grundrechte."], 0,
   "Als Vorwand diente der Brand des Reichstagsgebäudes. Tausende Kommunisten und Sozialdemokraten wurden in den folgenden Wochen verhaftet.")
mc("Was bedeutete das Ermächtigungsgesetz vom März 1933?",
   ["Die Regierung durfte Gesetze ohne Zustimmung von Reichstag und Reichspräsident erlassen.", "Der Reichstag erhielt mehr Rechte.", "Das Gesetz schuf die Weimarer Verfassung.", "Es verbot die Gestapo."], 0,
   "Nur die SPD stimmte dagegen (94 Abgeordnete), die KPD-Abgeordneten waren verhaftet oder geflohen. Damit war die Gewaltenteilung aufgehoben.")
mc("Was versteht man unter „Gleichschaltung“?",
   ["Die Angleichung von Ländern, Parteien, Verbänden, Medien und Kultur an die NS-Ziele und -Strukturen.", "Eine Währungsreform", "Die Einführung der Einheitsschule für alle Länder in Europa", "Die Abschaffung des Heeres"], 0,
   "Länderparlamente wurden aufgelöst, Gewerkschaften im Mai 1933 zerschlagen, Vereine gleichgeschaltet. Es entstand ein zentralistischer Führerstaat.")
tf("Beim Röhm-Putsch 1934 ließ Hitler SA-Führer und andere Gegner ohne Gerichtsverfahren ermorden und ließ sich dies nachträglich als „Staatsnotwehr“ legalisieren.", True,
   "Richtig. Der Mord an Röhm und weiteren Gegnern (z. B. Schleicher) zeigt den Terrorcharakter des Regimes. Die Reichswehr, die davon profitierte, schwor bald Hitler persönlich den Eid.")
match("Ordne die Instrumente der NS-Herrschaft zu.",
      [["Gestapo", "Geheime Staatspolizei"], ["SS", "Elitetruppe, die Terror und KZ-System trug"], ["Hitlerjugend", "Staatsjugend zur ideologischen Erziehung"], ["Reichspropagandaministerium", "Lenkung von Presse, Film und Rundfunk"]],
      "Staat und Partei überschnitten sich. Die Herrschaft stützte sich auf Zustimmung, Anpassung und Zwang.")
mc("Welche Aufgabe hatte das Propagandaministerium unter Joseph Goebbels?",
   ["Lenkung und Kontrolle von Presse, Rundfunk, Film und Kultur", "Organisation der Wehrmacht", "Leitung der Reichsbahn", "Verwaltung der Gerichte"], 0,
   "Der „Volksempfänger“ brachte Propaganda in die Haushalte. Bücherverbrennungen am 10. Mai 1933 zeigten die Zerstörung freier Kultur.")
mc("Welche Mittel sicherten dem Regime breite Zustimmung?",
   ["Erfolge wie sinkende Arbeitslosigkeit, Propaganda, Gemeinschaftsversprechen und Inszenierung", "freie Wahlen", "Pressefreiheit", "Gewaltenteilung"], 0,
   "Viele Menschen schauten weg oder profitierten. Wirtschaftliche Erholung beruhte stark auf Aufrüstung und Staatsverschuldung. Gleichzeitig wurde Kritik unterdrückt.")
multi("Welche Merkmale kennzeichnen die NS-Wirtschaftspolitik? (mehrere richtig)",
      ["Arbeitsbeschaffung und Aufrüstung", "Streben nach Autarkie und der Vierjahresplan von 1936", "Zwang und Lenkung statt freier Wirtschaft", "eine Marktwirtschaft ohne staatliche Eingriffe", "Verzicht auf Rüstung"], [0, 1, 2],
      "Die Wirtschaft diente dem Ziel der Kriegsvorbereitung. Die Arbeitslosigkeit sank auch, weil Frauen verdrängt, Juden entlassen und Männer zu Wehrdienst und Arbeitsdienst verpflichtet wurden.")
mc("Worin bestand die NS-„Rassenideologie“?",
   ["in der Behauptung, Menschen seien nach angeblichen „Rassen“ ungleichwertig, und im Antisemitismus als Kern", "in einer wissenschaftlich bewiesenen Lehre", "in der Gleichheit aller Menschen", "in der Religionsfreiheit"], 0,
   "Die Rassenlehre war pseudowissenschaftlich und diente der Rechtfertigung von Ausgrenzung und Massenmord. Sie bildete den Kern des NS-Weltbildes.")
year("In welchem Jahr wurden die Nürnberger Gesetze verkündet? Gib nur die Jahreszahl ein.", 1935,
     "Das „Reichsbürgergesetz“ und das „Blutschutzgesetz“ vom September 1935 nahmen den Juden die Bürgerrechte und verboten Ehen und Beziehungen mit „Deutschblütigen“.")
mc("Welche Folgen hatten die Nürnberger Gesetze?",
   ["Jüdinnen und Juden wurden zu Bürgern zweiter Klasse erklärt und rechtlich ausgegrenzt.", "Sie erhielten mehr Rechte.", "Sie wurden Beamte.", "Sie durften wählen."], 0,
   "Das Gesetz definierte nach „Abstammung“ der Großeltern, wer als Jude galt. Das bürokratische Verfahren erfasste auch Menschen, die sich nicht als jüdisch verstanden.")
match("Ordne die Etappen der Verfolgung der Juden zu.",
      [["April 1933", "Boykott jüdischer Geschäfte und „Berufsbeamtengesetz“"], ["1935", "Nürnberger Gesetze"], ["November 1938", "Novemberpogrom"], ["Januar 1942", "Wannseekonferenz"]],
      "Die Verfolgung steigerte sich von Ausgrenzung über Enteignung und Vertreibung bis zur systematischen Ermordung.")
mc("Was geschah in der Nacht vom 9. auf den 10. November 1938?",
   ["Das staatlich organisierte Novemberpogrom: Synagogen brannten, Geschäfte wurden zerstört, tausende Juden verhaftet.", "Der Reichstag brannte.", "Hitler wurde Kanzler.", "Der Zweite Weltkrieg begann."], 0,
   "Der Anlass war das Attentat des Herschel Grynszpan auf einen deutschen Diplomaten in Paris. Mehr als 90 Menschen wurden getötet, etwa 30 000 Männer in KZ verschleppt.")
mc("Was war das Ergebnis der Wannseekonferenz im Januar 1942?",
   ["Staatssekretäre und SS-Führer koordinierten die organisatorische Umsetzung der „Endlösung“ im besetzten Europa.", "Der Beginn des Krieges.", "Ein Friedensplan.", "Das Ende der Verfolgung."], 0,
   "Die Mordpolitik hatte schon begonnen (Einsatzgruppen seit Juni 1941). Die Konferenz sollte die Verwaltung einbeziehen und die Deportationen aus ganz Europa organisieren.")
mc("Welche Opfergruppen verfolgte das NS-Regime außer Juden ebenfalls?",
   ["Sinti und Roma, politische Gegner, Menschen mit Behinderung, Homosexuelle, Zeugen Jehovas und weitere", "nur Soldaten", "nur Beamte", "nur Ausländer"], 0,
   "Der Mord an Menschen mit Behinderung (Aktion T4, ab 1939) und der Völkermord an Sinti und Roma (Porajmos) gehören dazu. Sie standen nach 1945 lange im Schatten der Erinnerung.")
short("Wie lautet der Name des größten nationalsozialistischen Vernichtungs- und Konzentrationslagers im besetzten Polen?", ["Auschwitz", "Auschwitz-Birkenau"],
      "In Auschwitz-Birkenau wurden mehr als eine Million Menschen ermordet, mehrheitlich Juden. Das Lager wurde am 27. Januar 1945 von der Roten Armee befreit.", "Der Gedenktag an die Opfer des Nationalsozialismus ist der 27. Januar.")
tf("Die Vernichtungslager wie Treblinka, Sobibor und Belzec wurden gezielt zur Ermordung von Menschen errichtet.", True,
   "Richtig. Anders als KZ, in denen auch Zwangsarbeit stattfand, dienten sie vor allem dem Massenmord, etwa in Gaskammern. Auschwitz und Majdanek verbanden beide Funktionen.")
mc("Welche Zahl wird in der Forschung für die ermordeten Jüdinnen und Juden Europas genannt?",
   ["etwa sechs Millionen", "etwa sechzig Tausend", "etwa zehn Tausend", "etwa sechshundert"], 0,
   "Sie entstammen allen von Deutschland besetzten und verbündeten Ländern. Die Zahlen beruhen auf Dokumenten und Schätzungen.")
mc("Was versteht man unter der „europäischen Dimension“ des Holocaust?",
   ["Die Opfer stammten aus ganz Europa, und Täter, Helfer und Zuschauer gab es in vielen Ländern.", "Er fand nur in Deutschland statt.", "Er betraf nur Polen.", "Er war ein Krieg zwischen Staaten."], 0,
   "Die Deportationen reichten von Norwegen bis Griechenland. Nicht nur Deutsche, auch lokale Helfer und Kollaborateure waren beteiligt.")
mc("Was beschreibt der Historiker Christopher Browning in dem Buch „Ganz normale Männer“?",
   ["wie ein Reserve-Polizeibataillon aus gewöhnlichen Männern Massenmorde an Juden verübte", "die Geschichte eines Widerstandskreises", "die Verfolgung der Hexen", "den Aufbau der Bundeswehr"], 0,
   "Das Buch zeigt, dass Täter nicht nur Fanatiker waren. Es lenkt den Blick auf Gruppendruck, Gehorsam und Rechtfertigung.")
mc("Welche Handlungsmöglichkeiten hatten Menschen im NS-Staat?",
   ["Täterschaft, Mitläufertum, Anpassung, Nichtstun, Hilfe und Widerstand", "nur Widerstand", "nur Begeisterung", "keine Möglichkeiten"], 0,
   "Der Lehrplan fordert, Verhalten zwischen Täterschaft, Anpassung und Widerstand zu differenzieren. Auch das Handeln Einzelner in der Nachbarschaft zählt.")
match("Ordne die Widerstandsgruppen oder Einzelpersonen zu.",
      [["Georg Elser", "Attentat im Münchner Bürgerbräukeller 1939"], ["Weiße Rose", "Flugblätter von Münchner Studierenden 1942/43"],
       ["Claus Schenk Graf von Stauffenberg", "Attentat am 20. Juli 1944"], ["Dietrich Bonhoeffer", "Pfarrer der Bekennenden Kirche"]],
      "Widerstand gab es in vielen Formen: von Verweigerung bis Attentat. Er blieb eine Minderheit und hatte Grenzen.")
mc("Welche Motive hatten die Verschwörer des 20. Juli 1944?",
   ["u. a. moralische, religiöse und militärische Beweggründe sowie die Einsicht, dass der Krieg verloren war", "ausschließlich der Wunsch nach Reichtum", "ein Befehl Hitlers", "die Rückkehr der Monarchie"], 0,
   "Zum Kreis gehörten Offiziere, Beamte und Politiker. Ihre Motive waren nicht einheitlich. Viele waren anfangs Anhänger des Regimes gewesen.")
mc("Welcher Unterschied besteht zwischen Opposition, Verweigerung und Widerstand?",
   ["Widerstand zielte auf den Sturz oder die Schwächung des Regimes, Verweigerung auf das Nein im Alltag.", "Es gibt keinen Unterschied.", "Opposition ist verboten.", "Widerstand ist Gehorsam."], 0,
   "Auch kleine Akte wie Hilfe für Verfolgte oder verbotene Gespräche waren gefährlich. Jede Form hatte eigene Risiken und Grenzen.")
tf("Der Widerstand gegen den Nationalsozialismus wurde von einer breiten Mehrheit der Bevölkerung getragen.", False,
   "Falsch. Widerstand war eine Minderheit, und Gruppen wie Kommunisten, Kirchenvertreter, Offiziere und Studierende hatten unterschiedliche Ziele. Anpassung und Zustimmung waren verbreiteter.")
mc("Wer wurde in Israel als „Gerechter unter den Völkern“ geehrt?",
   ["Nichtjuden, die unter Lebensgefahr verfolgten Juden halfen", "NS-Täter", "Politiker der Weimarer Zeit", "Soldaten der Wehrmacht"], 0,
   "Die Ehrung geht von der Gedenkstätte Yad Vashem aus. Zu den Geehrten zählen auch Deutsche wie Oskar Schindler oder Otto Weidt.")
mc("Welche Bedeutung hat die Gedenkstätte Buchenwald bei Weimar?",
   ["Sie erinnert an das KZ Buchenwald (1937–1945) und das sowjetische Speziallager 1945–1950.", "Sie erinnert an Goethe allein.", "Sie ist ein Museum für Technik.", "Sie erinnert an das Kaiserreich."], 0,
   "In Buchenwald wurden etwa 56 000 Menschen ermordet. Die Gedenkstätte befindet sich auf dem Ettersberg in Thüringen.", "Der Ort liegt in der Nähe von Weimar.")
year("In welchem Jahr begann der Zweite Weltkrieg mit dem deutschen Überfall auf Polen? Gib nur die Jahreszahl ein.", 1939,
     "Am 1. September 1939 begann der Krieg. Er wurde im Osten als rassenideologischer Vernichtungskrieg geführt.")
tf("Die Nürnberger Prozesse ab November 1945 verhandelten gegen führende NS-Verantwortliche vor einem internationalen Militärtribunal.", True,
   "Richtig. Sie begründeten Grundsätze des Völkerstrafrechts, etwa die Strafbarkeit von Verbrechen gegen die Menschlichkeit. Der Hauptprozess endete im Oktober 1946.")
mc("Wie ging die Bundesrepublik in den 1950er- und 60er-Jahren mit der NS-Vergangenheit um?",
   ["Anfangs wurde viel verdrängt, später brachten Prozesse wie der Frankfurter Auschwitz-Prozess die Verbrechen ins Bewusstsein.", "Es gab sofort eine umfassende Aufarbeitung.", "Alle Täter wurden verurteilt.", "Die Vergangenheit war immer öffentlich."], 0,
   "Der Auschwitz-Prozess in Frankfurt (1963–1965) wurde von Generalstaatsanwalt Fritz Bauer initiiert. Die Generation der 68er stellte verstärkt Fragen an die Eltern.")
mc("Welche Aussage hielt Bundespräsident Richard von Weizsäcker 1985 in seiner Rede zum 8. Mai fest?",
   ["Der 8. Mai 1945 sei ein Tag der Befreiung vom Nationalsozialismus gewesen.", "Es sei ein Tag der Niederlage allein.", "Es sei kein historisches Datum.", "Man solle die Vergangenheit vergessen."], 0,
   "Die Rede wurde international beachtet. Sie betonte, dass die Befreiung auch Teil der deutschen Geschichte ist und forderte Erinnerung.")
mc("Was erinnert das „Denkmal für die ermordeten Juden Europas“ in Berlin?",
   ["an die jüdischen Opfer des Holocaust, eröffnet 2005", "an Preußens Könige", "an den Mauerbau", "an die Weimarer Verfassung"], 0,
   "Das Stelenfeld liegt nahe dem Brandenburger Tor. Es steht beispielhaft für die Debatten um Form und Ort von Erinnerung.")
match("Ordne die Formen der Erinnerung ihrem Zweck zu.",
      [["Stolpersteine", "Gedenken an einzelne Opfer vor ihrem letzten frei gewählten Wohnort"], ["27. Januar", "Gedenktag an die Opfer des Nationalsozialismus"],
       ["Zeitzeugengespräch", "persönliche Erfahrung weitergeben"], ["Gedenkstättenbesuch", "Lernen am historischen Ort"]],
      "Erinnerungskultur ist veränderbar und wird immer neu ausgehandelt. Die Zahl der Zeitzeugen nimmt ab.")
tf("Stolpersteine sind in das Pflaster eingelassene Gedenktafeln und werden vom Künstler Gunter Demnig verlegt.", True,
   "Richtig. Der Stein trägt Name, Geburtsjahr und Schicksal eines Opfers. Das Projekt gilt als das größte dezentrale Denkmal der Welt.")
mc("Was beschreibt der Begriff „Erinnerungskultur“?",
   ["die Art und Weise, wie eine Gesellschaft öffentlich an Vergangenheit erinnert", "die Erinnerung eines Einzelnen", "eine Prüfungsform", "ein Schulfach"], 0,
   "Zu ihr gehören Denkmäler, Gedenktage, Museen, Filme und Debatten. Sie verändert sich über die Zeit.")
mc("Warum bleibt die Auseinandersetzung mit dem Nationalsozialismus auch für heutige Generationen bedeutsam?",
   ["Aus ihr ergibt sich eine Verantwortung für die Gegenwart: Menschenwürde, Demokratie und Rechtsstaat zu schützen.", "Weil heutige Menschen schuldig sind.", "Weil Geschichte nie vergeht.", "Weil sie nur für Spezialisten wichtig ist."], 0,
   "Schuld ist individuell, Verantwortung betrifft das Erinnern und Handeln heute. Daraus ergibt sich das „Nie wieder“.")
mc("Wie sollte man mit aktuellen Formen von Antisemitismus und Rechtsextremismus umgehen?",
   ["Sie erkennen, benennen und mit demokratischen und rechtsstaatlichen Mitteln entgegentreten.", "Sie ignorieren.", "Sie verharmlosen.", "Sie als Meinungsfreiheit uneingeschränkt gelten lassen."], 0,
   "Das Grundgesetz schützt die Menschenwürde und sieht Grenzen der Meinungsfreiheit vor, etwa bei Volksverhetzung und Leugnung des Holocaust.")
tf("Die Leugnung des Holocaust ist in Deutschland eine Straftat (Volksverhetzung).", True,
   "Richtig. § 130 des Strafgesetzbuches stellt die Billigung, Leugnung und Verharmlosung des Völkermords unter bestimmten Voraussetzungen unter Strafe.")
cloze("Der Völkermord an den europäischen Juden wird auch ___ genannt. Das hebräische Wort ___ bedeutet „Katastrophe“.",
      [["Holocaust", "Shoah", "Schoa"], ["Shoah", "Schoah", "Schoa", "Shoa"]],
      "Beide Begriffe bezeichnen denselben Völkermord. „Shoah“ wird von vielen Jüdinnen und Juden bevorzugt.")
cloze("Im ___ 1942 trafen sich auf der ___konferenz in Berlin Vertreter der SS und der Ministerien.",
      [["Januar"], ["Wannsee"]],
      "Die Konferenz fand in einer Villa am Großen Wannsee statt. Dort ist heute eine Gedenk- und Bildungsstätte.")
year("In welchem Jahr wurde das „Gesetz zur Wiederherstellung des Berufsbeamtentums“ erlassen, das jüdische und politisch unliebsame Beamte entließ? Gib nur die Jahreszahl ein.", 1933,
     "Das Gesetz vom 7. April 1933 nutzte den „Arierparagrafen“ zur Entlassung jüdischer und regimekritischer Beamter. Es war ein früher Schritt der Ausgrenzung.")
short("Wie heißen die Geschwister, die als Mitglieder der Weißen Rose 1943 in München hingerichtet wurden? (Nachname)", ["Scholl", "Geschwister Scholl", "Hans und Sophie Scholl"],
      "Hans und Sophie Scholl wurden nach der Verteilung von Flugblättern in der Münchner Universität verhaftet und am 22. Februar 1943 hingerichtet.", "Vornamen: Hans und Sophie.")
short("Wie nannte man die Truppen der SS, die ab Juni 1941 hinter der Ostfront Massenerschießungen vor allem an Juden verübten? (zwei Wörter)", ["Einsatzgruppen", "SS-Einsatzgruppen"],
      "Allein bis Ende 1941 töteten sie hunderttausende Menschen. In Orten wie Babyn Jar bei Kiew wurden an zwei Tagen mehr als 33 000 Juden erschossen.", "Sie waren nach dem Auftrag benannt, in einem „Einsatz“ zu handeln.")
tf("Die Verfolgung der Juden im Deutschen Reich begann erst mit dem Kriegsausbruch 1939.", False,
   "Falsch. Schon ab 1933 gab es Boykotte, Berufsverbote, Entrechtung und Gewalt. Der Krieg ermöglichte aber den Übergang zur systematischen Ermordung.")
cloze("Im ___ 1933 brannte der Reichstag, und im ___ 1933 verabschiedete der Reichstag das Ermächtigungsgesetz.",
      [["Februar"], ["März"]],
      "Beide Ereignisse liegen nur wenige Wochen auseinander. Die Reichstagsbrandverordnung und das Gesetz beseitigten Grundrechte und Gewaltenteilung.")
mc("Welcher Zusammenhang besteht zwischen Rassenideologie und Lebensraumpolitik?",
   ["Sie verband die Abwertung anderer Völker mit dem Ziel, im Osten Gebiete zu erobern und zu besiedeln.", "Sie verfolgte Frieden mit dem Osten.", "Sie war eine Handelspolitik.", "Sie hatte keine Verbindung."], 0,
   "Hitler wollte im Osten „Lebensraum“ erobern. Das führte zum rassenideologischen Vernichtungskrieg gegen Polen und die Sowjetunion.")
free("Vergleiche zwei Formen des Widerstands gegen den Nationalsozialismus (z. B. Weiße Rose und 20. Juli 1944) nach Motiven, Mitteln und Grenzen.",
     "Weiße Rose: Studierende, moralische und christliche Motive, Flugblätter, geringe Reichweite, Gruppe schnell verhaftet und hingerichtet. 20. Juli: Offiziere und Beamte, Sturz des Regimes, "
     "Attentat und Umsturzpläne, scheiterte an Zufall und fehlender Unterstützung. Gemeinsam: Mut, Minderheit, hohes Risiko; Unterschiede in Zielgruppe und Mitteln.",
     ["zwei Beispiele genannt", "Motive", "Mittel und Grenzen"])
free("Erörtere, warum der Holocaust als „Zivilisationsbruch“ bezeichnet wird. Gehe auf zwei Merkmale ein.",
     "Merkmale: staatlich organisierter, industriell und bürokratisch geplanter Massenmord aus ideologischen Gründen; beteiligt waren Verwaltung, Wirtschaft, Militär und Teile der Gesellschaft; "
     "Opfer nicht wegen Handlungen, sondern wegen ihrer Zuordnung zu einer Gruppe; europäische Dimension. Der Begriff drückt den Bruch mit moralischen Grundnormen aus.",
     ["zwei Merkmale", "Begründung des Begriffs"])
# <<< nsq
# >>> kriegq
topic("kriegq")
mc("Was bedeutet der Begriff „Kalter Krieg“?",
   ["die Konfrontation zwischen den Supermächten USA und Sowjetunion und ihren Bündnissen ohne direkten großen Krieg gegeneinander", "ein Krieg in Polarregionen", "ein Krieg im Winter", "ein Bürgerkrieg in Deutschland"], 0,
   "Der Konflikt wurde mit Wettrüsten, Propaganda, Spionage, wirtschaftlichem Druck und Stellvertreterkriegen geführt. Eine direkte militärische Konfrontation wurde vermieden.")
mc("Welche Ziele verfolgten die Alliierten laut Potsdamer Konferenz 1945 gegenüber Deutschland?",
   ["Entnazifizierung, Entmilitarisierung, Demokratisierung und Dezentralisierung sowie Reparationen", "Wiedereinführung der Monarchie", "sofortige Teilung in zwei Staaten", "Gründung eines Einheitsstaates"], 0,
   "Oft werden die Ziele als die „vier D“ zusammengefasst (Demilitarisierung, Denazifizierung, Demokratisierung, Dezentralisierung). Deutschland wurde in vier Besatzungszonen geteilt.")
tf("Die Siegermächte teilten Deutschland 1945 in vier Besatzungszonen, und Berlin wurde in vier Sektoren geteilt.", True,
   "Richtig. USA, Großbritannien, Frankreich und die Sowjetunion regierten gemeinsam im Alliierten Kontrollrat. Der Kalte Krieg ließ die Zusammenarbeit rasch scheitern.")
mc("Welche Bedeutung hat der Begriff „Stunde Null“ für das Jahr 1945?",
   ["Er beschreibt zeitgenössisch einen totalen Neuanfang, blendet aber Kontinuitäten aus.", "Er bezeichnet den Beginn des Krieges.", "Er ist ein physikalischer Begriff.", "Er bedeutet Waffenstillstand."], 0,
   "Viele Menschen empfanden 1945 als Neubeginn. Tatsächlich gab es Kontinuitäten in Personal, Verwaltung und Mentalitäten. Der Begriff ist deshalb umstritten.")
mc("Welches Phänomen prägte die Nachkriegszeit in Deutschland besonders stark?",
   ["Flucht und Vertreibung von etwa zwölf Millionen Deutschen aus Ostmitteleuropa", "Auswanderung von Millionen in die Kolonien", "Einwanderung aus Asien", "eine Landflucht in die Städte"], 0,
   "Die Integration der Vertriebenen war eine große gesellschaftliche Aufgabe. Migration ist ein Regelfall der Geschichte, wie das Beispiel zeigt.")
match("Ordne die Konferenzen und Doktrinen den Zielen zu.",
      [["Truman-Doktrin 1947", "Unterstützung bedrohter Staaten gegen kommunistische Einflüsse (Eindämmung)"], ["Marshallplan", "Wirtschaftshilfe der USA für Westeuropa"],
       ["Zweilagerthese (Schdanow)", "Teilung der Welt in imperialistisches und antiimperialistisches Lager"], ["Jalta 1945", "Planungen der Alliierten für die Nachkriegsordnung"]],
      "Die Doktrinen beider Seiten zeigen die Blockbildung. Die USA sprachen von „Containment“ (Eindämmung).", "Containment bedeutet „Eindämmung“.")
mc("Welche Folge hatte der Marshallplan (1948–1952) für Westeuropa?",
   ["Er förderte den Wiederaufbau und band Westeuropa wirtschaftlich enger an die USA.", "Er zerstörte die Industrie.", "Er führte zu einer Sowjetisierung.", "Er verbot Marktwirtschaft."], 0,
   "Die Sowjetunion untersagte ihren Verbündeten die Teilnahme. Dadurch verfestigte sich die wirtschaftliche Spaltung Europas.")
year("In welchem Jahr begann die Berlin-Blockade durch die Sowjetunion? Gib nur die Jahreszahl ein.", 1948,
     "Auslöser war die Währungsreform in den Westzonen. Die Westmächte versorgten West-Berlin 1948/49 über eine Luftbrücke.")
mc("Welche Bedeutung hatte die Luftbrücke 1948/49?",
   ["Die Westmächte versorgten West-Berlin aus der Luft und sicherten so seine Freiheit.", "Sie diente einer Invasion der Sowjetunion.", "Sie brachte die DDR in die NATO.", "Sie hat Berlin zerstört."], 0,
   "Die Berliner nannten die Flugzeuge „Rosinenbomber“. Die Blockade scheiterte im Mai 1949 und stärkte das Vertrauen in die Westmächte.")
match("Ordne die Bündnisse und Organisationen dem Gründungsjahr zu.",
      [["NATO", "1949"], ["Montanunion (EGKS)", "1951"], ["Warschauer Pakt", "1955"], ["EWG (Römische Verträge)", "1957"]],
      "Die Blockbildung vollzog sich in militärischen und wirtschaftlichen Bündnissen. Westdeutschland trat 1955 der NATO bei, die DDR im selben Jahr dem Warschauer Pakt. Der Ostblock hatte zusätzlich den Wirtschaftsverbund Comecon (1949).")
mc("Welche Merkmale hatte die Zusammenarbeit im Westen und im Osten Europas?",
   ["Im Westen Integration freiwillig und marktwirtschaftlich, im Osten Dominanz der Sowjetunion und Planwirtschaft.", "Beides war identisch.", "Im Osten gab es Marktwirtschaft.", "Im Westen herrschten Diktaturen."], 0,
   "Das Bild ist vereinfacht, aber es zeigt zwei Systeme: Demokratie und Marktwirtschaft gegenüber Einparteienherrschaft und Planwirtschaft.")
multi("Welche Stellvertreterkriege fallen in die Zeit des Kalten Krieges? (mehrere richtig)",
      ["Koreakrieg 1950–1953", "Vietnamkrieg", "Afghanistankrieg der Sowjetunion ab 1979", "Krimkrieg 1853–1856", "Deutsch-Französischer Krieg 1870/71"], [0, 1, 2],
      "In Stellvertreterkriegen unterstützten die Supermächte Parteien, ohne selbst direkt gegeneinander zu kämpfen. Die Folgen für die Bevölkerungen waren schwer.")
mc("Welches Ereignis markierte den Höhepunkt der nuklearen Bedrohung im Kalten Krieg?",
   ["die Kubakrise im Oktober 1962", "der Bau der Mauer", "der Prager Frühling", "die Gründung der NATO"], 0,
   "Die USA entdeckten sowjetische Raketen auf Kuba, und die Welt stand am Rand eines Atomkrieges. Durch Verhandlungen zogen die Sowjets die Raketen ab, die USA ihre Raketen aus der Türkei.")
year("In welchem Jahr wurde die Berliner Mauer gebaut? Gib nur die Jahreszahl ein.", 1961,
     "Am 13. August 1961 riegelte die DDR die Sektorengrenze ab. Zuvor hatten etwa 2,7 Millionen Menschen die DDR verlassen.")
mc("Was bedeutet „Gleichgewicht des Schreckens“?",
   ["Beide Supermächte waren in der Lage, sich gegenseitig zu vernichten, was einen Krieg unwahrscheinlicher machte.", "Es gab keine Atomwaffen.", "Nur eine Seite war bewaffnet.", "Es herrschte Frieden ohne Rüstung."], 0,
   "Das Prinzip der gegenseitig zugesicherten Zerstörung (MAD) sollte Abschreckung erzeugen. Es barg aber das Risiko von Missverständnissen.")
mc("Welche Ereignisse zeigen, wie die Sowjetunion die Teilung Europas durchsetzte?",
   ["der Aufstand in Ungarn 1956 und der Prager Frühling 1968, die mit sowjetischer Militärgewalt beendet wurden", "freie Wahlen in allen Ostblockstaaten", "der Rückzug aus Osteuropa 1956", "die Auflösung des Warschauer Paktes 1960"], 0,
   "Nach der Breschnew-Doktrin (1968) beanspruchte Moskau das Recht, in „sozialistischen Bruderländern“ einzugreifen.")
mc("Was forderten die Aufständischen in Ungarn im Oktober 1956?",
   ["Reformen, freie Wahlen, Neutralität und den Abzug der sowjetischen Truppen", "Aufnahme in den Warschauer Pakt", "Annexion Österreichs", "die Rückkehr der Monarchie"], 0,
   "Imre Nagy führte die Reformregierung. Der Aufstand wurde im November 1956 niedergeschlagen. Rund 200 000 Ungarn flohen.")
mc("Was versteht man unter „Prager Frühling“?",
   ["den Versuch von 1968, in der ČSSR einen „Sozialismus mit menschlichem Antlitz“ zu schaffen", "ein Frühlingsfest", "eine Revolution in Polen", "den Fall der Mauer"], 0,
   "Unter Alexander Dubček gab es Reformen wie Pressefreiheit. Im August 1968 marschierten Truppen des Warschauer Paktes ein und beendeten den Reformkurs.")
tf("Die „Neue Ostpolitik“ unter Willy Brandt wollte durch Verhandlungen mit Ost-Berlin, Moskau und Warschau („Wandel durch Annäherung“) die Lage der Menschen verbessern.", True,
   "Richtig. Egon Bahr formulierte den Gedanken. Die Politik verband Anerkennung der Realitäten mit dem Ziel, Kontakte zu erleichtern.")
match("Ordne die Verträge der Entspannungspolitik zu.",
      [["Moskauer Vertrag 1970", "Gewaltverzicht und Anerkennung bestehender Grenzen"], ["Warschauer Vertrag 1970", "Anerkennung der Oder-Neiße-Grenze"],
       ["Grundlagenvertrag 1972", "Beziehungen zwischen BRD und DDR"], ["KSZE-Schlussakte 1975", "Vereinbarungen über Sicherheit, Zusammenarbeit und Menschenrechte"]],
      "Die Entspannungspolitik der 1970er-Jahre veränderte die Beziehungen in Europa nachhaltig.")
mc("Wodurch erhielten Bürgerrechtsgruppen im Ostblock durch die KSZE-Schlussakte von Helsinki 1975 eine Grundlage?",
   ["Die Staaten hatten sich zur Achtung der Menschenrechte bekannt, worauf sich Oppositionelle berufen konnten.", "Sie verboten Opposition.", "Sie beendeten den Warschauer Pakt.", "Sie schufen eine gemeinsame Armee."], 0,
   "Die Schlussakte war völkerrechtlich nicht bindend, aber politisch wirksam. Gruppen wie die Charta 77 in der ČSSR beriefen sich darauf.")
short("Wie heißt der westdeutsche Bundeskanzler, der am 7. Dezember 1970 in Warschau vor dem Ehrenmal des Ghettoaufstands niederkniete? (Nachname)", ["Brandt", "Willy Brandt"],
      "Der Kniefall war eine Geste der Demut gegenüber den Opfern des Nationalsozialismus. Er wurde in Deutschland unterschiedlich aufgenommen.", "Vorname: Willy.")
mc("Worin bestand der NATO-Doppelbeschluss vom Dezember 1979?",
   ["Verhandlungen über Rüstungsbegrenzung bei gleichzeitiger Drohung, neue Mittelstreckenraketen im Westen aufzustellen", "Die Auflösung der NATO", "Einen Truppenabzug aus Deutschland", "Die Gründung der EU"], 0,
   "Anlass waren die sowjetischen SS-20-Raketen. Der Beschluss löste große Proteste der Friedensbewegung aus.")
mc("Welche Folge hatte der sowjetische Einmarsch in Afghanistan 1979?",
   ["Das Ende der Entspannung und ein neues Wettrüsten, außerdem ein langer Krieg, der die UdSSR schwächte", "Frieden in der Region", "Ein Bündnis mit den USA", "Eine Abrüstung"], 0,
   "Der Krieg endete 1989 mit dem Abzug der Sowjets. Er belastete die Wirtschaft der Sowjetunion und das Ansehen der Führung.")
mc("Welche Rolle spielte Michail Gorbatschow für das Ende des Kalten Krieges?",
   ["Seine Reformpolitik (Glasnost, Perestroika) und Abrüstungsverträge veränderten die Beziehungen zum Westen.", "Er verschärfte die Konfrontation.", "Er gründete die NATO.", "Er baute die Mauer."], 0,
   "1987 vereinbarten Reagan und Gorbatschow den INF-Vertrag, der erstmals eine ganze Waffenkategorie vernichtete (Mittelstreckenraketen).")
cloze("Gorbatschows Politik der Offenheit hieß ___, seine Politik des Umbaus ___.",
      [["Glasnost"], ["Perestroika"]],
      "Beide Begriffe gelten als Schlüsselwörter der späten Sowjetunion. Sie brachten Meinungsfreiheit und wirtschaftliche Reformversuche.")
year("In welchem Jahr löste sich die Sowjetunion auf? Gib nur die Jahreszahl ein.", 1991,
     "Im Dezember 1991 wurde die UdSSR aufgelöst, aus ihr gingen 15 selbstständige Staaten hervor. Der Warschauer Pakt war schon im Sommer 1991 aufgelöst worden.")
mc("Welche Ursachen werden für den Zusammenbruch des Ostblocks genannt?",
   ["Wirtschaftliche Probleme der Planwirtschaft, Rüstungskosten, Reformunfähigkeit, Bürgerbewegungen und Gorbatschows Politik", "Eine militärische Niederlage im Weltkrieg", "Ein plötzlicher Kriegsausbruch", "Eine Wahlniederlage der NATO"], 0,
   "Die Ursachen waren vielfältig und hingen zusammen. Der Vergleich der Länder zeigt Unterschiede in Verlauf und Tempo.")
order("Ordne die Stationen des Ost-West-Konflikts chronologisch.",
      ["Berlin-Blockade", "Koreakrieg", "Ungarn-Aufstand", "Kubakrise", "KSZE-Schlussakte von Helsinki", "NATO-Doppelbeschluss", "Auflösung der Sowjetunion"],
      "1948/49 – 1950–1953 – 1956 – 1962 – 1975 – 1979 – 1991. Der Konflikt hatte Phasen der Zuspitzung und der Entspannung.", "Der NATO-Doppelbeschluss folgte auf die Entspannung der 1970er.")
mc("Wie lässt sich der Verlauf des Kalten Krieges in Phasen gliedern?",
   ["Konfrontation (1947–1962), Entspannung (ab Ende der 1960er), neue Spannung (1979–1985), Ende (ab 1985)", "durchgehend Entspannung", "durchgehend heißer Krieg", "nur eine Phase"], 0,
   "Ein Längsschnitt zeigt, dass Konfrontation und Abrüstungsbemühungen einander abwechselten. Verträge wie SALT I (1972) begrenzten die Rüstung.")
tf("Beim Wettrüsten verfügten sowohl die USA als auch die Sowjetunion ab Ende der 1940er-Jahre über Atomwaffen.", True,
   "Richtig. Die USA testeten 1945 die erste Atombombe, die Sowjetunion folgte 1949. Später kamen Wasserstoffbomben und Interkontinentalraketen hinzu.")
mc("Wie wirkte sich die Teilung Europas auf Staaten in Ost- und Mitteleuropa aus?",
   ["Sie erhielten kommunistische Regierungen unter sowjetischem Einfluss und verloren politische Selbstbestimmung.", "Sie wurden Mitglieder der NATO.", "Sie wurden neutral.", "Sie profitierten vom Marshallplan."], 0,
   "Die „Volksdemokratien“ waren eng an die Sowjetunion gebunden. Eigene Wege wie 1956 oder 1968 wurden niedergeschlagen.")
mc("Welche Gemeinsamkeit haben Ungarn 1956, die ČSSR 1968 und Polen 1980/81?",
   ["Gesellschaften in Osteuropa forderten Reformen und Freiheit gegenüber dem kommunistischen Regime.", "Sie verfolgten dasselbe politische Ziel wie die Sowjetunion.", "Sie traten der NATO bei.", "Sie schlossen sich zusammen."], 0,
   "Die Ereignisse zeigen, dass der Wunsch nach Freiheit im Ostblock nie verschwand. 1989 konnten sich solche Bewegungen durchsetzen.")
mc("Was war die Montanunion (EGKS) von 1951?",
   ["der Zusammenschluss von Kohle- und Stahlindustrie in Westeuropa als Beginn der europäischen Integration", "ein Militärbündnis", "eine Währungsunion", "eine Parlamentswahl"], 0,
   "Gründungsmitglieder waren Frankreich, die Bundesrepublik, Italien und die Benelux-Staaten. Sie sollte Krieg zwischen Frankreich und Deutschland „unmöglich“ machen.")
tf("Die Römischen Verträge von 1957 gründeten die Europäische Wirtschaftsgemeinschaft (EWG).", True,
   "Richtig. Der Vertrag schuf einen gemeinsamen Markt. Aus der EWG ging über mehrere Schritte die Europäische Union hervor.")
mc("Welche Ziele hatten die Vereinten Nationen (UNO) seit 1945?",
   ["Frieden und Sicherheit sichern und Menschenrechte fördern", "den Völkerbund wiederbeleben", "eine Weltarmee aufbauen", "Kolonien gründen"], 0,
   "Die UNO sollte Fehler des Völkerbundes vermeiden. Im Sicherheitsrat haben fünf Mächte ein Vetorecht, was im Kalten Krieg oft zu Blockaden führte.")
mc("Welche Bedeutung hat der Begriff „Eiserner Vorhang“?",
   ["Er beschreibt die Grenze zwischen dem sowjetisch dominierten Osten und dem demokratischen Westen Europas.", "Er beschreibt einen Theatervorhang.", "Er bezeichnet ein Metall.", "Er war ein Handelsabkommen."], 0,
   "Winston Churchill nutzte das Bild 1946 in Fulton. Die Grenze war an manchen Stellen mit Zäunen, Minen und Wachtürmen gesichert.")
match("Ordne die Staatsmänner ihrem Land und ihrer Rolle zu.",
      [["Harry S. Truman", "US-Präsident, Containment-Politik"], ["Josef Stalin", "sowjetischer Diktator bis 1953"], ["Nikita Chruschtschow", "sowjetischer Parteichef in der Kubakrise"], ["Ronald Reagan", "US-Präsident, Verhandlungen mit Gorbatschow"]],
      "Die Politik der Supermächte hing stark von ihren jeweiligen Führungen ab.")
short("Wie heißt die westliche Verteidigungsallianz, die 1949 gegründet wurde? (Abkürzung)", ["NATO"],
      "Die North Atlantic Treaty Organization wurde am 4. April 1949 gegründet. Ihr Kern ist der Beistandspflicht-Artikel 5.", "Vier Buchstaben.")
short("Wie hieß das östliche Militärbündnis, das 1955 als Antwort auf den NATO-Beitritt der Bundesrepublik gegründet wurde? „… Pakt“", ["Warschauer", "Warschauer Pakt"],
      "Der Pakt umfasste die Sowjetunion und ihre osteuropäischen Verbündeten, darunter die DDR. Er wurde 1991 aufgelöst.", "Er ist nach der Hauptstadt Polens benannt.")
year("In welchem Jahr begann der Koreakrieg? Gib nur die Jahreszahl ein.", 1950,
     "Nordkorea griff im Juni 1950 Südkorea an. Die UNO (unter Führung der USA) und später China griffen ein. Der Krieg endete 1953 mit einem Waffenstillstand an der Teilungslinie.")
tf("Beim Aufstand in der DDR am 17. Juni 1953 schlugen sowjetische Panzer die Proteste nieder.", True,
   "Richtig. Aus Streiks gegen höhere Arbeitsnormen wurde ein Volksaufstand für freie Wahlen. Der Aufstand wurde gewaltsam beendet und der 17. Juni später in der Bundesrepublik Feiertag.")
cloze("Im Kalten Krieg standen sich die ___ unter Führung der USA und der ___ unter Führung der Sowjetunion gegenüber.",
      [["NATO", "Westmächte", "westlichen Staaten", "Westblock"], ["Warschauer Pakt", "Ostblock", "Ostmächte"]],
      "Die Blockbildung bestimmte die Weltpolitik von den späten 1940ern bis 1990/91.")
mc("Welche Folge hatte der Beitritt der Bundesrepublik zur NATO 1955?",
   ["Die Bundesrepublik wurde souverän und in das westliche Bündnis eingebunden, was die deutsche Teilung vertiefte.", "Deutschland wurde neutral.", "Die DDR trat der NATO bei.", "Die Wiedervereinigung erfolgte sofort."], 0,
   "Adenauers Westbindung brachte Sicherheit und Anerkennung, aber auch die Absage an das Neutralitätsangebot von Stalin (1952). Beides wird bis heute diskutiert.")
tf("Die Entspannungspolitik der 1970er-Jahre beendete den Ost-West-Konflikt.", False,
   "Falsch. Sie milderte Spannungen und schuf Vertrauen, aber die Systemkonkurrenz und die Aufrüstung blieben bestehen. Ende der 1970er verschärfte sich die Lage erneut.")
mc("Was war der Unterschied zwischen Ost- und Westblock bei der Wirtschaftsordnung?",
   ["Im Westen herrschte überwiegend soziale Marktwirtschaft, im Osten staatliche Planwirtschaft.", "Beide hatten Planwirtschaft.", "Beide hatten freie Märkte.", "Es gab keine Unterschiede."], 0,
   "Die Wirtschaftsordnung prägte Lebensverhältnisse und Systemakzeptanz. Die Planwirtschaft blieb bei Konsumgütern und Innovationen hinter dem Westen zurück.")
free("Erkläre, warum der Kalte Krieg nie zu einem „heißen“ Krieg zwischen den Supermächten wurde. Nenne mindestens zwei Gründe.",
     "Gründe: nukleare Abschreckung (Gleichgewicht des Schreckens), Vorsicht in Krisen wie Kuba 1962, Rüstungskontrolle und Verhandlungen, Verlagerung der Konflikte in Stellvertreterkriege, "
     "Hotline und Entspannungspolitik. Dennoch gab es riskante Momente.",
     ["mindestens zwei Gründe", "Bezug zu konkreten Beispielen"])
free("Beurteile, welche Bedeutung die KSZE-Schlussakte für das Ende des Kalten Krieges hatte.",
     "Die Schlussakte (1975) bestätigte Grenzen, ermöglichte aber auch die Berufung auf Menschenrechte. Bürgerrechtsgruppen im Ostblock nutzten sie, um Kritik zu begründen. "
     "Sie verbesserte Kontakte und erhöhte den Druck auf die Regime. Allein führte sie nicht zum Ende des Kalten Krieges, war aber ein wichtiger Baustein.",
     ["Inhalt und Wirkung genannt", "abwägendes Urteil"])
# <<< kriegq
# >>> dtstaaten
topic("dtstaaten")
mc("Wie kam es 1949 zur doppelten Staatsgründung in Deutschland?",
   ["Der Kalte Krieg vertiefte die Spaltung: im Westen entstand am 23. Mai die Bundesrepublik, im Osten am 7. Oktober die DDR.", "Eine gemeinsame Nationalversammlung gründete einen Staat.", "Die Siegermächte vereinigten die Zonen.", "Die DDR wurde zuerst gegründet und bestimmte den Westen."], 0,
   "Währungsreform (Juni 1948), Berlin-Blockade und die Gründung der NATO verfestigten die Teilung. Beide Staaten beanspruchten zunächst, für ganz Deutschland zu sprechen.")
match("Ordne die Grundzüge der beiden Staaten zu.",
      [["Bundesrepublik 1949", "parlamentarische Demokratie mit Grundgesetz und sozialer Marktwirtschaft"], ["DDR 1949", "Herrschaft der SED mit Planwirtschaft"],
       ["Grundgesetz", "Grundrechte, Gewaltenteilung, Föderalismus"], ["Volkskammer", "Parlament der DDR mit Einheitsliste"]],
      "Der Vergleich der Systeme ist ein Kernthema des Lehrplans: Demokratieanspruch und Demokratiewirklichkeit.")
mc("Wodurch wurde die SED gegründet?",
   ["durch die Vereinigung von KPD und SPD in der Sowjetischen Besatzungszone im April 1946, die teils unter Druck erfolgte", "durch eine Volksabstimmung", "durch den Alliierten Kontrollrat", "durch die Gründung der DDR"], 0,
   "In den Westzonen wurde die Vereinigung abgelehnt. In der SBZ wuchs der Druck. Die SED bekam den „Führungsanspruch“ in der DDR.")
mc("Welche Kennzeichen hatte die Wirtschaftsordnung der Bundesrepublik unter Ludwig Erhard?",
   ["soziale Marktwirtschaft mit Wettbewerb und sozialem Ausgleich", "zentrale Planwirtschaft", "reine Staatswirtschaft", "Naturaltausch"], 0,
   "Währungsreform und Marktwirtschaft führten zum „Wirtschaftswunder“. Der Staat setzte einen Rahmen für Wettbewerb und Sozialsysteme.")
mc("Wie sah die Wirtschaftsordnung in der DDR aus?",
   ["zentrale Planwirtschaft mit volkseigenen Betrieben und landwirtschaftlichen Produktionsgenossenschaften", "freier Markt", "Marktwirtschaft mit Privateigentum", "Subsistenzwirtschaft"], 0,
   "Die Staatliche Plankommission legte Produktionsziele fest. Das Ergebnis waren Engpässe bei Konsumgütern, aber auch niedrige Mieten und Preise für Grundnahrungsmittel.")
tf("In der DDR waren Mieten, Grundnahrungsmittel und Verkehr stark subventioniert, während moderne Konsumgüter oft knapp waren.", True,
   "Richtig. Das war Teil der „Einheit von Wirtschafts- und Sozialpolitik“ seit den 1970er-Jahren. Die Subventionen belasteten aber den Staatshaushalt und die Wirtschaft.")
mc("Welche Aufgaben hatte das Ministerium für Staatssicherheit (MfS, Stasi)?",
   ["Überwachung, Bespitzelung und Verfolgung von Bürgern, die als Gegner galten", "Sicherung der Mauer ohne Überwachung", "Sozialversicherung", "Organisation der Volkskammerwahlen ohne Eingriff"], 0,
   "Die Stasi nutzte hauptamtliche Mitarbeiter und viele „Inoffizielle Mitarbeiter“ (IM). Sie war „Schild und Schwert der Partei“.")
mc("Wie wurden die Volkskammerwahlen in der DDR durchgeführt?",
   ["mit einer Einheitsliste der Nationalen Front, bei der kaum eine echte Auswahl bestand", "mit freien Wahlen mehrerer Parteien", "durch Losentscheid", "gar nicht"], 0,
   "Wahlen dienten der Zustimmung zur SED-Herrschaft. Offene Ablehnung war schwer und riskant. Das Ergebnis lag meist bei über 99 Prozent.")
tf("Der Mauerbau 1961 sollte vor allem die Abwanderung qualifizierter Arbeitskräfte in den Westen stoppen.", True,
   "Richtig. Bis 1961 hatten rund 2,7 Millionen Menschen die DDR verlassen. Die Mauer sicherte die Existenz der DDR, kostete aber viele Menschen das Leben bei Fluchtversuchen.")
mc("Was bedeutete die Ausbürgerung Wolf Biermanns 1976?",
   ["Der Liedermacher wurde von der DDR aus dem Land verbannt, was einen Protest vieler Künstler auslöste.", "Er wurde Staatsratsvorsitzender.", "Er wurde mit einem Preis geehrt.", "Er wurde Minister."], 0,
   "Die Ausbürgerung zeigte den Umgang mit Kritik. Viele Intellektuelle protestierten, einige verließen danach die DDR.")
mc("Wo konnte sich in der DDR Opposition am ehesten organisieren?",
   ["unter dem Dach der Kirchen, z. B. in Friedens-, Umwelt- und Menschenrechtsgruppen", "in der Volkskammer", "in der Stasi", "im Ministerrat"], 0,
   "Kirchen boten einen geschützten Raum. Slogans wie „Schwerter zu Pflugscharen“ (1981) wurden zum Symbol der Friedensbewegung.")
mc("Wie ging die Bundesrepublik mit Kritik und Opposition um?",
   ["Sie erlaubte öffentliche Kritik und Proteste, z. B. der 68er-Bewegung, der Friedens- und der Umweltbewegung, solange sie sich im Rahmen der Gesetze hielten.", "Sie verbot jede Kritik.", "Sie sperrte alle Kritiker ein.", "Sie kannte keine Proteste."], 0,
   "Auch der Westen erlebte Konflikte (Notstandsgesetze 1968, RAF-Terror, „Radikalenerlass“). Der Rechtsstaat setzte aber Grenzen.")
match("Ordne die gesellschaftlichen Entwicklungen der 1970er-Jahre zu.",
      [["Neue Ostpolitik", "Verträge mit Moskau, Warschau und Ost-Berlin"], ["Deutscher Herbst 1977", "Terror der RAF in der Bundesrepublik"],
       ["Honeckers „Einheit von Wirtschafts- und Sozialpolitik“", "Konsum- und Sozialprogramm der DDR"], ["KSZE-Schlussakte 1975", "Menschenrechte als Bezugspunkt für Oppositionelle"]],
      "In beiden Staaten veränderten sich Gesellschaft und Politik. Neue soziale Bewegungen und Entspannung prägten die Zeit.")
mc("Welche Bedeutung hatte die Zuwanderung von „Gastarbeitern“ in die Bundesrepublik seit 1955?",
   ["Arbeitskräfte aus Italien, Spanien, Griechenland und der Türkei halfen beim Wirtschaftsaufschwung und blieben oft dauerhaft.", "Sie verließen Deutschland nach einem Jahr ausnahmslos.", "Sie waren nur in der DDR beschäftigt.", "Es gab keine Zuwanderung."], 0,
   "Auch die DDR holte Vertragsarbeiter, z. B. aus Vietnam und Mosambik, die aber stark isoliert lebten. Migration prägte beide Staaten.")
mc("Welche Folgen hatte der Häftlingsfreikauf der Bundesrepublik?",
   ["Die Bundesrepublik zahlte der DDR Geld oder Waren für die Freilassung politischer Häftlinge.", "Die DDR zahlte der BRD.", "Es gab keinen Austausch.", "Er beendete die Stasi."], 0,
   "Zwischen 1963 und 1989 kamen rund 33 000 politische Häftlinge frei. Die DDR erhielt dafür Devisen.")
short("Wie hieß das „Ministerium für Staatssicherheit“ der DDR im Alltag? (Kurzwort)", ["Stasi"],
      "Die Abkürzung „MfS“ wurde im Alltag kaum benutzt. „Stasi“ steht heute für Überwachung und Repression in der SED-Diktatur.", "Vier Buchstaben.")
mc("Warum bezeichnete Egon Krenz den Umbruch im Herbst 1989 als „Wende“?",
   ["Er wollte den Eindruck erwecken, die SED steuere den Wandel selbst.", "Er wollte den Umbruch als Revolution würdigen.", "Er war ein Gegner der SED.", "Er wollte die Mauer bauen."], 0,
   "Viele Bürgerrechtler bevorzugen den Begriff „Friedliche Revolution“, weil die Veränderung von der Bevölkerung erzwungen wurde.")
mc("Welche Faktoren führten zum Zusammenbruch der DDR?",
   ["wirtschaftliche Probleme, Reformunwillen der SED, Massenflucht, Proteste und die geänderte Haltung der Sowjetunion", "Ein Krieg gegen die Bundesrepublik", "Ein Putsch der Armee", "Der Sieg in einer Wahl"], 0,
   "Das Zusammenspiel von Druck von unten und veränderter internationaler Lage war entscheidend.")
order("Bringe die Ereignisse der Friedlichen Revolution in die richtige Reihenfolge.",
      ["Fälschung der Kommunalwahlen", "Öffnung der ungarischen Grenze", "Flüchtlinge in der Prager Botschaft", "Montagsdemonstration am 9. Oktober in Leipzig", "Großdemonstration auf dem Berliner Alexanderplatz", "Fall der Mauer", "Erste freie Volkskammerwahl"],
      "Mai 1989 – Sept. 1989 – 30. Sept. – 9. Okt. – 4. Nov. – 9. Nov. – 18. März 1990.", "Die Kommunalwahlen standen am Anfang.")
year("In welchem Jahr wurde der Einigungsvertrag zwischen der Bundesrepublik und der DDR unterzeichnet? Gib nur die Jahreszahl ein.", 1990,
     "Am 31. August 1990 wurde der Vertrag unterschrieben. Er regelte u. a. den Beitritt nach Art. 23 GG, Eigentumsfragen und die Übernahme des Rechts.")
mc("Welche Besonderheit hatte der Beitritt der DDR im Vergleich zu einer neuen gemeinsamen Verfassung?",
   ["Er erfolgte nach Art. 23 des Grundgesetzes, daher blieb das Grundgesetz bestehen.", "Eine neue Verfassung wurde sofort beschlossen.", "Das Grundgesetz wurde abgeschafft.", "Die DDR-Verfassung galt weiter."], 0,
   "Ein Beitritt war schneller als ein langwieriger Verfassungsprozess. Einige Bürgerrechtler hätten gern eine neue gemeinsame Verfassung gehabt.")
tf("Die Wirtschafts-, Währungs- und Sozialunion am 1. Juli 1990 führte die D-Mark in der DDR ein.", True,
   "Richtig. Sie war ein früher Schritt zur Einheit. Der Umtausch lag bei 1:1 für Löhne und bis zu bestimmten Beträgen für Guthaben, was die Betriebe stark belastete.")
mc("Was war die Aufgabe der Treuhandanstalt (1990–1994)?",
   ["die Privatisierung, Sanierung oder Stilllegung von etwa 8 000 volkseigenen Betrieben", "die Verwaltung der Stasi-Akten", "die Organisation der Volkskammerwahl", "die Verteilung der D-Mark"], 0,
   "Die Treuhandanstalt ist umstritten. Viele Betriebe wurden nicht wettbewerbsfähig, und Millionen Arbeitsplätze gingen verloren. Gleichzeitig waren viele Betriebe marode.")
multi("Welche Probleme prägten den Transformationsprozess in Ostdeutschland nach 1990? (mehrere richtig)",
      ["Massenarbeitslosigkeit und Deindustrialisierung", "Abwanderung vor allem junger und gut qualifizierter Menschen", "Verunsicherung durch den Verlust vertrauter Strukturen", "Vollbeschäftigung ohne Umbrüche", "Keine Veränderung im Alltag"], [0, 1, 2],
      "Daneben gab es auch Chancen: Reisefreiheit, Meinungsfreiheit, neue Infrastruktur. Erfahrungen unterschieden sich stark je nach Region und Biografie.")
mc("Welche Maßnahmen dienten dem „Aufbau Ost“?",
   ["Förderprogramme, Infrastrukturinvestitionen, Solidarpakt und der Solidaritätszuschlag", "die Wiedereinführung der DDR-Mark", "ein Reiseverbot", "die Auflösung der Länder"], 0,
   "Der Solidaritätszuschlag wurde ab 1991 erhoben. Die Transferleistungen flossen vor allem in Straßen, Bahn und Städtebau, aber auch in Renten und Sozialsysteme.")
mc("Welcher Auftrag steht im Grundgesetz zur Angleichung der Lebensverhältnisse?",
   ["die Herstellung gleichwertiger Lebensverhältnisse im Bundesgebiet", "die Abschaffung aller Länder", "die Einführung der Planwirtschaft", "die Schaffung gleicher Einkommen für alle"], 0,
   "Die Angleichung bleibt eine dauerhafte Herausforderung, etwa bei Löhnen, Vermögen und Wirtschaftskraft. Unterschiede gibt es auch zwischen Regionen im Westen.")
mc("Warum ist ein Vergleich mit anderen Ländern Ostmitteleuropas im Transformationsprozess aufschlussreich?",
   ["Polen, Tschechien oder Ungarn gingen eigene Wege der Privatisierung und Marktwirtschaft, ohne Einbindung in einen reichen Staat.", "Alle Länder wählten dasselbe Modell.", "Sie hatten keine Veränderungen.", "Sie wurden Teil der DDR."], 0,
   "Polen führte 1990 mit dem Balcerowicz-Plan eine „Schocktherapie“ durch, Tschechien setzte auf Gutscheinprivatisierung. Ostdeutschland profitierte vom Transfer aus dem Westen.")
mc("Was regelt das Stasi-Unterlagen-Gesetz von 1991?",
   ["Betroffene dürfen Akteneinsicht erhalten, und die Akten werden für Forschung und Aufarbeitung bewahrt.", "Die Akten wurden vernichtet.", "Nur Behörden dürfen sie lesen.", "Sie wurden veröffentlicht ohne Schutz."], 0,
   "Die Öffnung war eine Forderung der Bürgerbewegung. Die Behörde des Bundesbeauftragten arbeitete bis 2021, seitdem liegen die Akten im Bundesarchiv.")
mc("Welche Frage steht beim Vergleich von NS-Diktatur, Stalinismus und SED-Diktatur im Mittelpunkt?",
   ["Worin sie sich ähneln und worin sie sich unterscheiden, ohne sie gleichzusetzen", "Welche am längsten bestand", "Welche am schönsten war", "Welche keine Unterdrückung kannte"], 0,
   "Gemeinsam sind z. B. Einheitspartei und Überwachung. Unterschiedlich sind Ziele, Ausmaß der Gewalt und ideologische Grundlage. Der Holocaust ist ohne Parallele.")
mc("Welche Bedeutung haben außerschulische Lernorte wie die Gedenkstätte Andreasstraße in Erfurt?",
   ["Sie zeigen anschaulich die Wirklichkeit der DDR-Überwachung und -Repression und ermöglichen Begegnung mit Zeitzeugen.", "Sie sind ein Freizeitpark.", "Sie sind ein Einkaufszentrum.", "Sie haben keine Funktion."], 0,
   "Die Gedenk- und Bildungsstätte befindet sich im ehemaligen Stasi-Untersuchungsgefängnis. Sie ist ein Ort der Friedlichen Revolution in Erfurt.")
tf("Erfahrungen mit Transformation und Wende werden häufig im Familiengedächtnis weitergegeben und beeinflussen ostdeutsche Identitäten.", True,
   "Richtig. Die Erzählungen in Familien sind historische Quellen eigener Art, die verschieden und manchmal widersprüchlich sein können. Sie sollten kritisch eingeordnet werden.")
mc("Warum gelten Zeitzeugen nicht als „objektive“ Quelle?",
   ["Erinnerung ist subjektiv und verändert sich, sie muss mit anderen Quellen verglichen werden.", "Zeitzeugen lügen immer.", "Zeitzeugen wissen nichts.", "Sie sind verboten."], 0,
   "Zeitzeugenberichte sind wertvoll, weil sie Alltagserfahrung zeigen. Sie sind aber geprägt von Perspektive, Zeitabstand und späteren Deutungen.")
mc("Welche Debatte betrifft die Bezeichnung der DDR als „Unrechtsstaat“?",
   ["Sie dreht sich um die Frage, ob der Begriff ausreicht, um die Diktaturerfahrung und zugleich alltägliche Lebenswelten angemessen zu beschreiben.", "Sie betrifft das Wetter.", "Sie klärt die Hauptstadt.", "Sie regelt Steuern."], 0,
   "Viele betonen die Menschenrechtsverletzungen durch das SED-Regime, andere verweisen auf Alltag, Arbeit und Gemeinschaft. Ein differenzierter Blick berücksichtigt beides.")
mc("Welche Aussage über die Medien in der DDR ist richtig?",
   ["Presse und Rundfunk wurden zentral von der SED gelenkt, viele Menschen empfingen aber auch Westfernsehen und Westradio.", "Es herrschte volle Pressefreiheit.", "Es gab keine Zeitungen.", "Westmedien waren unbekannt."], 0,
   "Das „Tal der Ahnungslosen“ um Dresden konnte kaum Westfernsehen empfangen. Westmedien beeinflussten das Bild vom Westen stark.")
cloze("Die Bundesrepublik wurde am 23. ___ 1949 gegründet, die DDR am 7. ___ 1949.",
      [["Mai"], ["Oktober"]],
      "Beide Daten markieren die doppelte Staatsgründung. Die Bundesrepublik war als Provisorium gedacht, deshalb hieß ihre Verfassung „Grundgesetz“.")
cloze("Die deutsche Einheit wurde am 3. ___ des Jahres ___ vollzogen. Der Vertrag, der den Beitritt regelte, hieß ___vertrag.",
      [["Oktober"], ["1990"], ["Einigungs"]],
      "Der 3. Oktober ist seit 1990 Nationalfeiertag. Der Einigungsvertrag regelte Details des Beitritts.")
short("Wie heißt die Bewegung, die ab September 1989 in Leipzig wöchentlich nach den Friedensgebeten auf die Straße zog? „… demonstrationen“", ["Montagsdemonstrationen", "Montags", "Montag"],
      "Der Name kommt vom Wochentag. Aus wenigen hundert Teilnehmern wurden Zehntausende. Am 9. Oktober blieb die Staatsgewalt aus.", "Es ist ein Wochentag.")
tf("Die Friedliche Revolution in der DDR wurde nur durch Gorbatschow bewirkt, ohne eigene Handlungen der DDR-Bürger.", False,
   "Falsch. Die veränderte sowjetische Politik war eine Voraussetzung. Entscheidend waren aber Mut und Handeln der Menschen durch Flucht, Proteste und Bürgerbewegung.")
tf("Die erste frei gewählte Volkskammer 1990 hat die Mehrheit für einen schnellen Beitritt zur Bundesrepublik bestimmt.", True,
   "Richtig. Die „Allianz für Deutschland“ gewann am 18. März 1990. Sie wollte den raschen Weg zur Einheit über Art. 23 GG.")
match("Ordne die Thüringer Orte ihrer Bedeutung für die DDR-Geschichte zu.",
      [["Erfurt (Andreasstraße)", "Besetzung der Stasi-Bezirksverwaltung im Dezember 1989"], ["Jena", "Zentrum oppositioneller Gruppen, z. B. der Jenaer Friedensgemeinschaft"], ["Point Alpha (Rhön)", "ehemaliger Grenzstützpunkt an der innerdeutschen Grenze"]],
      "Lokale Lernorte verbinden regionale Geschichte mit den großen Entwicklungen. Point Alpha liegt an der Grenze zwischen Thüringen und Hessen.")
mc("Welche Folge hatte die Wiedervereinigung für das Land Thüringen?",
   ["Thüringen wurde 1990 als Land neu gegründet, mit Erfurt als Landeshauptstadt.", "Thüringen wurde aufgelöst.", "Thüringen wurde Teil Bayerns.", "Thüringen blieb Bezirk."], 0,
   "Die DDR hatte 1952 die Länder abgeschafft und durch Bezirke ersetzt. Mit dem Ländereinführungsgesetz wurden sie 1990 wiederhergestellt.")
mc("Welche Rolle spielen Erinnerungskulturen zur DDR-Geschichte heute?",
   ["Sie konkurrieren: Manche betonen Diktatur und Repression, andere Alltag und Biografien, und sie werden öffentlich diskutiert.", "Es gibt nur eine Sichtweise.", "Sie werden nicht diskutiert.", "Sie sind ohne Bedeutung."], 0,
   "Ziel einer reflektierten Geschichtskultur ist es, unterschiedliche Perspektiven zu prüfen und gegen Verklärung wie gegen Pauschalverurteilung zu schützen.")
mc("Was ist mit „Ostalgie“ gemeint?",
   ["eine nostalgische Erinnerung an Produkte und Alltag der DDR, die oft die Diktatur ausblendet", "ein Eisenbahnunternehmen", "eine Partei", "ein Gesetz"], 0,
   "Das Wort verbindet „Ost“ und „Nostalgie“. Es zeigt, wie Erinnerung selektiv sein kann.")
mc("Welche Entscheidung betrifft die Wiedervereinigung und die europäische Integration?",
   ["Das vereinte Deutschland blieb Mitglied von NATO und EG und erkannte die Oder-Neiße-Grenze an.", "Es trat aus der NATO aus.", "Es wurde neutral.", "Es trat dem Warschauer Pakt bei."], 0,
   "Die Einbindung nahm Sorgen der Nachbarn. Mit dem Vertrag von Maastricht (1992/93) entstand die Europäische Union.")
year("In welchem Jahr wurde das Grundgesetz der Bundesrepublik verkündet? Gib nur die Jahreszahl ein.", 1949,
     "Der Parlamentarische Rat unter Konrad Adenauer beschloss es, und am 23. Mai 1949 wurde es verkündet. Es zog Lehren aus Weimar, etwa durch die Unantastbarkeit der Menschenwürde (Art. 1).")
short("Wer war von 1949 bis 1963 der erste Bundeskanzler der Bundesrepublik? (Nachname)", ["Adenauer", "Konrad Adenauer"],
      "Adenauer (CDU) setzte auf Westbindung und Aussöhnung mit Frankreich. Er prägte die frühe Bundesrepublik („Kanzlerdemokratie“).", "Vorname: Konrad.")
short("Wie hieß der langjährige Staats- und Parteichef der DDR, der im Oktober 1989 zurücktreten musste? (Nachname)", ["Honecker", "Erich Honecker"],
      "Erich Honecker war seit 1971 Parteichef der SED. Im Oktober 1989 wurde er von seinen Genossen zum Rücktritt gedrängt.", "Vorname: Erich.")
free("Vergleiche das politische System der Bundesrepublik und der DDR nach drei Kriterien (z. B. Wahlen, Grundrechte, Umgang mit Opposition).",
     "Bundesrepublik: freie, geheime Wahlen mit mehreren Parteien, Grundrechte einklagbar durch unabhängige Gerichte, Opposition und Meinungsfreiheit (mit Grenzen wie dem Parteienverbot). "
     "DDR: Einheitsliste, Führungsanspruch der SED, Grundrechte nur formal, Überwachung und Verfolgung durch die Stasi, Repression von Opposition.",
     ["drei Kriterien", "beide Staaten verglichen"])
free("Erörtere, ob die Bezeichnung „Friedliche Revolution“ oder „Wende“ für die Ereignisse 1989/90 angemessener ist.",
     "Für „Friedliche Revolution“: Der Umbruch wurde von Bürgern erzwungen, das politische System wurde beseitigt, es blieb gewaltlos. Für „Wende“: der Begriff war zeitgenössisch, "
     "beschreibt aber eher einen Kurswechsel von oben und wurde von Krenz benutzt. Fazit: Die Debatte zeigt, wie Begriffe Geschichtsdeutungen transportieren.",
     ["Argumente für beide Begriffe", "begründetes Urteil"])
# <<< dtstaaten
# @@NEU@@


def main(out):
    pack = {"subject": "geschichte", "version": 1, "title": "Geschichte Klasse 7 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Geschichte Gymnasium Thüringen, Erprobungsfassung 2026 (Klassenstufen 7/8, 9, 10 und Qualifikationsphase 11/12, Wiederholung 5/6)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/geschichte.json")
