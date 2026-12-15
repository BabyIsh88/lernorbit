"""Erzeugt mathewelt/backend/mathewelt/packs/ethik.json (Ethik, Gymnasium Thüringen, Klasse 7/8).

Aufruf: python tools/gen_ethik.py mathewelt/backend/mathewelt/packs/ethik.json

Grundlage ist der Lehrplan Ethik für den Erwerb der allgemeinen Hochschulreife (Thüringen, 2012), Abschnitt 2.2
(Klassenstufen 7/8) mit den vier Lernbereichen Ich, Ich und Wir, Wir und die Anderen, Die Welt und ich. Zwei Themen
aus Abschnitt 2.1 (Klassenstufen 5/6) stehen als Wiederholung dabei.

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

# ------------------------------------------------------------------ Ausgabe


def main(out):
    pack = {"subject": "ethik", "version": 1, "title": "Ethik Klasse 7/8 (Gymnasium Thüringen)",
            "source": "Lehrplan Ethik für den Erwerb der allgemeinen Hochschulreife, Gymnasium Thüringen 2012 (Klassenstufen 7/8, "
                      "Wiederholung 5/6)",
            "topics": TOPICS, "tasks": T}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(len(T), "Aufgaben")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/backend/mathewelt/packs/ethik.json")
