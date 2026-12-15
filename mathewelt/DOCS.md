# Lernorbit

Lernen für ein Kind in sechs Fächern (Start mit Mathematik, Klasse 5–12) mit Sternen je Fach, Belohnungstag und Elternbereich.
Bis Version 0.6.9 hieß die App „Mathewelt“. Umstieg siehe unten unter „Daten“.
Alles läuft lokal in Home Assistant, ohne Cloud und ohne eigenes Passwort.
Themen und Aufgaben richten sich zurzeit nach den Lehrplänen für das Gymnasium in Thüringen (Klasse 5–12); Regelschule und weitere Bundesländer sind geplant.

## Einrichtung (einmalig)

Nach der Installation ist niemand eingetragen und niemand hat Zugriff.

1. Unter **Einstellungen → Personen → Benutzer** nachsehen, wie die Konten heißen.
   Das Kind braucht ein eigenes Konto, das **kein Administrator** ist.
   Tipp: Öffnet ein Konto Lernorbit, zeigt die App Benutzername und ID dieses Kontos an.
2. Hier im Reiter **Konfiguration** eintragen:
   - `parent_users`: ein oder mehrere Eltern als Benutzer-ID (32 Zeichen, Einstellungen → Personen → Benutzer, oder auf der Startseite der App ablesen). Namen werden aus Sicherheitsgründen nicht akzeptiert
   - `child_user`: das Konto des Kindes, ebenfalls als Benutzer-ID
3. Speichern und die App **neu starten**.

Andere Konten haben keinen Zugriff. Die Rolle prüft der Server bei jeder Anfrage.

### Optional: Lehrstoff aus dem EduPage-Klassenbuch

Nutzt die Schule EduPage, kann Lernorbit den Lehrstoff aus dem Klassenbuch lesen und die passenden Themen freischalten.
Dafür in der **Konfiguration** eintragen und die App neu starten:

- `edupage_username` und `edupage_password`: das Schülerkonto des Kindes (empfohlen) oder ein Elternkonto
- `edupage_subdomain`: der erste Teil der Schuladresse, bei `https://meineschule.edupage.org` also `meineschule`
- `edupage_child`: nur beim Elternkonto, der Name des Kindes wie in EduPage

