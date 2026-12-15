"""Erzeugt mathewelt/backend/mathewelt/packs/geschichte.json (Geschichte, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_geschichte.py mathewelt/backend/mathewelt/packs/geschichte.json

Grundlage ist der Lehrplan Geschichte Gymnasium Thüringen (Erprobungsfassung, Stand 14.08.2026), Abschnitt 2.2.2,
Lernbereiche I bis VII der Klassenstufen 7/8. Dazu kommen zwei Wiederholungsthemen aus Klasse 5/6 (Römer, Mittelalter;
das Mittelalter stand im alten Plan von 2012 noch in Klasse 7/8).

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


def main(out):
    pack = {"subject": "geschichte", "version": 1, "title": "Geschichte Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Geschichte Gymnasium Thüringen, Erprobungsfassung 2026 (Klassenstufen 7/8, Wiederholung 5/6)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/geschichte.json")
