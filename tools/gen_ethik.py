"""Erzeugt mathewelt/backend/mathewelt/packs/ethik.json (Ethik, Gymnasium Thüringen, Klasse 5 bis 12).

Aufruf: python tools/gen_ethik.py mathewelt/backend/mathewelt/packs/ethik.json

Grundlage ist der Lehrplan Ethik für den Erwerb der allgemeinen Hochschulreife (Thüringen, 2012), Abschnitt 2.2
(Klassenstufen 7/8) mit den vier Lernbereichen Ich, Ich und Wir, Wir und die Anderen, Die Welt und ich. Zwei Themen
aus Abschnitt 2.1 (Klassenstufen 5/6) stehen als Wiederholung dabei. Abschnitt 2.3 (Klassenstufen 9/10; der Lehrplan
beschreibt die Ziele am Ende von Klasse 10) ist in zehn Themen aufgeteilt: Zeit (Ich), Tod, Glücksethiken,
Menschenbilder, Pflicht- und Nutzenethik (Ich und Wir), Hinduismus und Buddhismus, chinesisches Denken, Menschenwürde
(Wir und die Anderen), Wahrheitssuche und Gerechtigkeit in der einen Welt (Die Welt und ich). Abschnitt 4 (Qualifikationsphase, Klassenstufen 11/12) ist in acht Themen zu den
vier Kantischen Fragen aufgeteilt (Erkenntnis, Argumentation, Freiheit, Demokratie, Ökonomie, Religionsphilosophie,
Anthropologie, Bio- und Technikethik).

Wissen und Begriffe werden mit mc/match/cloze/short abgefragt. Meinungsfragen gibt es nur als free (höchstens zwei je
Thema). Sie werden nicht als richtig oder falsch bewertet, sondern danach, ob die Meinung gut begründet ist.
Religionen werden sachlich und respektvoll dargestellt. Alle Texte sind für Lernorbit selbst geschrieben; Zitate nur
aus gemeinfreien Quellen.
"""
import json
import sys

T = []
cur = {"topic": None, "n": 0}


def topic(tid):
    cur["topic"], cur["n"] = tid, 0


def add(fmt, q, explain, hint="", **kw):
    cur["n"] += 1
    t = {"id": f"eth-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": fmt, "q": q}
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
    T.append({"id": f"eth-{cur['topic']}-{cur['n']:02d}", "topic": cur["topic"], "format": "free", "q": q,
              "model": pre + model, "criteria": ([MEINUNG] if meinung else []) + criteria})


W56 = "Wiederholung aus Klasse 5/6. Der Lehrplan baut in Klasse 7/8 darauf auf."
TOPICS = [
    {"id": "judentum_christentum", "name": "Judentum und Christentum", "grade": "5/6", "note": W56},
    {"id": "mythen", "name": "Mythen und Welterklärung", "grade": "5/6", "note": W56},
    {"id": "erwachsen", "name": "Erwachsenwerden: Freiheit und Verantwortung", "grade": "7/8"},
    {"id": "werte", "name": "Werte, Normen und Menschenrechte", "grade": "7/8"},
    {"id": "gewissen", "name": "Gewissen und Dilemma", "grade": "7/8"},
    {"id": "liebe", "name": "Liebe, Freundschaft und Partnerschaft", "grade": "7/8"},
    {"id": "konflikte", "name": "Konflikte und Konfliktlösung", "grade": "7/8"},
    {"id": "islam", "name": "Der Islam", "grade": "7/8"},
    {"id": "religionen", "name": "Judentum, Christentum und Islam im Vergleich", "grade": "7/8"},
    {"id": "technik", "name": "Mensch, Natur und Technik", "grade": "7/8"},
    {"id": "umweltethik", "name": "Umweltethik und Verantwortung für die Natur", "grade": "7/8"},
    {"id": "vorurteile", "name": "Wahrnehmung, Urteile und Vorurteile", "grade": "7/8"},
    {"id": "entscheidungen", "name": "Entscheidungen treffen: von Gewohnheit bis Gewissensfrage", "grade": "7/8"},
    {"id": "zeit", "name": "Zeit, Tradition und Fortschritt", "grade": "9/10"},
    {"id": "tod", "name": "Sterben, Tod und Trauer", "grade": "9/10", "sensitive": True,
     "note": "Sensibles Thema (Tod, Trauer, Sterbehilfe, Organspende). Erst einschalten, wenn es im Unterricht dran war oder ihr darüber gesprochen habt."},
    {"id": "glueck", "name": "Glück und Tugend: antike Glücksethiken", "grade": "9/10"},
    {"id": "pflicht_nutzen", "name": "Pflicht und Nutzen: Kant und der Utilitarismus", "grade": "9/10"},
    {"id": "menschenbilder", "name": "Menschenbilder und Gesellschaftsmodelle", "grade": "9/10"},
    {"id": "hinduismus_buddhismus", "name": "Hinduismus und Buddhismus", "grade": "9/10"},
    {"id": "china_denken", "name": "Chinesisches Denken und Gemeinsamkeiten der Religionen", "grade": "9/10"},
    {"id": "menschenwuerde", "name": "Menschenwürde, Menschenrechte und Begründungen der Ethik", "grade": "9/10"},
    {"id": "wahrheit", "name": "Suche nach Wahrheit: Vorsokratiker und Sokrates", "grade": "9/10"},
    {"id": "gerechtigkeit", "name": "Gerechtigkeit in der einen Welt", "grade": "9/10"},
]

# ------------------------------------------------------------------ Judentum und Christentum (5/6)
topic("judentum_christentum")
mc("Wer gilt im Judentum als Stammvater des Volkes Israel?", ["Abraham", "Mose", "David", "Paulus"], 0,
   "Abraham folgte nach der Erzählung der Bibel dem Ruf Gottes und zog aus Ur in das Land Kanaan. Er gilt als Stammvater.",
   "Er wird auch im Christentum und im Islam verehrt.")
mc("Wer führte nach der Bibel die Israeliten aus der Sklaverei in Ägypten?", ["Mose", "Abraham", "Noah", "Salomo"], 0,
   "Der Auszug aus Ägypten (Exodus) unter Mose ist eine der wichtigsten Geschichten des Judentums. Daran erinnert das Pessachfest.")
mc("Auf welchem Berg empfing Mose nach der Bibel die Zehn Gebote?", ["Sinai", "Ararat", "Golgatha", "Olymp"], 0,
   "Nach dem Buch Exodus erhielt Mose die Gebote auf dem Berg Sinai, auf zwei Steintafeln.")
short("Wie heißen die fünf Bücher Mose im Judentum?", ["Tora", "Thora", "die Tora", "Torah"],
      "Die Tora (Weisung) ist der wichtigste Teil der jüdischen Bibel. Im Gottesdienst wird aus einer handgeschriebenen Torarolle gelesen.")
mc("Wie heißt das jüdische Gotteshaus?", ["Synagoge", "Moschee", "Tempel von Delphi", "Kathedrale"], 0,
   "Synagoge kommt aus dem Griechischen und bedeutet „Versammlung“. Dort wird gebetet, gelernt und aus der Tora gelesen.")
mc("Welcher Tag ist der wöchentliche Ruhetag im Judentum?", ["der Sabbat (Schabbat)", "der Sonntag", "der Freitag", "der Montag"], 0,
   "Der Sabbat beginnt am Freitagabend und endet am Samstagabend. Er erinnert an den Ruhetag Gottes nach der Schöpfung.")
match("Ordne jedes Fest seinem Anlass zu.",
      [["Pessach", "Erinnerung an den Auszug aus Ägypten"], ["Weihnachten", "Geburt Jesu"],
       ["Ostern", "Auferstehung Jesu"], ["Pfingsten", "Sendung des Heiligen Geistes"],
       ["Jom Kippur", "Versöhnungstag mit Fasten"]],
      "Pessach und Jom Kippur sind jüdische Feste, Weihnachten, Ostern und Pfingsten christliche.")
mc("Wo wurde Jesus nach den Evangelien geboren?", ["in Bethlehem", "in Rom", "in Mekka", "in Athen"], 0,
   "Nach den Evangelien von Lukas und Matthäus wurde Jesus in Bethlehem geboren. Aufgewachsen ist er in Nazareth.")
mc("Welcher Religion gehörte Jesus von Nazareth selbst an?", ["dem Judentum", "dem Islam", "dem Buddhismus", "keiner Religion"], 0,
   "Jesus war Jude. Er betete in der Synagoge und kannte die jüdischen Schriften. Das Christentum ist aus dem Judentum hervorgegangen.")
tf("Das Christentum hat seine Wurzeln im Judentum.", True,
   "Richtig. Jesus und seine ersten Anhänger waren Juden. Die jüdische Bibel bildet als Altes Testament den ersten Teil der christlichen Bibel.")
cloze("Die christliche Bibel besteht aus zwei Teilen: dem ___ Testament und dem ___ Testament.", [["Alten"], ["Neuen"]],
      "Das Alte Testament entspricht weitgehend der jüdischen Bibel. Das Neue Testament erzählt von Jesus und den ersten Christen.",
      exact=True)
mc("Wie viele Evangelien stehen im Neuen Testament?", ["vier", "zwei", "zwölf", "zehn"], 0,
   "Die vier Evangelien heißen nach Matthäus, Markus, Lukas und Johannes. Sie erzählen vom Leben und von der Botschaft Jesu.")
multi("Welche Namen gehören zu den vier Evangelien?", ["Matthäus", "Markus", "Lukas", "Johannes", "Mose", "Abraham"], [0, 1, 2, 3],
      "Mose und Abraham sind Personen aus dem Alten Testament.")
short("Wie nennt man eine bildhafte Geschichte, mit der Jesus etwas über Gott und die Menschen erklärt?",
      ["Gleichnis", "das Gleichnis", "Gleichnisse", "Parabel"],
      "Gleichnisse vergleichen etwas Alltägliches (Saat, Schaf, Münze) mit etwas Größerem. Man muss den übertragenen Sinn erschließen.")
mc("Worum geht es im Gleichnis vom barmherzigen Samariter?", ["Jeder Mensch in Not ist mein Nächster, auch ein Fremder.",
   "Man soll sein Geld gut anlegen.", "Man soll nur seinen Freunden helfen.", "Reisen ist gefährlich."], 0,
   "Ein Fremder aus Samarien hilft einem Verletzten, an dem andere vorbeigegangen sind. Nächstenliebe kennt keine Grenzen.")
mc("Was zeigt das Gleichnis vom verlorenen Sohn?", ["Gott vergibt und nimmt den Menschen, der umkehrt, wieder auf.",
   "Man soll nie von zu Hause weggehen.", "Der ältere Sohn bekommt immer mehr.", "Arbeit ist wichtiger als Familie."], 0,
   "Der Vater feiert, als sein Sohn reumütig heimkehrt. Das Bild steht für die Vergebung Gottes.")
short("Nenne das wichtigste Gebot, das Jesus aus der jüdischen Tora zitiert: „Du sollst deinen ___ lieben wie dich selbst.“",
      ["Nächsten", "den Nächsten"],
      "Das Gebot der Nächstenliebe steht schon im 3. Buch Mose (Levitikus 19,18). Jesus stellt es neben die Liebe zu Gott.")
mc("Wie lautet die Goldene Regel in ihrer bekannten deutschen Kurzform?",
   ["Was du nicht willst, dass man dir tu, das füg auch keinem andern zu.", "Wie du mir, so ich dir.",
    "Jeder ist sich selbst der Nächste.", "Der Klügere gibt nach."], 0,
   "Die Goldene Regel fordert, andere so zu behandeln, wie man selbst behandelt werden möchte. Es gibt sie in fast allen Religionen.")
tf("Die Goldene Regel kommt nur im Christentum vor.", False,
   "Falsch. Ähnliche Regeln finden sich im Judentum, Islam, Buddhismus, Konfuzianismus und in der Philosophie.")
match("Ordne jede Person ihrer Geschichte zu.",
      [["Noah", "baut die Arche vor der Sintflut"], ["David", "besiegt als Hirtenjunge den Riesen Goliat"],
       ["Mose", "führt das Volk aus Ägypten"], ["Josef", "wird von seinen Brüdern verkauft und später Verwalter in Ägypten"],
       ["Abraham", "verlässt auf Gottes Ruf seine Heimat"]],
      "Diese Geschichten stehen im Alten Testament und sind Teil der jüdischen und der christlichen Bibel.")
mc("Welches Symbol ist typisch für das Christentum?", ["das Kreuz", "der Davidstern", "der Halbmond", "das Rad der Lehre"], 0,
   "Das Kreuz erinnert an den Tod Jesu und an seine Auferstehung. Der Davidstern ist ein Symbol des Judentums.")
match("Ordne jedes Symbol seiner Religion zu.", [["Davidstern", "Judentum"], ["Kreuz", "Christentum"]],
      "Auch der siebenarmige Leuchter (Menora) ist ein altes Symbol des Judentums. Für das Christentum steht oft auch der Fisch.")
short("Wie heißt der siebenarmige Leuchter, ein altes Symbol des Judentums?", ["Menora", "Menorah", "die Menora"],
      "Die Menora stand im Tempel in Jerusalem. Heute ist sie im Wappen des Staates Israel zu sehen.")
mc("Was bedeutet „Monotheismus“?", ["Glaube an einen einzigen Gott", "Glaube an viele Götter", "Glaube an keinen Gott",
   "Glaube an Naturgeister"], 0, "monos = allein, theos = Gott. Judentum, Christentum und Islam sind monotheistische Religionen.")
mc("Wie nennt man die zwölf engsten Begleiter Jesu?", ["Apostel oder Jünger", "Propheten", "Rabbiner", "Pharisäer"], 0,
   "Jesus berief nach den Evangelien zwölf Jünger, darunter Petrus. Sie werden auch Apostel (Gesandte) genannt.")
mc("Wer verbreitete das Christentum durch seine Reisen und Briefe besonders weit über Israel hinaus?",
   ["Paulus", "Mose", "Salomo", "Noah"], 0,
   "Paulus reiste durch Kleinasien und Griechenland und gründete Gemeinden. Seine Briefe stehen im Neuen Testament.")
order("Ordne die Personen in der Reihenfolge, in der sie in der Bibel auftreten.", ["Abraham", "Mose", "David", "Jesus"],
      "Abraham ist der Stammvater, Mose führt aus Ägypten, David wird König in Israel, viel später lebt Jesus.")
order("Ordne die Stationen aus dem Leben Jesu nach den Evangelien.", ["Geburt in Bethlehem", "Taufe im Jordan",
      "Predigen und Heilen in Galiläa", "Einzug in Jerusalem", "Kreuzigung", "Auferstehung (Ostern)"],
      "Die Evangelien erzählen den Weg Jesu von Galiläa bis nach Jerusalem, wo er gekreuzigt wurde.")
mc("Was ist die Bergpredigt?", ["eine Rede Jesu mit wichtigen Lehren, z. B. zur Feindesliebe", "ein jüdisches Fest",
   "ein Gebet, das auf Bergen gesprochen wird", "das erste Buch der Bibel"], 0,
   "In der Bergpredigt (Matthäus 5–7) stehen die Seligpreisungen, das Vaterunser und die Aufforderung, auch die Feinde zu lieben.")
short("Wie heißt das Gebet, das Jesus seine Jünger nach den Evangelien lehrte?", ["Vaterunser", "Vater unser", "das Vaterunser"],
      "Es beginnt mit „Vater unser im Himmel“. Christen aller Konfessionen beten es.")
mc("Was bedeutet das christliche Fest Ostern?", ["Christen feiern die Auferstehung Jesu.", "Christen feiern die Geburt Jesu.",
   "Christen feiern das Erntedankfest.", "Christen feiern den Auszug aus Ägypten."], 0,
   "Ostern ist das wichtigste Fest im Christentum. Karfreitag erinnert an den Tod Jesu, Ostersonntag an die Auferstehung.")
tf("Das christliche Abendmahl hat seinen Ursprung in einem Mahl, das Jesus mit seinen Jüngern zur Zeit des Pessachfestes feierte.", True,
   "Richtig. Nach den Evangelien feierte Jesus das letzte Abendmahl in Jerusalem in der Zeit des Pessachfestes.")
mc("Welcher Wochentag ist für die meisten Christen der Feiertag?", ["Sonntag", "Samstag", "Freitag", "Mittwoch"], 0,
   "Christen feiern am Sonntag die Auferstehung Jesu, die nach den Evangelien am ersten Tag der Woche geschah.")
cloze("Der jüdische Ruhetag heißt ___, das jüdische Gotteshaus heißt ___.", [["Sabbat", "Schabbat", "Shabbat"], ["Synagoge"]],
      "Am Sabbat ruht die Arbeit. In der Synagoge versammelt sich die Gemeinde.")
mc("Wie heißt ein jüdischer Gelehrter und Lehrer, der eine Gemeinde leitet?", ["Rabbiner", "Pfarrer", "Imam", "Mönch"], 0,
   "Rabbi bedeutet „mein Lehrer“. Auch Jesus wurde von seinen Jüngern so angeredet.")
mc("Was bedeutet „koscher“?", ["nach den jüdischen Speisegesetzen erlaubt", "besonders teuer", "aus dem Ausland",
   "vegetarisch"], 0, "Die Tora legt fest, welche Speisen erlaubt sind. Zum Beispiel ist Schweinefleisch nicht koscher.")
tf("Die Zehn Gebote gehören zum Judentum und zum Christentum.", True,
   "Richtig. Sie stehen im Alten Testament (2. Buch Mose und 5. Buch Mose) und gelten in beiden Religionen als wichtige Weisungen.")
multi("Welche dieser Weisungen gehören zu den Zehn Geboten?", ["Du sollst nicht töten.", "Du sollst nicht stehlen.",
      "Du sollst Vater und Mutter ehren.", "Du sollst jeden Tag Sport treiben.", "Du sollst immer pünktlich sein."], [0, 1, 2],
      "Die Zehn Gebote regeln das Verhältnis zu Gott und das Zusammenleben der Menschen.")
mc("Welches der Zehn Gebote findet sich auch heute als Regel im Strafgesetzbuch wieder?",
   ["Du sollst nicht stehlen.", "Du sollst den Feiertag heiligen.", "Du sollst keine anderen Götter neben mir haben.",
    "Du sollst dir kein Bildnis machen."], 0,
   "Diebstahl ist strafbar. Die Gebote über Gott und den Feiertag sind dagegen religiöse Regeln, die der Staat nicht vorschreibt.",
   "Der Staat schützt Religionsfreiheit, er schreibt keinen Glauben vor.")
match("Ordne jede religiöse Feier ihrer Erklärung zu.",
      [["Taufe", "Aufnahme in die christliche Gemeinschaft mit Wasser"], ["Bar Mizwa", "Feier, mit der ein jüdischer Junge mit 13 religiös mündig wird"],
       ["Konfirmation", "evangelische Feier, bei der Jugendliche ihre Taufe bestätigen"],
       ["Kommunion", "katholische Feier, bei der Kinder zum ersten Mal am Abendmahl teilnehmen"]],
      "Für jüdische Mädchen gibt es die Bat Mizwa, meist mit 12 Jahren.")
mc("In welcher Sprache wurde der größte Teil des Alten Testaments ursprünglich geschrieben?", ["Hebräisch", "Latein", "Englisch",
   "Arabisch"], 0, "Die jüdische Bibel ist hebräisch (mit wenigen aramäischen Teilen). Das Neue Testament wurde auf Griechisch geschrieben.")
mc("In welcher Sprache wurde das Neue Testament ursprünglich geschrieben?", ["Griechisch", "Deutsch", "Hebräisch", "Latein"], 0,
   "Griechisch war damals im östlichen Mittelmeerraum eine weit verbreitete Verkehrssprache.")
tf("Martin Luther übersetzte die Bibel ins Deutsche, unter anderem auf der Wartburg bei Eisenach.", True,
   "Richtig. Luther übersetzte 1521/22 auf der Wartburg das Neue Testament. Die Wartburg liegt in Thüringen.")
mc("Wie heißt der Mensch, der in Bräuchen wie dem Martinsfest an das Teilen erinnert?", ["Martin von Tours", "Martin Luther",
   "Nikolaus Kopernikus", "Karl der Große"], 0,
   "Der heilige Martin teilte nach der Legende seinen Mantel mit einem frierenden Bettler. Daran erinnern die Laternenumzüge im November.")
match("Ordne jeden Brauch seinem christlichen Hintergrund zu.",
      [["Adventskranz", "Vorbereitung auf Weihnachten"], ["Ostereier", "Zeichen für neues Leben und Auferstehung"],
       ["Martinsumzug", "Erinnerung an das Teilen eines Mantels"], ["Fastenzeit", "40 Tage Vorbereitung auf Ostern"]],
      "Viele Bräuche in Deutschland haben christliche Wurzeln, auch wenn nicht alle, die sie feiern, gläubig sind.")
tf("Auch Menschen, die nicht religiös sind, feiern in Deutschland oft Feste mit christlichem Ursprung, z. B. Weihnachten.", True,
   "Richtig. Religion hat unsere Kultur, den Kalender und viele Bräuche geprägt.")
mc("Was ist die Tora für Jüdinnen und Juden?", ["die heilige Schrift mit den Weisungen Gottes", "ein Gebetsraum",
   "ein Festessen", "ein Musikinstrument"], 0, "Die Tora wird mit großer Ehrfurcht behandelt und im Gottesdienst vorgelesen.")
mc("Welche Stadt ist für Juden und Christen besonders heilig?", ["Jerusalem", "Rom", "Kairo", "Berlin"], 0,
   "In Jerusalem stand der jüdische Tempel, an dessen Rest (Westmauer, auch Klagemauer) heute gebetet wird. Dort wurde auch Jesus gekreuzigt.")
free("Welches der Zehn Gebote hältst du für unser Zusammenleben heute am wichtigsten? Begründe deine Wahl.",
     "Für mich ist „Du sollst nicht stehlen“ besonders wichtig. Wenn man nicht darauf vertrauen kann, dass das Eigentum sicher ist, "
     "misstrauen sich alle. Das Gebot schützt also das Vertrauen zwischen Menschen.",
     ["Ein Gebot ist genannt.", "Mindestens ein Grund ist angegeben.", "Ein Bezug zum heutigen Zusammenleben ist hergestellt."])

# ------------------------------------------------------------------ Mythen und Welterklärung (5/6)
topic("mythen")
mc("Was ist ein Mythos?", ["eine alte Erzählung, die mit Göttern und Helden die Welt erklärt", "ein wissenschaftliches Experiment",
   "ein Zeitungsbericht", "ein Gesetz"], 0,
   "Mythen erklären zum Beispiel, wie die Welt entstanden ist, warum es Gewitter gibt oder woher das Böse kommt.")
mc("Was bedeutet das griechische Wort „mythos“ ursprünglich?", ["Wort, Erzählung", "Lüge", "Wahrheit durch Messung", "Gott"], 0,
   "Ein Mythos ist eine überlieferte Erzählung. Das Gegenstück ist der „logos“, die vernünftige, begründete Rede.")
cloze("Der Weg vom ___ zum ___ beschreibt, wie die Menschen begannen, die Welt nicht mehr mit Göttergeschichten, sondern mit "
      "Vernunft und Beobachtung zu erklären.", [["Mythos"], ["Logos"]],
      "Diese Wende begann bei griechischen Denkern im 6. Jahrhundert v. Chr.")
mc("Welcher Titan brachte den Menschen nach dem griechischen Mythos das Feuer?", ["Prometheus", "Zeus", "Herakles", "Odysseus"], 0,
   "Prometheus stahl das Feuer von den Göttern. Zeus bestrafte ihn hart: Er wurde an einen Felsen gekettet.")
mc("Wofür steht das Feuer im Prometheus-Mythos im übertragenen Sinn?", ["für Wissen, Technik und Fortschritt",
   "für Langeweile", "für das Wetter", "für die Liebe"], 0,
   "Mit dem Feuer können die Menschen kochen, Metall schmieden und Neues erfinden. Der Mythos fragt auch, ob der Mensch damit verantwortungsvoll umgeht.")
mc("Was erklärt der Mythos von der Büchse der Pandora?", ["warum es Übel und Leid in der Welt gibt", "wie das Feuer entstand",
   "warum das Meer salzig ist", "wie man Krankheiten heilt"], 0,
   "Pandora öffnet ein Gefäß, aus dem alle Übel entweichen. Nur die Hoffnung bleibt darin zurück.")
short("Was blieb nach dem Mythos als Einziges in der Büchse der Pandora zurück?", ["Hoffnung", "die Hoffnung"],
      "Der Mythos lässt offen, ob die Hoffnung ein Trost für die Menschen ist oder selbst eine Art Übel.")
mc("Warum stürzte Ikarus nach dem griechischen Mythos ins Meer?", ["Er flog zu nah an die Sonne, und das Wachs seiner Flügel schmolz.",
   "Er wurde von einem Adler angegriffen.", "Ein Sturm zerstörte seine Flügel.", "Sein Vater ließ ihn los."], 0,
   "Ikarus missachtete die Warnung seines Vaters Dädalus. Der Mythos warnt vor Übermut und Selbstüberschätzung.")
match("Ordne jeder Figur aus der griechischen Mythologie ihre Geschichte zu.",
      [["Sisyphos", "muss ewig einen Stein einen Berg hinaufrollen"], ["Narziss", "verliebt sich in sein eigenes Spiegelbild"],
       ["Ikarus", "fliegt mit Flügeln aus Wachs zu hoch"], ["Prometheus", "bringt den Menschen das Feuer"],
       ["Pandora", "öffnet ein Gefäß voller Übel"]],
      "Viele Wörter kommen von diesen Mythen: eine Sisyphusarbeit, narzisstisch, die Büchse der Pandora.")
mc("Was ist eine „Sisyphusarbeit“?", ["eine mühsame Arbeit, die nie fertig wird", "eine besonders schnelle Arbeit",
   "eine Arbeit im Garten", "eine gut bezahlte Arbeit"], 0,
   "Sisyphos rollt einen Stein den Berg hinauf, der immer wieder herunterrollt.")
match("Ordne die griechischen Götter ihrem Bereich zu.",
      [["Zeus", "Göttervater, Himmel und Blitz"], ["Poseidon", "Meer"], ["Hades", "Unterwelt"], ["Athene", "Weisheit"],
       ["Aphrodite", "Liebe und Schönheit"]],
      "Die griechischen Götter wohnten nach dem Mythos auf dem Olymp (außer Hades in der Unterwelt).")
mc("Auf welchem Berg wohnten nach dem Mythos die griechischen Götter?", ["Olymp", "Sinai", "Vesuv", "Brocken"], 0,
   "Der Olymp ist der höchste Berg Griechenlands. Die Götter dort heißen auch die Olympier.")
mc("Wie nannten die Griechen den ungeordneten Urzustand, aus dem nach ihrem Mythos die Welt entstand?", ["Chaos", "Kosmos",
   "Atlas", "Logos"], 0, "Aus dem Chaos entstand nach dem Dichter Hesiod zuerst Gaia, die Erde. Kosmos bedeutet dagegen geordnete Welt.")
match("Ordne jeden Begriff seiner Bedeutung zu.", [["Chaos", "Unordnung, Urzustand"], ["Kosmos", "geordnete Welt"],
      ["Gaia", "Mutter Erde"]], "Wir sprechen heute noch von Chaos, Kosmos und Kosmetik (von „schmücken, ordnen“).")
mc("Wie heißt in der nordischen Mythologie der riesige Weltenbaum, der alle Welten verbindet?", ["Yggdrasil", "Walhall", "Midgard",
   "Asgard"], 0, "Yggdrasil ist eine gewaltige Esche. Midgard ist die Welt der Menschen, Asgard die der Götter.")
mc("Welcher nordische Gott schleudert nach dem Mythos mit seinem Hammer Blitze?", ["Thor", "Odin", "Loki", "Baldur"], 0,
   "Mit Thors Hammer erklärten sich die Menschen Donner und Blitz. Nach Thor ist der Donnerstag benannt.")
match("Ordne die Wochentage den Göttern zu, nach denen sie benannt sind.",
      [["Donnerstag", "Donar oder Thor, Gott des Donners"], ["Freitag", "Frigg oder Freya, Göttin"],
       ["Dienstag", "Tiu oder Tyr, Gott des Rechts und Kampfes"]],
      "Unsere Wochentage zeigen bis heute die Spuren alter Götter. Mittwoch bedeutet dagegen einfach Mitte der Woche.")
mc("Welcher ägyptische Gott wurde als Sonnengott verehrt, der jeden Tag mit seiner Barke über den Himmel fährt?",
   ["Re (Ra)", "Anubis", "Osiris", "Thot"], 0,
   "Die Ägypter erklärten sich mit Re den Lauf der Sonne über den Himmel und ihr Verschwinden in der Nacht.")
mc("Was erklärten viele Mythen mit dem Zorn der Götter?", ["Naturereignisse wie Gewitter, Überschwemmungen oder Dürren",
   "die Rechenregeln", "die Uhrzeit", "die Grammatik"], 0,
   "Ohne naturwissenschaftliches Wissen suchten die Menschen Erklärungen in übernatürlichen Mächten.")
tf("Eine Flutgeschichte wie die Sintflut gibt es nicht nur in der Bibel, sondern zum Beispiel auch im babylonischen Gilgamesch-Epos.", True,
   "Richtig. In vielen Kulturen gibt es Erzählungen von einer großen Flut. Das Gilgamesch-Epos ist eine der ältesten Dichtungen der Welt.")
mc("Welcher griechische Denker gilt als einer der ersten Philosophen, weil er den Ursprung der Welt nicht durch Götter, sondern durch einen Urstoff (das Wasser) erklären wollte?",
   ["Thales von Milet", "Homer", "Zeus", "Herodot"], 0,
   "Thales lebte um 600 v. Chr. Seine Antwort war falsch, aber seine Frage nach einem natürlichen Ursprung war neu.")
tf("Mythen sind einfach nur falsch und für uns heute wertlos.", False,
   "Falsch. Mythen erklären die Natur nicht wissenschaftlich, aber sie erzählen viel über Menschen: über Mut, Übermut, Schuld, Liebe und Hoffnung.")
mc("Was bedeutet es, dass Mythen eine „gleichnishafte“ (bildhafte) Sprache verwenden?",
   ["Die Geschichten haben neben dem wörtlichen auch einen übertragenen Sinn.", "Die Geschichten sind gereimt.",
    "Die Geschichten sind immer lustig.", "Die Geschichten haben keine Handlung."], 0,
   "Ikarus' Sturz ist zum Beispiel ein Bild für die Folgen von Übermut.")
match("Ordne jedem Mythos seine Botschaft im übertragenen Sinn zu.",
      [["Ikarus", "Übermut führt zum Absturz."], ["Narziss", "Wer nur sich selbst liebt, verliert den Kontakt zur Welt."],
       ["Prometheus", "Wissen und Technik bringen Fortschritt, aber auch Gefahren."],
       ["Pandora", "Neugier kann Unheil bringen, doch die Hoffnung bleibt."]],
      "Mythen helfen, über menschliche Grundfragen nachzudenken.")
mc("Welches Weltbild hatte die Erde im Mittelpunkt, um den sich Sonne und Planeten drehen?", ["das geozentrische Weltbild",
   "das heliozentrische Weltbild", "das Urknall-Modell", "die Evolutionstheorie"], 0,
   "geo = Erde. Dieses Bild vertrat zum Beispiel Ptolemäus in der Antike. Es galt in Europa bis in die frühe Neuzeit.")
mc("Wer vertrat im 16. Jahrhundert das heliozentrische Weltbild mit der Sonne im Mittelpunkt?", ["Nikolaus Kopernikus",
   "Ptolemäus", "Homer", "Thales"], 0, "helios = Sonne. Galileo Galilei und Johannes Kepler unterstützten später diese Sicht.")
order("Ordne die Welterklärungen in die zeitliche Reihenfolge ihres Aufkommens.", ["Schöpfungsmythen der frühen Kulturen",
      "Thales sucht einen natürlichen Urstoff", "geozentrisches Weltbild des Ptolemäus", "heliozentrisches Weltbild des Kopernikus",
      "Urknall-Theorie"],
      "Die Erklärungen wurden mit der Zeit immer stärker durch Beobachtung und Messung geprüft.")
mc("Wie erklärt die heutige Naturwissenschaft die Entstehung des Weltalls?", ["mit dem Urknall vor etwa 13,8 Milliarden Jahren",
   "mit einem Weltenbaum", "mit einem Riesen, der getötet wurde", "gar nicht"], 0,
   "Die Urknall-Theorie stützt sich auf Messungen, etwa die Ausdehnung des Weltalls. Auch sie ist ein Denkmodell, das überprüft wird.")
tf("Auch wissenschaftliche Theorien sind Denkmodelle, die durch neue Beobachtungen verbessert oder widerlegt werden können.", True,
   "Richtig. Anders als ein Mythos wird eine Theorie gezielt überprüft. Sie gilt, solange sie nicht widerlegt ist.")
match("Ordne jede Erklärung ihrer Art zu.",
      [["Der Donner kommt vom Hammer eines Gottes.", "mythische Erklärung"],
       ["Der Donner entsteht, weil sich die Luft beim Blitz schlagartig ausdehnt.", "naturwissenschaftliche Erklärung"]],
      "Die naturwissenschaftliche Erklärung kann man mit Messungen überprüfen.")
multi("Welche Merkmale haben Mythen meist?", ["Götter, Helden oder übernatürliche Wesen treten auf", "sie wurden lange mündlich überliefert",
      "sie erklären Grundfragen der Welt und des Menschen", "sie wurden in einem Labor überprüft", "sie haben einen genau bekannten Autor"],
      [0, 1, 2], "Mythen stammen meist aus früher Zeit und wurden über Generationen weitererzählt.")
cloze("Wer an die Grenzen des Erlaubten geht, wie Ikarus, zeigt ___. Die alten Griechen nannten diese Überheblichkeit „Hybris“.",
      [["Übermut", "Hochmut", "Überheblichkeit"]], "Hybris wurde in den Mythen meist von den Göttern bestraft.")
mc("Welcher Sänger stieg nach dem griechischen Mythos in die Unterwelt, um seine verstorbene Frau Eurydike zurückzuholen?",
   ["Orpheus", "Odysseus", "Achilles", "Perseus"], 0,
   "Orpheus durfte sie mitnehmen, wenn er sich nicht umdrehte. Er drehte sich doch um und verlor sie für immer.")
mc("Welcher Held aus der griechischen Sage brauchte zehn Jahre für seine Heimreise nach Ithaka?", ["Odysseus", "Herakles",
   "Ikarus", "Theseus"], 0, "Die Irrfahrten des Odysseus erzählt Homer in der Odyssee. Daher sagen wir heute „eine Odyssee“ für eine lange Irrfahrt.")
mc("Wie nennt man eine Erzählung, die erklärt, wie die Welt und die Menschen entstanden sind?", ["Schöpfungsmythos", "Fabel",
   "Krimi", "Märchen"], 0, "Fast alle Kulturen haben Schöpfungsmythen. Auch die Bibel beginnt mit einer Schöpfungserzählung.")
tf("Die Schöpfungserzählung am Anfang der Bibel beschreibt die Erschaffung der Welt in sieben Tagen, wobei Gott am siebten Tag ruht.", True,
   "Richtig. Daran knüpft der Ruhetag (Sabbat bzw. Sonntag) an. Viele Gläubige verstehen die Erzählung als Glaubensaussage, nicht als Naturbericht.")
mc("Wie heißt in der griechischen Sage das Ungeheuer mit Stierkopf im Labyrinth von Kreta?", ["Minotauros", "Zyklop", "Medusa",
   "Hydra"], 0, "Theseus besiegte den Minotauros und fand mit dem Faden der Ariadne aus dem Labyrinth heraus.")
short("Welcher Mythos erklärt mit einem Turmbau, warum die Menschen verschiedene Sprachen sprechen?", ["Turmbau zu Babel",
      "Babel", "der Turmbau zu Babel", "Turm zu Babel", "Babylonischer Turm"],
      "In der Bibel wollen die Menschen einen Turm bis zum Himmel bauen. Gott verwirrt ihre Sprache, sodass sie sich nicht mehr verstehen.")
mc("Was ist ein Gedankenexperiment?", ["ein Experiment, das man nur im Kopf durchspielt, um eine Frage zu klären",
   "ein Experiment mit Chemikalien", "ein Experiment, das immer misslingt", "ein Traum in der Nacht"], 0,
   "Zum Beispiel: Was wäre, wenn die Menschen das Feuer nie bekommen hätten? Philosophen nutzen solche Experimente oft.")
mc("Woran erkennt man am ehesten, dass eine Erklärung ein Mythos und keine wissenschaftliche Theorie ist?",
   ["Sie wird mit übernatürlichen Wesen begründet und lässt sich nicht durch Messungen prüfen.", "Sie ist sehr kurz.",
    "Sie ist auf Deutsch geschrieben.", "Sie kommt in einem Buch vor."], 0,
   "Die Wissenschaft erklärt mit Naturgesetzen und überprüfbaren Beobachtungen.")
cloze("Die Welt der Menschen heißt in der nordischen Mythologie ___, die Welt der Götter ___.", [["Midgard"], ["Asgard"]],
      "Beide Welten hängen am Weltenbaum Yggdrasil.")
tf("Die Erzählung vom Ikarus kann man auch als Warnung vor zu viel Vertrauen in die Technik verstehen.", True,
   "Richtig. Dädalus baut die Flügel, aber ihre Grenzen werden missachtet. Das Thema ist bis heute aktuell.")
mc("Welcher Gegenstand ist nach einem bekannten Mythos ein Grund für den Trojanischen Krieg?", ["ein goldener Apfel",
   "ein Ring", "ein Schwert", "ein Buch"], 0,
   "Der „Zankapfel“ mit der Aufschrift „Der Schönsten“ führte zum Streit der Göttinnen. Daher kommt unser Wort Zankapfel.")
match("Ordne jede Redewendung dem Mythos zu, aus dem sie stammt.",
      [["Achillesferse", "Held, der nur an einer Stelle verwundbar war"], ["Zankapfel", "goldener Apfel als Streitgrund"],
       ["Odyssee", "lange Irrfahrt eines Helden"], ["Ariadnefaden", "Faden, der aus dem Labyrinth hilft"]],
      "Unsere Sprache ist voll von Bildern aus alten Mythen.")
mc("Was bedeutet „Achillesferse“ heute?", ["eine Schwachstelle", "ein Fußballtrick", "eine Krankheit", "eine besondere Stärke"], 0,
   "Achilles war fast unverwundbar, nur an der Ferse nicht. Dort traf ihn ein Pfeil.")
order("Ordne die Handlung des Ikarus-Mythos.", ["Dädalus und Ikarus sind auf Kreta gefangen.", "Dädalus baut Flügel aus Federn und Wachs.",
      "Er warnt Ikarus, nicht zu hoch zu fliegen.", "Ikarus fliegt zu nah an die Sonne.", "Das Wachs schmilzt und Ikarus stürzt ins Meer."],
      "Die Warnung des Vaters ist der Wendepunkt: Ikarus missachtet sie aus Übermut.")
free("Erfinde einen kurzen eigenen Mythos (drei bis fünf Sätze), der erklärt, warum es Regenbögen gibt.",
     "Die Göttin der Farben stritt einst mit dem Gott des Regens. Als sie sich versöhnten, malte sie zum Zeichen des Friedens "
     "einen bunten Bogen an den Himmel. Seitdem erscheint nach jedem Regen der Regenbogen, damit die Menschen sich an die Versöhnung erinnern.",
     ["Ein übernatürliches Wesen oder eine Erklärung jenseits der Naturwissenschaft kommt vor.", "Die Geschichte erklärt den Regenbogen.",
      "Drei bis fünf zusammenhängende Sätze."], meinung=False)
mc("Welche Frage beantworten Schöpfungsmythen und die Naturwissenschaft beide, wenn auch auf ganz verschiedene Weise?",
   ["Wie ist die Welt entstanden?", "Wie spät ist es?", "Wie schreibt man richtig?", "Wer gewinnt das nächste Spiel?"], 0,
   "Mythen antworten mit Erzählungen, die Naturwissenschaft mit überprüfbaren Theorien.")
tf("Die alten Griechen erklärten sich die Jahreszeiten unter anderem mit dem Mythos von Persephone, die einen Teil des Jahres in der Unterwelt verbringen muss.", True,
   "Richtig. Wenn Persephone in der Unterwelt ist, trauert ihre Mutter Demeter, die Göttin der Fruchtbarkeit, und es wird Winter.")

# ------------------------------------------------------------------ Erwachsenwerden: Freiheit und Verantwortung
topic("erwachsen")
mc("Wie nennt man die Lebensphase zwischen Kindheit und Erwachsensein?", ["Jugend (Adoleszenz)", "Kindheit", "Rentenalter",
   "Säuglingsalter"], 0, "Die Adoleszenz umfasst körperliche, seelische und soziale Veränderungen. Die Pubertät ist der körperliche Teil davon.")
mc("Was bedeutet „Autonomie“?", ["Selbstbestimmung: nach eigenen Regeln und Entscheidungen leben", "Abhängigkeit von anderen",
   "ein Auto besitzen", "Gehorsam gegenüber den Eltern"], 0,
   "autos = selbst, nomos = Gesetz. Erwachsenwerden heißt, Schritt für Schritt autonomer zu werden.")
mc("Was versteht man unter „Freiheit von etwas“?", ["frei sein von Zwängen, Verboten oder Druck", "die Möglichkeit, ein Ziel zu erreichen",
   "die Pflicht, anderen zu helfen", "ein freier Tag"], 0,
   "Man nennt das auch negative Freiheit. „Freiheit zu etwas“ (positive Freiheit) meint dagegen die Möglichkeit, etwas selbst zu gestalten.")
match("Ordne jedes Beispiel der passenden Art von Freiheit zu.",
      [["Niemand schreibt mir vor, welche Musik ich höre.", "Freiheit von etwas"],
       ["Ich kann eine Ausbildung machen und mein Leben gestalten.", "Freiheit zu etwas"]],
      "Freiheit von Zwang und Freiheit zur Gestaltung gehören zusammen.")
mc("Welcher Satz beschreibt am besten den Zusammenhang von Freiheit und Verantwortung?",
   ["Wer frei entscheidet, muss auch für die Folgen seiner Entscheidung einstehen.", "Wer frei ist, braucht keine Verantwortung.",
    "Verantwortung haben nur Erwachsene.", "Freiheit bedeutet, dass man tun kann, was man will, egal mit welchen Folgen."], 0,
   "Freiheit und Verantwortung sind zwei Seiten einer Medaille.")
cloze("Verantwortung hat immer drei Seiten: ___ ist verantwortlich, ___ ist er verantwortlich, und vor ___ muss er sich verantworten.",
      [["wer", "Wer"], ["wofür", "für was"], ["wem", "wem oder was"]],
      "Beispiel: Mia (wer) ist für ihr Haustier (wofür) vor ihren Eltern und vor sich selbst (vor wem) verantwortlich.",
      "Frage nach dem Träger, dem Gegenstand und der Instanz.")
mc("Was ist eine „Instanz“ der Verantwortung?", ["die Stelle, vor der man sich rechtfertigen muss, z. B. Eltern, Gericht, Gewissen",
   "ein Gegenstand, den man besitzt", "ein Vertrag", "ein Freund, der hilft"], 0,
   "Man kann sich vor anderen Menschen, vor dem Gesetz, vor dem eigenen Gewissen oder, für Gläubige, vor Gott verantworten.")
match("Ordne jedes Alter dem Recht oder der Pflicht zu, die in Deutschland damit beginnt.",
      [["7 Jahre", "beschränkte Geschäftsfähigkeit (z. B. Taschengeldkäufe)"], ["14 Jahre", "Strafmündigkeit und freie Wahl der Religion"],
       ["18 Jahre", "Volljährigkeit"]],
      "Mit 18 ist man voll geschäftsfähig und darf an der Bundestagswahl teilnehmen.")
mc("Ab welchem Alter ist man in Deutschland strafmündig?", ["14 Jahre", "10 Jahre", "16 Jahre", "21 Jahre"], 0,
   "Ab 14 kann ein Jugendlicher für eine Straftat verurteilt werden. Für Jugendliche gilt meist das Jugendstrafrecht.")
tf("Ab 14 Jahren dürfen Jugendliche in Deutschland selbst entscheiden, ob sie einer Religion angehören wollen.", True,
   "Richtig. Das regelt das Gesetz über die religiöse Kindererziehung. Man nennt das Religionsmündigkeit.")
mc("Was regelt der sogenannte Taschengeldparagraf?", ["Kinder ab 7 dürfen Käufe mit ihrem Taschengeld ohne Zustimmung der Eltern wirksam tätigen.",
   "Eltern müssen jede Woche Taschengeld zahlen.", "Taschengeld ist steuerpflichtig.", "Kinder dürfen Handyverträge abschließen."], 0,
   "Größere Verträge, zum Beispiel ein Handyvertrag, brauchen bis 18 die Zustimmung der Eltern.")
mc("Wer sagte, Aufklärung sei der „Ausgang des Menschen aus seiner selbstverschuldeten Unmündigkeit“?", ["Immanuel Kant",
   "Sokrates", "Sigmund Freud", "Martin Luther"], 0,
   "Kant schrieb das 1784. Sein Wahlspruch der Aufklärung lautet: „Habe Mut, dich deines eigenen Verstandes zu bedienen!“")
short("Wie lautet Kants Wahlspruch der Aufklärung auf Latein? (zwei Wörter)", ["Sapere aude", "sapere aude!", "Sapere aude!"],
      "„Sapere aude“ heißt: „Wage, weise zu sein“ bzw. „Habe Mut, dich deines eigenen Verstandes zu bedienen!“")
mc("Was bedeutet „mündig“ im Sinne Kants?", ["selbst denken und urteilen, ohne sich von anderen lenken zu lassen", "laut reden können",
   "18 Jahre alt sein", "viel Geld haben"], 0, "Unmündig ist nach Kant, wer aus Bequemlichkeit oder Feigheit andere für sich denken lässt.")
mc("Was ist eine „Peergroup“?", ["eine Gruppe Gleichaltriger, an der man sich orientiert", "die Familie", "eine Schulklasse mit Lehrer",
   "ein Sportverein für Erwachsene"], 0, "Gleichaltrige werden in der Jugend besonders wichtig. Sie können unterstützen, aber auch Druck ausüben.")
mc("Was versteht man unter Gruppenzwang?", ["sozialer Druck, etwas zu tun, nur um dazuzugehören", "eine Klassenfahrt",
   "eine Pflicht, in einen Verein einzutreten", "Teamarbeit im Unterricht"], 0,
   "Wer etwas gegen die eigene Überzeugung tut, um nicht ausgeschlossen zu werden, handelt unter Gruppenzwang.")
multi("Welche Verhaltensweisen helfen, dem Gruppenzwang zu widerstehen?", ["klar und ruhig „Nein“ sagen", "sich mit Gleichgesinnten verbünden",
      "sich die eigenen Werte bewusst machen", "immer mitmachen, um Streit zu vermeiden", "heimlich mitmachen und es später bereuen"],
      [0, 1, 2], "Wer seine Werte kennt und Unterstützung hat, kann leichter selbst entscheiden.")
mc("Welche Aussage über Identität trifft zu?", ["Identität entwickelt sich ein Leben lang, besonders stark in der Jugend.",
   "Identität ist von Geburt an fertig.", "Identität bekommt man mit dem Ausweis.", "Identität hängt nur vom Aussehen ab."], 0,
   "Identität beantwortet die Frage „Wer bin ich?“ Sie entsteht aus Erfahrungen, Beziehungen, Werten und Entscheidungen.")
match("Ordne jeden Lebensbereich einer Chance und einem Risiko zu.",
      [["Freizeit", "Hobbys entdecken – aber auch zu viel Zeit am Bildschirm"],
       ["Finanzen", "erstes eigenes Geld – aber auch Schulden, z. B. durch Ratenkäufe"],
       ["Gesundheit", "Sport und Ernährung selbst bestimmen – aber auch Rauchen oder Alkohol"],
       ["Berufsziel", "Interessen zum Beruf machen – aber auch falsche Erwartungen"]],
      "Der Lehrplan nennt Freizeit, Freundschaft, Engagement, Beruf, Finanzen und Gesundheit als Bereiche der Lebensgestaltung.")
mc("Was versteht man unter „gesellschaftlichem Engagement“?", ["sich freiwillig für andere oder die Gemeinschaft einsetzen",
   "eine Firma gründen", "im Internet einkaufen", "Mitglied in einem Fanclub sein"], 0,
   "Beispiele sind die freiwillige Feuerwehr, der Schülerrat, die Tafel oder ein Umweltprojekt.")
short("Wie nennt man eine freiwillige, unbezahlte Tätigkeit für das Gemeinwohl?", ["Ehrenamt", "das Ehrenamt", "ehrenamtliche Arbeit",
      "Ehrenamtliche Tätigkeit", "Freiwilligenarbeit"], "Viele Vereine in Deutschland leben vom Ehrenamt.")
tf("Nach dem Jugendschutzgesetz dürfen Jugendliche unter 18 Jahren in der Öffentlichkeit nicht rauchen.", True,
   "Richtig. Tabak und E-Zigaretten dürfen erst ab 18 Jahren gekauft und öffentlich konsumiert werden.")
mc("Ab welchem Alter darf man in Deutschland bei der Bundestagswahl wählen?", ["18 Jahre", "14 Jahre", "16 Jahre", "21 Jahre"], 0,
   "Bei Kommunalwahlen in Thüringen und bei einigen anderen Wahlen liegt das Wahlalter schon bei 16.")
mc("Welcher Gedanke stammt vom französischen Philosophen Jean-Paul Sartre?", ["Der Mensch ist zur Freiheit verurteilt.",
   "Ich weiß, dass ich nichts weiß.", "Wissen ist Macht.", "Ich denke, also bin ich."], 0,
   "Sartre meinte: Der Mensch muss sich ständig entscheiden und kann der Verantwortung dafür nicht ausweichen.")
match("Ordne jedem Philosophen seinen Gedanken zu.",
      [["Sartre", "Der Mensch ist zur Freiheit verurteilt."], ["Kant", "Habe Mut, dich deines eigenen Verstandes zu bedienen!"],
       ["Sokrates", "Ich weiß, dass ich nichts weiß."], ["Descartes", "Ich denke, also bin ich."]],
      "Alle vier Gedanken handeln davon, selbst zu denken und Verantwortung für das eigene Urteil zu tragen.")
mc("Was ist der Unterschied zwischen Handlungsfreiheit und Willensfreiheit?",
   ["Handlungsfreiheit: tun können, was man will; Willensfreiheit: selbst bestimmen können, was man will.",
    "Es gibt keinen Unterschied.", "Willensfreiheit haben nur Erwachsene.", "Handlungsfreiheit gibt es nur im Urlaub."], 0,
   "Wer eingesperrt ist, hat keine Handlungsfreiheit. Ob wir unseren Willen selbst bestimmen, diskutieren Philosophen seit Jahrhunderten.")
tf("Die eigene Freiheit endet dort, wo die Freiheit anderer verletzt wird.", True,
   "Richtig. Dieser Grundsatz steht auch hinter Artikel 2 des Grundgesetzes: Jeder hat das Recht auf freie Entfaltung, soweit er nicht die Rechte anderer verletzt.")
mc("Welcher Artikel des Grundgesetzes schützt die freie Entfaltung der Persönlichkeit?", ["Artikel 2", "Artikel 1", "Artikel 20",
   "Artikel 146"], 0, "Artikel 1 schützt die Würde des Menschen, Artikel 2 die freie Entfaltung der Persönlichkeit.")
mc("Was ist ein Lebensziel?", ["etwas, das man in seinem Leben erreichen oder verwirklichen möchte", "der letzte Tag der Schule",
   "das Ende eines Spiels", "der Wohnort"], 0, "Lebensziele hängen eng mit den eigenen Werten zusammen, z. B. Familie, Gesundheit, Beruf oder Abenteuer.")
mc("Was versteht man unter Abhängigkeit im Jugendalter, die das Erwachsenwerden begrenzen kann?",
   ["z. B. finanziell von den Eltern abhängig sein oder von Suchtmitteln abhängig werden", "eine gute Freundschaft",
    "ein Hobby haben", "ein Schulfach mögen"], 0, "Manche Abhängigkeit ist normal (z. B. Geld von den Eltern), andere schadet (z. B. Sucht).")
multi("Welche Merkmale können auf eine Sucht hinweisen?", ["Man kann nicht mehr aufhören, obwohl man es will.",
      "Andere Dinge, z. B. Freunde und Schule, werden vernachlässigt.", "Man braucht immer mehr davon.",
      "Man macht es einmal im Monat mit Freude.", "Man kann es jederzeit ohne Probleme lassen."], [0, 1, 2],
      "Sucht kann auch ohne Stoffe entstehen, z. B. bei Computerspielen, sozialen Medien oder Glücksspiel.")
mc("Was bedeutet „Selbstverantwortung“?", ["für das eigene Handeln und Leben selbst einstehen", "andere für alles verantwortlich machen",
   "keine Regeln beachten", "alles allein machen müssen"], 0,
   "Selbstverantwortung heißt nicht, auf Hilfe zu verzichten. Auch sich Hilfe zu holen, kann verantwortungsvoll sein.")
tf("Wer mit 13 Jahren einen Schaden verursacht, haftet dafür nie.", False,
   "Falsch. Kinder ab 7 können zivilrechtlich für Schäden haften, wenn sie die Gefahr erkennen konnten. Deshalb ist eine Haftpflichtversicherung sinnvoll.")
mc("Was bedeutet der Ausdruck „Rollenerwartung“?", ["was andere von jemandem in einer bestimmten Rolle erwarten",
   "eine Theaterrolle", "das Warten auf den Bus", "eine Liste mit Hausaufgaben"], 0,
   "Als Tochter, Schüler, Freundin oder Mannschaftskapitän hat man verschiedene Rollen mit verschiedenen Erwartungen.")
match("Ordne jede Rolle einer typischen Erwartung zu.",
      [["Schüler", "die Hausaufgaben erledigen"], ["Freundin", "zuhören und Geheimnisse bewahren"],
       ["Mannschaftskapitän", "das Team motivieren"], ["älteres Geschwisterkind", "auf Jüngere achtgeben"]],
      "Rollenerwartungen können sich auch widersprechen. Dann entsteht ein Rollenkonflikt.")
short("Wie nennt man es, wenn zwei Rollen eines Menschen gegensätzliche Erwartungen an ihn stellen?", ["Rollenkonflikt",
      "ein Rollenkonflikt", "Interrollenkonflikt"],
      "Beispiel: Ben soll am Samstag beim Fußballspiel sein (Rolle Spieler) und auf der Familienfeier (Rolle Sohn).")
mc("Was ist ein Vorbild?", ["ein Mensch, an dessen Verhalten man sich orientiert", "ein Foto im Pass", "ein Spiegel",
   "ein Muster für eine Bastelarbeit"], 0, "Vorbilder können Eltern, Freunde, Sportler oder historische Persönlichkeiten sein. Wichtig ist, sie kritisch zu prüfen.")
tf("Influencer in sozialen Medien zeigen immer ihr echtes, ungeschöntes Leben.", False,
   "Falsch. Bilder werden oft ausgewählt, bearbeitet und für Werbung genutzt. Ein kritischer Blick hilft, sich nicht unter Druck setzen zu lassen.")
mc("Was ist ein sinnvoller erster Schritt, wenn man sich Gedanken über den späteren Beruf macht?",
   ["die eigenen Stärken und Interessen herausfinden", "den Beruf wählen, der am meisten Geld bringt, egal was man mag",
    "warten, bis man 25 ist", "einfach würfeln"], 0, "Praktika und Gespräche mit Berufstätigen helfen ebenfalls.")
cloze("Wer selbst entscheidet, hat ___. Wer für die Folgen einsteht, übernimmt ___.", [["Freiheit"], ["Verantwortung"]],
      "Beides gehört zum Erwachsenwerden.")
mc("Was ist ein typisches Merkmal der Pubertät?", ["Der Körper verändert sich, und Gefühle können stark schwanken.",
   "Man wächst nicht mehr.", "Man braucht keinen Schlaf mehr.", "Man verliert alle Freunde."], 0,
   "Hormone verändern Körper und Gefühle. Das ist normal und geht allen Jugendlichen so.")
order("Ordne die Schritte einer überlegten Entscheidung.", ["Problem erkennen", "Möglichkeiten sammeln",
      "Folgen jeder Möglichkeit abwägen", "sich entscheiden", "Verantwortung für die Folgen übernehmen"],
      "Wer zuerst die Folgen bedenkt, kann seine Entscheidung später besser begründen.")
mc("Was bedeutet „Fremdbestimmung“?", ["Andere entscheiden über mein Leben.", "Ich entscheide selbst.", "Ich lebe im Ausland.",
   "Ich lerne eine Fremdsprache."], 0, "Das Gegenteil ist Selbstbestimmung (Autonomie).")
tf("Auch Jugendliche können in vielen Bereichen schon Verantwortung übernehmen, z. B. für ein Haustier oder als Klassensprecherin.", True,
   "Richtig. Verantwortung wächst Schritt für Schritt mit dem Alter und der Erfahrung.")
mc("Wer kann Jugendlichen in Krisen kostenlos und anonym helfen?", ["die „Nummer gegen Kummer“ und Beratungsstellen",
   "nur die Polizei", "niemand", "nur Influencer"], 0,
   "Hilfe zu suchen ist kein Zeichen von Schwäche. Auch Vertrauenslehrer, Schulsozialarbeiter und Eltern sind Ansprechpartner.")
mc("Welche Aussage beschreibt „Erwachsenwerden“ am besten?", ["Man lernt, eigene Entscheidungen zu treffen und dafür einzustehen.",
   "Man darf endlich alles.", "Man braucht keine anderen Menschen mehr.", "Man hat keine Gefühle mehr."], 0,
   "Erwachsenwerden ist ein Prozess, der nicht an einem Tag (z. B. dem 18. Geburtstag) abgeschlossen ist.")
short("Wie nennt man die vollständige rechtliche Selbstständigkeit, die in Deutschland mit 18 beginnt?", ["Volljährigkeit",
      "die Volljährigkeit", "volljährig"], "Mit 18 ist man voll geschäftsfähig und darf zum Beispiel ohne Zustimmung der Eltern Verträge abschließen.")
mc("Was ist mit dem „Spannungsfeld zwischen Freiheit und Abhängigkeit“ in der Jugend gemeint?",
   ["Man will selbstständig sein, ist aber noch auf Eltern, Schule und Geld angewiesen.", "Man darf nicht in den Urlaub fahren.",
    "Man muss sich zwischen zwei Schulen entscheiden.", "Man ist immer frei und nie abhängig."], 0,
   "Dieses Spannungsfeld führt oft zu Konflikten, ist aber ein normaler Teil des Erwachsenwerdens.")
match("Ordne jeden Begriff des Erwachsenwerdens seiner Erklärung zu.", [["Autonomie", "Selbstbestimmung"], ["Identität", "das, was einen Menschen ausmacht"],
      ["Mündigkeit", "selbst denken und urteilen können"], ["Verantwortung", "für die Folgen des eigenen Handelns einstehen"]],
      "Diese vier Begriffe beschreiben zentrale Ziele des Erwachsenwerdens.")
free("Was bedeutet für dich „erwachsen sein“? Nenne zwei Merkmale und begründe sie.",
     "Erwachsen sein heißt für mich, selbst Entscheidungen zu treffen, weil man dann nicht mehr darauf wartet, dass andere sagen, was richtig ist. "
     "Außerdem gehört dazu, für Fehler geradezustehen, weil man nur so aus ihnen lernen kann.",
     ["Zwei Merkmale sind genannt.", "Jedes Merkmal ist begründet.", "Ganze Sätze, eigene Worte."])
free("Mia darf bis 22 Uhr auf eine Party, ihre Freunde bis Mitternacht. Wie sollte sie sich verhalten? Begründe deine Meinung.",
     "Mia sollte sich an die vereinbarte Zeit halten und mit ihren Eltern über eine spätere Uhrzeit beim nächsten Mal sprechen. "
     "So beweist sie, dass sie verantwortungsvoll ist, und baut Vertrauen auf.",
     ["Eine klare Empfehlung ist gegeben.", "Die Empfehlung ist begründet.", "Die Sicht von Mia und ihren Eltern wird bedacht."])

# ------------------------------------------------------------------ Werte, Normen und Menschenrechte
topic("werte")
mc("Was ist ein Wert?", ["eine Vorstellung davon, was gut und erstrebenswert ist", "eine Zahl auf dem Kassenzettel",
   "eine Regel im Straßenverkehr", "eine Schulnote"], 0, "Beispiele für Werte sind Ehrlichkeit, Freiheit, Gerechtigkeit, Gesundheit und Freundschaft.")
mc("Was ist eine Norm?", ["eine Regel, die sagt, wie man sich verhalten soll", "ein Gefühl", "ein Wunsch", "eine Meinung über Musik"], 0,
   "Normen leiten sich oft aus Werten ab. Aus dem Wert Ehrlichkeit folgt z. B. die Norm „Du sollst nicht lügen“.")
match("Ordne jedem Wert eine passende Norm zu.",
      [["Ehrlichkeit", "Du sollst nicht lügen."], ["Leben", "Du sollst nicht töten."], ["Eigentum", "Du sollst nicht stehlen."],
       ["Hilfsbereitschaft", "Hilf Menschen in Not."], ["Pünktlichkeit", "Sei rechtzeitig da."]],
      "Werte sind allgemeine Ziele, Normen konkrete Regeln.")
match("Ordne jede Norm ihrer Art zu.",
      [["Wer stiehlt, wird bestraft.", "Rechtsnorm (Gesetz)"], ["Zur Begrüßung gibt man die Hand.", "Konvention (Sitte, Brauch)"],
       ["Man soll Freunde nicht anlügen.", "moralische Norm"], ["Am Sabbat ruht die Arbeit.", "religiöse Norm"]],
      "Rechtsnormen setzt der Staat durch. Bei Verstößen gegen Konventionen oder moralische Normen gibt es eher Ablehnung oder ein schlechtes Gewissen.")
mc("Wodurch unterscheiden sich Rechtsnormen von moralischen Normen?", ["Rechtsnormen werden vom Staat festgelegt und durchgesetzt.",
   "Moralische Normen stehen im Strafgesetzbuch.", "Rechtsnormen gelten nur für Kinder.", "Es gibt keinen Unterschied."], 0,
   "Moralisch falsch ist nicht immer verboten (z. B. eine Notlüge), und nicht alles Verbotene empfindet jeder als unmoralisch.")
mc("Was ist Ethik?", ["das Nachdenken über Moral: Was ist gut, was ist richtig, wie soll ich handeln?", "ein anderes Wort für Religion",
   "eine Sammlung von Gesetzen", "die Lehre von den Pflanzen"], 0,
   "Moral sind die gelebten Regeln und Werte. Ethik ist die Wissenschaft, die über sie nachdenkt und sie begründet.")
short("Aus welcher Sprache stammt das Wort „Ethik“?", ["Griechisch", "aus dem Griechischen", "griechisch", "Altgriechisch"],
      "„ethos“ bedeutet Sitte, Gewohnheit, Charakter. „Moral“ kommt vom lateinischen „mos“ (Sitte).")
mc("Was ist eine Wertehierarchie?", ["eine Rangordnung, welche Werte einem wichtiger sind als andere", "eine Liste von Preisen",
   "eine Klassenordnung", "eine Tabelle mit Noten"], 0,
   "Wenn Werte in Konflikt geraten, hilft die eigene Wertehierarchie bei der Entscheidung, z. B. Ehrlichkeit vor Bequemlichkeit.")
mc("Was ist ein Wertekonflikt?", ["eine Situation, in der zwei Werte nicht gleichzeitig erfüllt werden können",
   "ein Streit über Geld", "eine schlechte Note", "eine Prügelei"], 0,
   "Beispiel: Lea will ihrer Freundin treu sein, aber auch ehrlich gegenüber der Lehrerin.")
cloze("Die vier Kardinaltugenden, die auf Platon zurückgehen, sind Weisheit, ___, Besonnenheit und ___.",
      [["Tapferkeit", "Mut"], ["Gerechtigkeit"]], "Kardinal kommt von lateinisch „cardo“ (Türangel): Um diese Tugenden dreht sich alles.")
mc("Was ist eine Tugend?", ["eine gute Charaktereigenschaft, die man durch Übung erwirbt", "ein Schulfach", "eine Belohnung",
   "ein Gesetz"], 0, "Schon Aristoteles meinte: Man wird tapfer, indem man tapfer handelt.")
mc("Welche Haltung entspricht nach Aristoteles der Tugend der Tapferkeit als „richtige Mitte“?", ["Mut zwischen Feigheit und Tollkühnheit",
   "Feigheit", "Tollkühnheit", "Gleichgültigkeit"], 0, "Aristoteles sah die Tugend als Mitte zwischen zwei Extremen, einem Zuviel und einem Zuwenig.")
match("Ordne jeder Tugend nach Aristoteles die beiden Extreme zu.",
      [["Tapferkeit", "Feigheit und Tollkühnheit"], ["Großzügigkeit", "Geiz und Verschwendung"], ["Wahrhaftigkeit", "Tiefstapelei und Prahlerei"]],
      "Die Tugend liegt jeweils in der Mitte.")
mc("Wie viele Stufen hat die Bedürfnispyramide nach Abraham Maslow (klassisches Modell)?", ["fünf", "drei", "sieben", "zehn"], 0,
   "Von unten nach oben: körperliche Grundbedürfnisse, Sicherheit, soziale Bedürfnisse, Anerkennung, Selbstverwirklichung.")
order("Ordne die Stufen der Bedürfnispyramide nach Maslow von unten nach oben.", ["körperliche Grundbedürfnisse (Essen, Schlaf)",
      "Sicherheit", "soziale Bedürfnisse (Freundschaft, Liebe)", "Anerkennung", "Selbstverwirklichung"],
      "Nach Maslow werden höhere Bedürfnisse meist erst wichtig, wenn die unteren einigermaßen erfüllt sind.")
mc("Wann wurde die Allgemeine Erklärung der Menschenrechte von den Vereinten Nationen verkündet?", ["1948", "1789", "1918", "1989"], 0,
   "Am 10. Dezember 1948, nach den Schrecken des Zweiten Weltkriegs. Der 10. Dezember ist heute der Tag der Menschenrechte.")
short("An welchem Datum ist jedes Jahr der Internationale Tag der Menschenrechte? (Tag und Monat)", ["10. Dezember", "10.12.",
      "10.12", "zehnter Dezember", "10 Dezember"], "An diesem Tag im Jahr 1948 wurde die Allgemeine Erklärung der Menschenrechte verkündet.")
cloze("Artikel 1 der Allgemeinen Erklärung der Menschenrechte beginnt: „Alle Menschen sind ___ und gleich an ___ und Rechten geboren.“",
      [["frei"], ["Würde"]], "Daraus folgt: Menschenrechte gelten für jeden Menschen, weil er ein Mensch ist.")
cloze("Artikel 1 des Grundgesetzes lautet: „Die ___ des Menschen ist unantastbar.“", [["Würde"]],
      "Die Menschenwürde ist der oberste Wert des Grundgesetzes. Alle staatliche Gewalt muss sie achten und schützen.")
mc("Was bedeutet „Menschenwürde“?", ["Jeder Mensch hat einen Wert, der nicht von Leistung, Herkunft oder Aussehen abhängt.",
   "Nur berühmte Menschen haben Würde.", "Würde muss man sich verdienen.", "Würde haben nur Erwachsene."], 0,
   "Kant sagte: Der Mensch hat keinen Preis, sondern eine Würde. Er darf nie bloß als Mittel benutzt werden.")
mc("Welche Eigenschaft gehört zu den Menschenrechten?", ["Sie gelten für alle Menschen überall (universell).",
   "Sie gelten nur für Staatsbürger eines Landes.", "Man kann sie verkaufen.", "Sie gelten nur in Europa."], 0,
   "Menschenrechte sind universell, unveräußerlich (man kann sie nicht abgeben) und unteilbar (sie gehören zusammen).")
multi("Welche dieser Rechte sind Menschenrechte?", ["Recht auf Leben", "Recht auf Bildung", "Meinungsfreiheit", "Religionsfreiheit",
      "Recht auf ein neues Smartphone", "Recht auf einen Lieblingsplatz im Bus"], [0, 1, 2, 3],
      "Menschenrechte schützen grundlegende Güter, die jeder Mensch für ein würdiges Leben braucht.")
mc("Welcher Artikel des Grundgesetzes garantiert die Glaubens- und Gewissensfreiheit?", ["Artikel 4", "Artikel 1", "Artikel 5",
   "Artikel 3"], 0, "Artikel 4 schützt die Freiheit des Glaubens, des Gewissens und des religiösen und weltanschaulichen Bekenntnisses.")
match("Ordne jedem Grundgesetzartikel seinen Inhalt zu.",
      [["Artikel 1", "Schutz der Menschenwürde"], ["Artikel 3", "Gleichheit vor dem Gesetz"],
       ["Artikel 4", "Glaubens- und Gewissensfreiheit"], ["Artikel 5", "Meinungs- und Pressefreiheit"]],
      "Die Grundrechte stehen in den Artikeln 1 bis 19 des Grundgesetzes.")
mc("Wann trat das Grundgesetz der Bundesrepublik Deutschland in Kraft?", ["1949", "1918", "1990", "1871"], 0,
   "Das Grundgesetz wurde am 23. Mai 1949 verkündet. Seit 1990 gilt es für ganz Deutschland.")
mc("Welche Vereinbarung schützt besonders die Rechte von Kindern?", ["die UN-Kinderrechtskonvention", "das Jugendschutzgesetz der USA",
   "die Straßenverkehrsordnung", "der Mietvertrag"], 0,
   "Die UN-Kinderrechtskonvention wurde 1989 beschlossen. Fast alle Staaten der Welt haben sie unterzeichnet.")
multi("Welche Rechte stehen in der UN-Kinderrechtskonvention?", ["Recht auf Bildung", "Recht auf Schutz vor Gewalt", "Recht auf Spiel und Freizeit",
      "Recht, gehört zu werden", "Recht, nie Hausaufgaben zu machen"], [0, 1, 2, 3],
      "Kinder sollen bei Entscheidungen, die sie betreffen, ihre Meinung sagen dürfen, und diese soll berücksichtigt werden.")
tf("Menschenrechte muss man sich erst durch gutes Verhalten verdienen.", False,
   "Falsch. Menschenrechte hat jeder Mensch von Geburt an, einfach weil er ein Mensch ist.")
mc("Wer leitete die Kommission, die die Allgemeine Erklärung der Menschenrechte ausarbeitete?", ["Eleanor Roosevelt", "Martin Luther King",
   "Mahatma Gandhi", "Nelson Mandela"], 0, "Eleanor Roosevelt war die Witwe des US-Präsidenten Franklin D. Roosevelt und setzte sich stark für Menschenrechte ein.")
mc("Welche Organisation setzt sich weltweit gegen Menschenrechtsverletzungen ein, z. B. für politische Gefangene?",
   ["Amnesty International", "die FIFA", "die NASA", "die Deutsche Bahn"], 0,
   "Amnesty International wurde 1961 gegründet. Es gibt viele weitere Organisationen, z. B. Human Rights Watch.")
mc("Wie lautet der kategorische Imperativ von Kant in einer einfachen Fassung?",
   ["Handle nur nach der Regel, von der du wollen kannst, dass sie für alle gilt.", "Tu, was dir Spaß macht.",
    "Handle so, dass du nie erwischt wirst.", "Hilf nur deinen Freunden."], 0,
   "Kant fragt: Könnte meine Handlungsregel ein allgemeines Gesetz werden? Wenn alle lügen würden, würde niemand mehr einem anderen glauben.")
tf("Nach Kant darf man einen Menschen nie bloß als Mittel zum Zweck benutzen.", True,
   "Richtig. Das ist die sogenannte Menschheitsformel des kategorischen Imperativs. Sie hängt eng mit der Menschenwürde zusammen.")
mc("Welche Aussage über Werte trifft zu?", ["Werte können sich im Laufe der Zeit und zwischen Kulturen unterscheiden.",
   "Werte sind überall und immer gleich.", "Werte stehen nur im Gesetzbuch.", "Werte hat nur, wer religiös ist."], 0,
   "Manche Werte, z. B. die Menschenwürde, sollen aber für alle Menschen gelten.")
match("Ordne jeden Wert seiner Gruppe zu.", [["Gesundheit", "persönlicher Wert"], ["Gerechtigkeit", "gesellschaftlicher Wert"],
      ["Schönheit", "ästhetischer Wert"], ["Nächstenliebe", "religiöser Wert"]],
      "Manche Werte gehören zu mehreren Gruppen. Nächstenliebe ist zum Beispiel auch ein allgemein menschlicher Wert.")
short("Wie nennt man die Regel „Behandle andere so, wie du selbst behandelt werden willst“?", ["Goldene Regel", "die Goldene Regel",
      "goldene Regel"], "Die Goldene Regel findet sich in vielen Religionen und Kulturen.")
mc("Was versteht man unter Toleranz?", ["andere Meinungen und Lebensweisen respektieren, auch wenn man sie nicht teilt",
   "alles gut finden", "sich nicht für andere interessieren", "immer der gleichen Meinung sein"], 0,
   "Toleranz kommt vom lateinischen „tolerare“ (ertragen, dulden). Sie hat Grenzen, z. B. bei Gewalt oder Menschenverachtung.")
mc("Was bedeutet Respekt?", ["andere achten und ihre Würde anerkennen", "Angst vor jemandem haben", "anderen immer gehorchen",
   "nur Erwachsene achten"], 0, "Der Lehrplan nennt Respekt als Voraussetzung für ein gelingendes Miteinander.")
mc("Was ist Diskriminierung?", ["Menschen wegen eines Merkmals wie Herkunft, Geschlecht oder Religion benachteiligen",
   "eine schwierige Mathematikaufgabe", "eine Sportart", "eine Meinungsumfrage"], 0,
   "Artikel 3 des Grundgesetzes verbietet Benachteiligung wegen Geschlecht, Herkunft, Glauben, Behinderung und weiterer Merkmale.")
tf("Die Allgemeine Erklärung der Menschenrechte enthält 30 Artikel.", True,
   "Richtig. Sie ist kein Vertrag, sondern eine Erklärung. Viele ihrer Rechte wurden aber später in verbindlichen Verträgen festgeschrieben.")
mc("Was ist mit „Gerechtigkeit“ als Wert gemeint?", ["jedem das zukommen lassen, was ihm zusteht, und Gleiches gleich behandeln",
   "allen genau dasselbe geben, egal was sie brauchen", "dem Stärksten am meisten geben", "immer das Los entscheiden lassen"], 0,
   "Gerechtigkeit kann Gleichbehandlung bedeuten, aber auch, Bedürftigen mehr zu geben (z. B. Nachteilsausgleich).")
match("Ordne jedes Beispiel einer Art von Gerechtigkeit zu.",
      [["Alle bekommen gleich viel Kuchen.", "Gleichheit"], ["Wer mehr gearbeitet hat, bekommt mehr Lohn.", "Leistungsgerechtigkeit"],
       ["Ein Kind mit Brille darf vorn sitzen.", "Bedarfsgerechtigkeit"]],
      "Je nach Situation passt ein anderes Verständnis von Gerechtigkeit besser.")
order("Ordne diese Dokumente nach ihrer Entstehung.", ["Erklärung der Menschen- und Bürgerrechte in Frankreich (1789)",
      "Allgemeine Erklärung der Menschenrechte (1948)", "Grundgesetz (1949)", "UN-Kinderrechtskonvention (1989)"],
      "Die Idee der Menschenrechte hat sich über Jahrhunderte entwickelt.")
mc("Was gehört zu den Werten, die viele Menschen als „Grundwerte“ einer Demokratie bezeichnen?", ["Freiheit, Gleichheit, Gerechtigkeit",
   "Reichtum, Macht, Ruhm", "Gehorsam, Strenge, Angst", "Glück, Zufall, Schicksal"], 0,
   "Diese Werte sind im Grundgesetz verankert, etwa in den Grundrechten.")
tf("Eine moralische Norm kann sich ändern, wenn sich die Werte in einer Gesellschaft ändern.", True,
   "Richtig. Früher war es zum Beispiel üblich, dass Frauen ohne Erlaubnis des Ehemanns nicht arbeiten durften. Heute widerspricht das der Gleichberechtigung.")
mc("Was ist eine Sanktion?", ["eine Reaktion auf die Einhaltung oder den Bruch einer Norm, z. B. Lob oder Strafe", "ein Musikstück",
   "eine Pause", "ein Vertrag"], 0, "Positive Sanktionen sind Lob oder Belohnung, negative Sanktionen sind Strafe oder Ablehnung.")
cloze("Aus dem ___ Ehrlichkeit folgt die ___ „Du sollst nicht lügen“.", [["Wert"], ["Norm", "Regel"]],
      "Werte sind das Ziel, Normen der Weg dorthin.")
free("Welche drei Werte sind dir persönlich am wichtigsten? Ordne sie nach Wichtigkeit und begründe den ersten Platz.",
     "1. Ehrlichkeit, 2. Freundschaft, 3. Gesundheit. Ehrlichkeit steht für mich an erster Stelle, weil ohne Ehrlichkeit kein Vertrauen "
     "entstehen kann und dann auch Freundschaft nicht funktioniert.",
     ["Drei Werte (keine Dinge) sind genannt.", "Eine Reihenfolge ist erkennbar.", "Der erste Platz ist begründet."])
free("Ist eine Notlüge erlaubt, wenn sie jemanden vor Kummer schützt? Begründe deine Meinung.",
     "Ich finde eine Notlüge in Ausnahmen in Ordnung, etwa wenn eine kranke Großmutter sich über ein Geschenk freut, das man nicht mag. "
     "Die Lüge schadet niemandem und schützt ihre Gefühle. Bei wichtigen Dingen sollte man aber ehrlich sein.",
     ["Eine klare Meinung ist erkennbar.", "Mindestens ein Grund ist genannt.", "Ein Beispiel oder eine Einschränkung wird bedacht."])

# ------------------------------------------------------------------ Gewissen und Dilemma
topic("gewissen")
mc("Was ist das Gewissen?", ["eine innere Instanz, die unser Handeln als gut oder schlecht beurteilt", "ein Organ im Gehirn, das man operieren kann",
   "ein Gesetzbuch", "die Meinung der Eltern"], 0,
   "Das Gewissen meldet sich vor einer Tat (warnend) oder danach (anklagend oder bestätigend).")
match("Ordne jedes Beispiel der Art des Gewissens zu.",
      [["Ben zögert, bevor er abschreibt, weil er weiß, dass es unfair ist.", "vorausgehendes (warnendes) Gewissen"],
       ["Lea kann nach einer Lüge nicht einschlafen.", "nachfolgendes (anklagendes) Gewissen"],
       ["Jonas ist froh, dass er einem Mitschüler geholfen hat.", "gutes Gewissen"]],
      "Das Gewissen kann vor, während und nach einer Handlung wirken.")
short("Wie nennt man das unangenehme Gefühl, wenn das Gewissen uns nach einer schlechten Tat quält? (zwei Wörter oder ein Wort)",
      ["Gewissensbisse", "schlechtes Gewissen", "ein schlechtes Gewissen", "Reue"],
      "Gewissensbisse zeigen, dass man selbst eine Tat als falsch erkennt. Sie können zu Reue und Wiedergutmachung führen.")
mc("Welcher Philosoph sprach von einer inneren göttlichen Stimme („Daimonion“), die ihn vor falschen Taten warnte?",
   ["Sokrates", "Aristoteles", "Kant", "Sartre"], 0,
   "Sokrates berichtete, dass ihn eine innere Stimme immer dann abhielt, wenn er etwas Falsches tun wollte.")
mc("Wie erklärte der Psychologe Sigmund Freud das Gewissen?", ["als „Über-Ich“, das verinnerlichte Gebote und Verbote von Eltern und Gesellschaft enthält",
   "als Stimme Gottes", "als angeborenen Instinkt wie bei Tieren", "als Teil des Magens"], 0,
   "Nach Freud übernehmen Kinder die Regeln ihrer Eltern und der Gesellschaft. Diese Regeln wirken später als Über-Ich.")
match("Ordne jeder Deutung des Gewissens ihren Vertreter zu.",
      [["Stimme Gottes im Menschen", "religiöse Deutung (z. B. im Christentum)"], ["verinnerlichte Regeln der Eltern und Gesellschaft", "Sigmund Freud"],
       ["innerer Gerichtshof der Vernunft", "Immanuel Kant"], ["innere warnende Stimme", "Sokrates"]],
      "Es gibt verschiedene Deutungen: religiöse, psychologische und philosophische.")
mc("Mit welchem Bild beschrieb Immanuel Kant das Gewissen?", ["als inneren Gerichtshof im Menschen", "als Kompass auf einem Schiff",
   "als Uhr", "als Spiegel"], 0, "Im inneren Gerichtshof ist der Mensch zugleich Angeklagter und Richter.")
cloze("Nach Freud besteht die Persönlichkeit aus dem ___ (Triebe), dem Ich und dem ___ (Gewissen).", [["Es"], ["Über-Ich", "Ueber-Ich", "Überich"]],
      "Das Ich vermittelt zwischen den Wünschen des Es und den Forderungen des Über-Ichs.")
mc("Was versteht man unter Gewissensbildung?", ["Das Gewissen entwickelt sich durch Erziehung, Erfahrungen und eigenes Nachdenken.",
   "Das Gewissen ist bei der Geburt fertig.", "Das Gewissen wird in der Schule benotet.", "Gewissen bekommt man mit 18."], 0,
   "Kinder übernehmen zuerst Regeln von Eltern. Mit der Zeit prüfen sie diese Regeln selbst und bilden ein eigenes Urteil.")
mc("Was ist ein Gewissensirrtum?", ["Jemand handelt nach seinem Gewissen, aber das Gewissen urteilt falsch.", "Man vergisst sein Gewissen zu Hause.",
   "Man hat zwei Gewissen.", "Das Gewissen ist immer richtig."], 0,
   "Ein Gewissen kann durch falsche Erziehung oder Propaganda irregeleitet sein. Deshalb muss man es immer wieder prüfen.")
tf("Ein Gewissen kann durch Propaganda und Manipulation so beeinflusst werden, dass Menschen Unrecht für richtig halten.", True,
   "Richtig. In Diktaturen wie dem Nationalsozialismus wurden Kinder und Jugendliche gezielt so erzogen, dass sie Ausgrenzung und Gewalt für richtig hielten.")
mc("In Mark Twains Roman hilft Huckleberry Finn dem geflohenen Sklaven Jim und hat dabei ein schlechtes Gewissen. Warum ist das ein Beispiel für einen Gewissensirrtum?",
   ["Huck hat gelernt, dass Sklaven Eigentum sind, und hält deshalb seine gute Tat für falsch.", "Huck hilft niemandem.",
    "Jim ist gar nicht geflohen.", "Huck findet Sklaverei gut und hilft deshalb nicht."], 0,
   "Hucks Gewissen wurde von der Gesellschaft seiner Zeit geprägt. Sein Mitgefühl handelt richtiger als sein anerzogenes Gewissen.")
mc("Welcher Artikel des Grundgesetzes schützt die Gewissensfreiheit?", ["Artikel 4", "Artikel 1", "Artikel 12", "Artikel 20"], 0,
   "Artikel 4 Absatz 1: „Die Freiheit des Glaubens, des Gewissens ... ist unverletzlich.“")
tf("Nach dem Grundgesetz darf niemand gegen sein Gewissen zum Kriegsdienst mit der Waffe gezwungen werden.", True,
   "Richtig. Das steht in Artikel 4 Absatz 3. Wer den Kriegsdienst aus Gewissensgründen verweigert, heißt Kriegsdienstverweigerer.")
mc("Wem sind nach dem Grundgesetz die Abgeordneten des Bundestages bei ihren Entscheidungen verpflichtet?",
   ["nur ihrem Gewissen; sie sind an Aufträge und Weisungen nicht gebunden", "nur dem Bundeskanzler", "den Unternehmen in ihrem Wahlkreis",
    "ihren Eltern"], 0, "Das steht in Artikel 38 des Grundgesetzes. Man spricht vom freien Mandat.")
mc("Was ist ein moralisches Dilemma?", ["eine Zwangslage, in der man zwischen zwei Handlungen wählen muss, die beide gegen einen wichtigen Wert verstoßen",
   "eine leichte Entscheidung", "ein Rätsel mit einer eindeutigen Lösung", "ein Streit unter Freunden"], 0,
   "Bei einem Dilemma gibt es keinen Ausweg ohne „Kosten“: Egal, wie man sich entscheidet, man verletzt einen Wert.")
mc("Aus welcher Sprache stammt das Wort „Dilemma“ und was bedeutet es ungefähr?", ["Griechisch: Doppelannahme, zweifache Voraussetzung",
   "Latein: Freude", "Englisch: Spiel", "Arabisch: Gesetz"], 0, "di = zwei, lemma = Annahme. Man steckt zwischen zwei Möglichkeiten fest.")
mc("Welches Dilemma benutzte der Psychologe Lawrence Kohlberg, um die moralische Entwicklung zu untersuchen?",
   ["das Heinz-Dilemma: Darf Heinz ein teures Medikament stehlen, um seine todkranke Frau zu retten?", "das Hausaufgaben-Dilemma",
    "das Pausenbrot-Dilemma", "das Fußball-Dilemma"], 0,
   "Kohlberg interessierte vor allem, wie die Befragten ihre Antwort begründeten, nicht ob sie Ja oder Nein sagten.")
match("Ordne im Heinz-Dilemma die Werte den Handlungen zu.",
      [["Heinz stiehlt das Medikament.", "Leben der Frau wird geschützt"], ["Heinz stiehlt nicht.", "Gesetz und Eigentum werden geachtet"]],
      "Im Heinz-Dilemma stehen der Wert des Lebens und die Achtung von Gesetz und Eigentum gegeneinander.")
order("Ordne Kohlbergs drei Ebenen der moralischen Entwicklung.", ["vorkonventionell: Was nützt mir, wie vermeide ich Strafe?",
      "konventionell: Was erwarten andere, was sagen Regeln und Gesetze?", "postkonventionell: Was ist nach allgemeinen Prinzipien gerecht?"],
      "Jede Ebene hat nach Kohlberg zwei Stufen, insgesamt also sechs.")
mc("Wie viele Stufen der moralischen Entwicklung unterscheidet Kohlberg insgesamt?", ["sechs", "drei", "zwei", "zehn"], 0,
   "Drei Ebenen mit je zwei Stufen ergeben sechs Stufen.")
match("Ordne jede Begründung im Heinz-Dilemma der Ebene nach Kohlberg zu.",
      [["Er sollte nicht stehlen, sonst kommt er ins Gefängnis.", "vorkonventionelle Ebene"],
       ["Ein guter Ehemann tut alles für seine Frau.", "konventionelle Ebene"],
       ["Das Recht auf Leben ist wichtiger als das Recht auf Eigentum.", "postkonventionelle Ebene"]],
      "Entscheidend ist die Art der Begründung: Angst vor Strafe, Erwartungen anderer oder allgemeine Prinzipien.")
mc("Welche Begründung gehört nach Kohlberg zur vorkonventionellen Ebene?", ["Ich lüge nicht, weil ich sonst Hausarrest bekomme.",
   "Ich lüge nicht, weil alle Menschen ein Recht auf Wahrheit haben.", "Ich lüge nicht, weil eine gute Freundin ehrlich ist.",
   "Ich lüge nicht, weil das Gesetz es so will."], 0, "Auf der vorkonventionellen Ebene geht es um Strafe und eigenen Vorteil.")
mc("In der griechischen Tragödie von Sophokles beerdigt Antigone ihren Bruder, obwohl König Kreon es verboten hat. Welcher Konflikt wird dargestellt?",
   ["Gewissen und göttliches Gebot gegen staatliches Gesetz", "Reichtum gegen Armut", "Stadt gegen Land", "Liebe gegen Freundschaft"], 0,
   "Antigone folgt ihrem Gewissen und dem göttlichen Gebot, die Toten zu bestatten. Sie nimmt dafür eine schwere Strafe in Kauf.")
mc("Welche Studentin verteilte 1943 mit ihrem Bruder Flugblätter der „Weißen Rose“ gegen das NS-Regime und wurde dafür hingerichtet?",
   ["Sophie Scholl", "Anne Frank", "Marie Curie", "Rosa Parks"], 0,
   "Sophie und Hans Scholl handelten aus Gewissensgründen. Sie wussten, dass sie ihr Leben riskierten.")
mc("Auf welchem Reichstag weigerte sich Martin Luther 1521, seine Schriften zu widerrufen, weil sein Gewissen an Gottes Wort gebunden sei?",
   ["in Worms", "in Erfurt", "in Berlin", "in Rom"], 0,
   "Luther berief sich vor dem Kaiser auf sein Gewissen. Danach wurde er auf der Wartburg versteckt.")
mc("Was bedeutet „Perspektivwechsel“?", ["eine Situation aus der Sicht einer anderen Person betrachten", "den Sitzplatz wechseln",
   "eine Brille aufsetzen", "die Meinung je nach Laune ändern"], 0,
   "Ein Perspektivwechsel hilft, Gefühle und Gründe anderer zu verstehen, bevor man urteilt.")
multi("Welche Methoden helfen beim Perspektivwechsel?", ["Rollenspiel", "Spiegeln (wiedergeben, was der andere gesagt hat)",
      "sich fragen: Wie würde ich mich an ihrer Stelle fühlen?", "dem anderen ins Wort fallen", "nur die eigene Sicht wiederholen"], [0, 1, 2],
      "Der Lehrplan nennt Spiegeln, Rollenspiel und Anti-Bias als Methoden.")
mc("Was ist das Besondere am Trolley-Problem (Weichensteller-Fall)?", ["Man muss entscheiden, ob man eine Weiche umstellt, sodass ein Zug statt fünf Menschen einen Menschen trifft.",
   "Es geht um Fahrpreise im Zug.", "Man soll einen Zug reparieren.", "Es gibt eine eindeutig richtige Lösung."], 0,
   "Das Gedankenexperiment zeigt, wie schwer es ist, Leben gegeneinander abzuwägen. Es gibt keine Lösung, der alle zustimmen.")
tf("Bei einem echten Dilemma gibt es eine Lösung, bei der kein Wert verletzt wird.", False,
   "Falsch. Genau das macht ein Dilemma aus: Jede Wahl verletzt einen Wert. Man kann nur gut begründet abwägen.")
order("Ordne die Schritte, mit denen man ein Dilemma bearbeiten kann.", ["die Situation genau beschreiben", "die betroffenen Werte benennen",
      "die Handlungsmöglichkeiten und ihre Folgen sammeln", "die Werte gegeneinander abwägen", "eine begründete Entscheidung treffen"],
      "Wichtig ist am Ende eine gute Begründung, nicht eine „richtige“ Lösung.")
mc("Lea hat gesehen, wie ihre beste Freundin im Laden etwas gestohlen hat. Welche Werte stehen hier gegeneinander?",
   ["Freundschaft/Loyalität und Ehrlichkeit/Gerechtigkeit", "Gesundheit und Schönheit", "Pünktlichkeit und Ordnung", "Sparsamkeit und Mode"], 0,
   "Lea möchte ihre Freundin nicht verraten, aber auch nicht Unrecht decken. Das ist ein Wertekonflikt.")
cloze("Das Gewissen kann vor einer Tat ___ und nach einer Tat ___ oder bestätigen.", [["warnen", "mahnen"], ["anklagen", "quälen", "verurteilen"]],
      "Man spricht vom vorausgehenden und vom nachfolgenden Gewissen.")
mc("Was ist Reue?", ["das ehrliche Bedauern über eine eigene falsche Tat, verbunden mit dem Wunsch, es besser zu machen",
   "Ärger darüber, erwischt worden zu sein", "Freude über einen Erfolg", "Angst vor einer Prüfung"], 0,
   "Echte Reue richtet sich auf die Tat selbst, nicht nur auf die Strafe.")
mc("Was gehört zu einer echten Wiedergutmachung?", ["sich entschuldigen und den Schaden, soweit möglich, ausgleichen",
   "so tun, als wäre nichts passiert", "dem anderen die Schuld geben", "die Sache verschweigen"], 0,
   "Wer Verantwortung übernimmt, versucht den Schaden zu beheben.")
tf("Gewissensfreiheit bedeutet auch, die Gewissensentscheidungen anderer zu respektieren.", True,
   "Richtig. Gewissensfreiheit gilt für alle. Man darf andere nicht zwingen, gegen ihr Gewissen zu handeln.")
mc("Warum sollte man sein Gewissen immer wieder kritisch prüfen?", ["weil es durch Erziehung, Gruppen oder Propaganda irren kann",
   "weil es jeden Tag gleich ist", "weil es sonst verschwindet", "weil es nur bei Kindern zählt"], 0,
   "Ein gebildetes Gewissen prüft Regeln mit Vernunft, Wissen und Mitgefühl.")
mc("Welcher Satz beschreibt Gewissensfreiheit richtig?", ["Niemand darf gezwungen werden, gegen sein Gewissen zu handeln, solange er die Rechte anderer achtet.",
   "Jeder darf alles tun, was sein Gewissen erlaubt, auch anderen schaden.", "Nur Gläubige haben ein Gewissen.", "Der Staat bestimmt, was im Gewissen steht."], 0,
   "Die Gewissensfreiheit hat Grenzen, wenn die Rechte und die Würde anderer verletzt werden.")
mc("Was ist Zivilcourage?", ["mutig für andere oder für Recht eintreten, auch wenn es unbequem ist", "ein Sportabzeichen",
   "der Dienst bei der Bundeswehr", "Höflichkeit an der Kasse"], 0,
   "Zivilcourage zeigt, wer sein Gewissen nicht nur fühlt, sondern danach handelt, z. B. bei Mobbing.")
multi("Wie kann man bei Mobbing oder Gewalt Zivilcourage zeigen, ohne sich selbst zu gefährden?",
      ["Hilfe holen (Lehrkraft, Polizei unter 110)", "andere direkt ansprechen und um Mithilfe bitten", "dem Opfer zur Seite stehen und es ansprechen",
       "selbst zuschlagen", "wegsehen und weitergehen"], [0, 1, 2],
      "Wichtig: Sich selbst nicht in Gefahr bringen, aber auch nicht wegsehen.")
mc("Was versteht man unter einem Gedankenexperiment in der Ethik?", ["eine ausgedachte Situation, an der man moralische Fragen prüft",
   "ein Versuch im Chemielabor", "ein Quiz mit Punkten", "ein Traum"], 0,
   "Das Trolley-Problem und der Ring des Gyges sind bekannte Gedankenexperimente.")
mc("Platon erzählt vom Ring des Gyges, der unsichtbar macht. Welche Frage stellt diese Geschichte?",
   ["Würden Menschen gerecht handeln, wenn sie sicher nie erwischt würden?", "Wie stellt man einen Ring her?",
    "Wer war der reichste König?", "Warum glänzt Gold?"], 0,
   "Die Geschichte fragt, ob wir nur aus Angst vor Strafe gerecht sind oder weil Gerechtigkeit selbst gut ist.")
mc("Was bedeutet „Anti-Bias“ als Methode?", ["eigene Vorurteile und Einseitigkeiten bewusst wahrnehmen und abbauen", "einen Bus verpassen",
   "nur einer Meinung zuhören", "eine Sportart"], 0, "Bias (englisch) bedeutet Voreingenommenheit.")
match("Ordne jeden Begriff aus der Gewissensethik seiner Erklärung zu.",
      [["Dilemma", "Zwangslage zwischen zwei Übeln"], ["Gewissensirrtum", "das Gewissen urteilt falsch"],
       ["Gewissensfreiheit", "Recht, nach dem eigenen Gewissen zu handeln"], ["Zivilcourage", "mutiges Eintreten für andere"]],
      "Diese Begriffe gehören zum Lernbereich Gewissen.")
short("Wie heißt der Psychologe, der die Stufen der moralischen Entwicklung mit dem Heinz-Dilemma erforschte? (Nachname)",
      ["Kohlberg", "Lawrence Kohlberg"], "Lawrence Kohlberg (1927–1987) war ein US-amerikanischer Psychologe.")
tf("Menschen mit gleichem Gewissen kommen in einem Dilemma immer zur gleichen Entscheidung.", False,
   "Falsch. Menschen gewichten Werte unterschiedlich. Darum können zwei gewissenhafte Menschen verschieden entscheiden.")
mc("Jonas findet einen Geldbeutel mit 50 Euro und Ausweis. Was wäre nach Kohlberg eine Begründung der konventionellen Ebene, ihn abzugeben?",
   ["Ein anständiger Mensch gibt Fundsachen ab, das erwarten alle.", "Ich gebe ihn ab, weil ich sonst Ärger mit der Polizei bekomme.",
    "Ich gebe ihn ab, weil ich vielleicht Finderlohn bekomme.", "Ich behalte ihn, weil mich niemand gesehen hat."], 0,
   "Konventionell heißt: Man orientiert sich an den Erwartungen der Gemeinschaft und an Regeln.")
mc("Was ist der Unterschied zwischen Schuld und Scham?", ["Schuld bezieht sich auf eine Tat, Scham auf das Gefühl, als Person bloßgestellt zu sein.",
   "Es gibt keinen Unterschied.", "Scham hat nur, wer bestraft wird.", "Schuld ist ein Gefühl, Scham eine Strafe."], 0,
   "Beispiel: Ich fühle mich schuldig, weil ich gelogen habe. Ich schäme mich, weil alle mich ausgelacht haben.")
free("Ben hat versprochen, einem Freund ein Geheimnis nicht zu verraten. Nun erfährt er, dass der Freund sich selbst in Gefahr bringen will. Was sollte Ben tun? Begründe deine Meinung.",
     "Ben sollte einem Erwachsenen davon erzählen, auch wenn er sein Versprechen bricht. Die Sicherheit seines Freundes ist wichtiger als das Geheimnis. "
     "Er kann dem Freund später erklären, dass er aus Sorge gehandelt hat.",
     ["Eine Entscheidung ist erkennbar.", "Die widerstreitenden Werte (Versprechen, Sicherheit) werden genannt.", "Die Entscheidung ist begründet."])
free("Sollte man immer nach seinem Gewissen handeln, auch wenn es gegen ein Gesetz verstößt? Begründe deine Meinung mit einem Beispiel.",
     "Meistens sollte man Gesetze achten, weil sie das Zusammenleben sichern. Wenn ein Gesetz aber schweres Unrecht verlangt, wie in der NS-Zeit, "
     "kann das Gewissen wichtiger sein. Sophie Scholl ist ein Beispiel dafür.",
     ["Eine klare Position ist erkennbar.", "Ein passendes Beispiel ist genannt.", "Die Grenzen oder Gefahren werden bedacht (z. B. Gewissensirrtum)."])

# ------------------------------------------------------------------ Liebe, Freundschaft und Partnerschaft
topic("liebe")
mc("Warum gilt Liebe als Grundbedürfnis des Menschen?", ["Menschen brauchen Zuwendung und Bindung, um sich gesund zu entwickeln.",
   "Weil man sonst kein Taschengeld bekommt.", "Weil es im Gesetz steht.", "Weil Liebe nur in Filmen vorkommt."], 0,
   "Schon Babys brauchen neben Nahrung auch Nähe, Berührung und Zuwendung.")
mc("Was beobachtete der Arzt René Spitz bei Säuglingen in Heimen, die zwar versorgt, aber kaum liebevoll beachtet wurden?",
   ["Sie entwickelten sich schlechter und wurden häufiger krank (Hospitalismus).", "Sie wuchsen schneller.", "Sie lernten früher sprechen.",
    "Es gab keinen Unterschied."], 0, "Die Beobachtungen zeigten: Zuwendung ist für Kinder lebenswichtig.")
mc("Auf welcher Stufe der Bedürfnispyramide nach Maslow stehen Liebe und Freundschaft?", ["soziale Bedürfnisse", "körperliche Grundbedürfnisse",
   "Sicherheit", "Selbstverwirklichung"], 0, "Soziale Bedürfnisse liegen über den körperlichen Grundbedürfnissen und der Sicherheit.")
match("Ordne die griechischen Begriffe für Liebe ihrer Bedeutung zu.",
      [["Eros", "leidenschaftliche, begehrende Liebe"], ["Philia", "Freundschaft, Zuneigung unter Gleichen"],
       ["Agape", "selbstlose, schenkende Nächstenliebe"], ["Storge", "Liebe in der Familie, z. B. zwischen Eltern und Kindern"]],
      "Die Griechen unterschieden mehrere Formen der Liebe. Im Deutschen haben wir dafür nur ein Wort.")
mc("Welcher griechische Begriff steht im Neuen Testament für die selbstlose Nächstenliebe?", ["Agape", "Eros", "Philia", "Logos"], 0,
   "Agape meint Liebe, die gibt, ohne etwas zurückzuverlangen.")
short("Welches griechische Wort für Liebe steckt in „Philosophie“ (Liebe zur Weisheit)?", ["Philia", "philia", "philos", "Philos"],
      "philos = Freund, liebend; sophia = Weisheit. Auch in Wörtern wie „Philharmonie“ steckt es.")
mc("Welches Theaterstück von William Shakespeare erzählt von der Liebe zweier junger Menschen aus verfeindeten Familien?",
   ["Romeo und Julia", "Hamlet", "Faust", "Die Räuber"], 0, "Die Liebe von Romeo und Julia endet tragisch, weil der Hass der Familien stärker ist.")
match("Ordne jedes Werk seinem Dichter zu.", [["Romeo und Julia", "William Shakespeare"], ["Die Leiden des jungen Werthers", "Johann Wolfgang von Goethe"],
      ["Kabale und Liebe", "Friedrich Schiller"]],
      "Goethe und Schiller lebten und arbeiteten in Weimar in Thüringen.")
mc("Worum geht es in Goethes Roman „Die Leiden des jungen Werthers“?", ["um die unglückliche Liebe Werthers zu Lotte, die einen anderen heiratet",
   "um eine Reise nach Amerika", "um einen Krieg", "um einen Schatz"], 0,
   "Der Briefroman machte Goethe 1774 berühmt. Er zeigt, wie zerstörerisch unerwiderte Liebe erlebt werden kann.")
mc("Welcher Text im Neuen Testament ist als „Hohelied der Liebe“ bekannt und wird oft bei Hochzeiten vorgelesen?",
   ["der 1. Brief des Paulus an die Korinther, Kapitel 13", "das 1. Buch Mose", "die Offenbarung", "der Psalm 23"], 0,
   "Dort heißt es: „Die Liebe ist langmütig und freundlich ... Glaube, Hoffnung, Liebe, diese drei; aber die Liebe ist die größte unter ihnen.“")
cloze("Am Ende des Hohenlieds der Liebe heißt es: „Nun aber bleiben Glaube, ___, Liebe, diese drei; aber die Liebe ist die größte unter ihnen.“",
      [["Hoffnung"]], "Der Text stammt von Paulus (1. Korinther 13). Luther übersetzte ihn ins Deutsche.")
mc("Welche drei Arten der Freundschaft unterschied Aristoteles?", ["Nutzenfreundschaft, Lustfreundschaft, Tugendfreundschaft",
   "Schulfreundschaft, Brieffreundschaft, Online-Freundschaft", "kurze, mittlere und lange Freundschaft", "Kinder-, Jugend- und Altersfreundschaft"], 0,
   "Nach Aristoteles ist die Tugendfreundschaft die beständigste, weil man den anderen um seiner selbst willen schätzt.")
match("Ordne jedes Beispiel einer Art der Freundschaft nach Aristoteles zu.",
      [["Mia und Lea treffen sich nur, weil Lea in Mathe hilft.", "Nutzenfreundschaft"],
       ["Ben und Jonas zocken gern zusammen, sonst haben sie wenig gemeinsam.", "Lustfreundschaft"],
       ["Lea und Mia schätzen einander als Menschen und halten auch in schweren Zeiten zusammen.", "Tugendfreundschaft"]],
      "Nutzen- und Lustfreundschaften enden oft, wenn der Nutzen oder der Spaß wegfällt.")
mc("Welche Art der Freundschaft hielt Aristoteles für die beste?", ["die Tugendfreundschaft", "die Nutzenfreundschaft", "die Lustfreundschaft",
   "die Geschäftsfreundschaft"], 0, "In ihr wünscht man dem Freund das Gute um seiner selbst willen.")
multi("Was gehört zu einer guten Freundschaft?", ["Vertrauen", "Ehrlichkeit", "gegenseitige Hilfe", "Kontrolle über das Handy des anderen",
      "Eifersucht auf alle anderen Freunde"], [0, 1, 2], "Freundschaft lebt von Vertrauen und Respekt, nicht von Kontrolle.")
multi("Welche Bedingungen helfen, dass eine Partnerschaft gelingt?", ["gegenseitiger Respekt", "offene Gespräche, auch über Probleme",
      "Vertrauen", "Gleichberechtigung", "ständige Kontrolle des Partners", "Druck, etwas gegen den eigenen Willen zu tun"], [0, 1, 2, 3],
      "Der Lehrplan nennt Respekt und Verantwortung als zentral für Liebe und Partnerschaft.")
mc("Welches Verhalten ist ein Warnsignal in einer Beziehung?", ["Ein Partner liest heimlich die Nachrichten des anderen und verbietet ihm Freunde.",
   "Beide verbringen auch Zeit mit eigenen Freunden.", "Beide sagen offen, was sie stört.", "Beide respektieren ein Nein."], 0,
   "Kontrolle und Isolation sind Formen von Machtmissbrauch. Hilfe gibt es z. B. bei Beratungsstellen.")
mc("Was bedeutet „sexuelle Selbstbestimmung“?", ["Jeder Mensch entscheidet selbst über seinen Körper und darüber, ob und mit wem er Nähe zulässt.",
   "Andere bestimmen über den eigenen Körper.", "Man muss jede Berührung erlauben.", "Nur Erwachsene haben einen eigenen Körper."], 0,
   "Das Recht auf sexuelle Selbstbestimmung ist im Strafrecht geschützt. Niemand darf zu etwas gedrängt werden.")
tf("Ein „Nein“ muss in einer Beziehung immer respektiert werden, auch wenn man schon lange zusammen ist.", True,
   "Richtig. Zustimmung muss freiwillig sein und kann jederzeit zurückgenommen werden. Seit 2016 gilt im deutschen Strafrecht der Grundsatz „Nein heißt Nein“.")
mc("Was bedeutet Einvernehmlichkeit?", ["Alle Beteiligten sind freiwillig und ausdrücklich einverstanden.", "Einer entscheidet für beide.",
   "Man fragt nicht, weil Schweigen Zustimmung ist.", "Man macht mit, um den anderen nicht zu enttäuschen."], 0,
   "Schweigen oder Unsicherheit sind kein Ja.")
tf("Seit 2017 dürfen in Deutschland auch zwei Männer oder zwei Frauen heiraten.", True,
   "Richtig. Die „Ehe für alle“ wurde 2017 vom Bundestag beschlossen.")
mc("Welcher Artikel des Grundgesetzes stellt Ehe und Familie unter den besonderen Schutz des Staates?", ["Artikel 6", "Artikel 1",
   "Artikel 4", "Artikel 20"], 0, "Artikel 6 schützt Ehe und Familie. Er nennt auch Pflege und Erziehung der Kinder als Recht und Pflicht der Eltern.")
mc("Was versteht man unter Selbstliebe im guten Sinne?", ["sich selbst annehmen und achten, mit Stärken und Schwächen",
   "sich für besser als alle anderen halten", "nur an sich denken", "nie Fehler zugeben"], 0,
   "Wer sich selbst achtet, kann auch andere besser achten. Übersteigerte Selbstverliebtheit nennt man dagegen Narzissmus.")
short("Wie nennt man übertriebene Selbstverliebtheit nach einer Figur aus der griechischen Mythologie?", ["Narzissmus", "Narzißmus"],
      "Narziss verliebte sich in sein eigenes Spiegelbild im Wasser.")
mc("Der Psychologe Erich Fromm schrieb „Die Kunst des Liebens“. Was meinte er damit?",
   ["Lieben muss man lernen und üben, wie eine Kunst.", "Liebe ist nur Zufall.", "Liebe kann man kaufen.", "Liebe gibt es nur in Gedichten."], 0,
   "Für Fromm gehören zur Liebe Fürsorge, Verantwortung, Achtung und Erkenntnis des anderen.")
match("Ordne den Elementen der Liebe nach Erich Fromm ein passendes Beispiel zu.",
      [["Fürsorge", "Ben kocht Tee, als seine Freundin krank ist."], ["Verantwortung", "Mia hält ihr Versprechen, auch wenn es mühsam ist."],
       ["Achtung", "Jonas akzeptiert, dass Lea andere Hobbys hat."], ["Erkenntnis", "Lea merkt, was ihren Freund wirklich bedrückt."]],
      "Achtung kommt von „respicere“ (lateinisch: ansehen). Man sieht den anderen, wie er ist.")
mc("Was ist Eifersucht?", ["die Angst, eine geliebte Person an jemand anderen zu verlieren", "Freude über den Erfolg anderer",
   "eine Krankheit des Magens", "eine Form von Mut"], 0,
   "Ein wenig Eifersucht ist menschlich. Wird sie zu stark, führt sie zu Misstrauen und Kontrolle.")
mc("Was bedeutet Liebeskummer?", ["seelischer Schmerz, wenn eine Liebe endet oder nicht erwidert wird", "ein Ehevertrag",
   "ein Liebesbrief", "eine Hochzeitsfeier"], 0, "Liebeskummer ist schmerzhaft, aber normal. Mit Freunden darüber zu reden, hilft oft.")
tf("Liebe gibt es nicht nur zwischen Paaren, sondern auch zwischen Eltern und Kindern, unter Freunden und gegenüber Fremden.", True,
   "Richtig. Liebe hat viele Formen: Partnerliebe, Elternliebe, Freundesliebe, Nächstenliebe.")
mc("Welche Aussage über Verliebtsein und Liebe trifft am ehesten zu?", ["Verliebtsein ist oft ein starkes, schnelles Gefühl; Liebe wächst mit der Zeit und braucht Pflege.",
   "Verliebtsein und Liebe sind genau dasselbe.", "Liebe hält ohne Mühe ewig.", "Verliebtsein dauert immer viele Jahre."], 0,
   "Die erste Verliebtheit lässt meist nach. Dauerhafte Liebe braucht Vertrauen, Respekt und gemeinsame Erfahrungen.")
mc("Welche Haltung entspricht Respekt in einer Partnerschaft?", ["die Grenzen und Entscheidungen des anderen achten", "den anderen ständig verändern wollen",
   "immer recht haben wollen", "Geheimnisse des anderen weitererzählen"], 0, "Respekt bedeutet, den anderen als eigenständigen Menschen anzuerkennen.")
mc("Was ist mit der Redewendung „Liebe macht blind“ gemeint?", ["Verliebte übersehen oft die Schwächen des anderen.",
   "Liebe schadet den Augen.", "Verliebte brauchen eine Brille.", "Liebe hat nichts mit Gefühlen zu tun."], 0,
   "Die Redewendung beschreibt, wie stark Gefühle unsere Wahrnehmung beeinflussen.")
mc("Welcher griechische Philosoph beschrieb in seinem Werk „Symposion“ verschiedene Reden über den Eros?", ["Platon", "Thales", "Kant", "Sartre"], 0,
   "Im Symposion erzählt Aristophanes zum Beispiel den Mythos von den Kugelmenschen, die ihre zweite Hälfte suchen.")
mc("Was erklärt der Mythos von den Kugelmenschen in Platons „Symposion“?", ["warum Menschen sich nach einer „zweiten Hälfte“ sehnen",
   "warum die Erde rund ist", "wie Kugeln hergestellt werden", "warum es Jahreszeiten gibt"], 0,
   "Die Götter teilten die Kugelmenschen. Seitdem sucht jede Hälfte die andere. Daher sprechen wir von der „besseren Hälfte“.")
match("Ordne jedes Liebespaar seinem Werk oder seiner Herkunft zu.",
      [["Romeo und Julia", "Theaterstück von Shakespeare"], ["Orpheus und Eurydike", "griechischer Mythos"],
       ["Tristan und Isolde", "mittelalterliche Sage"], ["Ferdinand und Luise", "„Kabale und Liebe“ von Schiller"]],
      "Viele Liebesgeschichten der Literatur erzählen von Liebe, die an äußeren Hindernissen scheitert.")
tf("Zu einer gleichberechtigten Partnerschaft gehört, dass beide gleich viel zu sagen haben.", True,
   "Richtig. Gleichberechtigung ist auch im Grundgesetz (Artikel 3) verankert: Männer und Frauen sind gleichberechtigt.")
mc("Welche Aussage über Freundschaften im Internet ist am ehesten richtig?", ["Sie können echt sein, aber man sollte vorsichtig sein, wem man persönliche Daten oder Bilder schickt.",
   "Jeder Online-Kontakt ist automatisch ein Freund.", "Online-Freundschaften sind immer gefährlich.", "Im Internet lügt niemand."], 0,
   "Man weiß nie sicher, wer hinter einem Profil steckt. Persönliche Treffen nur mit Wissen der Eltern und an öffentlichen Orten.")
mc("Was sollte man tun, wenn jemand online Druck macht, private Fotos zu schicken?", ["ablehnen, den Kontakt blockieren und einer Vertrauensperson Bescheid sagen",
   "das Foto schicken, damit Ruhe ist", "nichts sagen und abwarten", "das Foto an andere weiterleiten"], 0,
   "Druck und Erpressung sind ein klares Warnsignal. Hilfe gibt es auch bei der Polizei und bei Beratungsstellen.")
cloze("Für eine gelingende Partnerschaft nennt der Lehrplan vor allem ___ und ___ als zentral.", [["Respekt", "Verantwortung"], ["Verantwortung", "Respekt"]],
      "Respekt achtet den anderen, Verantwortung kümmert sich um die Folgen des eigenen Handelns für ihn.")
mc("Was bedeutet Toleranz in Bezug auf Liebe und Partnerschaft?", ["andere Lebens- und Liebesformen respektieren, auch wenn man selbst anders lebt",
   "alle müssen gleich leben", "nur eine Form der Familie ist erlaubt", "man darf über andere spotten"], 0,
   "Das Grundgesetz schützt alle Menschen vor Diskriminierung.")
short("Wie nennt man ein Paar, das zusammenlebt und Kinder großzieht, sowie Alleinerziehende, Patchworkfamilien usw. zusammenfassend? (ein Wort)",
      ["Familie", "Familien", "die Familie"], "Familien sind heute sehr vielfältig: mit einem oder zwei Elternteilen, mit Stiefgeschwistern, mit gleichgeschlechtlichen Eltern.")
match("Ordne jede Familienform ihrer Beschreibung zu.",
      [["Kernfamilie", "Eltern mit ihren Kindern"], ["Patchworkfamilie", "Familie, in der Kinder aus früheren Beziehungen zusammenleben"],
       ["Ein-Eltern-Familie", "ein Elternteil lebt allein mit den Kindern"], ["Großfamilie", "mehrere Generationen leben zusammen"]],
      "In Deutschland gibt es viele Familienformen nebeneinander.")
tf("Nach dem Grundgesetz sind Männer und Frauen gleichberechtigt.", True, "Richtig. Das steht in Artikel 3 Absatz 2.")
mc("Welcher Satz drückt Verantwortung in einer Freundschaft aus?", ["Ich halte mein Versprechen und stehe zu dir, auch wenn es schwierig wird.",
   "Ich melde mich nur, wenn ich etwas brauche.", "Ich erzähle deine Geheimnisse weiter.", "Ich bin nur dein Freund, wenn du beliebt bist."], 0,
   "Verantwortung zeigt sich darin, verlässlich zu sein.")
mc("Was ist Vertrauen?", ["die Erwartung, dass sich ein anderer Mensch verlässlich und ehrlich verhält", "eine Kontrolle", "ein Vertrag beim Notar",
   "ein Gefühl von Langeweile"], 0, "Vertrauen wächst langsam und kann schnell zerstört werden, z. B. durch einen Vertrauensbruch.")
free("Was macht für dich einen guten Freund oder eine gute Freundin aus? Nenne drei Eigenschaften und begründe die wichtigste.",
     "Ein guter Freund ist ehrlich, hilfsbereit und humorvoll. Am wichtigsten finde ich Ehrlichkeit, weil ich mich nur dann auf ihn verlassen kann "
     "und er mir auch unangenehme Dinge sagt.",
     ["Drei Eigenschaften sind genannt.", "Die wichtigste ist begründet.", "Ganze Sätze, eigene Worte."])
free("Romeo und Julia sterben, weil ihre Familien verfeindet sind. Wer trägt deiner Meinung nach die Verantwortung für ihr Schicksal? Begründe.",
     "Vor allem die Eltern tragen Verantwortung, weil ihr Hass verhindert, dass die beiden offen zueinanderstehen können. "
     "Aber auch Romeo und Julia handeln sehr überstürzt.",
     ["Eine Position ist erkennbar.", "Die Position ist begründet.", "Mehrere Beteiligte werden bedacht."])

mc("Was ist ein Gegenteil von Liebe, das nach dem Schriftsteller Elie Wiesel oft noch schlimmer ist als Hass?", ["Gleichgültigkeit",
   "Freundschaft", "Eifersucht", "Trauer"], 0, "Wiesel meinte: Wer einem Menschen gleichgültig begegnet, nimmt ihn gar nicht mehr wahr.")
mc("Was bedeutet es, jemanden „bedingungslos“ zu lieben, wie es oft über die Liebe von Eltern gesagt wird?",
   ["ihn zu lieben, ohne dafür Leistungen oder Gegenleistungen zu verlangen", "ihn nur bei guten Noten zu lieben", "ihn nie zu kritisieren",
    "ihm alles zu erlauben"], 0, "Bedingungslose Liebe schließt Regeln und Kritik nicht aus. Sie bedeutet aber: Du bist wertvoll, egal was passiert.")

# ------------------------------------------------------------------ Konflikte und Konfliktlösung
topic("konflikte")
mc("Was ist ein Konflikt?", ["ein Zusammenstoß unterschiedlicher Interessen, Meinungen oder Bedürfnisse", "immer eine Schlägerei",
   "eine Prüfung", "ein Gespräch ohne Streit"], 0, "Konflikte gehören zum menschlichen Leben. Entscheidend ist, wie man sie austrägt.")
tf("Konflikte sind immer schlecht und sollten vermieden werden.", False,
   "Falsch. Konflikte gehören zum Leben und können zu Veränderungen und besseren Lösungen führen, wenn man sie fair austrägt.")
mc("Was besagt das Eisbergmodell der Kommunikation in Konflikten?", ["Der kleinere Teil (Sachebene) ist sichtbar, der größere Teil (Gefühle, Beziehung) liegt unter der Oberfläche.",
   "Konflikte entstehen nur im Winter.", "Alle Ursachen eines Konflikts sind sofort sichtbar.", "Konflikte schmelzen von selbst."], 0,
   "Oft streitet man scheinbar über eine Sache, in Wahrheit geht es um Gefühle wie Kränkung oder fehlende Anerkennung.")
match("Ordne jeden Teil des Eisbergmodells seinem Inhalt zu.",
      [["Spitze über dem Wasser", "Sachebene: Fakten, Argumente"], ["Teil unter dem Wasser", "Beziehungsebene: Gefühle, Bedürfnisse, Erfahrungen"]],
      "Wer nur über die Sache streitet, aber die Gefühle übersieht, löst den Konflikt oft nicht.")
cloze("Nach dem Eisbergmodell liegt die ___ebene sichtbar über dem Wasser, die ___ebene verborgen darunter.", [["Sach"], ["Beziehungs"]],
      "Der Psychologe Paul Watzlawick betonte: Jede Kommunikation hat einen Inhalts- und einen Beziehungsaspekt.")
match("Ordne jedes Beispiel der Art des Konflikts zu.",
      [["Zwei Geschwister wollen gleichzeitig den Computer nutzen.", "Verteilungskonflikt"],
       ["Mia findet Tierversuche falsch, Ben hält sie für nötig.", "Wertekonflikt"],
       ["Lea ist gekränkt, weil Jonas sie nicht zur Party eingeladen hat.", "Beziehungskonflikt"],
       ["Ben weiß nicht, ob er zum Training oder zur Geburtstagsfeier gehen soll.", "innerer Konflikt"]],
      "Konflikte können zwischen Menschen oder in einem Menschen selbst stattfinden.")
mc("Wie nennt man einen Konflikt, den ein Mensch mit sich selbst austrägt?", ["innerer (intrapersonaler) Konflikt",
   "zwischenmenschlicher Konflikt", "Krieg", "Gruppenkonflikt"], 0, "Beispiel: Ich will ausschlafen, aber auch pünktlich in der Schule sein.")
mc("Was ist eine Ich-Botschaft?", ["Man beschreibt, wie das Verhalten des anderen auf einen selbst wirkt, ohne ihn anzugreifen.",
   "Man spricht nur über sich und hört nicht zu.", "Man macht dem anderen Vorwürfe.", "Man schreibt eine Nachricht mit „Ich“ am Anfang und sonst nichts."], 0,
   "Beispiel: „Ich ärgere mich, wenn du zu spät kommst, weil ich dann warten muss.“")
mc("Welcher Satz ist eine Ich-Botschaft?", ["„Ich bin traurig, wenn du meine Sachen ohne zu fragen nimmst.“", "„Du bist immer so gemein!“",
   "„Du nimmst ständig meine Sachen!“", "„Typisch du!“"], 0, "Du-Botschaften klingen oft wie Vorwürfe und lösen Abwehr aus.")
match("Ordne jeden Satz der passenden Art der Botschaft zu.",
      [["„Du hörst mir nie zu!“", "Du-Botschaft"], ["„Ich fühle mich übergangen, wenn ich nicht ausreden darf.“", "Ich-Botschaft"]],
      "Ich-Botschaften erleichtern es dem anderen, zuzuhören, ohne sich zu verteidigen.")
order("Ordne die Teile einer vollständigen Ich-Botschaft.", ["Verhalten beschreiben: „Wenn du ...“", "eigenes Gefühl nennen: „... fühle ich mich ...“",
      "Begründung/Folge nennen: „... weil ...“", "Wunsch äußern: „Ich wünsche mir, dass ...“"],
      "So bleibt man bei sich und macht trotzdem klar, was man braucht.")
mc("Was gehört zum aktiven Zuhören?", ["nachfragen und mit eigenen Worten wiedergeben, was der andere gesagt hat",
   "nebenbei auf das Handy schauen", "dem anderen ins Wort fallen", "sofort eine Lösung vorschreiben"], 0,
   "Aktives Zuhören zeigt dem anderen: Ich nehme dich ernst und will dich verstehen.")
multi("Welche Verhaltensweisen gehören zum aktiven Zuhören?", ["Blickkontakt halten", "ausreden lassen", "zusammenfassen: „Du meinst also ...“",
      "Gefühle ansprechen: „Das hat dich geärgert.“", "gleichzeitig eine Nachricht schreiben", "sofort widersprechen"], [0, 1, 2, 3],
      "Aktives Zuhören bedeutet: ganz bei dem anderen sein.")
mc("Was ist Streitschlichtung (Mediation)?", ["Eine neutrale dritte Person hilft den Streitenden, selbst eine Lösung zu finden.",
   "Ein Lehrer bestimmt, wer recht hat.", "Die Klasse stimmt ab, wer bestraft wird.", "Man wartet, bis der Streit vergessen ist."], 0,
   "Der Schlichter entscheidet nicht, er leitet das Gespräch. Die Lösung kommt von den Streitenden.")
order("Ordne die Phasen einer Streitschlichtung.", ["Einleitung: Regeln erklären (z. B. ausreden lassen)",
      "Jede Seite schildert den Konflikt aus ihrer Sicht.", "Gefühle und Hintergründe klären",
      "gemeinsam Lösungen sammeln", "eine Vereinbarung treffen und festhalten"],
      "Am Ende steht oft eine schriftliche Vereinbarung, die beide unterschreiben.")
mc("Was muss ein Streitschlichter vor allem sein?", ["neutral (allparteilich)", "mit einer Seite befreundet", "streng und strafend",
   "möglichst laut"], 0, "Nur wenn beide Seiten dem Schlichter vertrauen, kann eine Lösung gelingen.")
tf("Bei einer Streitschlichtung entscheidet der Schlichter, wer schuld ist.", False,
   "Falsch. Der Schlichter sucht nicht nach Schuldigen, sondern hilft beiden, eine faire Lösung zu finden.")
match("Ordne jede Konfliktlösung ihrer Beschreibung zu.",
      [["Kompromiss", "Beide geben etwas nach und treffen sich in der Mitte."], ["Konsens", "Alle stimmen einer Lösung voll zu."],
       ["Durchsetzen", "Einer gewinnt, der andere verliert."], ["Vermeiden", "Man geht dem Konflikt aus dem Weg."]],
      "Welche Lösung passt, hängt von der Situation ab. Eine Lösung, bei der alle gewinnen, ist oft am stabilsten.")
mc("Was bedeutet eine „Win-win-Lösung“?", ["eine Lösung, bei der beide Seiten etwas gewinnen", "Einer gewinnt doppelt.",
   "Beide verlieren.", "ein Gewinnspiel"], 0, "Beispiel: Zwei wollen eine Orange. Einer braucht den Saft, der andere die Schale für einen Kuchen. Beide bekommen alles, was sie brauchen.")
mc("Zwei Schwestern streiten um eine Orange. Die eine will Saft, die andere die Schale zum Backen. Was zeigt das Beispiel?",
   ["Wer nach den Interessen hinter den Forderungen fragt, findet oft eine bessere Lösung.", "Orangen sollte man immer teilen.",
    "Streit lohnt sich nie.", "Die Ältere hat immer recht."], 0,
   "Hätten sie die Orange einfach halbiert, hätte jede nur die Hälfte von dem bekommen, was sie brauchte.")
mc("Was versteht man unter Eskalation eines Konflikts?", ["Der Konflikt verschärft sich Schritt für Schritt.", "Der Konflikt wird gelöst.",
   "Man fährt mit der Rolltreppe.", "Man entschuldigt sich."], 0,
   "Der Konfliktforscher Friedrich Glasl beschrieb neun Stufen der Eskalation, von der Verhärtung bis zum gemeinsamen Abgrund.")
mc("Wie viele Stufen der Konflikteskalation beschreibt Friedrich Glasl?", ["neun", "drei", "fünf", "zwölf"], 0,
   "Die neun Stufen sind in drei Phasen aufgeteilt. Je höher die Stufe, desto schwerer ist der Konflikt allein zu lösen.")
order("Ordne diese Verhaltensweisen nach zunehmender Eskalation.", ["Meinungen verhärten sich.", "Man redet schlecht über den anderen und sucht Verbündete.",
      "Man droht dem anderen.", "Man will dem anderen um jeden Preis schaden."],
      "Je früher man einen Konflikt anspricht, desto leichter ist er zu lösen.")
mc("Was ist eine Deeskalation?", ["Maßnahmen, die einen Konflikt beruhigen und entschärfen", "eine Steigerung des Streits",
   "eine Strafe", "eine Abstimmung"], 0, "Beispiele: ruhig sprechen, Abstand nehmen, eine Pause vereinbaren.")
multi("Welche Verhaltensweisen wirken deeskalierend?", ["ruhig und langsam sprechen", "eine Pause vorschlagen", "Ich-Botschaften verwenden",
      "den anderen beleidigen", "laut werden", "andere zum Mitmachen gegen ihn auffordern"], [0, 1, 2],
      "Wer ruhig bleibt, gibt dem anderen die Chance, ebenfalls ruhiger zu werden.")
mc("Was ist eine Debatte?", ["ein geregelter Streit mit Argumenten, bei dem Pro- und Kontra-Seiten abwechselnd sprechen",
   "ein lauter Streit ohne Regeln", "eine Abstimmung ohne Gespräch", "ein Monolog"], 0,
   "In einer Debatte zählt das bessere Argument. Am Ende wird oft abgestimmt.")
mc("Was bedeutet das Mehrheitsprinzip bei einer Abstimmung?", ["Es gilt die Entscheidung, für die die meisten stimmen.",
   "Der Lauteste entscheidet.", "Der Älteste entscheidet.", "Alle müssen zustimmen."], 0,
   "In einer Demokratie respektiert die Minderheit die Mehrheitsentscheidung. Die Mehrheit achtet aber die Rechte der Minderheit.")
tf("Zu einer demokratischen Entscheidung gehört, dass auch die unterlegene Minderheit die Entscheidung respektiert.", True,
   "Richtig. Die Minderheit darf weiter ihre Meinung sagen und für sie werben, sie respektiert aber die Entscheidung.")
mc("Was ist ein Argument?", ["eine Begründung für eine Behauptung", "eine Beleidigung", "ein Gefühl ohne Grund", "eine Frage"], 0,
   "Ein gutes Argument besteht aus Behauptung, Begründung und Beispiel.")
order("Ordne die Bausteine eines Arguments.", ["Behauptung", "Begründung", "Beispiel"],
      "Beispiel: Handys sollten in der Pause erlaubt sein (Behauptung), weil ... (Begründung), zum Beispiel ... (Beispiel).")
mc("Welche vier Schritte gehören zur „gewaltfreien Kommunikation“ nach Marshall Rosenberg?",
   ["Beobachtung, Gefühl, Bedürfnis, Bitte", "Angriff, Verteidigung, Sieg, Niederlage", "Schweigen, Warten, Vergessen, Ignorieren",
    "Frage, Antwort, Note, Zeugnis"], 0, "Man beschreibt, was man beobachtet, wie man sich fühlt, was man braucht und worum man bittet.")
match("Ordne jedem Schritt der gewaltfreien Kommunikation den passenden Satzteil zu.",
      [["Beobachtung", "„Wenn ich sehe, dass deine Sachen auf meinem Schreibtisch liegen, ...“"], ["Gefühl", "„... bin ich genervt, ...“"],
       ["Bedürfnis", "„... weil ich Platz zum Lernen brauche.“"], ["Bitte", "„Kannst du sie bitte wegräumen?“"]],
      "Wichtig ist, nur zu beschreiben, nicht zu bewerten.")
mc("Welche Haltung ist bei Konflikten nach dem Harvard-Konzept wichtig?", ["Menschen und Probleme getrennt behandeln: hart in der Sache, freundlich zur Person",
   "den Gegner persönlich angreifen", "immer nachgeben", "auf keinen Fall zuhören"], 0,
   "Das Harvard-Konzept rät auch: Auf Interessen konzentrieren, nicht auf Positionen.")
mc("Was ist eine Ursache auf der Beziehungsebene eines Konflikts?", ["Jonas fühlt sich von Ben nicht ernst genommen.",
   "Beide wollen das letzte Stück Pizza.", "Der Bus ist ausgefallen.", "Die Mathearbeit wurde verschoben."], 0,
   "Beziehungskonflikte drehen sich um Gefühle wie Kränkung, Misstrauen oder fehlende Anerkennung.")
mc("Was versteht man unter Mobbing?", ["wiederholtes, absichtliches Schikanieren, Ausgrenzen oder Bloßstellen einer Person über längere Zeit",
   "ein einmaliger Streit", "eine Meinungsverschiedenheit unter Gleichstarken", "ein Mannschaftsspiel"], 0,
   "Bei Mobbing gibt es ein Machtungleichgewicht. Betroffene brauchen Hilfe, z. B. durch Lehrkräfte oder Schulsozialarbeit.")
tf("Cybermobbing ist Mobbing über Handy und Internet, z. B. durch beleidigende Nachrichten oder bloßstellende Fotos.", True,
   "Richtig. Es kann rund um die Uhr stattfinden. Beweise sichern (Screenshots) und Hilfe holen ist wichtig.")
multi("Was sollte man tun, wenn man Cybermobbing beobachtet?", ["Beweise sichern (Screenshots)", "einer Vertrauensperson Bescheid sagen",
      "den Beitrag bei der Plattform melden", "den Beitrag teilen und liken", "mitlachen"], [0, 1, 2],
      "Wer zuschaut und nichts tut, macht es den Tätern leichter.")
mc("Welche Rolle spielen Zuschauer bei Mobbing?", ["Sie können durch Eingreifen oder Hilfeholen viel verändern; durch Wegsehen stärken sie die Täter.",
   "Sie haben keinen Einfluss.", "Sie sind immer schuld.", "Sie müssen sich heraushalten."], 0,
   "Mobbing braucht Publikum. Wenn Mitschüler zum Opfer halten, verliert der Täter Macht.")
mc("Was ist Gewalt im weiten Sinne?", ["körperliche, seelische oder verbale Verletzung anderer", "nur Schläge", "nur Krieg", "nur Lärm"], 0,
   "Auch Beleidigungen, Drohungen, Ausgrenzung oder Erpressung sind Formen von Gewalt.")
match("Ordne jedes Beispiel einer Form von Gewalt zu.",
      [["Jemand wird geschubst.", "körperliche Gewalt"], ["Jemand wird ständig ausgelacht und ausgeschlossen.", "seelische (psychische) Gewalt"],
       ["Jemand wird beschimpft.", "verbale Gewalt"], ["In einem Land dürfen Mädchen nicht zur Schule.", "strukturelle Gewalt"]],
      "Strukturelle Gewalt geht nicht von einer Person aus, sondern von Regeln oder Verhältnissen in einer Gesellschaft.")
short("Wie nennt man die Vermittlung zwischen Streitenden durch eine neutrale dritte Person mit einem Fremdwort?",
      ["Mediation", "die Mediation"], "Mediation kommt vom lateinischen „medius“ (in der Mitte). Der Vermittler heißt Mediator.")
mc("Was bedeutet „Fairness“ im Streit?", ["nach Regeln streiten, die für beide gelten, und den anderen nicht verletzen", "immer gewinnen",
   "Tricks anwenden", "nicht reden"], 0, "Fairness kommt aus dem Sport und meint Anstand und Gerechtigkeit.")
mc("Welche Streitregel ist sinnvoll?", ["Beim Thema bleiben und keine alten Geschichten aufwärmen.", "Möglichst viele Vorwürfe auf einmal machen.",
   "Den anderen nicht ausreden lassen.", "Andere zum Lachen über den Gegner bringen."], 0,
   "Wer beim aktuellen Thema bleibt, kann den Konflikt eher lösen.")
mc("Welcher Satz zeigt, dass jemand die Perspektive des anderen einnimmt?", ["„Ich verstehe, dass du enttäuscht bist, weil ich abgesagt habe.“",
   "„Das ist dein Problem.“", "„Stell dich nicht so an.“", "„Ich habe immer recht.“"], 0,
   "Verständnis zeigen heißt nicht, dass man in allem zustimmt.")
cloze("Bei einer Streitschlichtung gilt: Jeder darf ___ und niemand wird ___.", [["ausreden"], ["beleidigt", "beschimpft", "unterbrochen"]],
      "Diese Regeln werden zu Beginn vereinbart.")
free("Beschreibe einen Konflikt aus deinem Alltag (ohne echte Namen) und schlage eine faire Lösung vor. Begründe, warum sie fair ist.",
     "Zwei Geschwister streiten, wer den Fernseher am Abend benutzen darf. Eine faire Lösung wäre ein Plan, an welchen Tagen wer entscheidet. "
     "Das ist fair, weil beide gleich oft drankommen und der Streit nicht jeden Tag neu beginnt.",
     ["Ein Konflikt ist verständlich beschrieben.", "Eine Lösung ist vorgeschlagen.", "Es wird begründet, warum die Lösung beiden Seiten gerecht wird."],
     meinung=False)
free("Ist es manchmal besser, einem Konflikt aus dem Weg zu gehen, statt ihn auszutragen? Begründe deine Meinung.",
     "Manchmal ja, zum Beispiel wenn jemand sehr wütend ist und man erst Abstand braucht. Auf Dauer sollte man wichtige Konflikte aber ansprechen, "
     "weil sie sonst wachsen.",
     ["Eine Position ist erkennbar.", "Die Position ist begründet.", "Ein Beispiel oder eine Einschränkung wird genannt."])

mc("Was ist mit „Konfliktfähigkeit“ gemeint?", ["Konflikte erkennen, ansprechen und fair lösen können", "möglichst oft streiten",
   "jedem Streit aus dem Weg gehen", "immer gewinnen"], 0, "Konfliktfähigkeit ist eine wichtige soziale Kompetenz, in der Schule wie im Beruf.")
tf("Bei einer Abstimmung in der Klasse ist eine Entscheidung nur dann gültig, wenn alle zustimmen.", False,
   "Falsch. Meist entscheidet die Mehrheit. Wenn alle zustimmen müssen, spricht man vom Konsensprinzip.")

# ------------------------------------------------------------------ Der Islam
topic("islam")
mc("Was bedeutet das arabische Wort „Islam“?", ["Hingabe (an Gott)", "Krieg", "Wüste", "Gebetshaus"], 0,
   "Ein Muslim ist jemand, der sich Gott hingibt. Islam und Muslim haben die gleiche Wortwurzel wie „salam“ (Frieden).")
mc("In welcher Stadt wurde Mohammed um 570 n. Chr. geboren?", ["Mekka", "Medina", "Jerusalem", "Bagdad"], 0,
   "Mekka liegt auf der Arabischen Halbinsel, im heutigen Saudi-Arabien. Dort steht die Kaaba.")
mc("Wie empfing Mohammed nach islamischem Glauben die erste Offenbarung?", ["durch den Engel Gabriel (Dschibril) in einer Höhle am Berg Hira",
   "durch einen Traum auf dem Meer", "durch ein Buch, das er fand", "durch eine Stimme in einer Kirche"], 0,
   "Nach der Überlieferung geschah das um 610. Mohammed war damals etwa 40 Jahre alt.")
mc("Was war die Hidschra im Jahr 622?", ["die Auswanderung Mohammeds und seiner Anhänger von Mekka nach Medina", "die erste Pilgerfahrt",
   "der Bau der Kaaba", "der Tod Mohammeds"], 0, "Mit der Hidschra beginnt die islamische Zeitrechnung.")
tf("Die islamische Zeitrechnung beginnt mit der Hidschra im Jahr 622 n. Chr.", True,
   "Richtig. Der islamische Kalender ist ein Mondkalender. Ein Jahr hat etwa 354 Tage.")
order("Ordne die Ereignisse aus dem Leben Mohammeds.", ["Geburt in Mekka (um 570)", "erste Offenbarung am Berg Hira (um 610)",
      "Auswanderung nach Medina (622)", "Rückkehr nach Mekka (630)", "Tod in Medina (632)"],
      "In nur gut 20 Jahren entstand eine neue Religionsgemeinschaft.")
mc("Welche Rolle hat Mohammed im Islam?", ["Er gilt als der letzte Prophet und Gesandte Gottes („Siegel der Propheten“).",
   "Er wird als Gott verehrt.", "Er war ein griechischer Philosoph.", "Er hat den Koran selbst erfunden."], 0,
   "Muslime verehren Mohammed als Propheten, beten aber nicht zu ihm. Angebetet wird nur Gott (Allah).")
tf("Muslime beten Mohammed als Gott an.", False,
   "Falsch. Mohammed ist ein Mensch und Prophet. Im Islam wird nur der eine Gott angebetet.")
mc("Was bedeutet „Allah“?", ["das arabische Wort für Gott", "der Name eines Propheten", "eine Stadt", "ein Gebet"], 0,
   "Auch arabischsprachige Christen sagen „Allah“, wenn sie von Gott sprechen.")
mc("Wie heißt die heilige Schrift des Islam?", ["Koran", "Tora", "Bibel", "Talmud"], 0,
   "Koran bedeutet „Lesung“ oder „Vortrag“. Muslime glauben, dass er das Wort Gottes ist, das Mohammed offenbart wurde.")
mc("In wie viele Kapitel (Suren) ist der Koran gegliedert?", ["114", "66", "30", "10"], 0,
   "Die Suren sind ungefähr nach ihrer Länge geordnet. Die erste Sure heißt „Al-Fatiha“ (die Eröffnende).")
short("Wie nennt man ein Kapitel des Korans?", ["Sure", "die Sure", "Suren"],
      "Die Suren bestehen aus Versen, die Ayat (Einzahl: Aya) heißen.")
mc("In welcher Sprache wurde der Koran offenbart?", ["Arabisch", "Hebräisch", "Türkisch", "Persisch"], 0,
   "Für Muslime ist der arabische Text das eigentliche Wort Gottes. Übersetzungen gelten als Deutungen.")
mc("Was ist die Sunna?", ["die überlieferte Lebensweise und die Aussprüche Mohammeds, nach denen sich Muslime richten",
   "ein Gebetsteppich", "ein Fest", "eine Moschee"], 0, "Die Überlieferungen einzelner Aussprüche und Taten heißen Hadithe.")
match("Ordne die fünf Säulen des Islam ihrer Bedeutung zu.",
      [["Schahada", "Glaubensbekenntnis"], ["Salat", "Gebet fünfmal am Tag"], ["Zakat", "Pflichtabgabe für Bedürftige"],
       ["Saum", "Fasten im Ramadan"], ["Hadsch", "Pilgerfahrt nach Mekka"]],
      "Die fünf Säulen sind die wichtigsten Pflichten im Leben eines Muslims.")
mc("Wie oft am Tag beten gläubige Muslime das Pflichtgebet?", ["fünfmal", "einmal", "dreimal", "siebenmal"], 0,
   "Die Gebetszeiten richten sich nach dem Stand der Sonne: Morgendämmerung, Mittag, Nachmittag, Sonnenuntergang und Nacht.")
cloze("Das islamische Glaubensbekenntnis lautet: „Es gibt keinen Gott außer ___, und Mohammed ist der ___ Gottes.“",
      [["Gott", "Allah"], ["Gesandte", "Prophet"]], "Wer die Schahada aufrichtig spricht, wird Muslim.")
mc("In welche Richtung beten Muslime?", ["nach Mekka, zur Kaaba", "nach Osten, egal wo", "nach Jerusalem", "nach Norden"], 0,
   "Die Gebetsrichtung heißt Qibla. In der Moschee zeigt sie die Gebetsnische (Mihrab) an.")
mc("Was ist die Kaaba?", ["ein würfelförmiges Heiligtum in Mekka, das Zentrum der Pilgerfahrt", "ein Gebetsteppich", "ein Buch",
   "ein Feiertag"], 0, "Nach islamischem Glauben wurde die Kaaba von Abraham (Ibrahim) und seinem Sohn Ismael errichtet.")
mc("Was geschieht im Fastenmonat Ramadan?", ["Gesunde erwachsene Muslime essen und trinken von der Morgendämmerung bis zum Sonnenuntergang nichts.",
   "Muslime essen einen Monat lang nichts, auch nachts nicht.", "Muslime fasten nur am Freitag.", "Muslime essen nur Süßigkeiten."], 0,
   "Kranke, Schwangere, Reisende und Kinder sind vom Fasten befreit. Nach Sonnenuntergang wird das Fasten gemeinsam gebrochen (Iftar).")
tf("Der Ramadan findet jedes Jahr zur gleichen Jahreszeit statt.", False,
   "Falsch. Weil der islamische Kalender ein Mondkalender ist, verschiebt sich der Ramadan jedes Jahr um etwa elf Tage.")
match("Ordne jedes islamische Fest seinem Anlass zu.",
      [["Fest des Fastenbrechens (Zuckerfest)", "Ende des Ramadan"], ["Opferfest", "Erinnerung an Abrahams Bereitschaft, seinen Sohn zu opfern"]],
      "Das Opferfest fällt in die Zeit der Pilgerfahrt. Es ist das höchste Fest im Islam.")
mc("Wie heißt das islamische Gotteshaus?", ["Moschee", "Synagoge", "Kirche", "Tempel"], 0,
   "Moschee bedeutet „Ort der Niederwerfung“. Freitags findet dort das gemeinsame Mittagsgebet mit Predigt statt.")
match("Ordne jeden Begriff rund um die Moschee seiner Bedeutung zu.",
      [["Minarett", "Turm der Moschee"], ["Muezzin", "Gebetsrufer"], ["Imam", "Vorbeter"], ["Mihrab", "Gebetsnische Richtung Mekka"],
       ["Minbar", "Kanzel für die Freitagspredigt"]], "In Moscheen gibt es keine Bilder von Menschen, sondern Schrift und Ornamente.")
mc("Welcher Wochentag ist für das gemeinsame Gebet in der Moschee besonders wichtig?", ["Freitag", "Samstag", "Sonntag", "Montag"], 0,
   "Das Freitagsgebet zur Mittagszeit wird in Gemeinschaft gebetet. Freitag ist aber kein Ruhetag wie Sabbat oder Sonntag.")
mc("Warum gibt es in Moscheen keine Bilder von Menschen oder Tieren?", ["um zu verhindern, dass Bilder statt Gott verehrt werden",
   "weil Farben verboten sind", "weil Moscheen immer dunkel sind", "weil dort niemand malen kann"], 0,
   "Stattdessen sind Moscheen mit Kalligrafie (Schönschrift) und geometrischen Mustern (Arabesken) geschmückt.")
mc("Was bedeutet „halal“?", ["nach islamischen Regeln erlaubt", "verboten", "teuer", "scharf gewürzt"], 0,
   "Das Gegenteil ist „haram“ (verboten). Verboten sind zum Beispiel Schweinefleisch und Alkohol.")
match("Ordne jeden islamischen Speisebegriff zu.", [["halal", "erlaubt"], ["haram", "verboten"]],
      "Ähnlich unterscheidet das Judentum zwischen koscher und nicht koscher.")
multi("Welche ethischen Grundaussagen sind im Islam wichtig?", ["Barmherzigkeit", "Gerechtigkeit", "Fürsorge für Arme und Waisen",
      "Gastfreundschaft", "Rache an Andersgläubigen", "Gier nach Reichtum"], [0, 1, 2, 3],
      "Jede Sure des Korans außer einer beginnt mit „Im Namen Gottes, des Barmherzigen, des Gnädigen“.")
mc("Mit welchen Worten beginnen fast alle Suren des Korans?", ["„Im Namen Gottes, des Barmherzigen, des Gnädigen“", "„Am Anfang war das Wort“",
   "„Höre, Israel“", "„Vater unser im Himmel“"], 0, "Diese Formel heißt Basmala. Sie wird auch vor vielen alltäglichen Handlungen gesprochen.")
mc("Welche Personen aus der Bibel gelten auch im Islam als Propheten?", ["Abraham, Mose und Jesus", "Zeus und Apollon", "Buddha und Konfuzius",
   "Luther und Calvin"], 0, "Im Koran heißen sie Ibrahim, Musa und Isa. Jesus wird als großer Prophet verehrt, aber nicht als Sohn Gottes.")
tf("Jesus wird im Koran als Prophet verehrt.", True, "Richtig. Auch Maria (Maryam) wird im Koran sehr geachtet; eine Sure trägt ihren Namen.")
mc("Was ist der Hadsch?", ["die Pilgerfahrt nach Mekka, die jeder Muslim einmal im Leben machen soll, wenn er gesund ist und es sich leisten kann",
   "ein tägliches Gebet", "ein Fastenmonat", "eine Spende"], 0, "Jedes Jahr pilgern Millionen Muslime nach Mekka.")
mc("Was ist die Zakat?", ["eine Pflichtabgabe vom Vermögen für Arme und Bedürftige", "ein Gebet am Morgen", "ein Kleidungsstück",
   "ein Pilgerort"], 0, "Die Zakat beträgt meist 2,5 Prozent des Vermögens, das über einem bestimmten Mindestbetrag liegt.")
match("Ordne die beiden großen Glaubensrichtungen des Islam zu.",
      [["Sunniten", "größte Glaubensrichtung, etwa 85 bis 90 Prozent der Muslime"], ["Schiiten", "sehen Ali, den Schwiegersohn Mohammeds, als rechtmäßigen Nachfolger"]],
      "Die Spaltung entstand im Streit um die Nachfolge Mohammeds. In Iran sind die meisten Muslime Schiiten.")
mc("Welches Wort im Deutschen stammt aus dem Arabischen?", ["Zucker", "Brot", "Haus", "Wasser"], 0,
   "Viele Wörter kamen über den Handel und über das muslimische Spanien nach Europa, z. B. Zucker, Kaffee, Sofa, Matratze, Ziffer.")
multi("Welche dieser Wörter sind aus dem Arabischen ins Deutsche gelangt?", ["Algebra", "Kaffee", "Matratze", "Ziffer", "Kartoffel", "Fenster"],
      [0, 1, 2, 3], "Kartoffel kommt aus dem Italienischen, Fenster aus dem Lateinischen.")
mc("Welcher Gelehrte aus Bagdad gab mit seinem Namen dem Wort „Algorithmus“ seinen Ursprung?", ["al-Chwarizmi", "Ibn Sina", "Saladin",
   "Harun ar-Raschid"], 0, "Al-Chwarizmi lebte im 9. Jahrhundert. Aus dem Titel eines seiner Bücher stammt auch das Wort „Algebra“.")
mc("Welcher muslimische Arzt und Philosoph (lateinisch Avicenna) schrieb ein Medizinbuch, das in Europa jahrhundertelang benutzt wurde?",
   ["Ibn Sina", "al-Chwarizmi", "Mohammed", "Ibn Battuta"], 0, "Sein „Kanon der Medizin“ wurde an europäischen Universitäten bis in die frühe Neuzeit gelehrt.")
tf("Über muslimische Gelehrte gelangten Schriften griechischer Philosophen wie Aristoteles im Mittelalter wieder nach Europa.", True,
   "Richtig. Gelehrte wie Ibn Ruschd (Averroes) kommentierten Aristoteles. Ihre Schriften wurden ins Lateinische übersetzt.")
mc("Wie kamen die „arabischen Ziffern“ (0, 1, 2, ...) nach Europa?", ["Sie stammen aus Indien und wurden über arabische Gelehrte nach Europa vermittelt.",
   "Sie wurden in Rom erfunden.", "Sie stammen aus Griechenland.", "Sie wurden im 20. Jahrhundert erfunden."], 0,
   "Vorher rechnete man in Europa mit römischen Zahlen, die keine Null kannten.")
mc("Welcher berühmte Palast in Spanien zeigt den Einfluss der islamischen Kultur in Europa?", ["die Alhambra in Granada", "der Louvre in Paris",
   "Schloss Neuschwanstein", "der Kölner Dom"], 0, "Muslime herrschten vom 8. bis zum 15. Jahrhundert über Teile Spaniens (al-Andalus).")
mc("Welcher Dichter aus Weimar ließ sich von persisch-islamischer Dichtung zu seinem „West-östlichen Divan“ anregen?",
   ["Johann Wolfgang von Goethe", "Heinrich Heine", "Bertolt Brecht", "Martin Luther"], 0,
   "Goethe bewunderte den persischen Dichter Hafis und beschäftigte sich mit dem Koran.")
mc("Was versteht man unter religiösem Fundamentalismus?", ["das starre Festhalten an einer wörtlichen Auslegung, oft verbunden mit Ablehnung anderer Meinungen",
   "das Studieren der Grundlagen einer Religion", "das Bauen von Fundamenten für Moscheen", "jede Form von Glauben"], 0,
   "Fundamentalismus gibt es in vielen Religionen und Weltanschauungen. Die große Mehrheit der Gläubigen lehnt Gewalt ab.")
mc("Was ist mit „Beliebigkeit“ als Gegenpol zum Fundamentalismus gemeint?", ["eine Haltung, in der alle Werte gleich gültig scheinen und nichts mehr verbindlich ist",
   "besondere Frömmigkeit", "das Einhalten aller Regeln", "eine Sportart"], 0,
   "Der Lehrplan fragt, wie man Traditionen bewahren kann, ohne starr zu werden und ohne alles aufzugeben.")
tf("Die große Mehrheit der Muslime lehnt Gewalt im Namen der Religion ab.", True,
   "Richtig. Terroristen, die sich auf den Islam berufen, sind eine kleine Minderheit. Pauschale Urteile über alle Muslime sind Vorurteile.")
mc("Was bedeutet das arabische Wort „Dschihad“ ursprünglich?", ["Anstrengung, Bemühen auf dem Weg Gottes", "Fest", "Fasten", "Pilgerfahrt"], 0,
   "Viele Muslime verstehen darunter vor allem den inneren Kampf gegen eigene Schwächen.")
mc("Etwa wie viele Muslime leben ungefähr in Deutschland?", ["etwa 5 bis 6 Millionen", "etwa 500", "etwa 50 000", "etwa 60 Millionen"], 0,
   "Viele Muslime in Deutschland haben Familienwurzeln in der Türkei, in arabischen Ländern oder auf dem Balkan, viele sind hier geboren.")
cloze("Das Gegenteil von „halal“ (erlaubt) ist ___.", [["haram"]], "Beide Begriffe regeln zum Beispiel Speisen, aber auch Verhalten.")
free("Der Lehrplan fragt, wie der Islam die Lebensweise von Muslimen prägt. Beschreibe an einem Beispiel (Gebet, Fasten oder Essen), wie Religion den Alltag gestalten kann.",
     "Im Ramadan stehen viele muslimische Familien vor Sonnenaufgang auf, um zu essen. Tagsüber fasten sie und abends brechen sie das Fasten "
     "gemeinsam mit Familie und Freunden. So prägt die Religion den Tagesablauf und stärkt die Gemeinschaft.",
     ["Ein Beispiel aus dem Islam ist sachlich richtig beschrieben.", "Die Auswirkung auf den Alltag wird deutlich.", "Respektvolle Sprache."],
     meinung=False)

# ------------------------------------------------------------------ Judentum, Christentum und Islam im Vergleich
topic("religionen")
mc("Warum nennt man Judentum, Christentum und Islam „abrahamitische Religionen“?", ["Alle drei berufen sich auf Abraham als Stammvater des Glaubens.",
   "Alle drei wurden von Abraham gegründet.", "Alle drei entstanden in Europa.", "Alle drei haben dieselbe heilige Schrift."], 0,
   "Abraham heißt im Islam Ibrahim. Er gilt in allen drei Religionen als Vorbild des Vertrauens auf Gott.")
mc("Was haben Judentum, Christentum und Islam gemeinsam?", ["Sie glauben an einen einzigen Gott (Monotheismus).", "Sie verehren viele Götter.",
   "Sie haben denselben Feiertag in der Woche.", "Sie haben dieselben Speisegebote."], 0,
   "Alle drei sind monotheistische Religionen. Sie unterscheiden sich aber darin, wie sie Gott und seine Offenbarung verstehen.")
match("Ordne jeder Religion ihre heilige Schrift zu.", [["Judentum", "Tanach (mit der Tora)"], ["Christentum", "Bibel (Altes und Neues Testament)"],
      ["Islam", "Koran"]], "Die jüdische Bibel heißt Tanach. Ihr wichtigster Teil ist die Tora.")
match("Ordne jeder Religion ihr Gotteshaus zu.", [["Judentum", "Synagoge"], ["Christentum", "Kirche"], ["Islam", "Moschee"]],
      "In allen drei Gotteshäusern versammelt sich die Gemeinde zum Gebet.")
match("Ordne jeder Religion ihren wöchentlichen besonderen Tag zu.", [["Judentum", "Samstag (Sabbat)"], ["Christentum", "Sonntag"],
      ["Islam", "Freitag (Freitagsgebet)"]], "Sabbat und Sonntag sind Ruhetage. Am Freitag steht im Islam das gemeinsame Gebet im Mittelpunkt.")
match("Ordne jeder Religion ein typisches Symbol zu.", [["Judentum", "Davidstern"], ["Christentum", "Kreuz"], ["Islam", "Halbmond (mit Stern)"]],
      "Der Halbmond ist kein religiöses Gebot, aber ein weit verbreitetes Zeichen für den Islam.")
match("Ordne jeder Religion ihre religiöse Leitungsperson in der Gemeinde zu.", [["Judentum", "Rabbiner"], ["Christentum", "Pfarrer oder Priester"],
      ["Islam", "Imam"]], "Rabbiner und Imame sind vor allem Lehrer und Vorbeter, keine Priester, die zwischen Gott und Mensch vermitteln.")
match("Ordne jedem Speisegebot die Religion zu, in der es gilt.",
      [["koscher essen, Milch und Fleisch trennen", "Judentum"], ["halal essen, kein Alkohol", "Islam"],
       ["Fastenzeit vor Ostern", "Christentum"]], "Sowohl im Judentum als auch im Islam ist Schweinefleisch verboten.")
mc("Welche Stadt ist für Juden, Christen und Muslime heilig?", ["Jerusalem", "Mekka", "Rom", "Kairo"], 0,
   "Juden beten an der Westmauer, Christen besuchen die Grabeskirche, Muslime den Felsendom und die Al-Aqsa-Moschee.")
match("Ordne jedem heiligen Ort in Jerusalem seine Religion zu.", [["Westmauer (Klagemauer)", "Judentum"], ["Grabeskirche", "Christentum"],
      ["Felsendom", "Islam"]], "Auf engem Raum liegen in der Jerusalemer Altstadt Heiligtümer aller drei Religionen.")
mc("Wie wird Jesus in den drei Religionen gesehen?", ["Christentum: Sohn Gottes; Islam: Prophet; Judentum: jüdischer Lehrer, aber nicht der Messias",
   "In allen drei Religionen als Sohn Gottes", "In keiner der drei Religionen wird er erwähnt", "Nur im Islam als Sohn Gottes"], 0,
   "Die Frage, wer Jesus war, ist einer der wichtigsten Unterschiede zwischen den drei Religionen.")
mc("Was bedeutet die christliche Lehre von der Dreifaltigkeit (Trinität)?", ["Der eine Gott zeigt sich als Vater, Sohn und Heiliger Geist.",
   "Es gibt drei verschiedene Götter.", "Gott hat drei Kirchen.", "Christen beten dreimal am Tag."], 0,
   "Judentum und Islam lehnen diese Vorstellung ab und betonen die strenge Einheit Gottes.")
match("Ordne jeder Religion ihre Hilfe für Bedürftige zu.", [["Judentum", "Zedaka (Gerechtigkeit, Spenden)"],
      ["Christentum", "Caritas und Diakonie (Nächstenliebe)"], ["Islam", "Zakat (Pflichtabgabe)"]],
      "Alle drei Religionen verpflichten zur Hilfe für Arme, Kranke und Fremde.")
tf("Die Goldene Regel oder ein ähnlicher Gedanke findet sich im Judentum, im Christentum und im Islam.", True,
   "Richtig. Im Islam heißt es zum Beispiel in einem Hadith: Keiner von euch ist gläubig, solange er nicht seinem Bruder wünscht, was er sich selbst wünscht.")
mc("Welche Religion ist die älteste der drei?", ["das Judentum", "das Christentum", "der Islam", "Alle entstanden gleichzeitig."], 0,
   "Das Christentum entstand vor etwa 2000 Jahren aus dem Judentum, der Islam im 7. Jahrhundert n. Chr.")
order("Ordne die drei Religionen nach ihrer Entstehung.", ["Judentum", "Christentum", "Islam"],
      "Die jüngeren Religionen bauen auf den älteren auf und berufen sich auf dieselben Gestalten wie Abraham und Mose.")
match("Ordne jeder Religion ihre zentrale Gestalt zu.", [["Judentum", "Mose, der die Tora empfing"], ["Christentum", "Jesus Christus"],
      ["Islam", "Mohammed"]], "Nur im Christentum gilt die zentrale Gestalt selbst als göttlich.")
mc("Welche Religion hat weltweit die meisten Anhänger?", ["das Christentum", "der Islam", "das Judentum", "Alle drei sind gleich groß."], 0,
   "Christentum (über 2 Milliarden), Islam (fast 2 Milliarden), Judentum (etwa 15 Millionen).")
mc("Welche der drei Religionen hat weltweit die wenigsten Anhänger?", ["das Judentum", "das Christentum", "der Islam", "keine, alle sind gleich groß"], 0,
   "Weltweit gibt es etwa 15 Millionen Juden. Viele leben in Israel und in den USA.")
mc("Welches Theaterstück von Gotthold Ephraim Lessing enthält die berühmte Ringparabel über die drei Religionen?", ["Nathan der Weise",
   "Faust", "Wilhelm Tell", "Emilia Galotti"], 0, "Das Stück erschien 1779. Es ist ein Werk der Aufklärung und wirbt für Toleranz.")
mc("Was ist die Botschaft der Ringparabel in Lessings „Nathan der Weise“?", ["Welche Religion die wahre ist, zeigt sich nicht durch Streit, sondern durch gutes, liebevolles Handeln.",
   "Nur eine Religion ist wahr, die anderen sind Betrug.", "Religionen sind unwichtig.", "Man soll keine Ringe tragen."], 0,
   "Ein Vater lässt zwei Kopien seines kostbaren Rings anfertigen und gibt jedem seiner drei Söhne einen. Niemand kann den echten erkennen.")
cloze("In Lessings Ringparabel stehen die drei Ringe für Judentum, ___ und ___.", [["Christentum", "Islam"], ["Islam", "Christentum"]],
      "Der Richter rät den Söhnen, die Echtheit ihres Rings durch ihr Verhalten zu beweisen.")
short("Wie heißt der Weise in Lessings Stück, der die Ringparabel erzählt?", ["Nathan", "Nathan der Weise"],
      "Nathan ist ein jüdischer Kaufmann. Er erzählt die Parabel dem Sultan Saladin.")
mc("Was bedeutet „interreligiöser Dialog“?", ["das respektvolle Gespräch zwischen Angehörigen verschiedener Religionen", "ein Streit um den richtigen Glauben",
   "ein Gebet in einer fremden Sprache", "ein Fernsehprogramm"], 0,
   "Ziel ist, einander besser zu verstehen, Vorurteile abzubauen und friedlich zusammenzuleben.")
mc("Was bedeutet Ökumene?", ["die Zusammenarbeit der verschiedenen christlichen Kirchen", "eine Pilgerfahrt nach Mekka",
   "ein jüdisches Fest", "eine Moschee"], 0, "Ökumene kommt vom griechischen „oikumene“ (die ganze bewohnte Erde).")
match("Ordne jede christliche Konfession einem Merkmal zu.", [["katholisch", "Papst in Rom als Oberhaupt"],
      ["evangelisch", "geht auf die Reformation Martin Luthers zurück"], ["orthodox", "vor allem in Ost- und Südosteuropa verbreitet"]],
      "In Thüringen gehören die meisten Christen der evangelischen Kirche an.")
mc("Welches Recht schützt in Deutschland die freie Ausübung jeder Religion?", ["die Religionsfreiheit (Artikel 4 Grundgesetz)", "das Wahlrecht",
   "die Pressefreiheit", "das Mietrecht"], 0, "Zur Religionsfreiheit gehört auch das Recht, keiner Religion anzugehören.")
tf("Zur Religionsfreiheit gehört auch das Recht, keine Religion zu haben.", True,
   "Richtig. In Thüringen gehören viele Menschen keiner Religionsgemeinschaft an. Auch ihre Weltanschauung ist geschützt.")
match("Ordne jedes Fest seiner Religion zu.", [["Chanukka", "Judentum (Lichterfest)"], ["Pfingsten", "Christentum"], ["Fest des Fastenbrechens", "Islam"],
      ["Jom Kippur", "Judentum (Versöhnungstag)"]], "Jede Religion hat einen eigenen Festkalender.")
match("Ordne jede Fastenzeit ihrer Religion zu.", [["Ramadan", "Islam"], ["Passionszeit vor Ostern", "Christentum"],
      ["Jom Kippur", "Judentum"]], "Fasten soll in allen drei Religionen helfen, sich auf Gott und das Wesentliche zu besinnen.")
mc("Welches Gebot findet sich sowohl in den Zehn Geboten als auch sinngemäß im Koran?", ["nicht töten, nicht stehlen, die Eltern ehren",
   "den Sonntag heiligen", "jeden Tag Brot backen", "nur Hebräisch sprechen"], 0,
   "Viele ethische Grundsätze teilen die drei Religionen, etwa den Schutz des Lebens und die Achtung der Eltern.")
multi("Welche Gestalten kommen in der jüdischen Bibel, der christlichen Bibel und im Koran vor?", ["Abraham", "Mose", "Noah",
      "Mohammed", "Paulus"], [0, 1, 2], "Mohammed kommt nur im Koran vor, Paulus nur im Neuen Testament.")
tf("Im Judentum gilt Jesus als der Messias.", False,
   "Falsch. Das Judentum erwartet den Messias noch. Christen glauben, dass Jesus der Messias (griechisch: Christus) ist.")
mc("Was bedeutet der Titel „Christus“?", ["der Gesalbte (griechisch für hebräisch „Messias“)", "der Nachname Jesu", "Sohn des Josef",
   "der Prophet"], 0, "Christen nennen Jesus „Christus“, weil sie in ihm den erwarteten Retter sehen.")
match("Ordne jedes Gebet oder Bekenntnis seiner Religion zu.", [["Schma Israel („Höre, Israel“)", "Judentum"], ["Vaterunser", "Christentum"],
      ["Schahada", "Islam"]], "Jede Religion hat ein zentrales Gebet oder Bekenntnis.")
mc("Welche Pilgerfahrt gehört zu den Pflichten im Islam?", ["Hadsch nach Mekka", "Jakobsweg nach Santiago de Compostela", "Reise nach Rom",
   "Reise zum Sinai"], 0, "Auch Christen pilgern, z. B. auf dem Jakobsweg, aber das ist keine Pflicht.")
mc("Woran erinnert das christliche Abendmahl?", ["an das letzte Mahl Jesu mit seinen Jüngern", "an den Auszug aus Ägypten",
   "an die Hidschra", "an die Erschaffung der Welt"], 0, "Brot und Wein stehen dabei für Leib und Blut Christi.")
mc("Welche Kopfbedeckung tragen jüdische Männer beim Gebet, viele auch im Alltag?", ["Kippa", "Turban", "Mitra", "Helm"], 0,
   "Die Kippa ist ein Zeichen der Ehrfurcht vor Gott.")
tf("Juden, Christen und Muslime sehen in Gott den Schöpfer der Welt.", True,
   "Richtig. Alle drei Religionen glauben an Gott als Schöpfer, der die Welt und die Menschen geschaffen hat.")
mc("Was ist eine Gemeinsamkeit der Ethik aller drei Religionen?", ["die Verantwortung für Schwache, Arme und Fremde",
   "das Verbot, Musik zu hören", "die Pflicht, in einem bestimmten Land zu wohnen", "das Gebot, nur Fisch zu essen"], 0,
   "In allen drei heiligen Schriften gibt es Gebote zum Schutz von Witwen, Waisen und Fremden.")
mc("Was bedeutet Säkularisierung?", ["Religion verliert in Staat und Gesellschaft an Einfluss.", "Alle werden religiös.",
   "Eine neue Kirche wird gebaut.", "Ein Fest wird gefeiert."], 0,
   "In Deutschland sind Staat und Kirche getrennt. Der Staat ist zu religiöser Neutralität verpflichtet.")
mc("Welche Aussage über das Verhältnis von Staat und Religion in Deutschland ist richtig?",
   ["Es gibt keine Staatskirche; der Staat verhält sich neutral gegenüber den Religionen.", "Das Christentum ist Staatsreligion.",
    "Der Staat schreibt jedem eine Religion vor.", "Religionen sind verboten."], 0,
   "So steht es im Grundgesetz (Artikel 140 mit Bezug auf die Weimarer Reichsverfassung).")
multi("Wie kann man Angehörigen anderer Religionen respektvoll begegnen?", ["Fragen stellen, statt zu urteilen", "religiöse Feste und Regeln achten",
      "sich über Unterschiede informieren", "sich über religiöse Kleidung lustig machen", "alle Gläubigen einer Religion für gleich halten"], [0, 1, 2],
      "Respekt heißt nicht, alles zu teilen, sondern den anderen als gleichwertig anzuerkennen.")
match("Ordne jede Lebenswende dem jüdischen, christlichen oder islamischen Brauch zu.",
      [["Bar Mizwa", "jüdische religiöse Mündigkeit mit 13"], ["Konfirmation", "evangelische Bestätigung der Taufe"],
       ["Aqiqa", "islamische Feier nach der Geburt eines Kindes"]], "Alle drei Religionen begleiten wichtige Lebensabschnitte mit Feiern.")
cloze("Judentum, Christentum und Islam sind ___ Religionen, weil sie an einen einzigen Gott glauben.",
      [["monotheistische", "monotheistisch"]], "monos = allein, theos = Gott.")
short("Wie nennt man die jüdische Bibel?", ["Tanach", "Tenach", "TaNaCh", "der Tanach", "Tanakh"],
      "Tanach ist ein Kurzwort aus den Anfangsbuchstaben der drei Teile: Tora (Weisung), Nevi'im (Propheten), Ketuvim (Schriften).")
free("Welche Gemeinsamkeit der drei abrahamitischen Religionen findest du für das Zusammenleben heute am wichtigsten? Begründe.",
     "Am wichtigsten finde ich, dass alle drei Religionen die Hilfe für Arme und Fremde fordern. Wenn Menschen sich darauf besinnen, "
     "können sie gemeinsam etwas für andere tun, statt über Unterschiede zu streiten.",
     ["Eine sachlich richtige Gemeinsamkeit ist genannt.", "Die Wahl ist begründet.", "Ein Bezug zum heutigen Zusammenleben wird hergestellt."])

mc("Welcher jüdische Gelehrte des Mittelalters schrieb wichtige Werke über Glaube und Vernunft und wird auch von Muslimen und Christen geschätzt?",
   ["Moses Maimonides", "Martin Luther", "Ibn Sina", "Thomas Müntzer"], 0,
   "Maimonides (um 1138–1204) lebte im muslimischen Spanien und in Ägypten. Er war Arzt und Philosoph.")
tf("In Deutschland gibt es Religionsunterricht für verschiedene Religionen und für Schüler ohne Religionsbekenntnis das Fach Ethik.", True,
   "Richtig. In Thüringen können Schülerinnen und Schüler zwischen Religionsunterricht und Ethik wählen.")

# ------------------------------------------------------------------ Mensch, Natur und Technik
topic("technik")
mc("Was bedeutet es, dass der Mensch ein „Natur- und Kulturwesen“ ist?", ["Er ist Teil der Natur, gestaltet aber seine Umwelt durch Kultur und Technik.",
   "Er lebt nur in der Natur.", "Er hat mit der Natur nichts zu tun.", "Er ist nur ein Kulturwesen ohne Körper."], 0,
   "Der Mensch braucht Nahrung, Luft und Schlaf wie andere Lebewesen. Zugleich erschafft er Sprache, Werkzeuge, Kunst und Regeln.")
mc("Was versteht man unter „Kultur“ im weiten Sinne?", ["alles, was der Mensch selbst geschaffen hat, im Unterschied zur Natur",
   "nur Theater und Museen", "nur Landwirtschaft", "nur Musik"], 0, "Das Wort kommt vom lateinischen „colere“ (pflegen, bebauen). Zuerst meinte es den Ackerbau.")
match("Ordne jedes Beispiel Natur oder Kultur zu.", [["ein Wald, der von selbst gewachsen ist", "Natur"], ["ein angelegter Park mit Wegen", "Kultur"]],
      "Vieles, was wir als Natur empfinden, ist vom Menschen gestaltet, z. B. Felder und Forste.")
mc("Der Philosoph Arnold Gehlen nannte den Menschen ein „Mängelwesen“. Was meinte er?",
   ["Der Mensch hat keine Krallen, kein Fell und wenig Instinkte und muss deshalb Kultur und Technik schaffen, um zu überleben.",
    "Der Mensch macht viele Fehler in der Schule.", "Der Mensch ist schlechter als Tiere.", "Der Mensch braucht keine Werkzeuge."], 0,
   "Was dem Menschen von Natur aus fehlt, gleicht er durch Werkzeuge, Kleidung, Häuser und Zusammenarbeit aus.")
mc("Was bedeutet der lateinische Ausdruck „Homo faber“?", ["der Mensch als Hersteller und Werkzeugmacher", "der weise Mensch",
   "der spielende Mensch", "der schlafende Mensch"], 0, "Homo sapiens heißt „der weise Mensch“, Homo ludens „der spielende Mensch“.")
match("Ordne jedem lateinischen Ausdruck seine Bedeutung zu.", [["Homo faber", "der schaffende, technische Mensch"],
      ["Homo sapiens", "der verständige, weise Mensch"], ["Homo ludens", "der spielende Mensch"]],
      "Jeder Ausdruck betont eine andere Seite des Menschen.")
order("Ordne die technischen Erfindungen nach ihrer Entstehung.", ["Nutzung des Feuers", "Rad", "Buchdruck mit beweglichen Lettern",
      "Dampfmaschine", "Computer", "Smartphone"], "Die Abstände zwischen großen Erfindungen sind im Lauf der Geschichte immer kürzer geworden.")
mc("Wer erfand um 1450 in Mainz den Buchdruck mit beweglichen Lettern?", ["Johannes Gutenberg", "James Watt", "Carl Benz", "Konrad Zuse"], 0,
   "Bücher konnten nun schnell und billig hergestellt werden. Wissen und Ideen, z. B. der Reformation, verbreiteten sich viel schneller.")
match("Ordne jede Erfindung ihrem Erfinder zu.", [["Buchdruck", "Johannes Gutenberg"], ["verbesserte Dampfmaschine", "James Watt"],
      ["Automobil mit Benzinmotor", "Carl Benz"], ["programmierbarer Computer Z3", "Konrad Zuse"]],
      "Viele Erfindungen beruhen auf der Arbeit vieler Menschen. Die Genannten haben entscheidende Schritte gemacht.")
mc("Welche Erfindung trieb im 18. und 19. Jahrhundert die Industrielle Revolution an?", ["die Dampfmaschine", "das Smartphone",
   "das Rad", "die Windmühle"], 0, "Mit Dampfmaschinen konnten Fabriken, Lokomotiven und Schiffe angetrieben werden.")
mc("Was war die Neolithische Revolution in der Jungsteinzeit?", ["der Übergang vom Jagen und Sammeln zu Ackerbau, Viehzucht und Sesshaftigkeit",
   "die Erfindung des Computers", "eine Revolution in Frankreich", "die Entdeckung Amerikas"], 0,
   "Mit dem Ackerbau begann der Mensch, die Natur gezielt umzugestalten: Wälder wurden gerodet, Tiere gezähmt.")
mc("Welcher Mythos wird oft als Bild für das Verhältnis von Mensch und Technik gedeutet?", ["Prometheus bringt den Menschen das Feuer.",
   "Narziss sieht sein Spiegelbild.", "Orpheus singt.", "Odysseus fährt nach Hause."], 0,
   "Das Feuer steht für Technik: Es wärmt und hilft, kann aber auch zerstören.")
mc("Was ist mit der „Ambivalenz“ der Technik gemeint?", ["Technik kann zum Nutzen und zum Schaden eingesetzt werden.",
   "Technik ist immer gut.", "Technik ist immer schlecht.", "Technik funktioniert nur manchmal."], 0,
   "Ein Messer kann zum Brotschneiden oder als Waffe dienen. Entscheidend ist, wie der Mensch Technik nutzt.")
match("Ordne jeder Technik einen Nutzen und eine Gefahr zu.",
      [["Kernspaltung", "Strom erzeugen – aber auch Atombomben und radioaktiver Abfall"],
       ["Dynamit", "Tunnel bauen – aber auch Waffen"], ["Internet", "Wissen teilen – aber auch Falschmeldungen und Cybermobbing"],
       ["Auto", "Mobilität – aber auch Unfälle und Abgase"]], "Fast jede Technik ist ambivalent.")
mc("Welcher Erfinder des Dynamits stiftete mit seinem Vermögen die nach ihm benannten Preise, darunter den Friedensnobelpreis?",
   ["Alfred Nobel", "Albert Einstein", "Thomas Edison", "Carl Zeiss"], 0,
   "Nobel erlebte, wie seine Erfindung auch für Krieg genutzt wurde. Die Nobelpreise werden seit 1901 verliehen.")
mc("Welcher Philosoph prägte den Satz „Wissen ist Macht“?", ["Francis Bacon", "Sokrates", "Kant", "Sartre"], 0,
   "Bacon (1561–1626) meinte: Wer die Natur versteht, kann sie beherrschen und für die Menschen nutzen.")
mc("René Descartes schrieb, der Mensch solle „Herr und Besitzer der Natur“ werden. Was kritisieren Umweltethiker daran?",
   ["Die Natur wird nur als Mittel für den Menschen gesehen, nicht als etwas mit eigenem Wert.", "Descartes war gegen Wissenschaft.",
    "Der Satz ist zu kurz.", "Descartes wollte die Natur schützen."], 0, "Diese Sicht hat viel Fortschritt ermöglicht, aber auch zur Ausbeutung der Natur beigetragen.")
mc("Welches Gedicht von Goethe warnt davor, Kräfte zu entfesseln, die man nicht mehr beherrschen kann?", ["Der Zauberlehrling", "Der Erlkönig",
   "Das Heidenröslein", "Prometheus"], 0, "„Die ich rief, die Geister, werd ich nun nicht los.“ Der Satz wird oft auf Technik bezogen.")
cloze("Aus Goethes „Zauberlehrling“ stammt der Vers: „Die ich rief, die ___, werd ich nun nicht los.“", [["Geister"]],
      "Der Lehrling verzaubert einen Besen, der Wasser trägt, kann ihn aber nicht mehr stoppen.")
mc("Welcher Roman von Mary Shelley erzählt von einem Wissenschaftler, der künstliches Leben erschafft und die Kontrolle verliert?",
   ["Frankenstein", "Robinson Crusoe", "Faust", "Moby Dick"], 0,
   "Der Roman erschien 1818. Er fragt nach der Verantwortung von Wissenschaftlern für ihre Schöpfungen.")
mc("Was versteht man unter Technikfolgenabschätzung?", ["Man untersucht vor der Einführung einer Technik ihre möglichen Folgen für Mensch und Umwelt.",
   "Man repariert kaputte Geräte.", "Man zählt die Erfindungen eines Jahres.", "Man verkauft Technik."], 0,
   "Der Deutsche Bundestag hat dafür ein eigenes Büro, das die Abgeordneten berät.")
multi("Welche Eingriffe in die Natur durch Technik haben heute große Dimensionen?", ["Klimawandel durch Verbrennung von Kohle, Öl und Gas",
      "Abholzung von Regenwäldern", "Plastikmüll in den Meeren", "Gänseblümchen pflücken", "Sterne beobachten"], [0, 1, 2],
      "Der Mensch verändert die Erde inzwischen so stark, dass Forscher vom Zeitalter des Menschen sprechen.")
short("Wie nennen manche Forscher das heutige Erdzeitalter, in dem der Mensch die Erde entscheidend verändert?", ["Anthropozän", "das Anthropozän"],
      "anthropos = Mensch. Der Begriff zeigt, wie groß der Einfluss des Menschen auf Klima, Böden und Artenvielfalt geworden ist.", exact=False)
mc("Was bedeutet „Dual Use“ bei Technik?", ["Eine Technik kann sowohl zivil (friedlich) als auch militärisch genutzt werden.",
   "Ein Gerät hat zwei Knöpfe.", "Zwei Menschen teilen sich ein Gerät.", "Eine Technik funktioniert nur doppelt."], 0,
   "Beispiele sind Drohnen, Satelliten oder bestimmte Chemikalien.")
tf("Künstliche Intelligenz kann Menschen bei vielen Aufgaben helfen, wirft aber auch ethische Fragen auf, z. B. zu Datenschutz und Verantwortung.", True,
   "Richtig. Wer haftet, wenn eine KI einen Fehler macht? Darf eine KI über Menschen entscheiden? Solche Fragen diskutiert die Technikethik.")
mc("Welche ethische Frage stellt sich bei selbstfahrenden Autos besonders?", ["Wie soll das Auto in einer unvermeidbaren Unfallsituation entscheiden?",
   "Welche Farbe soll das Auto haben?", "Wie schnell lädt der Akku?", "Wie viele Sitze braucht es?"], 0,
   "Das erinnert an das Trolley-Problem. In Deutschland hat eine Ethik-Kommission dazu 2017 Regeln vorgeschlagen.")
mc("Was ist Digitalisierung?", ["die Umwandlung von Informationen und Abläufen in digitale Daten und Computerprozesse",
   "das Zählen mit den Fingern", "der Bau von Straßen", "das Pflanzen von Bäumen"], 0,
   "Digitalisierung verändert Arbeit, Schule, Freizeit und Kommunikation.")
multi("Welche Chancen bietet die Digitalisierung?", ["schneller Zugang zu Wissen", "Kontakt über große Entfernungen", "neue Berufe",
      "garantiert keine Fehlinformationen", "kein Stromverbrauch"], [0, 1, 2], "Digitale Geräte und Rechenzentren verbrauchen allerdings viel Energie.")
multi("Welche Risiken bringt die Digitalisierung mit sich?", ["Datenmissbrauch", "Abhängigkeit von Bildschirmmedien", "Verbreitung von Falschmeldungen",
      "bessere Luft", "mehr Bewegung für alle"], [0, 1, 2], "Medienkompetenz hilft, die Chancen zu nutzen und die Risiken zu begrenzen.")
mc("Welches Unternehmen aus Jena (Thüringen) wurde durch optische Technik wie Mikroskope und Linsen weltberühmt?", ["Carl Zeiss", "Siemens",
   "Volkswagen", "Bosch"], 0, "Carl Zeiss gründete 1846 in Jena eine Werkstatt. Gemeinsam mit Ernst Abbe machte er die Optik zur Wissenschaft.")
mc("Welche Aussage beschreibt eine verantwortliche Techniknutzung?", ["Ich überlege, welche Folgen mein Umgang mit Technik für mich, andere und die Umwelt hat.",
   "Ich kaufe jedes Jahr ein neues Handy, auch wenn das alte funktioniert.", "Ich nutze Technik ohne nachzudenken.",
   "Technik geht mich nichts an."], 0, "Auch Reparieren, Teilen und bewusster Konsum gehören zu verantwortlicher Techniknutzung.")
tf("Technik ist an sich weder gut noch böse; entscheidend ist, wie Menschen sie einsetzen.", True,
   "Richtig. Diese Sicht nennt man Neutralitätsthese. Kritiker sagen, manche Techniken (z. B. Atomwaffen) seien von vornherein gefährlich.")
mc("Welcher deutsche Philosoph des 20. Jahrhunderts meinte, die moderne Technik verändere auch das Denken der Menschen über die Natur?",
   ["Martin Heidegger", "Thales", "Homer", "Aristoteles"], 0,
   "Heidegger meinte, in der modernen Technik werde die Natur nur noch als Vorrat gesehen, den man ausnutzt.")
match("Ordne jede Epoche der Technikgeschichte ihrer typischen Energiequelle zu.",
      [["Jungsteinzeit", "Muskelkraft von Mensch und Tier"], ["Industrielle Revolution", "Kohle und Dampf"],
       ["20. Jahrhundert", "Erdöl und Elektrizität"], ["heute und Zukunft", "zunehmend Wind und Sonne"]],
      "Jede neue Energiequelle hat Leben und Arbeit der Menschen stark verändert.")
mc("Welche Folge hatte die Industrialisierung für viele Menschen im 19. Jahrhundert?", ["Viele zogen vom Land in die Städte, um in Fabriken zu arbeiten.",
   "Alle wurden sofort reich.", "Niemand musste mehr arbeiten.", "Die Städte wurden leerer."], 0,
   "Die Arbeit in Fabriken war oft hart und schlecht bezahlt, auch Kinder mussten arbeiten.")
mc("Welcher Satz drückt eine technikkritische Haltung aus?", ["„Nicht alles, was technisch machbar ist, dürfen wir auch tun.“",
   "„Je mehr Technik, desto besser.“", "„Technik löst alle Probleme.“", "„Über Folgen muss man nicht nachdenken.“"], 0,
   "Die Frage „Dürfen wir alles, was wir können?“ ist eine Grundfrage der Technikethik.")
cloze("Die Frage „Dürfen wir alles, was wir ___?“ ist eine Grundfrage der Technikethik.", [["können"]],
      "Technisches Können allein beantwortet nicht, ob etwas auch gut ist.")
mc("Was bedeutet „Nachhaltigkeit“ im Zusammenhang mit Technik?", ["Technik so nutzen, dass auch künftige Generationen gut leben können",
   "Technik möglichst schnell wegwerfen", "nur alte Technik benutzen", "Technik nur nachts nutzen"], 0,
   "Der Begriff stammt aus der Forstwirtschaft: Man soll nicht mehr Holz schlagen, als nachwächst.")
tf("Der Begriff Nachhaltigkeit stammt ursprünglich aus der Forstwirtschaft.", True,
   "Richtig. Hans Carl von Carlowitz forderte 1713, nur so viel Holz zu schlagen, wie nachwachsen kann.")
mc("Welches Beispiel zeigt, wie Technik die Wahrnehmung der Welt erweitert?", ["Mit dem Mikroskop erkennt man Zellen, mit dem Teleskop ferne Galaxien.",
   "Mit einer Sonnenbrille sieht man dunkler.", "Mit einem Hammer kann man Nägel einschlagen.", "Mit einem Löffel kann man essen."], 0,
   "Technik ermöglicht Wissen, das mit bloßen Sinnen nicht erreichbar wäre.")
mc("Was versteht man unter „geplanter Obsoleszenz“?", ["Hersteller bauen Geräte angeblich so, dass sie früher kaputtgehen, damit man neue kauft.",
   "Geräte werden besonders langlebig gebaut.", "Geräte werden kostenlos repariert.", "Geräte werden nur geplant, aber nie gebaut."], 0,
   "Ob und wie oft das geschieht, ist umstritten. Die EU fördert inzwischen ein „Recht auf Reparatur“.")
order("Ordne die Entwicklung der Kommunikationstechnik.", ["Brief mit Boten", "Telegraf", "Telefon", "Internet", "Smartphone mit Messenger"],
      "Nachrichten, für die man früher Wochen brauchte, sind heute in Sekunden um die Welt.")
match("Ordne die Begriffe Technik, Natur und Kultur ihrer Erklärung zu.", [["Technik", "vom Menschen geschaffene Mittel, um Ziele zu erreichen"],
      ["Natur", "das, was ohne Zutun des Menschen entsteht"], ["Kultur", "alles, was der Mensch gestaltet und schafft"]],
      "Technik ist ein Teil der Kultur.")
free("Nenne eine technische Erfindung, die dein Leben besonders prägt, und beschreibe einen Nutzen und eine Gefahr.",
     "Das Smartphone prägt mein Leben stark. Ein Nutzen ist, dass ich jederzeit meine Familie erreichen und Informationen finden kann. "
     "Eine Gefahr ist, dass man zu viel Zeit damit verbringt und weniger schläft oder sich bewegt.",
     ["Eine Erfindung ist genannt.", "Ein Nutzen ist beschrieben.", "Eine Gefahr ist beschrieben."], meinung=False)
free("Sollten Roboter oder künstliche Intelligenz in Zukunft Lehrkräfte ersetzen? Begründe deine Meinung.",
     "Ich finde, KI kann Lehrkräfte unterstützen, etwa beim Üben, aber nicht ersetzen. Lehrkräfte merken, wie es einem geht, und können "
     "ermutigen. Das kann eine Maschine nicht wirklich.",
     ["Eine klare Position ist erkennbar.", "Mindestens zwei Gründe sind genannt.", "Ganze Sätze, eigene Worte."])

mc("Was unterscheidet ein einfaches Werkzeug wie einen Hammer von einer Maschine?", ["Ein Werkzeug wird mit eigener Muskelkraft geführt, eine Maschine nutzt eine andere Antriebskraft.",
   "Werkzeuge sind immer größer als Maschinen.", "Maschinen gab es schon in der Steinzeit, Werkzeuge erst heute.", "Es gibt keinen Unterschied."], 0,
   "Mit Maschinen und später Computern wurde die Arbeit immer stärker von Technik übernommen.")
mc("Welche Folge hatte der Buchdruck für die Reformation Martin Luthers?", ["Seine Schriften und seine Bibelübersetzung verbreiteten sich schnell in großer Zahl.",
   "Luther konnte nicht mehr schreiben.", "Bücher wurden verboten.", "Niemand interessierte sich für seine Ideen."], 0,
   "Technik verändert Kultur: Ohne den Buchdruck hätte sich die Reformation kaum so schnell ausgebreitet.")
multi("Welche Geräte sind Beispiele dafür, wie Technik Menschen mit Behinderung Teilhabe ermöglicht?", ["Hörgerät", "Rollstuhl",
      "Vorlesefunktion am Computer", "Kaugummi", "Sonnenschirm"], [0, 1, 2],
      "Technik kann Barrieren abbauen. Das ist ein Beispiel für ihren großen Nutzen.")
mc("Was versteht man unter „Fortschrittsoptimismus“?", ["die Überzeugung, dass technischer Fortschritt das Leben der Menschen stetig verbessert",
   "die Angst vor jeder neuen Technik", "die Ablehnung von Wissenschaft", "ein Hobby von Erfindern"], 0,
   "Im 19. Jahrhundert war dieser Glaube weit verbreitet. Kriege und Umweltzerstörung haben ihn später erschüttert.")

# ------------------------------------------------------------------ Umweltethik und Verantwortung für die Natur
topic("umweltethik")
mc("Womit beschäftigt sich die Umweltethik?", ["mit der Frage, wie der Mensch mit Natur, Tieren und Umwelt verantwortungsvoll umgehen soll",
   "mit dem Bau von Häusern", "mit der Wettervorhersage", "mit Rechenaufgaben"], 0,
   "Umweltethik fragt zum Beispiel: Hat die Natur einen eigenen Wert? Was schulden wir künftigen Generationen?")
match("Ordne jeder umweltethischen Position ihre Kernaussage zu.",
      [["Anthropozentrismus", "Nur der Mensch hat einen eigenen moralischen Wert."], ["Pathozentrismus", "Alle leidensfähigen Wesen zählen moralisch."],
       ["Biozentrismus", "Alles Lebendige hat einen eigenen Wert."], ["Ökozentrismus (Holismus)", "Die ganze Natur mit Arten und Ökosystemen hat Wert."]],
      "Die Positionen unterscheiden sich darin, wie weit der Kreis der Wesen reicht, die moralisch zählen.")
mc("Was steht im Mittelpunkt des Anthropozentrismus?", ["der Mensch", "das Tier", "die Pflanze", "der Planet als Ganzes"], 0,
   "anthropos = Mensch. Auch ein Anthropozentriker kann Naturschutz fordern: weil der Mensch eine intakte Natur braucht.")
mc("Welche Frage stellt der Pathozentrismus in den Mittelpunkt?", ["Kann ein Wesen leiden?", "Kann ein Wesen sprechen?",
   "Ist ein Wesen nützlich?", "Ist ein Wesen schön?"], 0, "pathos = Leiden. Der Philosoph Jeremy Bentham fragte: Nicht, ob sie denken können, sondern ob sie leiden können.")
mc("Welcher Philosoph schrieb über Tiere: „Die Frage ist nicht: Können sie denken? ... sondern: Können sie leiden?“", ["Jeremy Bentham",
   "Immanuel Kant", "Platon", "Thomas Hobbes"], 0, "Bentham (1748–1832) gilt als Wegbereiter des Tierschutzgedankens.")
mc("Welcher Arzt, Theologe und Friedensnobelpreisträger prägte den Grundsatz der „Ehrfurcht vor dem Leben“?", ["Albert Schweitzer",
   "Albert Einstein", "Alfred Nobel", "Martin Luther King"], 0, "Albert Schweitzer arbeitete als Arzt in Lambaréné (Gabun) in Afrika.")
cloze("Albert Schweitzer schrieb: „Ich bin ___, das leben will, inmitten von Leben, das leben will.“", [["Leben"]],
      "Daraus folgt für Schweitzer: Jedes Leben verdient Achtung. Man soll Leben nicht unnötig schädigen.")
match("Ordne jedem Denker seine umweltethische Position zu.", [["Albert Schweitzer", "Biozentrismus: Ehrfurcht vor dem Leben"],
      ["Jeremy Bentham", "Pathozentrismus: Leidensfähigkeit zählt"], ["Hans Jonas", "Verantwortung für künftige Generationen"]],
      "Die Positionen ergänzen sich teilweise und widersprechen sich teilweise.")
mc("Welches Buch schrieb der Philosoph Hans Jonas 1979?", ["Das Prinzip Verantwortung", "Der stumme Frühling", "Die Grenzen des Wachstums",
   "Kritik der reinen Vernunft"], 0, "Jonas forderte eine neue Ethik für das technische Zeitalter, weil unsere Handlungen heute weit in die Zukunft wirken.")
mc("Wie lautet der Grundgedanke von Hans Jonas' ökologischem Imperativ?", ["Handle so, dass die Wirkungen deines Handelns ein dauerhaftes menschliches Leben auf der Erde nicht gefährden.",
   "Handle so, dass du heute den größten Spaß hast.", "Kümmere dich nur um die Gegenwart.", "Handle so, dass niemand es merkt."], 0,
   "Jonas erweiterte Kants Imperativ um die Verantwortung für die Zukunft.")
mc("Was meint „Generationengerechtigkeit“?", ["Künftige Generationen sollen die gleichen Chancen auf ein gutes Leben haben wie wir.",
   "Ältere sollen immer zuerst bedient werden.", "Jede Generation bekommt gleich viel Taschengeld.", "Nur Jugendliche dürfen wählen."], 0,
   "Wer heute Ressourcen verbraucht oder das Klima schädigt, nimmt späteren Generationen Möglichkeiten.")
mc("Wie definierte der Brundtland-Bericht der Vereinten Nationen 1987 nachhaltige Entwicklung?",
   ["Entwicklung, die die Bedürfnisse der Gegenwart befriedigt, ohne die Möglichkeiten künftiger Generationen zu gefährden",
    "möglichst schnelles Wirtschaftswachstum", "Verzicht auf jede Technik", "Schutz nur seltener Tiere"], 0,
   "Diese Definition wird bis heute weltweit verwendet.")
match("Ordne die drei Säulen der Nachhaltigkeit ihren Zielen zu.", [["ökologisch", "Natur und Klima schützen"],
      ["ökonomisch", "dauerhaft wirtschaften können"], ["sozial", "gerechte Lebensbedingungen für alle Menschen"]],
      "Nachhaltigkeit bedeutet, alle drei Bereiche zusammen zu denken.")
cloze("Artikel 20a des Grundgesetzes verpflichtet den Staat, auch in Verantwortung für die künftigen ___ die natürlichen Lebensgrundlagen und die ___ zu schützen.",
      [["Generationen"], ["Tiere"]], "Der Umweltschutz kam 1994, der Tierschutz 2002 ins Grundgesetz.")
tf("Der Tierschutz steht seit 2002 als Staatsziel im Grundgesetz.", True, "Richtig. Er wurde in Artikel 20a aufgenommen.")
mc("Was gibt der „ökologische Fußabdruck“ an?", ["wie viel Fläche der Erde nötig ist, um den Lebensstil eines Menschen dauerhaft zu ermöglichen",
   "die Schuhgröße eines Menschen", "die Zahl der Spaziergänge im Jahr", "die Größe eines Gartens"], 0,
   "Der Fußabdruck eines Menschen in Deutschland ist viel größer, als die Erde auf Dauer für alle bereitstellen kann.")
mc("Was ist der „Erdüberlastungstag“ (Earth Overshoot Day)?", ["der Tag im Jahr, an dem die Menschheit so viele Ressourcen verbraucht hat, wie die Erde in einem Jahr erneuern kann",
   "ein Feiertag für Bäume", "der heißeste Tag des Jahres", "der Tag, an dem die Erde am nächsten an der Sonne ist"], 0,
   "Er liegt seit Jahren schon im Sommer. Danach leben wir für den Rest des Jahres „auf Kosten“ der Zukunft.")
mc("Welches Abkommen beschlossen fast alle Staaten der Welt 2015, um die Erderwärmung auf deutlich unter 2 Grad zu begrenzen?",
   ["das Pariser Klimaabkommen", "der Vertrag von Versailles", "die Genfer Konvention", "das Grundgesetz"], 0,
   "Möglichst soll die Erwärmung sogar auf 1,5 Grad gegenüber vorindustrieller Zeit begrenzt werden.")
mc("Welches Gas trägt vor allem durch die Verbrennung von Kohle, Öl und Gas zum menschengemachten Klimawandel bei?",
   ["Kohlenstoffdioxid (CO2)", "Sauerstoff", "Stickstoff", "Helium"], 0, "CO2 verstärkt den Treibhauseffekt. Auch Methan, z. B. aus der Rinderhaltung, spielt eine Rolle.")
order("Ordne die Regeln für den Umgang mit Müll nach ihrer Priorität (am besten zuerst).", ["vermeiden", "wiederverwenden", "recyceln",
      "entsorgen"], "Der beste Müll ist der, der gar nicht erst entsteht.")
multi("Welche Handlungen verkleinern den eigenen ökologischen Fußabdruck?", ["Fahrrad statt Auto für kurze Wege", "regionale und saisonale Lebensmittel",
      "Geräte reparieren statt neu kaufen", "jeden Tag eine neue Plastikflasche", "Licht in leeren Räumen brennen lassen"], [0, 1, 2],
      "Viele kleine Entscheidungen im Alltag summieren sich.")
mc("Welche Biologin beschrieb 1962 in ihrem Buch „Der stumme Frühling“, wie Pflanzenschutzgifte Vögel und andere Tiere töten?",
   ["Rachel Carson", "Jane Goodall", "Marie Curie", "Greta Thunberg"], 0, "Das Buch gilt als ein Anfang der modernen Umweltbewegung.")
mc("Welcher Bericht des Club of Rome warnte 1972, dass unbegrenztes Wachstum auf einem begrenzten Planeten nicht möglich ist?",
   ["Die Grenzen des Wachstums", "Das Prinzip Verantwortung", "Der stumme Frühling", "Das Kapital"], 0,
   "Der Bericht löste weltweit Diskussionen über Rohstoffe und Umwelt aus.")
mc("Welcher Nationalpark in Thüringen mit großen Buchenwäldern gehört zum UNESCO-Weltnaturerbe?", ["Nationalpark Hainich",
   "Nationalpark Wattenmeer", "Nationalpark Bayerischer Wald", "Nationalpark Harz"], 0,
   "Im Hainich darf sich der Wald weitgehend ungestört entwickeln („Natur Natur sein lassen“).")
mc("Was ist mit dem „Eigenwert“ der Natur gemeint?", ["Die Natur ist wertvoll an sich, nicht nur weil sie dem Menschen nützt.",
   "Die Natur hat einen Kaufpreis.", "Die Natur gehört dem Staat.", "Die Natur ist wertlos."], 0,
   "Den Wert, den etwas nur als Mittel für einen Zweck hat, nennt man instrumentellen Wert.")
match("Ordne jede Begründung für den Schutz eines Waldes zu.",
      [["Der Wald liefert uns Holz und saubere Luft.", "instrumenteller Wert (Nutzen für den Menschen)"],
       ["Der Wald ist wertvoll an sich, ganz egal, ob er uns nützt.", "Eigenwert"]],
      "Viele Menschen nutzen beide Arten von Begründungen.")
mc("Welche Begründung für Tierschutz ist pathozentrisch?", ["Tiere können Schmerz empfinden, deshalb dürfen wir sie nicht quälen.",
   "Tiere sind nützlich für die Landwirtschaft.", "Tiere sind schön anzusehen.", "Tiere gehören zum Ökosystem."], 0,
   "Für den Pathozentrismus ist die Leidensfähigkeit der entscheidende Grund.")
mc("Welche Begründung für Naturschutz ist anthropozentrisch?", ["Wir müssen die Bienen schützen, weil wir sonst weniger Obst ernten.",
   "Jede Biene hat ein eigenes Recht auf Leben.", "Bienen können leiden.", "Das Ökosystem hat einen Wert an sich."], 0,
   "Anthropozentrisch heißt: Der Grund liegt im Nutzen für den Menschen.")
mc("Was ist ein Ökosystem?", ["eine Lebensgemeinschaft von Pflanzen, Tieren und Kleinstlebewesen mit ihrem Lebensraum", "ein Computerprogramm",
   "ein Bioladen", "eine Wetterkarte"], 0, "Beispiele sind ein See, ein Wald oder eine Wiese.")
tf("Nach dem Tierschutzgesetz darf niemand einem Tier ohne vernünftigen Grund Schmerzen, Leiden oder Schäden zufügen.", True,
   "Richtig. Was als „vernünftiger Grund“ gilt, etwa bei Tierversuchen oder Schlachtung, wird gesellschaftlich viel diskutiert.")
mc("Was kritisieren viele Menschen an der Massentierhaltung?", ["Viele Tiere leben auf engem Raum und können ihre natürlichen Bedürfnisse kaum ausleben.",
   "Die Tiere haben zu viel Platz.", "Die Tiere bekommen zu wenig Besuch.", "Die Ställe sind zu bunt."], 0,
   "Hinzu kommen Umweltprobleme wie Gülle, Antibiotika und Treibhausgase.")
mc("Welcher Heilige lobte im „Sonnengesang“ Bruder Sonne, Schwester Mond und alle Geschöpfe?", ["Franz von Assisi", "Martin von Tours",
   "Nikolaus von Myra", "Paulus"], 0, "Franz von Assisi (um 1200) gilt als Schutzpatron der Tiere und der Umwelt.")
mc("Was meinen viele Christen, Juden und Muslime mit „Bewahrung der Schöpfung“?", ["Der Mensch soll die von Gott geschaffene Welt pflegen und schützen.",
   "Die Welt soll nicht verändert werden dürfen.", "Nur Kirchen sollen geschützt werden.", "Man soll keine Häuser bauen."], 0,
   "In der Bibel heißt es, der Mensch solle den Garten Eden „bebauen und bewahren“.")
tf("Biodiversität bedeutet die Vielfalt der Arten, der Gene und der Lebensräume.", True,
   "Richtig. Weltweit sterben heute viel mehr Arten aus als natürlich zu erwarten wäre. Das bedroht auch die Lebensgrundlagen des Menschen.")
short("Wie nennt man die Vielfalt des Lebens auf der Erde mit einem Fachwort?", ["Biodiversität", "Artenvielfalt", "biologische Vielfalt"],
      "bios = Leben, diversitas = Vielfalt.")
mc("Was bedeutet „Ressourcen“?", ["Rohstoffe und Naturgüter, die der Mensch nutzt, z. B. Wasser, Holz, Erdöl", "Schulden",
   "Freizeitangebote", "Verkehrsregeln"], 0, "Manche Ressourcen erneuern sich (Holz, Wind), andere nicht (Erdöl, Kohle).")
match("Ordne die Ressourcen zu.", [["Erdöl", "nicht erneuerbar"], ["Sonnenenergie", "erneuerbar"]],
      "Nicht erneuerbare Ressourcen sind irgendwann verbraucht.")
mc("Was ist ein ethisches Problem beim Klimawandel?", ["Die Hauptverursacher sind oft nicht die, die am stärksten unter den Folgen leiden.",
   "Es gibt keinen Klimawandel.", "Alle Länder sind gleich stark betroffen.", "Klimawandel betrifft nur Tiere."], 0,
   "Ärmere Länder und künftige Generationen leiden oft stärker, obwohl sie weniger CO2 ausgestoßen haben. Man spricht von Klimagerechtigkeit.")
mc("Was ist ein „Biosphärenreservat“ wie die Rhön?", ["ein Gebiet, in dem Naturschutz und nachhaltige Nutzung durch den Menschen verbunden werden",
   "ein Zoo", "ein Freizeitpark", "ein Gewächshaus"], 0, "Die Rhön liegt im Dreiländereck von Thüringen, Hessen und Bayern.")
mc("Welche Haltung entspricht dem Ökozentrismus?", ["Auch Flüsse, Berge und Ökosysteme als Ganzes verdienen moralische Achtung.",
   "Nur Menschen zählen.", "Nur leidensfähige Tiere zählen.", "Nichts in der Natur hat Wert."], 0,
   "Der amerikanische Förster Aldo Leopold forderte eine „Land-Ethik“, die die ganze Lebensgemeinschaft achtet.")
tf("Ein Anthropozentriker kann keine Gründe für den Umweltschutz haben.", False,
   "Falsch. Auch wer nur den Menschen als moralisch wichtig ansieht, kann Umweltschutz fordern, weil Menschen eine gesunde Umwelt brauchen.")
cloze("Wer nur so viel Holz schlägt, wie nachwächst, handelt ___.", [["nachhaltig"]], "So formulierte es Hans Carl von Carlowitz 1713.")
free("Welche umweltethische Position überzeugt dich am meisten (Anthropozentrismus, Pathozentrismus, Biozentrismus oder Ökozentrismus)? Begründe.",
     "Mich überzeugt der Pathozentrismus, weil ich finde, dass es auf das Leiden ankommt. Ein Hund oder ein Schwein kann Schmerzen spüren, "
     "deshalb dürfen wir es nicht einfach quälen, auch wenn es uns nützen würde.",
     ["Eine Position ist richtig benannt.", "Die Wahl ist begründet.", "Ein Beispiel ist genannt."])
free("Was bist du selbst bereit, für den Umweltschutz zu tun? Nenne zwei Dinge und begründe, warum sie sinnvoll sind.",
     "Ich fahre kurze Wege mit dem Fahrrad, weil das kein CO2 ausstößt. Außerdem nehme ich eine Trinkflasche mit, statt Plastikflaschen zu kaufen, "
     "damit weniger Müll entsteht.",
     ["Zwei Handlungen sind genannt.", "Jede Handlung ist begründet.", "Die Handlungen sind realistisch."])

mc("Warum ist Artenschutz auch aus menschlicher Sicht wichtig?", ["Viele Arten erfüllen Aufgaben, von denen wir abhängen, z. B. Insekten als Bestäuber.",
   "Weil seltene Tiere teuer verkauft werden können.", "Weil man sonst keine Zoos hätte.", "Arten sind für den Menschen völlig unwichtig."], 0,
   "Ohne Bestäuber gäbe es viel weniger Obst und Gemüse.")
mc("Was bedeutet „Suffizienz“ als Strategie der Nachhaltigkeit?", ["weniger verbrauchen, also genügsamer leben", "Geräte effizienter machen",
   "alles recyceln", "mehr produzieren"], 0, "Neben Suffizienz (weniger) gibt es Effizienz (sparsamer) und Konsistenz (naturverträglicher, z. B. Kreisläufe).")
match("Ordne jede Strategie der Nachhaltigkeit ihrem Beispiel zu.", [["Suffizienz", "seltener mit dem Auto fahren"],
      ["Effizienz", "ein Kühlschrank, der weniger Strom braucht"], ["Konsistenz", "Strom aus Sonne und Wind statt aus Kohle"]],
      "Die drei Strategien ergänzen sich.")
tf("Fleischproduktion verursacht im Durchschnitt deutlich mehr Treibhausgase als die Erzeugung der gleichen Menge pflanzlicher Lebensmittel.", True,
   "Richtig. Tiere brauchen Futter, Wasser und Fläche, Rinder stoßen zudem Methan aus.")
mc("Welche Frage stellt die Umweltethik im Hinblick auf Zoos?", ["Ist es gerechtfertigt, Wildtiere zum Artenschutz, zur Bildung oder zur Unterhaltung einzusperren?",
   "Wie teuer ist der Eintritt?", "Wann öffnet der Zoo?", "Welches Tier ist am größten?"], 0,
   "Befürworter verweisen auf Artenschutz und Bildung, Kritiker auf die Einschränkung der Tiere.")

# ------------------------------------------------------------------ Wahrnehmung, Urteile und Vorurteile
topic("vorurteile")
mc("Was bedeutet es, dass unsere Wahrnehmung „subjektiv“ ist?", ["Jeder nimmt die Welt durch seine eigenen Sinne, Erfahrungen und Erwartungen gefiltert wahr.",
   "Alle Menschen sehen genau dasselbe.", "Wahrnehmung ist immer falsch.", "Nur Kinder nehmen subjektiv wahr."], 0,
   "Zwei Zeugen eines Unfalls berichten oft Unterschiedliches, obwohl beide ehrlich sind.")
mc("Was zeigt ein Kippbild wie die „Rubinsche Vase“ (Vase oder zwei Gesichter)?", ["Das Gehirn deutet dasselbe Bild auf verschiedene Weise.",
   "Das Bild ist falsch gedruckt.", "Nur Künstler können es sehen.", "Man braucht eine Brille."], 0,
   "Wahrnehmung ist ein aktiver Vorgang: Das Gehirn ergänzt und deutet, was die Augen liefern.")
mc("Bei der Müller-Lyer-Täuschung wirken zwei gleich lange Linien unterschiedlich lang. Was lernt man daraus?",
   ["Unsere Sinne können uns täuschen; man sollte Eindrücke überprüfen, z. B. durch Messen.", "Linien sind nie gleich lang.",
    "Messen ist überflüssig.", "Augen sehen immer richtig."], 0, "Die Pfeilspitzen an den Enden lassen eine Linie länger erscheinen.")
mc("Was ist selektive Wahrnehmung?", ["Man nimmt vor allem das wahr, was einen interessiert oder was man erwartet.",
   "Man nimmt alles gleichzeitig wahr.", "Man sieht nur schwarz-weiß.", "Man hört nur laute Geräusche."], 0,
   "Wer ein neues Fahrrad kaufen will, sieht plötzlich überall Fahrräder dieser Marke.")
mc("Was beschreibt Platons Höhlengleichnis?", ["Menschen halten Schatten an einer Höhlenwand für die Wirklichkeit, bis einer sich befreit und die Sonne sieht.",
   "Wie man eine Höhle baut.", "Warum Fledermäuse in Höhlen leben.", "Wie man Feuer macht."], 0,
   "Das Gleichnis fragt, ob das, was wir wahrnehmen, wirklich die Wahrheit ist, und wie schwer es ist, alte Sichtweisen aufzugeben.")
tf("Im Höhlengleichnis wird der Befreite von den anderen Gefangenen freudig begrüßt, als er ihnen von der wahren Welt erzählt.", False,
   "Falsch. Die anderen glauben ihm nicht und lachen ihn aus. Platon zeigt damit, wie sehr Menschen an Gewohntem festhalten.")
mc("Was ist ein Vorurteil?", ["ein vorschnelles, verallgemeinerndes Urteil, das ohne genaue Prüfung gefällt und oft trotz Gegenbeweisen beibehalten wird",
   "ein gut begründetes Urteil", "ein Gerichtsurteil", "eine Frage"], 0,
   "Vorurteile beziehen sich oft auf Gruppen von Menschen, z. B. wegen Herkunft, Geschlecht oder Alter.")
mc("Was unterscheidet ein Urteil von einem Vorurteil?", ["Ein Urteil beruht auf Prüfung und kann bei neuen Informationen geändert werden.",
   "Ein Urteil ist immer negativ.", "Ein Vorurteil ist immer wahr.", "Es gibt keinen Unterschied."], 0,
   "Ein Vorurteil hält man dagegen auch dann fest, wenn Tatsachen dagegen sprechen.")
mc("Was ist ein Stereotyp?", ["ein vereinfachtes, festes Bild von einer Gruppe von Menschen", "ein Musikinstrument", "eine Lautsprecheranlage",
   "eine Statistik"], 0, "Beispiel: „Alle Mädchen sind schlecht in Mathe.“ Solche Bilder treffen auf viele einzelne Menschen nicht zu.")
mc("Warum ist der Mensch nach dem Lehrplan in gewissem Maße auf Vorurteile angewiesen?", ["Sie entlasten, weil man nicht alles selbst prüfen kann, und können in neuen Situationen vor Gefahren schützen.",
   "Weil Vorurteile immer stimmen.", "Weil man ohne Vorurteile nicht lesen kann.", "Weil Vorurteile Spaß machen."], 0,
   "Vereinfachungen helfen, sich schnell zu orientieren. Gefährlich wird es, wenn man sie nicht mehr überprüft.")
match("Ordne jede Funktion von Vorurteilen einem Beispiel zu.",
      [["Entlastungsfunktion", "Man muss nicht jede Kleinigkeit neu prüfen, um sich schnell zu entscheiden."],
       ["Schutzfunktion", "Man ist vorsichtig bei einem unbekannten, bellenden Hund."],
       ["Abgrenzungsfunktion", "Die eigene Gruppe fühlt sich besser, indem sie andere abwertet."]],
      "Die Abgrenzungsfunktion ist besonders problematisch, weil sie zu Ausgrenzung führen kann.")
mc("Was ist der „Bestätigungsfehler“?", ["Man achtet vor allem auf Informationen, die die eigene Meinung bestätigen, und übersieht Gegenbeispiele.",
   "Man bestätigt eine E-Mail.", "Man macht einen Rechtschreibfehler.", "Man bestätigt einen Termin zu spät."], 0,
   "Deshalb halten sich Vorurteile so hartnäckig: Man merkt sich nur die Fälle, die passen.")
multi("Warum halten Menschen oft an Vorurteilen fest?", ["Sie bestätigen das eigene Weltbild.", "Die eigene Gruppe denkt genauso.",
      "Man müsste zugeben, sich geirrt zu haben.", "Weil Vorurteile wissenschaftlich bewiesen sind.", "Weil es verboten ist, Meinungen zu ändern."],
      [0, 1, 2], "Der Lehrplan fragt nach den Ursachen für das Beharren auf Urteilen und Vorurteilen.")
mc("Was ist der „Halo-Effekt“?", ["Eine einzelne Eigenschaft (z. B. Aussehen) beeinflusst das Urteil über die ganze Person.",
   "ein Lichteffekt in der Disco", "ein Wetterphänomen", "ein Effekt in Computerspielen"], 0,
   "Halo ist der englische Ausdruck für Heiligenschein. Wer gut aussieht, wird oft auch für klug oder nett gehalten.")
mc("Was beschreibt eine „sich selbst erfüllende Prophezeiung“?", ["Eine Erwartung beeinflusst das Verhalten so, dass sie am Ende eintritt.",
   "eine Wettervorhersage", "ein Horoskop", "ein Glücksspiel"], 0,
   "Traut man einem Schüler nichts zu, ermutigt man ihn weniger, und er bringt tatsächlich schlechtere Leistungen.")
mc("Was ist ein „Sündenbock“?", ["jemand, dem man die Schuld für Probleme zuschiebt, obwohl er nicht verantwortlich ist", "ein Haustier",
   "ein religiöses Fest", "ein Richter"], 0, "Der Begriff stammt aus einem alten Ritual in der Bibel. Minderheiten wurden in der Geschichte oft zu Sündenböcken gemacht.")
match("Ordne jeden Begriff rund um Vorurteile seiner Erklärung zu.",
      [["Vorurteil", "vorschnelles, starres Urteil"], ["Diskriminierung", "Benachteiligung wegen eines Merkmals"],
       ["Rassismus", "Abwertung von Menschen wegen ihrer Herkunft oder Hautfarbe"], ["Antisemitismus", "Feindschaft gegen Jüdinnen und Juden"]],
      "Aus Vorurteilen können Diskriminierung und im schlimmsten Fall Verfolgung werden.")
order("Ordne die Stufen, wie aus Vorurteilen Gewalt werden kann.", ["abwertende Worte und Witze", "Meiden und Ausgrenzen",
      "Diskriminierung (Benachteiligung)", "körperliche Angriffe", "Verfolgung und Vernichtung"],
      "Dieses Stufenmodell geht auf den Psychologen Gordon Allport zurück. Die Geschichte des Nationalsozialismus zeigt, wohin es führen kann.")
mc("Welcher Psychologe untersuchte in seinem Buch „Die Natur des Vorurteils“, wie Vorurteile entstehen?", ["Gordon Allport",
   "Sigmund Freud", "Lawrence Kohlberg", "Abraham Maslow"], 0, "Allport zeigte auch: Kontakt zwischen Gruppen unter gleichberechtigten Bedingungen kann Vorurteile abbauen.")
multi("Welche Strategien helfen, eigene Vorurteile zu erkennen und abzubauen?", ["Perspektivwechsel", "Menschen aus der anderen Gruppe kennenlernen",
      "nach Gegenbeispielen suchen", "eigene Annahmen hinterfragen: Woher weiß ich das?", "nur mit Gleichgesinnten reden", "Gerüchte weitererzählen"],
      [0, 1, 2, 3], "Der Lehrplan nennt Perspektivwechsel und Anti-Bias-Methoden als Strategien.")
mc("Welche Aussage ist eine unzulässige Verallgemeinerung?", ["„Alle Jugendlichen hängen nur am Handy.“", "„Viele Jugendliche besitzen ein Handy.“",
   "„Mia benutzt ihr Handy oft.“", "„Einige Jugendliche lesen gern.“"], 0, "Wörter wie „alle“, „immer“ und „nie“ sind oft ein Hinweis auf Vorurteile.")
tf("Ein einziges Gegenbeispiel genügt, um eine Allaussage wie „Alle Schwäne sind weiß“ zu widerlegen.", True,
   "Richtig. Ein schwarzer Schwan widerlegt die Aussage. Deshalb sind Aussagen über „alle“ einer Gruppe besonders angreifbar.")
mc("Was ist eine Falschmeldung (Fake News)?", ["eine absichtlich falsche oder irreführende Nachricht, die wie eine echte aussieht", "eine Nachricht von gestern",
   "eine Werbung im Radio", "ein Witz unter Freunden"], 0, "Falschmeldungen verbreiten sich im Netz oft schneller als echte Nachrichten, weil sie empören.")
multi("Wie kann man eine Nachricht im Internet überprüfen?", ["Wer ist die Quelle? Gibt es ein Impressum?", "Berichten auch andere seriöse Medien darüber?",
      "Ist das Datum aktuell?", "Wie viele Likes hat sie?", "Klingt sie besonders aufregend?"], [0, 1, 2],
      "Viele Likes oder eine aufregende Überschrift sagen nichts über die Wahrheit aus.")
mc("Was ist eine Filterblase?", ["Man sieht im Netz vor allem Inhalte, die zur eigenen Meinung passen, weil Algorithmen sie auswählen.",
   "ein Kaffeefilter", "eine Seifenblase", "ein Schutzfilter für Augen"], 0,
   "In einer Filterblase werden eigene Meinungen ständig bestätigt, andere Sichtweisen kommen kaum vor.")
mc("Was versteht man unter Manipulation?", ["Menschen gezielt und verdeckt so beeinflussen, dass sie etwas denken oder tun, was sie sonst nicht täten",
   "jemandem offen eine Meinung sagen", "ein Handwerk", "ein Spiel mit Karten"], 0,
   "Manipulation nutzt oft Gefühle wie Angst, Wut oder den Wunsch, dazuzugehören.")
match("Ordne jede Manipulationstechnik einem Beispiel zu.",
      [["Angst erzeugen", "„Wenn du das nicht kaufst, verpasst du alles!“"], ["Gruppendruck", "„Alle anderen machen das schon.“"],
       ["Schwarz-Weiß-Denken", "„Wer nicht für uns ist, ist gegen uns.“"], ["Sündenbock", "„Die da sind an allem schuld.“"]],
      "Wer diese Muster kennt, kann sich besser gegen Manipulation wehren.")
mc("Welche Aussage ist eine Tatsachenbehauptung, die man überprüfen kann?", ["„In unserer Klasse sind 28 Schülerinnen und Schüler.“",
   "„Unsere Klasse ist die netteste.“", "„Mathe ist langweilig.“", "„Blau ist die schönste Farbe.“"], 0,
   "Tatsachen kann man nachprüfen. Werturteile drücken eine Bewertung aus.")
match("Ordne jede Aussage zu.", [["„Berlin ist die Hauptstadt Deutschlands.“", "Tatsachenaussage"], ["„Berlin ist die schönste Stadt.“", "Werturteil"]],
      "Werturteile sollte man begründen, Tatsachenaussagen belegen.")
mc("Was bedeutet der Satz „Ich weiß, dass ich nichts weiß“, der Sokrates zugeschrieben wird?", ["Man soll die Grenzen des eigenen Wissens erkennen und weiterfragen.",
   "Sokrates war dumm.", "Lernen ist sinnlos.", "Man soll nie etwas behaupten."], 0,
   "Wer weiß, dass sein Wissen begrenzt ist, prüft seine Urteile vorsichtiger.")
mc("Wie nennt man die Methode des Sokrates, durch gezielte Fragen Behauptungen zu prüfen?", ["sokratisches Gespräch (Hebammenkunst)",
   "Brainstorming", "Diktat", "Abstimmung"], 0, "Sokrates verglich sich mit einer Hebamme: Er helfe anderen, ihre eigenen Gedanken „zur Welt zu bringen“.")
mc("Was ist eine Begriffsklärung (Definition)?", ["genau festlegen, was mit einem Wort gemeint ist, z. B. durch Oberbegriff und Merkmale",
   "ein Wort laut aussprechen", "ein Wort übersetzen", "ein Wort abkürzen"], 0,
   "Beispiel: Ein Vorurteil (Begriff) ist ein Urteil (Oberbegriff), das vorschnell und ungeprüft gefällt wird (Merkmale).")
cloze("Bei einer Definition nennt man den ___begriff und die besonderen ___.", [["Ober"], ["Merkmale", "Kennzeichen"]],
      "Beispiel: Ein Quadrat ist ein Viereck (Oberbegriff) mit vier gleich langen Seiten und vier rechten Winkeln (Merkmale).")
mc("Welche Frage hilft am besten, eine Behauptung zu überprüfen?", ["„Woher weißt du das, und gibt es Belege dafür?“", "„Findest du das cool?“",
   "„Wer ist dein Lieblingsstar?“", "„Wie spät ist es?“"], 0, "Zielführende Fragen fragen nach Quellen, Gründen und Gegenbeispielen.")
order("Ordne die Schritte, um eine Argumentation in einem Text zu untersuchen.", ["die Hauptbehauptung (These) finden", "die Begründungen herausarbeiten",
      "Belege und Beispiele prüfen", "Gegenargumente bedenken", "die Argumentation bewerten"],
      "So kann man den Geltungsanspruch einer Aussage kritisch prüfen.")
mc("Was ist mit „Geltungsanspruch“ einer Aussage gemeint?", ["der Anspruch, dass die Aussage wahr oder richtig ist", "der Preis einer Zeitung",
   "die Länge eines Textes", "die Lautstärke einer Rede"], 0, "Wer etwas behauptet, muss es auf Nachfrage begründen können.")
tf("Auch Bilder und Videos können täuschen, z. B. durch Bildbearbeitung, gezielte Ausschnitte oder künstliche Intelligenz.", True,
   "Richtig. Ein Ausschnitt kann eine Situation ganz anders wirken lassen. Mit KI lassen sich heute täuschend echte Fälschungen (Deepfakes) herstellen.")
mc("Was ist ein „Deepfake“?", ["ein mit künstlicher Intelligenz gefälschtes, täuschend echtes Video, Bild oder Tonstück", "ein Tiefseefisch",
   "ein Fehler im Computer", "eine Unterwasserkamera"], 0, "Deepfakes können Menschen Dinge sagen lassen, die sie nie gesagt haben.")
mc("Welcher erste Eindruck ist ein Beispiel für ein Vorurteil?", ["„Der neue Mitschüler trägt alte Kleidung, der ist bestimmt nicht schlau.“",
   "„Der neue Mitschüler heißt Jonas.“", "„Der neue Mitschüler sitzt neben Ben.“", "„Der neue Mitschüler kommt aus Erfurt.“"], 0,
   "Von der Kleidung auf die Intelligenz zu schließen, ist ein ungeprüftes Urteil.")
mc("Was meint der Ausdruck „Schubladendenken“?", ["Menschen vorschnell in feste Kategorien einordnen", "Ordnung im Schreibtisch halten",
   "Möbel bauen", "in Ruhe nachdenken"], 0, "Wer in Schubladen denkt, sieht den einzelnen Menschen nicht mehr.")
tf("Auch positive Vorurteile, z. B. „Alle Asiaten sind gut in Mathe“, können Menschen unter Druck setzen und ungerecht sein.", True,
   "Richtig. Auch scheinbar positive Verallgemeinerungen sehen den einzelnen Menschen nicht und schaffen falsche Erwartungen.")
mc("Welche Haltung hilft gegen Vorurteile am meisten?", ["Neugier und die Bereitschaft, das eigene Urteil zu ändern", "Misstrauen gegen alle Fremden",
   "Gleichgültigkeit", "Festhalten an der ersten Meinung"], 0, "Offenheit bedeutet nicht, alles gut zu finden, sondern genau hinzusehen.")
short("Wie nennt man die bewusste Übernahme der Sicht einer anderen Person, um Vorurteile zu erkennen? (ein Wort)", ["Perspektivwechsel",
      "Perspektivenwechsel", "der Perspektivwechsel"], "Man fragt: Wie sieht die Situation aus der Sicht des anderen aus?")
mc("Warum wurde Galileo Galilei im 17. Jahrhundert angeklagt?", ["weil er lehrte, dass sich die Erde um die Sonne dreht, was der damaligen Lehrmeinung widersprach",
   "weil er ein Fernrohr gestohlen hatte", "weil er nicht rechnen konnte", "weil er die Bibel verbrannt hatte"], 0,
   "Das Beispiel zeigt, wie schwer es sein kann, ein lange geltendes Weltbild zu ändern.")
free("Beschreibe eine Situation, in der du oder jemand anderes ein Vorurteil hatte, das sich als falsch herausstellte (ohne echte Namen). Was hat geholfen, es zu überwinden?",
     "Ein Junge dachte, ein neues Mädchen in der Klasse sei arrogant, weil sie wenig sprach. Als sie zusammen ein Projekt machten, merkte er, "
     "dass sie nur schüchtern war. Geholfen hat, dass sie miteinander gesprochen und sich kennengelernt haben.",
     ["Ein Vorurteil ist beschrieben.", "Es wird klar, warum es falsch war.", "Eine Strategie zur Überwindung ist genannt."], meinung=False)
free("Sollten soziale Netzwerke verpflichtet werden, Falschmeldungen zu löschen? Begründe deine Meinung.",
     "Ich finde ja, wenn eine Meldung nachweislich falsch ist und Menschen schadet. Es muss aber klare Regeln geben, damit nicht einfach "
     "unbequeme Meinungen gelöscht werden.",
     ["Eine Position ist erkennbar.", "Die Position ist begründet.", "Ein Gegenargument oder eine Grenze wird bedacht."])

mc("Was ist ein Feindbild?", ["ein stark vereinfachtes, negatives Bild einer Gruppe, die als Bedrohung dargestellt wird", "ein Foto eines Freundes",
   "ein Gemälde im Museum", "ein Spiegelbild"], 0, "Feindbilder werden oft gezielt aufgebaut, um Hass und Ausgrenzung zu rechtfertigen.")
mc("Was ist ein „Ingroup-Outgroup-Denken“?", ["die eigene Gruppe aufwerten und fremde Gruppen abwerten", "in einer Gruppe Sport machen",
   "drinnen und draußen spielen", "eine Gruppe auflösen"], 0, "Dieses Denken stärkt den Zusammenhalt nach innen, fördert aber Vorurteile nach außen.")
tf("Vorurteile lernen Kinder oft unbewusst von ihrem Umfeld, z. B. aus Gesprächen, Witzen oder Medien.", True,
   "Richtig. Deshalb ist es wichtig, Gehörtes kritisch zu prüfen, statt es ungeprüft zu übernehmen.")

# ------------------------------------------------------------------ Zeit, Tradition und Fortschritt (9/10)
topic("zeit")
mc("Welche Frage stellt Augustinus in seinen „Bekenntnissen“ über die Zeit?",
   ["„Was also ist die Zeit? Wenn mich niemand danach fragt, weiß ich es; will ich es einem Fragenden erklären, weiß ich es nicht.“",
    "„Wie spät ist es in Rom?“", "„Warum gibt es Uhren?“", "„Wer hat die Zeit erfunden?“"], 0,
   "Augustinus (um 400 n. Chr., Bekenntnisse, Buch XI) zeigt: Mit der Zeit gehen wir täglich um, aber sie zu erklären, ist sehr schwer.",
   "Es geht um den Unterschied zwischen Gebrauchen und Erklären.")
match("Ordne die beiden griechischen Zeitbegriffe ihrer Bedeutung zu.",
      [["Chronos", "die messbare, gleichmäßig ablaufende Zeit"], ["Kairos", "der günstige, entscheidende Augenblick"]],
      "Von Chronos kommen Wörter wie Chronik und Chronometer. Kairos meint den richtigen Moment, den man nutzen oder verpassen kann.",
      "Denke an das Wort Chronometer.")
mc("Welche Situation beschreibt am besten einen „Kairos“?",
   ["Jonas merkt, dass jetzt der richtige Moment ist, sich bei Ben zu entschuldigen.", "Die Schulstunde dauert 45 Minuten.",
    "Der Wecker klingelt um 6:30 Uhr.", "Ein Jahr hat 365 Tage."], 0,
   "Kairos ist keine Zeitdauer, sondern eine Gelegenheit. Die anderen Beispiele beschreiben messbare Zeit (Chronos).", "Gesucht ist kein Zeitraum, sondern eine Gelegenheit.")
match("Ordne jedes Zeitverständnis seinem Bild zu.",
      [["zyklisches Zeitverständnis", "Kreis: Alles kehrt wieder, z. B. Jahreszeiten"],
       ["lineares Zeitverständnis", "Pfeil: Die Zeit läuft von einem Anfang auf ein Ziel zu"]],
      "Viele alte Kulturen und z. B. der Hinduismus (Kreislauf der Wiedergeburten) denken eher zyklisch. Judentum und Christentum "
      "denken eher linear: von der Schöpfung bis zur Vollendung.", "Kreis oder Pfeil?")
tf("Im Judentum und Christentum überwiegt ein lineares Zeitverständnis: Die Geschichte hat einen Anfang und läuft auf ein Ziel zu.", True,
   "Richtig. Die Bibel erzählt von der Schöpfung bis zur Erwartung einer Vollendung der Welt. Daneben gibt es auch dort wiederkehrende Feste im Jahreskreis.", "Denke an die Schöpfungsgeschichte am Anfang der Bibel.")
mc("Was bedeutet „subjektives Zeitempfinden“?",
   ["Wie lang uns eine Zeitspanne vorkommt, hängt von unserem Erleben ab.", "Jeder Mensch hat eine eigene Uhr am Handgelenk.",
    "Die Zeit vergeht für jeden gleich schnell.", "Die Uhrzeit ist in jedem Land anders."], 0,
   "Zehn Minuten Warten beim Arzt fühlen sich lang an, zehn Minuten bei einem spannenden Spiel kurz. Die gemessene Zeit ist gleich.", "subjektiv = vom einzelnen Menschen abhängig")
tf("Langweilige Zeitabschnitte kommen uns beim Erleben oft lang vor, in der Erinnerung aber kurz.", True,
   "Richtig. Man spricht vom Zeitparadox: Erlebnisreiche Zeit vergeht schnell, bleibt aber in der Erinnerung lang, weil viel passiert ist.",
   "Denke an einen Urlaub mit vielen Erlebnissen.")
mc("Von welchem römischen Dichter stammt die Aufforderung „Carpe diem“?", ["Horaz", "Cicero", "Caesar", "Ovid"], 0,
   "Der Satz steht in einer Ode des Horaz (1. Jh. v. Chr.). Er fordert dazu auf, den Tag zu nutzen und nicht alles auf später zu verschieben.", "Er lebte zur Zeit des Kaisers Augustus.")
short("Übersetze „carpe diem“ ins Deutsche.", ["Nutze den Tag", "Pflücke den Tag", "Genieße den Tag", "Ergreife den Tag"],
      "Wörtlich heißt es „Pflücke den Tag“. Gemeint ist: Lebe bewusst im Heute.", "carpe kommt von carpere = pflücken.")
mc("Was bedeutet „memento mori“?", ["Bedenke, dass du sterblich bist.", "Genieße das Essen.", "Erinnere dich an deine Hausaufgaben.",
   "Vergiss die Vergangenheit."], 0,
   "Die Erinnerung an die Endlichkeit des Lebens soll dazu anregen, die eigene Lebenszeit bewusst und sinnvoll zu nutzen.", "mors, mortis = der Tod")
mc("Welche These vertritt der römische Philosoph Seneca in seiner Schrift „Von der Kürze des Lebens“?",
   ["Wir haben nicht zu wenig Zeit, sondern wir verschwenden viel davon.", "Das Leben ist zu kurz, um etwas zu lernen.",
    "Man soll möglichst viel arbeiten.", "Zeit ist nur ein Gefühl und existiert nicht."], 0,
   "Seneca (1. Jh. n. Chr.) meint: Das Leben ist lang genug, wenn man es gut nutzt. Viele vergeuden es mit Nebensächlichkeiten.",
   "Es geht um den Umgang mit Zeit, nicht um ihre Menge.")
cloze("Im Buch Kohelet (Prediger) der Bibel heißt es: „Ein jegliches hat seine ___.“", [["Zeit"]],
      "Der Text (Kohelet 3) zählt Gegensätze auf: geboren werden und sterben, weinen und lachen. Alles im Leben hat seinen Zeitpunkt.", "Ein kurzes Wort, um das es im ganzen Thema geht.")
mc("Wem wird der Satz „Zeit ist Geld“ zugeschrieben?", ["Benjamin Franklin", "Sokrates", "Martin Luther", "Albert Einstein"], 0,
   "Franklin schrieb 1748 in einem Ratschlag an einen jungen Handwerker: „Remember that time is money.“ Der Satz steht für das ökonomische Denken über Zeit.", "Er war Drucker, Erfinder und einer der Gründerväter der USA.")
mc("Was ist mit dem „Effizienzmaßstab der Ökonomie“ gemeint?",
   ["mit möglichst wenig Zeit und Aufwand möglichst viel erreichen", "möglichst lange Pausen machen", "alles von Hand herstellen",
    "nur am Wochenende arbeiten"], 0,
   "Effizienz ist in der Wirtschaft sinnvoll. Kritisch wird es, wenn alle Lebensbereiche, z. B. Freundschaft oder Erholung, danach bewertet werden.",
   "effizient = wirksam im Verhältnis zum Aufwand.")
multi("Welche Folgen kann es haben, wenn der Effizienzmaßstab auf das ganze Leben übertragen wird?",
      ["Stress und Zeitdruck", "Freizeit wird verplant und muss „sich lohnen“", "weniger Zeit für zweckfreie Beziehungen",
       "automatisch mehr Muße", "garantiert mehr Glück"], [0, 1, 2],
      "Wer jede Minute optimiert, hat oft weniger Raum für Spontanes, Erholung und Begegnung.")
mc("Wofür steht der Name Frederick W. Taylor?",
   ["für die genaue Zerlegung und Zeitmessung von Arbeitsabläufen, um die Produktion zu beschleunigen", "für die Erfindung der Sonnenuhr",
    "für die Einführung des Sonntags", "für die Gründung der ersten Schule"], 0,
   "Taylor (um 1900) maß mit der Stoppuhr jeden Handgriff. Die Arbeit wurde effizienter, aber auch eintöniger.", "Sein Name steht für „wissenschaftliche Betriebsführung“.")
mc("Welcher Unternehmer führte 1913 das Fließband in der Autoproduktion ein?", ["Henry Ford", "Carl Benz", "Thomas Edison", "Werner von Siemens"], 0,
   "Durch das Fließband sank die Bauzeit eines Autos stark. Jeder Arbeiter erledigte nur noch wenige Handgriffe im vorgegebenen Takt.", "Eine Automarke trägt noch heute seinen Namen.")
mc("Welcher Soziologe beschreibt die moderne Gesellschaft als „Beschleunigungsgesellschaft“?", ["Hartmut Rosa", "Karl Marx", "Aristoteles",
   "Immanuel Kant"], 0,
   "Rosa unterscheidet technische Beschleunigung, Beschleunigung des sozialen Wandels und Beschleunigung des Lebenstempos.", "Er ist ein heutiger deutscher Soziologe.")
match("Ordne die drei Formen der Beschleunigung nach Hartmut Rosa einem Beispiel zu.",
      [["technische Beschleunigung", "Eine Nachricht ist per Messenger in Sekunden am anderen Ende der Welt."],
       ["Beschleunigung des sozialen Wandels", "Berufe und Moden ändern sich innerhalb weniger Jahre."],
       ["Beschleunigung des Lebenstempos", "Man isst nebenbei und erledigt mehrere Dinge gleichzeitig."]],
      "Paradox: Obwohl Technik Zeit spart, haben viele Menschen das Gefühl, immer weniger Zeit zu haben.", "Technik, Gesellschaft, Alltag")
tf("Obwohl moderne Technik viele Tätigkeiten beschleunigt, fühlen sich viele Menschen heute gehetzter als früher.", True,
   "Richtig. Die gesparte Zeit wird oft sofort mit neuen Aufgaben gefüllt. Man spricht vom Beschleunigungsparadox.")
mc("Was bedeutet „Muße“?", ["freie Zeit, die man ohne Zweck und Druck mit etwas Sinnvollem oder Schönem verbringt", "eine Pflicht",
   "Langeweile", "Überstunden"], 0,
   "Muße ist kein Nichtstun aus Faulheit, sondern freie, selbstbestimmte Zeit, z. B. zum Nachdenken, Musizieren oder Gespräch.", "Das Gegenteil von Hetze.")
mc("Welches deutsche Wort stammt vom griechischen „scholé“ (Muße, freie Zeit) ab?", ["Schule", "Scholle", "Schaukel", "Schal"], 0,
   "Für die alten Griechen war Lernen und Nachdenken eine Tätigkeit der Muße, nicht der Arbeit.", "Ein Ort, an dem du gerade viel Zeit verbringst.")
mc("Was ist Prokrastination?", ["das ständige Aufschieben von Aufgaben", "das schnelle Erledigen von Aufgaben", "eine Uhrenart",
   "ein Zeitzonenwechsel"], 0, "Lateinisch „cras“ heißt „morgen“. Wer prokrastiniert, verschiebt Wichtiges immer wieder auf später.")
short("Wie heißt das Fremdwort für das ständige Aufschieben von Pflichten? (ein Wort)", ["Prokrastination", "Aufschieberitis"],
      "Prokrastination kommt vom lateinischen „procrastinare“ = auf morgen verschieben.", "Es beginnt mit „Pro…“.")
match("Ordne nach dem Eisenhower-Prinzip zu, wie man mit Aufgaben umgehen sollte.",
      [["wichtig und dringend", "sofort selbst erledigen"], ["wichtig, aber nicht dringend", "einen festen Termin dafür planen"],
       ["dringend, aber nicht wichtig", "abgeben oder kurz erledigen"], ["weder wichtig noch dringend", "weglassen"]],
      "Das Prinzip hilft, Prioritäten zu setzen. Oft kommen gerade die wichtigen, aber nicht dringenden Dinge zu kurz.", "Wichtig betrifft das Ziel, dringend den Zeitpunkt.")
mc("Mia hat in drei Wochen eine Facharbeit abzugeben. Wie ordnet man diese Aufgabe heute nach dem Eisenhower-Prinzip ein?",
   ["wichtig, aber noch nicht dringend: einplanen", "unwichtig: weglassen", "dringend und unwichtig: abgeben", "nichts davon"], 0,
   "Wer solche Aufgaben früh einplant, verhindert, dass sie später wichtig und dringend werden.", "Ist die Abgabe schon morgen?")
mc("Was besagt das Pareto-Prinzip (80-zu-20-Regel) beim Zeitmanagement?",
   ["Oft bringen etwa 20 Prozent des Aufwands etwa 80 Prozent des Ergebnisses.", "Man soll 80 Prozent der Zeit schlafen.",
    "20 Prozent der Menschen arbeiten immer.", "Man darf nur 20 Minuten lernen."], 0,
   "Die Regel ist eine Faustregel, kein Naturgesetz. Sie rät, zuerst die wirkungsvollsten Aufgaben anzugehen.", "Eine Faustregel über Aufwand und Ertrag.")
mc("In Michael Endes Roman „Momo“ stehlen die „grauen Herren“ den Menschen die Zeit. Wofür stehen sie?",
   ["für ein Denken, bei dem Zeit nur noch gespart und verrechnet wird und das Leben dabei verarmt", "für die Polizei",
    "für Lehrerinnen und Lehrer", "für Uhrmacher"], 0,
   "Die Menschen sparen Zeit, haben aber immer weniger davon und verlieren Freude und Freundschaft. Das Buch ist eine Kritik am reinen Effizienzdenken.",
   "Sie überreden die Menschen, Zeit zu „sparen“.")
mc("Was ist mit „Entschleunigung“ gemeint?", ["bewusst das Lebenstempo verlangsamen", "schneller fahren", "mehr Termine planen",
   "die Uhr vorstellen"], 0, "Beispiele sind handyfreie Zeiten, Spaziergänge ohne Ziel oder ein Tag ohne Termine.", "Das Gegenteil von Beschleunigung.")
multi("Welche Maßnahmen können helfen, bewusster mit der eigenen Zeit umzugehen?",
      ["Prioritäten setzen", "handyfreie Zeiten einplanen", "Pausen bewusst nehmen", "nein sagen können",
       "möglichst viele Dinge gleichzeitig tun", "Aufgaben immer auf morgen verschieben"], [0, 1, 2, 3],
      "Multitasking spart meist keine Zeit, weil das Gehirn ständig umschalten muss und Fehler häufiger werden.", "Eine Möglichkeit ist kontraproduktiv, eine andere ist Aufschieben.")
tf("Multitasking spart in der Regel Zeit, weil das Gehirn mehrere anspruchsvolle Aufgaben gleichzeitig gleich gut erledigt.", False,
   "Falsch. Bei anspruchsvollen Aufgaben wechselt das Gehirn schnell hin und her. Das kostet Zeit und Konzentration.")
mc("Was ist eine Tradition?", ["eine Gewohnheit, ein Brauch oder eine Überzeugung, die über Generationen weitergegeben wird",
   "eine neue Erfindung", "ein Gesetz des Bundestages", "eine Mode, die einen Sommer lang hält"], 0,
   "Lateinisch „tradere“ heißt „übergeben“. Beispiele sind Feste, Rituale, Rezepte oder Vereinsbräuche.", "Es geht um Weitergabe von Generation zu Generation.")
mc("Was versteht man unter Fortschritt?", ["eine Veränderung, die als Verbesserung gegenüber dem bisherigen Zustand gilt",
   "jede beliebige Veränderung", "das Festhalten am Alten", "eine Rückkehr zu früheren Zeiten"], 0,
   "Ob etwas Fortschritt ist, hängt vom Maßstab ab: Was technisch neu ist, muss nicht für alle Menschen besser sein.", "Es geht nicht um jede Veränderung.")
multi("Welche Aufgaben können Traditionen für Menschen erfüllen?", ["Orientierung und Sicherheit", "Gemeinschaft und Zugehörigkeit",
      "Weitergabe von Erfahrungen", "Verbot jeder Veränderung", "Abschaffung aller Feste"], [0, 1, 2],
      "Traditionen geben Halt. Sie können aber auch einengen, wenn sie nicht mehr hinterfragt werden.", "Zwei Antworten widersprechen dem Sinn von Traditionen.")
tf("Traditionen sind unveränderlich und wurden immer genau gleich weitergegeben.", False,
   "Falsch. Traditionen verändern sich ständig. Viele Weihnachtsbräuche, z. B. der geschmückte Tannenbaum, sind erst einige Jahrhunderte alt.")
mc("Welches Beispiel zeigt einen Wertewandel in Deutschland in den letzten Jahrzehnten?",
   ["Väter in Elternzeit sind heute viel verbreiteter als früher.", "Menschen müssen weiterhin essen und schlafen.",
    "Die Erde dreht sich um die Sonne.", "Der Dezember hat 31 Tage."], 0,
   "Die Vorstellung, dass Kindererziehung allein Aufgabe der Mütter ist, hat sich deutlich verändert.", "Gesucht ist eine Veränderung von Werten, keine Naturtatsache.")
match("Ordne jede Wertegruppe nach dem Soziologen Helmut Klages einem Beispiel zu.",
      [["Pflicht- und Akzeptanzwerte", "Gehorsam, Disziplin, Pflichterfüllung"],
       ["Selbstentfaltungswerte", "Selbstverwirklichung, Mitbestimmung, Kreativität"]],
      "Klages beschrieb seit den 1960er-Jahren eine Verschiebung von Pflicht- zu Selbstentfaltungswerten. Heute mischen sich beide oft.", "Gehorsam oder Selbstverwirklichung?")
mc("Welchen Wertewandel beschrieb der Politikwissenschaftler Ronald Inglehart?",
   ["von materiellen Werten (Wohlstand, Sicherheit) hin zu postmateriellen Werten (Selbstverwirklichung, Mitbestimmung, Umweltschutz)",
    "von der Demokratie zur Monarchie", "vom Fahrrad zum Auto", "von postmateriellen zu ausschließlich religiösen Werten"], 0,
   "Inglehart erklärte das so: Wer in Wohlstand aufwächst, für den werden andere Werte wichtiger als materielle Sicherheit.", "post = nach: Werte jenseits des Materiellen.")
match("Ordne jedes Beispiel dem Spannungsfeld Tradition und Fortschritt zu.",
      [["Ein Dorf will die alte Linde fällen, um eine breitere Straße zu bauen.", "Naturerbe und Ortsbild gegen Verkehr"],
       ["Ein Familienbetrieb soll auf Online-Handel umstellen.", "Handwerkstradition gegen Digitalisierung"],
       ["Das Familienfest fällt auf den Tag eines wichtigen Spiels.", "Familienbrauch gegen Freizeitwunsch"]],
      "In solchen Konflikten gibt es selten eine eindeutig richtige Lösung. Es kommt auf gute Gründe und Abwägung an.")
mc("Welche Haltung beschreibt den Konservatismus im ursprünglichen Wortsinn?", ["Bewährtes bewahren und nur behutsam verändern",
   "alles Alte sofort abschaffen", "jede Regel ablehnen", "nur auf Technik vertrauen"], 0,
   "Lateinisch „conservare“ heißt „bewahren“. Das Gegenstück ist eine Haltung, die rasche Veränderungen anstrebt.", "conservare = bewahren")
mc("Welche Folge hatte die Einführung mechanischer Uhren in Europa im Spätmittelalter vor allem?",
   ["Der Alltag wurde zunehmend nach festen Stunden statt nach Sonnenstand und Jahreszeit geregelt.", "Die Menschen schliefen länger.",
    "Die Tage wurden kürzer.", "Es gab keine Feiertage mehr."], 0,
   "Turmuhren und später Taschenuhren machten die Zeit für alle gleich messbar. Arbeit, Handel und Unterricht richteten sich nach der Uhr.", "Vorher bestimmte vor allem die Sonne den Tagesablauf.")
mc("Welcher Wahlspruch aus der Regel der Benediktinermönche ordnet den Tag zwischen Gebet und Arbeit?", ["ora et labora", "carpe diem",
   "veni, vidi, vici", "panem et circenses"], 0, "„Bete und arbeite“: Der Klosteralltag war streng nach Gebetszeiten gegliedert.", "Lateinisch: orare = beten, laborare = arbeiten.")
tf("Der Sonntag als Tag der Arbeitsruhe ist in Deutschland auch durch das Grundgesetz geschützt.", True,
   "Richtig. Das Grundgesetz übernimmt einen Artikel der Weimarer Verfassung: Sonntage und staatlich anerkannte Feiertage sind als Tage der "
   "Arbeitsruhe und seelischen Erhebung geschützt.", "Das gilt nicht nur für religiöse Menschen.")
mc("Welcher Papst führte 1582 den heute gültigen Kalender ein?", ["Gregor XIII.", "Benedikt XVI.", "Johannes Paul II.", "Leo X."], 0,
   "Der gregorianische Kalender ersetzte den julianischen, der pro Jahr um gut elf Minuten zu lang war.", "Der Kalender trägt seinen Namen.")
order("Ordne die Erfindungen und Einrichtungen rund um die Zeitmessung von früh nach spät.",
      ["Sonnenuhr", "mechanische Räderuhr", "gregorianischer Kalender", "Funkuhr"],
      "Sonnenuhren gab es schon im Altertum, Räderuhren ab dem Spätmittelalter, den gregorianischen Kalender seit 1582, Funkuhren im 20. Jahrhundert.")
mc("Welche Frage ist für einen Fragebogen zum Thema Freizeit eine geschlossene Frage?",
   ["„Wie viele Stunden pro Tag nutzt du dein Handy? (unter 1 / 1–3 / über 3)“", "„Was bedeutet Zeit für dich?“",
    "„Erzähl von deinem schönsten Tag.“", "„Wie stellst du dir dein Leben mit 30 vor?“"], 0,
   "Geschlossene Fragen geben Antworten vor und lassen sich leicht auszählen. Offene Fragen liefern ausführlichere, aber schwerer vergleichbare Antworten.", "Bei welcher Frage sind die Antworten vorgegeben?")
match("Ordne die Frageform ihrem Vorteil zu.",
      [["offene Frage", "liefert persönliche, ausführliche Antworten"], ["geschlossene Frage", "lässt sich schnell auswerten und vergleichen"]],
      "Gute Fragebögen mischen oft beide Formen.")
mc("Was ist bei einer Suggestivfrage problematisch, z. B. „Du findest doch auch, dass Jugendliche zu viel am Handy sind?“",
   ["Sie legt eine bestimmte Antwort nahe und verfälscht das Ergebnis.", "Sie ist zu kurz.", "Sie enthält ein Fremdwort.",
    "Sie kann nicht beantwortet werden."], 0, "Fragen in Umfragen und Interviews sollten neutral formuliert sein.", "suggerieren = jemandem etwas einreden")
order("Ordne die Schritte eines Interviews für ein Ethikprojekt.",
      ["Ziel und Fragen festlegen", "Gesprächspartner um Einverständnis bitten", "Interview führen und festhalten",
       "Antworten auswerten", "Ergebnisse vorstellen"],
      "Das Einverständnis ist wichtig, besonders wenn Antworten aufgezeichnet oder veröffentlicht werden.")
mc("Lea interviewt ihre Großmutter darüber, wie sie mit 15 ihre Freizeit verbracht hat. Welche Kompetenz übt sie dabei besonders?",
   ["einen Perspektivwechsel zwischen den Generationen", "das Rechnen mit Prozenten", "das Programmieren", "das Übersetzen ins Englische"], 0,
   "Durch Gespräche mit Älteren wird sichtbar, wie sich Lebensbedingungen, Werte und Zeitgestaltung verändert haben.", "Lea schaut aus der Sicht einer anderen Generation.")
mc("Was ist ein Lebensplan?", ["eine Vorstellung davon, welche Ziele man im Leben erreichen und wie man leben möchte",
   "ein Stundenplan für die Schule", "ein Fahrplan der Bahn", "ein Vertrag mit den Eltern"], 0,
   "Lebenspläne sind keine starren Vorgaben. Sie verändern sich mit Erfahrungen und Umständen.", "Es geht um das ganze Leben, nicht um einen Tag.")
tf("Ein guter Lebensplan sollte so starr sein, dass man ihn nie mehr ändern muss.", False,
   "Falsch. Das Leben bringt Unvorhergesehenes. Wer flexibel bleibt, kann Pläne anpassen, ohne seine Ziele ganz aufzugeben.")
mc("Was versteht man unter Work-Life-Balance?", ["ein ausgewogenes Verhältnis zwischen Arbeit und Privatleben",
   "möglichst viel Arbeit am Wochenende", "Sport im Büro", "ein Computerspiel"], 0,
   "Für Schülerinnen und Schüler gilt das auch: Schule, Hausaufgaben, Hobbys, Freunde und Erholung brauchen jeweils Raum.")
cloze("Die Zeit, die man selbst gestalten kann, nennt man ___zeit. Die Zeit, in der man fremde Pflichten erfüllt, nennt man ___zeit.",
      [["Frei", "frei", "Eigen", "eigen"], ["Pflicht", "pflicht", "Arbeits", "arbeits"]],
      "Wie viel Zeit wirklich frei ist, hängt stark von Lebenssituation und Pflichten ab.", "Gegensatz: frei und verpflichtet.")
mc("Was meinen Ökonomen mit „Opportunitätskosten“ der Zeit?",
   ["Wer seine Zeit für eine Sache nutzt, kann sie nicht gleichzeitig für etwas anderes nutzen; der entgangene Nutzen sind die Kosten.",
    "die Kosten für eine neue Uhr", "die Gebühr für einen verpassten Termin", "das Geld, das man für Freizeit ausgibt"], 0,
   "Jede Stunde am Handy ist eine Stunde, die nicht für Sport, Freunde oder Schlaf da ist. Zeit ist begrenzt, deshalb muss man wählen.",
   "Was entgeht mir, wenn ich mich für etwas entscheide?")
free("Wenn du an dich mit 30 Jahren denkst: Welche Ziele möchtest du erreicht haben, und was musst du heute dafür tun? Begründe.",
     "Ich möchte einen Beruf haben, der mir Spaß macht, und Zeit für Freunde und Sport. Dafür will ich heute in der Schule dranbleiben, "
     "aber mir auch Zeit für meine Hobbys nehmen, damit ich herausfinde, was mir wirklich liegt.",
     ["Mindestens ein Ziel ist genannt.", "Ein Bezug zur heutigen Zeitgestaltung wird hergestellt.", "Die Gedanken sind begründet."])
free("„Zeit ist Geld.“ Stimmst du dieser Aussage zu? Begründe mit einem Beispiel aus deinem Alltag.",
     "Teilweise. In der Arbeitswelt stimmt es, weil Arbeitszeit bezahlt wird. Aber Zeit mit Freunden oder Familie kann man nicht in Geld "
     "aufwiegen. Wenn ich mit meinem Opa angle, ist das keine verlorene Zeit, obwohl es nichts einbringt.",
     ["Eine Position ist erkennbar.", "Ein Beispiel wird genannt.", "Die Grenzen des ökonomischen Zeitbegriffs werden bedacht."])

# ------------------------------------------------------------------ Sterben, Tod und Trauer (9/10)
topic("tod")
mc("Wo sterben in Deutschland heute die meisten Menschen?", ["in Krankenhäusern und Pflegeheimen", "zu Hause in der Familie",
   "auf der Straße", "in Hospizen"], 0,
   "Die meisten Menschen wünschen sich, zu Hause zu sterben. Tatsächlich sterben die meisten in Krankenhäusern oder Pflegeheimen.",
   "Wunsch und Wirklichkeit fallen oft auseinander.")
mc("Was meinen Fachleute, wenn sie sagen, der Tod werde in unserer Gesellschaft oft „verdrängt“?",
   ["Über Sterben und Tod wird im Alltag wenig gesprochen, und Sterbende sind oft nicht mehr in der Familie.", "Es sterben keine Menschen mehr.",
    "Der Tod ist gesetzlich verboten.", "Friedhöfe wurden abgeschafft."], 0,
   "Früher starben die meisten Menschen zu Hause, Kinder erlebten das mit. Heute geschieht Sterben oft in Einrichtungen und bleibt unsichtbar.",
   "verdrängen = aus dem Bewusstsein schieben")
mc("Was ist ein Hospiz?", ["eine Einrichtung, in der Sterbende bis zuletzt begleitet, gepflegt und von Schmerzen entlastet werden",
   "ein Krankenhaus für Operationen", "ein Altersheim für gesunde Menschen", "ein Friedhof"], 0,
   "Im Hospiz geht es nicht mehr um Heilung, sondern um Lebensqualität, Würde und Begleitung in der letzten Lebensphase.",
   "Das Wort kommt vom lateinischen hospitium = Herberge.")
mc("Wer gründete 1967 in London das erste moderne Hospiz und gilt als Begründerin der Hospizbewegung?",
   ["Cicely Saunders", "Florence Nightingale", "Mutter Teresa", "Marie Curie"], 0,
   "Die Ärztin und Pflegerin Cicely Saunders betonte, dass Sterbende nicht nur körperliche, sondern auch seelische, soziale und spirituelle Bedürfnisse haben.",
   "Sie war Engländerin.")
mc("Was ist das Ziel der Palliativmedizin?", ["Beschwerden wie Schmerzen und Atemnot lindern, wenn eine Heilung nicht mehr möglich ist",
   "Krankheiten um jeden Preis heilen", "Medikamente testen", "Operationen beschleunigen"], 0,
   "Lateinisch „pallium“ heißt „Mantel“: Die Behandlung soll den Kranken wie ein Mantel umhüllen und schützen.", "pallium = Mantel")
multi("Was gehört nach Ansicht vieler Menschen zu einem menschenwürdigen Sterben?",
      ["möglichst wenig Schmerzen", "nicht allein sein müssen", "über die eigene Behandlung mitbestimmen können",
       "Zeit für Abschied von Angehörigen", "möglichst viele Untersuchungen bis zuletzt", "Geheimhaltung der Diagnose vor dem Kranken"], [0, 1, 2, 3],
      "Würde im Sterben heißt vor allem: als Person ernst genommen, begleitet und gut versorgt werden.",
      "Zwei Antworten übergehen die Wünsche des sterbenden Menschen.")
mc("Welche Ärztin beschrieb in den 1960er-Jahren Phasen, die viele Sterbende durchleben?",
   ["Elisabeth Kübler-Ross", "Cicely Saunders", "Hildegard von Bingen", "Verena Kast"], 0,
   "Die schweizerisch-amerikanische Ärztin führte viele Gespräche mit Sterbenden. Ihre Phasen sind ein Modell, kein fester Ablauf.",
   "Sie stammte aus der Schweiz und arbeitete in den USA.")
order("Ordne die fünf Phasen des Sterbens nach Elisabeth Kübler-Ross.",
      ["Nicht-wahrhaben-Wollen", "Zorn", "Verhandeln", "Depression", "Zustimmung"],
      "Kübler-Ross betonte selbst, dass nicht jeder alle Phasen in dieser Reihenfolge erlebt. Phasen können sich wiederholen oder überlappen.",
      "Am Anfang steht die Abwehr, am Ende das Annehmen.")
tf("Nach Kübler-Ross durchläuft jeder sterbende Mensch alle fünf Phasen genau einmal und in fester Reihenfolge.", False,
   "Falsch. Das Modell beschreibt typische Reaktionen. Menschen erleben sie unterschiedlich, manche Phasen gar nicht oder mehrmals.")
mc("Was ist Trauer?", ["eine natürliche Reaktion auf einen Verlust, die Gefühle, Gedanken und Verhalten betrifft", "eine Krankheit, die man behandeln muss",
   "ein Zeichen von Schwäche", "ein Gefühl, das nach einer Woche vorbei sein muss"], 0,
   "Trauer kann sehr unterschiedlich aussehen: Weinen, Wut, Rückzug, Erschöpfung oder scheinbare Normalität. Es gibt kein „richtiges“ Trauern.",
   "Trauer ist keine Krankheit.")
order("Ordne die vier Trauerphasen nach der Psychologin Verena Kast.",
      ["Nicht-wahrhaben-Wollen", "aufbrechende Gefühle", "Suchen und Sich-Trennen", "neuer Bezug zu sich und zur Welt"],
      "Am Ende steht nicht das Vergessen, sondern ein Leben, in dem der Verstorbene als Erinnerung einen Platz hat.",
      "Am Anfang steht der Schock, am Ende ein Neuanfang.")
multi("Welche Formen der Trauer und des Abschieds gibt es in Deutschland häufig?",
      ["Trauerfeier und Beerdigung", "Traueranzeige in der Zeitung oder im Internet", "Kondolenzkarte an die Angehörigen",
       "Grabbesuch und Kerzen", "Feuerwerk am Grab", "Verbot, über den Verstorbenen zu sprechen"], [0, 1, 2, 3],
      "Rituale geben Halt: Sie zeigen, dass man mit dem Verlust nicht allein ist.")
mc("Was bedeutet „kondolieren“?", ["den Angehörigen eines Verstorbenen sein Mitgefühl aussprechen", "jemanden zum Geburtstag beglückwünschen",
   "ein Testament schreiben", "einen Arzt rufen"], 0, "Lateinisch „condolere“ heißt „mitleiden“. Man sagt z. B. „Mein herzliches Beileid.“",
   "con = mit, dolere = Schmerz empfinden")
mc("Ben hat vor kurzem seinen Opa verloren. Was ist ein guter Weg, Anteilnahme zu zeigen?",
   ["Ihm sagen, dass es dir leidtut, und zuhören, wenn er reden möchte.", "So tun, als wäre nichts passiert.",
    "Ihm sagen, er solle sich zusammenreißen.", "Ihn ausfragen, woran sein Opa gestorben ist."], 0,
   "Anteilnahme heißt nicht, die richtigen Worte zu finden, sondern da zu sein. Viele Trauernde fühlen sich verletzt, wenn alle schweigen.",
   "Was würdest du dir selbst wünschen?")
tf("Auch Kinder und Jugendliche trauern, ihre Trauer kann aber anders aussehen als bei Erwachsenen, z. B. sprunghaft zwischen Spielen und Weinen.", True,
   "Richtig. Man spricht von „Pfützentrauer“: Kinder springen in die Trauer hinein und wieder heraus.")
match("Ordne jede Bestattungsform ihrer Beschreibung zu.",
      [["Erdbestattung", "Der Sarg wird im Grab beigesetzt."], ["Feuerbestattung", "Der Leichnam wird eingeäschert, die Urne beigesetzt."],
       ["Seebestattung", "Die Urne wird im Meer versenkt."], ["Baumbestattung", "Die Urne wird an den Wurzeln eines Baumes beigesetzt."]],
      "In Deutschland ist die Feuerbestattung inzwischen häufiger als die Erdbestattung.", "Achte auf Erde, Feuer, Wasser und Baum.")
tf("In Deutschland darf die Urne mit der Asche eines Verstorbenen grundsätzlich überall aufbewahrt werden, z. B. im Wohnzimmer.", False,
   "Falsch. In Deutschland gilt in fast allen Bundesländern eine Bestattungspflicht auf Friedhöfen oder in anderen zugelassenen Orten. "
   "Ausnahmen sind sehr begrenzt.", "Man spricht vom Friedhofszwang.")
match("Ordne jeden Brauch der Religion zu, in der er besonders verbreitet ist.",
      [["Auf das Grab werden kleine Steine gelegt.", "Judentum"], ["Der Leichnam wird in Tücher gehüllt, das Gesicht Richtung Mekka.", "Islam"],
       ["Der Leichnam wird verbrannt, die Asche oft einem Fluss wie dem Ganges übergeben.", "Hinduismus"],
       ["Am Grab wird an die Auferstehung erinnert, ein Kreuz steht auf dem Grab.", "Christentum"]],
      "Die Bräuche spiegeln die Vorstellungen der Religionen über den Tod und das, was danach kommt.", "Mekka, Ganges und Kreuz sind gute Spuren.")
mc("Warum werden Verstorbene im Judentum und im Islam traditionell möglichst schnell bestattet?",
   ["Die religiöse Tradition verlangt eine rasche Beerdigung aus Respekt vor dem Toten, meist innerhalb von ein bis zwei Tagen.",
    "Weil es keine Friedhöfe gibt.", "Weil Trauer verboten ist.", "Weil die Familie keine Zeit hat."], 0,
   "In Deutschland gelten Mindestfristen. Religiöse Gemeinschaften haben teilweise Ausnahmen erreicht, damit sie ihre Tradition leben können.",
   "Es geht um die Würde des Verstorbenen.")
mc("Wie heißt die siebentägige Trauerzeit nach einer Beerdigung im Judentum?", ["Schiwa", "Ramadan", "Fastenzeit", "Advent"], 0,
   "Während der Schiwa bleiben die engsten Angehörigen zu Hause. Freunde und Nachbarn besuchen sie, bringen Essen und spenden Trost.",
   "Das hebräische Wort hängt mit der Zahl sieben zusammen.")
mc("Welcher Gedenktag erinnert in der evangelischen Kirche am letzten Sonntag vor dem Advent an die Verstorbenen?",
   ["Totensonntag (Ewigkeitssonntag)", "Pfingstsonntag", "Palmsonntag", "Erntedank"], 0,
   "In der katholischen Kirche gibt es dafür Allerheiligen (1. November) und Allerseelen (2. November). Viele Menschen besuchen dann die Gräber.",
   "Er liegt im November.")
mc("Wie heißt das große mexikanische Fest, bei dem Familien ihrer Verstorbenen fröhlich mit Blumen, Musik und Zuckerschädeln gedenken?",
   ["Día de los Muertos (Tag der Toten)", "Halloween", "Karneval", "Thanksgiving"], 0,
   "Die Toten werden dabei als Gäste der Familie verstanden. Das Fest zeigt, dass Trauer und Lebensfreude sich nicht ausschließen.",
   "Der Name ist spanisch.")
tf("Die Trauerfarbe ist in allen Kulturen Schwarz.", False,
   "Falsch. In Indien und Teilen Ostasiens ist Weiß die traditionelle Trauerfarbe.", "Denke an Indien oder China.")
mc("Woran glaubten die alten Ägypter, weshalb sie ihre Toten mumifizierten?",
   ["Der Körper werde für das Weiterleben im Jenseits gebraucht.", "Mumien sollten als Statuen dienen.",
    "Die Toten sollten Krankheiten abwehren.", "Mumifizieren war nur ein Schmuck."], 0,
   "Beim Totengericht wurde nach ägyptischer Vorstellung das Herz gegen die Feder der Göttin Maat gewogen.",
   "Es geht um ein Leben nach dem Tod.")
mc("Wer brachte nach der griechischen Sage die Toten über den Fluss in die Unterwelt?", ["der Fährmann Charon", "Herkules", "Zeus",
   "Odysseus"], 0, "Deshalb legte man den Toten eine Münze (Obolus) in den Mund, als Fährgeld.", "Er wollte eine Münze als Fährgeld.")
match("Ordne jede Vorstellung vom Leben nach dem Tod der Religion oder Weltanschauung zu, in der sie zentral ist.",
      [["Auferstehung der Toten", "Christentum"], ["Wiedergeburt im Kreislauf des Samsara", "Hinduismus"],
       ["Erlöschen der Begierden und Ende der Wiedergeburten (Nirwana)", "Buddhismus"],
       ["Mit dem Tod endet das Bewusstsein endgültig.", "naturalistische (nicht religiöse) Sicht"]],
      "Die Auferstehung kennen auch Judentum und Islam. Hier ist jeweils die Religion genannt, für die die Vorstellung besonders prägend ist.",
      "Samsara und Nirwana sind Wörter aus Indien.")
mc("Was ist mit „Reinkarnation“ gemeint?", ["Wiedergeburt in einem neuen Körper", "Auferstehung am Ende der Zeiten",
   "Weiterleben als Geist im Haus", "ewiger Schlaf"], 0,
   "Im Hinduismus bestimmt das Karma, also die Folgen der eigenen Taten, wie die Wiedergeburt ausfällt.", "carne = Fleisch: wieder ins Fleisch kommen")
short("Wie heißt im Hinduismus und Buddhismus der Begriff für die Wirkung der eigenen Taten auf das künftige Leben? (ein Wort)", ["Karma", "Karman"],
      "Gute Taten bringen nach dieser Vorstellung eine gute Wiedergeburt, schlechte eine schlechtere.", "Ein Sanskrit-Wort für „Tat“, vier Buchstaben.")
mc("Welche Vorstellung vertrat Platon über die Seele?", ["Die Seele ist unsterblich und vom Körper unabhängig.",
   "Die Seele stirbt mit dem Körper.", "Menschen haben keine Seele.", "Nur Tiere haben eine Seele."], 0,
   "In seinem Dialog „Phaidon“ lässt Platon Sokrates kurz vor dessen Tod die Unsterblichkeit der Seele begründen.",
   "Er unterschied streng zwischen Körper und Seele.")
mc("Mit welchem Argument wollte der griechische Philosoph Epikur die Angst vor dem Tod nehmen?",
   ["„Solange wir sind, ist der Tod nicht da; ist der Tod da, sind wir nicht mehr.“", "„Nach dem Tod kommt man ins Paradies.“",
    "„Der Tod ist eine Strafe der Götter.“", "„Man kann den Tod durch Sport verhindern.“"], 0,
   "Epikur meinte: Was wir nicht erleben, kann uns nicht schaden. Deshalb sei die Angst vor dem Totsein unbegründet.",
   "Er argumentiert mit Empfindung: Wer tot ist, empfindet nichts.")
tf("Epikur bestreitet, dass man Angst vor dem Sterbeprozess, also vor Schmerzen, haben kann.", False,
   "Falsch. Sein Argument bezieht sich auf das Totsein, nicht auf das Sterben. Schmerzen und Abschied können sehr wohl belasten.",
   "Unterscheide Sterben und Totsein.")
mc("Welche zwei Möglichkeiten nennt Sokrates in Platons „Apologie“ für das, was der Tod sein könnte?",
   ["ein traumloser Schlaf oder ein Umzug der Seele an einen anderen Ort", "eine Strafe oder eine Belohnung", "Krankheit oder Gesundheit",
    "Wiedergeburt als Tier oder als Pflanze"], 0,
   "Sokrates folgert: In beiden Fällen sei der Tod nichts Schlimmes. Er sagte das, nachdem er zum Tode verurteilt worden war.",
   "Die eine Möglichkeit erinnert an eine ruhige Nacht.")
mc("Was ist eine Patientenverfügung?", ["eine schriftliche Erklärung, welche medizinischen Behandlungen man will oder ablehnt, falls man nicht mehr selbst entscheiden kann",
   "ein Rezept für Medikamente", "eine Krankmeldung für die Schule", "ein Testament über das Erbe"], 0,
   "Ärztinnen und Ärzte müssen sich an eine wirksame Patientenverfügung halten. So bleibt die Selbstbestimmung gewahrt.",
   "verfügen = festlegen")
match("Ordne die Begriffe der Sterbebegleitung und Sterbehilfe ihrer Bedeutung zu.",
      [["Sterbebegleitung", "einem Sterbenden beistehen, ohne den Tod herbeizuführen"],
       ["Behandlungsverzicht (früher passive Sterbehilfe)", "auf Wunsch des Patienten lebensverlängernde Maßnahmen unterlassen oder beenden"],
       ["indirekte Sterbehilfe", "starke Schmerzmittel geben, auch wenn sie das Leben verkürzen können"],
       ["Tötung auf Verlangen (aktive Sterbehilfe)", "das Leben eines Menschen auf dessen Wunsch gezielt beenden"]],
      "In Deutschland sind Sterbebegleitung, Behandlungsverzicht nach dem Willen des Patienten und indirekte Sterbehilfe erlaubt. "
      "Die Tötung auf Verlangen ist strafbar.", "Achte darauf, ob der Tod herbeigeführt wird.")
tf("Die Tötung auf Verlangen (aktive Sterbehilfe) ist in Deutschland verboten.", True,
   "Richtig. Sie ist nach Paragraf 216 des Strafgesetzbuchs strafbar, auch wenn der Betroffene sie ausdrücklich wünscht.",
   "Schau dir die Unterscheidungen der vorigen Aufgaben an.")
multi("Welche Werte stehen in der Debatte um Sterbehilfe häufig im Spannungsverhältnis?",
      ["Schutz des Lebens", "Selbstbestimmung", "Fürsorge", "Schutz vor Druck auf Alte und Kranke", "Wirtschaftswachstum", "Pünktlichkeit"],
      [0, 1, 2, 3],
      "Befürworter betonen meist die Selbstbestimmung, Kritiker die Gefahr, dass sich Schwerkranke als Last fühlen und unter Druck geraten.",
      "Zwei Antworten haben mit dem Thema nichts zu tun.")
mc("Was ist eine Organspende?", ["Organe eines Menschen werden nach seinem Tod (oder bei manchen Organen zu Lebzeiten) auf schwer kranke Menschen übertragen",
   "eine Geldspende für Krankenhäuser", "eine Blutspende", "ein Musikinstrument wird verschenkt"], 0,
   "Häufig gespendet werden z. B. Niere, Leber, Herz und Lunge. Viele Menschen warten jahrelang auf ein Spenderorgan.",
   "transplantieren = verpflanzen")
mc("Welche Regelung zur Organspende gilt in Deutschland seit 2012?",
   ["die Entscheidungslösung: Organe dürfen nur entnommen werden, wenn der Verstorbene oder seine Angehörigen zugestimmt haben",
    "die Widerspruchslösung: Jeder ist Spender, der nicht widersprochen hat", "Organspende ist ganz verboten", "Nur Ärzte dürfen spenden"], 0,
   "Bürgerinnen und Bürger sollen regelmäßig informiert und zu einer Entscheidung ermutigt werden. Der Bundestag hat 2020 eine "
   "Widerspruchslösung abgelehnt.", "Die Entscheidung liegt beim Einzelnen.")
match("Ordne jede Regelung ihrer Beschreibung zu.",
      [["Entscheidungslösung", "Spender ist nur, wer zu Lebzeiten zugestimmt hat oder dessen Angehörige zustimmen."],
       ["Widerspruchslösung", "Spender ist jeder, der zu Lebzeiten nicht ausdrücklich widersprochen hat."]],
      "Viele europäische Länder, z. B. Spanien und Österreich, haben die Widerspruchslösung. Dort gibt es meist mehr Spenderorgane.",
      "Zustimmen oder Widersprechen: Was muss man aktiv tun?")
mc("Ab welchem Alter kann man in Deutschland in einem Organspendeausweis einer Organspende zustimmen?", ["ab 16 Jahren", "ab 12 Jahren",
   "ab 21 Jahren", "erst ab 25 Jahren"], 0,
   "Widersprechen kann man schon ab 14 Jahren. Seit 2024 gibt es außerdem ein Online-Register, in dem man seine Entscheidung festhalten kann.",
   "Es ist ein Alter, in dem du vielleicht bald bist.")
tf("Bei der Organspende nach dem Tod ist in Deutschland der festgestellte Hirntod Voraussetzung.", True,
   "Richtig. Hirntod bedeutet den endgültigen, nicht umkehrbaren Ausfall aller Funktionen von Großhirn, Kleinhirn und Hirnstamm. "
   "Herz und Kreislauf werden dann nur noch durch Maschinen aufrechterhalten.")
multi("Welche Argumente werden häufig FÜR die Bereitschaft zur Organspende angeführt?",
      ["Man kann Leben retten.", "Nächstenliebe und Solidarität", "Man nimmt Angehörigen eine schwere Entscheidung ab, wenn man selbst entscheidet.",
       "Man wird dafür bezahlt.", "Man muss danach nicht mehr bestattet werden."], [0, 1, 2],
      "Organhandel ist in Deutschland verboten, eine Spende wird nicht bezahlt. Der Verstorbene wird nach der Entnahme würdig bestattet.",
      "Zwei Aussagen sind sachlich falsch.")
multi("Welche Bedenken äußern Menschen gegenüber der Organspende?",
      ["Unsicherheit, ob der Hirntod wirklich das Ende des Lebens ist", "Angst, dass weniger um das eigene Leben gekämpft wird",
       "religiöse oder persönliche Vorstellungen über die Unversehrtheit des Körpers", "Organspende ist in Deutschland Pflicht",
       "Man kann nur an Verwandte spenden"], [0, 1, 2],
      "Wichtig: Ob man spendet, ist eine freie Entscheidung. Beide Haltungen verdienen Respekt.", "Zwei Aussagen sind sachlich falsch.")
tf("Die großen Religionsgemeinschaften in Deutschland lehnen die Organspende grundsätzlich ab.", False,
   "Falsch. Die christlichen Kirchen und viele jüdische und muslimische Gelehrte sehen die Organspende als Akt der Nächstenliebe an, "
   "wenn sie freiwillig geschieht.")
mc("Welche Organe kann ein lebender Mensch in Deutschland an einen nahestehenden Menschen spenden?",
   ["eine Niere oder einen Teil der Leber", "das Herz", "beide Lungen", "die Augen"], 0,
   "Eine Lebendspende ist nur unter engen Voraussetzungen erlaubt, z. B. unter nahen Verwandten oder Menschen mit enger persönlicher Bindung.",
   "Man hat zwei davon oder eines, das nachwachsen kann.")
cloze("Eine Organspende nach dem Tod setzt in Deutschland den ___tod voraus. Man kann seine Entscheidung im Organspende___ festhalten.",
      [["Hirn"], ["ausweis", "register", "Ausweis", "Register"]],
      "Den Ausweis gibt es kostenlos, z. B. in Apotheken und Arztpraxen.", "Welches Organ steuert alles?")
mc("Was hilft Trauernden nach Ansicht von Fachleuten am meisten?",
   ["dass ihre Trauer angenommen wird und sie Zeit bekommen", "möglichst schnelle Ablenkung, damit sie nicht mehr daran denken",
    "Ratschläge wie „Das Leben geht weiter“", "Vorwürfe, wenn sie zu lange traurig sind"], 0,
   "Trauer braucht Zeit. Gut gemeinte Sätze wie „Das wird schon wieder“ können verletzen, weil sie den Schmerz kleinreden.",
   "Was nimmt den Menschen ernst?")
mc("Was ist ein Kondolenzbuch?", ["ein Buch, in das Menschen ihre Anteilnahme nach einem Todesfall schreiben", "ein Kochbuch",
   "ein Gesetzbuch", "ein Tagebuch"], 0, "Kondolenzbücher liegen z. B. bei Trauerfeiern aus. Die Angehörigen lesen später, wer an sie gedacht hat.",
   "Denke an „kondolieren“.")
tf("Wer in Trauer ist, fühlt oft nicht nur Traurigkeit, sondern auch Wut, Schuldgefühle oder Erleichterung, und das ist normal.", True,
   "Richtig. Gefühle in der Trauer sind oft widersprüchlich, z. B. Erleichterung nach langer Krankheit.")
mc("Wenn ein Mensch stark trauert und nicht mehr allein zurechtkommt: Wer kann helfen?",
   ["Trauerbegleiter, Beratungsstellen, Seelsorger oder Psychotherapeuten", "niemand, man muss allein damit fertigwerden",
    "nur die Polizei", "nur ein Rechtsanwalt"], 0,
   "Es gibt auch Trauergruppen für Kinder und Jugendliche. Hilfe zu suchen ist ein Zeichen von Stärke. Auch Telefonseelsorge und Nummer gegen Kummer hören zu.",
   "Es gibt Menschen, die das beruflich oder ehrenamtlich tun.")
mc("Was bedeutet die Aussage, der Tod sei ein „Wesensmerkmal des Lebens“?",
   ["Alles Lebendige ist endlich; Sterben gehört zum Leben dazu.", "Der Tod ist eine seltene Ausnahme.", "Nur Menschen sterben.",
    "Der Tod lässt sich durch Technik besiegen."], 0,
   "Viele Philosophen meinen: Gerade weil das Leben endlich ist, bekommen unsere Entscheidungen und unsere Zeit Gewicht.",
   "Wesensmerkmal = gehört notwendig dazu.")
free("Sollte in Deutschland die Widerspruchslösung bei der Organspende eingeführt werden? Wäge ein Argument dafür und eines dagegen ab und begründe deine Meinung.",
     "Dafür spricht, dass mehr Menschen gerettet werden könnten. Dagegen spricht, dass Schweigen nicht einfach als Zustimmung gelten sollte, "
     "weil es um den eigenen Körper geht. Ich bin eher dafür, wenn alle gut informiert werden und der Widerspruch ganz einfach ist.",
     ["Ein Argument dafür ist genannt.", "Ein Argument dagegen ist genannt.", "Eine begründete eigene Position ist erkennbar."])
free("Was würdest du einem Freund oder einer Freundin sagen oder schreiben, deren Haustier oder Großelternteil gestorben ist? Begründe deine Wortwahl.",
     "Ich würde schreiben: „Es tut mir sehr leid. Ich denke an dich. Wenn du reden willst, bin ich da.“ Ich würde keine Ratschläge geben, "
     "sondern zeigen, dass ich zuhöre, weil Trauernde vor allem Verständnis brauchen.",
     ["Eine respektvolle Formulierung ist genannt.", "Die Wortwahl ist begründet.", "Die Bedürfnisse des Trauernden werden bedacht."], meinung=False)

# ------------------------------------------------------------------ Glück und Tugend: antike Glücksethiken (9/10)
topic("glueck")
match("Im Deutschen hat „Glück“ zwei Bedeutungen. Ordne zu.",
      [["Glück haben", "ein günstiger Zufall, z. B. ein Lottogewinn (englisch: luck)"],
       ["glücklich sein", "ein dauerhaftes Gefühl, dass das eigene Leben gelingt (englisch: happiness)"]],
      "Die antiken Glücksethiken fragen nach dem zweiten: Wie gelingt ein gutes Leben, das nicht vom Zufall abhängt?",
      "Das Englische hat dafür zwei verschiedene Wörter.")
short("Wie heißt das griechische Wort für Glückseligkeit, ein zentraler Begriff der antiken Ethik?", ["Eudaimonia", "Eudämonie", "Eudaimonie",
      "Eudämonia"], "eu = gut, daimon = Geist. Wörtlich: einen guten Geist haben. Gemeint ist ein gelingendes, erfülltes Leben.",
      "Es beginnt mit „Eu…“ wie in Europa oder Euphorie.")
mc("Was ist eine Glücksethik (eudaimonistische Ethik)?", ["eine Ethik, die fragt, wie ein Mensch ein gutes, gelingendes Leben führen kann",
   "eine Anleitung zum Lottospielen", "eine Lehre von den Pflichten gegenüber dem Staat", "eine Sammlung von Glücksbringern"], 0,
   "Für die antiken Philosophen waren gutes Handeln und glückliches Leben eng verbunden. Wer tugendhaft lebt, lebt auch gut.",
   "Es geht um das ganze Leben, nicht um Zufall.")
mc("Welcher Philosoph schrieb die „Nikomachische Ethik“?", ["Aristoteles", "Platon", "Epikur", "Seneca"], 0,
   "Aristoteles (384–322 v. Chr.) war Schüler Platons und Lehrer Alexanders des Großen. Die Nikomachische Ethik ist eines der wichtigsten Werke der Ethik.",
   "Er war der Lehrer Alexanders des Großen.")
mc("Was ist nach Aristoteles das höchste Gut, das alle Menschen anstreben?", ["die Glückseligkeit (Eudaimonia)", "Reichtum", "Ruhm",
   "möglichst viel Vergnügen"], 0,
   "Reichtum strebt man an, um damit etwas anderes zu erreichen. Glückseligkeit dagegen will man um ihrer selbst willen, nicht für etwas anderes.",
   "Was will man nur um seiner selbst willen?")
tf("Reichtum ist nach Aristoteles kein höchstes Gut, weil man ihn nur als Mittel für etwas anderes anstrebt.", True,
   "Richtig. Geld ist ein Mittel. Das höchste Gut muss etwas sein, das man um seiner selbst willen erstrebt.")
mc("Worin besteht nach Aristoteles das Glück des Menschen?",
   ["in einer Tätigkeit der Seele gemäß der Tugend, ein ganzes Leben lang", "in möglichst viel Schlaf", "im Besitz vieler Dinge",
    "im Glück beim Würfelspiel"], 0,
   "Der Mensch ist ein vernünftiges Wesen. Er wird glücklich, wenn er seine besonderen Fähigkeiten, vor allem die Vernunft, gut gebraucht.",
   "Es hat mit Tätigsein und Tugend zu tun.")
cloze("Aristoteles schreibt: „Eine ___ macht noch keinen Frühling.“ Ebenso macht ein einzelner glücklicher Tag noch kein glückliches ___.",
      [["Schwalbe"], ["Leben"]],
      "Glück im Sinne der Eudaimonia zeigt sich erst über ein ganzes Leben, nicht in einem kurzen Moment.", "Ein Zugvogel.")
tf("Aristoteles meinte, zum glücklichen Leben gehörten auch äußere Güter wie Gesundheit, Freunde und ein gewisses Auskommen.", True,
   "Richtig. Anders als manche späteren Philosophen hielt er Glück ohne jede äußere Voraussetzung für kaum erreichbar.")
match("Ordne die zwei Arten von Tugenden nach Aristoteles ihrer Beschreibung zu.",
      [["ethische Tugenden (Charaktertugenden)", "entstehen durch Gewöhnung, z. B. Tapferkeit und Großzügigkeit"],
       ["dianoetische Tugenden (Verstandestugenden)", "entstehen durch Belehrung und Erfahrung, z. B. Klugheit und Weisheit"]],
      "Das griechische „ethos“ bedeutet auch Gewohnheit. Charakter bildet sich durch wiederholtes Handeln.", "ethos = Gewohnheit, dianoia = Denken")
mc("Wie wird man nach Aristoteles gerecht oder tapfer?", ["indem man gerecht oder tapfer handelt und es so zur Gewohnheit macht",
   "indem man ein Buch darüber liest", "es ist angeboren und lässt sich nicht ändern", "durch Zufall"], 0,
   "Aristoteles vergleicht das mit einem Handwerk: Man wird Baumeister durch Bauen und Kitharaspieler durch Kitharaspielen.",
   "Wie lernt man ein Instrument?")
match("Ordne nach Aristoteles jeder Tugend als Mitte das passende Zuviel zu.",
      [["Besonnenheit", "Zügellosigkeit"], ["Sanftmut", "Jähzorn"], ["Freundlichkeit", "Schmeichelei"], ["Hochherzigkeit", "Eitelkeit (Aufgeblasenheit)"]],
      "Die Tugend liegt in der Mitte zwischen zwei Lastern, dem Übermaß und dem Mangel. Die Mitte ist nicht immer genau die Hälfte, sondern das "
      "Angemessene für die Situation.", "Gesucht ist jeweils das Übermaß, nicht der Mangel.")
short("Wie nennt man die Lehre des Aristoteles, nach der die Tugend zwischen zwei Extremen liegt? (zwei Wörter, deutsch: „die … …“)",
      ["richtige Mitte", "Mesotes", "goldene Mitte", "Mesoteslehre", "rechte Mitte"],
      "Griechisch heißt das „mesotes“. Die Mitte bestimmt die praktische Klugheit, nicht eine Rechenformel.", "Weder zu viel noch zu wenig.")
mc("Warum braucht nach Aristoteles auch ein glücklicher Mensch Freunde?",
   ["Weil der Mensch ein Gemeinschaftswesen ist und das Gute gemeinsam besser erkannt und getan wird.", "Weil Freunde einem Geld leihen.",
    "Weil man allein nicht essen darf.", "Er braucht keine Freunde, wenn er glücklich ist."], 0,
   "Aristoteles hielt Freundschaft für „das Notwendigste im Leben“: Niemand möchte ohne Freunde leben, auch wenn er alle anderen Güter besäße.",
   "Denke an das Gemeinschaftswesen Mensch.")
mc("Was meint Aristoteles mit der Bezeichnung des Menschen als „zoon politikon“?",
   ["Der Mensch ist ein Gemeinschaftswesen und kann sein Glück nur mit anderen in einer Gemeinschaft verwirklichen.",
    "Jeder Mensch soll Politiker werden.", "Menschen sind wie Zootiere.", "Der Mensch lebt am besten allein."], 0,
   "Für Aristoteles gehören Freundschaft, Familie und die Polis (Stadtgemeinschaft) zum guten Leben.", "polis = Stadtgemeinschaft")
mc("Wer gründete um 306 v. Chr. in Athen eine Schule, die „der Garten“ genannt wurde?", ["Epikur", "Aristoteles", "Zenon", "Diogenes"], 0,
   "In Epikurs Garten lebten Freunde zusammen, auch Frauen und Sklaven waren willkommen, was damals ungewöhnlich war.", "Seine Anhänger heißen Epikureer.")
mc("Was ist nach Epikur das Ziel des glücklichen Lebens?", ["die Lust, verstanden als Freiheit von körperlichem Schmerz und seelischer Unruhe",
   "möglichst ausschweifende Feste", "Ruhm und Macht", "völlige Pflichterfüllung"], 0,
   "Epikur betont: Er meint nicht die Lust der Prasser, sondern Schmerzlosigkeit des Körpers und Ruhe der Seele.",
   "Epikur dachte eher an ein ruhiges als an ein wildes Leben.")
match("Ordne die griechischen Begriffe aus Epikurs Ethik ihrer Bedeutung zu.",
      [["Hedone", "Lust"], ["Ataraxia", "Seelenruhe, Unerschütterlichkeit"], ["Aponia", "Freiheit von körperlichem Schmerz"]],
      "Von „hedone“ kommt das Wort Hedonismus: die Lehre, dass Lust das höchste Gut ist.", "a- bedeutet „ohne“: ponos = Schmerz, taraxis = Unruhe.")
tf("Epikur empfahl, möglichst viel teures Essen und Wein zu genießen, um glücklich zu werden.", False,
   "Falsch. Epikur lebte selbst sehr einfach, mit Brot und Wasser. Wer wenig braucht, ist leichter zufrieden und unabhängiger.",
   "Er war für Bescheidenheit bekannt.")
match("Ordne die Begierden nach Epikur jeweils einem Beispiel zu.",
      [["natürlich und notwendig", "Durst stillen mit Wasser"], ["natürlich, aber nicht notwendig", "ein besonders feines Festessen"],
       ["weder natürlich noch notwendig", "Ruhm, Macht und Luxusgüter"]],
      "Epikur rät, vor allem die natürlichen und notwendigen Begierden zu befriedigen. Die übrigen machen eher unruhig und abhängig.",
      "Fragt: Braucht man es zum Leben? Will das die Natur?")
mc("Welche Lebensregel wird Epikur zugeschrieben?", ["„Lebe im Verborgenen.“", "„Erkenne dich selbst.“", "„Teile und herrsche.“",
   "„Wissen ist Macht.“"], 0,
   "Epikur riet, sich aus dem lauten öffentlichen Leben und dem Streben nach Macht herauszuhalten und lieber mit Freunden ruhig zu leben.",
   "Er riet von Politik und Ruhm eher ab.")
multi("Welche Sätze gehören zum „vierfachen Heilmittel“ (Tetrapharmakos) der Epikureer?",
      ["Die Götter sind nicht zu fürchten.", "Der Tod ist nicht zu fürchten.", "Das Gute ist leicht zu beschaffen.",
       "Das Schlimme ist leicht zu ertragen.", "Ruhm macht glücklich.", "Reichtum ist das höchste Gut."], [0, 1, 2, 3],
      "Diese vier Sätze sollten die Seele von Angst befreien und zur Ataraxia führen.", "Es sind vier Sätze, die Angst nehmen sollen.")
mc("Wie heißt der Gründer der Stoa?", ["Zenon von Kition", "Epikur", "Platon", "Pythagoras"], 0,
   "Zenon lehrte um 300 v. Chr. in Athen in einer bemalten Säulenhalle, der „Stoa poikile“. Daher der Name Stoa.",
   "Er kam aus Kition auf Zypern.")
match("Ordne jeden Stoiker seiner Beschreibung zu.",
      [["Seneca", "römischer Philosoph und Berater des Kaisers Nero"], ["Epiktet", "ehemaliger Sklave und Lehrer der Gelassenheit"],
       ["Mark Aurel", "römischer Kaiser, der „Selbstbetrachtungen“ schrieb"]],
      "Die Stoa wurde von Menschen aller Schichten vertreten, vom Sklaven bis zum Kaiser.", "Ein Kaiser, ein Sklave, ein Berater.")
mc("Welche Unterscheidung steht am Anfang von Epiktets „Handbüchlein der Moral“?",
   ["zwischen dem, was in unserer Macht steht, und dem, was nicht in unserer Macht steht", "zwischen Arm und Reich",
    "zwischen Göttern und Menschen", "zwischen Sommer und Winter"], 0,
   "In unserer Macht stehen unsere Urteile, unser Wollen und Handeln. Nicht in unserer Macht stehen z. B. Körper, Besitz, Ansehen und das Wetter.",
   "Was kannst du selbst bestimmen?")
match("Ordne nach Epiktet zu.",
      [["wie ich auf eine schlechte Note reagiere", "steht in meiner Macht"], ["ob es am Wandertag regnet", "steht nicht in meiner Macht"]],
      "Nach den Stoikern sollen wir uns um das kümmern, was wir beeinflussen können, und das andere gelassen hinnehmen.")
tf("Nach stoischer Lehre beunruhigen uns nicht die Dinge selbst, sondern unsere Meinungen und Urteile über die Dinge.", True,
   "Richtig. Das ist ein Grundsatz Epiktets. Wer sein Urteil ändert, kann auch gelassener mit Schwierigkeiten umgehen.")
mc("Was bedeutet „stoische Gelassenheit“ im heutigen Sprachgebrauch?", ["ruhig und unerschütterlich bleiben, auch wenn etwas schiefgeht",
   "laut schimpfen", "sofort aufgeben", "alles egal finden und nichts mehr tun"], 0,
   "Die Stoiker strebten die Apatheia an: Freiheit von heftigen Leidenschaften wie Zorn, Angst oder Gier. Gleichgültigkeit war damit nicht gemeint.",
   "Gelassen, aber nicht gleichgültig.")
mc("Was ist nach den Stoikern der Weg zum Glück?", ["im Einklang mit der Natur und der Vernunft leben und tugendhaft handeln",
   "möglichst viel Besitz anhäufen", "jede Lust sofort befriedigen", "allen Menschen aus dem Weg gehen"], 0,
   "Die Stoiker sahen die Welt als von Vernunft (Logos) durchdrungen. Wer vernünftig lebt, lebt naturgemäß und tugendhaft.",
   "Das Stichwort ist „naturgemäß“.")
tf("Für die Stoiker ist die Tugend allein schon ausreichend für ein glückliches Leben.", True,
   "Richtig. Gesundheit, Besitz oder Ansehen nennen die Stoiker „gleichgültige Dinge“: angenehm, aber für das Glück nicht entscheidend. "
   "Darin unterscheiden sie sich von Aristoteles.")
match("Ordne jede Schule ihrem Weg zum Glück zu.",
      [["Aristoteles", "tugendhaftes, vernünftiges Tätigsein in Gemeinschaft, mit etwas äußerem Glück"],
       ["Epikureer", "maßvolle Lust: Schmerzfreiheit und Seelenruhe"], ["Stoiker", "Tugend, Vernunft und Gelassenheit gegenüber dem Unverfügbaren"],
       ["Kyniker", "radikale Bedürfnislosigkeit"]],
      "Alle diese Schulen verbinden Glück mit einer bestimmten Lebenshaltung, nicht mit Zufall.", "Bedürfnislosigkeit passt zu Diogenes.")
mc("Welcher Philosoph soll in einem Fass (oder einer großen Tonne) gelebt haben, um seine Bedürfnislosigkeit zu zeigen?",
   ["Diogenes von Sinope", "Sokrates", "Aristoteles", "Seneca"], 0,
   "Diogenes war ein Kyniker. Die Kyniker verachteten Luxus und gesellschaftliche Konventionen.", "Er war ein Kyniker.")
mc("Was soll Diogenes geantwortet haben, als Alexander der Große ihm einen Wunsch freistellte?", ["„Geh mir ein wenig aus der Sonne.“",
   "„Mach mich reich.“", "„Gib mir ein Haus.“", "„Mach mich zum König.“"], 0,
   "Die Anekdote zeigt: Wer nichts braucht, ist auch von Mächtigen unabhängig.", "Er wollte nur, was er schon hatte.")
mc("Welche Lehre vertrat Aristippos von Kyrene?", ["Glück liegt im Genuss der Lust des Augenblicks.", "Glück liegt nur in der Pflichterfüllung.",
   "Glück ist unerreichbar.", "Glück liegt in der Gelassenheit gegenüber Schmerz."], 0,
   "Anders als Epikur betonten die Kyrenaiker die körperliche Lust des Moments. Epikur hielt dagegen die dauerhafte Ruhe für wichtiger.",
   "Er war ein früher Hedonist.")
mc("Welche These wird Sokrates zugeschrieben?", ["Tugend ist Wissen: Wer das Gute wirklich erkannt hat, tut es auch.",
   "Tugend ist angeboren und unveränderlich.", "Tugend ist unnötig.", "Tugend bedeutet, reich zu sein."], 0,
   "Nach Sokrates handelt niemand freiwillig schlecht. Schlechtes Handeln beruht auf Unwissen über das wirklich Gute.",
   "Er glaubte an die Macht der Einsicht.")
match("Ordne die vier Kardinaltugenden nach Platon ihrer Erklärung zu.",
      [["Weisheit", "das Gute erkennen"], ["Tapferkeit", "standhaft bleiben, auch wenn es gefährlich wird"],
       ["Besonnenheit", "Begierden maßvoll beherrschen"], ["Gerechtigkeit", "für die richtige Ordnung in der Seele und in der Gemeinschaft sorgen"]],
      "Bei Platon ist die Gerechtigkeit die Tugend, die die anderen drei in die richtige Ordnung bringt.", "Besonnen = maßvoll.")
mc("Was meint der Begriff „Tugend“ in der antiken Philosophie (griechisch „arete“)?",
   ["die Bestform oder Vortrefflichkeit, also das Beste, was in einem Wesen angelegt ist", "Gehorsam gegenüber Eltern",
    "eine strenge Kleiderordnung", "ein Verbot"], 0,
   "Auch ein Messer hatte eine „arete“: gut schneiden. Die Tugend des Menschen ist, gut als Mensch zu leben.", "Auch ein Rennpferd kann eine haben.")
mc("Welche heutige Vorstellung von Tugend unterscheidet sich am stärksten von der antiken?",
   ["Tugend als altmodische Bravheit oder Unterordnung", "Tugend als gute Charaktereigenschaft", "Tugend als Mitte zwischen Extremen",
    "Tugend als Voraussetzung für Glück"], 0,
   "Heute klingt „tugendhaft“ für viele altmodisch. In der Antike bedeutete Tugend dagegen Stärke und Vortrefflichkeit, die glücklich macht.",
   "Welche Vorstellung hat mit „Vortrefflichkeit“ wenig zu tun?")
mc("Was beschreibt der Psychologe Mihaly Csikszentmihalyi mit dem Begriff „Flow“?",
   ["einen Zustand völliger Vertiefung in eine Tätigkeit, die fordert, aber nicht überfordert", "eine Wasserströmung",
    "langes Ausschlafen", "das Gefühl nach einem Lottogewinn"], 0,
   "Flow erleben Menschen z. B. beim Musizieren, Sport oder Programmieren. Das erinnert an Aristoteles: Glück entsteht im guten Tätigsein.",
   "Man vergisst dabei die Zeit.")
mc("Was ist die „hedonistische Tretmühle“?", ["Man gewöhnt sich schnell an Verbesserungen und will dann immer mehr, ohne dauerhaft glücklicher zu werden.",
   "ein Fitnessgerät", "ein antikes Mühlrad", "ein Gesellschaftsspiel"], 0,
   "Das neue Handy freut nur kurz. Das passt zu Epikurs Warnung vor Begierden, die nie zur Ruhe kommen.", "Man läuft und kommt nicht voran.")
tf("Studien zeigen, dass Lottogewinner nach einiger Zeit oft nicht dauerhaft glücklicher sind als vorher.", True,
   "Richtig. Viele Menschen kehren nach großen Ereignissen nach einer Weile zu ihrem gewohnten Glücksniveau zurück.")
multi("Welche Faktoren hängen nach der heutigen Glücksforschung besonders stark mit Lebenszufriedenheit zusammen?",
      ["gute soziale Beziehungen", "Gesundheit", "das Gefühl, sein Leben selbst gestalten zu können", "sinnvolle Tätigkeit",
       "möglichst viele Follower", "ein möglichst teures Auto"], [0, 1, 2, 3],
      "Ab einem gewissen Einkommen steigt das Glück mit mehr Geld kaum noch. Beziehungen sind einer der stärksten Glücksfaktoren.",
      "Was würden die antiken Philosophen dazu sagen?")
mc("Welches Land misst neben der Wirtschaftsleistung offiziell auch das „Bruttonationalglück“?", ["Bhutan", "Deutschland", "Kanada",
   "Brasilien"], 0, "Der kleine Staat im Himalaya hat das Konzept in den 1970er-Jahren eingeführt.", "Ein kleines Königreich im Himalaya.")
cloze("Die Lehre, nach der die Lust das höchste Gut ist, heißt ___. Die Lehre, nach der die Glückseligkeit das Ziel des Lebens ist, heißt ___.",
      [["Hedonismus"], ["Eudämonismus", "Eudaimonismus"]], "Epikur ist Hedonist und Eudämonist zugleich: Für ihn besteht das Glück in der richtig verstandenen Lust.",
      "hedone = Lust, eudaimonia = Glückseligkeit")
mc("Jonas sagt: „Ich bin glücklich, wenn ich jeden Abend zocken kann.“ Was würde Aristoteles wahrscheinlich entgegnen?",
   ["Vergnügen allein reicht nicht; zum guten Leben gehört, die eigenen Fähigkeiten tugendhaft zu entfalten.", "Das ist das höchste Glück.",
    "Glück ist reiner Zufall.", "Nur Arbeit macht glücklich."], 0,
   "Aristoteles hielt ein Leben, das nur auf Vergnügen ausgerichtet ist, für ein Leben „nach Art des Viehs“, also unter den Möglichkeiten des Menschen.",
   "Was ist für Aristoteles das Besondere am Menschen?")
mc("Lea ärgert sich über einen verpassten Bus. Was würde ihr ein Stoiker raten?",
   ["Den verpassten Bus kann sie nicht ändern, wohl aber, wie sie darüber urteilt und was sie jetzt tut.",
    "Sie soll sich möglichst lange ärgern.", "Sie soll den Busfahrer beschimpfen.", "Sie soll nie wieder Bus fahren."], 0,
   "Das ist die Unterscheidung Epiktets zwischen dem, was in unserer Macht steht, und dem, was nicht in unserer Macht steht.",
   "Denke an Epiktet.")
order("Ordne die Philosophen nach ihrer Lebenszeit, vom frühesten zum spätesten.", ["Sokrates", "Aristoteles", "Epikur", "Seneca", "Mark Aurel"],
      "Sokrates (5. Jh. v. Chr.), Aristoteles und Epikur (4./3. Jh. v. Chr.), Seneca (1. Jh. n. Chr.), Mark Aurel (2. Jh. n. Chr.).",
      "Die beiden Römer lebten nach Christi Geburt.")
free("Welche der antiken Glückslehren (Aristoteles, Epikur oder Stoa) überzeugt dich am meisten? Begründe mit einem Beispiel aus deinem Leben.",
     "Mich überzeugt die Stoa, weil ich mich oft über Dinge aufrege, die ich nicht ändern kann, z. B. Verspätungen. Wenn ich mich auf das "
     "konzentriere, was ich selbst in der Hand habe, bin ich ruhiger.",
     ["Eine Lehre ist genannt und richtig wiedergegeben.", "Ein Beispiel ist genannt.", "Die Wahl ist begründet."])
free("Vergleiche die antike Vorstellung von Glück mit dem, was heute in Werbung und sozialen Medien als Glück gezeigt wird.",
     "In Werbung und sozialen Medien wird Glück oft mit Konsum, Aussehen und aufregenden Erlebnissen verbunden. Die antiken Philosophen "
     "sahen Glück eher in Tugend, Freundschaft, Maß und Seelenruhe. Epikur würde vor den vielen unnötigen Begierden warnen.",
     ["Mindestens ein antiker Gedanke ist richtig genannt.", "Ein heutiges Glücksbild ist beschrieben.", "Ein Unterschied oder eine Gemeinsamkeit ist herausgearbeitet."],
     meinung=False)

# ------------------------------------------------------------------ Pflicht und Nutzen: Kant und der Utilitarismus (9/10)
topic("pflicht_nutzen")
match("Ordne die beiden großen Typen ethischer Theorien ihrer Leitfrage zu.",
      [["Pflichtethik (deontologische Ethik)", "Ist die Handlung an sich richtig, unabhängig von ihren Folgen?"],
       ["Nutzenethik (Utilitarismus)", "Welche Handlung hat die besten Folgen für das Wohl aller Betroffenen?"]],
      "Griechisch „deon“ heißt Pflicht. Der Utilitarismus gehört zu den Folgenethiken (Konsequentialismus).", "deon = Pflicht, utilis = nützlich")
mc("Wann und wo lebte Immanuel Kant?", ["1724–1804 in Königsberg", "384–322 v. Chr. in Athen", "1483–1546 in Wittenberg",
   "1806–1873 in London"], 0, "Kant verließ seine Heimatstadt Königsberg (heute Kaliningrad) kaum. Er gilt als einer der bedeutendsten Philosophen der Aufklärung.",
   "Er war ein Philosoph der Aufklärung im 18. Jahrhundert.")
mc("Wie heißt die Schrift, in der Kant 1785 den kategorischen Imperativ zum ersten Mal ausführlich begründete?",
   ["Grundlegung zur Metaphysik der Sitten", "Nikomachische Ethik", "Leviathan", "Utilitarismus"], 0,
   "Die kurze, aber schwierige Schrift ist bis heute ein Grundtext der Ethik. 1788 folgte die „Kritik der praktischen Vernunft“.",
   "Sitten = Moral")
mc("Was ist nach Kant das Einzige, was ohne Einschränkung gut ist?", ["ein guter Wille", "Reichtum", "Glück", "Intelligenz"], 0,
   "Kant schreibt: Verstand, Mut oder Reichtum können auch schlecht gebraucht werden. Nur der gute Wille ist an sich selbst gut.",
   "Es geht um das Wollen, nicht um Fähigkeiten oder Besitz.")
mc("Was ist nach Kant eine Maxime?", ["ein persönlicher Grundsatz, nach dem jemand handelt", "ein Gesetz des Staates",
   "ein Sprichwort", "eine Belohnung"], 0, "Beispiel: „Wenn ich in Geldnot bin, leihe ich mir Geld und verspreche, es zurückzuzahlen, auch wenn ich weiß, dass ich es nicht kann.“",
   "Eine Regel, die man sich selbst gibt.")
cloze("Kants kategorischer Imperativ lautet: „Handle nur nach derjenigen ___, durch die du zugleich wollen kannst, dass sie ein allgemeines ___ werde.“",
      [["Maxime"], ["Gesetz"]], "Man prüft: Könnte meine Handlungsregel für alle Menschen gelten, ohne sich selbst zu widersprechen?",
      "Ein persönlicher Grundsatz soll zu einer Regel für alle werden können.")
match("Ordne die beiden Arten von Imperativen nach Kant zu.",
      [["hypothetischer Imperativ", "„Wenn du gute Noten willst, dann lerne.“"], ["kategorischer Imperativ", "„Du sollst nicht lügen.“ – ohne Wenn und Aber"]],
      "Hypothetische Imperative gelten nur unter einer Bedingung (wenn ich ein bestimmtes Ziel habe). Der kategorische Imperativ gilt unbedingt.",
      "kategorisch = unbedingt")
mc("Warum ist ein falsches Versprechen nach Kant nicht verallgemeinerbar?",
   ["Wenn alle falsche Versprechen gäben, würde niemand mehr Versprechen glauben, und das Versprechen selbst wäre unmöglich.",
    "Weil es verboten ist.", "Weil man dafür bestraft wird.", "Weil es unhöflich ist."], 0,
   "Die Maxime zerstört sich selbst, wenn sie allgemein gilt. Das ist ein Widerspruch im Denken, nicht nur eine schlechte Folge.",
   "Was wäre ein Versprechen noch wert?")
cloze("Die Selbstzweckformel lautet: „Handle so, dass du die Menschheit, sowohl in deiner Person als in der Person eines jeden andern, jederzeit zugleich als ___, niemals bloß als ___ brauchst.“",
      [["Zweck"], ["Mittel"]], "Menschen haben Würde. Man darf sie nie nur benutzen, z. B. durch Täuschung oder Zwang.",
      "Ein Werkzeug ist ein Mittel, ein Mensch nicht nur.")
tf("Nach der Selbstzweckformel ist es verboten, andere Menschen überhaupt als Mittel zu nutzen, zum Beispiel einen Busfahrer, um zur Schule zu kommen.", False,
   "Falsch. Das Wort „bloß“ ist entscheidend. Der Busfahrer stimmt zu und wird bezahlt und respektiert. Verboten ist, jemanden nur als Werkzeug zu behandeln.",
   "Achte auf das Wort „bloß“.")
mc("Welche Handlung verstößt am deutlichsten gegen die Selbstzweckformel?",
   ["Ben lügt Mia an, damit sie ihm ihre Hausaufgaben gibt, die er dann als eigene abgibt.", "Lea bezahlt beim Bäcker für ihre Brötchen.",
    "Jonas fragt seinen Bruder um Hilfe bei Mathe.", "Mia bittet eine Freundin, sie zum Training zu fahren, und bedankt sich."], 0,
   "Ben täuscht Mia. Sie kann nicht frei zustimmen, er benutzt sie bloß für seinen Zweck.", "Wer wird getäuscht?")
match("Ordne die Beispiele nach Kant zu.",
      [["Ein Händler gibt korrektes Wechselgeld, weil er sonst Kunden verlieren würde.", "pflichtgemäß, aber nicht aus Pflicht"],
       ["Ein Händler gibt korrektes Wechselgeld, weil Ehrlichkeit seine Pflicht ist.", "aus Pflicht"],
       ["Ein Händler betrügt ein Kind beim Wechselgeld.", "pflichtwidrig"]],
      "Nur Handlungen aus Pflicht haben nach Kant moralischen Wert. Die äußere Handlung kann gleich aussehen, der Grund ist verschieden.",
      "Entscheidend ist das Motiv.")
tf("Nach Kant hat eine gute Tat, die man nur aus Eigennutz tut, keinen moralischen Wert, auch wenn sie äußerlich richtig ist.", True,
   "Richtig. Für Kant zählt die Gesinnung: Handelt jemand aus Achtung vor dem moralischen Gesetz?")
match("Ordne die Begriffe ihrer Bedeutung zu.",
      [["Autonomie", "Selbstgesetzgebung: Die Vernunft gibt sich selbst das moralische Gesetz."],
       ["Heteronomie", "Fremdbestimmung: Man handelt, weil Neigungen, Strafen oder andere es vorgeben."]],
      "Für Kant ist der Mensch frei, wenn er nach dem Gesetz seiner eigenen Vernunft handelt, nicht wenn er tut, wozu er gerade Lust hat.",
      "autos = selbst, heteros = anders, nomos = Gesetz")
mc("Ein Mörder fragt an der Tür, wo sich dein Freund versteckt. Was meinte Kant in einer späten Schrift dazu?",
   ["Man darf auch in diesem Fall nicht lügen.", "Man muss lügen.", "Man soll die Tür einfach zumachen, das ist alles.",
    "Man soll den Mörder fragen, warum er fragt."], 0,
   "Kant hielt das Lügenverbot für ausnahmslos. Viele Kritiker halten diese Folgerung für zu streng. Das Beispiel ist bis heute umstritten.",
   "Kant hielt Pflichten für unbedingt.")
multi("Welche Kritikpunkte werden oft gegen Kants Pflichtethik vorgebracht?",
      ["Sie kann zu starr sein, z. B. beim ausnahmslosen Lügenverbot.", "Sie hilft wenig, wenn zwei Pflichten sich widersprechen.",
       "Gefühle wie Mitleid zählen nicht als moralischer Grund.", "Sie fordert, nur auf den eigenen Vorteil zu achten.",
       "Sie erlaubt jede Handlung, die Spaß macht."], [0, 1, 2],
      "Die beiden letzten Aussagen beschreiben Kant völlig falsch. Seine Ethik betont gerade, dass Eigennutz und Lust nicht entscheiden.",
      "Zwei Aussagen widersprechen Kants Grundidee.")
cloze("Die Goldene Regel lautet in positiver Form: „Behandle andere so, wie du selbst ___ werden möchtest.“", [["behandelt"]],
      "In negativer Form: „Was du nicht willst, dass man dir tu, das füg auch keinem andern zu.“",
      "Ein Partizip zum Verb behandeln.")
mc("Worin liegt ein wichtiger Unterschied zwischen der Goldenen Regel und dem kategorischen Imperativ?",
   ["Die Goldene Regel geht von den eigenen Wünschen aus, der kategorische Imperativ von der Verallgemeinerbarkeit durch die Vernunft.",
    "Die Goldene Regel gilt nur für Christen.", "Der kategorische Imperativ ist älter.", "Es gibt keinen Unterschied."], 0,
   "Ein Problem der Goldenen Regel: Was ich mir wünsche, muss nicht das sein, was der andere sich wünscht oder was richtig ist.",
   "Woher kommt der Maßstab: aus meinen Wünschen oder aus der Vernunft?")
tf("Kant hielt die Goldene Regel für einen vollwertigen Ersatz für den kategorischen Imperativ.", False,
   "Falsch. Kant nannte sie in einer Anmerkung „trivial“. Sie könne nicht alle Pflichten begründen, z. B. nicht die Pflichten gegen sich selbst.",
   "Er hielt sie für zu schwach.")
mc("Welches Problem der Goldenen Regel zeigt dieses Beispiel? Ein Angeklagter sagt zum Richter: „Du möchtest auch nicht ins Gefängnis, also verurteile mich nicht.“",
   ["Die Goldene Regel kann missbraucht werden, wenn nur eigene Wünsche zählen und nicht, was gerecht ist.",
    "Die Goldene Regel verbietet Gerichte.", "Der Angeklagte hat recht.", "Richter dürfen keine Regeln anwenden."], 0,
   "Dieses Beispiel stammt sinngemäß von Kant selbst. Der kategorische Imperativ fragt dagegen: Kann die Regel für alle gelten?")
mc("Wer gilt als Begründer des klassischen Utilitarismus?", ["Jeremy Bentham", "Immanuel Kant", "Aristoteles", "Thomas Hobbes"], 0,
   "Der Engländer Jeremy Bentham (1748–1832) wollte Moral und Gesetze an einem klaren Maßstab ausrichten: dem Glück der Menschen.",
   "Er war ein englischer Jurist und Philosoph.")
cloze("Der Grundsatz des Utilitarismus lautet: Richtig ist, was das größte ___ der größten ___ bewirkt.", [["Glück"], ["Zahl", "Anzahl"]],
      "Es zählen die Folgen für alle Betroffenen, und jeder zählt gleich viel.", "Es geht um möglichst viel Wohl für möglichst viele.")
match("Ordne die vier Prinzipien des Utilitarismus ihrer Erklärung zu.",
      [["Folgenprinzip", "Eine Handlung wird nach ihren Folgen beurteilt."], ["Nutzenprinzip", "Die Folgen werden danach bewertet, wie nützlich sie sind."],
       ["hedonistisches Prinzip", "Nützlich ist, was Freude oder Glück vermehrt und Leid verringert."],
       ["Sozialprinzip", "Es zählt das Wohl aller Betroffenen, nicht nur das eigene."]],
      "Zusammen ergeben die vier Prinzipien den Kern des klassischen Utilitarismus.", "hedone = Lust, Freude")
mc("Wie nennt man Benthams Verfahren, Freude und Leid einer Handlung nach Kriterien wie Intensität und Dauer zu berechnen?",
   ["hedonistisches Kalkül", "kategorischer Imperativ", "Goldene Regel", "Schleier des Nichtwissens"], 0,
   "Bentham nannte sieben Kriterien, u. a. Intensität, Dauer, Gewissheit, Nähe und Ausmaß (wie viele Menschen betroffen sind).",
   "Kalkül = Berechnung")
multi("Welche Kriterien nennt Bentham, um Freude und Leid zu messen?", ["Intensität", "Dauer", "Gewissheit", "Ausmaß (Zahl der Betroffenen)",
      "Schönheit", "Alter der Person"], [0, 1, 2, 3],
      "Weitere Kriterien sind Nähe, Folgenträchtigkeit und Reinheit. Schönheit oder Alter gehören nicht dazu: Jeder zählt gleich.",
      "Jeder Mensch zählt gleich viel.")
mc("Welchen Gedanken fügte John Stuart Mill dem Utilitarismus hinzu?",
   ["Freuden unterscheiden sich nicht nur in der Menge, sondern auch in ihrer Qualität (höhere und niedere Freuden).",
    "Nur die Menge der Freude zählt.", "Pflichten sind wichtiger als Folgen.", "Glück ist nicht messbar und daher unwichtig."], 0,
   "Geistige Freuden wie Bildung, Kunst oder Freundschaft hielt Mill für wertvoller als rein körperliche Freuden.", "Er unterschied höhere und niedere Freuden.")
cloze("Mill schrieb: „Es ist besser, ein unzufriedener Mensch zu sein als ein zufriedenes ___; besser ein unzufriedener ___ als ein zufriedener Narr.“",
      [["Schwein"], ["Sokrates"]], "Mill meint: Wer höhere Freuden kennt, würde sie nicht gegen bloßes Wohlbehagen eintauschen.",
      "Ein Tier und ein berühmter Philosoph.")
tf("Im Utilitarismus zählt das Glück eines Königs mehr als das Glück eines Bettlers.", False,
   "Falsch. Ein Grundsatz Benthams lautet sinngemäß: Jeder zählt für einen, niemand für mehr als einen. Darin steckt ein starker Gleichheitsgedanke.",
   "Denke an das Sozialprinzip.")
match("Ordne die Formen des Utilitarismus zu.",
      [["Handlungsutilitarismus", "Jede einzelne Handlung wird nach ihren Folgen beurteilt."],
       ["Regelutilitarismus", "Man prüft, welche allgemeine Regel die besten Folgen hätte, wenn alle sie befolgen."]],
      "Der Regelutilitarismus soll Probleme vermeiden, etwa dass im Einzelfall eine Lüge oder Ungerechtigkeit erlaubt wäre.",
      "Einzelfall oder Regel?")
multi("Welche Kritikpunkte werden häufig gegen den Utilitarismus vorgebracht?",
      ["Glück lässt sich kaum genau messen und vergleichen.", "Rechte von Minderheiten könnten dem Glück der Mehrheit geopfert werden.",
       "Man kann die Folgen oft nicht sicher vorhersehen.", "Er interessiert sich nicht für das Glück der Menschen.",
       "Er erlaubt nur Handlungen aus Pflicht."], [0, 1, 2],
      "Die beiden letzten Aussagen sind falsch: Gerade das Glück aller ist der Maßstab des Utilitarismus.", "Zwei Aussagen beschreiben eher Kant.")
mc("Fünf Schwerkranke brauchen dringend Organe. Ein gesunder Besucher im Krankenhaus hätte passende. Warum lehnen fast alle Ethiker eine Organentnahme ohne seine Zustimmung ab?",
   ["Ein Mensch darf nicht bloß als Mittel benutzt werden; seine Würde und sein Recht auf Leben gelten unabhängig von der Rechnung.",
    "Weil fünf weniger als eins sind.", "Weil Krankenhäuser keine Organe brauchen.", "Weil der Besucher zu jung ist."], 0,
   "Das Gedankenexperiment zeigt die Grenze einer reinen Nutzenrechnung. Auch die meisten Utilitaristen lehnen das ab, z. B. weil sonst niemand mehr ins Krankenhaus ginge.",
   "Denke an die Selbstzweckformel.")
mc("Was ist ein Gedankenexperiment in der Ethik?", ["eine ausgedachte Situation, mit der man prüft, was unsere Grundsätze in einem Fall bedeuten",
   "ein Versuch im Chemielabor", "eine Umfrage auf der Straße", "eine Mathearbeit"], 0,
   "Gedankenexperimente wie das Weichenstellerproblem machen sichtbar, wo verschiedene Ethiken zu unterschiedlichen Urteilen kommen.",
   "Es findet nur im Kopf statt.")
mc("Beim Weichenstellerproblem rast eine Straßenbahn auf fünf Menschen zu. Man könnte sie auf ein Gleis umleiten, auf dem ein Mensch steht. Welche Begründung ist typisch utilitaristisch?",
   ["„Umstellen, denn fünf gerettete Leben wiegen mehr als eines.“", "„Nicht umstellen, denn Töten ist immer verboten.“",
    "„Es kommt nur darauf an, ob man die Menschen kennt.“", "„Man darf gar nichts tun.“"], 0,
   "Der Utilitarist vergleicht die Folgen. Ein Pflichtethiker fragt eher, ob man aktiv einen Menschen töten darf.", "Wer rechnet die Folgen gegeneinander auf?")
tf("Bei Gedankenexperimenten wie dem Weichenstellerproblem gibt es eine Lösung, auf die sich alle Philosophinnen und Philosophen geeinigt haben.", False,
   "Falsch. Gerade weil die Fälle umstritten sind, eignen sie sich, um verschiedene Ethiken zu vergleichen.")
match("Ordne jede Begründung der passenden Ethik zu.",
      [["„Lügen ist falsch, weil eine Welt, in der alle lügen, nicht funktionieren kann.“", "Kant"],
       ["„Diese Lüge ist falsch, weil sie mehr Leid als Freude verursacht.“", "Utilitarismus"],
       ["„Ich lüge nicht, weil ich ein ehrlicher Mensch sein will.“", "Tugendethik"]],
      "Alle drei kommen hier zum selben Ergebnis, aber mit verschiedenen Begründungen.", "Pflicht, Folgen oder Charakter?")
mc("Was ist nach Max Weber der Unterschied zwischen Gesinnungsethik und Verantwortungsethik?",
   ["Gesinnungsethik fragt vor allem nach der guten Absicht, Verantwortungsethik nach den absehbaren Folgen des Handelns.",
    "Gesinnungsethik gilt nur für Politiker.", "Verantwortungsethik verbietet jedes Handeln.", "Es gibt keinen Unterschied."], 0,
   "Weber stellte diese Unterscheidung 1919 in seinem Vortrag „Politik als Beruf“ vor. Er meinte, Politiker bräuchten beides.",
   "Absicht oder Folgen?")
mc("Welche Aussage passt zu Kants Pflichtethik?", ["„Der Zweck heiligt nicht die Mittel.“", "„Hauptsache, das Ergebnis stimmt.“",
   "„Was mir nützt, ist gut.“", "„Der Stärkere hat recht.“"], 0,
   "Für Kant kann ein guter Zweck eine Handlung nicht rechtfertigen, die gegen die Pflicht verstößt, z. B. eine Lüge.")
mc("Mia findet ein Portemonnaie mit 50 Euro. Wie würde ein Utilitarist überlegen?",
   ["Er würde vergleichen, welche Folgen das Behalten und das Zurückgeben für alle Betroffenen haben.", "Er würde fragen, ob er Lust hat.",
    "Er würde nur an sich selbst denken.", "Er würde würfeln."], 0,
   "Der Verlierer leidet unter dem Verlust, das Vertrauen sinkt. Die Bilanz spricht meist für die Rückgabe.", "Das Sozialprinzip zählt.")
mc("Welche Frage stellt man mit dem kategorischen Imperativ, wenn man überlegt, sich beim Bus vorzudrängeln?",
   ["„Kann ich wollen, dass sich alle immer vordrängeln?“", "„Werde ich erwischt?“", "„Habe ich es eilig?“", "„Ist der Bus voll?“"], 0,
   "Wenn sich alle vordrängeln, gibt es keine Schlange mehr, und der Vorteil des Vordrängelns verschwindet. Die Maxime ist nicht verallgemeinerbar.",
   "Universalisierung: Was wäre, wenn alle so handeln?")
order("Ordne die Schritte, mit denen man eine Handlung mit dem kategorischen Imperativ prüft.",
      ["die eigene Maxime formulieren", "sich vorstellen, alle würden nach dieser Maxime handeln", "prüfen, ob dabei ein Widerspruch entsteht",
       "die Handlung als erlaubt oder verboten beurteilen"], "So kann man den Test auch auf Alltagsfälle anwenden.",
      "Zuerst muss klar sein, nach welcher Regel man handeln will.")
order("Ordne die Schritte einer utilitaristischen Abwägung.",
      ["Handlungsmöglichkeiten sammeln", "alle Betroffenen feststellen", "Freude und Leid der Folgen abschätzen",
       "die Handlung mit dem größten Gesamtnutzen wählen"], "Jeder Betroffene zählt dabei gleich viel.", "Zuerst braucht man die Möglichkeiten.")
mc("Woher stammt das Wort „Utilitarismus“?", ["vom lateinischen „utilis“ = nützlich", "vom griechischen „utopia“ = Nirgendland",
   "vom englischen „utility room“ = Abstellkammer", "vom lateinischen „ultimus“ = der Letzte"], 0,
   "Nützlich heißt hier: förderlich für das Glück und das Wohlergehen aller.", "Nutzenethik.")
mc("Lebte John Stuart Mill vor oder nach Kant?", ["nach Kant (1806–1873)", "vor Kant (um 1500)", "gleichzeitig mit Platon",
   "im 20. Jahrhundert (1920–2000)"], 0, "Mill war Engländer und wuchs im Umfeld Benthams auf. Sein Buch „Utilitarismus“ erschien 1861.",
   "Er war ein Philosoph des 19. Jahrhunderts.")
short("Wie nennt man Ethiken, die eine Handlung allein nach ihren Folgen beurteilen? (Fremdwort)", ["Konsequentialismus", "Folgenethik",
      "konsequentialistische Ethik", "Folgenethiken"], "Der Utilitarismus ist die bekannteste konsequentialistische Ethik.",
      "Folge heißt auf Lateinisch consequentia.")
short("Wie nennt man Ethiken, die vor allem nach Pflichten und Regeln fragen? (Fremdwort, beginnt mit D)", ["Deontologie", "deontologische Ethik",
      "Pflichtethik", "deontologische Ethiken"], "Griechisch „deon“ = das Erforderliche, die Pflicht. Kants Ethik ist das bekannteste Beispiel.",
      "deon = Pflicht")
tf("Pflichtethik und Utilitarismus kommen in den meisten Alltagsfällen zu ähnlichen Urteilen, z. B. dass Diebstahl falsch ist.", True,
   "Richtig. Die Unterschiede zeigen sich vor allem in schwierigen Grenzfällen und in der Begründung.")
mc("Welcher Satz ist eine Maxime im Sinne Kants?", ["„Ich helfe anderen, wenn sie in Not sind.“", "„Heute regnet es.“",
   "„Kant lebte in Königsberg.“", "„Zwei plus zwei ist vier.“"], 0,
   "Eine Maxime ist ein Handlungsgrundsatz. Die anderen Sätze sind Tatsachenaussagen.", "Eine Maxime sagt, wie ich handle.")
mc("Welche Pflicht ergibt sich nach Kant auch gegenüber sich selbst?", ["die eigenen Fähigkeiten nicht verkümmern zu lassen",
   "immer möglichst viel Spaß zu haben", "nie Hilfe anzunehmen", "keine Freunde zu haben"], 0,
   "Kants Beispiel: Wer Talente hat, kann nicht wollen, dass alle Menschen ihre Talente brachliegen lassen.", "Denke an Talente.")
free("Ben hat Mia versprochen, ihr Geheimnis niemandem zu erzählen. Nun erfährt er, dass sie sich in Gefahr bringt. Wie würden ein Kantianer und ein Utilitarist urteilen, und wie würdest du entscheiden?",
     "Ein Kantianer würde betonen, dass Versprechen gelten, aber auch fragen, ob es eine Pflicht gibt, Mias Leben zu schützen. Ein Utilitarist "
     "würde abwägen, dass das Brechen des Versprechens weniger Leid verursacht als die Gefahr. Ich würde mit Mia sprechen und notfalls eine "
     "Vertrauensperson einweihen, weil ihre Sicherheit wichtiger ist.",
     ["Die kantische Sicht ist erkennbar.", "Die utilitaristische Sicht ist erkennbar.", "Eine eigene begründete Entscheidung wird getroffen."])
free("Ist der kategorische Imperativ im Alltag brauchbar? Begründe an einem selbst gewählten Beispiel.",
     "Ja, oft. Wenn ich überlege, ob ich im Test abschreibe, frage ich: Könnte ich wollen, dass alle abschreiben? Dann wären Tests sinnlos. "
     "In schwierigen Fällen, wenn sich Pflichten widersprechen, hilft er aber weniger.",
     ["Ein Beispiel wird mit dem kategorischen Imperativ geprüft.", "Eine Position ist erkennbar.", "Eine Grenze oder ein Vorteil wird genannt."])

# ------------------------------------------------------------------ Menschenbilder und Gesellschaftsmodelle (9/10)
topic("menschenbilder")
mc("Was ist ein Menschenbild?", ["eine Grundvorstellung davon, wie der Mensch von Natur aus ist und was er sein soll",
   "ein Porträtfoto", "ein Gemälde in einem Museum", "ein Spiegel"], 0,
   "Menschenbilder beeinflussen, wie wir erziehen, Gesetze machen und Gesellschaft gestalten. Oft sind sie uns gar nicht bewusst.",
   "Es ist kein Bild zum Anschauen, sondern eine Vorstellung.")
tf("Menschenbilder haben Folgen für die Gestaltung von Staat und Gesellschaft.", True,
   "Richtig. Wer den Menschen für gefährlich hält, will eher einen starken Staat. Wer ihn für gut hält, traut ihm mehr Freiheit zu.")
mc("Wie beschreibt Thomas Hobbes den Naturzustand, also das Leben der Menschen ohne Staat?",
   ["als Krieg aller gegen alle", "als friedliches Paradies", "als Leben in kleinen, glücklichen Familien", "als ewige Monarchie"], 0,
   "Ohne eine Macht, die alle in Schranken hält, misstrauen sich die Menschen. Jeder muss jeden fürchten, das Leben ist „einsam, armselig, ekelhaft, tierisch und kurz“.",
   "Hobbes hatte ein eher pessimistisches Menschenbild.")
mc("In welchem Werk entwickelte Thomas Hobbes 1651 seine Staatslehre?", ["Leviathan", "Utopia", "Der Gesellschaftsvertrag", "Politeia"], 0,
   "Der Leviathan ist ein Seeungeheuer aus der Bibel. Hobbes nutzt es als Bild für den mächtigen Staat, der Frieden sichert.",
   "Der Titel ist der Name eines biblischen Seeungeheuers.")
cloze("Ein lateinisches Sprichwort, das Hobbes aufgriff, lautet: „Homo homini ___“ – der Mensch ist dem Menschen ein Wolf.", [["lupus"]],
      "Das Sprichwort geht auf den römischen Komödiendichter Plautus zurück. Hobbes verwendete es in seinem Werk „Vom Bürger“.",
      "Lateinisch für Wolf.", exact=True)
mc("Welche Lösung schlägt Hobbes vor, um den Krieg aller gegen alle zu beenden?",
   ["Alle übertragen ihre Macht durch einen Vertrag an einen starken Herrscher, der Frieden und Sicherheit garantiert.",
    "Jeder bewaffnet sich noch stärker.", "Die Menschen ziehen in den Wald.", "Es soll gar keine Regeln geben."], 0,
   "Hobbes rechtfertigt den Staat nicht mit Gott, sondern mit dem Eigeninteresse der Menschen an Sicherheit. Das ist die Idee des Gesellschaftsvertrags.",
   "Sicherheit gegen Freiheit.")
mc("Was ist ein Gesellschaftsvertrag (in der Philosophie)?",
   ["eine gedachte Vereinbarung, durch die Menschen sich auf einen Staat und gemeinsame Regeln einigen", "ein Mietvertrag",
    "ein Arbeitsvertrag mit einer Firma", "ein Vertrag zwischen zwei Staaten"], 0,
   "Hobbes, Locke und Rousseau entwickelten unterschiedliche Vertragstheorien. Gemeint ist kein echtes Dokument, sondern ein Gedankenmodell.",
   "Es handelt sich um ein Gedankenmodell.")
mc("Welche natürlichen Rechte des Menschen soll der Staat nach John Locke vor allem schützen?", ["Leben, Freiheit und Eigentum",
   "Ruhm, Macht und Ehre", "Essen, Schlafen und Spielen", "Religion, Sprache und Kleidung"], 0,
   "Für Locke hat der Mensch schon vor jedem Staat Rechte. Verletzt eine Regierung diese Rechte, darf das Volk Widerstand leisten.",
   "Diese Trias steht später ähnlich in der amerikanischen Unabhängigkeitserklärung.")
match("Ordne jedem Denker sein Menschenbild zu.",
      [["Thomas Hobbes", "Der Mensch ist von Natur aus selbstsüchtig und misstrauisch."],
       ["Jean-Jacques Rousseau", "Der Mensch ist von Natur aus gut und wird durch die Gesellschaft verdorben."],
       ["John Locke", "Der Mensch ist vernünftig und hat von Natur aus Rechte, braucht aber einen Staat zu deren Schutz."],
       ["Aristoteles", "Der Mensch ist ein Gemeinschaftswesen, das nur in der Polis sein Ziel erreicht."]],
      "Aus den unterschiedlichen Menschenbildern folgen unterschiedliche Vorstellungen vom richtigen Staat.", "Hobbes ist der Pessimist, Rousseau der Optimist.")
cloze("Rousseau beginnt sein Werk „Der Gesellschaftsvertrag“ (1762) mit dem Satz: „Der Mensch ist frei geboren, und überall liegt er in ___.“",
      [["Ketten"]], "Rousseau kritisiert, dass Gesellschaft, Eigentum und Ungleichheit die ursprüngliche Freiheit zerstört haben.",
      "Etwas, womit man Gefangene fesselt.")
mc("Was versteht Rousseau unter dem „Gemeinwillen“ (volonté générale)?",
   ["den Willen, der auf das Wohl aller gerichtet ist, nicht nur die Summe der Einzelinteressen", "den Willen des Königs",
    "den Willen der Reichsten", "den Willen einer einzelnen Partei"], 0,
   "Rousseau unterscheidet den Gemeinwillen vom „Willen aller“, der bloßen Summe privater Wünsche.", "Es geht um das Gemeinwohl.")
mc("Worauf führt Rousseau die Ungleichheit unter den Menschen zurück?", ["vor allem auf die Entstehung des Privateigentums",
   "auf die Natur, die alle ungleich macht", "auf zu viel Bildung", "auf das Klima"], 0,
   "Rousseau schreibt sinngemäß: Der Erste, der ein Stück Land einzäunte und sagte „Das ist mein“, war der wahre Gründer der bürgerlichen Gesellschaft.",
   "Denke an einen Zaun um ein Stück Land.")
mc("Welcher französische Denker forderte 1748 in „Vom Geist der Gesetze“ die Teilung der Staatsgewalt?", ["Montesquieu", "Rousseau",
   "Voltaire", "Descartes"], 0,
   "Gesetzgebung, Ausführung und Rechtsprechung sollen in verschiedenen Händen liegen, damit niemand zu viel Macht hat. Das setzt ein realistisches Menschenbild voraus: Macht verführt.",
   "Sein Werk heißt im Original „De l’esprit des lois“.")
match("Ordne die drei Staatsgewalten ihrer Aufgabe zu.",
      [["Legislative", "Gesetze beschließen"], ["Exekutive", "Gesetze ausführen"], ["Judikative", "Recht sprechen"]],
      "In Deutschland: Parlamente, Regierung und Verwaltung, unabhängige Gerichte.", "lex = Gesetz, iudex = Richter")
mc("Welchen Idealstaat beschreibt Platon in seinem Werk „Politeia“ (Der Staat)?",
   ["einen Staat mit drei Ständen, in dem Philosophen herrschen, Wächter schützen und Bauern und Handwerker versorgen",
    "eine Demokratie, in der alle per Losverfahren alles entscheiden", "einen Staat ohne Regeln", "ein Königreich nach Erbfolge"], 0,
   "Platon meinte: Erst wenn Philosophen Könige werden oder Könige Philosophen, endet das Unglück der Staaten.", "Wer sollte nach Platon herrschen?")
match("Ordne Platons Seelenteilen den passenden Stand im Idealstaat zu.",
      [["Vernunft", "Herrscher (Philosophen)"], ["Mut", "Wächter"], ["Begierde", "Bauern und Handwerker"]],
      "Wie die Seele gerecht ist, wenn die Vernunft führt, ist der Staat gerecht, wenn jeder Stand seine Aufgabe erfüllt.",
      "Die Vernunft soll führen.")
mc("Wer schrieb 1516 das Buch „Utopia“ über einen idealen Inselstaat?", ["Thomas Morus", "Thomas Hobbes", "Karl Marx", "Platon"], 0,
   "Thomas Morus (Thomas More) war ein englischer Staatsmann. In Utopia gibt es kein Privateigentum, alle arbeiten und lernen.",
   "Er war Lordkanzler in England.")
short("„Utopie“ kommt aus dem Griechischen. Was bedeutet das Wort wörtlich? (ein Wort, deutsch)", ["Nirgendort", "Nirgendwo", "Nicht-Ort",
      "Nichtort", "kein Ort", "nirgends"], "ou = nicht, topos = Ort. Eine Utopie ist ein Wunschbild einer Gesellschaft, die es (noch) nicht gibt.",
      "ou = nicht, topos = Ort")
match("Ordne die Begriffe zu.",
      [["Utopie", "positives Zukunftsbild einer idealen Gesellschaft"], ["Dystopie", "abschreckendes Zukunftsbild einer unterdrückten Gesellschaft"]],
      "Dystopien wie George Orwells „1984“ warnen vor Überwachung und Gleichschaltung.", "dys = schlecht")
mc("In welchem Roman überwacht der „Große Bruder“ jeden Menschen?", ["„1984“ von George Orwell", "„Utopia“ von Thomas Morus",
   "„Momo“ von Michael Ende", "„Emil und die Detektive“ von Erich Kästner"], 0,
   "Der 1949 erschienene Roman ist die bekannteste Dystopie. Ausdrücke wie „Big Brother“ stammen daher.", "Der Titel ist eine Jahreszahl.")
mc("Worum geht es in Aldous Huxleys Roman „Schöne neue Welt“ (1932)?",
   ["um eine Gesellschaft, in der Menschen durch Züchtung, Konsum und Drogen zufrieden und unfrei gehalten werden", "um eine Reise zum Mond",
    "um eine mittelalterliche Ritterburg", "um einen Detektiv in London"], 0,
   "Anders als in „1984“ wird hier nicht durch Angst, sondern durch Vergnügen kontrolliert. Die Frage ist: Ist Glück ohne Freiheit wertvoll?",
   "Die Menschen sind dort scheinbar glücklich.")
mc("Welche Aussage beschreibt das christliche Menschenbild?", ["Der Mensch ist als Ebenbild Gottes geschaffen und hat deshalb eine unverlierbare Würde.",
   "Der Mensch ist nur ein Zufallsprodukt ohne Wert.", "Nur bestimmte Menschen haben Würde.", "Der Mensch ist von Natur aus vollkommen."], 0,
   "Nach dem ersten Buch Mose schuf Gott den Menschen „zu seinem Bilde“. Zugleich gilt der Mensch als fehlbar und auf Vergebung angewiesen.",
   "Denke an die Schöpfungsgeschichte.")
mc("Welchen Gedanken vertrat der Renaissance-Philosoph Pico della Mirandola in seiner Rede „Über die Würde des Menschen“ (1486)?",
   ["Der Mensch hat keinen festen Platz in der Welt, sondern kann selbst bestimmen, was aus ihm wird.", "Der Mensch ist ein Tier wie jedes andere.",
    "Der Mensch kann nichts an sich ändern.", "Nur Könige haben Würde."], 0,
   "Für Pico liegt die Würde des Menschen in seiner Freiheit, sich selbst zu formen. Das ist ein Kern des humanistischen Menschenbilds.",
   "Es geht um Freiheit und Selbstgestaltung.")
mc("Welches Menschenbild liegt dem Modell des „Homo oeconomicus“ in den Wirtschaftswissenschaften zugrunde?",
   ["Der Mensch entscheidet rational und versucht, seinen eigenen Nutzen zu maximieren.", "Der Mensch handelt nur aus Mitleid.",
    "Der Mensch ist von Gott zum Arbeiten bestimmt.", "Der Mensch hat keine Interessen."], 0,
   "Das Modell ist eine Vereinfachung. Forschungen zeigen, dass Menschen oft auch fair, großzügig oder ganz und gar nicht rational handeln.",
   "oeconomicus = wirtschaftlich")
mc("Welche Sicht auf den Menschen ergibt sich aus Charles Darwins Evolutionstheorie?",
   ["Der Mensch ist ein Lebewesen, das sich wie alle Lebewesen in der Evolution entwickelt hat.", "Der Mensch hat sich nie verändert.",
    "Der Mensch stammt von heutigen Schimpansen ab.", "Der Mensch steht außerhalb der Natur."], 0,
   "Mensch und Schimpanse haben gemeinsame Vorfahren, aber der Mensch stammt nicht von heutigen Affen ab. Darwins Hauptwerk erschien 1859.",
   "Achtung bei der Affen-Antwort: heutige Affen sind keine Vorfahren.")
match("Ordne jedes Menschenbild seinem Kerngedanken zu.",
      [["christliches Menschenbild", "Geschöpf und Ebenbild Gottes"], ["humanistisches Menschenbild", "freies, vernunftbegabtes Wesen, das sich bildet"],
       ["naturwissenschaftlich-biologisches Menschenbild", "Lebewesen, entstanden durch Evolution"],
       ["pessimistisches Menschenbild (Hobbes)", "von Eigeninteresse und Angst getrieben"]],
      "Viele Menschen verbinden Elemente aus mehreren Menschenbildern.", "Ein Begriff verweist auf Gott, einer auf Darwin.")
mc("Welches Menschenbild liegt laut Bundesverfassungsgericht dem Grundgesetz zugrunde?",
   ["eine Person, die eigenständig ist und zugleich auf die Gemeinschaft bezogen und an sie gebunden", "ein isolierter Einzelgänger",
    "ein Untertan, der dem Staat gehorcht", "ein Wesen ohne Rechte"], 0,
   "Das Gericht betont: nicht das isolierte, selbstherrliche Individuum, sondern die gemeinschaftsbezogene Person mit eigener Würde.",
   "Freiheit und Gemeinschaft gehören zusammen.")
tf("Der Satz „Die Würde des Menschen ist unantastbar“ steht im ersten Artikel des Grundgesetzes.", True,
   "Richtig. Artikel 1 bildet die Grundlage aller Grundrechte. Er kann auch durch eine Verfassungsänderung nicht abgeschafft werden.")
mc("Welcher Zusammenhang zwischen Menschenbild und Staatsmodell ist plausibel?",
   ["Wer Menschen für machtgierig hält, wird Macht teilen und kontrollieren wollen.", "Wer Menschen für gut hält, will einen Polizeistaat.",
    "Menschenbilder haben nichts mit Politik zu tun.", "Ein pessimistisches Menschenbild führt immer zur Anarchie."], 0,
   "Die Gewaltenteilung beruht auf der Erfahrung, dass Macht missbraucht werden kann. Darum sollen sich die Gewalten gegenseitig kontrollieren.",
   "Denke an Montesquieu.")
mc("Welches Menschenbild beschreibt Karl Marx (1818–1883)?", ["Der Mensch verwirklicht sich durch Arbeit und ist durch die gesellschaftlichen Verhältnisse geprägt.",
   "Der Mensch ist ein reines Vernunftwesen ohne Körper.", "Der Mensch ist von Gott zum Herrschen bestimmt.", "Der Mensch lebt am besten allein."], 0,
   "Marx kritisierte, dass Menschen in der Fabrikarbeit seiner Zeit ihrer Arbeit entfremdet werden. Seine Gesellschaftsentwürfe sind bis heute umstritten.",
   "Er war Philosoph und Ökonom im 19. Jahrhundert.")
mc("Was bedeutet „Entfremdung“ bei Marx?", ["Der Arbeiter erkennt sich in seiner Arbeit und ihrem Produkt nicht mehr wieder, weil beides ihm nicht gehört.",
   "Man zieht in ein fremdes Land.", "Man lernt eine Fremdsprache.", "Man verliert seine Freunde."], 0,
   "Am Fließband stellt jemand ein Teil her, das er nie als Ganzes sieht und das ihm nicht gehört.", "Denke an Fließbandarbeit.")
tf("Utopien haben in der Geschichte nur Gutes bewirkt.", False,
   "Falsch. Utopien können zu Verbesserungen anregen. Versuche, eine „perfekte“ Gesellschaft mit Gewalt durchzusetzen, führten aber auch zu Diktaturen und Leid.")
mc("Welcher Gedanke wird dem Existenzialismus (z. B. Jean-Paul Sartre) zugeschrieben?",
   ["Der Mensch hat kein vorgegebenes Wesen, sondern macht sich durch seine Entscheidungen erst zu dem, was er ist.",
    "Der Mensch ist durch seine Gene völlig festgelegt.", "Der Mensch hat keine Wahl.", "Der Mensch ist ein Mängelwesen ohne Freiheit."], 0,
   "Man fasst das so zusammen: Die Existenz geht der Essenz (dem Wesen) voraus. Damit trägt jeder volle Verantwortung für sein Handeln.",
   "Existenz vor Wesen.")
multi("Welche Fragen stellt eine philosophische Anthropologie (Lehre vom Menschen)?",
      ["Was unterscheidet den Menschen vom Tier?", "Ist der Mensch frei?", "Ist der Mensch von Natur aus gut oder böse?",
       "Wie viele Menschen leben in Thüringen?", "Wie hoch ist der höchste Berg?"], [0, 1, 2],
      "Die letzten beiden Fragen sind Sachfragen für Statistik oder Geografie.", "anthropos = Mensch")
cloze("Kant fasst die Philosophie in vier Fragen: Was kann ich wissen? Was soll ich tun? Was darf ich hoffen? Was ist der ___?",
      [["Mensch"]], "Kant meinte, die ersten drei Fragen liefen alle auf die vierte hinaus. Sie wird in der Oberstufe ausführlich behandelt.",
      "Um ihn geht es im ganzen Thema.")
mc("Welche Eigenschaft wird in vielen Menschenbildern als besonders menschlich angesehen?", ["Vernunft und Sprache", "Fell", "Winterschlaf",
   "Instinktgesteuertes Verhalten"], 0, "Aristoteles nannte den Menschen das Lebewesen, das Sprache (logos) hat.",
   "Aristoteles: zoon logon echon")
mc("Mia meint: „Menschen sind von Natur aus egoistisch, deshalb braucht es strenge Strafen.“ Wessen Menschenbild steht ihr am nächsten?",
   ["Thomas Hobbes", "Jean-Jacques Rousseau", "Pico della Mirandola", "Epikur"], 0,
   "Hobbes folgert aus dem Eigeninteresse der Menschen, dass nur eine starke Macht Frieden sichert.", "Wer sprach vom Krieg aller gegen alle?")
mc("Jonas meint: „Kinder sind von Natur aus gut. Schlecht werden sie erst durch eine schlechte Umgebung.“ Wessen Denken steht ihm am nächsten?",
   ["Jean-Jacques Rousseau", "Thomas Hobbes", "Montesquieu", "Thomas Morus"], 0,
   "Rousseau schrieb auch einen Erziehungsroman, „Emil“, in dem ein Kind möglichst natürlich und frei aufwächst.", "Er schrieb auch „Emil“.")
order("Ordne die Werke nach ihrem Erscheinungsjahr.", ["Utopia (Morus)", "Leviathan (Hobbes)", "Vom Geist der Gesetze (Montesquieu)",
      "Der Gesellschaftsvertrag (Rousseau)", "1984 (Orwell)"],
      "1516, 1651, 1748, 1762, 1949.", "Morus lebte in der Renaissance, Orwell im 20. Jahrhundert.")
order("Ordne die Denker nach ihrer Lebenszeit.", ["Platon", "Thomas Morus", "Thomas Hobbes", "John Locke", "Jean-Jacques Rousseau", "Karl Marx"],
      "Platon lebte in der Antike, Morus in der Renaissance, Hobbes und Locke im 17., Rousseau im 18., Marx im 19. Jahrhundert.",
      "Hobbes war älter als Locke.")
mc("Was ist ein Gedankenexperiment wie der „Naturzustand“ bei Hobbes?",
   ["eine gedachte Situation ohne Staat, um zu begründen, warum wir einen Staat brauchen", "ein historischer Bericht über die Steinzeit",
    "ein Bericht über Tiere im Wald", "eine Abenteuergeschichte"], 0,
   "Der Naturzustand muss nie wirklich existiert haben. Er dient dazu, die Aufgabe des Staates zu klären.", "Es ist eine Annahme, kein Bericht.")
tf("Locke, Rousseau und Hobbes waren sich einig, dass die Macht des Staates von der Zustimmung der Menschen ausgehen muss, nicht von Gott oder Herkunft.", True,
   "Richtig. Das ist die gemeinsame Grundidee der Vertragstheorien. Wie viel Macht der Staat haben soll, sahen sie aber sehr unterschiedlich.")
mc("Wie stellt sich Lockes Menschenbild in der amerikanischen Unabhängigkeitserklärung (1776) dar?",
   ["Alle Menschen sind gleich geschaffen und haben unveräußerliche Rechte wie Leben, Freiheit und das Streben nach Glück.",
    "Der König hat alle Rechte.", "Nur Grundbesitzer sind Menschen.", "Rechte gibt es nur für Soldaten."], 0,
   "Aus Lockes „Eigentum“ wurde dort „das Streben nach Glück“. Dass die Rechte damals nicht für Sklaven galten, zeigt den Abstand zwischen Anspruch und Wirklichkeit.",
   "Life, liberty and the pursuit of happiness.")
short("Wie heißt der gedachte Zustand ohne Staat und Gesetze, von dem Hobbes, Locke und Rousseau ausgehen? (ein Wort)", ["Naturzustand", "Urzustand"], "Alle drei fragen: Wie lebten Menschen ohne Staat, und warum sollten sie einen Staat gründen?",
      "Zustand vor jeder Kultur und Ordnung: der …zustand.")
tf("Nach Hobbes darf das Volk den Herrscher absetzen, sobald er unbequeme Gesetze erlässt.", False,
   "Falsch. Hobbes kennt kaum ein Widerstandsrecht, weil sonst der Krieg aller gegen alle zurückkehren würde. Locke dagegen erlaubt Widerstand gegen eine Regierung, die die Rechte der Bürger verletzt.",
   "Hobbes fürchtet vor allem Bürgerkrieg.")
match("Ordne jedem Denker seine Vorstellung vom Staat zu.",
      [["Hobbes", "ein Herrscher mit fast unbeschränkter Macht, der Frieden erzwingt"],
       ["Locke", "eine begrenzte Regierung, die Rechte schützt und abgesetzt werden kann"],
       ["Rousseau", "das Volk selbst bestimmt die Gesetze nach dem Gemeinwillen"]],
      "Die moderne Demokratie hat von allen dreien gelernt: Gewaltmonopol, Grundrechte und Volkssouveränität.",
      "Wer hatte das pessimistischste Menschenbild?")
mc("Was bedeutet „Volkssouveränität“, eine Idee, die besonders auf Rousseau zurückgeht?", ["Alle Staatsgewalt geht vom Volk aus.",
   "Der König besitzt das Volk.", "Das Volk darf nicht wählen.", "Nur Gelehrte dürfen herrschen."], 0,
   "Im Grundgesetz steht in Artikel 20: „Alle Staatsgewalt geht vom Volke aus.“", "souverän = höchste Gewalt besitzend")
multi("Welche Merkmale haben Dystopien in Romanen und Filmen häufig?", ["totale Überwachung", "Unterdrückung abweichender Meinungen",
      "Manipulation der Sprache und der Nachrichten", "freie Wahlen und unabhängige Gerichte", "eine freie Presse"], [0, 1, 2],
      "Dystopien zeigen, was passiert, wenn Grundrechte und Gewaltenteilung fehlen.", "Was fehlt in einer Diktatur?")
mc("Was meinte John Locke mit dem Bild der „tabula rasa“ (unbeschriebene Tafel)?",
   ["Der menschliche Geist ist bei der Geburt noch leer und wird erst durch Erfahrung geprägt.", "Kinder sollen nicht schreiben lernen.",
    "Schulen brauchen keine Tafeln.", "Alle Menschen werden mit fertigem Wissen geboren."], 0,
   "Daraus folgt eine große Bedeutung von Erziehung und Erfahrung für das, was aus einem Menschen wird.", "tabula = Tafel, rasa = abgeschabt")
free("Ist der Mensch von Natur aus eher gut oder eher egoistisch? Nimm Stellung und beziehe dich auf Hobbes oder Rousseau.",
     "Ich glaube, der Mensch hat beide Seiten. Wie Hobbes sehe ich, dass Menschen in Notlagen oft zuerst an sich denken. Aber wie Rousseau "
     "glaube ich, dass Umgebung und Erziehung viel bewirken, z. B. helfen Kinder einander oft ganz von selbst.",
     ["Eine Position ist erkennbar.", "Hobbes oder Rousseau wird richtig einbezogen.", "Die Position ist mit einem Beispiel begründet."])
free("Beschreibe deine eigene Idee einer idealen Gesellschaft in drei bis fünf Sätzen. Welches Menschenbild steckt dahinter?",
     "In meiner idealen Gesellschaft hat jeder Zugang zu guter Bildung und Gesundheit, Entscheidungen werden gemeinsam getroffen und es gibt "
     "unabhängige Gerichte. Dahinter steckt das Bild eines Menschen, der vernünftig und hilfsbereit sein kann, aber Kontrolle der Macht braucht.",
     ["Eine Gesellschaft ist beschrieben.", "Ein Menschenbild wird benannt.", "Der Zusammenhang zwischen beiden wird erklärt."], meinung=False)

# ------------------------------------------------------------------ Hinduismus und Buddhismus (9/10)
topic("hinduismus_buddhismus")
mc("In welchem Land leben die meisten Hindus?", ["Indien", "China", "Japan", "Indonesien"], 0,
   "Mit über einer Milliarde Anhängern ist der Hinduismus die drittgrößte Religion der Welt. Die meisten Hindus leben in Indien und Nepal.",
   "Der Name Hinduismus hängt mit dem Fluss Indus zusammen.")
tf("Der Hinduismus hat einen einzelnen Religionsstifter, so wie das Christentum auf Jesus zurückgeht.", False,
   "Falsch. Der Hinduismus ist über Jahrtausende aus vielen Traditionen gewachsen und hat keinen Gründer. Viele Hindus nennen ihre Religion „Sanatana Dharma“, die ewige Ordnung.",
   "Er ist über sehr lange Zeit gewachsen.")
mc("Wie heißen die ältesten heiligen Schriften des Hinduismus?", ["Veden", "Sutren", "Evangelien", "Analekten"], 0,
   "Die Veden sind in Sanskrit verfasst und über 3000 Jahre alt. Sie wurden lange mündlich überliefert.", "Das Wort bedeutet „Wissen“.")
mc("Welche Schrift, ein Teil des großen Epos Mahabharata, ist eines der bekanntesten Werke des Hinduismus?", ["Bhagavad Gita", "Tora",
   "Daodejing", "Koran"], 0,
   "In der Bhagavad Gita („Gesang des Erhabenen“) spricht der Gott Krishna mit dem Krieger Arjuna über Pflicht, Handeln und Erlösung.",
   "Sie bedeutet „Gesang des Erhabenen“.")
match("Ordne die drei Hauptgötter der hinduistischen Trimurti ihrer Aufgabe zu.",
      [["Brahma", "der Schöpfer"], ["Vishnu", "der Erhalter"], ["Shiva", "der Zerstörer und Erneuerer"]],
      "Viele Hindus verstehen die Götter als Erscheinungsformen des einen göttlichen Urgrunds, des Brahman.", "Schöpfung, Erhaltung, Zerstörung")
mc("Welcher Gott mit Elefantenkopf gilt im Hinduismus als Beseitiger von Hindernissen?", ["Ganesha", "Krishna", "Rama", "Indra"], 0,
   "Ganesha ist einer der beliebtesten Götter. Vor einem Neuanfang, z. B. einer Prüfung oder Reise, wird er oft angerufen.", "Er ist der Sohn Shivas.")
match("Ordne die Grundbegriffe des Hinduismus ihrer Bedeutung zu.",
      [["Brahman", "die göttliche Weltseele, der Urgrund von allem"], ["Atman", "die unsterbliche Einzelseele"],
       ["Samsara", "der Kreislauf von Geburt, Tod und Wiedergeburt"], ["Moksha", "die Befreiung aus dem Kreislauf der Wiedergeburten"]],
      "In den Upanishaden heißt es, dass Atman und Brahman letztlich eins sind.", "Atman ist das Innerste des einzelnen Menschen.")
mc("Was bedeutet „Dharma“ im Hinduismus?", ["die rechte Ordnung und die Pflichten, die jemand in seiner Lebenslage erfüllen soll",
   "eine Tempelglocke", "ein Fest im Frühling", "eine Yogaübung"], 0,
   "Das Dharma hängt z. B. von Lebensalter, Familie und Stellung ab. Wer sein Dharma erfüllt, sammelt gutes Karma.", "Es hat mit Pflicht und Ordnung zu tun.")
mc("Was ist nach hinduistischer Vorstellung das höchste Ziel des Lebens?", ["Moksha, die Befreiung aus dem Kreislauf der Wiedergeburten",
   "möglichst viele Wiedergeburten", "Reichtum", "Ruhm"], 0,
   "Wege dorthin sind z. B. selbstloses Handeln, Erkenntnis und hingebungsvolle Liebe zu Gott (Bhakti).", "Es geht um Befreiung.")
tf("Nach hinduistischer Vorstellung entscheidet das Karma, also die Wirkung der Taten, mit über die Art der nächsten Wiedergeburt.", True,
   "Richtig. Gute Taten führen zu einer besseren Wiedergeburt, schlechte zu einer schlechteren. So erklärt das Karma auch Unterschiede zwischen Menschen.")
short("Wie heißt das Gebot der Gewaltlosigkeit gegenüber allen Lebewesen, das im Hinduismus und Buddhismus wichtig ist?", ["Ahimsa", "Ahinsa"],
      "Aus Ahimsa folgt für viele Hindus und Buddhisten, vegetarisch zu leben. Mahatma Gandhi machte das Prinzip zur Grundlage seines politischen Kampfes.",
      "Es beginnt mit „A“ wie „nicht“, himsa heißt Verletzen.")
mc("Wie kämpfte Mahatma Gandhi gegen die britische Kolonialherrschaft in Indien?", ["mit gewaltlosem Widerstand, z. B. Boykott und dem Salzmarsch 1930",
   "mit einer Armee", "mit Bombenanschlägen", "durch Flucht ins Ausland"], 0,
   "Gandhi nannte seine Methode Satyagraha, „Festhalten an der Wahrheit“. Indien wurde 1947 unabhängig. Martin Luther King ließ sich von ihm inspirieren.",
   "Denke an Ahimsa.")
match("Ordne die vier traditionellen Stände (Varnas) des Hinduismus ihrer Aufgabe zu.",
      [["Brahmanen", "Priester und Gelehrte"], ["Kshatriyas", "Krieger und Herrscher"], ["Vaishyas", "Händler und Bauern"],
       ["Shudras", "Diener und Arbeiter"]],
      "Daneben entstanden Tausende Kasten (Jatis). Menschen außerhalb des Systems, die Dalits, wurden als „Unberührbare“ ausgegrenzt.",
      "Priester stehen traditionell an der Spitze.")
tf("Die Benachteiligung von Menschen wegen ihrer Kaste ist in Indien seit der Verfassung von 1950 verboten.", True,
   "Richtig. Trotzdem spielt die Kaste im Alltag, z. B. bei Heirat und Beruf, vielerorts noch eine Rolle. Hier zeigt sich ein Spannungsfeld zwischen Tradition und Menschenrechten.",
   "Indien ist ein demokratischer Staat mit Grundrechten.")
mc("Warum ist die Kuh vielen Hindus heilig?", ["Sie gilt als Sinnbild des Lebens und der Mütterlichkeit, weil sie Milch gibt und versorgt.",
   "Weil sie besonders schnell ist.", "Weil sie Gold findet.", "Weil sie fliegen kann."], 0,
   "Deshalb essen die meisten Hindus kein Rindfleisch. Die Verehrung der Kuh steht auch für die Achtung vor allem Leben.", "Denke an Milch.")
match("Ordne jedes hinduistische Fest seiner Beschreibung zu.",
      [["Diwali", "Lichterfest mit vielen Öllampen, Sieg des Lichts über die Dunkelheit"], ["Holi", "Frühlingsfest, bei dem man sich mit Farbpulver bewirft"]],
      "Beide Feste werden auch in Deutschland zunehmend gefeiert, Holi oft als Farbfest.", "Licht oder Farbe?")
mc("Welche Stadt am Ganges gilt als besonders heilig, viele Hindus möchten dort sterben oder ihre Asche dem Fluss übergeben?", ["Varanasi (Benares)",
   "Mumbai", "Neu-Delhi", "Kalkutta"], 0, "Ein Bad im Ganges soll nach hinduistischem Glauben reinigen. Varanasi zählt zu den ältesten Städten der Welt.",
   "Ein anderer Name der Stadt ist Benares.")
order("Ordne die vier traditionellen Lebensstufen (Ashramas) eines Hindus.", ["Schüler", "Haushälter mit Familie und Beruf", "Waldeinsiedler",
      "besitzloser Wanderasket"], "Das Ideal ist, im Alter sich immer mehr von weltlichen Dingen zu lösen. Heute leben nur wenige alle Stufen vollständig.",
      "Es beginnt mit dem Lernen.")
mc("Wie heißt der Gründer des Buddhismus mit Geburtsnamen?", ["Siddhartha Gautama", "Laozi", "Kong Fuzi", "Krishna"], 0,
   "Er lebte im 5. Jahrhundert v. Chr. im Norden Indiens bzw. im heutigen Nepal. Er war nach der Überlieferung ein Prinz.", "Er war ein Prinz aus dem Geschlecht der Shakya.")
short("Was bedeutet der Titel „Buddha“ auf Deutsch?", ["der Erwachte", "Erwachter", "der Erleuchtete", "Erleuchteter"],
      "Buddha ist kein Name, sondern ein Ehrentitel für jemanden, der die Wahrheit erkannt hat.", "Das Gegenteil von schlafend.")
order("Ordne die Stationen im Leben des Buddha nach der Überlieferung.",
      ["Leben als Prinz im Palast", "Begegnung mit einem Alten, einem Kranken, einem Toten und einem Asketen", "Leben als strenger Asket",
       "Erleuchtung unter einem Feigenbaum", "erste Lehrrede in Sarnath", "jahrzehntelanges Lehren und Tod mit etwa 80 Jahren"],
      "Die Begegnungen zeigten ihm, dass Alter, Krankheit und Tod zum Leben gehören. Er suchte einen Weg, das Leiden zu überwinden.",
      "Zuerst lebte er im Luxus.")
mc("Was versteht man im Buddhismus unter dem „Mittleren Weg“?", ["einen Weg zwischen Genusssucht und übertriebener Selbstquälerei",
   "den Weg in die Mitte der Stadt", "eine Pilgerstraße", "eine Mischung aus allen Religionen"], 0,
   "Siddhartha hatte beides erlebt: das Luxusleben im Palast und die harte Askese. Keines führte zur Erleuchtung.", "Weder Luxus noch Hungern.")
order("Ordne die Vier Edlen Wahrheiten des Buddhismus.",
      ["Das Leben ist Leiden.", "Das Leiden hat eine Ursache: Gier und Anhaften.", "Das Leiden kann aufgehoben werden.",
       "Der Weg dazu ist der Edle Achtfache Pfad."],
      "Die Wahrheiten sind aufgebaut wie eine ärztliche Behandlung: Krankheit, Ursache, Heilbarkeit, Therapie.", "Wie beim Arzt: Befund, Ursache, Heilung, Behandlung.")
tf("Mit „Leiden“ (dukkha) ist im Buddhismus nicht nur Schmerz gemeint, sondern auch die Unzufriedenheit, dass nichts Schönes dauerhaft bleibt.", True,
   "Richtig. Weil alles vergänglich ist, führt Festhalten am Angenehmen immer wieder zu Enttäuschung.")
multi("Welche Glieder gehören zum Edlen Achtfachen Pfad?", ["rechte Rede", "rechtes Handeln", "rechte Achtsamkeit", "rechter Lebenserwerb",
      "rechter Reichtum", "rechter Ruhm"], [0, 1, 2, 3],
      "Weitere Glieder sind rechte Ansicht, rechte Absicht, rechte Anstrengung und rechte Sammlung. Reichtum und Ruhm sind kein Ziel des Pfades.",
      "Zwei Antworten passen nicht zur Lehre vom Loslassen.")
match("Ordne die drei Bereiche des Achtfachen Pfades zu.",
      [["Weisheit", "rechte Ansicht und rechte Absicht"], ["Sittlichkeit", "rechte Rede, rechtes Handeln, rechter Lebenserwerb"],
       ["Vertiefung (Meditation)", "rechte Anstrengung, rechte Achtsamkeit, rechte Sammlung"]],
      "Ethisches Handeln (Sittlichkeit) ist also ein fester Teil des Weges zur Erleuchtung.", "Rede und Handeln gehören zur Ethik.")
mc("Was bedeutet „Nirwana“?", ["das Verlöschen von Gier, Hass und Verblendung und damit das Ende des Leidens und der Wiedergeburten",
   "ein Paradies mit Gärten", "eine Hölle", "ein Name für den Buddha"], 0,
   "Wörtlich heißt Nirwana „Verlöschen“, wie eine Flamme, der der Brennstoff ausgeht.", "Wörtlich: Verlöschen.")
match("Ordne die drei Geistesgifte des Buddhismus den Tieren zu, mit denen sie im Lebensrad dargestellt werden.",
      [["Gier", "Hahn"], ["Hass", "Schlange"], ["Verblendung", "Schwein"]],
      "Die drei Tiere jagen sich im Zentrum des Lebensrades im Kreis. Sie halten den Kreislauf der Wiedergeburten in Gang.", "Das Schwein steht für Unwissenheit.")
multi("Welche Regeln gehören zu den fünf Sittenregeln (Silas), die buddhistische Laien einhalten sollen?",
      ["kein Lebewesen töten oder verletzen", "nichts nehmen, was nicht gegeben wurde", "nicht lügen", "keine berauschenden Mittel nehmen",
       "täglich zehn Stunden meditieren", "nur Reis essen"], [0, 1, 2, 3],
      "Die fünfte Regel ist, kein sexuelles Fehlverhalten zu begehen. Die Regeln ähneln Geboten anderer Religionen.", "Vergleiche mit den Zehn Geboten.")
match("Ordne die „Drei Juwelen“ (Zuflucht) des Buddhismus ihrer Bedeutung zu.",
      [["Buddha", "der Lehrer, der den Weg gezeigt hat"], ["Dharma", "die Lehre"], ["Sangha", "die Gemeinschaft der Mönche, Nonnen und Gläubigen"]],
      "Wer Buddhist wird, nimmt „Zuflucht“ zu diesen drei Juwelen.", "Lehrer, Lehre, Gemeinschaft")
mc("Was ist mit „Anatta“ (Nicht-Selbst) im Buddhismus gemeint?", ["Es gibt kein festes, unveränderliches Ich; der Mensch ist ein ständiger Fluss von Vorgängen.",
   "Man soll sich selbst nicht mögen.", "Man soll keine Selfies machen.", "Jeder Mensch hat eine unsterbliche Seele, die wiedergeboren wird."], 0,
   "Darin unterscheidet sich der Buddhismus vom Hinduismus, der von einer unsterblichen Seele (Atman) ausgeht.", "Vergleiche mit dem Atman im Hinduismus.")
match("Ordne die Richtungen des Buddhismus ihrem Hauptverbreitungsgebiet zu.",
      [["Theravada", "Sri Lanka, Thailand, Myanmar"], ["Mahayana (mit Zen)", "China, Japan, Korea, Vietnam"],
       ["Vajrayana (tibetischer Buddhismus)", "Tibet, Mongolei, Bhutan"]],
      "Theravada heißt „Lehre der Älteren“, Mahayana „Großes Fahrzeug“.", "Der Dalai Lama gehört zum tibetischen Buddhismus.")
mc("Wer ist das geistliche Oberhaupt des tibetischen Buddhismus, das 1989 den Friedensnobelpreis erhielt?", ["der Dalai Lama", "der Papst",
   "der Kaiser von Japan", "der indische Präsident"], 0,
   "Der 14. Dalai Lama lebt seit 1959 im Exil in Indien. Er setzt sich für Gewaltlosigkeit und Mitgefühl ein.", "Er lebt im Exil in Indien.")
mc("Was ist im Mahayana-Buddhismus ein Bodhisattva?", ["ein erleuchtetes Wesen, das aus Mitgefühl auf das Nirwana verzichtet, um anderen zu helfen",
   "ein Tempelwächter", "ein böser Geist", "ein heiliges Tier"], 0,
   "Mitgefühl (karuna) ist im Mahayana ein zentraler Wert. Das Ideal ist, nicht nur sich selbst, sondern alle Wesen zu befreien.", "Es geht um Mitgefühl.")
match("Ordne die buddhistischen Grundhaltungen ihrer Bedeutung zu.",
      [["Metta", "liebende Güte gegenüber allen Wesen"], ["Karuna", "Mitgefühl mit dem Leiden anderer"], ["Achtsamkeit", "bewusstes Wahrnehmen des Augenblicks ohne Bewertung"]],
      "Achtsamkeitsübungen aus dem Buddhismus werden heute auch in Schulen und Medizin genutzt, oft ohne religiösen Hintergrund.", "Güte, Mitleid, Wahrnehmen")
mc("Welches Symbol steht für die Lehre des Buddha?", ["ein Rad mit acht Speichen", "ein Kreuz", "ein Halbmond", "ein Davidstern"], 0,
   "Die acht Speichen stehen für den Achtfachen Pfad. Mit der ersten Lehrrede setzte der Buddha nach der Überlieferung das „Rad der Lehre“ in Bewegung.",
   "Die Zahl der Speichen passt zum Pfad.")
tf("Im Buddhismus spielt ein Schöpfergott, der die Welt erschaffen hat und regiert, keine zentrale Rolle.", True,
   "Richtig. Der Buddha verstand sich als Lehrer, nicht als Gott. Deshalb wird der Buddhismus manchmal auch als Philosophie oder Lebensweg bezeichnet.")
match("Ordne die Aussage der richtigen Religion zu.",
      [["Es gibt eine unsterbliche Einzelseele (Atman).", "Hinduismus"], ["Es gibt kein festes, bleibendes Selbst (Anatta).", "Buddhismus"]],
      "Beide Religionen teilen die Lehre von Karma und Wiedergeburt, unterscheiden sich aber im Verständnis des Selbst.", "Anatta = Nicht-Selbst")
multi("Welche Vorstellungen teilen Hinduismus und Buddhismus?", ["Karma", "Kreislauf der Wiedergeburten (Samsara)", "Ziel der Befreiung aus dem Kreislauf",
      "Gewaltlosigkeit (Ahimsa)", "das Kastensystem als religiöse Pflicht", "Glaube an die Auferstehung am Jüngsten Tag"], [0, 1, 2, 3],
      "Der Buddha lehnte das Kastensystem ab: Nicht die Geburt, sondern das Handeln mache einen Menschen edel.", "Der Buddha kritisierte die Kasten.")
mc("Was sagte der Buddha nach der Überlieferung über die Kasten?", ["Nicht durch Geburt, sondern durch sein Handeln wird man ein edler Mensch.",
   "Die Kasten sind von Gott gewollt.", "Nur Brahmanen können erleuchtet werden.", "Kasten sind wichtiger als Taten."], 0,
   "Deshalb konnten Menschen aller Herkunft in den buddhistischen Orden eintreten.", "Taten zählen, nicht Herkunft.")
mc("Wie heißt die buddhistische Meditationspraxis, die in Japan besonders verbreitet ist und das Sitzen in Stille betont?", ["Zen", "Yoga",
   "Puja", "Diwali"], 0, "Zen ist eine Schule des Mahayana. Typisch sind Sitzmeditation (Zazen) und rätselhafte Fragen (Koans).", "Ein Wort mit drei Buchstaben.")
mc("Was ist Yoga ursprünglich im Hinduismus?", ["ein Weg der geistigen Übung, um Körper und Geist zu sammeln und Befreiung zu erlangen",
   "eine moderne Sportart aus den USA", "ein Fest", "ein Getränk"], 0,
   "Im Westen wird Yoga meist als Fitness betrieben. Ursprünglich ist es ein spiritueller Übungsweg mit Atem, Haltung und Meditation.", "Yoga heißt „Anschirrung, Verbindung“.")
mc("Welche heilige Silbe, zugleich ein Schriftzeichen, ist im Hinduismus und Buddhismus wichtig und wird beim Meditieren gesprochen?", ["Om", "Amen", "Halleluja",
   "Schalom"], 0, "Om gilt als Urklang der Welt. Das Zeichen sieht man oft in Tempeln.", "Zwei Buchstaben.")
tf("Fremde religiöse Bräuche verdienen Respekt, sofern sie mit den Menschenrechten vereinbar sind, z. B. ist eine Benachteiligung wegen der Kaste nicht zu rechtfertigen.", True,
   "Richtig. Der Lehrplan betont: Respekt vor anderen Denkweisen findet seine Grenze dort, wo Menschenrechte verletzt werden. Das gilt für alle Kulturen, auch die eigene.")
mc("Mia sagt: „Im Buddhismus geht es nur ums Meditieren.“ Was ist die beste Antwort?",
   ["Meditation ist wichtig, aber genauso gehören ethisches Handeln, Mitgefühl und die Einsicht in die Vergänglichkeit dazu.",
    "Ja, sonst gibt es nichts.", "Nein, Buddhisten meditieren nie.", "Im Buddhismus geht es nur ums Fasten."], 0,
   "Der Achtfache Pfad verbindet Weisheit, Sittlichkeit und Meditation.", "Denke an die drei Bereiche des Pfades.")
cloze("Die drei großen Bereiche des buddhistischen Pfades sind Weisheit, ___ und Meditation. Das Ziel ist das ___.",
      [["Sittlichkeit", "Ethik", "Moral"], ["Nirwana", "Nirvana"]], "Der Pfad ist kein Stufenplan, die Bereiche ergänzen sich gegenseitig.",
      "Rechte Rede und rechtes Handeln gehören zur …")
mc("In welchem Ort erlangte Siddhartha nach der Überlieferung unter einem Feigenbaum die Erleuchtung?", ["Bodhgaya", "Mekka", "Jerusalem",
   "Peking"], 0, "Bodhgaya liegt im Norden Indiens. Ein Ableger des „Bodhi-Baums“ (Baum der Erleuchtung) wird dort bis heute verehrt.",
   "Der Ortsname enthält das Wort „Bodhi“ (Erwachen).")
tf("Der Buddhismus ist in China entstanden und hat sich von dort nach Indien ausgebreitet.", False,
   "Falsch. Er entstand im Norden Indiens und breitete sich von dort über Sri Lanka, Südostasien, China, Korea, Japan und Tibet aus. In Indien selbst ist er heute eine kleine Minderheit.",
   "Wo lebte Siddhartha?")
free("Welcher Gedanke aus dem Hinduismus oder Buddhismus könnte auch für dein Leben bedeutsam sein? Erkläre und begründe.",
     "Mich spricht die buddhistische Achtsamkeit an. Ich bin oft mit den Gedanken schon beim nächsten Termin. Wenn ich bewusst wahrnehme, was "
     "gerade passiert, z. B. beim Essen oder im Gespräch, bin ich ruhiger und höre besser zu.",
     ["Ein Gedanke ist richtig wiedergegeben.", "Ein Bezug zum eigenen Leben wird hergestellt.", "Die Wahl ist begründet."])
free("Vergleiche die Lehre von der Wiedergeburt mit einer Vorstellung vom Leben nach dem Tod aus einer anderen Religion. Nenne eine Gemeinsamkeit und einen Unterschied.",
     "Im Hinduismus wird die Seele wiedergeboren, im Christentum glaubt man an die Auferstehung. Gemeinsam ist, dass das Handeln im Leben "
     "Folgen über den Tod hinaus hat. Unterschiedlich ist, dass es im Hinduismus viele Leben gibt, im Christentum nur eines.",
     ["Beide Vorstellungen sind richtig beschrieben.", "Eine Gemeinsamkeit ist genannt.", "Ein Unterschied ist genannt."], meinung=False)

# ------------------------------------------------------------------ Chinesisches Denken und Gemeinsamkeiten der Religionen (9/10)
topic("china_denken")
mc("Wann lebte Konfuzius (Kong Fuzi)?", ["etwa 551–479 v. Chr.", "um 1500 n. Chr.", "um 2000 v. Chr.", "im 19. Jahrhundert"], 0,
   "Konfuzius lebte in einer Zeit von Kriegen zwischen chinesischen Teilstaaten. Er suchte eine Ordnung, die Frieden durch gutes Verhalten schafft.",
   "Er lebte etwa zur selben Zeit wie der Buddha.")
short("Wie heißt der latinisierte Name des chinesischen Philosophen Kong Fuzi (Meister Kong)?", ["Konfuzius", "Confucius", "Konfutse"],
      "Den Namen Konfuzius prägten europäische Missionare im 17. Jahrhundert.", "Er beginnt mit „Kon…“.")
mc("Wie heißt die Sammlung von Aussprüchen des Konfuzius, die seine Schüler aufgeschrieben haben?", ["die Gespräche (Lunyu, Analekten)",
   "das Daodejing", "die Veden", "die Bhagavad Gita"], 0,
   "Die „Gespräche“ bestehen aus kurzen Dialogen und Sprüchen. Sie waren über 2000 Jahre lang Grundlage der Bildung in China.", "Seine Schüler schrieben auf, was er sagte.")
cloze("Konfuzius antwortete auf die Frage nach einer Regel für das ganze Leben: „Was du selbst nicht ___, das tue auch nicht anderen an.“",
      [["wünschst", "willst", "möchtest"]], "Das ist eine Form der Goldenen Regel. Sie ist rund 500 Jahre älter als die Bergpredigt Jesu.",
      "Ein Verb für wollen.")
match("Ordne die konfuzianischen Grundbegriffe ihrer Bedeutung zu.",
      [["Ren", "Menschlichkeit, Güte gegenüber anderen"], ["Li", "Sitte, Riten und gutes Benehmen"],
       ["Xiao", "Ehrfurcht und Fürsorge gegenüber den Eltern (kindliche Pietät)"], ["Junzi", "der Edle, ein vorbildlicher Mensch"]],
      "Für Konfuzius zeigt sich Menschlichkeit im richtigen Verhalten in den Beziehungen des Alltags.", "Ren ist die wichtigste Tugend.")
mc("Was ist nach Konfuzius ein „Edler“ (Junzi)?", ["ein Mensch, der sich durch Bildung, Menschlichkeit und vorbildliches Verhalten auszeichnet, unabhängig von seiner Geburt",
   "ein Adliger durch Geburt", "ein reicher Kaufmann", "ein Krieger"], 0,
   "Früher hieß Junzi „Fürstensohn“. Konfuzius deutete den Begriff um: Edel wird man durch sein Verhalten.", "Konfuzius hielt Bildung für entscheidend.")
match("Ordne die Fünf Beziehungen des Konfuzianismus ihrer Pflicht zu.",
      [["Herrscher und Untertan", "Gerechtigkeit und Loyalität"], ["Vater und Sohn", "Fürsorge und Ehrfurcht"],
       ["Ehemann und Ehefrau", "Pflichterfüllung und Rücksicht"], ["älterer und jüngerer Bruder", "Vorbild sein und Achtung zeigen"],
       ["Freund und Freund", "Treue und Vertrauen"]],
      "Bis auf die Freundschaft sind alle Beziehungen ungleich: Der Höhere muss sich vorbildlich verhalten, der Niedere ihm Achtung erweisen.",
      "Nur eine Beziehung ist gleichrangig.")
tf("In vier der Fünf Beziehungen des Konfuzianismus stehen die Beteiligten nicht gleichrangig nebeneinander.", True,
   "Richtig. Nur die Freundschaft ist eine Beziehung unter Gleichen. Die Ordnung soll Harmonie schaffen, wird aber heute auch wegen der Ungleichheit kritisiert.")
mc("Wie soll nach Konfuzius ein guter Herrscher regieren?", ["durch sein moralisches Vorbild, nicht vor allem durch Strafen",
   "nur mit harten Strafen", "gar nicht", "durch Losentscheid"], 0,
   "Konfuzius verglich den tugendhaften Herrscher mit dem Polarstern, um den sich alle anderen Sterne ordnen.", "Er setzte auf Vorbild statt Angst.")
mc("Was meint Konfuzius mit der „Richtigstellung der Namen“?",
   ["Jeder soll der Rolle gerecht werden, die sein Name bezeichnet: ein Vater soll sich wie ein Vater verhalten, ein Herrscher wie ein Herrscher.",
    "Alle Menschen sollen neue Namen bekommen.", "Namen sollen richtig geschrieben werden.", "Kinder dürfen ihren Namen selbst wählen."], 0,
   "Wenn Wort und Wirklichkeit auseinanderfallen, gerät nach Konfuzius die Ordnung durcheinander.", "Es geht um Rollen und Pflichten.")
tf("Bis 1905 mussten Beamte in China Prüfungen ablegen, die vor allem auf den Schriften des Konfuzianismus beruhten.", True,
   "Richtig. Das Prüfungssystem bestand über 1000 Jahre. Es sollte Ämter nach Bildung und nicht nur nach Herkunft vergeben.")
match("Ordne den Nachfolgern des Konfuzius ihr Menschenbild zu.",
      [["Mengzi (Menzius)", "Der Mensch ist von Natur aus gut, wie Wasser natürlich abwärts fließt."],
       ["Xunzi", "Der Mensch ist von Natur aus selbstsüchtig und muss durch Erziehung und Riten geformt werden."]],
      "Der Streit erinnert an Rousseau und Hobbes in Europa, fand aber fast 2000 Jahre früher statt.", "Menzius war der Optimist.")
mc("Welcher Begriff steht im Konfuzianismus für den Respekt vor Eltern und Vorfahren, der sich z. B. in der Ahnenverehrung zeigt?",
   ["kindliche Pietät (Xiao)", "Nirwana", "Wu wei", "Karma"], 0,
   "Viele chinesische Familien haben bis heute einen Ahnenaltar. Am Qingming-Fest pflegen sie die Gräber der Vorfahren.", "Eltern und Ahnen ehren.")
mc("Wer gilt als Begründer des Daoismus?", ["Laozi (Lao-tse)", "Konfuzius", "Buddha", "Mengzi"], 0,
   "Über Laozis Leben ist wenig sicher bekannt. Nach der Legende schrieb er das Daodejing, als er China auf einem Wasserbüffel verließ.", "Sein Name heißt „alter Meister“.")
short("Wie heißt das Grundwerk des Daoismus, das Laozi zugeschrieben wird?", ["Daodejing", "Tao te king", "Tao-te-king",
      "Dao De Jing", "Taoteking"],
      "Der Titel bedeutet etwa „Das Buch vom Weg und seiner Wirkkraft“. Es besteht aus 81 kurzen Abschnitten.", "Dao, De und Jing = Buch.")
mc("Was bedeutet „Dao“ (Tao)?", ["der Weg, das unbenennbare Grundprinzip, nach dem alles geschieht", "ein Kampfsport",
   "der Name eines Kaisers", "eine Tempelglocke"], 0,
   "Das Daodejing beginnt sinngemäß: Das Dao, das man aussprechen kann, ist nicht das ewige Dao. Es lässt sich nicht ganz in Worte fassen.",
   "Wörtlich: Weg.")
mc("Was bedeutet „Wu wei“ im Daoismus?", ["Handeln ohne Zwang und Eigensinn, im Einklang mit dem natürlichen Lauf der Dinge",
   "gar nichts tun und faul sein", "möglichst viel kämpfen", "ständig Regeln aufstellen"], 0,
   "Wu wei wird oft mit „Nicht-Handeln“ übersetzt. Gemeint ist kein Faulsein, sondern ein Handeln, das nicht gegen die Natur der Dinge arbeitet.",
   "Ein Bild dafür ist ein Fluss, der um Steine herumfließt.")
mc("Welches Bild verwendet das Daodejing oft für das richtige Verhalten?", ["Wasser: weich und nachgiebig, und doch überwindet es Hartes",
   "Feuer: zerstörerisch", "einen Berg: unbeweglich", "ein Schwert: scharf"], 0,
   "Wasser ist bescheiden, fließt nach unten und höhlt mit der Zeit selbst Stein aus. So kann Sanftheit stärker sein als Gewalt.", "Steter Tropfen höhlt den Stein.")
cloze("Ein bekannter Spruch aus dem Daodejing lautet: „Eine Reise von tausend Meilen beginnt mit dem ersten ___.“", [["Schritt"]],
      "Große Vorhaben setzen sich aus vielen kleinen Schritten zusammen.", "Man macht ihn mit den Füßen.")
match("Ordne die Eigenschaften Yin und Yang zu.",
      [["Yin", "dunkel, kühl, ruhend, empfangend"], ["Yang", "hell, warm, bewegt, aktiv"]],
      "Yin und Yang sind keine Gegner, sondern ergänzen sich. Im Symbol enthält jede Hälfte einen Punkt der anderen Farbe.", "Yang steht für die Sonnenseite.")
tf("Nach chinesischem Denken sind Yin und Yang Gegensätze, die einander bekämpfen, bis einer siegt.", False,
   "Falsch. Sie bedingen und ergänzen sich, wie Tag und Nacht. Harmonie entsteht durch ihr Gleichgewicht.", "Denke an Tag und Nacht.")
mc("Wovon handelt der berühmte „Schmetterlingstraum“ des Daoisten Zhuangzi?",
   ["Er träumt, ein Schmetterling zu sein, und fragt sich danach, ob er nun ein Mensch ist, der träumte, oder ein Schmetterling, der jetzt träumt, ein Mensch zu sein.",
    "Er fängt einen Schmetterling.", "Er verwandelt sich für immer in einen Schmetterling.", "Er malt Schmetterlinge."], 0,
   "Die Geschichte fragt nach der Grenze zwischen Traum und Wirklichkeit und stellt sichere Gewissheiten infrage.", "Es geht um Traum und Wirklichkeit.")
match("Ordne die Haltungen den beiden chinesischen Lehren zu.",
      [["Ordnung durch Riten, Bildung und klare Rollen in Familie und Staat", "Konfuzianismus"],
       ["Einfachheit, Natürlichkeit und Rückzug aus Ehrgeiz und Zwang", "Daoismus"]],
      "Man sagt: Der Konfuzianismus regelt das öffentliche Leben, der Daoismus gibt Raum für das Private und die Natur. Viele Chinesen verbanden beides.",
      "Wer setzte auf Riten?")
multi("Welche Lehren werden als die „drei Lehren“ Chinas bezeichnet?", ["Konfuzianismus", "Daoismus", "Buddhismus", "Hinduismus", "Islam"],
      [0, 1, 2], "Der Buddhismus kam um die Zeitenwende aus Indien nach China. Die drei Lehren beeinflussten sich gegenseitig.", "Eine kam aus Indien dazu.")
mc("Welche Bewegungskunst, die heute weltweit in Parks geübt wird, hat Wurzeln im daoistischen Denken?", ["Taijiquan (Tai-Chi)", "Ballett",
   "Fußball", "Bogenschießen"], 0, "Die langsamen, fließenden Bewegungen sollen Yin und Yang ins Gleichgewicht bringen.", "Man bewegt sich sehr langsam.")
mc("Wie heißt die traditionelle Religion Japans, in der Naturgeister und Ahnen (Kami) verehrt werden?", ["Shinto", "Zen", "Daoismus",
   "Hinduismus"], 0, "Viele Japaner verbinden Shinto und Buddhismus: Geburt und Hochzeit oft shintoistisch, Trauerfeiern oft buddhistisch.",
   "Die Tempeltore heißen Torii.")
tf("In vielen asiatischen Ländern ist es üblich, Elemente verschiedener Religionen im Alltag zu verbinden.", True,
   "Richtig. Anders als in Europa, wo man meist genau einer Religion angehört, mischen viele Menschen in China und Japan Bräuche verschiedener Lehren.")
multi("Welche ethischen Gebote finden sich in ähnlicher Form in fast allen großen Religionen und Weisheitslehren?",
      ["nicht töten", "nicht stehlen", "nicht lügen", "eine Form der Goldenen Regel", "nur Fleisch essen", "nie in fremde Länder reisen"],
      [0, 1, 2, 3], "Diese Übereinstimmungen sind die Grundlage des Projekts „Weltethos“.", "Zwei Antworten sind Unsinn.")
match("Ordne jeder Religion oder Lehre ihre Form der Goldenen Regel zu.",
      [["Konfuzianismus", "„Was du selbst nicht wünschst, das tue auch nicht anderen an.“"],
       ["Judentum", "„Was dir verhasst ist, das tue auch deinem Nächsten nicht.“"],
       ["Christentum", "„Alles, was ihr wollt, dass euch die Leute tun, das tut ihr ihnen auch.“"],
       ["Islam", "„Keiner von euch ist gläubig, solange er nicht seinem Bruder wünscht, was er sich selbst wünscht.“"]],
      "Die jüdische Fassung geht auf Rabbi Hillel zurück, die christliche steht in der Bergpredigt, die islamische in einer Überlieferung des Propheten.",
      "Die christliche Fassung ist positiv formuliert.")
mc("Welcher Theologe stieß 1990 das Projekt „Weltethos“ an, das gemeinsame Werte aller Religionen sucht?", ["Hans Küng", "Martin Luther",
   "Immanuel Kant", "Mahatma Gandhi"], 0,
   "Küng meinte: Kein Weltfriede ohne Religionsfriede, kein Religionsfriede ohne Dialog der Religionen. 1993 verabschiedete das Parlament der Weltreligionen eine „Erklärung zum Weltethos“.",
   "Er war ein Schweizer katholischer Theologe in Tübingen.")
multi("Welche Grundwerte nennt die „Erklärung zum Weltethos“ als gemeinsame Verpflichtungen der Religionen?",
      ["Gewaltlosigkeit und Ehrfurcht vor dem Leben", "Solidarität und eine gerechte Wirtschaftsordnung", "Toleranz und Wahrhaftigkeit",
       "Gleichberechtigung und Partnerschaft von Mann und Frau", "Überlegenheit einer Religion", "Verzicht auf Bildung"], [0, 1, 2, 3],
      "Diese vier Verpflichtungen sind aus den Geboten abgeleitet: nicht töten, nicht stehlen, nicht lügen, Sexualität nicht missbrauchen.",
      "Zwei Antworten widersprechen dem Gedanken des Dialogs.")
tf("Das Projekt Weltethos will alle Religionen zu einer einzigen Einheitsreligion verschmelzen.", False,
   "Falsch. Es sucht einen gemeinsamen ethischen Grundkonsens. Die Religionen sollen ihre Eigenheiten behalten.", "Ethos heißt nicht Religion.")
mc("Woran sollte man nach dem Lehrplan messen, ob fremde Denkweisen und Bräuche Wertschätzung verdienen?",
   ["ob sie mit den Menschenrechten im Einklang stehen", "ob sie aus Europa stammen", "ob sie alt sind", "ob sie modern sind"], 0,
   "Respekt und Toleranz sind wichtig, aber nicht grenzenlos. Die Menschenrechte gelten für alle Menschen in allen Kulturen.",
   "Es gibt einen Maßstab, der für alle Menschen gilt.")
mc("Welche Aussage ist ein Beispiel für Ethnozentrismus?", ["„Unsere Art zu leben ist die einzig richtige, die anderen sind rückständig.“",
   "„Ich möchte mehr über die japanische Teezeremonie lernen.“", "„Jede Kultur hat ihre eigenen Feste.“", "„In China isst man oft mit Stäbchen.“"], 0,
   "Ethnozentrismus bedeutet, andere Kulturen nur mit den Maßstäben der eigenen zu messen und abzuwerten.", "ethnos = Volk")
mc("Was ist der Unterschied zwischen Toleranz und Gleichgültigkeit?",
   ["Toleranz bedeutet, andere Überzeugungen zu respektieren, obwohl man sie nicht teilt; Gleichgültigkeit heißt, dass es einem egal ist.",
    "Es gibt keinen Unterschied.", "Toleranz bedeutet, alles gut zu finden.", "Gleichgültigkeit ist die höchste Form der Toleranz."], 0,
   "Lateinisch „tolerare“ heißt „ertragen, aushalten“. Toleranz setzt voraus, dass einem die Sache nicht egal ist.", "tolerare = ertragen")
match("Ordne jede Religion oder Lehre ihrem Ursprungsland zu.",
      [["Hinduismus", "Indien"], ["Buddhismus", "Indien und Nepal"], ["Konfuzianismus", "China"], ["Shinto", "Japan"]],
      "Indien und China sind die beiden großen Wiegen der asiatischen Religionen.", "Shinto ist japanisch.")
mc("Welche Gemeinsamkeit haben Buddhismus und Daoismus?", ["Beide schätzen das Loslassen von Begierden und eine innere Ruhe.",
   "Beide verehren Allah.", "Beide stammen aus Japan.", "Beide lehnen jede Form von Meditation ab."], 0,
   "In China verbanden sich beide Lehren im Chan-Buddhismus, der in Japan als Zen bekannt wurde.", "Denke an innere Ruhe.")
mc("Welche Gemeinsamkeit verbindet Konfuzius und Aristoteles?", ["Beide sahen Tugend als Ergebnis von Übung und Gewohnheit und betonten das Maß.",
   "Beide lebten in Athen.", "Beide waren Kaiser.", "Beide lehnten Bildung ab."], 0,
   "Auch Konfuzius kennt eine Lehre von „Maß und Mitte“. Ähnliche Gedanken sind also in sehr verschiedenen Kulturen entstanden.", "Denke an die richtige Mitte.")
mc("Was ist interkultureller Dialog?", ["ein Gespräch zwischen Menschen verschiedener Kulturen, um einander zu verstehen und voneinander zu lernen",
   "ein Streit über die beste Kultur", "eine Übersetzungs-App", "eine Fernsehserie"], 0,
   "Voraussetzung sind Offenheit, Zuhören und die Bereitschaft, die eigene Sicht zu hinterfragen.", "inter = zwischen")
order("Ordne die Begründer und Lehrer nach ihrer Lebenszeit.", ["Konfuzius", "Mengzi", "Jesus", "Mohammed"],
      "Konfuzius (6./5. Jh. v. Chr.), Mengzi (4. Jh. v. Chr.), Jesus (1. Jh.), Mohammed (6./7. Jh. n. Chr.).", "Zwei lebten vor Christus.")
mc("Lea sagt: „Konfuzius ist veraltet, weil er die Familie so wichtig nimmt.“ Welche Antwort ist am ausgewogensten?",
   ["Manche Rollenvorstellungen sind heute überholt, aber Werte wie Respekt, Verlässlichkeit und Bildung sind weiter wichtig.",
    "Konfuzius hat in allem recht.", "Familie ist heute unwichtig.", "Philosophen aus China sind für uns bedeutungslos."], 0,
   "Ein faires Urteil unterscheidet zwischen zeitgebundenen und bleibend bedeutsamen Gedanken.", "Unterscheide zwischen damals und heute.")
mc("Welcher der folgenden Sätze passt am besten zum Daoismus?", ["„Wer andere kennt, ist klug; wer sich selbst kennt, ist weise.“",
   "„Ordnung entsteht nur durch strenge Gesetze.“", "„Wer am meisten besitzt, ist am glücklichsten.“", "„Krieg ist der Vater aller Dinge.“"], 0,
   "Der Satz stammt sinngemäß aus dem Daodejing. Selbsterkenntnis ist dort wichtiger als Macht über andere.", "Es geht um Selbsterkenntnis.")
multi("Welche Werte betont der Konfuzianismus besonders?", ["Bildung und Lernen", "Respekt vor Älteren", "Menschlichkeit", "Harmonie in der Gemeinschaft",
      "Rücksichtslosigkeit", "Rebellion gegen die Eltern"], [0, 1, 2, 3], "Konfuzius selbst sagte, er sei kein Erfinder, sondern ein Überlieferer und Lernender.",
      "Zwei Antworten widersprechen der kindlichen Pietät.")
tf("Konfuzius verstand sich selbst als göttlichen Propheten.", False,
   "Falsch. Konfuzius sprach wenig über Götter und Jenseits. Ihm ging es um gutes Zusammenleben im Diesseits.", "Er war ein Lehrer der Ethik.")
cloze("Die beiden wichtigsten einheimischen Lehren Chinas sind der ___ (nach Meister Kong) und der ___ (nach dem „Weg“).",
      [["Konfuzianismus"], ["Daoismus", "Taoismus"]], "Zusammen mit dem Buddhismus bilden sie die drei Lehren Chinas.", "Dao = Weg")
mc("Welches Verhalten entspricht am ehesten dem daoistischen Wu wei?",
   ["Ein Gärtner sorgt für guten Boden und Wasser, statt an den Pflanzen zu ziehen, damit sie schneller wachsen.",
    "Jonas zwingt seinen kleinen Bruder, sofort Fahrrad fahren zu können.", "Mia plant jede Minute ihres Wochenendes durch.",
    "Ben gibt nicht nach, bis er im Streit gewonnen hat."], 0,
   "Wu wei heißt, die Dinge sich nach ihrer eigenen Natur entfalten zu lassen und nur behutsam mitzuwirken.", "Wer arbeitet mit der Natur statt gegen sie?")
tf("Im Yin-Yang-Zeichen enthält die dunkle Hälfte einen hellen Punkt und die helle Hälfte einen dunklen Punkt.", True,
   "Richtig. Das zeigt: In jedem Gegensatz steckt schon ein Teil des anderen. Nichts ist nur hell oder nur dunkel.", "Schau dir das Symbol genau an.")
mc("Was bedeutet „Harmonie“ im konfuzianischen Denken?", ["ein geordnetes Miteinander, in dem jeder seine Rolle verantwortungsvoll erfüllt und Rücksicht nimmt",
   "dass alle dieselbe Meinung haben müssen", "dass es keine Regeln gibt", "dass nur Musik wichtig ist"], 0,
   "Konfuzius sagte sinngemäß: Der Edle strebt nach Harmonie, aber nicht nach Gleichförmigkeit. Unterschiede dürfen bestehen bleiben.",
   "Harmonie ist nicht dasselbe wie Gleichheit.")
free("Konfuzianismus oder Daoismus: Welche Haltung findest du für das Zusammenleben in einer Schulklasse hilfreicher? Begründe.",
     "Ich finde den Konfuzianismus hilfreicher, weil eine Klasse klare Regeln und gegenseitigen Respekt braucht. Vom Daoismus würde ich "
     "aber die Gelassenheit übernehmen, damit nicht jeder kleine Streit eskaliert.",
     ["Eine Position ist erkennbar.", "Mindestens eine Lehre wird richtig einbezogen.", "Die Position ist begründet."])
free("Warum ist es sinnvoll, nach Gemeinsamkeiten zwischen Religionen zu suchen? Nenne eine Chance und eine mögliche Grenze.",
     "Gemeinsamkeiten wie die Goldene Regel zeigen, dass Menschen verschiedener Religionen sich auf gemeinsame Werte einigen können. Das "
     "hilft beim friedlichen Zusammenleben. Eine Grenze ist, dass man Unterschiede nicht übersehen darf, weil sie für die Gläubigen wichtig sind.",
     ["Eine Chance ist genannt.", "Eine Grenze ist genannt.", "Die Antwort ist begründet."], meinung=False)

# ------------------------------------------------------------------ Menschenwürde, Menschenrechte und Ethikbegründung (9/10)
topic("menschenwuerde")
cloze("Kant schreibt: „Im Reiche der Zwecke hat alles entweder einen ___ oder eine ___.“",
      [["Preis"], ["Würde"]],
      "Was einen Preis hat, kann durch etwas Gleichwertiges ersetzt werden. Was über allen Preis erhaben ist und keinen Ersatz zulässt, hat Würde.",
      "Eine Ware kann man kaufen, einen Menschen nicht.")
mc("Worin begründet Kant die Würde des Menschen?", ["in seiner Vernunft und Fähigkeit, sich selbst das moralische Gesetz zu geben (Autonomie)",
   "in seinem Reichtum", "in seiner Schönheit", "in seiner Nützlichkeit für den Staat"], 0,
   "Weil der Mensch ein vernünftiges, sittliches Wesen ist, ist er Zweck an sich selbst und darf nie bloß als Mittel benutzt werden.",
   "Denke an Autonomie.")
match("Ordne jeder Begründung der Menschenwürde ihren Vertreter oder ihre Tradition zu.",
      [["Der Mensch ist Ebenbild Gottes.", "jüdisch-christliche Tradition"], ["Der Mensch ist ein autonomes Vernunftwesen.", "Immanuel Kant"],
       ["Der Mensch kann frei bestimmen, was aus ihm wird.", "Pico della Mirandola"],
       ["Der Mensch hat als Vernunftwesen eine besondere Stellung gegenüber den Tieren.", "Cicero und die Stoa"]],
      "Die Begründungen sind verschieden, kommen aber zum selben Ergebnis: Jeder Mensch hat Würde.", "Die Ebenbild-Idee stammt aus der Bibel.")
match("Ordne die beiden Würdekonzepte ihrer Beschreibung zu.",
      [["Mitgifttheorie", "Würde ist jedem Menschen angeboren und kann nicht verloren gehen."],
       ["Leistungstheorie", "Würde entsteht dadurch, dass ein Mensch sich selbst als Person darstellt und entfaltet."]],
      "Das Grundgesetz folgt der Mitgifttheorie: Auch ein Neugeborenes, ein schwer kranker Mensch oder ein Straftäter hat volle Würde.",
      "Eine Mitgift bekommt man, ohne etwas dafür zu tun.")
tf("Ein Mensch, der ein schweres Verbrechen begangen hat, verliert nach dem Grundgesetz seine Menschenwürde.", False,
   "Falsch. Die Würde ist unverlierbar. Deshalb ist z. B. Folter auch bei Verbrechern verboten, und auch lebenslang Inhaftierte müssen eine Chance auf Freiheit behalten.",
   "Die Würde ist unantastbar.")
mc("Was besagt die sogenannte Objektformel zur Auslegung der Menschenwürde?",
   ["Die Würde ist verletzt, wenn ein Mensch zum bloßen Objekt, zum vertretbaren Mittel herabgewürdigt wird.",
    "Menschen dürfen Gegenstände besitzen.", "Objekte haben auch Würde.", "Nur Objekte können verletzt werden."], 0,
   "Die Formel geht auf den Juristen Günter Dürig zurück und knüpft an Kants Selbstzweckformel an. Das Bundesverfassungsgericht verwendet sie oft.",
   "Vergleiche mit Kants Verbot, Menschen bloß als Mittel zu gebrauchen.")
mc("Warum erklärte das Bundesverfassungsgericht 2006 eine Regel für verfassungswidrig, nach der entführte Passagierflugzeuge abgeschossen werden durften?",
   ["Weil die unschuldigen Passagiere dabei als bloßes Mittel zur Rettung anderer behandelt würden, was ihre Würde verletzt.",
    "Weil Flugzeuge zu teuer sind.", "Weil die Bundeswehr keine Flugzeuge hat.", "Weil Entführungen nie vorkommen."], 0,
   "Leben darf nach dem Gericht nicht gegen Leben aufgerechnet werden, wenn Unbeteiligte gezielt getötet werden. Das zeigt den Unterschied zu einer reinen Nutzenrechnung.",
   "Denke an die Objektformel.")
tf("Folter ist nach dem Grundgesetz und internationalen Abkommen ausnahmslos verboten, auch wenn damit Leben gerettet werden könnte.", True,
   "Richtig. Das Folterverbot ist absolut. Es schützt die Würde des Gefolterten und verhindert, dass der Staat selbst zum Täter wird.")
match("Ordne die Merkmale der Menschenrechte ihrer Bedeutung zu.",
      [["universell", "Sie gelten für alle Menschen überall."], ["unveräußerlich", "Man kann sie weder verkaufen noch abgeben."],
       ["unteilbar", "Sie gehören zusammen, man darf nicht nur einige davon gewähren."], ["egalitär", "Sie stehen allen Menschen gleichermaßen zu."]],
      "Wer z. B. nur Meinungsfreiheit gewährt, aber Bildung verweigert, verletzt die Unteilbarkeit.", "egalitär kommt von égal = gleich.")
match("Ordne die drei „Generationen“ der Menschenrechte jeweils einem Beispiel zu.",
      [["1. Generation: bürgerliche und politische Freiheitsrechte", "Meinungsfreiheit, Wahlrecht, Schutz vor Folter"],
       ["2. Generation: wirtschaftliche, soziale und kulturelle Rechte", "Recht auf Bildung, Arbeit und soziale Sicherheit"],
       ["3. Generation: kollektive Rechte", "Recht auf Frieden, Entwicklung und eine gesunde Umwelt"]],
      "Die Generationen zeigen die geschichtliche Entwicklung. Alle Menschenrechte sind gleich wichtig.", "Freiheit, Gleichheit, Solidarität")
mc("Welche zwei UN-Verträge von 1966 machten die Menschenrechte für die Staaten, die sie unterzeichnen, rechtlich verbindlich?",
   ["der Zivilpakt und der Sozialpakt", "der Versailler Vertrag und der Warschauer Pakt", "die Magna Carta und die Bill of Rights",
    "das Grundgesetz und die Weimarer Verfassung"], 0,
   "Die Allgemeine Erklärung von 1948 ist eine Erklärung. Die beiden Pakte sind völkerrechtliche Verträge mit Berichtspflichten.",
   "Ein Pakt für bürgerliche, einer für soziale Rechte.")
mc("Wo sitzt der Europäische Gerichtshof für Menschenrechte, an den sich Bürgerinnen und Bürger wenden können?", ["in Straßburg", "in Brüssel",
   "in Genf", "in Den Haag"], 0,
   "Er wacht über die Europäische Menschenrechtskonvention von 1950. Er gehört zum Europarat, nicht zur Europäischen Union.", "Eine Stadt im Elsass.")
cloze("Artikel 29 der Allgemeinen Erklärung der Menschenrechte stellt fest: „Jeder hat ___ gegenüber der Gemeinschaft.“", [["Pflichten"]],
      "Aus Rechten folgen auch Pflichten: Wer selbst Rechte beansprucht, muss die Rechte anderer achten.", "Das Gegenstück zu Rechten.")
match("Ordne jedem Menschenrecht eine Pflicht zu, die sich daraus für den Einzelnen ergibt.",
      [["Recht auf Leben und körperliche Unversehrtheit", "niemanden verletzen und in Notfällen helfen"],
       ["Meinungsfreiheit", "andere Meinungen aushalten und niemanden beleidigen"],
       ["Recht auf Privatsphäre", "keine Fotos oder Nachrichten anderer ohne Erlaubnis verbreiten"],
       ["Recht auf Bildung", "Mitschülern das Lernen nicht unmöglich machen"]],
      "Menschenrechte schützen in erster Linie vor dem Staat. Für das Zusammenleben ergeben sich aber auch Pflichten der Einzelnen.",
      "Was muss ich tun oder lassen, damit andere ihr Recht wahrnehmen können?")
multi("Welche Pflichten haben Staaten gegenüber den Menschenrechten?", ["sie achten (nicht selbst verletzen)", "sie schützen (vor Verletzungen durch andere)",
      "sie gewährleisten (Voraussetzungen schaffen, z. B. Schulen)", "sie nur für Staatsbürger gelten lassen", "sie in Krisen ganz abschaffen"],
      [0, 1, 2], "Man spricht von der Pflichtentrias: achten, schützen, gewährleisten.", "Drei Verben: achten, schützen, …")
mc("Was behauptet der Kulturrelativismus?", ["Moralische Werte gelten nur innerhalb einer bestimmten Kultur, es gibt keine allgemeingültigen Maßstäbe.",
   "Alle Kulturen sind gleich.", "Nur die eigene Kultur ist richtig.", "Kultur ist unwichtig."], 0,
   "Daraus würde folgen, dass man Menschenrechtsverletzungen in anderen Ländern nicht kritisieren dürfte. Das lehnen Universalisten ab.",
   "relativ = abhängig von etwas")
mc("Welches Argument spricht dafür, dass Menschenrechte in allen Kulturen gelten sollen?",
   ["Alle Menschen können leiden, haben Bedürfnisse und wollen nicht gedemütigt werden, unabhängig von ihrer Kultur.",
    "Sie wurden in Europa erfunden.", "Sie sind modern.", "Sie stehen im Internet."], 0,
   "Hinzu kommt: Ideen der Menschlichkeit gibt es in vielen Kulturen, etwa die Goldene Regel. Und die Betroffenen selbst berufen sich weltweit auf diese Rechte.",
   "Was haben alle Menschen gemeinsam?")
tf("An der Ausarbeitung der Allgemeinen Erklärung der Menschenrechte waren Vertreter verschiedener Kontinente und Kulturen beteiligt, z. B. aus China, dem Libanon und Chile.", True,
   "Richtig. Das spricht gegen den Vorwurf, die Menschenrechte seien nur eine westliche Idee.")
mc("Wie heißt der Philosoph, der mit Karl-Otto Apel die Diskursethik entwickelte?", ["Jürgen Habermas", "Hans Jonas", "Immanuel Kant",
   "Arthur Schopenhauer"], 0, "Habermas (geboren 1929) ist einer der bekanntesten deutschen Philosophen der Gegenwart.", "Er gehört zur „Frankfurter Schule“.")
mc("Welche Normen sind nach der Diskursethik gültig?", ["nur solche, denen alle Betroffenen in einem fairen, zwanglosen Gespräch zustimmen könnten",
   "alle Normen, die der Staat erlässt", "nur Normen aus heiligen Schriften", "Normen, die der Stärkste festlegt"], 0,
   "Entscheidend ist der „zwanglose Zwang des besseren Arguments“: Nicht Macht, sondern Gründe sollen überzeugen.",
   "Es geht um Zustimmung im Gespräch.")
multi("Welche Bedingungen gehören zu einem idealen Diskurs nach Habermas?", ["Alle Betroffenen dürfen teilnehmen.", "Jeder darf Behauptungen äußern und infrage stellen.",
      "Niemand wird durch Zwang oder Druck am Reden gehindert.", "Alle meinen, was sie sagen (Wahrhaftigkeit).", "Der Lauteste gewinnt.",
      "Nur Experten dürfen sprechen."], [0, 1, 2, 3],
      "Diese Bedingungen erreicht man im Alltag selten vollständig. Sie sind ein Maßstab, an dem man echte Gespräche messen kann.", "Zwei Antworten verletzen die Gleichberechtigung.")
mc("Welche Situation kommt einem Diskurs im Sinne von Habermas am nächsten?",
   ["Die Klasse diskutiert Regeln für die Klassenfahrt, jeder kommt zu Wort, am Ende überzeugt das beste Argument.",
    "Die Lehrerin bestimmt die Regeln allein.", "Der beliebteste Schüler entscheidet.", "Es wird gelost."], 0,
   "Im Diskurs zählt nicht, wer spricht, sondern was die Gründe taugen.", "Wo zählen die Gründe?")
mc("Was ist nach Arthur Schopenhauer das Fundament der Moral?", ["das Mitleid", "der kategorische Imperativ", "der Nutzen", "die Angst vor Strafe"], 0,
   "Schopenhauer (1788–1860) meinte: Moralisch handelt, wer das Leiden des anderen mitfühlt und deshalb hilft. Darin unterscheidet er sich deutlich von Kant.",
   "Er stellt das Gefühl in den Mittelpunkt.")
cloze("Schopenhauers Grundsatz lautet lateinisch „Neminem laede, imo omnes, quantum potes, juva“: Verletze ___, vielmehr hilf allen, soweit du ___.",
      [["niemanden", "keinen"], ["kannst"]], "Der Grundsatz enthält eine Unterlassungspflicht (nicht schaden) und eine Hilfspflicht.",
      "neminem = niemanden, potes = du kannst")
match("Ordne jeder Ethik ihre Begründung zu.",
      [["Pflichtethik (Kant)", "Vernunft: Verallgemeinerbarkeit der Maxime"], ["Utilitarismus", "Folgen: größtes Glück aller Betroffenen"],
       ["Mitleidsethik (Schopenhauer)", "Gefühl: Mitleid mit dem Leiden anderer"], ["Diskursethik (Habermas)", "Verständigung: Zustimmung aller Betroffenen im fairen Gespräch"],
       ["Tugendethik (Aristoteles)", "Charakter: gute Haltungen durch Übung"]],
      "Jede Begründung beleuchtet einen wichtigen Aspekt der Moral. Viele Philosophen versuchen, sie zu verbinden.", "Vernunft, Folgen, Gefühl, Gespräch, Charakter")
mc("Was ist mit „Ethik begründen“ gemeint?", ["zeigen, warum eine moralische Regel für alle gelten soll, nicht nur, dass sie gilt",
   "eine Ethik-Note bekommen", "ein Gesetz beschließen", "eine Umfrage durchführen"], 0,
   "Dass viele Menschen etwas für richtig halten, macht es noch nicht richtig. Eine Begründung braucht Argumente, die jeder prüfen kann.",
   "Es geht um das Warum.")
tf("Wenn die Mehrheit einer Gesellschaft etwas für richtig hält, ist es damit moralisch begründet.", False,
   "Falsch. Auch Mehrheiten können irren, wie die Geschichte von Sklaverei und Verfolgung zeigt. Moralische Begründung braucht gute Gründe, keine bloße Zustimmung.",
   "Denke an historische Beispiele.")
mc("Welcher US-Philosoph entwickelte das Gedankenexperiment vom „Schleier des Nichtwissens“?", ["John Rawls", "John Locke", "John Stuart Mill",
   "Henry Ford"], 0,
   "Rawls (1921–2002) fragte: Welche Regeln würden wir wählen, wenn wir nicht wüssten, welchen Platz wir in der Gesellschaft einnehmen? Mehr dazu im Thema Gerechtigkeit.",
   "Er schrieb „Eine Theorie der Gerechtigkeit“.")
mc("Welcher Ansatz der Philosophin Martha Nussbaum fragt, was jeder Mensch tun und sein können muss, um ein menschenwürdiges Leben zu führen?",
   ["der Fähigkeitenansatz", "der Utilitarismus", "die Diskursethik", "der Kulturrelativismus"], 0,
   "Nussbaum nennt Grundfähigkeiten wie Gesundheit, Bildung, Gefühle haben, Beziehungen pflegen, spielen und politische Mitbestimmung.",
   "Englisch: capabilities approach.")
mc("Lea sagt: „Menschenrechte sind nur Papier, weil sie trotzdem verletzt werden.“ Welche Antwort ist am überzeugendsten?",
   ["Normen verlieren ihre Gültigkeit nicht dadurch, dass sie gebrochen werden; sie geben einen Maßstab, um Unrecht zu benennen.",
    "Lea hat recht, man sollte sie abschaffen.", "Menschenrechte werden nie verletzt.", "Nur Gerichte interessieren sich für Menschenrechte."], 0,
   "Auch das Verbot zu stehlen gilt, obwohl gestohlen wird. Ohne den Maßstab könnte man Unrecht gar nicht als Unrecht bezeichnen.",
   "Gilt das Diebstahlverbot nicht mehr, weil es Diebe gibt?")
mc("Welches Gremium der Vereinten Nationen mit Sitz in Genf überprüft regelmäßig die Menschenrechtslage in allen Mitgliedsstaaten?",
   ["der UN-Menschenrechtsrat", "der UN-Sicherheitsrat", "die Weltbank", "der Internationale Währungsfonds"], 0,
   "Seit 2006 muss sich jeder Staat in einem regelmäßigen Verfahren den Fragen der anderen stellen. Strafen kann der Rat nicht verhängen, aber öffentlich Druck machen.",
   "Er sitzt in der Schweiz.")
short("Wie nennt man Organisationen wie Amnesty International, die nicht vom Staat getragen werden? (Abkürzung mit drei Buchstaben)",
      ["NGO", "NRO", "NGOs"], "NGO steht für „non-governmental organization“, deutsch Nichtregierungsorganisation (NRO).", "Englisch: non-governmental organization")
mc("Was bedeutet Diskriminierungsverbot im Sinne von Artikel 3 des Grundgesetzes?",
   ["Niemand darf wegen Geschlecht, Abstammung, Herkunft, Sprache, Glauben, Behinderung oder politischer Anschauung benachteiligt werden.",
    "Alle Menschen müssen gleich aussehen.", "Jeder bekommt das gleiche Gehalt.", "Niemand darf eine eigene Meinung haben."], 0,
   "Gleichheit vor dem Gesetz heißt nicht, dass alle gleich sind, sondern dass alle gleiche Rechte haben.", "Gleiche Rechte, nicht gleiche Menschen.")
mc("Welche Haltung entspricht der Achtung der Menschenwürde im Schulalltag am besten?",
   ["Ben stellt ein peinliches Foto eines Mitschülers nicht ins Netz, obwohl es lustig wäre.", "Mia lacht mit, wenn jemand ausgelacht wird.",
    "Jonas leitet ein heimlich aufgenommenes Video weiter.", "Lea gibt einem Mitschüler einen abwertenden Spitznamen."], 0,
   "Würde wird nicht nur durch Gewalt verletzt, sondern auch durch Bloßstellen und Demütigen.", "Wer schützt den anderen vor Bloßstellung?")
order("Ordne die Dokumente zur Geschichte der Menschenrechte zeitlich.", ["Virginia Bill of Rights", "Französische Erklärung der Menschen- und Bürgerrechte",
      "Allgemeine Erklärung der Menschenrechte", "Europäische Menschenrechtskonvention", "UN-Zivilpakt und UN-Sozialpakt"],
      "1776, 1789, 1948, 1950, 1966.", "Die beiden ältesten stammen aus dem 18. Jahrhundert.")
tf("Die Französische Erklärung der Menschen- und Bürgerrechte von 1789 galt von Anfang an auch für Frauen in gleicher Weise.", False,
   "Falsch. Olympe de Gouges veröffentlichte deshalb 1791 eine „Erklärung der Rechte der Frau und Bürgerin“. Der Kampf um gleiche Rechte dauerte noch lange.",
   "Denke an Olympe de Gouges.")
mc("Wer schrieb 1791 die „Erklärung der Rechte der Frau und Bürgerin“?", ["Olympe de Gouges", "Marie Curie", "Eleanor Roosevelt", "Rosa Luxemburg"], 0,
   "Sie forderte, dass Frauen dieselben Rechte haben wie Männer. 1793 wurde sie während der Schreckensherrschaft hingerichtet.",
   "Sie war eine französische Schriftstellerin.")
mc("Was ist ein Menschenrechtsdilemma?", ["eine Situation, in der zwei Menschenrechte miteinander in Konflikt geraten",
   "eine Menschenrechtsverletzung durch eine Diktatur", "ein Gesetz gegen Menschenrechte", "ein Streit um Geld"], 0,
   "Beispiel: Pressefreiheit gegen das Recht auf Privatsphäre bei Fotos von Prominenten. Dann muss man abwägen.",
   "Dilemma = Zwickmühle")
match("Ordne jedem Konflikt die beiden betroffenen Rechte zu.",
      [["Eine Zeitung will Fotos aus dem Privatleben einer Sängerin drucken.", "Pressefreiheit gegen Privatsphäre"],
       ["Ein Redner will auf einem Platz sprechen, Anwohner fühlen sich gestört.", "Versammlungsfreiheit gegen Ruhe und Eigentum"],
       ["Eine Behörde will Videokameras an einem Bahnhof aufstellen.", "Sicherheit gegen informationelle Selbstbestimmung"]],
      "Bei solchen Konflikten gibt es kein einfaches Richtig. Gerichte wägen ab, welches Recht im Einzelfall schwerer wiegt.",
      "Welche Freiheit steht jeweils auf dem Spiel?")
mc("Welcher römische Philosoph und Politiker leitete im 1. Jahrhundert v. Chr. eine besondere Würde (dignitas) des Menschen aus seiner Vernunft ab?",
   ["Cicero", "Caesar", "Nero", "Augustus"], 0,
   "Cicero meinte, der Mensch stehe durch seine Vernunft über den Tieren. Daraus folge, dass er nicht nur nach Genuss leben solle.",
   "Er war ein berühmter Redner.")
tf("Nach Kant folgt aus der Unterscheidung von Preis und Würde, dass Menschen niemals wie Waren gekauft oder verkauft werden dürfen.", True,
   "Richtig. Sklaverei und Menschenhandel sind deshalb die deutlichsten Verletzungen der Würde: Ein Mensch wird wie eine Sache behandelt.")
mc("Was bedeutet das Wort „unantastbar“ in Artikel 1 des Grundgesetzes?",
   ["Die Würde darf durch kein anderes Recht oder Interesse eingeschränkt oder gegen etwas abgewogen werden.", "Man darf Menschen nicht berühren.",
    "Die Würde gilt nur für Deutsche.", "Die Würde kann durch Gesetz geändert werden."], 0,
   "Andere Grundrechte, z. B. die Versammlungsfreiheit, dürfen unter Bedingungen eingeschränkt werden. Die Würde nicht.", "Sie ist nicht abwägbar.")
short("Wie nennt man die Regel in Artikel 79 des Grundgesetzes, nach der die Grundsätze von Artikel 1 und 20 niemals geändert werden dürfen?",
      ["Ewigkeitsklausel", "Ewigkeitsgarantie"], "Selbst eine Mehrheit von zwei Dritteln im Bundestag und Bundesrat kann die Menschenwürde nicht abschaffen.",
      "Sie soll für immer gelten.")
multi("Welche Handlungen verletzen nach heutigem Verständnis die Menschenwürde?", ["Folter", "Sklaverei und Menschenhandel",
      "gezieltes öffentliches Demütigen", "Steuern erheben", "die Schulpflicht"], [0, 1, 2],
      "Steuern und Schulpflicht schränken die Freiheit ein, behandeln den Menschen aber nicht als bloßes Objekt.", "Wo wird ein Mensch zum bloßen Objekt?")
mc("Warum stellten die Mütter und Väter des Grundgesetzes 1949 die Menschenwürde an den Anfang?",
   ["als Antwort auf die Verbrechen des Nationalsozialismus, in dem Menschen entrechtet, verfolgt und ermordet wurden", "weil es alphabetisch passte",
    "weil die Alliierten es verboten hatten", "weil die Weimarer Verfassung genauso begann"], 0,
   "Der Staat ist um des Menschen willen da, nicht der Mensch um des Staates willen. So hatte es schon ein Entwurf für das Grundgesetz formuliert.",
   "Denke an die Zeit vor 1949.")
match("Ordne jedes Dokument seinem Geltungsbereich zu.",
      [["Allgemeine Erklärung der Menschenrechte", "weltweit (Erklärung der Vereinten Nationen)"],
       ["Europäische Menschenrechtskonvention", "die Mitgliedsstaaten des Europarats"], ["Grundgesetz", "die Bundesrepublik Deutschland"]],
      "Je näher das Dokument am einzelnen Staat ist, desto leichter lassen sich die Rechte vor Gericht einklagen.", "Welt, Europa, Deutschland")
tf("Nach der Diskursethik muss am Ende jeder Diskussion abgestimmt werden, und die Mehrheit bestimmt, was moralisch richtig ist.", False,
   "Falsch. Gültig ist eine Norm nur, wenn ALLE Betroffenen ihr mit guten Gründen zustimmen könnten. Eine Mehrheitsentscheidung ist ein politisches, kein diskursethisches Verfahren.",
   "Wie viele müssten zustimmen können?")
short("Wie nennt man eine Ethik, die das Mitgefühl mit dem Leiden anderer zur Grundlage der Moral macht? (ein Wort)", ["Mitleidsethik",
      "Mitleidethik", "Mitgefühlsethik"], "Ihr bekanntester Vertreter ist Arthur Schopenhauer.", "Mit… + Ethik")
free("Entwickle drei Verhaltensregeln für deine Klasse, die sich aus Menschenrechten ableiten lassen. Nenne jeweils das Menschenrecht dazu.",
     "1. Wir lassen jeden ausreden (Meinungsfreiheit). 2. Wir fotografieren niemanden ohne Erlaubnis (Recht auf Privatsphäre). "
     "3. Wir stören den Unterricht nicht, damit alle lernen können (Recht auf Bildung).",
     ["Drei Regeln sind genannt.", "Jeder Regel ist ein passendes Menschenrecht zugeordnet.", "Die Regeln sind für den Schulalltag umsetzbar."],
     meinung=False)
free("Sollte die Menschenwürde auch dann absolut gelten, wenn durch eine Verletzung viele Leben gerettet werden könnten? Begründe deine Position.",
     "Ich finde ja. Wenn man anfängt, Würde gegen Nutzen abzuwägen, kann am Ende jeder zum Mittel für andere werden. Gerade weil Ausnahmen "
     "verlockend sind, braucht es eine feste Grenze. Das ist schwer auszuhalten, schützt aber jeden Einzelnen.",
     ["Eine Position ist erkennbar.", "Die Position ist begründet.", "Ein Gegenargument wird bedacht."])

# ------------------------------------------------------------------ Suche nach Wahrheit: Vorsokratiker und Sokrates (9/10)
topic("wahrheit")
match("Ordne die beiden Arten der Welterklärung ihrem Merkmal zu.",
      [["mythische Welterklärung", "Erzählungen über Götter und Helden, die man glaubt und weitergibt"],
       ["philosophische (rationale) Welterklärung", "Begründungen durch Beobachtung und Nachdenken, die jeder prüfen und kritisieren kann"]],
      "Die ersten Philosophen Griechenlands suchten seit dem 6. Jahrhundert v. Chr. nach natürlichen Ursachen statt nach göttlichem Willen.",
      "Erzählen oder Begründen?")
mc("Warum nennt man Thales, Heraklit und andere frühe griechische Denker „Vorsokratiker“?",
   ["Weil sie vor Sokrates lebten bzw. vor ihm wirkten und vor allem nach dem Ursprung der Natur fragten.", "Weil sie Lehrer von Sokrates waren.",
    "Weil sie gegen Sokrates kämpften.", "Weil sie in Sokrates’ Haus wohnten."], 0,
   "Mit Sokrates rückten dagegen Fragen nach dem richtigen Leben und Handeln des Menschen in den Mittelpunkt.", "vor = prä")
mc("Wie nannten die Vorsokratiker den Urstoff oder Ursprung, aus dem alles hervorgeht?", ["Arché", "Logos", "Polis", "Ethos"], 0,
   "Arché heißt Anfang, Ursprung, Prinzip. Jeder Vorsokratiker gab eine andere Antwort auf die Frage, was die Arché ist.",
   "Davon kommt das Wort „Archäologie“.")
match("Ordne jedem Vorsokratiker seine Antwort auf die Frage nach dem Urgrund zu.",
      [["Thales", "Wasser"], ["Anaximenes", "Luft"], ["Heraklit", "Feuer"], ["Anaximander", "das Unbegrenzte (Apeiron)"],
       ["Pythagoras", "die Zahl"]],
      "So verschieden die Antworten sind: Alle suchen ein einheitliches Prinzip, das man denken und begründen kann.",
      "Thales lebte in der Hafenstadt Milet.")
mc("Warum hielt Thales wohl das Wasser für den Urstoff?", ["Weil alles Leben Feuchtigkeit braucht und Wasser fest, flüssig und gasförmig sein kann.",
   "Weil ein Gott es ihm sagte.", "Weil er gern schwamm.", "Weil es in Griechenland nie regnet."], 0,
   "Entscheidend ist nicht, dass Thales recht hatte, sondern dass er eine Erklärung mit Beobachtungen begründete.", "Beobachtung statt Mythos.")
mc("Welcher Gedanke wird Heraklit zugeschrieben?", ["„Alles fließt“: Nichts bleibt, wie es ist; alles ist in ständigem Wandel.",
   "„Alles ist Zahl.“", "„Veränderung ist nur Schein.“", "„Alles besteht aus Atomen.“"], 0,
   "Heraklit sagte sinngemäß: Man kann nicht zweimal in denselben Fluss steigen, denn immer fließt anderes Wasser herbei.",
   "Denke an einen Fluss.")
cloze("Nach Heraklit kann man nicht zweimal in denselben ___ steigen.", [["Fluss", "Strom"]],
      "Sowohl der Fluss als auch der Mensch haben sich beim zweiten Mal verändert.", "Ein fließendes Gewässer.")
match("Ordne die beiden Gegenspieler ihrer Position zu.",
      [["Heraklit", "Alles ist im Wandel, das Werden ist die Wirklichkeit."], ["Parmenides", "Das Sein ist unveränderlich, Wandel ist nur Schein der Sinne."]],
      "Der Streit zwischen Werden und Sein beschäftigte die Philosophie noch lange. Platon versuchte, beide Gedanken zu verbinden.",
      "Parmenides misstraute den Sinnen.")
mc("Was lehrte Empedokles über die Zusammensetzung der Welt?", ["Alles besteht aus vier Elementen: Erde, Wasser, Luft und Feuer, die durch Liebe und Streit verbunden und getrennt werden.",
   "Alles besteht aus Zahlen.", "Alles ist Traum.", "Alles besteht aus Metall."], 0,
   "Die Vier-Elemente-Lehre prägte das Denken in Europa bis in die Neuzeit.", "Vier Elemente.")
mc("Welcher Vorsokratiker vertrat die Lehre, dass alles aus unteilbaren kleinsten Teilchen und leerem Raum besteht?", ["Demokrit", "Thales",
   "Heraklit", "Pythagoras"], 0, "Das griechische „atomos“ heißt „unteilbar“. Demokrits Idee war ein Gedankenmodell, keine Messung, und doch erstaunlich modern.",
   "atomos = unteilbar")
mc("Was kritisierte der Philosoph Xenophanes an den Göttervorstellungen seiner Zeit?",
   ["Die Menschen stellen sich Götter nach ihrem eigenen Bild vor; hätten Rinder Hände, würden sie Götter wie Rinder malen.",
    "Die Götter seien zu klein.", "Es gebe zu wenige Götter.", "Die Götter wohnten nicht auf dem Olymp, sondern im Meer."], 0,
   "Er beobachtete: Äthiopier stellen ihre Götter dunkelhäutig dar, Thraker blauäugig und rothaarig. Er schloss daraus, dass solche Bilder Menschenwerk sind.",
   "Es geht darum, wie Menschen sich Götter vorstellen.")
tf("Die Vorsokratiker haben ihre Vermutungen über den Urstoff mit modernen Experimenten bewiesen.", False,
   "Falsch. Sie hatten keine Labore. Neu war, dass sie Erklärungen mit Beobachtung und Vernunft begründeten, sodass andere sie prüfen und kritisieren konnten.",
   "Experimente im heutigen Sinn kamen viel später.")
mc("Wann lebte Sokrates?", ["469–399 v. Chr. in Athen", "um 1000 v. Chr. in Rom", "um 600 n. Chr. in Alexandria", "1724–1804 in Königsberg"], 0,
   "Sokrates lebte in der Blütezeit Athens, als die Stadt eine Demokratie war.", "Er lebte im 5. Jahrhundert v. Chr.")
tf("Sokrates hat selbst keine Bücher geschrieben.", True,
   "Richtig. Wir kennen ihn vor allem aus den Dialogen seines Schülers Platon und aus Berichten des Xenophon. Sokrates philosophierte im Gespräch auf dem Marktplatz.")
mc("Was antwortete nach Platons Bericht das Orakel von Delphi auf die Frage, ob jemand weiser sei als Sokrates?", ["Niemand ist weiser.",
   "Viele sind weiser.", "Nur die Götter sind dümmer.", "Das Orakel schwieg."], 0,
   "Sokrates wunderte sich, prüfte angeblich Weise und erkannte: Er war nur insofern weiser, als er wusste, dass er nichts wusste.",
   "Die Antwort überraschte Sokrates selbst.")
short("Welche Inschrift stand am Apollontempel in Delphi und wurde zu einem Leitsatz des Sokrates? (drei Wörter)", ["Erkenne dich selbst",
      "gnothi seauton"], "Griechisch „gnothi seauton“. Selbsterkenntnis ist für Sokrates der Anfang aller Weisheit.",
      "Es geht um Selbsterkenntnis.")
match("Ordne die Begriffe der sokratischen Methode ihrer Bedeutung zu.",
      [["Mäeutik (Hebammenkunst)", "durch Fragen helfen, dass der andere selbst Erkenntnis „zur Welt bringt“"],
       ["Elenktik (Prüfung, Widerlegung)", "Behauptungen durch Fragen prüfen und Widersprüche aufdecken"],
       ["Aporie", "Ratlosigkeit, wenn sich das scheinbar sichere Wissen als unhaltbar erweist"],
       ["sokratische Ironie", "sich unwissend stellen, um den anderen zum Nachdenken zu bringen"]],
      "Sokrates’ Mutter soll Hebamme gewesen sein. Er verglich seine Fragen mit der Geburtshilfe.", "Aporie: a = ohne, poros = Weg")
mc("Warum ist die Aporie im sokratischen Gespräch nichts Schlechtes?",
   ["Wer merkt, dass er etwas nicht weiß, beginnt erst wirklich zu suchen.", "Weil das Gespräch dann vorbei ist.",
    "Weil der andere dann verloren hat.", "Weil man dann nichts mehr lernen muss."], 0,
   "Das Erkennen des Nichtwissens ist der Ausgangspunkt der Wahrheitssuche.", "Der erste Schritt zur Antwort ist die richtige Frage.")
mc("Warum gilt Sokrates als Begründer der diskursiven Wahrheitssuche?",
   ["Er suchte die Wahrheit im gemeinsamen Gespräch, in dem jede Behauptung begründet und geprüft werden muss.",
    "Er schrieb ein Lexikon.", "Er verkündete die Wahrheit als Prophet.", "Er hielt lange Reden ohne Fragen."], 0,
   "Diskursiv heißt: Schritt für Schritt im Austausch von Gründen. Kein Mensch besitzt die Wahrheit allein, man muss sie gemeinsam suchen.",
   "discurrere = hin und her laufen")
mc("Welche Anklage wurde 399 v. Chr. gegen Sokrates erhoben?", ["Er verderbe die Jugend und erkenne die Götter der Stadt nicht an.",
   "Er habe Geld gestohlen.", "Er habe einen Krieg verloren.", "Er habe den König beleidigt."], 0,
   "Sokrates wurde von einem Gericht aus Bürgern Athens mit knapper Mehrheit verurteilt. Viele sahen in seinen Fragen eine Gefahr für die Ordnung.",
   "Es ging um die Jugend und um die Götter.")
mc("Warum floh Sokrates nach Platons Dialog „Kriton“ nicht aus dem Gefängnis, obwohl seine Freunde es vorbereitet hatten?",
   ["Er wollte die Gesetze seiner Stadt nicht brechen, denen er sein Leben lang zugestimmt hatte, auch wenn das Urteil ungerecht war.",
    "Weil die Tür verschlossen war.", "Weil er Angst vor dem Ausland hatte.", "Weil er krank war."], 0,
   "Für Sokrates war es schlimmer, Unrecht zu tun, als Unrecht zu erleiden. Er trank den Schierlingsbecher.", "Unrecht tun oder Unrecht leiden?")
tf("Sokrates meinte, es sei besser, Unrecht zu erleiden, als Unrecht zu tun.", True,
   "Richtig. Wer Unrecht tut, schadet nach Sokrates vor allem seiner eigenen Seele.")
mc("Wer waren die Sophisten, mit denen Sokrates oft stritt?", ["bezahlte Lehrer, die vor allem Redekunst und Erfolg in der Politik lehrten",
   "Priester des Apollon", "Soldaten aus Sparta", "Bauern aus Attika"], 0,
   "Sokrates warf ihnen vor, sie lehrten, wie man überredet, nicht, wie man die Wahrheit findet. Er selbst nahm kein Geld.", "Sie ließen sich bezahlen.")
cloze("Der Sophist Protagoras sagte: „Der ___ ist das Maß aller Dinge.“", [["Mensch"]],
      "Der Satz wird oft so gedeutet: Wahr ist, was dem Einzelnen wahr erscheint. Sokrates und Platon suchten dagegen eine für alle gültige Wahrheit.",
      "Nicht die Götter, sondern …")
match("Ordne jede Wahrheitstheorie ihrem Kriterium zu.",
      [["Korrespondenztheorie", "Eine Aussage ist wahr, wenn sie mit der Wirklichkeit übereinstimmt."],
       ["Kohärenztheorie", "Eine Aussage ist wahr, wenn sie widerspruchsfrei zu anderen anerkannten Aussagen passt."],
       ["Konsenstheorie", "Eine Aussage ist wahr, wenn alle Vernünftigen in einem freien Gespräch zustimmen würden."],
       ["pragmatische Theorie", "Eine Aussage ist wahr, wenn sie sich im Handeln bewährt."]],
      "Jede Theorie hat Stärken und Schwächen. Im Alltag verwenden wir meist die Korrespondenztheorie.", "correspondere = übereinstimmen, cohaerere = zusammenhängen")
mc("„Es regnet gerade in Erfurt.“ Wie prüft man diese Aussage nach der Korrespondenztheorie?", ["Man schaut nach, ob es in Erfurt tatsächlich regnet.",
   "Man fragt, ob die Mehrheit es glaubt.", "Man prüft, ob die Aussage schön klingt.", "Man fragt, ob sie zu einem Lied passt."], 0,
   "Die Aussage wird mit der Wirklichkeit verglichen.", "Abgleich mit der Wirklichkeit.")
mc("Welcher Philosoph der Gegenwart vertritt eine Konsenstheorie der Wahrheit?", ["Jürgen Habermas", "Thales", "Demokrit", "Heraklit"], 0,
   "Habermas verbindet sie mit seiner Diskursethik: Nicht Macht, sondern das bessere Argument soll entscheiden.", "Er entwickelte auch die Diskursethik.")
match("Ordne die Begriffe Meinung, Wissen und Glaube ihrer Bedeutung zu.",
      [["Meinung", "eine Ansicht, die man ohne ausreichende Begründung für wahr hält"], ["Wissen", "eine wahre Überzeugung, die gut begründet ist"],
       ["Glaube (religiös)", "ein Vertrauen auf etwas, das sich nicht beweisen, aber auch nicht widerlegen lässt"]],
      "Schon Platon unterschied Meinung (doxa) und Wissen (episteme). Wissen braucht Wahrheit und Begründung.", "doxa und episteme")
tf("Wenn man sich einer Sache ganz sicher ist, weiß man sie auch.", False,
   "Falsch. Sicherheit ist ein Gefühl. Wissen setzt voraus, dass die Überzeugung wahr und gut begründet ist. Man kann sich sehr sicher irren.",
   "Denke an optische Täuschungen.")
mc("Mit welchem Satz fand René Descartes (1637) eine erste Gewissheit, nachdem er an allem gezweifelt hatte?", ["„Ich denke, also bin ich.“",
   "„Ich weiß, dass ich nichts weiß.“", "„Alles fließt.“", "„Erkenne dich selbst.“"], 0,
   "Lateinisch „cogito, ergo sum“. Selbst wenn ich mich in allem täusche, muss ich existieren, um mich täuschen zu können.",
   "Lateinisch: cogito, ergo sum.")
mc("Was ist ein „methodischer Zweifel“?", ["absichtlich an allem zweifeln, um herauszufinden, was wirklich sicher ist", "Zweifel aus Angst",
   "die Weigerung, irgendetwas zu glauben", "ein Fehler in einer Rechnung"], 0,
   "Descartes zweifelte nicht aus Verzweiflung, sondern als Werkzeug, um ein festes Fundament für Wissen zu finden.", "Methode = Werkzeug")
mc("Was meint der Philosoph Karl Popper mit „Falsifizierbarkeit“?", ["Eine wissenschaftliche Theorie muss so formuliert sein, dass man sie durch Beobachtungen widerlegen könnte.",
   "Wissenschaftliche Theorien sind immer falsch.", "Man darf Theorien nie überprüfen.", "Nur bewiesene Theorien sind wissenschaftlich."], 0,
   "Theorien gelten so lange, wie sie Widerlegungsversuchen standhalten. Endgültig beweisen kann man allgemeine Naturgesetze nach Popper nicht.",
   "falsus = falsch")
cloze("Nikolaus von Kues nannte die Einsicht in die Grenzen des eigenen Wissens die „belehrte ___“.", [["Unwissenheit"]],
      "Lateinisch „docta ignorantia“. Ähnlich wie bei Sokrates ist das Wissen um das Nichtwissen eine Form von Weisheit.",
      "Das Gegenteil von Wissen.")
cloze("Lessing schrieb 1778: „Nicht die Wahrheit, in deren Besitz irgendein Mensch ist oder zu sein vermeinet, sondern die aufrichtige ___, die er angewandt hat, hinter die Wahrheit zu kommen, macht den Wert des Menschen.“",
      [["Mühe"]], "Für Lessing ist das Streben nach Wahrheit wichtiger als der Anspruch, sie zu besitzen.", "Anstrengung, Bemühung.")
multi("Welche Haltungen gehören zu einer ernsthaften Suche nach Wahrheit?", ["eigene Irrtümer eingestehen können", "Gründe für Behauptungen verlangen",
      "andere Meinungen anhören und prüfen", "Fragen stellen, auch unbequeme", "nur Quellen lesen, die die eigene Meinung bestätigen",
      "lauter reden als die anderen"], [0, 1, 2, 3], "Wahrheitssuche verlangt Ehrlichkeit gegenüber sich selbst und Offenheit gegenüber anderen.",
      "Zwei Antworten verhindern das Lernen.")
order("Ordne die Schritte eines sokratischen Gesprächs in der Schule (nach Leonard Nelson).",
      ["eine allgemeine Frage festlegen, z. B. „Was ist Mut?“", "ein selbst erlebtes Beispiel auswählen",
       "das Beispiel genau untersuchen und Begriffe klären", "eine allgemeine Antwort formulieren und gemeinsam prüfen"],
      "Das Gespräch geht vom konkreten Erlebnis zum allgemeinen Begriff. Alle sollen zustimmen können, nicht der Lauteste gewinnt.",
      "Vom Allgemeinen zum Beispiel und zurück.")
multi("Welche Regeln gelten in einem sokratischen Gespräch?", ["Man spricht nur von eigenen Erfahrungen und Gedanken.", "Man drückt sich klar und verständlich aus.",
      "Man hört einander zu und geht auf das Gesagte ein.", "Man strebt eine Verständigung aller an.", "Man beruft sich vor allem auf berühmte Autoritäten.",
      "Wer am längsten redet, hat recht."], [0, 1, 2, 3], "Berufungen auf Autoritäten ersetzen kein eigenes Nachdenken.", "Eigenes Denken statt Autorität.")
mc("Jonas fragt Ben: „Was ist eigentlich Freundschaft?“ Ben antwortet: „Wenn man sich jeden Tag sieht.“ Welche sokratische Rückfrage ist am besten?",
   ["„Sind Brieffreunde, die sich nie sehen, dann keine Freunde?“", "„Das ist falsch, du hast keine Ahnung.“", "„Lass uns über etwas anderes reden.“",
    "„Wie spät ist es?“"], 0, "Ein Gegenbeispiel zeigt, dass die Definition zu eng ist. So wird das Nachdenken vertieft.", "Suche ein Gegenbeispiel.")
tf("Das menschliche Wissen ist begrenzt; deshalb ist die Suche nach Wahrheit eine Aufgabe, die nie ganz abgeschlossen ist.", True,
   "Richtig. Das betont auch der Lehrplan. Die Begrenztheit ist kein Grund aufzugeben, sondern eine Herausforderung für Bescheidenheit und Neugier.")
mc("Warum ist die Begrenztheit des Wissens auch für den Umgang mit Natur und Technik bedeutsam?",
   ["Weil man die Folgen neuer Techniken nie ganz vorhersehen kann und deshalb vorsichtig handeln sollte.", "Weil man dann nichts mehr erforschen darf.",
    "Weil Technik immer gefährlich ist.", "Weil die Natur keine Geheimnisse hat."], 0,
   "Daraus leitet sich das Vorsorgeprinzip ab: Bei großen, unumkehrbaren Risiken ist Vorsicht geboten.", "Vorsorge bei Unsicherheit.")
mc("Was ist der Unterschied zwischen Lüge und Irrtum?", ["Wer lügt, sagt absichtlich die Unwahrheit; wer irrt, hält das Falsche selbst für wahr.",
   "Es gibt keinen Unterschied.", "Ein Irrtum ist immer schlimmer als eine Lüge.", "Lügen kann man nur schriftlich."], 0,
   "Ehrlichkeit verlangt, das zu sagen, was man für wahr hält. Irren ist menschlich, Lügen ist eine Entscheidung.", "Es kommt auf die Absicht an.")
order("Ordne die Denker der Wahrheitssuche nach ihrer Lebenszeit.", ["Thales", "Heraklit", "Sokrates", "Descartes", "Popper"],
      "Thales (um 600 v. Chr.), Heraklit (um 500 v. Chr.), Sokrates (5. Jh. v. Chr.), Descartes (17. Jh.), Popper (20. Jh.).",
      "Drei lebten vor Christus.")
mc("Warum ist die Frage „Was ist Wahrheit?“ auch ethisch wichtig?", ["Zusammenleben, Vertrauen und Gerechtigkeit brauchen ehrliche, überprüfbare Aussagen.",
   "Weil man sonst keine Noten bekommt.", "Sie ist nur für Mathematiker wichtig.", "Weil Wahrheit verboten ist."], 0,
   "Ohne gemeinsame Wahrheiten gibt es keine fairen Gerichte, keine Wissenschaft und kein Vertrauen in Nachrichten.", "Denke an Gerichte und Nachrichten.")
mc("Welche Leistung wird Thales von Milet zugeschrieben, die zeigt, wie er Naturvorgänge berechenbar machte?",
   ["die Vorhersage einer Sonnenfinsternis (585 v. Chr.)", "die Erfindung des Buchdrucks", "der Bau der Pyramiden", "die Entdeckung Amerikas"], 0,
   "Eine Finsternis galt vielen als Zeichen der Götter. Thales sah darin einen natürlichen Vorgang, den man vorausberechnen kann.",
   "Es hat mit Sonne und Mond zu tun.")
mc("Warum wählte Anaximander „das Unbegrenzte“ und keinen bestimmten Stoff als Urgrund?",
   ["Ein bestimmter Stoff wie Wasser könne nicht sein Gegenteil, z. B. Feuer, hervorbringen; der Urgrund müsse unbestimmt sein.",
    "Weil er Wasser nicht mochte.", "Weil die Götter es verboten.", "Weil er keine Stoffe kannte."], 0,
   "Anaximander war ein Schüler des Thales und kritisierte ihn. So zeigt sich schon früh: Philosophie lebt von Kritik und Gegenargument.",
   "Wie entsteht aus Wasser Feuer?")
short("Wie heißt der Schüler des Sokrates, der dessen Gespräche in Dialogen aufgeschrieben hat?", ["Platon", "Plato"],
      "Platon gründete später in Athen die Akademie. In fast allen seiner Dialoge ist Sokrates die Hauptfigur.", "Er gründete die Akademie.")
mc("Was meint Sokrates in Platons „Apologie“ mit dem Satz, ein ungeprüftes Leben sei nicht lebenswert?",
   ["Der Mensch soll sein Leben, seine Überzeugungen und Werte immer wieder kritisch durchdenken.", "Man soll ständig Prüfungen schreiben.",
    "Nur Gelehrte führen ein gutes Leben.", "Man soll sein Leben von anderen kontrollieren lassen."], 0,
   "Sokrates sagte das vor Gericht. Er wollte lieber sterben, als mit dem Fragen und Prüfen aufzuhören.", "Prüfen heißt hier nachdenken.")
tf("Ein Einwand gegen die Kohärenztheorie lautet: Auch ein Märchen kann in sich widerspruchsfrei sein, ohne wahr zu sein.", True,
   "Richtig. Widerspruchsfreiheit allein garantiert noch keinen Bezug zur Wirklichkeit. Deshalb verbinden viele Philosophen mehrere Wahrheitskriterien.")
tf("Nach der Überlieferung entdeckten Pythagoras und seine Schüler, dass harmonische Töne einfachen Zahlenverhältnissen entsprechen, z. B. die Oktave dem Verhältnis 1 zu 2.", True,
   "Richtig. Daraus schlossen die Pythagoreer, dass die ganze Welt nach Zahlen geordnet ist.", "Halbiert man eine Saite, erklingt die Oktave.")
free("„Ich weiß, dass ich nichts weiß.“ Ist das eine Schwäche oder eine Stärke? Begründe deine Meinung mit einem Beispiel.",
     "Eine Stärke. Wer zugibt, etwas nicht zu wissen, fragt nach und lernt dazu. Wer immer glaubt, alles zu wissen, macht leichter Fehler, "
     "z. B. bei einem Referat, wenn er Quellen nicht prüft.",
     ["Eine Position ist erkennbar.", "Ein Beispiel wird genannt.", "Die Position ist begründet."])
free("Führe in Gedanken ein kurzes sokratisches Gespräch (mindestens drei Fragen und Antworten) über die Frage „Was ist Mut?“.",
     "A: Was ist Mut? B: Wenn man keine Angst hat. A: Ist jemand mutig, der aus Unwissen auf ein dünnes Eis geht? B: Nein, eher leichtsinnig. "
     "A: Dann gehört zum Mut also auch, die Gefahr zu kennen? B: Ja, mutig ist, wer trotz Angst das Richtige tut.",
     ["Mindestens drei Fragen sind formuliert.", "Die Fragen prüfen die Antworten (z. B. mit Gegenbeispielen).", "Das Verständnis des Begriffs vertieft sich."],
     meinung=False)

# ------------------------------------------------------------------ Gerechtigkeit in der einen Welt (9/10)
topic("gerechtigkeit")
match("Ordne die Symbole der Justitia, der Figur der Gerechtigkeit, ihrer Bedeutung zu.",
      [["Augenbinde", "Urteil ohne Ansehen der Person"], ["Waage", "sorgfältiges Abwägen der Gründe"], ["Schwert", "Macht, das Urteil durchzusetzen"]],
      "Justitia steht vor vielen Gerichtsgebäuden. Die Augenbinde bedeutet: Reich oder arm, bekannt oder fremd, vor dem Gesetz sind alle gleich.",
      "Wer nichts sieht, kann niemanden bevorzugen.")
match("Ordne die beiden Formen der Gerechtigkeit nach Aristoteles zu.",
      [["ausgleichende Gerechtigkeit", "Beim Tausch oder Schadensersatz müssen Leistung und Gegenleistung gleich sein."],
       ["verteilende Gerechtigkeit", "Güter und Ämter werden nach Würdigkeit, Leistung oder Bedarf verhältnismäßig verteilt."]],
      "Wer ein Fahrrad beschädigt, muss den Schaden ersetzen (ausgleichend). Wer ein Stipendium vergibt, wählt nach Kriterien aus (verteilend).",
      "Tausch oder Verteilung?")
match("Ordne jedes Verteilungsprinzip einem Beispiel zu.",
      [["Bedarfsprinzip", "Wer krank ist, bekommt mehr medizinische Hilfe."], ["Leistungsprinzip", "Wer mehr arbeitet, verdient mehr."],
       ["Gleichheitsprinzip", "Jede Bürgerin und jeder Bürger hat bei der Wahl eine Stimme."], ["Anrechtsprinzip", "Wer etwas rechtmäßig erworben hat, darf es behalten."]],
      "In einer Gesellschaft gelten in verschiedenen Bereichen verschiedene Prinzipien. Gerecht ist oft eine kluge Mischung.", "Bedarf, Leistung, Gleichheit, Anrecht")
mc("Was ist der Unterschied zwischen Chancengleichheit und Ergebnisgleichheit?",
   ["Chancengleichheit: alle haben die gleichen Startbedingungen; Ergebnisgleichheit: alle haben am Ende gleich viel.",
    "Es gibt keinen Unterschied.", "Chancengleichheit bedeutet, dass alle gleich viel verdienen.", "Ergebnisgleichheit bedeutet, dass der Schnellste gewinnt."], 0,
   "Viele halten Chancengleichheit für gerecht, auch wenn die Ergebnisse dann unterschiedlich sind. Strittig ist, wie viel Ausgleich nötig ist.",
   "Start oder Ziel?")
mc("Drei unterschiedlich große Kinder wollen über einen Zaun ein Fußballspiel sehen. Welche Lösung entspricht der Bedarfsgerechtigkeit?",
   ["Jedes Kind bekommt so viele Kisten, wie es braucht, um über den Zaun zu sehen.", "Jedes Kind bekommt genau eine Kiste.",
    "Nur das größte Kind darf schauen.", "Niemand bekommt eine Kiste."], 0,
   "Gleich viel ist nicht immer gerecht. Das kleinste Kind braucht mehr Unterstützung, um die gleiche Chance zu haben.", "Nicht alle brauchen gleich viel.")
mc("Welcher Philosoph veröffentlichte 1971 „Eine Theorie der Gerechtigkeit“?", ["John Rawls", "Aristoteles", "Karl Marx", "John Locke"], 0,
   "Rawls gilt als einer der wichtigsten politischen Philosophen des 20. Jahrhunderts. Er verstand Gerechtigkeit als Fairness.", "Er war Amerikaner.")
mc("Was ist mit dem „Schleier des Nichtwissens“ bei Rawls gemeint?",
   ["Man soll über die Regeln einer Gesellschaft entscheiden, ohne zu wissen, ob man darin reich oder arm, gesund oder krank, Mann oder Frau sein wird.",
    "Man soll nichts lernen.", "Richter sollen eine Augenbinde tragen.", "Man soll seine Meinung verheimlichen."], 0,
   "Wer nicht weiß, wo er landet, wählt faire Regeln, die auch die Schwächsten schützen. So schaltet das Gedankenexperiment Eigeninteressen aus.",
   "Man kennt seinen eigenen Platz nicht.")
match("Ordne die Grundsätze der Gerechtigkeit nach Rawls zu.",
      [["Freiheitsprinzip", "Alle haben das gleiche Recht auf die umfangreichsten Grundfreiheiten."],
       ["Differenzprinzip", "Ungleichheiten sind nur erlaubt, wenn sie auch den am wenigsten Begünstigten am meisten nützen."],
       ["Prinzip der fairen Chancengleichheit", "Ämter und Positionen müssen allen offenstehen."]],
      "Das Freiheitsprinzip hat Vorrang: Grundfreiheiten dürfen nicht für wirtschaftliche Vorteile geopfert werden.", "Differenz = Unterschied")
mc("Nach dem Differenzprinzip: Ist es gerecht, dass eine Ärztin mehr verdient als andere?",
   ["Ja, wenn dadurch mehr Menschen Ärztin werden und auch die Ärmsten eine bessere Gesundheitsversorgung bekommen.",
    "Nein, Ungleichheit ist nie erlaubt.", "Ja, weil sie es verdient, egal was mit den anderen ist.", "Nur, wenn sie aus einer reichen Familie kommt."], 0,
   "Rawls erlaubt Ungleichheit, wenn sie die Lage der Schwächsten verbessert.", "Wem muss die Ungleichheit nützen?")
tf("Rawls’ Theorie ist ein Beispiel für eine Vertragstheorie, wie sie auch Hobbes, Locke und Rousseau vertraten.", True,
   "Richtig. Rawls fragt, auf welche Grundsätze sich freie und gleiche Menschen in einer fairen Ausgangslage einigen würden.")
mc("Was ist mit der Formulierung „die eine Welt“ gemeint?", ["Alle Menschen und Länder sind durch Handel, Klima und Migration miteinander verbunden und voneinander abhängig.",
   "Es gibt nur ein Land.", "Alle sollen dieselbe Sprache sprechen.", "Die Erde ist eine Scheibe."], 0,
   "Was wir in Deutschland kaufen oder verbrauchen, hat Folgen für Menschen in anderen Teilen der Welt und umgekehrt.", "Alles hängt zusammen.")
mc("Welche Agenda beschlossen die Vereinten Nationen 2015 mit 17 Zielen für nachhaltige Entwicklung?", ["die Agenda 2030", "die Agenda 2010",
   "der Marshallplan", "der Versailler Vertrag"], 0,
   "Zu den Zielen gehören z. B.: keine Armut, kein Hunger, hochwertige Bildung, Geschlechtergleichheit, sauberes Wasser und Klimaschutz.",
   "Die Ziele sollen bis zu einem bestimmten Jahr erreicht werden.")
multi("Welche Ziele gehören zu den 17 Nachhaltigkeitszielen der Vereinten Nationen?", ["keine Armut", "kein Hunger", "hochwertige Bildung",
      "Geschlechtergleichheit", "für jeden ein eigenes Auto", "mehr Wirtschaftswachstum um jeden Preis"], [0, 1, 2, 3],
      "Wirtschaftswachstum kommt zwar vor, aber ausdrücklich als nachhaltiges und menschenwürdiges Wachstum.", "Zwei Antworten widersprechen der Nachhaltigkeit.")
mc("Was garantiert das Fairtrade-Siegel bei Produkten wie Kaffee oder Bananen?",
   ["Mindestpreise und Zuschläge für Erzeuger, Verbot ausbeuterischer Kinderarbeit und Umweltstandards", "dass das Produkt besonders billig ist",
    "dass es in Deutschland hergestellt wurde", "dass es kein Verfallsdatum hat"], 0,
   "Fairer Handel soll Kleinbauern und Arbeitern in ärmeren Ländern ein verlässliches Einkommen sichern.", "fair = gerecht")
mc("Der Philosoph Peter Singer fragt: Man sieht ein Kind in einem flachen Teich ertrinken und könnte es retten, würde aber seine Kleidung ruinieren. Was folgt daraus nach Singer?",
   ["Wenn man großes Leid mit geringem Opfer verhindern kann, ist man dazu verpflichtet, auch wenn die Not weit weg ist.",
    "Man soll seine Kleidung schonen.", "Man muss nur Menschen in der Nähe helfen.", "Hilfe ist immer freiwillig und ohne moralischen Wert."], 0,
   "Singer überträgt das Gedankenexperiment auf Spenden gegen weltweite Armut. Kritiker fragen, ob die Pflicht so weit reichen kann.",
   "Spielt die Entfernung eine moralische Rolle?")
mc("Was bedeutet „Kosmopolitismus“?", ["die Haltung, sich als Bürger der ganzen Welt zu verstehen, mit Pflichten gegenüber allen Menschen",
   "das Reisen in den Weltraum", "die Ablehnung anderer Kulturen", "das Sammeln von Kosmetik"], 0,
   "Schon der Kyniker Diogenes soll auf die Frage nach seiner Herkunft geantwortet haben: „Ich bin ein Weltbürger.“", "kosmos = Welt, polites = Bürger")
mc("Was meint „Bildungsgerechtigkeit“?", ["Der Bildungserfolg soll nicht davon abhängen, wie reich oder gebildet die Eltern sind.",
   "Alle sollen dieselbe Note bekommen.", "Nur gute Schüler dürfen aufs Gymnasium.", "Bildung soll Geld kosten."], 0,
   "Studien wie PISA zeigen, dass in Deutschland der Schulerfolg noch stark mit der Herkunft zusammenhängt.", "Herkunft soll nicht entscheiden.")
multi("Welche Maßnahmen können mehr Bildungsgerechtigkeit schaffen?", ["kostenlose Nachhilfe- und Förderangebote", "Ganztagsschulen mit Hausaufgabenbetreuung",
      "Lernmittel für Familien mit wenig Geld", "Sprachförderung schon im Kindergarten", "höhere Schulgebühren", "weniger Lehrkräfte"], [0, 1, 2, 3],
      "Ziel ist, dass Kinder unabhängig vom Elternhaus ihre Fähigkeiten entfalten können.", "Zwei Maßnahmen verschärfen das Problem.")
mc("Was beschreibt der sogenannte Matthäus-Effekt in der Soziologie?", ["Wer schon Vorteile hat, bekommt leicht noch mehr dazu.",
   "Wer viel liest, wird Pfarrer.", "Jeder bekommt gleich viel.", "Arme werden automatisch reich."], 0,
   "Der Name stammt aus einem Satz im Matthäusevangelium: „Wer hat, dem wird gegeben.“ Er zeigt, wie sich Ungleichheit verstärken kann.",
   "Der Name stammt aus der Bibel.")
mc("Was ist Inklusion?", ["Alle Menschen, mit oder ohne Behinderung, können gleichberechtigt am gesellschaftlichen Leben teilhaben.",
   "Menschen mit Behinderung leben getrennt.", "Nur Gesunde dürfen zur Schule gehen.", "Ein Gebäude wird abgeschlossen."], 0,
   "Seit 2009 gilt in Deutschland die UN-Behindertenrechtskonvention. Sie verlangt z. B. barrierefreie Zugänge und gemeinsames Lernen.",
   "inklusiv = einschließend")
match("Ordne die Begriffe Exklusion, Integration und Inklusion zu.",
      [["Exklusion", "Menschen werden ausgeschlossen."], ["Integration", "Menschen werden in eine bestehende Gruppe eingegliedert."],
       ["Inklusion", "Die Gemeinschaft ist von vornherein so gestaltet, dass alle dazugehören."]],
      "Inklusion verändert nicht den Einzelnen, sondern die Gesellschaft, z. B. durch Rampen, Gebärdensprache oder leichte Sprache.",
      "ex = heraus, in = hinein")
mc("Was versteht man unter Generationengerechtigkeit beim Thema Rente (Generationenvertrag)?",
   ["Die heute Erwerbstätigen zahlen die Renten der Älteren und erwarten, später selbst von den Jüngeren versorgt zu werden.",
    "Jede Generation spart ihr Geld in einem Tresor.", "Rentner müssen weiterarbeiten.", "Kinder zahlen die Rente ihrer eigenen Eltern direkt."], 0,
   "Weil es immer mehr Ältere und weniger Junge gibt, stellt sich die Frage, wie die Lasten gerecht verteilt werden.", "Junge zahlen für Alte.")
mc("Was entschied das Bundesverfassungsgericht 2021 in seinem Beschluss zum Klimaschutzgesetz?",
   ["Der Staat darf die Lasten der CO2-Minderung nicht einseitig in die Zukunft verschieben, weil das die Freiheit der jungen Generation gefährdet.",
    "Klimaschutz ist unwichtig.", "Nur Unternehmen müssen das Klima schützen.", "Das Klimaschutzgesetz wurde ganz abgeschafft."], 0,
   "Das Gericht sprach von der Freiheit künftiger Generationen. Der Gesetzgeber musste das Gesetz nachbessern.", "Es ging um die Zukunft junger Menschen.")
mc("Was beschreibt die „Tragik der Allmende“?", ["Wenn ein gemeinsames Gut allen frei zur Verfügung steht, wird es leicht übernutzt, weil jeder nur an seinen Vorteil denkt.",
   "eine griechische Tragödie", "ein Gesetz gegen Weiden", "das Pflanzen von Mandelbäumen"], 0,
   "Beispiel: Jeder Fischer fängt so viel er kann, bis der See leer ist. Der Ökologe Garrett Hardin beschrieb das Problem 1968.",
   "Allmende = Gemeindeweide, die allen gehört.")
multi("Welche Güter sind heute „globale Allmenden“, die übernutzt werden können?", ["die Atmosphäre und das Klima", "die Fischbestände der Weltmeere",
      "das Grundwasser", "mein eigenes Fahrrad", "ein privater Garten"], [0, 1, 2],
      "Für solche Gemeingüter braucht es gemeinsame Regeln und Selbstbeschränkung, sonst verlieren alle.", "Was gehört niemandem allein?")
mc("Was ist mit einer „Ethik der vernünftigen Selbstbeschränkung“ gemeint?",
   ["freiwillig auf manches verzichten, weil man einsieht, dass grenzenloser Verbrauch allen schadet, auch einem selbst",
    "auf alles verzichten und nichts mehr besitzen", "sich von anderen begrenzen lassen", "nur an sich selbst denken"], 0,
   "Der Lehrplan betont: Selbstbeschränkung liegt im eigenen Interesse wie im Interesse der Allgemeinheit. Sie ist eine Frage der Vernunft, nicht des Zwangs.",
   "Vernünftig = mit Einsicht, nicht aus Zwang.")
mc("Was ist ein „Trittbrettfahrer“ in der Ethik?", ["jemand, der von einem Gemeingut profitiert, ohne selbst etwas beizutragen",
   "jemand, der Bus fährt", "ein Schaffner", "ein Fahrradkurier"], 0,
   "Beispiel: Alle sollen Energie sparen, einer nicht, weil es ja auf ihn nicht ankommt. Wenn alle so denken, scheitert das Ziel.",
   "Er fährt mit, ohne zu zahlen.")
tf("Selbstbeschränkung beim Ressourcenverbrauch ist nur dann sinnvoll, wenn alle anderen Länder schon damit begonnen haben.", False,
   "Falsch. Wer wartet, bis alle anderen anfangen, macht sich selbst zum Trittbrettfahrer. Kant würde fragen: Kann ich wollen, dass alle so denken?",
   "Was wäre, wenn alle so dächten?")
mc("Welche Haltung zur Vielfalt von Lebensentwürfen entspricht dem Grundgesetz?",
   ["Jeder darf sein Leben nach eigenen Vorstellungen gestalten, solange er die Rechte anderer nicht verletzt.", "Alle müssen gleich leben.",
    "Nur traditionelle Lebensformen sind erlaubt.", "Der Staat bestimmt den Beruf."], 0,
   "Artikel 2 garantiert die freie Entfaltung der Persönlichkeit. Ihre Grenze sind die Rechte anderer und die verfassungsmäßige Ordnung.",
   "Freie Entfaltung der Persönlichkeit.")
match("Ordne die Lebensentwürfe einem Beispiel zu.",
      [["Patchworkfamilie", "Lea lebt mit ihrer Mutter, deren Partner und dessen Sohn zusammen."],
       ["Alleinerziehende Familie", "Ben lebt mit seinem Vater allein."], ["Großfamilie", "Mia lebt mit Eltern, Geschwistern und Großeltern unter einem Dach."]],
      "Familie ist heute vielfältig. Entscheidend für Kinder ist vor allem, dass sie Zuwendung und Verlässlichkeit erfahren.", "Patchwork = Flickenteppich")
tf("Seit 2017 können in Deutschland auch gleichgeschlechtliche Paare eine Ehe schließen.", True,
   "Richtig. Der Bundestag hat das 2017 beschlossen. Die Vielfalt der Lebensformen wird damit auch rechtlich anerkannt.")
mc("Was ist Pluralismus?", ["das Nebeneinander verschiedener Meinungen, Lebensweisen und Weltanschauungen, die sich gegenseitig respektieren",
   "die Herrschaft einer einzigen Meinung", "ein mathematisches Verfahren", "eine Pluralform in der Grammatik"], 0,
   "Eine pluralistische Gesellschaft braucht gemeinsame Grundregeln, damit Verschiedenheit friedlich bleibt, vor allem die Menschenrechte.",
   "plural = mehrere")
mc("Was bedeutet der Begriff „Speziesismus“, den Kritiker der Tiernutzung verwenden?",
   ["die Bevorzugung der Interessen von Menschen gegenüber gleichartigen Interessen von Tieren allein wegen der Artzugehörigkeit",
    "die Liebe zu Gewürzen", "die Lehre von den Tierarten", "ein Wort für Tierschutzgesetz"], 0,
   "Der Begriff wurde 1970 geprägt und durch Peter Singer bekannt. Er vergleicht diese Bevorzugung mit Rassismus, was umstritten ist.",
   "Spezies = Art")
cloze("Das Tierschutzgesetz spricht vom Tier als ___geschöpf, für dessen Leben und Wohlbefinden der Mensch Verantwortung trägt.", [["Mit"]],
      "Der Begriff macht deutlich: Tiere sind keine Sachen, sondern Lebewesen mit eigenen Bedürfnissen.", "Wie Mitmensch, nur für Tiere.")
multi("Welche Fragen der Gerechtigkeit stellen sich gegenüber Tieren?", ["Dürfen Tiere für Versuche genutzt werden?", "Wie viel Platz brauchen Nutztiere?",
      "Dürfen Lebensräume für Straßen zerstört werden?", "Welche Farbe hat ein Zebra?", "Wie heißt das schnellste Tier?"], [0, 1, 2],
      "Gerechtigkeit gegenüber anderen Lebewesen ist ein Teil der Verantwortung in der einen Welt. Die letzten beiden sind Sachfragen.", "Zwei sind reine Wissensfragen.")
mc("Welches Beispiel zeigt Ungerechtigkeit zwischen Weltregionen beim Klimawandel?",
   ["Inselstaaten im Pazifik werden vom Meeresspiegelanstieg bedroht, obwohl sie kaum Treibhausgase ausstoßen.", "Im Winter ist es kälter als im Sommer.",
    "Manche Länder haben mehr Berge.", "In Thüringen regnet es manchmal."], 0,
   "Man spricht von Klimagerechtigkeit: Wer mehr verursacht, soll mehr Verantwortung übernehmen.", "Verursacher und Betroffene sind nicht dieselben.")
mc("Was meint das Verursacherprinzip?", ["Wer einen Schaden verursacht, soll für dessen Beseitigung aufkommen.", "Wer zuerst kommt, mahlt zuerst.",
   "Die Opfer zahlen den Schaden.", "Niemand ist verantwortlich."], 0,
   "Es ist ein Grundsatz der ausgleichenden Gerechtigkeit und wird z. B. im Umweltrecht angewandt.", "Wer verursacht, zahlt.")
order("Ordne die Schritte, um eine Gerechtigkeitsfrage zu beurteilen.", ["die Betroffenen und ihre Interessen feststellen", "das passende Verteilungsprinzip bestimmen",
      "die Lage aus der Sicht der Schwächsten prüfen", "eine begründete Entscheidung treffen"],
      "Der Perspektivwechsel zu den Schwächsten entspricht dem Gedanken von Rawls.", "Zuerst muss man wissen, wer betroffen ist.")
mc("Die Klasse plant einen Ausflug für 30 Euro. Zwei Familien können sich das nicht leisten. Welche Lösung ist am gerechtesten?",
   ["Ein Klassenfonds oder Förderverein übernimmt den Betrag diskret, damit alle mitfahren können.", "Die beiden Kinder bleiben zu Hause.",
    "Der Ausflug wird ohne Rücksprache abgesagt.", "Die Namen der Familien werden vor der Klasse genannt."], 0,
   "Teilhabe für alle, ohne jemanden bloßzustellen: So verbinden sich Bedarfsgerechtigkeit und Achtung der Würde.", "Teilhabe und Würde.")
tf("Gleichbehandlung ist immer gerecht.", False,
   "Falsch. Wer Ungleiche gleich behandelt, kann Ungerechtigkeit verstärken. Aristoteles sagte: Gleiches gleich, Ungleiches ungleich behandeln.",
   "Denke an die Kinder am Zaun.")
mc("Welche Aussage über den Zusammenhang von Freiheit und Gerechtigkeit ist am überzeugendsten?",
   ["Freiheit braucht Gerechtigkeit, weil Menschen ohne Grundgüter wie Bildung oder Gesundheit ihre Freiheit kaum nutzen können.",
    "Freiheit und Gerechtigkeit haben nichts miteinander zu tun.", "Gerechtigkeit schafft man nur durch Abschaffen aller Freiheiten.",
    "Freiheit gibt es nur für Reiche."], 0,
   "Rawls und andere sehen beide Werte als zusammengehörig. Wie sie ausbalanciert werden, wird politisch unterschiedlich beantwortet.",
   "Was nützt Reisefreiheit ohne Geld für die Fahrkarte?")
cloze("Rawls nennt sein Gedankenexperiment den ___ des Nichtwissens. Gerechtigkeit versteht er als ___.", [["Schleier"], ["Fairness"]],
      "Fair sind Regeln, denen man zustimmen könnte, ohne die eigene Position zu kennen.", "Ein Stoff, der etwas verdeckt.")
short("Wie heißt die Figur mit Augenbinde, Waage und Schwert, die die Gerechtigkeit verkörpert?", ["Justitia", "Iustitia", "Justizia"],
      "Justitia ist die römische Göttin der Gerechtigkeit. Von ihr kommt das Wort Justiz.", "Davon kommt das Wort Justiz.")
mc("Was meint Rawls mit „Grundgütern“?", ["Dinge, die jeder Mensch für fast jeden Lebensplan braucht, z. B. Rechte, Freiheiten, Chancen, Einkommen und Selbstachtung",
   "Grundstücke und Häuser", "Lebensmittel aus dem Supermarkt", "Güter, die nur Reiche besitzen"], 0,
   "Weil man hinter dem Schleier des Nichtwissens seine Lebenspläne nicht kennt, verteilt man das, was alle brauchen, egal was sie vorhaben.",
   "Was braucht jeder, egal was er vorhat?")
mc("Was bedeutet soziale Teilhabe?", ["die Möglichkeit, am gesellschaftlichen Leben teilzunehmen, z. B. an Bildung, Kultur, Sport und Vereinen",
   "einen Kuchen teilen", "Aktien besitzen", "in einer Partei sein"], 0,
   "In Deutschland gibt es z. B. das Bildungs- und Teilhabepaket: Familien mit wenig Geld erhalten Unterstützung für Klassenfahrten, Mittagessen oder Vereinsbeiträge.",
   "teilhaben = dabei sein können")
tf("Kinderarbeit ist heute weltweit vollständig abgeschafft.", False,
   "Falsch. Nach Schätzungen der Internationalen Arbeitsorganisation arbeiten weltweit noch weit über 100 Millionen Kinder, viele unter gefährlichen Bedingungen.",
   "Denke an Fairtrade-Siegel.")
mc("Warum ist der Zugang zu sauberem Wasser eine Frage der Gerechtigkeit?",
   ["Viele Millionen Menschen haben kein sicheres Trinkwasser; die Vereinten Nationen erkannten 2010 ein Menschenrecht auf Wasser an.",
    "Weil Wasser überall gleich viel kostet.", "Weil Wasser unbegrenzt vorhanden ist.", "Weil nur Tiere Wasser brauchen."], 0,
   "Wasser ist lebensnotwendig. Wer es verschmutzt oder übernutzt, nimmt anderen Lebenschancen.", "Ohne Wasser kein Leben.")
match("Der Lehrplan nennt vier Bereiche der Gerechtigkeit in der einen Welt. Ordne jedem ein Beispiel zu.",
      [["Gerechtigkeit zwischen Generationen", "Wir hinterlassen keine Schulden und Schäden, die künftige Menschen tragen müssen."],
       ["Teilhabe an Gütern und Chancen", "Alle Kinder können unabhängig vom Einkommen der Eltern an der Klassenfahrt teilnehmen."],
       ["Vielfalt von Lebensentwürfen", "Unterschiedliche Familienformen werden respektiert."],
       ["Gerechtigkeit gegenüber anderen Lebewesen", "Nutztiere bekommen genug Platz und Auslauf."]],
      "Gerechtigkeit betrifft also nicht nur Menschen von heute, sondern auch künftige Menschen und Tiere.", "Zeit, Güter, Lebensformen, Tiere")
free("Stell dir vor, du müsstest hinter dem Schleier des Nichtwissens eine Regel für die Verteilung von Taschengeld in einer Familie mit drei Kindern festlegen. Welche Regel würdest du wählen und warum?",
     "Ich würde eine Regel wählen, bei der jedes Kind einen Grundbetrag bekommt und ältere Kinder etwas mehr, weil sie mehr Ausgaben haben. "
     "Da ich nicht weiß, ob ich das jüngste oder älteste Kind bin, sollte die Regel für alle fair sein.",
     ["Eine Regel ist formuliert.", "Der Schleier des Nichtwissens wird richtig angewandt.", "Die Wahl ist begründet."])
free("Welchen Beitrag zu mehr Gerechtigkeit in der einen Welt kannst du selbst leisten? Nenne zwei Möglichkeiten und begründe ihre Wirkung.",
     "Ich kann beim Einkauf auf fair gehandelte Produkte achten, damit Erzeuger gerecht bezahlt werden. Außerdem kann ich Kleidung länger "
     "tragen oder gebraucht kaufen, weil das Ressourcen spart, die auch anderen Menschen und künftigen Generationen zustehen.",
     ["Zwei Möglichkeiten sind genannt.", "Die Wirkung wird begründet.", "Ein Bezug zur globalen Gerechtigkeit ist erkennbar."])

# ------------------------------------------------------------------ Erkenntnistheorie (11/12)
TOPICS.append({"id": "erkenntnis", "name": "Was kann ich wissen? Erkenntnistheorie", "grade": "11/12"})
topic("erkenntnis")
mc("Womit beschäftigt sich die Erkenntnistheorie?", ["mit der Frage, was und wie wir erkennen können und wo die Grenzen des Wissens liegen", "mit der Frage, wie man richtig handelt", "mit der Entstehung des Universums", "mit der Gestaltung von Kunstwerken"], 0,
   "Die Erkenntnistheorie fragt nach Quellen, Möglichkeiten und Grenzen menschlichen Wissens. Sie gehört zur Frage „Was kann ich wissen?“ von Kant.", "Es geht um Wissen, nicht um Handeln.")
short("Wie lautet die erste der vier Fragen Kants, mit der sich die Erkenntnistheorie beschäftigt?", ["Was kann ich wissen?", "Was kann ich wissen"],
      "Kant fasste die Philosophie in vier Fragen: Was kann ich wissen? Was soll ich tun? Was darf ich hoffen? Was ist der Mensch?", "Die vier Fragen beginnen mit „Was ...“.")
mc("Welche Auffassung vertritt der Rationalismus?", ["Die Vernunft ist die wichtigste Quelle sicherer Erkenntnis.", "Nur Sinneserfahrung führt zu Wissen.", "Wissen ist grundsätzlich unmöglich.", "Wahr ist, was nützlich ist."], 0,
   "Rationalisten wie Descartes halten das Denken für verlässlicher als die Sinne, weil uns die Sinne täuschen können.", "ratio = Vernunft")
mc("Welche Auffassung vertritt der Empirismus?", ["Alle Erkenntnis stammt letztlich aus der Erfahrung.", "Die Vernunft kennt angeborene Wahrheiten.", "Die Welt ist nur ein Traum.", "Wissen kommt allein von Autoritäten."], 0,
   "Empiristen wie Locke und Hume gehen davon aus, dass der Geist zu Beginn wie ein unbeschriebenes Blatt ist und alles aus Erfahrung lernt.", "empeiria = Erfahrung")
match("Ordne die Denker ihrer Richtung zu.", [["René Descartes", "Rationalismus"], ["John Locke", "Empirismus"], ["David Hume", "Skeptischer Empirismus"], ["Immanuel Kant", "Kritische Philosophie"]],
      "Kant versuchte, Rationalismus und Empirismus zu verbinden.", "Kant steht dazwischen.")
cloze("Descartes zweifelte an allem, was bezweifelt werden kann. Nur eines blieb sicher: ___ ergo ___.", [["Cogito", "Ich denke"], ["sum", "ich bin"]],
      "Der Satz „Ich denke, also bin ich“ (cogito, ergo sum) war für Descartes der feste Punkt, auf dem er sein Wissen aufbauen wollte.", "Der berühmteste Satz von Descartes.")
mc("Was versteht Descartes unter dem „methodischen Zweifel“?", ["Er zweifelt bewusst an allem, um das wirklich Sichere zu finden.", "Er glaubt grundsätzlich nichts.", "Er zweifelt nur an der Religion.", "Er misstraut nur anderen Menschen."], 0,
   "Der Zweifel ist bei Descartes kein Ziel, sondern ein Werkzeug: Was auch dem stärksten Zweifel standhält, ist sicher.", "Zweifel als Methode, nicht als Endpunkt.")
mc("Welches Gedankenexperiment nutzt Descartes, um die Sinne in Frage zu stellen?", ["den „täuschenden Geist“ (genius malignus)", "den Schleier des Nichtwissens", "das Gefangenendilemma", "das Trolley-Problem"], 0,
   "Descartes stellt sich einen mächtigen Geist vor, der ihn ständig täuscht. Selbst dann müsste er existieren, um getäuscht zu werden.", "Ein böser Geist.")
tf("Nach Descartes kann ich sicher sein, dass ich existiere, solange ich denke.", True,
   "Richtig. Selbst wenn alles andere Täuschung wäre, bliebe die Tatsache, dass ich zweifle und damit denke.", "Wer zweifelt, denkt.")
mc("Wie nennt man eine Erkenntnis, die unabhängig von Erfahrung allein durch Denken gewonnen wird?", ["a priori", "a posteriori", "intuitiv", "empirisch"], 0,
   "A priori heißt „von vornherein“: Der Satz „2 + 3 = 5“ braucht keine Messung. A posteriori („im Nachhinein“) ist Erkenntnis aus Erfahrung.", "priori = früher")
mc("Welche Aussage ist ein Beispiel für Erkenntnis a posteriori?", ["Der Teich vor der Schule ist heute zugefroren.", "Alle Junggesellen sind unverheiratet.", "Ein Dreieck hat drei Ecken.", "7 + 5 = 12"], 0,
   "Dass der Teich zugefroren ist, muss man beobachten. Die anderen drei Sätze sind durch Denken und Definition sicher.", "Was musst du nachschauen?")
match("Ordne die Fachbegriffe der Erkenntnistheorie zu.", [["a priori", "unabhängig von Erfahrung"], ["a posteriori", "aus Erfahrung gewonnen"], ["analytisches Urteil", "das Prädikat steckt schon im Subjekt"], ["synthetisches Urteil", "es kommt neue Information hinzu"]],
      "Kant unterscheidet Urteile nach Herkunft (a priori/a posteriori) und nach Inhalt (analytisch/synthetisch).", "analytisch = auflösen, synthetisch = zusammensetzen")
mc("Welches Urteil ist analytisch?", ["Alle Junggesellen sind unverheiratet.", "Das Wasser im See hat 18 Grad.", "Jonas ist größer als Lea.", "Die Sonne scheint heute."], 0,
   "Im Begriff „Junggeselle“ ist „unverheiratet“ bereits enthalten. Man erfährt nichts Neues über die Welt.", "Steckt das Prädikat schon im Wort?")
mc("Was meint Kant mit seinem Satz „Gedanken ohne Inhalt sind leer, Anschauungen ohne Begriffe sind blind“?", ["Erkenntnis braucht sowohl Sinneserfahrung als auch Verstandesbegriffe.", "Nur Denken zählt.", "Nur Sehen zählt.", "Begriffe sind überflüssig."], 0,
   "Für Kant entsteht Erkenntnis erst, wenn Sinneseindrücke (Anschauung) durch den Verstand mit Begriffen geordnet werden.", "Beides ist nötig.")
mc("Was ist mit dem „Ding an sich“ bei Kant gemeint?", ["die Dinge, wie sie unabhängig von unserer Wahrnehmung sind", "ein besonders schönes Ding", "ein Gegenstand im Museum", "die Summe aller Erfahrungen"], 0,
   "Nach Kant erkennen wir nur Erscheinungen, also die Dinge, wie sie uns durch unsere Sinne und unser Denken erscheinen, nicht wie sie an sich sind.", "Erscheinung und Ding an sich unterscheiden.")
cloze("Nach Kant erkennen wir die Welt nur, wie sie uns ___ , nicht wie sie an sich ist. Die Formen der Anschauung sind ___ und Zeit.", [["erscheint"], ["Raum"]],
      "Raum und Zeit sind für Kant keine Dinge in der Welt, sondern Formen, in denen unser Geist Erfahrungen ordnet.", "Zwei Grundformen unserer Anschauung.")
mc("Was versteht man unter Skeptizismus?", ["die Haltung, die Möglichkeit sicheren Wissens anzuzweifeln", "den Glauben an eine höhere Macht", "die Überzeugung, alles sei messbar", "die Ablehnung jeder Moral"], 0,
   "Skeptiker prüfen Behauptungen kritisch. Ein radikaler Skeptiker hält sicheres Wissen für unmöglich, ein methodischer nutzt den Zweifel zur Prüfung.", "skeptesthai = prüfen, untersuchen")
mc("Wie erklärt David Hume den Satz „Ursache und Wirkung“?", ["Wir beobachten nur, dass auf A immer B folgt, und gewöhnen uns daran, eine notwendige Verbindung zu erwarten.", "Er hält die Kausalität für beweisbar.", "Er hält sie für ein Gesetz Gottes.", "Er leugnet, dass sich Dinge ändern."], 0,
   "Nach Hume sehen wir Ursachen nie direkt, sondern nur regelmäßige Abfolgen. Dass die Sonne morgen aufgeht, beruht auf Gewohnheit, nicht auf Beweis.", "Gewohnheit statt Beweis.")
short("Wie nennt man das Problem, dass aus vielen einzelnen Beobachtungen nie sicher auf ein allgemeines Gesetz geschlossen werden kann?", ["Induktionsproblem", "das Induktionsproblem", "Problem der Induktion"],
      "Auch wenn man tausend weiße Schwäne sieht, folgt daraus nicht sicher, dass alle Schwäne weiß sind. Dieses Problem beschrieb Hume.", "Schluss vom Einzelnen auf das Allgemeine.")
mc("Welches Beispiel passt zur Induktion?", ["Aus vielen beobachteten weißen Schwänen wird gefolgert: Alle Schwäne sind weiß.", "Aus „Alle Menschen sind sterblich“ und „Mia ist ein Mensch“ folgt „Mia ist sterblich“.", "Man rät einfach.", "Man liest es in einem Buch."], 0,
   "Induktion schließt vom Besonderen auf das Allgemeine. Der zweite Schluss ist eine Deduktion (vom Allgemeinen auf das Besondere).", "Vom Einzelfall zur Regel.")
mc("Was kennzeichnet einen deduktiven Schluss?", ["Wenn die Prämissen wahr sind, ist die Folgerung zwingend wahr.", "Er beruht nur auf Wahrscheinlichkeit.", "Er geht vom Einzelfall zur Regel.", "Er ist immer falsch."], 0,
   "Ein gültiger deduktiver Schluss erweitert allerdings kein Wissen über das hinaus, was schon in den Prämissen steckt.", "de-ducere = herleiten")
mc("Welche These vertritt Karl Popper zur Naturwissenschaft?", ["Theorien lassen sich nicht endgültig beweisen, aber durch Beobachtungen widerlegen (falsifizieren).", "Theorien sind bewiesen, sobald sie oft bestätigt wurden.", "Wissenschaft braucht keine Beobachtung.", "Alle Theorien sind gleich gut."], 0,
   "Poppers Kritischer Rationalismus: Gute Theorien sind so formuliert, dass sie scheitern könnten. Bewährt ist eine Theorie, die strengen Prüfungen standhält.", "Widerlegen statt beweisen.")
short("Wie heißt das Prüfverfahren, bei dem man versucht, eine Theorie durch Gegenbeispiele zu widerlegen?", ["Falsifikation", "Falsifizierung", "Falsifizieren", "falsifizieren"],
      "Ein einziges schwarzes Schwan-Exemplar falsifiziert die Aussage „Alle Schwäne sind weiß“.", "Das Gegenteil von verifizieren.")
tf("Nach Popper kann man eine allgemeine Theorie durch endlich viele Bestätigungen endgültig beweisen.", False,
   "Falsch. Nach Popper kann man Theorien nur vorläufig bewähren, aber nie endgültig beweisen. Eine einzige Gegenbeobachtung kann sie widerlegen.", "Denke an den schwarzen Schwan.")
mc("Welche Aussage ist falsifizierbar?", ["Wasser kocht auf Meereshöhe bei 100 Grad Celsius.", "Irgendwo im Universum gibt es unsichtbare Wesen, die man nie nachweisen kann.", "Es gibt Schicksal.", "Alles ist so, wie es sein soll."], 0,
   "Falsifizierbar ist nur, was durch Beobachtung widerlegt werden könnte. Bei den anderen Aussagen wäre nie ein widerlegendes Ergebnis denkbar.", "Könnte man sie testen und widerlegen?")
mc("Was bedeutet der Begriff „Konstruktivismus“ in der Erkenntnistheorie?", ["Wirklichkeit, wie wir sie erleben, wird vom erkennenden Subjekt aktiv mitgestaltet.", "Man baut Häuser nach Plan.", "Es gibt nur objektive Fakten.", "Erkenntnis ist angeboren."], 0,
   "Konstruktivisten betonen, dass Wahrnehmung kein Abbild ist, sondern vom Gehirn aufgebaut wird. Das schließt nicht aus, dass es eine Außenwelt gibt.", "Wahrnehmung ist ein aktiver Vorgang.")
mc("Welches Phänomen zeigt, dass Wahrnehmung nicht einfach ein Abbild der Wirklichkeit ist?", ["optische Täuschungen", "der Sonnenaufgang", "Hunger", "Müdigkeit"], 0,
   "Bei Kippbildern oder der Müller-Lyer-Täuschung sehen wir etwas, das objektiv nicht so ist. Das Gehirn interpretiert Reize.", "Zwei gleich lange Linien wirken verschieden lang.")
mc("Welches Bild entwirft Platon im Höhlengleichnis, um Erkenntnis zu erklären?", ["Gefangene halten Schatten an der Wand für die Wirklichkeit, bis einer die Welt draußen sieht.", "Eine Familie wohnt in einer Berghöhle.", "Eine Reise zum Mond.", "Ein Streit um Besitz."], 0,
   "Platon will zeigen, dass Menschen im Alltag oft nur Abbilder erkennen und der Weg zur wahren Erkenntnis ein Aufstieg durch Lernen und Denken ist.", "Schatten an der Wand.")
mc("Wofür steht im Höhlengleichnis das Sonnenlicht draußen?", ["für die Idee des Guten, die höchste Erkenntnis", "für die Gefahr", "für das Fernsehen", "für das Vergessen"], 0,
   "Die Sonne steht bei Platon für die Idee des Guten, die alles andere erst erkennbar macht.", "Höchste Erkenntnis.")
order("Ordne den Weg des Gefangenen im Höhlengleichnis.", ["Gefangene sehen nur Schatten an der Wand", "einer wird befreit und sieht das Feuer", "er tritt hinaus ans Sonnenlicht", "er kehrt zurück und will den anderen davon erzählen"],
      "Platon beschreibt den Aufstieg als mühsamen Prozess. Wer zurückkehrt, wird von den anderen oft nicht verstanden.", "Beginne mit der Fesselung.")
mc("Welche Position vertritt der Realismus in der Erkenntnistheorie?", ["Es gibt eine vom Betrachter unabhängige Wirklichkeit, die wir zumindest teilweise erkennen können.", "Nur Gedanken existieren.", "Alles ist Meinung.", "Es gibt keine Wahrheit."], 0,
   "Realisten gehen davon aus, dass die Welt auch dann existiert, wenn niemand sie wahrnimmt. Das Gegenstück ist z. B. der Idealismus.", "Real = wirklich.")
match("Ordne die Position der Kernaussage zu.", [["Realismus", "Die Welt existiert unabhängig von unserem Geist."], ["Idealismus", "Wirklichkeit ist wesentlich geistig oder vom Geist geprägt."], ["Skeptizismus", "Sicheres Wissen ist fraglich."], ["Pragmatismus", "Wahr ist, was sich in der Praxis bewährt."]],
      "Jede Position beantwortet die Frage nach dem Verhältnis von Geist und Wirklichkeit anders.", "Vier Haltungen zu Wirklichkeit und Wahrheit.")
mc("Wer sagte: „Ich weiß, dass ich nichts weiß“ (nach Platons Darstellung)?", ["Sokrates", "Aristoteles", "Kant", "Nietzsche"], 0,
   "Sokrates meinte damit, dass er sich seiner Unwissenheit bewusst ist. Das gilt als Beginn des philosophischen Fragens.", "Der Lehrer Platons.")
tf("Wenn man eine Allaussage („Alle X sind Y“) prüft: Ein einziges Gegenbeispiel genügt, um sie zu widerlegen.", True,
   "Richtig. Allaussagen lassen sich durch einen Gegenfall widerlegen, aber nie durch noch so viele Bestätigungen endgültig beweisen.", "Ein schwarzer Schwan genügt.")
cloze("Das Gehirn ___ Reize aus der Umwelt und erzeugt daraus ein Bild der Welt. Dieses Bild nennt man ___ .", [["verarbeitet", "interpretiert"], ["Wahrnehmung"]],
      "Wahrnehmung ist kein Foto der Wirklichkeit, sondern eine Leistung des Gehirns auf Grundlage von Sinnesreizen.", "Sinneseindrücke werden verarbeitet.")
mc("Wie nennt man die Haltung, ein Urteil bewusst zurückzuhalten, solange die Gründe nicht ausreichen?", ["Urteilsenthaltung (Epoché)", "Voreingenommenheit", "Gewohnheit", "Intuition"], 0,
   "Die antiken Skeptiker empfahlen, bei unklarer Lage kein Urteil zu fällen und so zu innerer Ruhe zu finden.", "Zurückhalten.")
mc("Was ist ein Beispiel für einen Zirkelschluss?", ["„Die Zeitung hat recht, denn sie schreibt, dass sie immer recht hat.“", "„Es regnet, also ist die Straße nass.“", "„Alle Vögel haben Federn, Pinguine sind Vögel, also haben sie Federn.“", "„Ich habe Hunger, also esse ich.“"], 0,
   "Beim Zirkelschluss wird das, was bewiesen werden soll, schon vorausgesetzt.", "Die Behauptung begründet sich selbst.")
mc("Was ist mit „Intersubjektivität“ gemeint?", ["Aussagen, die von mehreren Personen unabhängig nachprüfbar sind", "ein sehr persönliches Gefühl", "eine Lüge", "ein Geheimnis"], 0,
   "Wissenschaftliche Ergebnisse sollen nachprüfbar sein, nicht nur für eine Person gelten. Das macht sie belastbarer als bloße Meinung.", "Von mehreren überprüfbar.")
tf("Ein Wissensanspruch gilt in der Philosophie klassisch als begründet, wenn er wahr, geglaubt und gut begründet ist.", True,
   "Richtig. Diese Definition von Wissen als „wahre, gerechtfertigte Überzeugung“ geht auf Platon zurück und wird bis heute diskutiert.", "Drei Bedingungen.")
short("Welcher Philosoph schrieb die „Kritik der reinen Vernunft“?", ["Immanuel Kant", "Kant"],
      "Die „Kritik der reinen Vernunft“ (1781) ist Kants Hauptwerk der Erkenntnistheorie. Er untersucht darin Möglichkeiten und Grenzen der Vernunft.", "Aufklärer aus Königsberg.")
short("Wie nennt Kant die Epoche, in der Menschen den Mut haben sollen, sich ihres eigenen Verstandes zu bedienen?", ["Aufklärung", "die Aufklärung"],
      "Kant schrieb 1784: „Aufklärung ist der Ausgang des Menschen aus seiner selbstverschuldeten Unmündigkeit.“", "Sapere aude!")
mc("Was bedeutet „Sapere aude!“, das Motto der Aufklärung?", ["Wage zu wissen! Habe Mut, dich deines eigenen Verstandes zu bedienen.", "Glaube und gehorche!", "Schweige und lerne!", "Folge der Mehrheit!"], 0,
   "Kant übernahm den lateinischen Spruch als Wahlspruch der Aufklärung.", "Wage zu wissen.")
mc("Warum ist die Aussage „Ich habe es selbst gesehen“ als Beweis nicht immer ausreichend?", ["Wahrnehmung und Erinnerung können täuschen.", "Weil Sehen verboten ist.", "Weil nur Messgeräte sehen können.", "Weil alle Menschen lügen."], 0,
   "Augenzeugen irren sich häufiger, als man denkt. Deshalb prüft man Aussagen möglichst mit mehreren Quellen und Methoden.", "Auch Zeugen können sich irren.")
multi("Welche Quellen von Erkenntnis nennt die Erkenntnistheorie?", ["Sinneswahrnehmung", "Vernunft und logisches Denken", "Zeugnis anderer (Überlieferung)", "Zufälliges Raten", "Würfeln"], [0, 1, 2],
      "Wahrnehmung, Vernunft und das Zeugnis anderer sind klassische Wissensquellen. Raten und Würfeln begründen kein Wissen.", "Drei sind seriöse Quellen.")
multi("Welche Aussagen gehören zur Erkenntnistheorie Kants?", ["Wir erkennen Erscheinungen, nicht Dinge an sich.", "Raum und Zeit sind Formen unserer Anschauung.", "Erkenntnis braucht Anschauung und Begriffe.", "Erkenntnis ist nur durch Zufall möglich.", "Es gibt keine Erfahrung."], [0, 1, 2],
      "Kant nennt seine Philosophie kritisch, weil er die Grenzen der Vernunft untersucht.", "Drei sind kantisch.")
order("Ordne die Schritte des naturwissenschaftlichen Erkenntnisweges nach Popper.", ["ein Problem oder eine Frage stellen", "eine Hypothese aufstellen", "eine überprüfbare Folgerung ableiten und testen", "die Hypothese beibehalten oder verwerfen"],
      "Popper beschreibt Wissenschaft als Kreislauf aus Vermutung und Widerlegungsversuch.", "Am Anfang steht ein Problem.")
free("Nenne ein Beispiel aus deinem Alltag, bei dem du dich auf deine Wahrnehmung verlassen hast und getäuscht wurdest. Was folgt daraus für den Umgang mit eigenen Eindrücken?",
     "Ich war sicher, auf dem Bahnsteig meinen Zug gesehen zu haben, doch es war ein anderer. Daraus folgt für mich: Eindrücke sind wichtig, aber ich sollte sie bei wichtigen Entscheidungen noch einmal prüfen, z. B. mit einem Blick auf die Anzeige.",
     ["Ein konkretes Beispiel wird genannt.", "Es wird erklärt, warum die Wahrnehmung täuschen kann.", "Eine Folgerung für das eigene Verhalten wird gezogen."])
free("Descartes meint, wir sollten alles bezweifeln, um sicheres Wissen zu finden. Ist ein solcher Zweifel im Alltag sinnvoll? Begründe deine Meinung.",
     "Ich halte methodischen Zweifel für sinnvoll, wenn es um wichtige Aussagen geht, etwa bei Nachrichten im Netz. Im Alltag kann man aber nicht alles bezweifeln, sonst käme man nicht zum Handeln. Man sollte also gezielt zweifeln.",
     ["Eine Position ist erkennbar.", "Die Begründung bezieht sich auf Descartes oder auf Beispiele.", "Vor- und Nachteile des Zweifels werden bedacht."])

# ------------------------------------------------------------------ Wahrheit, Argumentation, Wissenschaft (11/12)
TOPICS.append({"id": "argumentation", "name": "Wahrheit, Argumentation und Wissenschaftskritik", "grade": "11/12"})
topic("argumentation")
mc("Woraus besteht ein Argument mindestens?", ["aus einer Behauptung (These) und mindestens einer Begründung (Prämisse)", "nur aus einer lauten Behauptung", "aus einem Gefühl", "aus einer Frage"], 0,
   "Ein Argument stützt eine Behauptung durch Gründe. Eine bloße Behauptung ohne Begründung ist noch kein Argument.", "These und Gründe.")
cloze("Eine ___ ist die Aussage, die man begründen will. Die ___ sind die Gründe, aus denen sie folgen soll.", [["These", "Behauptung", "Konklusion"], ["Prämissen", "Argumente", "Begründungen"]],
      "Bei Argumentationsanalysen unterscheidet man die Konklusion (Schlussfolgerung) von den Prämissen (Voraussetzungen).", "Gründe nennt man auch Prämissen.")
short("Wie nennt man die Aussage, die aus den Prämissen eines Arguments folgen soll?", ["Konklusion", "die Konklusion", "Schlussfolgerung", "Folgerung"],
      "In „Alle Menschen sind sterblich. Mia ist ein Mensch. Also ist Mia sterblich.“ ist der letzte Satz die Konklusion.", "Das Ergebnis des Schlusses.")
mc("Ein Argument ist logisch gültig (valide), wenn ...", ["die Konklusion zwingend folgt, falls alle Prämissen wahr sind", "die Konklusion wahr ist", "viele Menschen zustimmen", "es kurz ist"], 0,
   "Gültigkeit betrifft nur die Form des Schlusses. Ein gültiger Schluss mit falscher Prämisse führt trotzdem nicht zu einer sicher wahren Konklusion.", "Es geht um die Form des Schlusses.")
mc("Wann ist ein Argument „stichhaltig“ (sound)?", ["wenn es gültig ist und alle Prämissen wahr sind", "wenn es spannend klingt", "wenn es von einer Autorität stammt", "wenn es in einem Buch steht"], 0,
   "Stichhaltig ist ein Argument, wenn Form und Inhalt stimmen: gültiger Schluss und wahre Prämissen.", "Zwei Bedingungen.")
mc("Welcher Schluss ist gültig?", ["Alle Vögel haben Federn. Spatzen sind Vögel. Also haben Spatzen Federn.", "Manche Vögel fliegen. Pinguine sind Vögel. Also fliegen Pinguine.", "Es regnet. Also ist heute Montag.", "Jonas ist nett. Also sind alle nett."], 0,
   "Nur der erste Schluss folgt zwingend aus den Prämissen. Die anderen ziehen unzulässige Folgerungen.", "Allaussage plus Einzelfall.")
mc("Was ist ein Ad-hominem-Argument?", ["Man greift die Person statt ihres Arguments an.", "Man nennt eine Statistik.", "Man stellt eine Frage.", "Man gibt ein Beispiel."], 0,
   "„Das kann nicht stimmen, du bist doch selbst unsportlich“ sagt nichts darüber, ob die Aussage stimmt.", "ad hominem = gegen den Menschen")
mc("Welcher Satz ist ein Strohmann-Argument?", ["Man verzerrt die Position des anderen und widerlegt dann die verzerrte Version.", "Man baut ein Haus aus Stroh.", "Man stimmt zu.", "Man nennt Quellen."], 0,
   "Beim Strohmann wird eine schwache Version der gegnerischen Meinung aufgebaut, die leicht umzustoßen ist.", "Eine Puppe, die man leicht umwirft.")
mc("Was ist ein Fehlschluss des „falschen Dilemmas“?", ["Es werden nur zwei Möglichkeiten genannt, obwohl es weitere gibt.", "Es gibt keine Möglichkeit.", "Man hat drei Optionen.", "Man trifft keine Entscheidung."], 0,
   "„Entweder du bist für mich oder gegen mich“ blendet Zwischenpositionen aus.", "Entweder-oder, obwohl mehr möglich ist.")
mc("Was ist ein Autoritätsargument?", ["Eine Aussage gilt als wahr, nur weil eine bekannte Person sie vertritt.", "Eine Aussage wird durch Experiment geprüft.", "Eine Aussage wird verneint.", "Eine Aussage wird wiederholt."], 0,
   "Experten können Hinweise liefern, aber auch sie müssen ihre Behauptungen begründen können. „Es steht in der Zeitung“ ist kein Beweis.", "Jemand Bekanntes sagt es.")
match("Ordne den Fehlschluss seiner Beschreibung zu.", [["Ad hominem", "Die Person wird angegriffen statt ihrer Aussage."], ["Strohmann", "Die Gegenposition wird verzerrt dargestellt."], ["Falsches Dilemma", "Es werden nur zwei Optionen genannt."], ["Zirkelschluss", "Die Behauptung wird mit sich selbst begründet."]],
      "Fehlschlüsse klingen oft überzeugend, sind aber logisch fehlerhaft. Wer sie erkennt, kann sich besser schützen.", "Vier typische Denkfehler.")
mc("Welche Aussage ist ein „Schluss von der Mehrheit“?", ["„Das stimmt, weil alle es glauben.“", "„Das stimmt, weil ich es gemessen habe.“", "„Das stimmt, weil es logisch folgt.“", "„Das stimmt, weil es sich widerspruchsfrei ableiten lässt.“"], 0,
   "Dass viele etwas glauben, macht es nicht wahr. Früher glaubten die meisten, die Erde sei eine Scheibe.", "Viele sagen es, also stimmt es?")
mc("Warum ist „Korrelation ist nicht Kausalität“ ein wichtiger Grundsatz?", ["Zwei Dinge können zusammen auftreten, ohne dass eines das andere verursacht.", "Weil Statistik immer falsch ist.", "Weil Ursachen nicht existieren.", "Weil Zahlen nichts bedeuten."], 0,
   "Beispiel: Im Sommer steigen Eisverkäufe und Badeunfälle, doch das Eis verursacht keine Unfälle; beide hängen mit der Hitze zusammen.", "Eis und Badeunfälle im Sommer.")
tf("Wenn zwei Ereignisse oft gemeinsam auftreten, ist das eine immer die Ursache des anderen.", False,
   "Falsch. Es kann einen dritten Faktor geben oder reiner Zufall sein.", "Denke an das Eis und die Badeunfälle.")
mc("Was bedeutet der Begriff „Verifikation“?", ["Bestätigung der Wahrheit einer Aussage durch Prüfung", "Widerlegung", "Verbot", "Erfindung"], 0,
   "Verifizieren heißt „wahr machen“. Poppers Falsifikation ist das Gegenstück: widerlegen.", "veritas = Wahrheit")
mc("Welche Wahrheitstheorie besagt, dass eine Aussage wahr ist, wenn sie mit den Tatsachen übereinstimmt?", ["Korrespondenztheorie", "Kohärenztheorie", "Konsenstheorie", "Pragmatische Theorie"], 0,
   "„Es regnet“ ist wahr, wenn es tatsächlich regnet. Dieser Gedanke geht auf Aristoteles zurück.", "Korrespondenz = Entsprechung.")
mc("Was besagt die Kohärenztheorie der Wahrheit?", ["Eine Aussage ist wahr, wenn sie widerspruchsfrei zu anderen als wahr geltenden Aussagen passt.", "Wahr ist, was alle sagen.", "Wahr ist, was nützt.", "Wahr ist, was man fühlt."], 0,
   "Kohärenz heißt Zusammenhang: Ein Netz von Aussagen muss in sich stimmig sein.", "Stimmigkeit im Ganzen.")
mc("Was besagt die Konsenstheorie der Wahrheit (Habermas)?", ["Wahr ist, worauf sich vernünftige Gesprächspartner unter fairen Bedingungen einigen würden.", "Wahr ist, was der Lehrer sagt.", "Wahr ist, was man sieht.", "Wahr ist, was man gerne hört."], 0,
   "Konsens heißt Übereinstimmung. Entscheidend sind faire Bedingungen: Alle dürfen sprechen, niemand wird gezwungen.", "Einigung unter fairen Bedingungen.")
match("Ordne die Wahrheitstheorie dem Kerngedanken zu.", [["Korrespondenztheorie", "Aussage und Tatsache stimmen überein"], ["Kohärenztheorie", "Aussage passt widerspruchsfrei ins System"], ["Konsenstheorie", "Einigung unter fairen Bedingungen"], ["Pragmatische Theorie", "Aussage bewährt sich in der Praxis"]],
      "Jede Theorie betont einen anderen Aspekt von Wahrheit.", "Vier Antworten auf „Was ist Wahrheit?“")
mc("Was ist ein typisches Merkmal der Pseudowissenschaft?", ["Sie ist nicht überprüfbar und weicht Kritik aus.", "Sie nutzt Experimente.", "Sie veröffentlicht Daten.", "Sie lässt Kritik zu."], 0,
   "Pseudowissenschaften wirken wissenschaftlich, erfüllen aber deren Standards nicht, z. B. Überprüfbarkeit und Offenheit für Widerlegung.", "Nicht prüfbar, nicht widerlegbar.")
mc("Was ist ein Beispiel für Pseudowissenschaft?", ["Astrologie, die aus Sternbildern Charakter und Zukunft vorhersagt", "Astronomie", "Physik", "Medizin"], 0,
   "Studien zeigen, dass Horoskope Vorhersagen nicht besser treffen als Zufall. Astronomie dagegen erforscht Himmelskörper mit Messungen.", "Sternzeichen und Schicksal.")
mc("Was ist der Barnum-Effekt?", ["Man hält vage, allgemeine Aussagen für treffend auf die eigene Person.", "Man hört schlecht.", "Man sieht doppelt.", "Man vergisst Namen."], 0,
   "„Du bist manchmal unsicher, aber oft stark“ passt auf fast jeden. Horoskope nutzen das aus.", "Passt auf jeden.")
mc("Was versteht man unter Bestätigungsfehler (Confirmation Bias)?", ["Man beachtet vor allem Informationen, die die eigene Meinung bestätigen.", "Man bestätigt Verträge.", "Man lernt sehr schnell.", "Man misstraut allem."], 0,
   "Das Phänomen erschwert unvoreingenommenes Urteilen, im Alltag wie in der Wissenschaft.", "Man sucht, was man schon glaubt.")
tf("Wissenschaftliche Theorien sind beliebig und deshalb nicht besser als persönliche Meinungen.", False,
   "Falsch. Wissenschaftliche Aussagen werden überprüft, veröffentlicht und von anderen kritisiert. Das macht sie belastbarer als bloße Meinungen, auch wenn sie nicht endgültig sind.", "Prüfung macht den Unterschied.")
mc("Was bedeutet „Peer-Review“ in der Wissenschaft?", ["Fachleute prüfen eine Veröffentlichung, bevor sie erscheint.", "Ein Freundesbesuch.", "Eine Umfrage.", "Ein Abschreiben."], 0,
   "Peer-Review sichert Qualität, kann aber Fehler nicht völlig ausschließen.", "peer = Gleichgestellter.")
mc("Welche Aussage über Verschwörungserzählungen trifft zu?", ["Sie erklären Ereignisse mit geheimen Plänen Mächtiger und sind meist nicht widerlegbar.", "Sie sind meist gut belegt.", "Sie sind immer wissenschaftlich.", "Sie bieten offene Prüfmöglichkeiten."], 0,
   "Jede Gegenevidenz wird als Teil der Verschwörung gedeutet. Damit kann die Behauptung nie scheitern und ist nicht falsifizierbar.", "Immer „alles gehört dazu“.")
mc("Woran erkennt man seriöse Informationsquellen eher?", ["Autor und Quelle sind genannt, Aussagen sind belegt und überprüfbar.", "Sie sind anonym und emotional.", "Sie haben viele Ausrufezeichen.", "Sie wurden oft geteilt."], 0,
   "Quellenkritik fragt: Wer sagt das? Mit welcher Absicht? Wie ist es belegt? Gibt es andere Quellen?", "Wer, was, woher?")
order("Ordne die Schritte der Quellenprüfung.", ["Herkunft und Autor der Information klären", "prüfen, welche Belege genannt werden", "die Information mit unabhängigen Quellen vergleichen", "eine begründete Einschätzung treffen"],
      "Erst wenn Quelle, Belege und Vergleich geklärt sind, ist ein Urteil sinnvoll.", "Beginne mit dem Absender.")
mc("Was beschreibt eine „Filterblase“ im Internet?", ["Nutzer sehen vor allem Inhalte, die zu ihren bisherigen Interessen und Meinungen passen.", "Ein Wasserfilter.", "Ein Sicherheitsprogramm.", "Ein Fehler im Computer."], 0,
   "Algorithmen zeigen häufig, was gut ankommt. Dadurch geraten andere Sichtweisen leicht aus dem Blick.", "Algorithmus und Interessen.")
mc("Was ist mit „Manipulation“ gemeint?", ["Beeinflussung von Menschen, ohne dass sie es merken oder durchschauen können", "ehrliche Überzeugung durch Argumente", "ein Spiel", "Streit"], 0,
   "Überzeugen setzt auf Gründe, die der andere prüfen kann. Manipulieren nutzt Täuschung, Druck oder Gefühle, um Prüfung zu umgehen.", "Verdeckte Beeinflussung.")
mc("Welcher Satz zeigt den Zusammenhang von Sprache und Denken?", ["Wer für eine Sache keine Wörter hat, kann sie nur schwer klar denken und mitteilen.", "Sprache hat mit Denken nichts zu tun.", "Denken ist nur mit Bildern möglich.", "Man denkt ohne Sprache am besten."], 0,
   "Die Frage, wie stark Sprache das Denken prägt, wird in Philosophie und Sprachwissenschaft diskutiert (Sapir-Whorf-Hypothese).", "Wörter und Gedanken hängen zusammen.")
mc("Wer schrieb: „Die Grenzen meiner Sprache bedeuten die Grenzen meiner Welt“?", ["Ludwig Wittgenstein", "Immanuel Kant", "Karl Popper", "Sokrates"], 0,
   "Der Satz steht im „Tractatus logico-philosophicus“ (1921). Er weist darauf hin, dass wir die Welt mit Sprache beschreiben und begreifen.", "Philosoph der Sprache.")
mc("Was ist ein Euphemismus?", ["eine beschönigende Umschreibung für etwas Unangenehmes", "ein Fachwort", "eine Beleidigung", "ein Reim"], 0,
   "Beispiel: „Freisetzung“ statt „Entlassung“. Solche Wörter können die Wahrnehmung der Sache verändern.", "schön reden")
mc("Warum ist die Wortwahl in Nachrichten ethisch bedeutsam?", ["Sie prägt, wie Ereignisse und Menschen wahrgenommen und bewertet werden.", "Sie hat keine Wirkung.", "Sie ist rein zufällig.", "Sie betrifft nur die Rechtschreibung."], 0,
   "Wörter wie „Flut“ oder „Zuzug“ rufen unterschiedliche Bilder hervor. Wer darauf achtet, erkennt Wertungen in scheinbar neutralen Texten.", "Wörter lenken Gedanken.")
mc("Was kennzeichnet einen Fakt im Unterschied zu einer Meinung?", ["Ein Fakt lässt sich grundsätzlich überprüfen.", "Ein Fakt ist beliebt.", "Ein Fakt ist laut.", "Ein Fakt ist immer angenehm."], 0,
   "„Thüringen liegt in Deutschland“ ist überprüfbar. „Thüringen ist das schönste Bundesland“ ist eine Wertung.", "Prüfbar oder nicht?")
multi("Welche Aussagen sind Tatsachenbehauptungen (überprüfbar)?", ["Die Erfurter Domstufen haben 70 Stufen.", "Wasser gefriert bei 0 Grad Celsius.", "Der Mount Everest ist höher als die Zugspitze.", "Das Erfurter Brötchen schmeckt am besten.", "Mathe ist langweilig."], [0, 1, 2],
      "Die letzten beiden sind Geschmacks- und Werturteile. Sie lassen sich nicht als wahr oder falsch nachweisen.", "Was kann man nachmessen?")
multi("Welche Aussagen sind Fehlschlüsse?", ["Alle machen das, also ist es richtig.", "Er ist jung, also hat er unrecht.", "Entweder Sie sind für uns oder gegen uns.", "Wasser besteht aus Wasserstoff und Sauerstoff.", "Wenn alle Menschen sterblich sind und Mia ein Mensch ist, ist Mia sterblich."], [0, 1, 2],
      "Die letzten beiden Sätze sind wahr bzw. logisch gültig.", "Drei Denkfehler.")
tf("Ein Argument kann logisch gültig sein, obwohl seine Prämissen falsch sind.", True,
   "Richtig. „Alle Katzen können fliegen. Mia ist eine Katze. Also kann Mia fliegen.“ ist formal gültig, aber nicht stichhaltig.", "Form und Inhalt trennen.")
tf("Eine Aussage wird dadurch wahr, dass man sie oft wiederholt.", False,
   "Falsch. Wiederholung erzeugt nur Vertrautheit (Wahrheitseffekt), nicht Wahrheit.", "Vertraut heißt nicht wahr.")
short("Wie nennt man die Kunst und Lehre des richtigen Schließens?", ["Logik", "die Logik"],
      "Die Logik untersucht, wann aus gegebenen Aussagen andere zwingend folgen. Begründet wurde sie von Aristoteles.", "Wissenschaft vom gültigen Schließen.")
short("Wie heißt der Fehlschluss, bei dem eine Aussage als wahr gilt, weil man sie nicht widerlegen konnte?", ["Argument aus Unwissenheit", "Argumentum ad ignorantiam", "Fehlschluss aus Unwissenheit"],
      "Dass etwas nicht widerlegt wurde, beweist es nicht. Wer etwas behauptet, muss es begründen.", "Nicht widerlegt heißt nicht bewiesen.")
cloze("Sokrates benutzte die ___ Methode: Er stellte gezielte Fragen, um Widersprüche in Behauptungen aufzudecken. Man nennt sie auch ___ .", [["sokratische", "dialogische"], ["Mäeutik", "Hebammenkunst", "Maeutik"]],
      "Sokrates verglich sich mit einer Hebamme, die anderen hilft, Gedanken zur Welt zu bringen.", "Hebammenkunst.")
mc("Wie lautet die Grundidee der Toulmin-Struktur eines Arguments?", ["Behauptung, Begründung und Belege werden durch eine Regel verbunden.", "Es zählt nur die lauteste Stimme.", "Man nennt nur Beispiele.", "Man vermeidet Begründungen."], 0,
   "Stephen Toulmin beschrieb Alltagsargumente mit Behauptung, Daten, Schlussregel und Stützung. Damit lassen sich Argumente genauer prüfen.", "Eine Brücke zwischen Beleg und Behauptung.")
mc("Was ist ein Gegenargument?", ["Ein Grund, der gegen eine Behauptung spricht", "Eine Wiederholung", "Eine Frage", "Ein Beispiel für Zustimmung"], 0,
   "Gute Argumentation nimmt mögliche Gegenargumente ernst und geht auf sie ein.", "Es spricht dagegen.")
mc("Wie nennt man das Entkräften eines Gegenarguments in einer Erörterung?", ["Widerlegung (Refutation)", "Zustimmung", "Wiederholung", "Zitat"], 0,
   "In einer dialektischen Erörterung nennt man erst Gegenargumente, dann widerlegt oder relativiert man sie und kommt zu einem eigenen Urteil.", "Man nimmt dem Gegenargument das Gewicht.")
mc("Welche Haltung ist für eine faire Diskussion wichtig?", ["Dem anderen zuhören und seine Position richtig wiedergeben, bevor man widerspricht", "Immer den letzten Satz haben", "Laut werden", "Das Thema wechseln"], 0,
   "Das „Prinzip der Fairness“ (oder principle of charity) verlangt, die stärkste Version der Gegenposition zu betrachten.", "Erst verstehen, dann kritisieren.")
free("Wähle einen Satz, der dir in Werbung oder Social Media begegnet ist, und prüfe ihn auf Argument, Beleg und mögliche Fehlschlüsse.",
     "Der Satz „9 von 10 Experten empfehlen dieses Produkt“ klingt überzeugend. Es fehlt aber die Angabe, wer befragt wurde und wie viele. Es könnte ein Autoritätsargument sein. Ich würde nach der Studie suchen, bevor ich es glaube.",
     ["Ein konkreter Satz wird genannt.", "Argument, Beleg und möglicher Fehlschluss werden geprüft.", "Eine begründete Einschätzung wird gegeben."], meinung=False)
free("Wie gehst du vor, wenn eine Behauptung im Netz sehr überzeugend klingt, du aber unsicher bist, ob sie stimmt? Beschreibe drei Schritte.",
     "Erstens schaue ich, wer die Aussage veröffentlicht hat. Zweitens suche ich andere unabhängige Quellen, die dasselbe sagen. Drittens prüfe ich, ob Belege oder Studien genannt sind. Wenn ich nichts finde, teile ich die Aussage nicht weiter.",
     ["Drei Schritte sind genannt.", "Die Schritte sind sinnvoll begründet.", "Quellenkritik wird erkennbar."], meinung=False)

# ------------------------------------------------------------------ Freiheit und Determination (11/12)
TOPICS.append({"id": "freiheit", "name": "Was soll ich tun? Freiheit und Determination", "grade": "11/12"})
topic("freiheit")
mc("Was ist mit „Determinismus“ gemeint?", ["die Auffassung, dass alle Ereignisse, auch Handlungen, durch vorhergehende Ursachen festgelegt sind", "die Überzeugung, dass der Mensch völlig frei ist", "die Lehre vom Zufall", "die Ablehnung jeder Wissenschaft"], 0,
   "Deterministen halten die Zukunft für festgelegt, wenn alle Bedingungen und Naturgesetze bekannt sind.", "determinare = festlegen")
mc("Was ist mit „Indeterminismus“ gemeint?", ["die Auffassung, dass nicht alles durch Ursachen festgelegt ist und es echte Offenheit gibt", "der Glaube an Schicksal", "die Ablehnung der Logik", "die Lehre von Kausalität"], 0,
   "Der Indeterminismus lässt Raum für Zufall oder freie Entscheidungen. Der Zufall allein macht eine Handlung aber noch nicht frei.", "Das Gegenteil von Determinismus.")
match("Ordne die Positionen im Streit um die Willensfreiheit zu.", [["Harter Determinismus", "Alles ist festgelegt, daher gibt es keine Willensfreiheit."], ["Libertarismus", "Der Mensch ist frei, weil er nicht vollständig determiniert ist."], ["Kompatibilismus", "Freiheit und Determinismus lassen sich vereinbaren."], ["Fatalismus", "Das Schicksal steht fest, egal was man tut."]],
      "Der Streit um die Willensfreiheit ist eines der ältesten Probleme der Philosophie.", "Vier Haltungen zur Freiheit.")
mc("Worin unterscheiden sich Handlungsfreiheit und Willensfreiheit?", ["Handlungsfreiheit: tun können, was man will. Willensfreiheit: auch anders wollen können.", "Es gibt keinen Unterschied.", "Handlungsfreiheit meint nur Sport.", "Willensfreiheit meint nur Wünsche."], 0,
   "Wer eingesperrt ist, hat keine Handlungsfreiheit. Ob jemand auch anders hätte wollen können, ist die Frage der Willensfreiheit.", "Tun können vs. wollen können.")
mc("Welches Beispiel zeigt fehlende Handlungsfreiheit?", ["Jonas darf wegen einer gebrochenen Hand nicht Klavier spielen.", "Lea entscheidet sich für Tee statt Kaffee.", "Mia mag Mathe.", "Ben hat Lust auf Kino."], 0,
   "Hier hindert ein äußeres Hindernis die Handlung, obwohl der Wille da ist.", "Wille da, Handlung unmöglich.")
tf("Nach Kant ist der Mensch frei, weil er sich selbst Gesetze geben kann (Autonomie).", True,
   "Richtig. Autonomie bedeutet „Selbstgesetzgebung“: Wer vernünftig handelt, folgt Gesetzen, die er selbst als gültig erkennt, nicht bloßen Neigungen.", "autos = selbst, nomos = Gesetz")
short("Wie nennt Kant die Selbstbestimmung des Willens durch die Vernunft?", ["Autonomie", "die Autonomie", "Autonomie des Willens"],
      "Das Gegenstück ist die Heteronomie, bei der der Wille von äußeren oder inneren Antrieben bestimmt wird.", "Selbstgesetzgebung.")
short("Wie nennt Kant das Gegenteil von Autonomie, wenn der Wille durch Neigungen oder äußeren Druck bestimmt wird?", ["Heteronomie", "die Heteronomie", "Fremdbestimmung"],
      "Heteronomie heißt „Fremdgesetzgebung“. Nach Kant ist moralisches Handeln nur autonom möglich.", "hetero = fremd.")
mc("Wie verbindet Kant Freiheit und Naturkausalität?", ["Als Naturwesen sind wir Ursachen unterworfen, als Vernunftwesen können wir uns selbst Gesetze geben.", "Er hält Freiheit für unmöglich.", "Er hält Naturgesetze für falsch.", "Er sagt, Gott bestimmt alles."], 0,
   "Kant unterscheidet zwei Standpunkte: Erscheinungswelt (Kausalität) und Vernunft (Freiheit). Freiheit ist für ihn Voraussetzung der Moral.", "Zwei Perspektiven.")
mc("Wie argumentiert der harte Determinismus gegen moralische Verantwortung?", ["Wenn alles festgelegt ist, hätte niemand anders handeln können; also kann man ihn nicht verantwortlich machen.", "Verantwortung ist immer sinnvoll.", "Strafen sind nutzlos.", "Es gibt keine Gesetze."], 0,
   "Das Argument verknüpft Verantwortung mit der Fähigkeit, auch anders handeln zu können. Kompatibilisten bestreiten diese Verbindung.", "Hätte man anders handeln können?")
mc("Wie argumentieren Kompatibilisten?", ["Frei ist, wer ohne äußeren Zwang nach eigenen Gründen und Wünschen handelt, auch wenn alles verursacht ist.", "Determinismus ist falsch.", "Es gibt keine Freiheit.", "Alle Menschen sind gleich."], 0,
   "Für Kompatibilisten (z. B. Hume) kommt es nicht auf Ursachenlosigkeit an, sondern darauf, dass die Handlung aus dem eigenen Willen entspringt.", "Freiheit trotz Ursachen.")
mc("Wer vertritt in „Das Handwerk der Freiheit“ die Auffassung, dass Willensfreiheit in der Aneignung des eigenen Willens besteht?", ["Peter Bieri", "Platon", "Sokrates", "Albert Camus"], 0,
   "Bieri beschreibt Freiheit als Fähigkeit, den eigenen Willen zu verstehen, zu prüfen und zu gestalten. Er ist damit Kompatibilist.", "Schweizer Philosoph und Schriftsteller.")
mc("Welche Frage stellt Bieri als Kern der Willensfreiheit?", ["Wie kann ich meinen Willen verstehen und prägen, statt ihn bloß zu erleiden?", "Wie werde ich reich?", "Wer hat Schuld?", "Wie spare ich Zeit?"], 0,
   "Frei ist nach Bieri ein Wille, der von Urteilen und Gründen getragen wird, die man sich zu eigen gemacht hat.", "Aneignung des eigenen Willens.")
mc("Was untersuchte der Neurophysiologe Benjamin Libet in den 1980er-Jahren?", ["den Zeitpunkt zwischen Bereitschaftspotenzial im Gehirn und bewusstem Handlungsentschluss", "die Größe des Gehirns", "Träume", "Gedächtnis"], 0,
   "Libet fand, dass das Gehirn schon etwa eine halbe Sekunde vor der Handlung aktiv wird, die Probanden die Entscheidung aber erst kurz davor bewusst erleben.", "Experimente mit Handbewegungen und Uhr.")
mc("Welche Folgerung ziehen manche Hirnforscher aus Libets Experiment?", ["Der freie Wille sei eine Illusion, weil das Gehirn vor dem bewussten Entschluss aktiv wird.", "Menschen sind immer frei.", "Das Gehirn ist unwichtig.", "Gefühle sind überflüssig."], 0,
   "Diese Deutung ist umstritten: Die Versuche betrafen einfache, belanglose Bewegungen. Philosophen kritisieren, dass daraus nicht folgt, dass komplexe Entscheidungen determiniert sind.", "Bereitschaftspotenzial vor dem Entschluss.")
mc("Warum ist die Deutung von Libets Experiment umstritten?", ["Es ging um einfache Bewegungen und der Zusammenhang von Gehirnaktivität und Entscheidung ist unklar.", "Es gab keine Teilnehmer.", "Die Ergebnisse waren geheim.", "Es wurde nie wiederholt."], 0,
   "Aus einer Vorbereitungsaktivität im Gehirn folgt nicht ohne Weiteres, dass die bewusste Entscheidung keine Rolle spielt.", "Einfache Bewegungen sind keine Lebensentscheidungen.")
tf("Wenn das Gehirn eine Entscheidung vorbereitet, folgt daraus zwingend, dass der Mensch nicht frei ist.", False,
   "Falsch. Dass Entscheidungen im Gehirn entstehen, ist selbstverständlich. Ob das Freiheit ausschließt, hängt vom Freiheitsbegriff ab.", "Entscheiden geschieht im Gehirn, aber wer entscheidet?")
mc("Was besagt der Existenzialismus Sartres über die Freiheit?", ["Der Mensch ist zur Freiheit verurteilt: Er muss wählen und trägt die Verantwortung dafür.", "Der Mensch hat ein festes Wesen.", "Gott legt alles fest.", "Entscheidungen sind unwichtig."], 0,
   "Sartre sagt: „Die Existenz geht der Essenz voraus“, d. h., der Mensch macht sich erst durch seine Entscheidungen zu dem, was er ist.", "Wählen müssen.")
cloze("Sartre meint: Der Mensch ist zur ___ verurteilt und muss selbst ___ , wer er sein will.", [["Freiheit"], ["wählen", "entscheiden", "bestimmen"]],
      "Auch wer nicht wählt, hat sich nach Sartre für etwas entschieden.", "Man kann sich nicht nicht entscheiden.")
mc("Was ist mit „Schuldfähigkeit“ im Strafrecht gemeint?", ["Die Fähigkeit, das Unrecht einer Tat einzusehen und nach dieser Einsicht zu handeln", "Die Fähigkeit, Geld zu verdienen", "Die Fähigkeit, sich zu erinnern", "Die Fähigkeit, Gesetze zu machen"], 0,
   "Kinder unter 14 Jahren gelten in Deutschland als schuldunfähig. Auch schwere psychische Störungen können die Schuldfähigkeit ausschließen.", "Einsicht und Steuerung.")
mc("Welche Frage verbindet den Streit um die Willensfreiheit mit dem Strafrecht?", ["Kann man Menschen für Handlungen verantwortlich machen, wenn der Wille determiniert ist?", "Wie viel Strafe kostet ein Prozess?", "Wer schreibt Gesetze?", "Wie lange dauert ein Verfahren?"], 0,
   "Die Praxis des Strafens setzt voraus, dass Menschen für Handlungen verantwortlich gemacht werden können.", "Verantwortung und Schuld.")
mc("Welche Aussage über Zufall und Freiheit ist richtig?", ["Zufall allein macht Handlungen nicht frei, denn ein Zufall ist nicht von mir gewählt.", "Zufall macht immer frei.", "Freiheit ist nur Zufall.", "Zufall gibt es nicht."], 0,
   "Wenn eine Entscheidung rein zufällig wäre, wäre sie nicht meine Entscheidung. Deshalb hilft der Indeterminismus allein nicht weiter.", "Zufall ist keine Selbstbestimmung.")
mc("Welches Beispiel zeigt eine unfreie Handlung durch inneren Zwang?", ["Eine Person kann einem starken Suchtdrang nicht widerstehen.", "Mia wählt ein Buch aus.", "Jonas trainiert.", "Lea lernt für eine Prüfung."], 0,
   "Bei Sucht oder Zwangsstörungen ist die Fähigkeit eingeschränkt, den eigenen Willen zu steuern.", "Nicht äußerer, sondern innerer Zwang.")
tf("Freiheit bedeutet nur, zu tun, was man gerade will.", False,
   "Falsch. Philosophen unterscheiden zwischen bloßem Wollen und reflektierter Freiheit: Frei ist, wer seine Wünsche prüfen und sich zu ihnen verhalten kann.", "Wünsche prüfen können.")
match("Ordne die Freiheitsbegriffe zu.", [["negative Freiheit", "Freiheit von äußeren Hindernissen und Zwang"], ["positive Freiheit", "Freiheit, sein Leben selbst zu gestalten"], ["Handlungsfreiheit", "tun können, was man will"], ["Willensfreiheit", "anders wollen und entscheiden können"]],
      "Isaiah Berlin unterschied „Freiheit von“ (negativ) und „Freiheit zu“ (positiv).", "Von und zu.")
mc("Was ist ein typisches Beispiel für „negative Freiheit“?", ["Niemand verbietet Jonas, seine Meinung zu sagen.", "Mia entwickelt einen Lebensplan.", "Lea lernt Sprachen.", "Ben spart auf ein Ziel."], 0,
   "Negative Freiheit meint die Abwesenheit von Zwang und Hindernissen, z. B. durch Grundrechte wie Meinungs- und Pressefreiheit.", "Freiheit von Einmischung.")
mc("Wo liegt für John Stuart Mill die Grenze der Freiheit des Einzelnen?", ["bei der Schädigung anderer", "beim Geschmack", "bei der Moral der Mehrheit", "bei der Tradition"], 0,
   "Mills „Schadensprinzip“: Die Freiheit eines Menschen darf nur eingeschränkt werden, um Schaden von anderen abzuwenden.", "Mills Schadensprinzip.")
cloze("Nach Mills ___ darf die Freiheit des Einzelnen nur eingeschränkt werden, um ___ für andere zu verhindern.", [["Schadensprinzip", "Harm principle"], ["Schaden"]],
      "Mill schrieb 1859 „Über die Freiheit“. Das Werk ist gemeinfrei.", "Hängt mit dem Utilitarismus zusammen.")
mc("Warum ist Freiheit nach Kant die Voraussetzung für Verantwortung?", ["Nur wer sich frei entscheiden kann, kann für sein Handeln zur Rechenschaft gezogen werden.", "Weil Freiheit Spaß macht.", "Weil Gesetze es verlangen.", "Weil Verantwortung nur Pflicht ist."], 0,
   "„Sollen impliziert Können“: Wenn jemand nicht anders handeln konnte, ist das Sollen sinnlos.", "Sollen setzt Können voraus.")
short("Wie lautet der lateinische Satz, der besagt: Wer etwas soll, muss es auch können?", ["Ultra posse nemo obligatur", "Sollen impliziert Können", "Sollen setzt Können voraus", "ultra posse nemo obligatur"],
      "Gemeint ist: Eine moralische Forderung ergibt nur Sinn, wenn man ihr nachkommen kann.", "Sollen und Können.")
mc("Welche Freiheit ist durch die Menschenrechte besonders geschützt?", ["Gewissens-, Meinungs- und Religionsfreiheit", "Freiheit, andere zu verletzen", "Freiheit von allen Pflichten", "Freiheit von jeder Strafe"], 0,
   "Diese Freiheitsrechte schützen den persönlichen Bereich vor staatlichem Zwang. Sie gelten im Grundgesetz (Art. 4 und 5).", "Grundgesetz Art. 4 und 5.")
mc("Welcher Zusammenhang besteht zwischen Freiheit und Pluralismus in einer Demokratie?", ["Weil Menschen frei sind, vertreten sie verschiedene Meinungen und Lebensentwürfe, und das wird geschützt.", "Pluralismus schränkt Freiheit ein.", "Pluralismus bedeutet Einheitsmeinung.", "Beides hat nichts miteinander zu tun."], 0,
   "Pluralismus (Vielfalt) ist Ausdruck von Freiheit. Zugleich braucht er Regeln, damit Vielfalt friedlich bleibt.", "Vielfalt braucht Freiheit.")
mc("Welches Dilemma entsteht beim Thema „Freiheit versus Sicherheit“?", ["Mehr Überwachung kann Sicherheit erhöhen, schränkt aber Privatsphäre und Freiheit ein.", "Mehr Schlaf macht fitter.", "Mehr Geld macht reicher.", "Mehr Lernen bringt bessere Noten."], 0,
   "Wie weit der Staat Freiheitsrechte zum Schutz der Sicherheit einschränken darf, wird in Demokratien immer wieder abgewogen.", "Abwägung zweier Werte.")
mc("Was bedeutet der Satz „Meine Freiheit endet dort, wo die Freiheit des anderen beginnt“?", ["Freiheit hat Grenzen an den Rechten anderer.", "Man darf alles.", "Freiheit ist wertlos.", "Der Stärkere bestimmt."], 0,
   "Der Satz wird oft mit Kants Rechtsprinzip in Verbindung gebracht: Freiheit eines jeden mit der Freiheit aller vereinbar.", "Grenzen im Zusammenleben.")
mc("Was bedeutet „Selbstbestimmung“?", ["Die Fähigkeit, das eigene Leben nach eigenen Überzeugungen und Zielen zu gestalten", "Allein leben", "Egoismus", "Gehorsam"], 0,
   "Selbstbestimmung ist die Grundlage von Verantwortung: Wer entscheidet, muss die Folgen tragen.", "Eigene Entscheidungen treffen.")
multi("Welche Aussagen gehören zum Kompatibilismus?", ["Auch ein verursachter Wille kann frei sein.", "Freiheit heißt, nach eigenen Gründen handeln zu können.", "Moralische Verantwortung bleibt möglich.", "Es gibt keinen Zusammenhang zwischen Wille und Handlung.", "Der Mensch ist ein Roboter."], [0, 1, 2],
      "Kompatibilisten verbinden Naturgesetze und Freiheit, indem sie Freiheit als Selbstbestimmung deuten.", "Drei Aussagen passen.")
multi("Welche Beispiele zeigen eingeschränkte Freiheit?", ["Gefängnisaufenthalt", "Zwang durch Drohung", "Starker Suchtdruck", "Eine Wahl zwischen Tee und Kaffee", "Ein Urlaubsziel auswählen"], [0, 1, 2],
      "Äußerer und innerer Zwang schränken Freiheit ein. Normale Wahlmöglichkeiten sind Zeichen von Freiheit.", "Zwang außen und innen.")
order("Ordne die Schritte einer verantworteten Entscheidung.", ["Handlungsmöglichkeiten sammeln", "Folgen und betroffene Personen bedenken", "Werte und Gründe abwägen", "entscheiden und für die Folgen einstehen"],
      "Wer frei entscheidet, trägt auch Verantwortung. Dazu gehört, vorher nachzudenken und hinterher zu den Folgen zu stehen.", "Erst die Optionen.")
mc("Wer sagte: „Der Mensch ist frei geboren, und überall liegt er in Ketten“?", ["Jean-Jacques Rousseau", "René Descartes", "Platon", "Karl Marx"], 0,
   "Der Satz steht am Anfang von Rousseaus „Gesellschaftsvertrag“ (1762). Er fragt, wie Freiheit in einer Gesellschaft möglich ist.", "Philosoph der Aufklärung aus Genf.")
mc("Welche Aussage passt zu Spinoza?", ["Menschen halten sich für frei, weil sie ihre Wünsche kennen, aber die Ursachen nicht.", "Der Mensch hat einen völlig freien Willen.", "Zufall bestimmt alles.", "Wunder sind alltäglich."], 0,
   "Spinoza vertrat einen strengen Determinismus. Für ihn bedeutet Freiheit, die Notwendigkeit zu verstehen.", "Niederländischer Philosoph des 17. Jahrhunderts.")
tf("Nach Kant kann ein Mensch frei sein, obwohl er sich von seinen Neigungen leiten lässt.", False,
   "Falsch. Nach Kant ist man nur frei, wenn man sich selbst vernünftige Gesetze gibt. Wer nur Neigungen folgt, ist von ihnen abhängig.", "Autonomie statt Neigung.")
tf("Zur Freiheit gehört nach Bieri auch, zu verstehen, warum man etwas will.", True,
   "Richtig. Wer seine Wünsche versteht und prüft, kann sie sich aneignen oder ablehnen.", "Wille wird verstanden.")
short("Wie nennt man die Idee, dass das Schicksal eines Menschen unabänderlich festliegt?", ["Fatalismus", "der Fatalismus", "Schicksalsglaube"],
      "Fatalisten meinen, dass alles so kommt, wie es kommen muss, egal was man tut. Das ist nicht dasselbe wie wissenschaftlicher Determinismus.", "fatum = Schicksal")
free("Hast du schon einmal erlebt, dass du etwas wolltest, ohne genau zu wissen, warum? Was sagt das über Freiheit und Selbstbestimmung?",
     "Ich wollte unbedingt auf eine Party, obwohl ich wusste, dass ich am nächsten Tag früh raus muss. Später merkte ich, dass ich dazugehören wollte. Das zeigt: Ich bin freier, wenn ich meine Motive kenne, weil ich dann bewusst entscheiden kann.",
     ["Ein Beispiel wird genannt.", "Der Bezug zu Freiheit oder Selbstbestimmung ist erkennbar.", "Die Antwort ist begründet."])
free("Sollte ein Mensch, dessen Tat teilweise durch seine Lebensumstände mitbestimmt war, weniger streng bestraft werden? Begründe deine Position.",
     "Ich finde, Umstände wie Armut oder Gewalt in der Kindheit sollten bei der Strafe berücksichtigt werden, weil sie die Entscheidungsfreiheit einschränken können. Trotzdem muss man Verantwortung tragen, sonst würden Opfer nicht ernst genommen.",
     ["Eine Position ist erkennbar.", "Die Antwort bezieht sich auf Freiheit und Verantwortung.", "Gegenargumente werden bedacht."])

mc("Wie nennt man die Fähigkeit, sich von eigenen Wünschen zu distanzieren und zu fragen, ob man sie wirklich haben will?", ["Reflexion (Stellungnahme zu den eigenen Wünschen)", "Gehorsam", "Zufall", "Nachahmung"], 0,
   "Der Philosoph Harry Frankfurt sprach von Wünschen zweiter Stufe: Frei ist, wer seine Wünsche bejahen oder ablehnen kann.", "Wünsche über Wünsche.")
mc("Welche Aussage über Verantwortung ist richtig?", ["Wer frei entscheidet, kann für die Folgen seines Handelns zur Rechenschaft gezogen werden.", "Verantwortung gibt es nur für Erwachsene mit Beruf.", "Verantwortung ist reine Gefühlssache.", "Wer sich nicht entscheidet, ist nie verantwortlich."], 0,
   "Auch Unterlassen kann Verantwortung begründen, etwa wenn jemand bei einem Notfall nicht hilft.", "Freiheit und Folgen gehören zusammen.")
tf("Ein Mensch ist nach Sartre auch dann verantwortlich, wenn er sich nicht entscheiden will.", True,
   "Richtig. Nicht zu wählen ist selbst eine Wahl. Sartre sagt, der Mensch kann der Freiheit nicht entkommen.", "Auch Nichtstun ist eine Entscheidung.")

# ------------------------------------------------------------------ Verantwortung, Gerechtigkeit, Demokratie (11/12)
TOPICS.append({"id": "demokratie", "name": "Verantwortung, Gerechtigkeit und Demokratie", "grade": "11/12"})
topic("demokratie")
mc("Wer entwickelte die Unterscheidung von Gesinnungsethik und Verantwortungsethik?", ["Max Weber", "Aristoteles", "John Rawls", "Epikur"], 0,
   "Max Weber hielt 1919 den Vortrag „Politik als Beruf“. Darin beschreibt er zwei Haltungen, nach denen man politisch handeln kann.", "Soziologe aus Erfurt (geboren) und Heidelberg.")
mc("Was kennzeichnet nach Weber die Gesinnungsethik?", ["Der Wert einer Handlung liegt in der Absicht, unabhängig von den Folgen.", "Der Wert einer Handlung liegt allein in den Folgen.", "Es zählt, was die Mehrheit will.", "Es zählt, was Spaß macht."], 0,
   "Wer gesinnungsethisch handelt, fragt: Handle ich nach meinen Prinzipien? Die Folgen werden dem Willen Gottes oder der Welt überlassen.", "Gesinnung = innere Haltung.")
mc("Was kennzeichnet nach Weber die Verantwortungsethik?", ["Man berücksichtigt die vorhersehbaren Folgen des eigenen Handelns und steht für sie ein.", "Man handelt nur nach Gefühl.", "Man folgt blind Befehlen.", "Man ignoriert die Folgen."], 0,
   "Verantwortungsethiker fragen: Was wird mein Handeln bewirken? Wer trägt die Folgen?", "Folgen im Blick.")
match("Ordne die Aussage der Ethik zu.", [["„Ich handle nach meinem Prinzip, was auch geschieht.“", "Gesinnungsethik"], ["„Ich überlege genau, was meine Entscheidung bewirkt.“", "Verantwortungsethik"], ["„Das Gesetz der Vernunft gilt immer.“", "Pflichtethik (Kant)"], ["„Das größte Glück der meisten zählt.“", "Utilitarismus"]],
      "Weber betont, dass beide Haltungen sich ergänzen können: Verantwortungsethik braucht auch Überzeugungen.", "Prinzip oder Folgen?")
tf("Max Weber hielt Gesinnungsethik und Verantwortungsethik für absolute Gegensätze, die sich nie verbinden lassen.", False,
   "Falsch. Weber betont, dass sie sich ergänzen: Der politisch Handelnde braucht Leidenschaft, Verantwortungsgefühl und Augenmaß.", "Weber nennt es „Ergänzung“.")
mc("Welche drei Eigenschaften nennt Weber als wichtig für Politiker?", ["Leidenschaft, Verantwortungsgefühl und Augenmaß", "Reichtum, Macht und Ruhm", "Geduld, Schweigen und Gehorsam", "Fleiß, Ordnung und Pünktlichkeit"], 0,
   "Augenmaß heißt, die Wirklichkeit nüchtern wahrzunehmen und Abstand zu den Dingen zu halten.", "Drei Wörter mit L, V, A.")
mc("Welche Staatsform ist in Artikel 20 des Grundgesetzes als Grundsatz festgelegt?", ["Demokratie (alle Staatsgewalt geht vom Volke aus)", "Monarchie", "Diktatur", "Anarchie"], 0,
   "Art. 20 GG: Die Bundesrepublik ist ein demokratischer und sozialer Bundesstaat. Alle Staatsgewalt geht vom Volke aus.", "Volksherrschaft.")
mc("Was bedeutet der Begriff „Demokratie“ wörtlich?", ["Herrschaft des Volkes", "Herrschaft der Besten", "Herrschaft eines Einzelnen", "Herrschaft der Reichen"], 0,
   "Das griechische Wort setzt sich aus demos (Volk) und kratein (herrschen) zusammen.", "demos = Volk")
mc("Was bedeutet „Gewaltenteilung“?", ["Gesetzgebung, Regierung und Rechtsprechung liegen bei verschiedenen Organen.", "Gewalt wird erlaubt.", "Gewalt wird geteilt wie ein Kuchen.", "Das Volk hat keine Macht."], 0,
   "Gewaltenteilung (Montesquieu) verhindert, dass eine Stelle zu viel Macht hat: Legislative, Exekutive, Judikative.", "Drei Gewalten.")
match("Ordne die Gewalt dem Organ in Deutschland zu.", [["Legislative (Gesetzgebung)", "Bundestag und Bundesrat"], ["Exekutive (Ausführung)", "Regierung und Verwaltung"], ["Judikative (Rechtsprechung)", "Gerichte"], ["Kontrolle der Verfassung", "Bundesverfassungsgericht"]],
      "Auf Landesebene entsprechen diesen Organen z. B. der Thüringer Landtag, die Landesregierung und die Landesgerichte.", "Drei Gewalten plus Verfassungsgericht.")
mc("Welcher Philosoph der Aufklärung entwickelte die Lehre von der Gewaltenteilung?", ["Montesquieu", "Platon", "Descartes", "Epikur"], 0,
   "Montesquieu schrieb 1748 „Vom Geist der Gesetze“ und forderte die Trennung der drei Gewalten.", "Franzose, 18. Jahrhundert.")
mc("Was beschreibt der Gesellschaftsvertrag?", ["Menschen verzichten auf einen Teil ihrer Freiheit, um dafür Schutz und Ordnung durch den Staat zu erhalten.", "Einen Vertrag über Arbeit.", "Ein Mietverhältnis.", "Einen Vertrag mit Gott."], 0,
   "Der Gedanke findet sich bei Hobbes, Locke und Rousseau, mit unterschiedlichen Folgerungen.", "Staat als Vereinbarung der Bürger.")
match("Ordne die Denker ihrem Gedanken zu.", [["Thomas Hobbes", "Ohne Staat herrscht Krieg aller gegen alle."], ["John Locke", "Der Staat schützt Leben, Freiheit und Eigentum."], ["Jean-Jacques Rousseau", "Der Volkswille (volonté générale) bildet die Grundlage."], ["Immanuel Kant", "Ein Rechtsstaat muss Freiheit für alle sichern."]],
      "Alle vier gehören zur Tradition der Vertragstheorie und haben Demokratie und Rechtsstaat beeinflusst.", "Vier Vertragstheoretiker.")
cloze("Thomas Hobbes beschrieb den Zustand ohne Staat als „Krieg ___ gegen ___“. Deshalb brauche man einen starken Staat.", [["aller"], ["alle"]],
      "Hobbes schrieb den „Leviathan“ (1651) unter dem Eindruck der englischen Bürgerkriege.", "Latein: bellum omnium contra omnes.")
mc("Welche Aussage beschreibt den Unterschied zwischen direkter und repräsentativer Demokratie?", ["Bei der direkten Demokratie stimmt das Volk selbst über Sachfragen ab, bei der repräsentativen wählt es Vertreter.", "Es gibt keinen Unterschied.", "Direkte Demokratie ist eine Diktatur.", "Repräsentative Demokratie kennt keine Wahlen."], 0,
   "Deutschland ist überwiegend repräsentativ, kennt aber auf Landes- und Kommunalebene auch Volksentscheide und Bürgerbegehren.", "Wer entscheidet: Volk oder Vertreter?")
mc("Warum gehört der Schutz von Minderheiten zu einer funktionierenden Demokratie?", ["Weil die Mehrheit nicht alles beschließen darf, was Grundrechte Einzelner verletzt.", "Weil Minderheiten immer recht haben.", "Weil Mehrheiten nichts entscheiden.", "Weil Wahlen überflüssig sind."], 0,
   "Demokratie ist mehr als Mehrheitsherrschaft: Grundrechte gelten auch gegen den Willen einer Mehrheit.", "Grundrechte begrenzen die Mehrheit.")
mc("Welche Bedingung ist für eine lebendige Demokratie unverzichtbar?", ["Meinungsfreiheit und freie Presse", "ein einziger Sender", "Zensur", "Verbot der Opposition"], 0,
   "Nur wenn Menschen sich frei informieren und äußern können, ist eine freie Meinungsbildung möglich.", "Informationsfreiheit.")
tf("In einer Demokratie hat jede Bürgerin und jeder Bürger Rechte, aber auch Pflichten.", True,
   "Richtig. Rechte wie Wahlrecht und Meinungsfreiheit gehen mit Pflichten wie Steuerpflicht oder der Achtung der Rechte anderer einher.", "Rechte und Pflichten.")
mc("Welche Möglichkeit der Mitbestimmung gibt es in Thüringer Gemeinden?", ["Bürgerbegehren und Bürgerentscheid", "Kein Mitspracherecht", "Eine Tafel", "Nur Spenden"], 0,
   "Bürgerinnen und Bürger können über Unterschriftensammlungen Sachfragen vor Ort zur Abstimmung bringen.", "Unterschriften sammeln und abstimmen.")
mc("Wie nennt man Pflichten, die sich aus Gesetzen und Verfassung ergeben, im Unterschied zu moralischen Pflichten?", ["rechtliche Pflichten", "Gewohnheiten", "Wünsche", "Neigungen"], 0,
   "Rechtliche Pflichten können durchgesetzt werden. Moralische Pflichten beruhen auf Gewissen und Überzeugung.", "Durch Gesetze festgelegt.")
mc("Wie lässt sich „Respekt“ im ethischen Sinn beschreiben?", ["Anerkennung anderer als Personen mit gleichem Wert, auch bei Meinungsverschiedenheit", "Zustimmung zu allem", "Angst vor Stärkeren", "Gehorsam"], 0,
   "Respekt bedeutet nicht, jede Meinung zu teilen. Er heißt, den Menschen und seine Rechte zu achten.", "Achtung, nicht Zustimmung.")
mc("Welchen Grundsatz nennt Rawls als Gerechtigkeitsprinzip?", ["Gleiche Grundfreiheiten für alle; Ungleichheiten nur, wenn sie auch den Schlechtestgestellten nützen", "Wer mehr leistet, bekommt alles", "Alle haben gleich viel Geld", "Der Stärkere gewinnt"], 0,
   "Rawls' „Differenzprinzip“ erlaubt Ungleichheiten nur, wenn sie zum Vorteil der am schlechtesten Gestellten sind und alle faire Chancen haben.", "Fairness als Gerechtigkeit.")
match("Ordne die Verteilungsprinzipien zu.", [["Leistungsgerechtigkeit", "Wer mehr leistet, erhält mehr."], ["Bedarfsgerechtigkeit", "Wer mehr braucht, erhält mehr."], ["Gleichheitsprinzip", "Alle erhalten gleich viel."], ["Chancengerechtigkeit", "Alle haben gleiche Startbedingungen."]],
      "Welches Prinzip gerecht ist, hängt vom Zusammenhang ab. Oft werden mehrere verbunden.", "Vier Maßstäbe der Gerechtigkeit.")
mc("Was ist ein Beispiel für Chancengerechtigkeit im Bildungssystem?", ["Kostenlose Förderangebote für Kinder, deren Familien wenig Geld haben", "Höhere Gebühren für alle", "Auswahl nach Herkunft", "Keine Förderung"], 0,
   "Chancengerechtigkeit will verhindern, dass Herkunft über den Bildungsweg entscheidet.", "Gleiche Startbedingungen.")
mc("Welche Schrift Kants beschäftigt sich mit Bedingungen für dauerhaften Frieden?", ["Zum ewigen Frieden (1795)", "Kritik der Urteilskraft", "Grundlegung zur Metaphysik der Sitten", "Was ist Aufklärung?"], 0,
   "Kant entwirft Bedingungen für einen dauerhaften Frieden: Republikanische Verfassungen, ein Bund freier Staaten und ein Weltbürgerrecht.", "Entwurf in Form eines Friedensvertrags.")
cloze("Nach Kants Schrift „Zum ___ Frieden“ sollen Staaten eine ___ Verfassung haben und einen Bund freier Staaten bilden.", [["ewigen"], ["republikanische", "republikanisch", "republikanischen"]],
      "Kants Idee wirkte auf den Völkerbund und die Vereinten Nationen. Die Schrift ist gemeinfrei.", "Frieden für immer.")
mc("Welche Forderung gehört zu Kants Friedensschrift?", ["Stehende Heere sollen mit der Zeit ganz aufhören.", "Jeder Staat soll viele Waffen haben.", "Kriege sind nützlich.", "Es braucht keine Gesetze."], 0,
   "Kant sah in dauerhaft aufgerüsteten Heeren eine Ursache für Kriege.", "Abrüstung.")
mc("Welche Organisation verwirklicht heute ansatzweise Kants Idee eines Staatenbundes für den Frieden?", ["Die Vereinten Nationen (UNO)", "Eine Fußballliga", "Ein Chor", "Eine Bank"], 0,
   "Die UNO wurde 1945 gegründet, um Frieden und Menschenrechte zu sichern.", "Sitz in New York.")
mc("Wie nennt man die Beteiligung von Bürgern an politischen Entscheidungen außerhalb von Wahlen?", ["politische Partizipation", "Privatleben", "Steuererklärung", "Zensur"], 0,
   "Beispiele sind Demonstrationen, Petitionen, Mitarbeit in Parteien oder Vereinen und Bürgerforen.", "Teilhabe.")
mc("Welche Aussage über Zivilcourage ist richtig?", ["Sie bedeutet, mutig für andere und für Werte einzutreten, auch wenn es persönliche Nachteile bringen kann.", "Sie bedeutet, wegzusehen.", "Sie bedeutet, nur zu schimpfen.", "Sie ist verboten."], 0,
   "Zivilcourage ist eine Form von Verantwortung: Man greift ein, ohne sich selbst unnötig in Gefahr zu bringen, z. B. Hilfe holen.", "Mut im Alltag.")
mc("Wie sollte man sich bei Gewalt in der Öffentlichkeit am besten verhalten?", ["Hilfe rufen, andere ansprechen, das Opfer unterstützen und sich nicht selbst gefährden", "Wegschauen", "Mitmachen", "Filmen ohne Hilfe"], 0,
   "Die Polizei-Empfehlung lautet: Ruhig bleiben, andere direkt ansprechen, Notruf 110 wählen, sich Merkmale der Täter merken.", "Notruf 110.")
tf("Ein „Mitläufer“ ist nur der, der selbst Gewalt ausübt.", False,
   "Falsch. Mitläufer unterstützen ein Unrecht durch Schweigen oder Wegsehen. Hannah Arendt untersuchte, wie gewöhnliche Menschen Unrecht mittragen.", "Nicht nur Täter tragen Verantwortung.")
mc("Was meinte Hannah Arendt mit der „Banalität des Bösen“?", ["Schlimme Taten können von gewöhnlichen Menschen begangen werden, die gedankenlos Befehle ausführen.", "Das Böse ist harmlos.", "Das Böse ist selten.", "Böse Menschen sind immer dumm."], 0,
   "Arendt beobachtete 1961 den Prozess gegen den Nationalsozialisten Adolf Eichmann und beschrieb, wie fehlendes eigenständiges Denken Unrecht ermöglicht.", "Gedankenlosigkeit als Gefahr.")
mc("Was ist ein Beispiel für „kollektive Verantwortung“?", ["Eine Gesellschaft trägt gemeinsam Verantwortung für den Umgang mit Klimawandel oder Geschichte.", "Ein Kind räumt sein Zimmer auf.", "Eine Person zahlt Miete.", "Ein Freund borgt Geld."], 0,
   "Manche Aufgaben können nur gemeinsam gelöst werden. Die Frage ist, wie die Verantwortung verteilt wird.", "Verantwortung vieler.")
mc("Welche Haltung beschreibt Toleranz richtig?", ["Andere Meinungen und Lebensweisen aushalten, die man selbst nicht teilt, solange sie die Rechte anderer achten", "Allem zustimmen", "Alles verbieten", "Gleichgültig sein"], 0,
   "tolerare = ertragen. Toleranz hat Grenzen: Sie endet, wo die Menschenwürde und Rechte anderer verletzt werden.", "Aushalten, nicht gutheißen.")
mc("Welches Beispiel zeigt die Grenzen der Toleranz?", ["Hetze gegen Menschen aufgrund ihrer Herkunft", "Ein anderer Musikgeschmack", "Eine andere Meinung zur Schulpolitik", "Ein anderes Hobby"], 0,
   "Nach dem „Toleranzparadox“ (Popper) darf eine tolerante Gesellschaft Intoleranz nicht unbegrenzt dulden, sonst zerstört sie sich selbst.", "Intoleranz gegen Menschen.")
tf("Nach dem Toleranzparadox von Karl Popper muss eine tolerante Gesellschaft auch Angriffe auf ihre Freiheit dulden.", False,
   "Falsch. Popper meint, dass Toleranz Grenzen haben muss, wenn sie sich nicht selbst abschaffen soll.", "Toleranz ist kein Freibrief.")
mc("Warum ist Bildung für die Demokratie wichtig?", ["Sie befähigt Menschen zu eigenem Urteil, zur Teilhabe und zur Kritik.", "Sie ersetzt Wahlen.", "Sie ist überflüssig.", "Sie schafft Gehorsam."], 0,
   "Kant verband Aufklärung mit Mündigkeit. Mündige Bürger können begründete Urteile fällen.", "Mündigkeit.")
mc("Welcher Wert steht im Mittelpunkt des Grundgesetzes (Art. 1)?", ["Die Würde des Menschen", "Das Eigentum", "Die Nation", "Die Mehrheit"], 0,
   "Art. 1 Abs. 1 GG: „Die Würde des Menschen ist unantastbar. Sie zu achten und zu schützen ist Verpflichtung aller staatlichen Gewalt.“", "Artikel 1.")
mc("Was bedeutet der Begriff „Rechtsstaat“?", ["Der Staat ist selbst an Gesetze gebunden und schützt die Rechte der Bürger.", "Der Staat steht über dem Recht.", "Nur rechts gilt.", "Es gibt keine Gerichte."], 0,
   "Zum Rechtsstaat gehören Grundrechte, Gewaltenteilung, unabhängige Gerichte und Rechtsschutz gegen den Staat.", "Staat unter dem Gesetz.")
multi("Welche Merkmale gehören zu einer Demokratie?", ["freie und geheime Wahlen", "Meinungs- und Pressefreiheit", "Gewaltenteilung", "Verbot der Opposition", "Zensur"], [0, 1, 2],
      "Das Verbot der Opposition und Zensur sind Kennzeichen autoritärer Systeme.", "Drei Merkmale.")
multi("Welche Beispiele zeigen politische Partizipation?", ["an einer Wahl teilnehmen", "eine Petition unterschreiben", "in einer Jugendvertretung mitarbeiten", "Wahlen boykottieren und nie darüber reden", "Streit auf der Straße anfangen"], [0, 1, 2],
      "Partizipation bedeutet Teilhabe an Entscheidungen auf legalem, friedlichem Weg.", "Drei legale Wege.")
order("Ordne den Weg eines Gesetzes in Deutschland (vereinfacht).", ["Gesetzentwurf wird eingebracht", "Bundestag berät und beschließt", "Bundesrat wirkt mit", "Bundespräsident unterzeichnet, Gesetz wird verkündet"],
      "Je nach Gesetz hat der Bundesrat ein Zustimmungs- oder Einspruchsrecht.", "Am Anfang steht der Entwurf.")
short("Wie nennt man die Abstimmung, bei der alle Wahlberechtigten direkt über eine Sachfrage entscheiden?", ["Volksentscheid", "der Volksentscheid", "Referendum", "Volksabstimmung"],
      "Auf Bundesebene sind Volksentscheide im Grundgesetz kaum vorgesehen, in den Ländern und Gemeinden dagegen schon.", "Das Volk entscheidet selbst.")
short("Wie nennt man die Regel, dass alle Wahlberechtigten gleiches Stimmgewicht haben („one person, one vote“)?", ["Gleichheit der Wahl", "gleiche Wahl", "Wahlgleichheit"],
      "Zu den Wahlrechtsgrundsätzen gehören: allgemein, unmittelbar, frei, gleich und geheim.", "Eine Stimme für jede Person.")
short("Wie heißt das Gericht, das über die Einhaltung des Grundgesetzes wacht?", ["Bundesverfassungsgericht", "das Bundesverfassungsgericht", "BVerfG"],
      "Es sitzt in Karlsruhe und kann Gesetze für verfassungswidrig erklären.", "Sitz in Karlsruhe.")
free("Ab welchem Alter sollten junge Menschen bei Wahlen mitentscheiden dürfen? Begründe deine Meinung mit mindestens zwei Argumenten.",
     "Ich finde, Wählen ab 16 ist sinnvoll, weil Jugendliche von Entscheidungen über Schule und Klima lange betroffen sind. Außerdem kann man früh Verantwortung lernen. Dagegen spricht, dass manche noch wenig Erfahrung haben, doch das gilt auch für viele Ältere.",
     ["Eine Position ist erkennbar.", "Es gibt mindestens zwei Argumente.", "Ein Gegenargument wird beachtet."])
free("Max Weber unterscheidet Gesinnungs- und Verantwortungsethik. Welche Haltung ist dir im Alltag näher? Begründe an einem Beispiel.",
     "Mir liegt die Verantwortungsethik näher. Wenn ich einer Freundin die Wahrheit sage, überlege ich, wie sie sich dabei fühlt und welche Folgen es hat. Prinzipien sind wichtig, aber ich möchte auch sehen, was meine Entscheidung bewirkt.",
     ["Eine Haltung wird gewählt.", "Ein Beispiel wird genannt.", "Der Bezug zu Weber ist erkennbar."])

# ------------------------------------------------------------------ Ökonomie, Wissenschaft, Nachhaltigkeit (11/12)
TOPICS.append({"id": "oekonomie", "name": "Ökonomie, Wissenschaft und Nachhaltigkeit", "grade": "11/12"})
topic("oekonomie")
mc("Was versteht man unter Wirtschaftsethik?", ["die Frage, nach welchen moralischen Maßstäben Unternehmen und Märkte handeln sollen", "eine Anleitung zum Reichwerden", "die Lehre vom Geld", "eine Steuerberatung"], 0,
   "Wirtschaftsethik fragt, wie Gewinnstreben, Verantwortung und Gerechtigkeit zusammenpassen.", "Moral und Markt.")
mc("Welches Ziel verfolgt die Soziale Marktwirtschaft in Deutschland?", ["freier Wettbewerb verbunden mit sozialem Ausgleich", "reine Planwirtschaft", "Abschaffung des Eigentums", "Verzicht auf Steuern"], 0,
   "Die Idee stammt von Alfred Müller-Armack und Ludwig Erhard: Der Markt soll leistungsfähig sein, der Staat soll Schwächere absichern.", "Wettbewerb und Sozialstaat.")
mc("Was beschreibt der Begriff „Corporate Social Responsibility“ (CSR)?", ["die gesellschaftliche Verantwortung von Unternehmen", "ein Marketinginstrument ohne Bedeutung", "eine Steuerart", "eine Sportart"], 0,
   "Unternehmen übernehmen Verantwortung für Mitarbeiter, Umwelt und Gesellschaft über das Gesetz hinaus. Das kann auch Imagepflege sein, wenn Taten fehlen.", "Unternehmen und Verantwortung.")
tf("Adam Smith sah im Eigeninteresse der Menschen immer nur Schaden für die Gesellschaft.", False,
   "Falsch. Smith meinte, dass durch Wettbewerb Eigeninteresse oft zum Nutzen aller beitragen kann („unsichtbare Hand“). Er forderte aber auch Moral und Regeln.", "Bekanntes Bild: unsichtbare Hand.")
mc("Was meint die „unsichtbare Hand“ bei Adam Smith?", ["Wenn jeder seinen Vorteil sucht, kann daraus durch den Markt ein Nutzen für alle entstehen.", "Ein Dieb im Dunkeln.", "Der Staat greift ein.", "Ein Zaubertrick."], 0,
   "Smith schrieb „Der Wohlstand der Nationen“ (1776). Das Bild ist umstritten und wird heute auch kritisch gesehen.", "Markt lenkt das Eigeninteresse.")
mc("Welcher Konflikt ist typisch für Ökonomie und Moral?", ["Gewinnmaximierung gegenüber fairen Löhnen und Umweltschutz", "Sport gegen Musik", "Schule gegen Freizeit", "Kunst gegen Wissenschaft"], 0,
   "Unternehmen stehen oft zwischen dem Ziel, Kosten zu senken, und dem Anspruch, Menschen und Umwelt zu schützen.", "Profit und Verantwortung.")
match("Ordne den Begriff der Erklärung zu.", [["Fairer Handel", "Erzeuger bekommen Preise, von denen sie leben können"], ["Lieferkette", "Weg eines Produkts vom Rohstoff bis zum Käufer"], ["Lieferkettengesetz", "Unternehmen sollen Menschenrechte bei Zulieferern achten"], ["Verbraucherverantwortung", "Kaufentscheidungen haben Folgen für Menschen und Umwelt"]],
      "In Deutschland verpflichtet das Lieferkettensorgfaltspflichtengesetz große Unternehmen seit 2023, auf Menschenrechte und Umwelt in ihren Lieferketten zu achten.", "Vier Begriffe zu Handel und Verantwortung.")
mc("Welche Aussage über Verbraucherverantwortung trifft zu?", ["Kaufentscheidungen können Arbeitsbedingungen und Umwelt beeinflussen, die Verantwortung liegt aber nicht allein bei Verbrauchern.", "Verbraucher haben keinen Einfluss.", "Nur Unternehmen sind verantwortlich.", "Nur der Staat ist verantwortlich."], 0,
   "Politik, Unternehmen und Verbraucher tragen gemeinsam Verantwortung. Das nennt man geteilte Verantwortung.", "Mehrere Ebenen.")
mc("Wie definiert der Brundtland-Bericht (1987) nachhaltige Entwicklung?", ["Entwicklung, die die Bedürfnisse der Gegenwart befriedigt, ohne künftigen Generationen die Möglichkeit zu nehmen, ihre Bedürfnisse zu befriedigen", "Wachstum um jeden Preis", "Verzicht auf alle Technik", "Rückkehr zur Steinzeit"], 0,
   "Der Bericht der UN-Kommission unter Gro Harlem Brundtland machte den Begriff weltbekannt.", "Zukunft nicht verbauen.")
cloze("Nachhaltigkeit hat drei Säulen: ___ , Ökonomie und ___ .", [["Ökologie", "Umwelt"], ["Soziales", "Gesellschaft"]],
      "Nachhaltig ist, was Umwelt, Wirtschaft und soziale Gerechtigkeit zugleich im Blick hat.", "Umwelt, Wirtschaft, ...")
short("Ergänze den Grundgedanken, aus dem der Begriff „Nachhaltigkeit“ in der Forstwirtschaft des 18. Jahrhunderts entstand: Man darf nur so viel Holz schlagen, wie ...", ["nachwächst", "nachwachsen kann", "wieder nachwächst"],
      "Hans Carl von Carlowitz schrieb 1713 über „nachhaltende Nutzung“ des Waldes. Das ist die Wurzel des heutigen Begriffs.", "Kein Raubbau.")
mc("Welche Organisation verabschiedete 2015 die 17 Ziele für nachhaltige Entwicklung (SDGs)?", ["Die Vereinten Nationen", "Die Olympischen Spiele", "Die FIFA", "Der Bundestag"], 0,
   "Die Agenda 2030 enthält u. a. Ziele zu Armut, Bildung, Klimaschutz und Gerechtigkeit.", "Agenda 2030.")
mc("Was ist ein Beispiel für ein SDG?", ["Keine Armut", "Mehr Süßigkeiten", "Schnelleres Internet nur für Reiche", "Weniger Ferien"], 0,
   "SDG 1 lautet „Keine Armut“. Weitere Ziele sind u. a. Gesundheit, hochwertige Bildung, Geschlechtergleichheit und Klimaschutz.", "Erstes von 17 Zielen.")
mc("Was bedeutet der „ökologische Fußabdruck“?", ["Ein Maß dafür, wie viel Fläche und Ressourcen ein Mensch oder eine Gruppe für den eigenen Lebensstil braucht", "Ein Abdruck im Schlamm", "Die Größe eines Schuhs", "Ein Naturschutzgebiet"], 0,
   "Wenn alle Menschen so leben würden wie in Deutschland, wären mehrere Erden nötig.", "Ressourcen pro Person.")
mc("Wer entwickelte die „Ethik der Verantwortung“ für die technologische Zivilisation?", ["Hans Jonas", "Aristoteles", "Epikur", "Max Weber"], 0,
   "Hans Jonas schrieb 1979 „Das Prinzip Verantwortung“: Die Macht der Technik verlangt eine neue Ethik, die auch künftige Generationen und die Natur einbezieht.", "Philosoph, schrieb über die technische Zivilisation.")
mc("Wie lautet der „ökologische Imperativ“ von Hans Jonas?", ["Handle so, dass die Wirkungen deiner Handlung verträglich sind mit der Permanenz echten menschlichen Lebens auf Erden.", "Handle so, dass dein Gewinn maximal ist.", "Handle so, dass du gefällst.", "Handle so, dass es niemand merkt."], 0,
   "Jonas wandelt Kants Imperativ ab: Maßstab ist, dass menschliches Leben auf der Erde auch künftig möglich bleibt.", "Anknüpfung an Kant.")
tf("Nach Hans Jonas tragen wir nur Verantwortung für Menschen, die jetzt leben.", False,
   "Falsch. Jonas fordert Verantwortung auch für künftige Generationen und die Natur, weil unser Handeln weit in die Zukunft wirkt.", "Zukunftsethik.")
mc("Was bedeutet „Generationengerechtigkeit“?", ["Die heutige Generation soll künftigen Generationen keine unfairen Lasten hinterlassen.", "Alle sind gleich alt.", "Rente ab 18.", "Kinder entscheiden alles."], 0,
   "Das Bundesverfassungsgericht entschied 2021, dass das Klimaschutzgesetz die Freiheitsrechte künftiger Generationen nicht unverhältnismäßig belasten darf.", "Fairness über die Zeit.")
mc("Was ist ein „Rebound-Effekt“?", ["Effizienzgewinne werden durch höheren Verbrauch teilweise oder ganz aufgezehrt.", "Ein Rückschlag im Sport.", "Ein Preisrückgang.", "Ein Schulabschluss."], 0,
   "Beispiel: Sparsame Lampen führen dazu, dass man mehr Lampen länger brennen lässt.", "Mehr Effizienz, mehr Verbrauch.")
mc("Welches Beispiel zeigt „nachhaltigen Konsum“?", ["Reparieren, gebraucht kaufen und Produkte lange nutzen", "Jedes Jahr ein neues Handy", "Einwegverpackungen horten", "Lebensmittel wegwerfen"], 0,
   "Nachhaltiger Konsum bedeutet, Ressourcen zu schonen und Müll zu vermeiden.", "Weniger kaufen, länger nutzen.")
mc("Was beschreibt der Begriff „Kreislaufwirtschaft“?", ["Produkte und Rohstoffe werden möglichst lange genutzt, repariert und wiederverwertet.", "Eine Fahrradtour.", "Ein Geldkreislauf.", "Eine Mode."], 0,
   "Das Gegenmodell ist die „Wegwerfwirtschaft“: herstellen, benutzen, entsorgen.", "Recyceln und Weiternutzen.")
mc("Was ist mit „Wachstumskritik“ gemeint?", ["die Frage, ob unbegrenztes Wirtschaftswachstum auf einem begrenzten Planeten möglich und wünschenswert ist", "die Kritik an Pflanzen", "die Kritik an Größe", "die Kritik an Preisen"], 0,
   "Befürworter von „Degrowth“ oder „Postwachstum“ verlangen andere Wohlstandsmaße. Gegner betonen, dass Wachstum Armut bekämpft.", "Grenzen des Wachstums.")
mc("Wie heißt der Bericht des Club of Rome von 1972, der auf Grenzen des Wachstums hinwies?", ["Die Grenzen des Wachstums", "Der Wohlstand der Nationen", "Das Kapital", "Die Zukunft ist jetzt"], 0,
   "Der Bericht warnte, dass bei ungebremstem Wachstum Rohstoffe und Umwelt an Grenzen stoßen.", "Titel nennt Grenzen.")
mc("Welche Frage stellt die „Wissenschaftsethik“?", ["Welche Forschung ist moralisch vertretbar und wer trägt Verantwortung für ihre Folgen?", "Wie viel kostet ein Labor?", "Welche Note bekommt ein Student?", "Welche Zeitschrift ist beliebt?"], 0,
   "Forschende stehen vor Fragen wie Tierversuche, Gentechnik oder künstliche Intelligenz.", "Forschung und Verantwortung.")
mc("Welche Position vertritt die These „Wissenschaft ist wertfrei“?", ["Wissenschaftliche Aussagen beschreiben, wie die Welt ist, und enthalten keine Werturteile.", "Wissenschaft ist immer gut.", "Wissenschaft bestimmt, was moralisch ist.", "Wissenschaft ist nie wahr."], 0,
   "Max Weber forderte Werturteilsfreiheit für wissenschaftliche Aussagen. Kritiker sagen: Auch Auswahl und Anwendung von Forschung sind wertgebunden.", "Weber und die Werturteilsfreiheit.")
mc("Welches Beispiel zeigt ein Dilemma zwischen Wissenschaft und Wirtschaft?", ["Ein Unternehmen finanziert Forschung und möchte Ergebnisse geheim halten, die seinem Produkt schaden.", "Ein Schüler schreibt ein Referat.", "Eine Bibliothek wird renoviert.", "Eine Uni feiert ein Fest."], 0,
   "Wenn Geldgeber Einfluss auf Ergebnisse nehmen, gerät die Unabhängigkeit der Forschung in Gefahr.", "Wer bezahlt, bestimmt?")
mc("Was ist ein „Interessenkonflikt“ in der Forschung?", ["Wenn persönliche oder finanzielle Interessen die Unabhängigkeit der Arbeit gefährden können", "Ein Streit unter Freunden", "Ein Fehler beim Messen", "Ein Preisnachlass"], 0,
   "Forschende müssen mögliche Interessenkonflikte offenlegen, damit andere Ergebnisse besser einschätzen können.", "Offenlegung ist wichtig.")
mc("Warum ist Transparenz bei Forschungsdaten wichtig?", ["Andere können Ergebnisse überprüfen und Fehler oder Fälschungen erkennen.", "Damit niemand sie kopiert.", "Damit sie geheim bleiben.", "Weil es lustig ist."], 0,
   "Nachprüfbarkeit ist ein Kern der Wissenschaft. Datenfälschung ist Wissenschaftsbetrug.", "Prüfbarkeit.")
mc("Was ist ein „Dual-Use“-Problem?", ["Forschung kann sowohl nützlich als auch missbräuchlich verwendet werden.", "Ein Gerät mit zwei Steckern.", "Zwei Lehrer in einem Raum.", "Eine Doppelstunde."], 0,
   "Beispiele: Chemikalien, die Medikament oder Waffe sein können, oder Software für Gesichtserkennung.", "Zwei mögliche Verwendungen.")
mc("Welches Beispiel ist ein Dual-Use-Gut?", ["Ein Verfahren zur Veränderung von Viren, das für Impfstoffe, aber auch für Waffen genutzt werden könnte", "Ein Bleistift", "Ein Sportplatz", "Ein Kochbuch"], 0,
   "Bei solchen Technologien müssen Nutzen und Risiken abgewogen und Regeln gefunden werden.", "Nutzen und Missbrauch.")
mc("Was beschreibt das Vorsorgeprinzip?", ["Bei möglichen schweren Schäden soll man handeln, auch wenn die Wissenschaft noch nicht sicher ist.", "Man darf nie forschen.", "Man wartet, bis alle Beweise vorliegen.", "Man ignoriert Risiken."], 0,
   "Das Vorsorgeprinzip ist Grundlage von Umwelt- und Gesundheitsrecht, z. B. bei der Zulassung neuer Stoffe.", "Lieber vorbeugen.")
mc("Was beschreibt das Verursacherprinzip im Umweltrecht?", ["Wer Umweltschäden verursacht, trägt die Kosten für Vermeidung und Beseitigung.", "Der Staat zahlt immer.", "Nur die Opfer zahlen.", "Niemand zahlt."], 0,
   "So sollen Umweltkosten nicht auf die Allgemeinheit abgewälzt werden.", "Wer verursacht, zahlt.")
mc("Welches Instrument soll Klimaschäden einen Preis geben?", ["CO₂-Preis", "Handyvertrag", "Kinokarte", "Busfahrschein"], 0,
   "Ein Preis auf Treibhausgase soll Anreize schaffen, weniger auszustoßen. Seine soziale Gestaltung wird politisch debattiert.", "Preis für Emissionen.")
mc("Welche Aussage über „Greenwashing“ ist richtig?", ["Unternehmen stellen sich umweltfreundlicher dar, als sie tatsächlich handeln.", "Reinigung mit grüner Seife.", "Ein Umweltpreis.", "Ein Gartenfest."], 0,
   "Verbraucher sollten Aussagen über Nachhaltigkeit prüfen, z. B. anhand unabhängiger Siegel und konkreter Angaben.", "Grün angestrichen.")
match("Ordne den Grundsatz der Umweltpolitik zu.", [["Vorsorgeprinzip", "Schäden vermeiden, bevor sie sicher bewiesen sind"], ["Verursacherprinzip", "Wer schädigt, trägt die Kosten"], ["Kooperationsprinzip", "Staat, Wirtschaft und Gesellschaft arbeiten zusammen"], ["Nachhaltigkeitsprinzip", "Ressourcen so nutzen, dass sie künftig reichen"]],
      "Diese Grundsätze prägen das deutsche und europäische Umweltrecht.", "Vier Prinzipien.")
tf("Nachhaltigkeit betrifft nur die Umwelt.", False,
   "Falsch. Zur Nachhaltigkeit gehören auch soziale Gerechtigkeit und wirtschaftliche Stabilität (drei Säulen).", "Drei Säulen.")
tf("Technischer Fortschritt allein löst alle Umweltprobleme.", False,
   "Falsch. Technik kann helfen, aber auch neue Probleme schaffen. Meist braucht es technische, politische und persönliche Veränderungen.", "Technik ist nicht alles.")
tf("Fairer Handel will, dass Erzeuger in ärmeren Ländern faire Preise und bessere Arbeitsbedingungen erhalten.", True,
   "Richtig. Siegel wie Fairtrade stehen für Mindestpreise, Prämien und Standards.", "Gerechte Preise.")
tf("Ein hohes Bruttoinlandsprodukt (BIP) zeigt allein, dass es allen Menschen gut geht.", False,
   "Falsch. Das BIP misst die Wirtschaftsleistung, aber nicht Verteilung, Gesundheit, Bildung oder Umweltqualität. Deshalb gibt es auch andere Wohlstandsmaße.", "Zahl ist nicht alles.")
multi("Welche Maßnahmen fördern nachhaltiges Wirtschaften?", ["Recycling und Reparatur", "erneuerbare Energien", "faire Löhne in der Lieferkette", "Wegwerfprodukte", "Raubbau an Rohstoffen"], [0, 1, 2],
      "Nachhaltig ist, was Ressourcen schont und Menschen gerecht behandelt.", "Drei sind nachhaltig.")
multi("Welche Fragen gehören zur Wissenschaftsethik?", ["Dürfen Tierversuche stattfinden?", "Wie schützt man die Daten von Versuchspersonen?", "Wie geht man mit Dual-Use-Forschung um?", "Wie hoch ist das Gehalt eines Lehrers?", "Welche Farbe hat ein Laborkittel?"], [0, 1, 2],
      "Wissenschaftsethik fragt nach moralischen Grenzen und Verantwortung der Forschung.", "Drei ethische Fragen.")
order("Ordne die Schritte einer ethischen Bewertung einer neuen Technologie.", ["Chancen und Risiken sammeln", "Betroffene Gruppen bestimmen", "Werte und Prinzipien abwägen", "eine begründete Empfehlung formulieren"],
      "Bei Technikfolgenabschätzung arbeiten Fachleute, Politik und Öffentlichkeit zusammen.", "Beginne mit der Faktensammlung.")
short("Wie heißt die Abkürzung für die 17 Ziele für nachhaltige Entwicklung der UN?", ["SDG", "SDGs", "Sustainable Development Goals"],
      "SDG steht für Sustainable Development Goals.", "Drei Buchstaben.")
short("Wie nennt man einen Anbau- und Wirtschaftsstil, der Boden, Wasser und Artenvielfalt schont und auf Chemie weitgehend verzichtet?", ["ökologische Landwirtschaft", "Ökolandbau", "Biolandbau", "biologische Landwirtschaft"],
      "Ökolandbau ist in der EU gesetzlich geregelt und kontrolliert.", "Bio.")
short("Wie nennt man ein Wirtschaftssystem ohne Preise vom Markt, in dem der Staat plant, was produziert wird?", ["Planwirtschaft", "die Planwirtschaft", "Zentralverwaltungswirtschaft"],
      "Die DDR und die Sowjetunion hatten Planwirtschaften. Die Bundesrepublik wählte die Soziale Marktwirtschaft.", "Staatliche Planung.")
free("Würdest du für ein Produkt, das fair und nachhaltig hergestellt wurde, mehr Geld bezahlen? Wann ja, wann nein? Begründe.",
     "Ich würde für Kleidung oder Kaffee etwas mehr zahlen, wenn ich weiß, dass Arbeiter fair bezahlt werden. Bei sehr teuren Dingen müsste ich genau prüfen, ob das Siegel glaubwürdig ist. Ich finde auch, dass der Staat Regeln setzen sollte, nicht nur die Käufer.",
     ["Eine Position ist erkennbar.", "Die Begründung enthält Kosten und Nutzen.", "Die Rolle von Verbrauchern, Unternehmen oder Staat wird bedacht."])
free("Forschung kann Menschen helfen, aber auch Schaden anrichten. Wer sollte entscheiden, welche Forschung erlaubt ist? Begründe deine Meinung.",
     "Ich finde, dass nicht allein Forschende entscheiden sollten, sondern auch Ethikräte, Politik und Öffentlichkeit mitreden. So werden verschiedene Interessen beachtet. Zu strenge Regeln könnten dagegen sinnvolle Forschung verhindern.",
     ["Eine Position ist erkennbar.", "Ein Vorschlag, wer entscheidet, ist genannt.", "Vor- und Nachteile werden bedacht."])

mc("Warum gilt der Satz „Es gibt kein richtiges Leben im falschen“ nicht als Rechtfertigung, das eigene Handeln nicht zu ändern?", ["Auch kleine Schritte können wirken und politische Veränderungen unterstützen; Perfektion ist nicht die Bedingung für Verantwortung.", "Weil Handeln nie etwas bewirkt.", "Weil nur Politik zählt.", "Weil alles egal ist."], 0,
   "Der Satz stammt von Theodor W. Adorno. In der Nachhaltigkeitsdebatte wird er oft zitiert. Verantwortung heißt, im Rahmen der eigenen Möglichkeiten zu handeln.", "Perfektion ist nicht nötig.")

# ------------------------------------------------------------------ Religionsphilosophie (11/12)
TOPICS.append({"id": "religionsphilo", "name": "Was darf ich hoffen? Religionsphilosophie", "grade": "11/12"})
topic("religionsphilo")
mc("Womit beschäftigt sich die Religionsphilosophie?", ["Sie fragt mit den Mitteln der Vernunft nach Gott, Glauben, Religion und letzten Fragen, ohne Glauben vorauszusetzen.", "Sie lehrt den Glauben an eine bestimmte Religion.", "Sie verbietet religiöse Fragen.", "Sie sammelt Gebete."], 0,
   "Religionsphilosophie prüft Argumente für und gegen religiöse Aussagen. Sie ist von der Theologie zu unterscheiden, die vom Glauben ausgeht.", "Philosophisches Nachdenken über Religion.")
mc("Was versteht man unter „Transzendenz“?", ["das, was über die erfahrbare Welt hinausgeht", "ein Gerät", "das Erdinnere", "ein Gefühl der Müdigkeit"], 0,
   "Transzendent heißt „hinübersteigend“. Religionen beziehen sich auf eine Wirklichkeit jenseits des Sichtbaren, etwa Gott oder das Göttliche.", "trans = jenseits")
mc("Was meint „Immanenz“ im Gegensatz zur Transzendenz?", ["das, was innerhalb der erfahrbaren Welt bleibt", "Götter", "Ewigkeit", "Zufall"], 0,
   "Immanent heißt „innewohnend“: Alles, was in Raum und Zeit erfahrbar ist.", "in der Welt bleiben.")
match("Ordne die Haltungen zur Gottesfrage zu.", [["Theismus", "Glaube an einen persönlichen Gott"], ["Atheismus", "Überzeugung, dass es keinen Gott gibt"], ["Agnostizismus", "Haltung, dass man über Gott nichts wissen kann"], ["Pantheismus", "Gott und Natur sind eins"]],
      "Die Begriffe beschreiben unterschiedliche Antworten auf die Frage nach Gott, ohne sie zu bewerten.", "Vier Haltungen.")
short("Wie nennt man die Haltung, dass sich über die Existenz Gottes nichts Sicheres wissen lässt?", ["Agnostizismus", "der Agnostizismus", "Agnostik"],
      "Der Begriff geht auf Thomas Henry Huxley zurück (19. Jh.). Agnostiker legen sich weder auf Glauben noch auf Ablehnung fest.", "a-gnosis = Nichtwissen.")
mc("Welche Funktion kann Religion für Menschen haben?", ["Sinn stiften, Orientierung geben, Gemeinschaft bilden und Trost spenden", "Menschen zum Schweigen bringen", "Wissenschaft ersetzen", "Steuern erheben"], 0,
   "Religion kann Antworten auf Fragen nach Sinn, Leid, Tod und Moral geben. Wie jeder Mensch dazu steht, bleibt seine freie Entscheidung.", "Sinn, Halt, Gemeinschaft.")
mc("Was ist mit „Religion als Kulturträger“ gemeint?", ["Religion prägt Feste, Kunst, Musik, Sprache, Recht und Bräuche einer Gesellschaft.", "Religion trägt Kulturen weg.", "Religion ist nur privat.", "Religion hat keine Spuren."], 0,
   "Viele Feiertage, Kirchen, Moscheen, Synagogen, Gemälde oder Redewendungen haben religiöse Wurzeln.", "Spuren in der Kultur.")
mc("Welche Religionsfreiheit garantiert das Grundgesetz?", ["Man darf glauben oder nicht glauben und seine Religion ausüben (Art. 4).", "Man muss einer Kirche angehören.", "Nur eine Religion ist erlaubt.", "Religion ist verboten."], 0,
   "Art. 4 GG schützt Glaubens-, Gewissens- und Bekenntnisfreiheit sowie die ungestörte Religionsausübung.", "Artikel 4.")
mc("Was bedeutet „weltanschauliche Neutralität des Staates“?", ["Der Staat bevorzugt keine Religion oder Weltanschauung.", "Der Staat hat keine Gesetze.", "Der Staat verbietet Religionen.", "Der Staat macht nur Religionspolitik."], 0,
   "Neutralität heißt nicht, Religion auszublenden: Der Staat gewährleistet Freiheit für alle Überzeugungen.", "Gleichbehandlung.")
mc("Was ist ein Gottesbeweis?", ["ein philosophischer Versuch, die Existenz Gottes durch Argumente zu begründen", "ein Foto von Gott", "ein Experiment im Labor", "eine Verordnung"], 0,
   "Gottesbeweise gibt es seit der Antike. Kant hat gezeigt, dass sie nicht zwingend sind.", "Beweis durch Vernunft.")
mc("Worauf beruht der kosmologische Gottesbeweis?", ["Alles hat eine Ursache; am Anfang der Kette muss eine erste Ursache stehen.", "Alle sind schön.", "Gott hat gesprochen.", "Es regnet."], 0,
   "Aristoteles und Thomas von Aquin argumentierten mit der ersten Ursache (unbewegter Beweger). Kritiker fragen, warum die Kette nicht unendlich sein kann oder was Gott verursacht hat.", "Erste Ursache.")
mc("Worauf beruht der teleologische Gottesbeweis?", ["Die Zweckmäßigkeit und Ordnung in der Natur weist auf einen Planer hin.", "Der Mensch hat Geld.", "Es gibt Berge.", "Alles ist zufällig."], 0,
   "Der Uhrmacher-Vergleich von William Paley (1802): Wie eine Uhr einen Uhrmacher voraussetzt, setze die Natur einen Schöpfer voraus. Darwins Evolutionstheorie bietet eine natürliche Erklärung.", "telos = Ziel, Zweck.")
mc("Was besagt der ontologische Gottesbeweis von Anselm von Canterbury?", ["Gott ist das, worüber hinaus nichts Größeres gedacht werden kann, und das müsse auch existieren.", "Gott ist ein Mensch.", "Gott liegt im Wald.", "Gott ist ein Gerücht."], 0,
   "Der Beweis schließt allein aus dem Begriff Gottes auf seine Existenz. Kant kritisierte: Existenz ist kein Merkmal, das einem Begriff hinzugefügt werden kann.", "Beweis aus dem Begriff.")
match("Ordne den Beweis seiner Grundidee zu.", [["kosmologischer Beweis", "Erste Ursache der Welt"], ["teleologischer Beweis", "Zweckmäßige Ordnung der Natur"], ["ontologischer Beweis", "Existenz aus dem Begriff Gottes"], ["moralischer Beweis", "Gott als Garant der Moral und Gerechtigkeit"]],
      "Kant hielt die ersten drei Beweise für nicht stichhaltig. Gott könne aber ein Postulat (Annahme) der praktischen Vernunft sein.", "Vier Gottesbeweise.")
tf("Immanuel Kant hielt die klassischen Gottesbeweise für zwingend richtig.", False,
   "Falsch. Kant kritisierte sie in der „Kritik der reinen Vernunft“: Über die Grenzen möglicher Erfahrung hinaus kann die Vernunft nichts sicher beweisen. Gott, Freiheit und Unsterblichkeit sind für ihn Postulate der praktischen Vernunft.", "Kant zeigt Grenzen.")
mc("Was ist die „Wette Pascals“?", ["Pascal argumentiert, dass es vernünftig ist, auf Gott zu setzen, weil der mögliche Gewinn unendlich ist und der Einsatz gering.", "Eine Wette auf ein Pferd.", "Eine Geldwette in der Kirche.", "Ein Würfelspiel."], 0,
   "Blaise Pascal (17. Jh.) will nicht beweisen, dass Gott existiert, sondern zeigen, dass Glauben eine kluge Entscheidung unter Unsicherheit sei. Kritiker bezweifeln die Annahmen.", "Entscheidung unter Unsicherheit.")
mc("Was versteht man unter „Theodizee“?", ["die Frage, wie ein guter und allmächtiger Gott das Übel und Leid in der Welt zulassen kann", "ein Tempel", "ein Gebet", "ein Fest"], 0,
   "Der Begriff geht auf Leibniz (1710) zurück: „Rechtfertigung Gottes“. Die Frage gehört zu den schwierigsten der Religionsphilosophie.", "theos = Gott, dike = Recht.")
mc("Wer prägte den Begriff „Theodizee“?", ["Gottfried Wilhelm Leibniz", "Immanuel Kant", "Ludwig Feuerbach", "Bertrand Russell"], 0,
   "Leibniz versuchte zu zeigen, dass unsere Welt die „beste aller möglichen Welten“ sei.", "Philosoph und Mathematiker aus Leipzig.")
mc("Was sagt Leibniz über die Welt?", ["Sie ist die beste aller möglichen Welten.", "Sie ist die schlechteste.", "Sie ist ein Traum.", "Sie ist zufällig."], 0,
   "Leibniz meinte, dass Gott unter allen möglichen Welten die beste wählte. Voltaire verspottete diese Idee im Roman „Candide“.", "Optimismus.")
mc("Welche Antwort auf die Theodizee-Frage betont die menschliche Freiheit?", ["Das Leid kommt zum Teil von menschlichen Entscheidungen; Freiheit ist wertvoll, schließt aber Missbrauch ein.", "Gott ist böse.", "Es gibt kein Leid.", "Das Leid ist zufällig."], 0,
   "Kritiker wenden ein, dass dies Naturkatastrophen nicht erklärt.", "Freiheitsverteidigung.")
mc("Welche Religion kennt keine Gottesvorstellung im engeren Sinn, sondern betont einen Weg zur Befreiung vom Leid?", ["Buddhismus", "Islam", "Judentum", "Christentum"], 0,
   "Der Buddhismus lehrt Wege zum Ende des Leidens. Ob man ihn als Religion oder Philosophie versteht, wird diskutiert.", "Siddhartha Gautama.")
mc("Welche These vertritt Ludwig Feuerbach in „Das Wesen des Christentums“ (1841)?", ["Der Mensch erschafft Gott nach seinem Bild: Gott ist eine Projektion menschlicher Wünsche und Eigenschaften.", "Gott hat den Menschen erschaffen.", "Religion ist wertlos.", "Es gibt keine Gefühle."], 0,
   "Feuerbach sieht in Religion die Projektion menschlicher Wesenseigenschaften wie Liebe und Vernunft. Daran knüpfte später Karl Marx an.", "Projektionstheorie.")
cloze("Feuerbach meint, dass Gott eine ___ des Menschen ist: Der Mensch überträgt seine Wünsche auf ein ___ Wesen.", [["Projektion"], ["höheres", "göttliches", "übermenschliches"]],
      "Die Projektionstheorie erklärt Religion aus menschlichen Bedürfnissen, sie beweist aber nicht, dass es Gott nicht gibt.", "Projektion = Übertragung.")
mc("Welche Aussage kritisiert Bertrand Russell in „Warum ich kein Christ bin“?", ["Er hält christliche Lehren und Gottesbeweise nicht für überzeugend und kritisiert religiöse Dogmen.", "Er bekennt sich zum Glauben.", "Er verteidigt die Kirche.", "Er ist Mönch."], 0,
   "Russell (1927) argumentierte aus rationaler Sicht; er sah Religion teils auf Angst und Autorität gegründet. Gläubige Denker widersprechen.", "Britischer Philosoph und Mathematiker.")
mc("Was ist ein Argument gegen den Gottesbeweis „von der ersten Ursache“?", ["Es bleibt offen, warum die Kette der Ursachen nicht ohne Anfang sein kann oder was Gott verursacht hat.", "Gott hat Namen.", "Ursachen gibt es nicht.", "Es regnet oft."], 0,
   "Solche Gegenargumente zeigen, dass Gottesbeweise nicht unumstritten sind.", "Der Regress.")
mc("Was bedeutet die Aussage „Gott ist tot“ bei Nietzsche?", ["Der Glaube an den christlichen Gott verliert in der modernen Gesellschaft seine bindende Kraft, und damit müssen Werte neu begründet werden.", "Gott ist gestorben.", "Nietzsche wollte Kirchen anzünden.", "Alle Menschen sind Atheisten."], 0,
   "Nietzsche (1882, „Die fröhliche Wissenschaft“) beschreibt einen kulturellen Umbruch und fragt nach den Folgen für Moral und Sinn.", "Diagnose, kein Jubel.")
mc("Welche Frage steht im Mittelpunkt von Sinnentwürfen auch ohne Religion?", ["Wofür lohnt es sich zu leben?", "Wer wird Meister?", "Wie viel kostet das?", "Welche Hausaufgaben gibt es?"], 0,
   "Auch humanistische und existenzialistische Antworten suchen Sinn ohne Gott, z. B. in Verantwortung, Liebe, Arbeit und Gemeinschaft.", "Sinnfrage.")
mc("Welche Position vertritt der Humanismus?", ["Der Mensch und seine Würde stehen im Mittelpunkt; Moral wird ohne Berufung auf Gott begründet.", "Der Mensch ist unwichtig.", "Götter bestimmen alles.", "Natur hat keinen Wert."], 0,
   "Humanismus gibt es religiös und nichtreligiös. Er betont Vernunft, Bildung und Menschenrechte.", "humanus = menschlich")
mc("Wie lässt sich das Verhältnis von Wissenschaft und Religion beschreiben?", ["Es wird unterschiedlich gesehen: als Konflikt, als getrennte Bereiche oder als mögliche Ergänzung.", "Es gibt nur Streit.", "Es gibt keine Verbindung.", "Wissenschaft ist Religion."], 0,
   "Der Konflikt entzündet sich z. B. an Evolutionstheorie und Schöpfungsglauben. Viele Wissenschaftler sind gläubig; viele Gläubige akzeptieren die Evolution.", "Drei Modelle: Konflikt, Trennung, Dialog.")
mc("Wie lautet die „NOMA“-Position (Stephen Jay Gould) zum Verhältnis von Wissenschaft und Religion?", ["Beide haben getrennte Zuständigkeiten: Wissenschaft für Tatsachen, Religion für Sinn und Werte.", "Beide sind identisch.", "Beide sind verfeindet.", "Beide sind überflüssig."], 0,
   "NOMA steht für „non-overlapping magisteria“, also nicht überlappende Lehrbereiche. Kritiker bezweifeln die saubere Trennung.", "Getrennte Zuständigkeiten.")
mc("Welcher Konflikt entsteht im Streit zwischen Kreationismus und Evolutionstheorie?", ["Wörtliche Auslegung der Schöpfungserzählung gegen naturwissenschaftliche Erklärung der Artentstehung", "Streit um Preise", "Streit um Namen", "Streit um Noten"], 0,
   "Viele religiöse Menschen verstehen die Schöpfungserzählungen bildlich-symbolisch und sehen keinen Widerspruch zur Evolution.", "Wörtliche gegen symbolische Auslegung.")
mc("Welche Aufgabe haben Religionen in einer pluralistischen Gesellschaft?", ["Zum Dialog beitragen und die Freiheitsrechte anderer achten", "Andere zum Glauben zwingen", "Sich abschotten", "Wissenschaft verbieten"], 0,
   "Zusammenleben gelingt, wenn alle die Menschenrechte achten, auch die Rechte Andersglaubender.", "Dialog und Respekt.")
mc("Was ist ein „Fundamentalismus“ in der Religion?", ["die Haltung, die eigene Lehre wörtlich und unveränderlich für allein gültig zu halten und andere Sichtweisen abzuwerten", "jede Frömmigkeit", "Vielfalt", "Toleranz"], 0,
   "Fundamentalismus gibt es in vielen Religionen und auch in nichtreligiösen Weltanschauungen. Gläubigsein ist nicht gleich Fundamentalismus.", "Absolutheitsanspruch.")
mc("Was verlangt die Ringparabel in Lessings „Nathan der Weise“?", ["Toleranz: Die Wahrheit der Religionen soll sich im menschlichen Handeln zeigen.", "Die Ablehnung aller Religionen.", "Die Überlegenheit des Christentums.", "Die Überlegenheit des Islam."], 0,
   "Drei Söhne erben einen Ring, dessen Echtheit nicht feststellbar ist. Der Richter rät, durch Liebe und Menschlichkeit zu zeigen, welcher Ring wirkt.", "Drei Ringe, drei Religionen.")
tf("Die Religionsphilosophie kann die Frage nach der Existenz Gottes mit wissenschaftlicher Sicherheit beantworten.", False,
   "Falsch. Auch in der Philosophie bleibt die Frage umstritten. Viele halten sie weder beweisbar noch widerlegbar.", "Offene Frage.")
tf("Religiöse Überzeugungen stehen nach dem Grundgesetz unter dem Schutz der Religionsfreiheit.", True,
   "Richtig. Die Religionsfreiheit endet aber dort, wo die Grundrechte anderer verletzt werden.", "Art. 4 GG.")
tf("Respekt gegenüber Andersgläubigen bedeutet, deren Überzeugung inhaltlich teilen zu müssen.", False,
   "Falsch. Respekt heißt, Menschen und ihre Freiheit zu achten, auch wenn man ihre Überzeugung nicht teilt.", "Achtung, nicht Zustimmung.")
mc("Welche Frage gehört zu den „letzten Fragen“?", ["Was kommt nach dem Tod?", "Was gibt es zum Mittag?", "Wo ist die Haltestelle?", "Welche Jacke passt?"], 0,
   "Letzte Fragen betreffen Sinn, Tod, Leid, Schuld und Hoffnung. Darauf gibt es nach dem Lehrplan keine allgemein gültigen Antworten, sondern Antwortversuche.", "Sinn, Tod, Leid.")
multi("Welche Aussagen beschreiben Funktionen von Religion?", ["Orientierung und Sinn geben", "Gemeinschaft stiften", "Trost und Hoffnung bieten", "Mathematikaufgaben lösen", "Wetter vorhersagen"], [0, 1, 2],
      "Religion bietet Deutungsrahmen für Lebens- und Sinnfragen. Mathematik und Wetter sind Gegenstand von Wissenschaft.", "Drei Funktionen.")
multi("Welche Positionen sind Kritiken an Religion?", ["Religion ist eine Projektion menschlicher Wünsche (Feuerbach).", "Religion kann Autorität und Dogma stützen (Russell).", "Der Glaube an Gott verliert in der Moderne seine Selbstverständlichkeit (Nietzsche).", "Religion ist die Grundlage der Mathematik.", "Religion beweist Naturgesetze."], [0, 1, 2],
      "Religionskritik gibt es seit der Aufklärung. Ihre Argumente sind eigene philosophische Positionen und sollten fair geprüft werden.", "Drei Denker.")
order("Ordne den Gedankengang beim Prüfen eines Gottesbeweises.", ["Behauptung und Argument herausarbeiten", "Prämissen auf Wahrheit prüfen", "die Folgerung auf Gültigkeit prüfen", "ein begründetes Urteil über die Überzeugungskraft fällen"],
      "So wird jede Argumentation geprüft, nicht nur in der Religionsphilosophie.", "Erst verstehen, dann prüfen.")
short("Wie heißt Lessings Drama, in dem die Ringparabel vorkommt?", ["Nathan der Weise", "Nathan"],
      "Lessing schrieb das Stück 1779 als Plädoyer für Toleranz zwischen Judentum, Christentum und Islam.", "Titelfigur ist ein weiser Jude in Jerusalem.")
short("Welcher deutsche Philosoph der Aufklärung schrieb „Die Religion innerhalb der Grenzen der bloßen Vernunft“?", ["Immanuel Kant", "Kant"],
      "Kant (1793) deutet Religion vor allem als moralische Orientierung der Vernunft.", "Aufklärer aus Königsberg.")
cloze("Der Begriff ___ bezeichnet die Frage, wie Gott das ___ in der Welt zulassen kann.", [["Theodizee"], ["Übel", "Leid", "Böse"]],
      "Leibniz wollte Gott gegen den Vorwurf verteidigen, die Welt sei schlecht.", "Rechtfertigung Gottes.")
free("Wie gehst du mit der Tatsache um, dass Menschen auf „letzte Fragen“ unterschiedliche Antworten geben? Was bedeutet Respekt in so einem Fall?",
     "Ich finde es normal, dass Menschen verschieden antworten, weil niemand beweisen kann, welche Antwort die richtige ist. Respekt heißt für mich, zuzuhören, nachzufragen und niemanden wegen seines Glaubens oder Nichtglaubens abzuwerten, solange er andere nicht verletzt.",
     ["Eine Haltung ist erkennbar.", "Respekt wird erklärt.", "Die Grenze bei Menschenrechten wird bedacht."])
free("Religion kann Menschen Halt geben, aber auch Konflikte verschärfen. Wie siehst du das? Nenne ein Beispiel für beides.",
     "Religion kann in Krisen trösten, zum Beispiel wenn jemand um einen Verstorbenen trauert. Konflikte entstehen, wenn Gruppen sich für allein im Recht halten. Ich denke, es kommt darauf an, ob Religion zu Dialog und Menschlichkeit anleitet.",
     ["Ein Beispiel für Halt wird genannt.", "Ein Beispiel für Konflikt wird genannt.", "Eine begründete Einschätzung ist erkennbar."])

mc("Wie nennt man die Lehre, dass Gott die Welt geschaffen hat, sich danach aber nicht mehr einmischt (Uhrmacher-Gott)?", ["Deismus", "Pantheismus", "Atheismus", "Polytheismus"], 0,
   "Der Deismus war in der Aufklärung verbreitet. Er sieht Gott als Ursprung der Ordnung der Welt, aber nicht als eingreifenden Gott.", "deus = Gott.")
tf("Atheismus und Agnostizismus bedeuten dasselbe.", False,
   "Falsch. Atheisten halten die Existenz Gottes für falsch oder unbegründet. Agnostiker sagen, dass man darüber nichts wissen kann.", "Behauptung gegen Nichtwissen.")

# ------------------------------------------------------------------ Anthropologie (11/12)
TOPICS.append({"id": "anthropologie", "name": "Was ist der Mensch? Philosophische Anthropologie", "grade": "11/12"})
topic("anthropologie")
mc("Was untersucht die philosophische Anthropologie?", ["das Wesen und die besondere Stellung des Menschen", "die Geschichte der Tiere", "die Entstehung der Sterne", "die Grammatik"], 0,
   "Sie fragt: Was macht den Menschen zum Menschen? Dies ist die vierte Frage Kants.", "anthropos = Mensch.")
short("Wie lautet die vierte Frage Kants, auf die er die anderen drei zurückführt?", ["Was ist der Mensch?", "Was ist der Mensch"],
      "Kant sah in der Frage nach dem Menschen die Grundlage für Erkenntnis, Handeln und Hoffnung.", "Der Mensch steht im Mittelpunkt.")
mc("Was bedeutet die Bezeichnung „animal rationale“ für den Menschen?", ["vernunftbegabtes Lebewesen", "Tier ohne Verstand", "Haustier", "Raubtier"], 0,
   "Auf Aristoteles geht die Bestimmung des Menschen als vernunftbegabtes Lebewesen zurück.", "Tier mit Vernunft.")
mc("Welche Bezeichnung nennt Aristoteles den Menschen im Zusammenhang mit der Gemeinschaft?", ["zoon politikon (Gemeinschaftswesen)", "homo faber", "homo ludens", "homo economicus"], 0,
   "Der Mensch lebt von Natur aus in Gemeinschaft, in der Polis. Allein genügt er sich nicht selbst.", "Politik = Gemeinschaft der Polis.")
match("Ordne die Bezeichnung dem Merkmal des Menschen zu.", [["homo sapiens", "der weise, denkende Mensch"], ["homo faber", "der Mensch als Werkzeugmacher"], ["homo ludens", "der spielende Mensch"], ["zoon politikon", "der Mensch als Gemeinschaftswesen"]],
      "Jede Bezeichnung hebt eine andere Seite des Menschseins hervor.", "Vier Menschenbilder.")
cloze("Der Mensch als Werkzeugmacher heißt homo ___ . Johan Huizinga betonte den homo ___ , den spielenden Menschen.", [["faber"], ["ludens"]],
      "Huizingas Buch „Homo ludens“ (1938) beschreibt das Spiel als Grundlage der Kultur.", "Zwei lateinische Wörter.")
mc("Welche Bedeutung hatte Herders Satz vom Menschen als „Mängelwesen“?", ["Der Mensch ist im Vergleich zu Tieren schlecht an die Natur angepasst und muss Defizite durch Kultur ausgleichen.", "Der Mensch ist unvollkommen und böse.", "Der Mensch ist ein Haustier.", "Der Mensch ist stark."], 0,
   "Herder und später Arnold Gehlen betonen: Gerade weil der Mensch keine festen Instinkte und Schutzorgane hat, schafft er Kultur und Technik.", "Mangel als Antrieb.")
mc("Wer beschrieb den Menschen als „Mängelwesen“, das sich durch Kultur entlastet?", ["Arnold Gehlen", "Platon", "Epikur", "Martin Luther"], 0,
   "Gehlen (1940, „Der Mensch“) sah Institutionen wie Sprache, Recht und Technik als „Entlastung“ für den instinktarmen Menschen.", "Soziologe und Philosoph im 20. Jahrhundert.")
mc("Welche „Stellung“ im Kosmos beschreibt Helmuth Plessner mit dem Begriff „exzentrische Positionalität“?", ["Der Mensch ist Körper und kann sich zugleich von außen betrachten.", "Der Mensch lebt am Rand der Stadt.", "Der Mensch ist ein Zufall.", "Der Mensch hat kein Gehirn."], 0,
   "Der Mensch hat einen Körper und ist ein Körper. Er kann sich selbst reflektieren. Daraus erklärt Plessner z. B. Lachen und Weinen.", "Selbstdistanz.")
mc("Worin sieht Max Scheler die besondere Stellung des Menschen?", ["im „Geist“, der sich von Trieben und Umwelt lösen kann und Weltoffenheit ermöglicht", "in der Stärke", "in der Schnelligkeit", "im Besitz"], 0,
   "Anders als ein Tier ist der Mensch nicht an seine Umwelt gebunden, sondern „weltoffen“.", "Weltoffenheit.")
mc("Was meint die Aussage, der Mensch sei „weltoffen“?", ["Er ist nicht auf eine bestimmte Umwelt festgelegt und kann sich Neues erschließen.", "Er reist viel.", "Er ist freundlich.", "Er hat viele Freunde."], 0,
   "Während Tiere meist durch Instinkte an ihre Umwelt gebunden sind, kann der Mensch lernen, planen und kulturell gestalten.", "Offen für Neues.")
mc("Welche Antwort passt zur Frage „Ist der Mensch Natur- oder Kulturwesen?“?", ["Er ist beides: biologisch bedingt und zugleich durch Kultur geformt.", "Er ist nur Natur.", "Er ist nur Kultur.", "Er ist Maschine."], 0,
   "Der Mensch ist körperlich ein Tier, zugleich aber prägt er durch Sprache, Normen und Technik seine Lebenswelt.", "Beides gehört zusammen.")
mc("Was bedeutet der Streit „Anlage oder Umwelt“ (nature versus nurture)?", ["Es geht darum, wie sehr genetische Anlagen und wie sehr Erziehung und Umwelt Menschen prägen.", "Ob man Land oder Stadt mag.", "Ob man Pflanzen liebt.", "Ob man laut oder leise ist."], 0,
   "Die Forschung zeigt: Anlage und Umwelt wirken zusammen. Beispiel: Intelligenz hängt von Genen und Förderung ab.", "Zusammenspiel.")
tf("Nach heutigem Forschungsstand prägt allein die Erziehung, wer ein Mensch wird.", False,
   "Falsch. Gene und Umwelt wirken zusammen. Auch Erfahrungen verändern, wie Gene wirken (Epigenetik).", "Beides zählt.")
mc("Was versteht man unter Sozialisation?", ["Der Prozess, in dem ein Mensch durch Familie, Schule, Freunde und Medien in die Gesellschaft hineinwächst", "Ein Besuch beim Arzt", "Eine Wahl", "Ein Marathon"], 0,
   "In der Sozialisation lernen Menschen Sprache, Normen und Rollen.", "Hineinwachsen in die Gesellschaft.")
mc("Welcher Befund spricht dafür, dass der Mensch ein soziales Wesen ist?", ["Kinder, die ohne menschliche Zuwendung aufwachsen, entwickeln Sprache und Fähigkeiten nur eingeschränkt.", "Kinder lieben Süßes.", "Menschen schlafen nachts.", "Menschen essen gerne."], 0,
   "Der Mensch lernt Sprache und Denken in der Gemeinschaft. Ohne Beziehung bleibt Entwicklung unvollständig.", "Wir brauchen andere.")
mc("Was unterscheidet menschliche Sprache nach vielen Forschern von Tierkommunikation?", ["Sie ist abstrakt und kann mit endlich vielen Zeichen unendlich viele Sätze bilden und auch über Vergangenes und Mögliches sprechen.", "Sie ist lauter.", "Sie ist schneller.", "Sie ist kürzer."], 0,
   "Tiere verständigen sich auch, aber meist über das Hier und Jetzt. Menschliche Sprache erlaubt Geschichten, Pläne und Philosophie.", "Über Abwesendes sprechen.")
mc("Welches Merkmal wird häufig als typisch menschlich genannt?", ["Selbstbewusstsein und die Fähigkeit, über sich selbst nachzudenken", "Hunger", "Schlaf", "Atmung"], 0,
   "Hunger, Schlaf und Atmung teilt der Mensch mit Tieren. Selbstreflexion gilt als besondere menschliche Fähigkeit, auch wenn manche Tiere Anzeichen von Selbstbewusstsein zeigen.", "Denken über das Denken.")
mc("Wie sieht Sartre das Wesen des Menschen?", ["Der Mensch hat kein festes Wesen, sondern macht sich durch seine Entscheidungen erst zu dem, was er ist.", "Das Wesen steht bei der Geburt fest.", "Gott hat das Wesen bestimmt.", "Die Gesellschaft bestimmt alles."], 0,
   "Sartres Satz: „Die Existenz geht der Essenz voraus.“", "Existenz vor Essenz.")
mc("Was sagt Descartes über das Verhältnis von Körper und Geist?", ["Er unterscheidet strikt zwischen denkender und ausgedehnter Substanz (Dualismus).", "Er hält Körper und Geist für dasselbe.", "Er leugnet den Körper.", "Er leugnet Gedanken."], 0,
   "Der Leib-Seele-Dualismus wirft die Frage auf, wie Geist und Körper zusammenwirken. Heute wird das Leib-Seele-Problem in Philosophie und Neurowissenschaft diskutiert.", "Zwei getrennte Substanzen.")
match("Ordne die Position zum Leib-Seele-Problem zu.", [["Dualismus", "Körper und Geist sind verschiedene Substanzen"], ["Materialismus", "Alles Geistige ist letztlich Materie, z. B. Hirnprozesse"], ["Idealismus", "Das Geistige ist grundlegend"], ["Emergenz", "Geist entsteht aus Hirnprozessen, ist aber mehr als deren Summe"]],
      "Das Leib-Seele-Problem ist bis heute ungelöst.", "Vier Antworten.")
mc("Welche Aussage über Menschenwürde und Hirnforschung ist richtig?", ["Auch wenn Entscheidungen im Gehirn vorbereitet werden, bleibt die Würde des Menschen als Person unantastbar.", "Hirnforschung beweist, dass Menschen keine Würde haben.", "Würde hängt vom Gehirngewicht ab.", "Würde entsteht erst durch Leistung."], 0,
   "Die Würde des Menschen ist nach dem Grundgesetz unabhängig von Fähigkeiten und Leistungen.", "Würde ist unantastbar.")
mc("Welches Menschenbild liegt dem Grundgesetz zugrunde?", ["Der Mensch ist ein eigenverantwortliches, gemeinschaftsbezogenes Wesen mit unantastbarer Würde.", "Der Mensch ist nur Untertan.", "Der Mensch ist nur Konsument.", "Der Mensch ist nur Arbeitskraft."], 0,
   "Das Bundesverfassungsgericht spricht vom Menschen als eigenverantwortlicher Persönlichkeit, die in der Gemeinschaft steht.", "Person in Gemeinschaft.")
mc("Welche Frage stellt Aristoteles zum guten Leben?", ["Was ist das höchste Gut, das wir um seiner selbst willen anstreben?", "Wie werde ich berühmt?", "Wie viele Gäste kommen?", "Welche Pflicht gilt?"], 0,
   "Für Aristoteles ist es die Eudaimonia, das gelungene Leben, das durch tugendhaftes Tätigsein erreicht wird.", "Glück als höchstes Ziel.")
short("Wie nennt Aristoteles das Ziel eines gelungenen Lebens, oft mit „Glückseligkeit“ übersetzt?", ["Eudaimonia", "Eudämonie", "Glückseligkeit"],
      "Eudaimonia bedeutet ein gelungenes, erfülltes Leben, nicht nur ein Glücksgefühl.", "Griechisches Wort mit E.")
mc("Was macht nach Aristoteles ein gelungenes Leben aus?", ["das Verwirklichen der eigenen Fähigkeiten durch Tugenden in Gemeinschaft", "reich werden", "Berühmt werden", "viel Freizeit"], 0,
   "Tugenden wie Mut, Besonnenheit und Gerechtigkeit gelten als Gewohnheiten, die man übt.", "Tugend und Praxis.")
mc("Wie unterscheidet sich Glück als Gefühl von einem gelungenen Leben?", ["Glücksgefühle sind kurzzeitig, ein gelungenes Leben bezieht Sinn, Beziehungen und Werte über längere Zeit ein.", "Es gibt keinen Unterschied.", "Ein gelungenes Leben ist immer Spaß.", "Ein gelungenes Leben ist immer Reichtum."], 0,
   "Philosophen unterscheiden Lust, Zufriedenheit und Sinnerfüllung als Aspekte des guten Lebens.", "Moment oder Lebensganzes?")
mc("Welcher Gedanke gehört zu Epikur?", ["Lust im Sinne von Ruhe der Seele und Freisein von Schmerz ist das Ziel des Lebens.", "Pflicht geht vor allem.", "Macht ist das Ziel.", "Reichtum ist das Ziel."], 0,
   "Epikur empfahl bescheidene Freuden, Freundschaft und Gelassenheit. Mit Hedonismus im heutigen Sinn, der Genuss ohne Grenzen, hat das wenig zu tun.", "Gelassenheit (Ataraxie).")
mc("Wie sieht Viktor Frankl, Überlebender des Holocaust, die Sinnfrage?", ["Der Mensch kann auch in schwierigen Lagen Sinn finden, indem er Werte verwirklicht, Erfahrungen macht und eine Haltung einnimmt.", "Sinn gibt es nie.", "Sinn ist Besitz.", "Sinn ist Zufall."], 0,
   "Frankl begründete die Logotherapie. Sein Buch „... trotzdem Ja zum Leben sagen“ beschreibt seine Erfahrungen im Konzentrationslager.", "Willen zum Sinn.")
mc("Welche Aussage passt zum Existenzialismus von Albert Camus?", ["Das Leben hat keinen vorgegebenen Sinn, doch der Mensch kann trotzdem handeln und sich auflehnen (das Absurde).", "Das Leben hat einen festen Sinn.", "Es gibt nur Pflicht.", "Es gibt keine Gefühle."], 0,
   "Im „Mythos des Sisyphos“ (1942) sieht Camus in der trotzigen Bejahung des Lebens eine Antwort auf die Sinnlosigkeit.", "Sisyphos.")
mc("Warum ist die Frage „Was ist der Mensch?“ nie endgültig beantwortet?", ["Menschen verändern sich historisch und kulturell und müssen sich immer neu verstehen.", "Weil Menschen sich nicht interessieren.", "Weil es zu wenige gibt.", "Weil die Wissenschaft schweigt."], 0,
   "Menschenbilder wandeln sich, z. B. durch neue Erkenntnisse der Biologie, durch Technik oder gesellschaftliche Entwicklung.", "Offene Frage.")
mc("Was ist ein „Menschenbild“?", ["eine Vorstellung davon, was den Menschen ausmacht, wie er sein soll und wie man mit ihm umgeht", "ein Foto", "ein Gemälde", "eine Skulptur"], 0,
   "Menschenbilder beeinflussen Erziehung, Politik und Recht, z. B. ob man Menschen als frei, schwach, gut oder böse ansieht.", "Leitbild.")
mc("Welches Menschenbild vertritt Thomas Hobbes?", ["Der Mensch ist im Naturzustand egoistisch und braucht einen starken Staat.", "Der Mensch ist von Natur aus gut.", "Der Mensch ist frei von Interessen.", "Der Mensch braucht keinen Staat."], 0,
   "Rousseau vertrat dagegen die Auffassung, dass der Mensch von Natur aus gut sei und durch die Gesellschaft verdorben werde.", "Krieg aller gegen alle.")
mc("Welcher Denker sah den Menschen von Natur aus eher als gut an?", ["Jean-Jacques Rousseau", "Thomas Hobbes", "Niccolò Machiavelli", "Friedrich Nietzsche"], 0,
   "Rousseau meinte, die Gesellschaft mit Besitz und Konkurrenz bringe die negativen Seiten hervor.", "Wilder Naturmensch, gut.")
mc("Welche Aussage über den Menschen findet sich bei Kant?", ["Der Mensch muss sich zur Mündigkeit erziehen und kann nur durch Erziehung zum Menschen werden.", "Der Mensch ist fertig geboren.", "Erziehung ist überflüssig.", "Der Mensch braucht keinen Verstand."], 0,
   "In seiner Pädagogik schreibt Kant: „Der Mensch kann nur Mensch werden durch Erziehung.“", "Erziehung macht den Menschen.")
tf("Der Mensch wird nach Kant durch Erziehung zum Menschen.", True,
   "Richtig. Kant betont, dass der Mensch als einziges Wesen erzogen werden muss, damit er seine Anlagen entfalten kann.", "Erziehung und Bildung.")
tf("Die Frage „Was ist der Mensch?“ lässt sich allein mit Biologie beantworten.", False,
   "Falsch. Biologie beschreibt viel, doch Philosophie, Geschichte, Kunst und Religion tragen weitere Sichtweisen bei.", "Mehrere Perspektiven.")
tf("Nach Plessner kann der Mensch sich selbst von außen betrachten.", True,
   "Richtig. Diese Fähigkeit nennt Plessner exzentrische Positionalität. Sie ist Grundlage für Selbstreflexion, aber auch für Scham und Humor.", "Selbstdistanz.")
multi("Welche Merkmale werden häufig als typisch menschlich genannt?", ["Sprache und Symbole", "Selbstreflexion", "Kultur und Technik", "Atmen", "Schlafen"], [0, 1, 2],
      "Atmen und Schlafen teilt der Mensch mit vielen Lebewesen.", "Drei kulturelle Merkmale.")
multi("Welche Aussagen gehören zu Aristoteles?", ["Der Mensch ist ein Gemeinschaftswesen.", "Das höchste Gut ist die Eudaimonia.", "Tugenden werden durch Übung zur Gewohnheit.", "Der Mensch ist ein Tier ohne Vernunft.", "Das Glück liegt allein im Besitz."], [0, 1, 2],
      "Aristoteles verbindet Vernunft, Gemeinschaft und tugendhaftes Handeln.", "Drei Aussagen.")
order("Ordne die Stationen der Entwicklung eines Menschen in der Sozialisation.", ["Primäre Sozialisation in der Familie", "Sekundäre Sozialisation in Kita und Schule", "Einfluss von Freundesgruppen und Medien", "Selbstständige Gestaltung des eigenen Lebens"], 
      "Sozialisation ist ein lebenslanger Prozess, der in der Familie beginnt.", "Beginne mit der Familie.")
short("Wie heißt der Fachbegriff für das Verhältnis von Geist und Körper in der Philosophie?", ["Leib-Seele-Problem", "das Leib-Seele-Problem", "Körper-Geist-Problem", "Geist-Körper-Problem"],
      "Das Problem fragt, ob und wie geistige Vorgänge mit körperlichen zusammenhängen.", "Zwei Wörter, mit Bindestrich.")
short("Welcher Philosoph schrieb „Der Mythos des Sisyphos“?", ["Albert Camus", "Camus"],
      "Camus beschreibt, dass man sich Sisyphos als glücklichen Menschen vorstellen müsse.", "Französischer Schriftsteller und Philosoph.")
cloze("Nach Aristoteles ist der Mensch ein ___ politikon, also ein von Natur aus auf ___ angelegtes Wesen.", [["zoon", "zôon", "zóon"], ["Gemeinschaft", "Gesellschaft", "den Staat", "die Polis"]],
      "Aristoteles meinte: Wer außerhalb der Gemeinschaft lebt, ist entweder ein Tier oder ein Gott.", "Polis.")
free("Wann ist ein Leben aus deiner Sicht „gelungen“? Nenne zwei Merkmale und begründe sie.",
     "Ein Leben ist gelungen, wenn man Beziehungen hat, die tragen, und wenn man etwas tut, das einem wichtig ist. Geld ist für mich weniger entscheidend, weil man ohne Sinn trotzdem unzufrieden sein kann.",
     ["Zwei Merkmale werden genannt.", "Sie werden begründet.", "Ein Bezug zu Sinn, Glück oder Werten ist erkennbar."])
free("Wie stark prägen deiner Meinung nach Anlage und Umwelt, wer ein Mensch wird? Begründe mit einem Beispiel.",
     "Ich denke, beides spielt zusammen. Zum Beispiel kann jemand musikalisch begabt sein, aber ohne Unterricht entwickelt sich das Talent kaum. Umgekehrt hilft Training nicht, wenn gar keine Anlage da ist, aber meistens ist beides nötig.",
     ["Eine Position ist erkennbar.", "Ein Beispiel wird genannt.", "Anlage und Umwelt werden bedacht."])

mc("Welcher Gedanke steht hinter dem Begriff „Menschenwürde“ bei Kant?", ["Der Mensch ist ein Zweck an sich und darf nie bloß als Mittel gebraucht werden.", "Der Mensch hat einen Preis.", "Würde hängt vom Erfolg ab.", "Würde ist ein Gefühl."], 0,
   "Kant: Was einen Preis hat, kann durch etwas anderes ersetzt werden; was Würde hat, ist unersetzlich.", "Zweck an sich.")
mc("Was bedeutet „Anthropozentrismus“?", ["Der Mensch wird als Mittelpunkt und Maßstab aller Werte gesehen.", "Die Natur steht im Mittelpunkt.", "Tiere herrschen.", "Götter bestimmen."], 0,
   "Kritiker fragen, ob dieser Blick Tieren und Natur gerecht wird. Gegenpositionen sind Biozentrismus und Ökozentrismus.", "anthropos = Mensch, Zentrum.")

# ------------------------------------------------------------------ Bio- und Technikethik (11/12)
TOPICS.append({"id": "biotechnik", "name": "Mensch und Technik der Zukunft: Bioethik, KI und Enhancement", "grade": "11/12"})
topic("biotechnik")
mc("Womit beschäftigt sich die angewandte Ethik?", ["mit moralischen Fragen konkreter Bereiche wie Medizin, Technik, Umwelt oder Wirtschaft", "mit der Geschichte von Städten", "mit Rechtschreibung", "mit Zahlen"], 0,
   "Bereiche der angewandten Ethik sind u. a. Bioethik, Medizinethik, Technikethik und Medienethik.", "Ethik trifft Praxis.")
mc("Welche vier Prinzipien der Medizinethik nennen Beauchamp und Childress?", ["Autonomie, Nichtschaden, Fürsorge und Gerechtigkeit", "Gewinn, Macht, Ruhm und Geld", "Schnelligkeit, Stärke, Mut und Preis", "Gehorsam, Ordnung, Fleiß und Sauberkeit"], 0,
   "Diese vier Prinzipien dienen als Orientierung in Konfliktfällen in Klinik und Forschung.", "Selbstbestimmung steht an erster Stelle.")
match("Ordne das Prinzip der Medizinethik der Bedeutung zu.", [["Autonomie", "Patienten entscheiden selbst über Behandlungen"], ["Nichtschaden", "Es soll kein vermeidbarer Schaden entstehen"], ["Fürsorge", "Das Wohl des Patienten fördern"], ["Gerechtigkeit", "Gesundheitsleistungen fair verteilen"]],
      "In der Praxis können Prinzipien kollidieren, z. B. Fürsorge und Autonomie.", "Vier Prinzipien.")
mc("Was bedeutet „informierte Einwilligung“ (informed consent)?", ["Ein Patient stimmt einer Behandlung erst zu, nachdem er verständlich über Nutzen und Risiken aufgeklärt wurde.", "Der Arzt entscheidet allein.", "Man unterschreibt blind.", "Die Familie entscheidet."], 0,
   "Das Prinzip schützt die Selbstbestimmung. Auch Studienteilnehmer müssen freiwillig und informiert einwilligen.", "Aufklärung und Zustimmung.")
mc("Welchen Zweck hat eine Patientenverfügung in der Medizinethik?", ["Eine schriftliche Erklärung, welche medizinischen Maßnahmen man für den Fall der Einwilligungsunfähigkeit wünscht oder ablehnt", "Ein Rezept", "Eine Krankmeldung", "Ein Testament"], 0,
   "Sie wird in Deutschland durch § 1827 BGB geregelt und soll den Willen des Patienten bei Bewusstlosigkeit schützen.", "Vorsorge für den Ernstfall.")
mc("Welche Frage steht im Mittelpunkt der Gentechnik-Debatte?", ["Welche Eingriffe in das Erbgut sind moralisch vertretbar?", "Wie schnell läuft ein Computer?", "Wie viel kostet Strom?", "Wie baut man Brücken?"], 0,
   "Verfahren wie CRISPR/Cas ermöglichen gezielte Veränderungen des Erbguts. Dabei stehen Chancen (Heilung) und Risiken (Missbrauch, unbekannte Folgen) gegenüber.", "Genom-Editierung.")
mc("Wofür steht CRISPR/Cas?", ["ein Verfahren zur gezielten Veränderung von Erbgut", "ein Computerspiel", "ein Kochrezept", "ein Impfstoff"], 0,
   "Das „Genschere“-Verfahren wurde 2012 von Emmanuelle Charpentier und Jennifer Doudna beschrieben und 2020 mit dem Nobelpreis für Chemie geehrt.", "Genschere.")
mc("Worin unterscheidet sich die somatische von der Keimbahn-Gentherapie?", ["Somatisch wirkt nur im behandelten Körper, Keimbahn-Veränderungen werden an Nachkommen vererbt.", "Es gibt keinen Unterschied.", "Keimbahn betrifft nur Pflanzen.", "Somatisch wirkt nie."], 0,
   "Keimbahneingriffe sind ethisch besonders umstritten, weil künftige Generationen betroffen sind, die nicht gefragt werden können.", "Vererbbar oder nicht?")
mc("Welches Argument wird häufig gegen Eingriffe in die Keimbahn vorgebracht?", ["Künftige Generationen können nicht einwilligen und Risiken sind schwer abzuschätzen.", "Gene sind zu klein.", "Es gäbe zu wenig Arbeit.", "Es kostet nichts."], 0,
   "Befürworter verweisen auf die Chance, schwere Erbkrankheiten zu verhindern.", "Verantwortung für die Zukunft.")
mc("Was versteht man unter „Enhancement“?", ["Verbesserung körperlicher oder geistiger Fähigkeiten über das Heilen von Krankheit hinaus", "Ein Arztbesuch", "Eine Operation bei Unfall", "Eine Impfung"], 0,
   "Beispiele sind leistungssteigernde Medikamente oder Implantate. Streitpunkt ist, wo die Grenze zwischen Heilung und Verbesserung liegt.", "enhance = steigern.")
mc("Was ist das Ziel des Transhumanismus?", ["Mit Technik die Grenzen des Menschen zu erweitern, etwa Alter, Krankheit oder geistige Fähigkeiten", "Die Natur unberührt zu lassen", "Kultur abzuschaffen", "Städte zu vergrößern"], 0,
   "Transhumanisten sehen den Menschen als verbesserbar. Kritiker warnen vor sozialer Ungleichheit und dem Verlust von Menschenwürde.", "Mensch plus Technik.")
mc("Welches Argument wird gegen Enhancement oft genannt?", ["Wer sich Verbesserungen leisten kann, hätte Vorteile, und soziale Ungleichheit könnte wachsen.", "Es ist zu laut.", "Es ist zu bunt.", "Niemand will gesund sein."], 0,
   "Das Gerechtigkeitsargument fragt, ob Verbesserungen allen zugänglich wären.", "Fairness.")
mc("Was bedeutet „Präimplantationsdiagnostik“ (PID)?", ["Untersuchung von künstlich erzeugten Embryonen auf Erbkrankheiten vor dem Einsetzen in die Gebärmutter", "Ein Sporttest", "Ein Zahnarztbesuch", "Eine Zahlungsart"], 0,
   "In Deutschland ist PID unter engen Voraussetzungen erlaubt. Ethisch geht es um den moralischen Status des Embryos und um die Frage der Auswahl.", "Test vor der Einpflanzung.")
mc("Welche Frage steckt im Streit um den moralischen Status des Embryos?", ["Ab wann kommt einem menschlichen Lebewesen Würde und Schutz zu?", "Wie schwer ist ein Embryo?", "Wo wohnt er?", "Wie heißt er?"], 0,
   "Positionen reichen von Schutz ab der Befruchtung bis zu Schutzstufen mit zunehmender Entwicklung. Das Embryonenschutzgesetz schützt Embryonen in Deutschland streng.", "Schutz und Würde.")
mc("Welche Aussage über Organspende ist richtig?", ["In Deutschland gilt die Entscheidungslösung: Man soll sich bewusst für oder gegen Organspende entscheiden.", "Organspende ist Pflicht.", "Organspende ist verboten.", "Spender erhalten Geld."], 0,
   "Die Bereitschaft wird im Organspendeausweis oder in einem Register festgehalten. Der Handel mit Organen ist verboten.", "Freiwillige Entscheidung.")
mc("Was ist künstliche Intelligenz (KI)?", ["Computersysteme, die Aufgaben lösen, für die sonst menschliche Intelligenz nötig wäre, z. B. Sprache verstehen oder Bilder erkennen", "Ein sehr kluger Mensch", "Ein Roboter mit Gefühlen", "Eine Maschine ohne Strom"], 0,
   "Heutige KI-Systeme lernen aus Daten. Ob sie „denken“ oder verstehen, ist philosophisch umstritten.", "Maschinelles Lernen.")
mc("Welches ethische Problem entsteht bei Algorithmen, die Bewerbungen vorsortieren?", ["Sie können Vorurteile aus den Trainingsdaten übernehmen und Gruppen benachteiligen.", "Sie sind zu langsam.", "Sie sind zu bunt.", "Sie kosten Strom."], 0,
   "Man nennt das „Bias“. Deshalb sind Transparenz und Kontrolle wichtig.", "Verzerrte Daten.")
mc("Was beschreibt der Begriff „Algorithmen-Bias“?", ["Systematische Verzerrungen in Ergebnissen, weil Daten oder Programmierung bestimmte Gruppen benachteiligen", "Ein Rechenfehler", "Ein Stromausfall", "Ein Programmname"], 0,
   "Beispiel: Wird ein System mit Daten trainiert, in denen eine Gruppe unterrepräsentiert ist, erkennt es diese schlechter.", "Verzerrung.")
mc("Welche Frage stellt das autonome Fahren an die Ethik?", ["Wer trägt die Verantwortung, wenn ein selbstfahrendes Auto in einer Gefahrensituation entscheiden muss?", "Wie schnell fährt es?", "Welche Farbe hat es?", "Wie heißt es?"], 0,
   "Eine Ethikkommission empfahl 2017: Menschenleben dürfen nicht nach persönlichen Merkmalen gegeneinander aufgerechnet werden.", "Dilemma-Situationen.")
mc("Was besagt das Grundprinzip der Ethikkommission zum automatisierten Fahren (2017)?", ["Bei unvermeidlichen Unfällen darf nicht nach Alter, Geschlecht oder anderen persönlichen Merkmalen unterschieden werden.", "Das Auto soll immer den Älteren retten.", "Das Auto soll immer den Jüngeren retten.", "Das Auto soll nie bremsen."], 0,
   "Die Kommission stellte die Menschenwürde in den Mittelpunkt.", "Gleichbehandlung.")
mc("Welche Frage beschäftigt sich mit „Datenschutz“?", ["Wer darf wann welche persönlichen Daten speichern und nutzen?", "Wie schnell läuft das Internet?", "Wie viel Speicher hat ein Handy?", "Wie spät ist es?"], 0,
   "Das Recht auf informationelle Selbstbestimmung wurde 1983 vom Bundesverfassungsgericht aus der Menschenwürde und der freien Entfaltung abgeleitet.", "Persönliche Daten.")
mc("Was bedeutet „informationelle Selbstbestimmung“?", ["Jeder soll grundsätzlich selbst entscheiden, wer welche Daten über ihn erhält und nutzt.", "Man weiß alles.", "Man liest viel.", "Man schreibt Tagebuch."], 0,
   "Das Recht gilt im digitalen Zeitalter besonders: Social-Media-Profile, Standortdaten und Suchverläufe verraten viel über Menschen.", "Kontrolle über eigene Daten.")
mc("Welches Dilemma entsteht bei Überwachungskameras im öffentlichen Raum?", ["Mehr Sicherheit gegen weniger Privatsphäre", "Mehr Licht gegen weniger Schatten", "Mehr Bilder gegen weniger Farben", "Mehr Schnee gegen weniger Sonne"], 0,
   "Abwägungen müssen verhältnismäßig sein: Eignung, Erforderlichkeit und Angemessenheit.", "Sicherheit und Freiheit.")
mc("Welche Frage betrifft die Verantwortung von Medien und Plattformen?", ["Wer haftet für Falschinformationen und Hassrede im Netz?", "Wer baut Server?", "Wer designt Logos?", "Wer verkauft Kabel?"], 0,
   "Das Netzwerkdurchsetzungsgesetz und der Digital Services Act der EU regeln Pflichten großer Plattformen.", "Medienethik.")
mc("Welche Position vertritt der Utilitarismus bei Tierversuchen?", ["Man wägt den Nutzen für viele Menschen gegen das Leid der Tiere ab.", "Tierversuche sind nie erlaubt.", "Tierversuche sind immer erlaubt.", "Tiere haben keine Gefühle."], 0,
   "Peter Singer verlangt, das Leid von Tieren gleich zu berücksichtigen, und kommt zu strengeren Urteilen.", "Leid abwägen.")
mc("Was fordert Peter Singer in seiner Tierethik?", ["Gleiche Interessen sollen gleich gewichtet werden, egal ob Mensch oder Tier.", "Tiere haben keine Rechte.", "Nur Menschen zählen.", "Tiere sind Sachen."], 0,
   "Singer argumentiert, Leidensfähigkeit sei der entscheidende Maßstab. Er nennt die Bevorzugung der eigenen Art „Speziesismus“.", "Leidensfähigkeit zählt.")
short("Wie nennt Peter Singer die Haltung, die Mitglieder der eigenen Art grundsätzlich bevorzugt?", ["Speziesismus", "der Speziesismus", "Spezieismus"],
      "Der Begriff ist angelehnt an Rassismus und Sexismus. Kritiker bestreiten die Gleichsetzung und weisen auf Unterschiede in Fähigkeiten hin.", "Spezies = Art.")
tf("Nach dem Tierschutzgesetz dürfen Tieren nur aus „vernünftigem Grund“ Schmerzen, Leiden oder Schäden zugefügt werden.", True,
   "Richtig. Seit 2002 ist der Tierschutz auch als Staatsziel in Art. 20a Grundgesetz verankert.", "Staatsziel Tierschutz.")
tf("Was technisch möglich ist, ist auch ethisch erlaubt.", False,
   "Falsch. Aus „Sein“ folgt kein „Sollen“. Ob etwas getan werden darf, muss mit Gründen geprüft werden.", "Können ist nicht Dürfen.")
tf("Technikfolgenabschätzung untersucht Chancen und Risiken neuer Techniken, bevor sie breit eingesetzt werden.", True,
   "Richtig. So sollen politische Entscheidungen auf besserer Grundlage getroffen werden.", "Vorher bedenken.")
tf("Der Begriff „Digitale Mündigkeit“ meint die Fähigkeit, digitale Medien selbstbestimmt und kritisch zu nutzen.", True,
   "Richtig. Dazu gehört, Quellen zu prüfen, Datenspuren zu verstehen und eigene Rechte zu kennen.", "Mündigkeit im Netz.")
multi("Welche Fragen gehören zur Medizinethik?", ["Wie weit reicht die Selbstbestimmung des Patienten?", "Wie werden knappe Organe gerecht verteilt?", "Wie geht man mit Patientenverfügungen um?", "Welche Farbe haben Klinikflure?", "Wie viel kostet ein Parkplatz?"], [0, 1, 2],
      "Medizinethik fragt nach moralisch richtigem Handeln in Gesundheit und Pflege.", "Drei medizinethische Fragen.")
multi("Welche Chancen und Risiken werden bei KI diskutiert?", ["Entlastung bei Routineaufgaben", "Diskriminierung durch verzerrte Daten", "Fragen der Haftung und Verantwortung", "Verbot von Strom", "Abschaffung des Rechts"], [0, 1, 2],
      "Technikethik wägt Nutzen und Risiken ab und sucht Regeln, z. B. in der EU-KI-Verordnung.", "Chancen und Risiken.")
multi("Welche Argumente werden für Gentherapie genannt?", ["Heilung schwerer Erbkrankheiten", "Verringerung von Leid", "Fortschritt der Medizin", "Abschaffung aller Krankheiten", "Pflicht für alle"], [0, 1, 2],
      "Die letzten beiden Behauptungen sind übertrieben bzw. nicht Teil der Debatte.", "Drei sachliche Argumente.")
order("Ordne die Schritte einer ethischen Urteilsbildung (z. B. in der Medizin).", ["Sachverhalt klären", "Werte und Konfliktpunkte benennen", "Handlungsmöglichkeiten abwägen", "Entscheidung begründen und Folgen prüfen"],
      "Dieser Ablauf entspricht dem Vorgehen vieler Klinischer Ethikkomitees.", "Erst die Fakten.")
order("Ordne die Entwicklung der Gentechnik zeitlich.", ["Entdeckung der DNA-Struktur (1953)", "erstes gentechnisch hergestelltes Insulin (1982)", "Klonschaf Dolly (1996)", "CRISPR/Cas als Genschere (2012)"],
      "Mit jeder Technik wuchsen auch ethische Fragen.", "Beginne mit Watson und Crick.")
match("Ordne die Begriffe der Bioethik und Technikethik zu.", [["Keimbahn", "Zellen, über die Erbgut weitergegeben wird"], ["Klonen", "Erzeugen genetisch identischer Lebewesen"], ["Enhancement", "Steigerung von Fähigkeiten über das Normale hinaus"], ["Bias", "systematische Verzerrung in Daten oder Entscheidungen"]],
      "Fachbegriffe helfen, Debatten genau zu führen.", "Vier Fachbegriffe.")
match("Ordne den Philosophen der Position in der Technik- und Tierethik zu.", [["Hans Jonas", "Verantwortung für künftige Generationen bei technischer Macht"], ["Peter Singer", "Gleiche Berücksichtigung gleicher Interessen auch bei Tieren"], ["Immanuel Kant", "Der Mensch ist Zweck an sich"], ["John Stuart Mill", "Handlungen nach ihrem Nutzen für das Glück aller beurteilen"]],
      "Alle vier liefern Maßstäbe für Entscheidungen in angewandter Ethik.", "Vier Maßstäbe.")
cloze("Der Begriff ___ bezeichnet die Verbesserung menschlicher Fähigkeiten durch Technik oder Medizin, die ___ Heilung hinausgeht.", [["Enhancement", "Human Enhancement"], ["über die", "über"]],
      "Der Streit um Enhancement betrifft die Grenze zwischen Therapie und Optimierung.", "Englisches Wort.")
short("Wie nennt man Computersysteme, die aus Daten lernen und Muster erkennen, abgekürzt mit zwei Buchstaben?", ["KI", "AI", "künstliche Intelligenz", "Künstliche Intelligenz"],
      "KI (englisch AI) ist heute in Suchmaschinen, Übersetzungsprogrammen und Assistenten im Einsatz.", "Kürzel aus zwei Buchstaben.")
short("Wie heißt der Mann, der mit seiner Idee „Imperativ der Verantwortung“ die Technikethik prägte?", ["Hans Jonas", "Jonas"],
      "Sein Buch „Das Prinzip Verantwortung“ erschien 1979.", "Vorname Hans.")
free("Würdest du es befürworten, mit Gentherapie schwere Erbkrankheiten zu verhindern, auch wenn die Veränderung an Nachkommen vererbt wird? Begründe deine Position.",
     "Ich würde es unter strengen Regeln befürworten, weil schwere Krankheiten viel Leid bedeuten. Aber die Risiken sind schwer abzuschätzen und die Nachkommen können nicht zustimmen. Deshalb sollte es nur nach gründlicher Forschung und breiter öffentlicher Debatte erlaubt sein.",
     ["Eine Position ist erkennbar.", "Nutzen und Risiken werden abgewogen.", "Die Frage der künftigen Generationen wird bedacht."])
free("Eine KI soll künftig bei Bewerbungen die ersten Entscheidungen treffen. Welche Regeln würdest du fordern?",
     "Ich würde fordern, dass die KI nicht allein entscheidet, sondern ein Mensch das Ergebnis prüft. Außerdem sollten die Kriterien offen sein und regelmäßig auf Benachteiligungen getestet werden. Bewerbende sollten wissen, dass eine KI genutzt wird.",
     ["Mindestens eine Regel wird genannt.", "Die Regel wird begründet.", "Ein ethisches Prinzip wie Fairness oder Transparenz ist erkennbar."])

mc("Was sind „Deepfakes“?", ["mit KI täuschend echt erzeugte oder veränderte Bilder, Videos oder Stimmen", "tiefe Seen", "ein Tauchverfahren", "ein Gerücht"], 0,
   "Deepfakes können zur Täuschung, Rufschädigung oder Manipulation missbraucht werden. Medienkompetenz und Kennzeichnung sind wichtige Gegenmittel.", "Fälschung mit KI.")
mc("Welches ethische Problem kann die gentechnische Veränderung von Nutzpflanzen betreffen?", ["Folgen für Umwelt, Gesundheit und die Abhängigkeit von Saatgut-Konzernen", "Der Name der Pflanze", "Die Form der Blätter", "Die Gartenarbeit"], 0,
   "Befürworter verweisen auf höhere Erträge und Resistenzen; Kritiker auf Risiken und Marktmacht. Die EU regelt Zulassung und Kennzeichnung streng.", "Nutzen und Risiken.")
mc("Welche Aussage zur Verantwortung für Technik ist richtig?", ["Entwickler, Unternehmen, Politik und Nutzer tragen jeweils einen Teil der Verantwortung.", "Nur die Maschine ist verantwortlich.", "Niemand ist verantwortlich.", "Nur die Nutzer sind verantwortlich."], 0,
   "Man spricht von „verteilter Verantwortung“. Gerade bei komplexen Systemen muss klar geregelt werden, wer haftet.", "Mehrere Ebenen.")
mc("Was bedeutet „Transparenz“ bei algorithmischen Entscheidungen?", ["Betroffene sollen nachvollziehen können, nach welchen Kriterien eine Entscheidung zustande kam.", "Der Bildschirm ist durchsichtig.", "Die Daten werden gelöscht.", "Der Computer ist leise."], 0,
   "Transparenz ist Voraussetzung dafür, Fehler und Diskriminierung zu erkennen und Entscheidungen anzufechten.", "Nachvollziehbarkeit.")
tf("Beim „Zweckentfremdungs-Problem“ (Dual Use) ist ausgeschlossen, dass nützliche Forschung missbraucht werden kann.", False,
   "Falsch. Gerade nützliche Technik kann auch für Schaden eingesetzt werden. Deshalb sind Regeln und Aufmerksamkeit wichtig.", "Zwei mögliche Verwendungen.")

# ------------------------------------------------------------------ Ausgabe

# 0.1.53: Ebenen von Entscheidung (Klassenbuch)
topic("entscheidungen")
mc("Du findest ein Portemonnaie und überlegst, ob du es abgibst. Was für eine Entscheidung ist das?", ["eine Gewissensfrage", "eine Gewohnheit", "ein Reflex", "eine Geschmacksfrage"], 0, "Es geht um richtig und falsch und um eine andere Person. Deshalb ist es eine Gewissensfrage.", "Wer hätte einen Schaden, wenn du es behältst?")
match("Ordne die Beispiele der passenden Ebene zu.", [["Du ziehst die Hand von der heißen Herdplatte.", "Reflex"], ["Du putzt dir jeden Morgen die Zähne.", "Gewohnheit"], ["Du wählst zwischen Erdbeer- und Vanilleeis.", "Geschmacksfrage"], ["Du überlegst, ob du einen Diebstahl meldest.", "Gewissensfrage"]], "Vom Reflex bis zur Gewissensfrage wird immer mehr nachgedacht.", "Beginne mit dem, was ganz ohne Nachdenken passiert.")
order("Ordne von „ganz ohne Nachdenken“ bis „sehr gründlich überlegt“.", ["Reflex", "Gewohnheit", "einfache Alltagsentscheidung", "Gewissensentscheidung"], "Je mehr Folgen eine Entscheidung für andere hat, desto gründlicher sollte man nachdenken.", "Bei einem Reflex reagiert der Körper von allein.")
mc("Warum ist ein Reflex keine Entscheidung?", ["Man hat keine Wahl, der Körper reagiert von selbst.", "Er dauert zu lange.", "Er ist immer falsch.", "Er kommt nur bei Tieren vor."], 0, "Zu einer Entscheidung gehört, dass man zwischen Möglichkeiten wählen kann.", "Kannst du den Lidschlagreflex planen?")
short("Etwas, das man oft und fast automatisch tut, nennt man …", ["Gewohnheit", "eine Gewohnheit", "Routine"], "Gewohnheiten sparen Kraft: Man muss nicht jedes Mal neu überlegen.", "Es hat mit „gewöhnt sein“ zu tun.")
mc("Welchen Vorteil haben Gewohnheiten?", ["Man muss nicht über jede Kleinigkeit nachdenken.", "Sie sind immer gut.", "Man kann sie nie ändern.", "Sie ersetzen das Gewissen."], 0, "Das Gehirn hat dann mehr Kraft für wichtige Entscheidungen.", "Stell dir vor, du müsstest beim Zähneputzen jede Bewegung planen.")
tf("Auch eine Gewohnheit kann man hinterfragen und ändern.", True, "Richtig. Zum Beispiel kann man sich abgewöhnen, beim Essen aufs Handy zu schauen.", "Hast du schon einmal etwas an dir geändert?")
multi("Welche Beispiele sind Gewohnheiten?", ["immer am selben Platz sitzen", "vor dem Schlafen lesen", "nach dem Aufstehen das Handy anschauen", "sich für einen Beruf entscheiden", "ein Geheimnis verraten oder nicht"], [0, 1, 2], "Beruf und Geheimnis verlangen echtes Nachdenken und haben größere Folgen.", "Was läuft jeden Tag gleich ab?")
mc("Was gehört zu jeder echten Entscheidung?", ["mindestens zwei Möglichkeiten", "ein Vertrag", "eine Strafe", "ein Publikum"], 0, "Nur wer zwischen Möglichkeiten wählen kann, entscheidet.", "Ohne Wahl keine …")
order("Bringe die Schritte einer überlegten Entscheidung in die richtige Reihenfolge.", ["Situation klären", "Möglichkeiten sammeln", "Folgen für alle abwägen", "sich entscheiden", "Verantwortung für das Ergebnis übernehmen"], "Nach der Entscheidung ist es nicht vorbei: Man steht zu dem, was man getan hat.", "Erst verstehen, worum es geht.")
mc("Was bedeutet „Verantwortung übernehmen“?", ["für die Folgen des eigenen Handelns einstehen", "anderen die Schuld geben", "immer recht haben", "keine Fehler machen"], 0, "Wer verantwortlich handelt, bedenkt die Folgen und steht auch zu Fehlern.", "In dem Wort steckt „Antwort“.")
short("Die innere Stimme, die uns sagt, ob etwas richtig oder falsch ist, heißt …", ["Gewissen", "das Gewissen"], "Das Gewissen meldet sich oft als gutes oder schlechtes Gefühl, bevor oder nachdem man handelt.", "Man kann ein gutes oder ein schlechtes haben.")
mc("Woran merkt man oft, dass eine Entscheidung eine Gewissensfrage ist?", ["Man hat ein ungutes Gefühl, weil man jemandem schaden könnte.", "Sie kostet genau zehn Euro.", "Man entscheidet in einer Sekunde.", "Niemand ist davon betroffen."], 0, "Bei Gewissensfragen geht es um Werte wie Ehrlichkeit, Gerechtigkeit oder Hilfsbereitschaft.", "Denke an das „schlechte Gewissen“.")
match("Geschmacksfrage oder Gewissensfrage?", [["Trage ich den blauen oder den roten Pulli?", "Geschmacksfrage"], ["Sage ich die Wahrheit, obwohl ich Ärger bekomme?", "Gewissensfrage"]], "Beim Pulli gibt es kein richtig oder falsch. Bei der Wahrheit geht es um Ehrlichkeit.", "Wo geht es um einen Wert?")
multi("Welche Entscheidungen sind Gewissensfragen?", ["Verrate ich, dass mein Freund abgeschrieben hat?", "Helfe ich jemandem, der ausgelacht wird?", "Behalte ich zu viel Wechselgeld?", "Nehme ich Pommes oder Reis?", "Sitze ich links oder rechts?"], [0, 1, 2], "In den ersten drei Fällen geht es um Ehrlichkeit, Hilfe und Gerechtigkeit.", "Wo könnte jemand einen Nachteil haben?")
mc("Die Kassiererin gibt dir 10 Euro zu viel zurück. Welcher Wert spricht dafür, es zu sagen?", ["Ehrlichkeit", "Schnelligkeit", "Bequemlichkeit", "Sparsamkeit"], 0, "Das Geld gehört dir nicht, und am Abend fehlt es in der Kasse.", "Es geht um Wahrheit.")
mc("Lina soll ein Geheimnis bewahren. Dann erfährt sie, dass ihre Freundin in Gefahr ist. Vor welchem Konflikt steht sie?", ["Versprechen halten oder Hilfe holen", "Hausaufgaben machen oder spielen", "Tee oder Kakao trinken", "früh oder spät schlafen"], 0, "Zwei Werte stehen gegeneinander: Verlässlichkeit und Schutz. Bei Gefahr geht der Schutz vor.", "Welche beiden Werte stehen sich gegenüber?")
short("Eine Lage, in der zwei Werte gegeneinanderstehen und jede Lösung einen Nachteil hat, heißt …", ["Dilemma", "ein Dilemma", "Wertekonflikt"], "Dilemma kommt aus dem Griechischen und bedeutet etwa „zwei Annahmen“, eine Zwickmühle.", "Man nennt es auch Zwickmühle.")
tf("Bei Gefahr für Leib und Leben darf und soll man auch ein versprochenes Geheimnis einem Erwachsenen anvertrauen.", True, "Richtig. Der Schutz eines Menschen ist wichtiger als das Schweigen. Das ist kein Verrat, sondern Hilfe.", "Was ist wichtiger, das Schweigen oder der Schutz?")
mc("Welche Frage hilft bei einer schwierigen Entscheidung am meisten?", ["Welche Folgen hat das für mich und für andere?", "Was ist am bequemsten?", "Wer schaut gerade zu?", "Was ist am lautesten?"], 0, "Wer an die Folgen für alle denkt, entscheidet verantwortungsvoll.", "Denke an die Betroffenen.")
mc("Welche Regel heißt „Goldene Regel“?", ["Behandle andere so, wie du selbst behandelt werden willst.", "Gold ist wertvoller als Silber.", "Wer zuerst kommt, mahlt zuerst.", "Auge um Auge, Zahn um Zahn."], 0, "Die Goldene Regel gibt es in vielen Religionen und Kulturen. Sie hilft, sich in andere hineinzuversetzen.", "Es geht darum, wie du behandelt werden möchtest.")
cloze("Was du nicht willst, dass man dir tu, das füg auch keinem ___ zu.", [["anderen", "andern", "Anderen"]], "Das ist die Goldene Regel in Reimform.", "Es reimt sich nicht auf „tu“, gesucht ist das Wort davor.")
match("Was beeinflusst die Entscheidung?", [["Alle in der Gruppe machen es.", "Gruppendruck"], ["Meine Eltern haben es so beigebracht.", "Erziehung"], ["Ich bin gerade sehr wütend.", "Gefühl"], ["Es ist verboten.", "Regel"]], "Wer weiß, was ihn beeinflusst, kann freier entscheiden.", "Wut ist ein …")
mc("Deine Freunde überreden dich, jemanden auszuschließen. Wie nennt man diesen Einfluss?", ["Gruppendruck", "Gewissen", "Reflex", "Toleranz"], 0, "Man macht mit, um dazuzugehören. Das Gewissen kann dabei etwas anderes sagen.", "Die Gruppe macht …")
multi("Was hilft gegen Gruppendruck?", ["kurz innehalten und nachdenken", "offen Nein sagen", "sich Verbündete suchen", "einfach mitmachen", "so tun, als hätte man keine Meinung"], [0, 1, 2], "Eine Pause und Verbündete machen es leichter, zur eigenen Meinung zu stehen.", "Wobei bleibst du dir treu?")
mc("Warum ist es oft klug, eine wichtige Entscheidung nicht im Zorn zu treffen?", ["Starke Gefühle verdecken die Folgen.", "Zorn ist verboten.", "Im Zorn kann man nicht sprechen.", "Entscheidungen sind abends immer besser."], 0, "Mit Abstand sieht man die Lage klarer. „Eine Nacht darüber schlafen“ hilft oft.", "Was übersieht man, wenn man wütend ist?")
tf("Auch wer nichts tut, trifft manchmal eine Entscheidung.", True, "Richtig. Wer wegschaut, wenn jemand Hilfe braucht, hat sich gegen das Helfen entschieden.", "Denke an Menschen, die bei Mobbing zusehen.")
mc("Im Bus wird ein Kind beschimpft. Was ist eine mutige und zugleich sichere Entscheidung?", ["den Busfahrer oder andere Erwachsene um Hilfe bitten", "selbst zuschlagen", "filmen und ins Netz stellen", "mitlachen"], 0, "Zivilcourage heißt helfen, ohne sich selbst in Gefahr zu bringen.", "Wer kann schnell und sicher eingreifen?")
short("Mut, sich für andere und für Werte einzusetzen, obwohl es unbequem ist, heißt …", ["Zivilcourage", "Courage"], "courage ist französisch und bedeutet Mut.", "Es beginnt mit „Zivil…“.")
match("Kurzfristig oder langfristig? Ordne die Folgen zu.", [["Ich lerne heute nicht und habe jetzt frei.", "kurzfristige Folge"], ["Mir fehlt der Stoff im nächsten Schuljahr.", "langfristige Folge"]], "Viele Entscheidungen fühlen sich sofort gut an, haben aber später Nachteile.", "Was spürt man sofort?")
mc("Du willst dir ein Handy für 300 Euro kaufen, hast aber 150 Euro. Welche Entscheidung ist am besten überlegt?", ["einen Sparplan machen und Preise vergleichen", "Geld ohne zu fragen nehmen", "sofort das teuerste Modell bestellen", "gar nicht darüber nachdenken"], 0, "Man klärt die Lage, sammelt Möglichkeiten und bedenkt die Folgen.", "Welche Lösung schadet niemandem?")
multi("Was gehört zu einer Pro-und-Kontra-Liste?", ["Gründe dafür", "Gründe dagegen", "nur die Gründe, die mir gefallen", "der Name der Lehrkraft"], [0, 1], "pro = dafür, kontra = dagegen. Eine ehrliche Liste nennt beide Seiten.", "pro und kontra sind Gegensätze.")
mc("Was bedeutet „kontra“?", ["dagegen", "dafür", "vielleicht", "immer"], 0, "pro heißt dafür, kontra heißt dagegen.", "Denke an „Konter“.")
mc("Welche Entscheidung kann man am leichtesten rückgängig machen?", ["welchen Film man heute schaut", "ein Tattoo stechen lassen", "ein Geheimnis verraten", "einen Baum fällen"], 0, "Einen anderen Film kann man morgen schauen. Die anderen Folgen bleiben lange oder für immer.", "Bei welcher bleiben keine dauerhaften Spuren?")
tf("Je größer und dauerhafter die Folgen sind, desto gründlicher sollte man überlegen.", True, "Richtig. Für die Eissorte braucht man keine Liste, für die Berufswahl schon eher.", "Vergleiche Eissorte und Berufswahl.")
match("Welcher Wert steckt hinter der Entscheidung?", [["Ich gebe zu, dass ich die Vase zerbrochen habe.", "Ehrlichkeit"], ["Ich teile mein Pausenbrot.", "Hilfsbereitschaft"], ["Ich lasse alle gleich lange spielen.", "Gerechtigkeit"], ["Ich halte mein Versprechen.", "Verlässlichkeit"]], "Werte sind Vorstellungen davon, was uns wichtig ist. Sie geben Entscheidungen eine Richtung.", "Gleich lang bedeutet …")
mc("Was sind Werte in der Ethik?", ["Vorstellungen davon, was gut und wichtig ist", "Preise im Laden", "Messergebnisse in Physik", "Strafen"], 0, "Werte wie Freiheit, Freundschaft und Gerechtigkeit leiten unser Handeln.", "Es geht nicht um Geld.")
tf("Zwei Menschen können bei derselben Frage verschieden entscheiden und beide gute Gründe haben.", True, "Richtig. Sie gewichten Werte unterschiedlich. Wichtig ist, dass sie ihre Gründe nennen können.", "Sind Werte allen gleich wichtig?")
mc("Welcher Satz ist eine Begründung und keine Ausrede?", ["Ich sage ab, weil ich meiner Oma versprochen habe zu helfen.", "Die anderen machen das auch.", "Ich konnte gar nichts dafür.", "Mir hat keiner gesagt, dass es falsch ist."], 0, "Eine Begründung nennt einen Wert, hier Verlässlichkeit. Ausreden schieben die Verantwortung weg.", "Welcher Satz übernimmt Verantwortung?")
mc("Was ist der Unterschied zwischen „Ich kann nicht“ und „Ich will nicht“?", ["Bei „Ich will nicht“ habe ich eine Wahl getroffen.", "Es gibt keinen.", "„Ich kann nicht“ ist unhöflich.", "„Ich will nicht“ ist immer falsch."], 0, "Wer „Ich will nicht“ sagt, übernimmt Verantwortung für seine Entscheidung.", "Wann gibt es wirklich keine Möglichkeit?")
mc("Welche Entscheidung dürfen Kinder mit 12 Jahren in Deutschland nicht allein treffen?", ["einen Handyvertrag abschließen", "welches Buch sie lesen", "wen sie mögen", "welches Hobby sie interessiert"], 0, "Kinder von 7 bis 17 sind beschränkt geschäftsfähig. Für einen Vertrag mit laufenden Kosten müssen die Eltern zustimmen.", "Wo entstehen monatliche Kosten?")
multi("Wer kann bei einer schweren Entscheidung ein guter Ratgeber sein?", ["eine Vertrauensperson in der Familie", "eine Lehrkraft oder Schulsozialarbeit", "eine Freundin, die ehrlich ist", "ein anonymes Konto im Netz, das Geld verlangt"], [0, 1, 2], "Gute Ratgeber hören zu und wollen dir nicht schaden. Entscheiden musst du am Ende oft selbst.", "Wem kannst du vertrauen?")
tf("Einen Rat anzuhören heißt, dass man nicht mehr selbst entscheidet.", False, "Falsch. Ein Rat zeigt andere Sichtweisen. Die Entscheidung und die Verantwortung bleiben bei dir.", "Wer handelt am Ende?")
order("Paul hat ein schlechtes Gewissen, weil er gelogen hat. Ordne die Schritte, mit denen er es wieder in Ordnung bringt.", ["den Fehler vor sich selbst zugeben", "die Wahrheit sagen", "sich entschuldigen", "es beim nächsten Mal anders machen"], "Ein schlechtes Gewissen kann helfen, etwas wiedergutzumachen und dazuzulernen.", "Zuerst muss Paul selbst einsehen, was falsch war.")
mc("Wozu ist ein schlechtes Gewissen gut?", ["Es zeigt, dass ein eigener Wert verletzt wurde.", "Es hat keinen Sinn.", "Es macht immer krank.", "Es ist eine Strafe vom Gericht."], 0, "Es ist wie eine Warnlampe und kann dazu führen, dass man etwas ändert.", "Denke an eine Warnlampe.")
match("Welche Ebene betrifft die Entscheidung vor allem?", [["Welche Socken ziehe ich an?", "nur mich"], ["Wer übernimmt welchen Dienst zu Hause?", "meine Familie"], ["Welche Regeln geben wir uns im Klassenraum?", "meine Klasse"], ["Welche Gesetze sollen gelten?", "die ganze Gesellschaft"]], "Je mehr Menschen betroffen sind, desto mehr sollten mitreden.", "Wie viele Menschen sind betroffen?")
order("Ordne die Entscheidungen danach, wie viele Menschen betroffen sind, von wenigen zu vielen.", ["Ich lese heute Abend ein Buch.", "Meine Familie zieht in eine andere Wohnung.", "Die Schule ändert den Stundenplan.", "Der Bundestag beschließt ein Gesetz."], "Ich, Familie, Schule, ganzes Land.", "Beginne bei dir selbst.")
cloze("Wer frei entscheiden kann, trägt auch die ___ für sein Handeln.", [["Verantwortung"]], "Freiheit und Verantwortung gehören zusammen.", "In dem gesuchten Wort steckt „Antwort“.")
mc("Welche Aussage passt am besten zu Freiheit und Verantwortung?", ["Je freier ich entscheide, desto mehr bin ich verantwortlich.", "Freiheit heißt, dass mir die Folgen egal sind.", "Verantwortung haben nur Erwachsene.", "Wer frei ist, braucht keine Werte."], 0, "Wer keine Wahl hat, ist kaum verantwortlich. Wer wählen kann, muss für seine Wahl einstehen.", "Wann kann man jemandem etwas vorwerfen?")
free("Beschreibe eine Entscheidung aus deinem Alltag, bei der du länger überlegen musstest. Welche Möglichkeiten gab es und warum hast du dich so entschieden?", "Ich war am selben Tag zu zwei Geburtstagen eingeladen. Ich konnte zu Emil oder zu Lea gehen. Ich habe Lea zuerst zugesagt und wollte mein Wort halten. Bei Emil habe ich mich entschuldigt und ihn am nächsten Tag besucht.", ["Mindestens zwei Möglichkeiten sind genannt.", "Die Entscheidung ist begründet.", "Du musst nichts Privates schreiben, ein ausgedachtes Beispiel zählt auch."])
free("Dein bester Freund hat bei einer Arbeit abgeschrieben, ein anderes Kind wird dafür verdächtigt. Was tust du? Nenne die Werte, die sich gegenüberstehen.", "Es stehen sich Freundschaft und Gerechtigkeit gegenüber. Ich rede zuerst mit meinem Freund und bitte ihn, es selbst zuzugeben, denn das andere Kind soll nicht unschuldig bestraft werden.", ["Zwei Werte sind genannt, zum Beispiel Freundschaft und Gerechtigkeit.", "Die eigene Entscheidung ist begründet."])


def main(out):
    pack = {"subject": "ethik", "version": 2, "title": "Ethik Klasse 5 bis 12 (Gymnasium Thüringen)",
            "source": "Lehrplan Ethik für den Erwerb der allgemeinen Hochschulreife, Gymnasium Thüringen 2012 (Klassenstufen 7/8, "
                      "9/10 und Qualifikationsphase 11/12, Wiederholung 5/6)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/ethik.json")