Die Zugangsdaten bleiben in Home Assistant und erscheinen nie in der App, in Protokollen oder Sicherungen von Lernorbit.
Zwei-Faktor-Anmeldung wird nicht unterstützt. Der Abruf nutzt das Paket [edupage-api](https://pypi.org/project/edupage-api/) (GPL-3.0).

## Danach im Elternbereich
- **Aufgabenkatalog** (unter Fächer & Lernplan): Themen eines Fachs freigeben, Aufgaben mit Lösung ansehen (bei Karten und Bildern mit markierter Lösung) und einzelne sperren. Fertig sind Biologie, Geografie, Physik, Chemie und Deutsch. Jedes Thema hat mindestens 24 Aufgaben; die App nimmt zuerst Aufgaben, die das Kind noch nie oder am längsten nicht gesehen hat. Je mehr Themen du freigibst, desto seltener wiederholt sich etwas. Freie Antworten bewertest du unter Übersicht → „Jetzt prüfen“. **Zufallsaufgaben** (ab 0.1.43, 51 Stück in Physik, Chemie, Geografie, Biologie und Deutsch) bekommen bei jedem Stellen neue Zahlen bzw. Wörter; im Katalog stehen sie mit dem Abzeichen „Zufallsaufgabe“ und einem Beispiel. Sie gehören zu bestehenden Themen und kommen nur, wenn das Thema freigegeben ist; einzeln sperren geht wie bei jeder Aufgabe. Eine Zufallsaufgabe kommt höchstens einmal je Serie und frühestens am übernächsten Tag wieder, dann mit neuen Werten (auch aus dem Fehlerheft).
- **Fächer & Lernplan → Klassenbuch (EduPage)**: Was im Schuljahr im Unterricht dran war, je Thema zusammengefasst (wie oft, zuletzt). Der erste Abruf holt das ganze Schuljahr ab 1. August, danach ruft Lernorbit werktags ab 15 Uhr die neuen Tage ab. Lektüren (Wort „Kapitel“ und wiederkehrender Buchtitel) und Organisatorisches erscheinen eingeklappt ohne Aufgaben. Standard: Vorschläge mit „Freischalten“ oder „Passt nicht“. Mit „passende Themen automatisch freischalten“ schaltet Lernorbit nach jedem Abruf selbst frei und meldet es mit dem Ereignis `mathewelt_klassenbuch`. **Mathe-Lehrstoff automatisch aus dem Klassenbuch** (Standard an): Nach jedem Abruf (werktags ab 15 Uhr) und nach einem Neustart wird der Mathe-Stoff der letzten 7 Tage ohne Freigabe Lehrstoff der Woche, dazu Festigen und Wiederholung wie im Wochenvorschlag, neue Unterthemen auf „leicht“. Steht in den letzten 7 Tagen kein Mathe-Stoff im Klassenbuch (Ferien), bleibt alles, wie es ist. Home Assistant bekommt das Ereignis `mathewelt_klassenbuch_mathe`. Solange das an ist, lässt sich der Lehrstoff nicht von Hand eintragen, und das Textfeld aus Home Assistant zählt nicht. Ist es aus, gilt der Wochenvorschlag: Freitags nach dem Abruf erscheint auf der Karte der **Mathe-Wochenvorschlag** für die nächste Woche (Schwerpunkt = Stoff der letzten Woche mit dreifachem Gewicht; Festigen = Unterrichtsstoff des ganzen Schuljahrs (ab 1. August), bei dem von den letzten 15 Aufgaben weniger als 80 % beim ersten Versuch richtig waren, 1,5- bis 2,5-fach, höchstens 6 Themen, die unsichersten zuerst; Stoff von vor mehr als 6 Wochen nur, wenn das Thema eingeschaltet ist; und sobald es sitzt, bekommt es sein altes Gewicht zurück; Wiederholung = Stoff von vor 2 bis 4 Wochen; neue Unterthemen auf „leicht“). Du hakst ab, wählst die Stufe und tippst „Übernehmen“ oder „Ablehnen“; „Vorschlag erstellen“ geht auch unter der Woche. **Unter der Woche anpassen**: Tippst du „Jetzt abrufen“ oder schaltest „Mathe-Vorschlag auch unter der Woche bei neuem Stoff“ ein, prüft Lernorbit nach jedem Abruf (automatisch werktags ab 15 Uhr), ob neuer Mathe-Stoff im Klassenbuch steht, der weder im aktuellen Schwerpunkt noch im letzten Vorschlag war. Dann kommt ein Vorschlag für die laufende Woche, neue Themen mit „neu“ markiert. Übernommen gilt er sofort für Aufgaben, die noch nicht begonnen sind; abgelehnter Stoff kommt nicht noch einmal. Home Assistant bekommt dazu das Ereignis `mathewelt_klassenbuch_vorschlag` (unter der Woche mit `unter_der_woche: true` und `neu`). Der **Lernplan nach Stundenplan** schlägt für die anderen Fächer vor, sie am Schultag nach der Stunde zu üben (Freitag → Montag); übernehmen mit einem Knopf. Ist ein Plan vorgemerkt, zeigt die Lernplan-Tabelle mit „Ab Mo …“ schon den kommenden Plan. In den anderen Fächern verteilt Lernorbit die Aufgaben einer Serie nach dem Klassenbuch: ein Thema, das gerade dran war, kommt etwa viermal so oft wie eines, das lange zurückliegt oder nie eingetragen war; der Vorsprung halbiert sich alle drei Wochen. Was im Schuljahr dran war und noch nicht sitzt (von den letzten 15 Aufgaben unter 80 % beim ersten Versuch richtig), kommt zusätzlich 1,5- bis 2,5-mal so oft. Neben jedem freigeschalteten Thema steht der ungefähre Anteil. Abschalten mit „neuer Stoff öfter, älterer seltener“.
- **Fächer & Lernplan**: Fächer einschalten (sobald es Aufgaben gibt), Erfolgsregel und Farbe; Lernplan je Wochentag. Mit „Aufgabenzahl automatisch nach Lernstand“ (Standard an) legst du nur fest, an welchen Tagen ein Fach drankommt; die Zahl wählt Lernorbit je Lerntag aus den Ergebnissen der letzten 4 Wochen ohne den heutigen Tag: sicher und stabil 4, gut 5, meistens richtig 6, unsicher 8, viele Fehler 10, zuletzt deutlich schwächer +2, 3 oder mehr fällige Fehlerheft-Aufgaben +1, höchstens 12, bei weniger als 10 Ergebnissen 6. Abgeschaltet stellst du die Zahl je Tag selbst ein. Nur Mathe ist Pflicht und fest; alle anderen Fächer sind freiwillig, wer sie macht, sammelt dort Extra-Sterne (Sensor-Attribut `pflicht_offen` enthält deshalb nur noch Mathe).
- **Einstellungen → Klasse**: Klasse des Kindes (5–12). Danach sind genau die Themen dieser Klasse aktiv. Ab 0.1.44 erscheinen auch nur die Fächer, die es in dieser Klasse am Gymnasium gibt (z. B. Chemie und Physik ab 7, Spanisch ab 6, Musik und MBI bis 10); ein schon eingeschaltetes Fach bleibt sichtbar. Im Aufgabenkatalog sind Themen höherer Klassen mit „ab Klasse …“ markiert und kommen nicht dran.
- **Neue Fächer (ab 0.1.44)**: Englisch, Spanisch, Geschichte, Ethik, Musik und Medienbildung und Informatik mit je rund 500 bis 700 Aufgaben für Klasse 7/8. Sie starten ausgeschaltet; Themen im Aufgabenkatalog freigeben, dann unter Fächer & Lernplan einschalten. Das EduPage-Klassenbuch erkennt die Fächer und ordnet den Stoff den Themen zu wie bei den anderen Fächern.
- **Einstellungen → Namen**: So spricht die App jede Person an (Standard: Vorname aus Home Assistant).
- **Einstellungen → Belohnung**: Name der Belohnung für 5 Sterne (Standard „Belohnungstag“).
- **Einstellungen → Anrede der Eltern**: So nennt Lernorbit euch gegenüber dem Kind, z. B. „Mama oder Papa“ (Standard „deine Eltern“).
- **Einstellungen → Namen in Home Assistant**: optionale Vorsilbe für Sensoren und Ereignisse. Mit „mia“ heißen sie `sensor.mia_lernwelt_heute`, `sensor.mia_mathewelt_heute`, `mia_mathewelt_serie_abgeschlossen` usw. Praktisch für mehrere Kinder oder damit Automationen nach einem Umzug weiterlaufen. Danach Automationen und Dashboard anpassen.
- **Einstellungen → Lernfreie Tage**: optional Ferien-Sensor und Arbeitstag-Sensor (z. B. aus der Workday-Integration).
- **Einstellungen → Fehlerheft**: wie viele Wiederholungsaufgaben pro Tagestraining (0 bis 5, Standard 4). Fällige Einträge kommen auch dann dran, wenn ihr Thema heute nicht im Plan steht. Was schon ein- oder zweimal geklappt hat, kommt zuerst dran. Was nach 4 Wochen noch nie geklappt hat, geht ins normale Üben zurück (alles andere spätestens nach 8 Wochen).
- **Einstellungen → Anteil Lehrstoff der Woche**: so viel vom Mathe-Tagestraining kommt fest aus dem Lehrstoff der Woche (aus, 15, 25, 35 oder 50 %, Standard 25 %; mindestens 2 Aufgaben, höchstens die Hälfte, bei mehreren Schwerpunkten gleichmäßig verteilt). Ein eigener Tagesplan für einen bestimmten Tag hat Vorrang, die Freitagskontrolle richtet sich weiter nach dem, was in der Woche geübt wurde.
- **Fächer & Lernplan → Mathe-Themen / Mathe-Wochenplan** (Knöpfe bei Mathematik): Mathe-Themen, Gewichtung, Schwierigkeit, Lehrstoff der Woche; Vorschau je Tag, lernfreie Tage, eigener Tagesplan.
- **Neue Mathe-Aufgabentypen nach einem Update** kommen immer **ausgeschaltet** dazu, damit sich die Tagesaufgaben nicht ungefragt ändern. Einschalten unter Mathe-Themen, über „Lehrstoff der Woche“ (z. B. „Kontostand, Winkelsumme im Dreieck“) oder mit dem Mathe-Wochenvorschlag. Achtung: Wer die Klasse neu wählt, schaltet alle Themen dieser Klasse ein, auch vorher ausgeschaltete.
- **Übersicht → Wartet auf dich**: alles, was eine Entscheidung braucht (Belohnungen, freie Antworten, pausierte Themen, Lehrstoff-Fehler, Klassenbuch-Vorschläge) an einer Stelle.
- **Schulnoten**: Noten aus Klassenarbeiten eintragen und mit dem App-Lernstand vergleichen.
- **Einstellungen → Neu anfangen**: Lernverlauf löschen und mit dem Einstufungstest neu beginnen. Themen und Einstellungen bleiben, Sterne wahlweise. Vorher wird automatisch gesichert.
- **Übersicht → Noch nicht im Unterricht**: Unterthemen, die das Kind mit „Hatten wir noch nicht“ gemeldet hat, wieder freigeben. Für die anderen Fächer gibt es eine eigene Karte, freigeben geht dort oder im Aufgabenkatalog („Wieder freigeben“ beim pausierten Thema).

## So läuft ein Tag
- Mo–Do Mathe nach Lernstand, mindestens 30 und höchstens 45 Minuten: Die Ergebnisse der letzten 4 Wochen (ohne heute) legen die Übungszeit fest (sicher und stabil 30, gut 33, meistens richtig 36, unsicher 40, viele Fehler 45 Minuten, zuletzt deutlich schwächer +5, wenig Ergebnisse 35). Die gemessene Zeit je Aufgabe (Durchschnitt der letzten 4 Wochen, Pausen zählen höchstens 5 Minuten; ohne Messwerte 100 Sekunden; waren die letzten 3 Tagestrainings langsamer, gilt ihr Tempo; bei einem neuen Lehrstoff-Schwerpunkt 20 % mehr Zeit je Aufgabe) macht daraus die Aufgabenzahl, 8 bis 40. Wer schnell ist, bekommt mehr Aufgaben, damit es 30 Minuten werden, außer es sitzt: Bei „sicher und stabil“ reichen 15, bei „klappt gut“ 20 Aufgaben, auch wenn es dann kürzer als 30 Minuten dauert; wer langsam ist, weniger, damit es nicht über 45 Minuten geht. Im Lernplan steht, wie lange die letzten Tagestrainings wirklich gedauert haben. Reihenfolge: zwei sichere Aufgaben zum Warmwerden, dann die Unterthemen mit dem meisten Übungsbedarf am Stück, zum Schluss eine sichere. Stern ab 80 % richtig. Während der Serie steht oben die geschätzte Restzeit; ab 45 Minuten aktiver Übungszeit und mindestens 8 fertigen Aufgaben darf das Kind „Für heute fertig“ wählen, unangefangene Aufgaben fallen dann weg und der Stern zählt anteilig. Unter Fächer & Lernplan abschaltbar (dann fest 15, Stern ab 12). Freitag Lernzielkontrolle mit 20 Aufgaben, nach Themen geordnet und auf der Stufe des Kindes, Stern ab 16.
- Bis zu 3 Versuche je Aufgabe: Hinweis (auf Wunsch mit Bild), dann der vollständige Rechenweg Schritt für Schritt (schriftlich Ziffer für Ziffer, Brüche mit jedem Zwischenschritt), das Ergebnis erst am Ende.
- Bei Sachaufgaben gibt es einen Textmarker (Gelb, Grün, Blau, Radierer). Die Markierungen bleiben auf dem Tablet gespeichert.
- Was beim ersten Versuch falsch war, kommt nach 1, 3 und 7 Tagen aus dem Fehlerheft wieder, in Mathe mit neuen Zahlen, in den anderen Fächern mit neu gemischten Antworten (Zufallsaufgaben mit neuen Werten).
- Jedes Fach hat ein eigenes Sternenkonto: höchstens ein Stern je Fach und Tag, 5 Sterne im selben Fach = Belohnung. Weitere Fächer schaltest du unter Fächer & Lernplan ein.
- Abzeichen gibt es zusätzlich, sie ändern nichts an Sternen und Belohnungen. Jedes eingeschaltete Fach hat eigene Abzeichen (erster Stern, 10, 25, 50 und 100 Sterne, fehlerfrei, Entdecker, Forscher, Ass, Fehlerjäger, Profi je Thema), dazu fächerübergreifende wie „Vielseitig“ (3 Fächer an einem Tag), „Universalgenie“ (5 Fächer), „Alles erledigt“, „Treue Seele“ (10 Lerntage) „Wochenend-Held“, „Volltreffer“ (alle 6 Fächer an einem Tag) und „Abzeichen-Sammler“.
- Wochenziele: Für jedes eingeschaltete Fach mit Plan in dieser Woche gibt es ein Sterne-Ziel als **Bonusziel** (die Fächer sind freiwillig); Bonusziele zählen nicht für „alle Wochenziele geschafft“. Das Fehlerheft-Ziel zählt alle Fächer.
- Wochenstreifen (ab 0.1.36): An Lerntagen zeigt die Begrüßung Montag bis Freitag mit Stern oder Haken und wie viele Mathesterne noch bis zur Belohnung fehlen.
- Etappen (ab 0.1.36): Das Mathe-Tagestraining ist in 3 Etappen geteilt. Dazwischen kann dein Kind 2 Minuten Pause machen, die nicht als Übungszeit zählt. Einstellungen → Lernen → „Etappen im Mathe-Tagestraining“ (aus, 2, 3, 4).
- Ziehen und Setzen (ab 0.1.37): Bei acht Mathe-Aufgabentypen setzt dein Kind die Antwort in einer Zeichnung: auf dem Zahlenstrahl, im Koordinatensystem oder mit einem Geodreieck, das sich verschieben und drehen lässt. Nach einem Update sind sie aus; einschalten unter Mathe-Themen (Bruchrechnung, Rationale Zahlen, Koordinatensystem, Winkel).
- Ferien-Fitness (ab 0.1.37): An Ferientagen (Montag bis Freitag) zeigt die Startseite eine freiwillige Mini-Runde Mathe von etwa 10 Minuten, teils aus dem Fehlerheft. Kein Stern, keine Pflicht. Ferien erkennt die App am Ferien-Sensor (Einstellungen → Lernfreie Tage) oder an einem freien Tag mit „Ferien“ im Namen. Einstellungen → Lernen → „Ferien-Fitness“ (aus, 5, 10, 15 Minuten).
- Wunschtag (ab 0.1.36): Bei einer verdienten Belohnung wünscht sich dein Kind einen Samstag oder Sonntag. Du siehst den Wunsch unter „Wartet auf dich“ und genehmigst ihn mit einem Tipp, oder wählst einen anderen Tag.
- Wochenrückblick (ab 0.1.35): Ab Freitag nach der Lernzielkontrolle und am Wochenende sieht dein Kind auf der Startseite die Karte „Meine Woche“: Lerntage mit Stern oder Haken, Aufgaben und Sterne der Woche, Ergebnis der Kontrolle, was besser geworden ist, was schon richtig gut klappt, was nächste Woche weiter geübt wird und neue Abzeichen. Ohne Noten, nur Ermutigung. In Ferienwochen ohne Übung erscheint sie nicht.
- Eine Serie, die vor Mitternacht begonnen wurde, kann bis 1 Uhr fertig gemacht werden. Eine am Freitag angefangene Lernzielkontrolle kann bis Sonntagabend fertig gemacht werden (Stern zählt für Freitag); Freitag bis Sonntag ab 19 Uhr meldet das Ereignis `mathewelt_kontrolle_offen`, dass sie noch offen ist.

## Daten
`/data/mathewelt.sqlite`, nächtliche Kopien in `/data/backups/` (30 Tage). Teil jeder HA-Sicherung.
Vor „Wiederherstellen“ und „Neu anfangen“ legt die App zusätzlich eine Kopie des alten Stands an.

Umstieg von der Mathewelt 0.6.x: Weil Lernorbit neu bei 0.1.0 beginnt, bietet Home Assistant kein Update an.
Vorher „Sicherung herunterladen“, App deinstallieren, Lernorbit installieren, Benutzer-IDs eintragen und die Datei
über „Wiederherstellen“ einspielen. Alle Sterne und Belohnungen landen im Konto Mathematik. Ausführlich in
`docs/wartung.md` im Repository.

## In Home Assistant
Die Namen der Sensoren und Ereignisse bleiben trotz des neuen App-Namens gleich (`lernwelt`/`mathewelt`), damit bestehende Automationen und Karten weiterlaufen. Nur die Anzeigenamen heißen jetzt „Lernorbit …“.

Mit einer Vorsilbe (Einstellungen → Namen in Home Assistant) steht sie vor allen Namen, z. B. `sensor.mia_lernwelt_heute` und `mia_mathewelt_abzeichen`.

- `sensor.mathewelt_heute`: lernfrei, offen, einstufung, in_arbeit, geschafft, nicht_geschafft; Attribut `ferien_fitness` (offen, in_arbeit, geschafft, sonst leer)
- `sensor.mathewelt_sterne`: Mathesterne, Attribute fortschritt, ziel, genehmigt
- `sensor.lernwelt_<fach>` (mathe, deutsch, geografie, chemie, physik, biologie): Sternenstand des Fachs; Attribute heute, heute_text, aufgaben_heute, pflicht, eingeschaltet, fortschritt, ziel, offene_belohnungen
- `sensor.lernwelt_heute`: Zahl der heute geschafften Fächer; Attribute geplant, offen, pflicht_offen, alles_geschafft, lernfrei, faecher, sterne, text
- Ereignisse: `mathewelt_serie_abgeschlossen` (kind, art, z. B. `ferien`; day, total, first_correct, final_correct, success), `mathewelt_fach_serie_abgeschlossen` (fach, fach_name, richtig, gesamt, stern), `mathewelt_belohnung_verdient` (mit fach), `mathewelt_belohnung_genehmigt`, `mathewelt_wochenbericht` (mit faecher und gesamt), `mathewelt_alles_geschafft` (einmal am Tag, wenn alle geplanten Fächer erledigt sind), `mathewelt_nicht_im_unterricht` (mit fach, fach_name, unterthema, aufgabe), `mathewelt_abzeichen`, `mathewelt_klassenbuch` (freigeschaltet: Liste „Fach: Thema“), `mathewelt_kontrolle_offen` (day, done, total, angefangen, bis; Freitag bis Sonntag ab 19 Uhr, wenn die Lernzielkontrolle noch offen ist)
- Vorlagen für Benachrichtigungen und eine Kachel mit allen Fächern: `examples/` im Repository

Lernorbit schaltet nichts automatisch frei (keine Spielzeit, keine Geräte). Das machen die Eltern selbst.

## Nachweise und Lizenzen
Lernorbit steht unter der GNU General Public License 3.0 (GPL-3.0), Copyright © 2026 BabyIsh88. Fremde Bestandteile behalten ihre Lizenz: edupage-api für das optionale Klassenbuch (GPL-3.0-or-later), FastAPI (MIT), Starlette und Uvicorn (BSD-3-Clause), Kartendaten von Natural Earth (gemeinfrei) und Ländernamen aus world-countries (ODbL 1.0). Die Themen richten sich nach den Thüringer Lehrplänen, Lehrplantexte sind nicht enthalten. Vollständige Liste: https://github.com/BabyIsh88/lernorbit/blob/main/NACHWEISE.md
