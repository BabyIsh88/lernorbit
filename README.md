<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/readme-banner-dunkel.png">
    <img alt="Lernorbit" src="docs/logo/readme-banner-hell.png" width="100%">
  </picture>
</p>

<p align="center">
  <b>Lernen für Klasse 5 bis 12 als Home-Assistant-App: jeden Tag ein paar Aufgaben, Sterne je Fach sammeln, Belohnungstag verdienen.</b>
</p>

<p align="center">
  <a href="mathewelt/CHANGELOG.md"><img alt="Version" src="https://img.shields.io/badge/version-0.1.55-6d4aff"></a>
  <a href="LICENSE"><img alt="Lizenz GPL-3.0" src="https://img.shields.io/badge/Lizenz-GPL--3.0-0a7bbb"></a>
  <img alt="Home Assistant App" src="https://img.shields.io/badge/Home%20Assistant-App-41BDF5?logo=homeassistant&amp;logoColor=white">
  <img alt="Python 3.12+" src="https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&amp;logoColor=white">
  <img alt="Klasse 5–12" src="https://img.shields.io/badge/Klasse-5%E2%80%9312-f59e0b">
  <img alt="Lehrplan Thüringen" src="https://img.shields.io/badge/Lehrplan-Th%C3%BCringen%20Gymnasium%20Kl.%205%E2%80%9312-16a34a">
  <a href="https://github.com/BabyIsh88/lernorbit/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/BabyIsh88/lernorbit/actions/workflows/tests.yml/badge.svg"></a>
  <a href="NACHWEISE.md"><img alt="Nachweise und Lizenzen" src="https://img.shields.io/badge/Nachweise-Lizenzen-64748b"></a>
</p>

<p align="center">
  <a href="#warum-lernorbit">Funktionen</a> ·
  <a href="#installation-in-home-assistant">Installation</a> ·
  <a href="#alle-regeln-im-überblick">Regeln</a> ·
  <a href="#themen">Themen</a> ·
  <a href="#häufige-fragen">Fragen</a> ·
  <a href="mathewelt/CHANGELOG.md">Änderungen</a> ·
  <a href="NACHWEISE.md">Nachweise &amp; Lizenzen</a>
</p>

Das Kind lernt auf dem Tablet in der Home-Assistant-App, die Eltern steuern alles im Elternbereich derselben App.
Alles läuft lokal in Home Assistant, ohne Cloud-Dienst, ohne eigenes Passwort und ohne offenen Port.
Ob eine Antwort richtig ist, entscheidet immer der Code exakt und nachvollziehbar: in Mathe der Rechenkern, in den
anderen Fächern die hinterlegte, geprüfte Lösung. Nie eine KI.

> **Zurzeit nur für Thüringen, Gymnasium, Klasse 5 bis 12.** Themen, Aufgaben und Klassenstufen richten sich nach den
> Lehrplänen für das **Gymnasium in Thüringen**. Die **Regelschule** (Hauptschul- und Realschulabschluss) fehlt noch
> und folgt. In anderen Bundesländern kommen manche Themen früher, später oder gar nicht dran.
> Weitere Bundesländer mit ihren eigenen Lehrplänen sind geplant. Bis dahin lassen sich Themen im Elternbereich
> passend zum eigenen Unterricht ein- und ausschalten.

| Auf einen Blick | |
|---|---|
| Lehrplan | Thüringen, Gymnasium, Klasse 5–12 (Regelschule und weitere Bundesländer geplant) |
| Fächer | 20 Fächer: Mathematik (Klasse 5–12); Deutsch, Englisch, Französisch, Latein, Russisch, Spanisch, Italienisch, Geschichte, Geografie, Ethik, Musik, Medienbildung und Informatik, Chemie, Physik mit Astronomie, Biologie (Aufgaben bis Klasse 12, Musik und MBI bis 10); Mensch – Natur – Technik (5/6); Sozialkunde, Wirtschaft und Recht, Informatik (9 bis 12). Es erscheinen nur die Fächer der eingestellten Klasse |
| Aufgaben | Mathe: 150 Aufgabentypen, jedes Mal neue Zahlen. Andere Fächer: über 24.000 geprüfte Aufgaben, mindestens 24 je Thema, neue Themen 48, dazu 54 Aufgabenarten mit Zufallswerten |
| Motivation | Sterne je Fach, 5 Sterne = Belohnungstag (nur Eltern genehmigen), Wochenziele, 77 Abzeichen plus je Fach zehn eigene |
| Unterricht | Lehrstoff der Woche von Hand oder optional aus dem EduPage-Klassenbuch; neuer Stoff bekommt einen festen Teil des Tagestrainings |
| Eltern | Jede Eingabe, Fehlerarten, Fehlerheft, Wochenberichte, Schulnoten, Sicherung |

> **Von der Mathewelt über die Lernwelt zu Lernorbit.** Lernorbit ist die Weiterentwicklung der Mathewelt und hieß bis
> Version 0.1.38 „Lernwelt“. Neuer Name und neues Logo ab 0.1.39, modernes Design passend zum Logo ab 0.1.40, alles andere (Daten, Sensoren, Ereignisse) bleibt gleich. Mathe läuft wie bisher.
> Die Versionszählung begann mit 0.1.0 neu. Wer die Mathewelt 0.6.x installiert hat, steigt einmalig per
> Neuinstallation und „Wiederherstellen“ um, siehe
> [docs/wartung.md](docs/wartung.md#umstieg-von-der-mathewelt-06x-auf-die-lernwelt-010).

## Warum Lernorbit?

- **Jeden Tag ein bisschen statt Stress vor der Arbeit.** Mathe an Schultagen passend zum Lernstand, 30 bis 45 Minuten, freitags eine kleine Lernzielkontrolle, am Wochenende frei. Ferien und Feiertage erkennt die App über Home Assistant.
- **Motivation, die die Eltern in der Hand haben.** Sterne sammeln, fünf Sterne sind ein Belohnungstag. Den genehmigen nur die Eltern, nichts wird automatisch freigeschaltet.
- **Hilfe wie von einer geduldigen Nachhilfe.** Erst ein Hinweis, auf Wunsch mit Bild, dann der vollständige Rechenweg zum Durchklicken: schriftlich Ziffer für Ziffer wie im Heft, bei Brüchen jeder Zwischenschritt. Das Ergebnis kommt erst ganz am Ende, abtippen gilt nicht.
- **Textaufgaben verstehen.** Mit dem Textmarker markiert das Kind Zahlen, Angaben und die Frage direkt in der Aufgabe.
- **Fehler kommen wieder, bis sie sitzen.** Das Fehlerheft holt knifflige Aufgaben nach 1, 3 und 7 Tagen zurück, in Mathe mit neuen Zahlen, in den anderen Fächern mit neu gemischten Antworten.
- **Probe-Klassenarbeit.** 10 Aufgaben zu einem Thema, von leicht bis schwer, 20 Minuten, ohne Hilfe. Am Ende eine Note als Einschätzung.
- **Wochenziele und Abzeichen in allen Fächern.** Kleine Ziele für jede Woche (je freiwilligem Fach als Bonusziel so viele Sterne, wie der Lernplan Tage hat) und 77 Abzeichen, dazu je Fach „Start“, „Fan“, „Experte“, „Meister“, „Legende“, „Entdecker“, „Forscher“, „Ass“, „Fehlerjäger“ und „fehlerfrei“ sowie „Profi“ je Thema.
- **Rechnen wie im Heft.** Schriftliches Malnehmen und Teilen direkt im Rechenkästchen, die App zeigt auf Wunsch das erste falsche Kästchen. Terme und Gleichungen gehen Zeile für Zeile, die App zeigt, in welcher Zeile etwas nicht mehr stimmt.
- **Üben auf Papier.** Zu jedem Thema ein Arbeitsblatt mit Lösungsseite drucken oder als PDF speichern.
- **20 Fächer, viel Abwechslung.** Über 24.000 geprüfte Aufgaben von Deutsch und Englisch über Latein, Französisch, Geschichte und Chemie bis Informatik, mit Karten, Bildern und eigenen Lesetexten. Angezeigt werden nur die Fächer, die zur Klasse passen. Dazu 51 Aufgabenarten mit Zufallswerten wie in Mathe (Dichte, Ohmsches Gesetz, molare Masse, Maßstab, Ortszeit, Leitformen, Konjunktiv und mehr), die jedes Mal neue Zahlen oder Wörter bringen. Die App nimmt zuerst Aufgaben, die das Kind noch nie oder am längsten nicht gesehen hat.
- **Mathe von Klasse 5 bis 12, passend zum Unterricht.** 150 Aufgabentypen in 26 Themen, je drei Schwierigkeitsstufen, die sich von selbst anpassen.
- **Eltern sehen, wo es hakt.** Jede Eingabe, jede Bearbeitungszeit, erkannte Fehlermuster mit Beispielen und Tipps, ein Wochenbericht mit allen Fächern und der Vergleich mit den echten Schulnoten.
- **Passend zum Unterricht.** „Lehrstoff der Woche“ eintragen (im Elternbereich oder über ein Textfeld in Home Assistant), und genau das bekommt einen festen Teil des Tagestrainings (Standard ein Viertel, einstellbar).
- **Lehrstoff aus dem EduPage-Klassenbuch (optional).** Lernorbit liest, was im Schuljahr im Unterricht dran war, ordnet es den Themen zu und schlägt sie zum Freischalten vor oder schaltet sie selbst frei. In Mathe macht Lernorbit freitags einen Wochenvorschlag (Schwerpunkt und Wiederholung), den die Eltern genehmigen; den Lernplan der anderen Fächer schlägt die App nach dem Stundenplan vor. In den anderen Fächern verteilt Lernorbit die Aufgaben selbst: was gerade dran war, kommt öfter, älterer Stoff seltener. Lektüren und Organisatorisches erkennt die App und macht daraus keine Aufgaben.
- **Privat und sicher.** Läuft nur in deinem Home Assistant, keine Werbung, keine KI, keine Daten an Dritte. Einzige Ausnahme ist das freiwillige Klassenbuch: dann fragt die App die eigene Schule bei EduPage ab.

<table>
  <tr>
    <td width="50%"><img src="docs/bilder/aufgabe-bildhilfe.png" alt="Aufgabe mit Bruchstreifen als Bildhilfe"></td>
    <td width="50%"><img src="docs/bilder/abzeichen.png" alt="Meine Sterne: die nächsten Abzeichen mit Fortschritt"></td>
  </tr>
  <tr>
    <td><b>Bildhilfen:</b> Zum Hinweis gibt es Bruchstreifen und -kreise, ein Punktefeld beim Einmaleins und einen Zahlenstrahl bei negativen Zahlen.</td>
    <td><b>Abzeichen:</b> 77 Medaillen mit eigener Grafik, eigene Abzeichen je Fach und ein Profi-Abzeichen je Thema. Sie zeigen Fortschritt, ohne an den Sternen etwas zu ändern.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/kind-start.png" alt="Startseite des Kindes"></td>
    <td><img src="docs/bilder/fortschritt.png" alt="Mein Fortschritt mit Kalender und Wochenbalken"></td>
  </tr>
  <tr>
    <td><b>Startseite:</b> Was heute dran ist und die Sterne bis zur Belohnung auf einen Blick, nur mit den eingeschalteten Fächern.</td>
    <td><b>Mein Fortschritt:</b> Kalender mit Sternen, Wochenbalken und wie gut jedes Thema läuft.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/eltern-kalender.png" alt="Elternbereich: Kalender zum Planen"></td>
    <td><img src="docs/bilder/schulnoten.png" alt="Schulnoten im Vergleich mit dem App-Lernstand"></td>
  </tr>
  <tr>
    <td><b>Kalender zum Planen:</b> Tag antippen und dort lernfrei, Umfang und Themen festlegen.</td>
    <td><b>Schulnoten:</b> Noten aus Klassenarbeiten eintragen und sehen, ob sie zum Lernstand in der App passen.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/rechenweg-schriftlich.png" alt="Schriftliches Malnehmen Ziffer für Ziffer im Kästchenraster"></td>
    <td><img src="docs/bilder/rechenweg-brueche.png" alt="Rechenweg mit gemischter Zahl und Kehrwert"></td>
  </tr>
  <tr>
    <td><b>Schriftlich rechnen:</b> Das Raster wächst Ziffer für Ziffer. Blau umrandet ist, womit gerade gerechnet wird, gelb die neue Ziffer.</td>
    <td><b>Brüche:</b> Jeder Zwischenschritt einzeln, vom Umwandeln der gemischten Zahl bis zum Kürzen.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/textmarker.png" alt="Sachaufgabe mit Textmarker"></td>
    <td><img src="docs/bilder/geografie-karte.png" alt="Geografie: Karte von Afrika, richtige Stelle grün markiert"></td>
  </tr>
  <tr>
    <td><b>Textmarker:</b> Zahlen und Angaben gelb, die Frage grün. Antippen oder darüberwischen.</td>
    <td><b>Geografie:</b> Land auf der Karte antippen. Nach der Auflösung ist die richtige Stelle grün, die angetippte rot.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/chemie-periodensystem.png" alt="Chemie: Element im Periodensystem antippen"></td>
    <td><img src="docs/bilder/chemie-trennverfahren.png" alt="Chemie: vier Trennverfahren zum Antippen"></td>
  </tr>
  <tr>
    <td><b>Chemie:</b> Elemente im Periodensystem finden, nach Periode und Hauptgruppe oder nach Namen.</td>
    <td><b>Trennverfahren:</b> Filtrieren, Eindampfen, Destillieren und Dekantieren erkennen. Die Bilder verraten keine Namen.</td>
  </tr>
  <tr>
    <td><b>Rechenweg eintippen:</b> Bei Gleichungen und Termen prüft die App jede Zeile und zeigt die erste, in der etwas nicht mehr stimmt.</td>
    <td><b>Arbeitsblatt:</b> Aufgaben zum Drucken, mit Rechenkästchen und eigener Lösungsseite.</td>
  </tr>
  <tr>
    <td><img src="docs/bilder/rechenweg-zeilen.png" alt="Term Zeile für Zeile umgeformt, die erste falsche Zeile ist rot markiert"></td>
    <td><img src="docs/bilder/arbeitsblatt.png" alt="Arbeitsblatt mit zehn Gleichungen und Rechenkästchen"></td>
  </tr>
  <tr>
    <td><img src="docs/bilder/deutsch-lesetext.png" alt="Deutsch: Lesetext im Kasten über der Frage"></td>
    <td><b>Deutsch:</b> Kurze, eigens geschriebene Lesetexte, Gedichte und Zeitungsmeldungen stehen über der Frage. So bleibt der Text beim Antworten sichtbar.</td>
  </tr>
</table>

<sub>Bilder aus der Vorschau mit Beispieldaten (iPad).</sub>

## Alle Regeln im Überblick

| Bereich | Regel |
|---|---|
| Mo–Do | Mathe-Tagestraining nach Lernstand, mindestens 30 und höchstens 45 Minuten: Der Lernstand legt die Übungszeit fest (sicher und stabil 30, gut 33, meistens 36, unsicher 40, viele Fehler 45 Minuten, zuletzt schwächer +5), die gemessene Zeit je Aufgabe ergibt die Aufgabenzahl (8 bis 40; zuletzt langsamer oder neues Thema: vorsichtiger geplant); wer sicher ist und schnell löst, darf unter 30 Minuten bleiben (sicher und stabil höchstens 15, klappt gut höchstens 20 Aufgaben); zwei sichere Aufgaben zum Warmwerden, dann der größte Übungsbedarf, zum Schluss eine sichere. Stern ab 80 % richtig. Ab 45 Minuten Übungszeit (und mindestens 8 Aufgaben) darf das Kind aufhören, dann zählen die bearbeiteten Aufgaben. Abschaltbar (dann fest 15, Stern ab 12) |
| Freitag | Lernzielkontrolle mit 20 Aufgaben zu den Wochenthemen, Stern ab 16, Lernstandsstufe; angefangen kann sie bis Sonntagabend fertig werden |
| Sa/So | lernfrei; Ferien und Feiertage optional über HA-Sensoren |
| Ende der Ferien | Die letzten 2 Ferientage (Mo–Fr ohne Feiertage, Heiligabend und Silvester, einstellbar 0–5) sind wieder normale Lerntage mit Stern, zum Einstimmen auf die Schule. Nur in Ferien ab 5 Werktagen und wenn der Ferien-Sensor ein Enddatum liefert |
| Sterne | Eigenes Sternenkonto je Fach, höchstens ein Stern je Fach und Tag. 5 Sterne im selben Fach = Belohnungstag (Name einstellbar). Nur Eltern genehmigen (Sa/So) und lösen ein (−5 Sterne aus diesem Fach). Sterne verschiedener Fächer werden nie zusammengezählt. Es wird nichts automatisch freigeschaltet. |
| Fächer und Lernplan | Startseite mit Tagesplan und einer Kachel je Fach der eingestellten Klasse. Nur Mathe ist Pflicht; alle anderen Fächer sind freiwillig und bringen Extra-Sterne. Eltern legen je Fach fest, an welchen Wochentagen es drankommt; die Aufgabenzahl wählt die App nach dem Lernstand der letzten 4 Wochen (4 bei sicher und stabil bis 12 bei vielen Fehlern, abschaltbar) (sofort, ab morgen oder ab nächster Woche) und die Erfolgsregel (Standard: Stern ab 80 % richtig). Mathe ist Pflicht (Mo–Do nach Lernstand, freitags 20). Ein Fach lässt sich erst einschalten, wenn es geprüfte Aufgaben dafür gibt |
| Biologie und Aufgabenkatalog | 312 geprüfte Aufgaben Klasse 7/8 in 12 Themen, alle zuerst aus. Eltern sehen jede Aufgabe mit Lösung, geben Themen frei und sperren einzelne Aufgaben. Neun Formate: Auswahl, Mehrfachauswahl, richtig/falsch, Kurzantwort, Lückentext, Zuordnung, Reihenfolge, Bild antippen, freie Antwort (Elternprüfung). Zwei Versuche, Tipp, Erklärung. Mindestens 24 Aufgaben je Thema, neue Themen 48; die App nimmt zuerst Aufgaben, die das Kind noch nie oder am längsten nicht gesehen hat |
| Geografie mit Karten | 408 geprüfte Aufgaben Klasse 7/8 in 16 Themen (Gradnetz, Plattentektonik, Klima und Klimadiagramme, Vegetationszonen, Tourismus, Landwirtschaft, Energie, Bevölkerung, Gesteine, Kontinente und Staaten, Nachhaltigkeit und Wald). Echte Karten (Welt, Europa, Afrika, Lateinamerika, Asien) zum Antippen, vergrößerbar; Klimadiagramme, Bevölkerungsdiagramme und Schemazeichnungen. Nach der Auflösung zeigt die Karte die richtige Stelle grün |
| Physik und Astronomie | 529 geprüfte Aufgaben Klasse 7/8 in 18 Themen (Dichte, Geschwindigkeit, Kraft, Druck, Licht, Linsen, Erde und Mond, Energie, Sonnensystem, Stromkreis, ohmsches Gesetz, Wärme, Temperatur und Thermometer, Ausdehnung bei Erwärmung, Wärmeübertragung und Dämmung, Magnetismus, Experimente und Versuchsprotokoll). Bilder zum Antippen: Schaltzeichen, Schaltungen, Schatten, Linsen, Mondphasen, Finsternisse, Planeten, Teilchenmodell, Erwärmungskurve. Rechenaufgaben werden genau geprüft: 2,5 und 2.5 zählen gleich, die Einheit darf fehlen, aber nicht falsch sein |
| Chemie | 432 geprüfte Aufgaben Klasse 7/8 in 18 Themen (Laborgeräte und Sicherheit, chemische Reaktion und Energie, Atombau, Periodensystem, Stoffmenge, Sauerstoff, Wasserstoff, Wasser, Metalle, Redoxreaktion und Hochofen, Säuren, Basen, Neutralisation, Salze), dazu drei Wiederholungsthemen aus Mensch-Natur-Technik. Bilder zum Antippen: Laborgeräte, Gasbrenner, Trennverfahren, Schalenmodell, Periodensystem, pH-Skala, Energiediagramme. Formeln dürfen mit normalen Ziffern getippt werden (H2O) |
| Deutsch | 480 geprüfte Aufgaben Klasse 7/8 in 19 Themen (Figuren charakterisieren, Aktiv und Passiv, Konjunktiv und indirekte Rede, Pronomen, Attribute, Satzgefüge, Zeichensetzung, Rechtschreibung, Wortbildung, Sprachwandel, Kurzgeschichte und Novelle, Gedichte und Balladen, Stilmittel, Sachtexte, Inhaltsangabe und Erörterung, Textverstehen), dazu drei Wiederholungsthemen aus Klasse 5/6. Eigene Lesetexte stehen in einem Kasten über der Frage. Rechtschreibaufgaben prüfen genau: das/dass, s/ss/ß sowie Groß- und Kleinschreibung zählen |
| Einstufung | 12 Aufgaben ohne Stern beim ersten Start, setzt die Startschwierigkeit. Was noch nicht im Unterricht war, kann das Kind beliebig oft überspringen |
| Neu anfangen | Eltern können den Lernverlauf löschen (Themen und Einstellungen bleiben, Sterne wahlweise). Danach startet wieder der Einstufungstest, vorher wird automatisch gesichert |
| Klasse | Eltern wählen die Klasse (5–12), dann sind genau die passenden Themen aktiv, auf Wunsch mit Wiederholung der Vorklasse. Einzelne Themen lassen sich frei dazu- oder abwählen. |
| Noch nicht im Unterricht | Das Kind kann eine Aufgabe über das Menü „⋯“ als „Hatten wir noch nicht“ melden, in Mathe und in allen anderen Fächern. Sie wird ersetzt und zählt nicht, das Unterthema pausiert, bis die Eltern es wieder freigeben. Im Tagestraining bis zu 3-mal pro Serie, im Einstufungstest ohne Grenze. |
| Aufgaben | 150 Aufgabentypen in 26 Themen, je 3 Schwierigkeitsstufen (siehe unten) |
| Prüfung | exakt und deterministisch: Brüche, gemischte Zahlen, Dezimalzahlen mit Komma, Terme (3x² − 2x + 1 = 1 − 2x + 3x²), Stammfunktionen mit beliebiger Konstante, mehrere Lösungen und Vektoren (3; −2), gerundete Ergebnisse. Mit Fehlerdiagnose, keine KI-Bewertung |
| Hilfe | bis 3 Versuche, Hinweis nach dem 1. Fehler, Rechenweg nach dem 2. zum Durchklicken. Schriftliches Malnehmen und Teilen Ziffer für Ziffer im Kästchenraster wie im Heft (mit Merkzahlen, Überträgen, Teilen–Malnehmen–Abziehen–Herunterholen), Brüche und gemischte Zahlen mit jedem Zwischenschritt. Das Ergebnis erscheint erst nach dem letzten Versuch. Nachbearbeitung am selben Tag |
| Rechenkästchen | Schriftliche Aufgaben selbst im Kästchenraster rechnen. „Kästchen prüfen“ zählt nicht als Versuch und markiert nur das erste falsche Kästchen |
| Rechenweg Zeile für Zeile | Freiwillig bei neun Aufgabentypen zu Termen und Gleichungen: jeden Schritt in eine Zeile tippen, bis 12 Zeilen. „Rechenweg prüfen“ zählt nicht als Versuch und markiert nur die erste Zeile, in der etwas nicht mehr stimmt, mit einem Tipp. Ob das Endergebnis stimmt, sagt vor dem ersten Versuch nur „Antwort prüfen“. In der Probe-Klassenarbeit nicht verfügbar. Die Eltern sehen die Zeilen in den Ergebnissen |
| Arbeitsblatt | Eltern wählen Fach, Thema, in Mathe auch Unterthema und Schwierigkeit, und 1 bis 30 Aufgaben; gedruckt wird mit eigener Lösungsseite, auf Wunsch mit Rechenkästchen und Rechenwegen. Zählt nicht für Sterne oder Lernstand und wird nicht gespeichert. Aufgaben zum Ziehen und Setzen sind nicht dabei |
| Aufgabe stimmt nicht | Das Kind meldet eine Aufgabe mit Grund und kurzer Notiz (bis 20 am Tag). Die Eltern sehen sie mit Lösung und Antwort und entscheiden: „Aufgabe stimmt“ oder Fehler, außer in Mathe auch mit Sperre. Ergebnis und Sterne ändern sich dadurch nicht (Ereignis `mathewelt_aufgabe_gemeldet`) |
| Textmarker | Bei Sachaufgaben und längeren Texten Wörter in Gelb, Grün oder Blau markieren (tippen oder wischen), mit Radierer. Bleibt auf dem Gerät gespeichert |
| Anpassung | Stufe steigt bei ≥ 85 %, sinkt bei ≤ 40 %; automatischer Wochenplan nach Übungsbedarf (abschaltbar) |
| Bildhilfen | Zum Hinweis Bruchkreise und -streifen, Punktefeld beim Einmaleins, Zahlenstrahl bei negativen Zahlen |
| Fehlerheft | Was beim ersten Versuch falsch war, kommt nach 1, 3 und 7 Tagen wieder: in Mathe mit neuen Zahlen, in den anderen Fächern mit neu gemischten Antworten. Erst nach drei richtigen Runden ausgebügelt, bei einem Fehler wieder von vorn, nach 3 Fehlversuchen gibt die App auf, ebenso nach 4 Wochen, wenn es noch nie geklappt hat (spätestens nach 8 Wochen). Fast Ausgebügeltes kommt zuerst dran (bis 4 pro Tag und Fach, einstellbar; fällige Einträge kommen auch, wenn ihr Thema heute nicht im Plan steht) |
| Lehrstoff der Woche | Unterthemen nennen (z. B. `Ausmultiplizieren:leicht, Zusammenfassen`): sie werden eingeschaltet und bekommen einen festen Anteil des Mathe-Tagestrainings (Standard 25 %, mindestens 2 Aufgaben, höchstens die Hälfte; einstellbar 0–50 %, ein eigener Tagesplan hat Vorrang). Optional aus einem `input_text`-Helfer in Home Assistant |
| Klassenbuch (EduPage) | Optional: Lehrstoff aus EduPage (Schüler- oder Elternkonto) für das ganze Schuljahr, danach werktags ab 15 Uhr. Zuordnung zu Thema bzw. Mathe-Unterthema, je Thema „wie oft, zuletzt“. Vorschlag mit Knopf oder automatisch freischalten (Ereignis `mathewelt_klassenbuch`). **Fächer automatisch** (ab 0.1.47, Standard, abschaltbar): Ein Fach, das in den letzten vier Wochen im Stundenplan stand und zur Klasse passt, wird nach dem Abruf eingeschaltet, mit den Themen, die schon dran waren, und einem Lernplan am Tag nach der Stunde. Jedes Fach nur einmal: Schaltest du es danach aus, bleibt es aus. **Mathe automatisch** (Standard, abschaltbar): Nach jedem Abruf wird der Mathe-Stoff der letzten 7 Tage ohne Freigabe Lehrstoff der Woche, mit Festigen und Wiederholung wie im Wochenvorschlag (Ereignis `mathewelt_klassenbuch_mathe`); ohne Mathe-Stoff (Ferien) bleibt alles, wie es ist, und Lehrstoff von Hand oder aus dem Textfeld ist dann aus. Ausgeschaltet gilt der **Mathe-Wochenvorschlag** freitags nach dem Abruf: Schwerpunkt (Stoff der letzten Woche, dreifach), Festigen (Unterrichtsstoff des ganzen Schuljahrs, bei dem von den letzten 15 Aufgaben unter 80 % beim ersten Versuch richtig waren, 1,5- bis 2,5-fach, höchstens 6, die unsichersten zuerst; älterer Stoff nur, wenn eingeschaltet; fällt weg, sobald es sitzt) und Wiederholung (vor 2–4 Wochen), neue Unterthemen auf „leicht“; einzeln abwählbar, Stufe wählbar, gilt erst nach „Übernehmen“ (Ereignis `mathewelt_klassenbuch_vorschlag`). **Auch unter der Woche**: Nach „Jetzt abrufen“ oder mit „Mathe-Vorschlag auch unter der Woche“ kommt bei neuem Mathe-Stoff ein Vorschlag für die laufende Woche, neue Themen markiert, gilt nach „Übernehmen“ sofort. **Lernplan nach Stundenplan**: jedes Fach am Schultag nach der Stunde, mit einem Knopf übernehmen. In den anderen Fächern zählt, wie lange ein Thema her ist: gerade dran etwa viermal so oft wie altes oder nie eingetragenes, der Vorsprung halbiert sich alle drei Wochen; Unterrichtsstoff des ganzen Schuljahrs mit vielen Fehlern kommt zusätzlich 1,5- bis 2,5-mal so oft, bis er sitzt (abschaltbar), Anteil je Thema sichtbar Ab 0.1.53: keine Themen über der eingestellten Klasse, Tests (LK, Kurzkontrolle …) und Organisatorisches gelten nicht als Lücke, und „Fehlende Themen kopieren“ gibt alle Einträge ohne passendes Thema als Text aus. |
| Fehlerarten | Erkannte Muster wie Zahlendreher, Vorzeichen, Minus vor der Klammer, Komma verschoben, mit echten Beispielen und einem Tipp für zu Hause |
| Abzeichen | 77 Abzeichen mit eigener Grafik plus „Profi“ je Thema (Sterne, Serien, Lerntage, Wochenende, Fehlerheft, Blitzrunde, Probearbeit, Wochenziele, Allrounder, Gipfelstürmer, Vielseitig, Universalgenie, Volltreffer mit allen 6 Fächern an einem Tag, Alleskönner, Alles erledigt, Sterne aller Fächer, Ein Jahr dabei, Themen-Sammler, Abzeichen-Sammler …). Je eingeschaltetem Fach zehn eigene: erster Stern, 10, 25, 50 und 100 Sterne, eine Serie fehlerfrei, 3 und 6 Themen entdeckt, 3 Profi-Themen, 5 Fehler ausgebügelt. „Profi“ gibt es für 10 richtige hintereinander in einem Thema, in jedem Fach. Fehlerheft und „Fleißig“ zählen alle Fächer; ohne Einfluss auf Sterne |
| Probe-Klassenarbeit | Freiwillig, Thema wählen: 10 Aufgaben (3 leicht, 4 mittel, 3 schwer), 20 Minuten, ein Versuch pro Aufgabe, keine Hilfe und keine Rückmeldung während der Arbeit. Danach Note, Auswertung pro Unterthema und Fehler mit Lösungsweg. Keine Sterne, kein Einfluss auf die Stufen |
| Wochenziele | Automatisch aus dem Lernstand: Mathe-Sterne der Woche, je eingeschaltetem Fach so viele Sterne wie Lerntage im Plan als Bonusziel (freiwillig, zählt nicht für „alle geschafft“; ab 4 Tagen darf einer fehlen), Fehlerheft-Aufgaben aller Fächer richtig wiederholen, Aufgaben aus dem Lehrstoff der Woche, Blitzrunden. Auf der Startseite, im Elternbereich und als Sensor |
| Wochenrückblick für das Kind | Ab Freitag nach der Lernzielkontrolle und am Wochenende auf der Startseite: Lerntage Mo–Fr (Stern, geschafft, ausgefallen, frei), Aufgaben und Sterne der Woche, Ergebnis der Kontrolle, was besser geworden ist (mind. 15 Prozentpunkte zur Vorwoche), was schon richtig gut klappt, was nächste Woche weiter geübt wird, neue Abzeichen. Keine Noten, nur Ermutigung; in Ferienwochen ohne Übung nicht sichtbar ([Bild](docs/bilder/wochenrueckblick-vorschau.png)) |
| Ziehen und Setzen | Aufgaben zum Anfassen: Zahlen auf dem Zahlenstrahl setzen, Punkte im Koordinatensystem setzen, spiegeln und verschieben, Winkel mit einem drehbaren Geodreieck messen und zeichnen. Erkennt typische Fehler (x und y vertauscht, falsche Skala am Geodreieck) und zeigt danach die richtige Lage |
| Gleichungswaage (ab 0.1.55) | Gleichungen wie 5x + 4 = 2x + 10 liegen als Pakete und Kugeln auf einer Waage. Nimmt das Kind nur auf einer Seite etwas weg, kippt sie, bis auf der anderen Seite dasselbe fehlt; am Ende teilt es beide Seiten. Jeder Schritt steht darunter als Gleichung, geprüft wird die eingetragene Lösung ([Bild](docs/bilder/gleichungswaage.png)) |
| Ferien-Fitness | An Ferientagen Mo–Fr eine freiwillige Mini-Runde Mathe (Standard 10 Minuten, einstellbar 5/10/15 oder aus), teils aus dem Fehlerheft. Kein Stern, keine Pflicht, eigene Abzeichen |
| Blitzrunde | freiwilliges Einmaleins auf Zeit, ohne Sterne; mit der Probe-Klassenarbeit im Reiter „Üben“ |
| Wochenstreifen | An Lerntagen in der Begrüßung: Mo–Fr mit Stern, Haken, heute, ausgefallen oder frei, dazu die Mathesterne und wie viele noch bis zur Belohnung fehlen. Freitags nach der Kontrolle und am Wochenende übernimmt der Wochenrückblick ([Bild](docs/bilder/wochenstreifen-wunschtag.png)) |
| Etappen | Das Mathe-Tagestraining ist in Etappen geteilt (Standard 3, einstellbar aus/2/3/4, ab 8 Aufgaben). Nach jeder Etappe „Etappe geschafft!“ mit „Weiter“ oder 2 Minuten Pause; die Pause zählt nicht als Übungszeit ([Bild](docs/bilder/etappe.png)) |
| Wunschtag | Bei einer verdienten Belohnung wünscht sich das Kind einen der nächsten Samstage oder Sonntage. Die Eltern sehen den Wunsch vorausgewählt und genehmigen mit einem Tipp; festlegen und einlösen bleibt bei den Eltern |
| Elternbereich | Vier Reiter. **Heute:** was auf dich wartet, heutige Fächer, diese Woche, Sterne & Belohnungen. **Planen:** Kalender (Tag antippen: lernfrei, Umfang, Themen), Lehrstoff der Woche, Fächer & Lernplan, Mathe-Themen (Gewicht, Anzahl, Schwierigkeit). **Auswertung:** Ergebnisse mit allen Eingaben und Bearbeitungszeit, Fehlerarten, Fehlerheft, Wochenberichte (nur die jeweilige Woche, die laufende Woche immer aktuell; Mathe ausführlich, dazu je Fach Themen, Quote und falsch gelöste Aufgaben), Schulnoten mit Vergleich zum App-Lernstand. **Einstellungen:** auch Sicherung/Wiederherstellung |

## Themen

Mathe erzeugt die Aufgaben jedes Mal neu, mit drei Schwierigkeitsstufen. Die anderen Fächer haben geprüfte
Aufgabenpakete (Gymnasium Thüringen): von Klasse 5 bzw. 7 bis Klasse 12 (Musik und MBI bis 10),
Sozialkunde, Wirtschaft und Recht sowie Informatik für Klasse 9 bis 12 und Mensch – Natur – Technik für Klasse 5/6. Dort sind alle
Themen zuerst aus; die Eltern schalten im Aufgabenkatalog frei, was gerade im Unterricht dran ist.


Seit 0.1.50 reichen die Fächer **bis Klasse 12** (Musik und MBI bis Klasse 10, so wie der Lehrplan). Dazu kamen 263 Themen mit 13.892 Aufgaben, wie immer zuerst ausgeschaltet. Ein Thema „9/10“ erscheint ab Klasse 9, eines für „11/12“ ab Klasse 11; frühere Themen bleiben als Wiederholung. In Klammern die Zahl der Aufgaben.

| Fach | Neue Themen Klasse 9 bis 12 (0.1.50) |
|---|---|
| Deutsch | **9:** Bewerbung, Lebenslauf und Vorstellungsgespräch (51); **9/10:** Literarische Epochen im Überblick (54), Goethe und Schiller (52), Drama: Aufbau und Fachbegriffe (51), Roman, Parabel und Satire (50), Gedanken-, Liebes- und politische Lyrik (50), Erörtern und Argumentieren (50), Rechtschreibung und Zeichensetzung festigen (55); **11/12:** Kommunikationsmodelle (50), Epochen vertieft: Aufklärung bis Romantik (52), Epochen vertieft: Vormärz bis Gegenwart (53), Epik, Drama und Lyrik interpretieren (50), Sachtextanalyse und materialgestütztes Schreiben (51), Rhetorik und Redeanalyse (50), Sprache, Denken und Wirklichkeit (50) |
| Geografie | **9/10:** USA: Naturraum und Naturgefahren (50), Amerika: Bevölkerung, Migration und Städte (49), Amerika: Wirtschaft und Handel (BIP, BNE, Export, Import) (49), Nord- und Zentralasien, Australien: Ressourcen und Konflikte (50), Aralsee-Syndrom und Wassernutzung (50), Böden: Bodenbildung und Bodentypen (50), Wetter und Wetterkarten (49), Landschaft, Geoökosysteme und Naturschutz in Thüringen (49), Demografischer Wandel, Raumplanung und Mobilität (50); **11/12:** Klimawandel: Ursachen, Folgen und Klimaschutz (49), Atmosphärische und ozeanische Zirkulation (Passat, Monsun, El Niño) (49), Landschaftszonen und Geoökosysteme im Vergleich (49), Stadtentwicklung: Megacities, Segregation und Schrumpfung (49), Natürliche Ressourcen: Reichweite, Industrieminerale und Seltene Erden (49), Süßwasser, virtuelles Wasser und Wasserkonflikte (49), Globalisierung, Wertschöpfungsketten und Welthandel (49), Strukturwandel, Energiewirtschaft und EU-Wirtschaft (49) |
| Chemie | **9:** Kohlenstoff und Kohlenstoffoxide (52), Molares Volumen und stöchiometrisches Rechnen (53), Alkane: homologe Reihe, Namen und Reaktionen (54), Alkene, Alkine und Kunststoffe (51); **10:** Alkohole: Ethanol und Alkanole (50), Carbonsäuren: Ethansäure und ihre Verwandten (49), Ammoniak und Säure-Base-Reaktionen nach Brønsted (50), Redoxreaktionen, Oxidationszahlen und Daniell-Element (51), Verlauf chemischer Reaktionen: Reaktionsgeschwindigkeit (49); **11/12:** Orbitale, Bindungen und zwischenmolekulare Kräfte (55), Energetik: Enthalpie, Kalorimetrie und Satz von Hess (50), Kinetik, chemisches Gleichgewicht und Löslichkeit (51), Säure-Base-Gleichgewichte, pH-Wert und Puffer (51), Säure-Base-Titration und Konzentrationsbestimmung (50), Redoxgleichgewichte, galvanische Elemente und Elektrolyse (52), Organische Chemie: Stoffklassen, Nomenklatur und Reaktionstypen (49), Proteine, Kohlenhydrate und Kunststoffe (49) |
| Physik und Astronomie | **9:** Induktion, Generator und Transformator (51), Halbleiter, elektrische Leistung und Energieversorgung (49), Bewegungen beschreiben: gleichförmig, beschleunigt, Kreis und Wurf (49), Kraft als Ursache für Bewegungen (Newton) (49), Gravitation und Kepler (Sonnensystem II) (49); **10:** Atomkern, Radioaktivität und Strahlenschutz (49), Die Sonne, Sternentwicklung und das Universum (49), Erhaltungssätze: Arbeit, Energie und Impuls (50), Mechanische Schwingungen und Wellen (49), Elektromagnetisches Spektrum und Strahlungshaushalt der Erde (49); **11/12:** Elektrisches Feld und Kondensator (54), Magnetfeld, Lorentzkraft und Induktion (54), Harmonische Schwingungen, Wellen und Interferenz (55), Quantenphysik: Photoeffekt, Photonen und Materiewellen (51), Atomhülle, Energieniveaus und Spektren (49), Kernphysik: Bindungsenergie, Zerfallsgesetz und Kernreaktionen (50), Spezielle Relativitätstheorie (48), Thermodynamik: ideales Gas, Hauptsätze und Wärmekraftmaschinen (54) |
| Biologie | **9:** Sprosspflanze: Bau und Stofftransport (52), Fotosynthese (50), Zellatmung, Gärung und Pilze (51), Umweltfaktoren und Wechselbeziehungen (49), Ökosysteme, Stoffkreislauf und Nachhaltigkeit (49); **10:** DNA, Chromosomen, Mitose und Meiose (48), Mendelsche Regeln und Erbgänge (48), Genetischer Code und Proteinbiosynthese (49), Mutationen, Humangenetik und Gentechnik (49), Evolution und Evolution des Menschen (49); **11/12:** Cytologie: Zelle, Biomembran und Stofftransport (50), Enzymatik (51), Fotosynthese: Licht- und Dunkelreaktion (51), Zellatmung, Gärungen und Stoffwechsel (51), Neurobiologie: Neuron, Potenziale und Synapse (52), Ökologie: Populationen, Stoffkreisläufe und Sukzession (58), Molekulargenetik, Genregulation und Gentechnik (64), Immunbiologie (52) |
| Englisch | **9:** Zeitformen: present perfect progressive und past perfect (progressive) (53), Passiv in allen Zeitformen, mit Modalverben und have something done (53), Bedingungssätze Typ III, Mischformen und wish (52), Partizipialkonstruktionen und Präposition + Gerund (52); **9/10:** Infinitivkonstruktionen: to-infinitive, Infinitiv ohne to oder -ing (54), Indirekte Rede: Fragen, Aufforderungen und reporting verbs (53), Adverbialsätze und Konnektoren (linking words) (52), Wortschatz: Bewerbung, Arbeitswelt, Medien und Gesellschaft (52); **11/12:** Textanalyse: Stilmittel (stylistic devices) und ihre Wirkung (53), Literarische Texte: Erzähltechnik, Figuren, Drama und Lyrik (53), Operatoren, Textsorten, Register und Mediation (52), Grammatik vertieft: modal perfect, future perfect, Inversion, cleft sentences (52), USA: American ideals and realities (Geschichte und Politik) (53), Großbritannien: Elizabethan Age, Empire, Commonwealth und Politik (53), The Media: Medienlandschaft, Fake News, KI und Werbung (52), Individuum, Arbeitswelt und globale Herausforderungen (52) |
| Spanisch | **9:** Erzählen in der Vergangenheit: imperfecto, perfecto und pluscuamperfecto (58), Subjuntivo nach Wünschen und Willen (querer que, esperar que, ojalá, para que) (50), Bejahter und verneinter Imperativ (tú, vosotros, usted) mit Pronomen (52), Medien: Internet, soziale Netzwerke, Chancen und Risiken (51), Spanien und Lateinamerika: Geografie, Städte, reconquista und conquista (51); **9/10:** Feste und Traditionen, Zusammenleben und Meinungen begründen (50); **10:** futuro simple, condicional simple und Bedingungssätze mit si (52), Subjuntivo nach Gefühlen, Zweifeln und unpersönlichen Ausdrücken (Umwelt) (51), Passiv: ser + Partizip, pasiva refleja mit se und Geschichte und Gegenwart (50), Arbeitswelt: Berufe, Praktikum, Bewerbung und formelle Briefe (50); **11/12:** Imperfecto de subjuntivo und Bedingungssätze (60), Vergangenheitszeiten im Kontrast: perfecto, indefinido, imperfecto, pluscuamperfecto (50), Objektpronomen, Relativsätze und Satzverknüpfung (48), Geschichte: von den Hochkulturen bis zur Transición (49), Spanien und Deutschland in Europa: Autonomien, Sprachen und Zusammenleben (50), Kunst und Kultur: Malerei, Architektur, Literatur und Musik (50), Globalisierung, Klimawandel und Arbeitswelt (51), Medien im digitalen Zeitalter: Meinungsfreiheit, Datenschutz und Verantwortung (49) |
| Geschichte | **9:** Europa und die Welt in der Zwischenkriegszeit (57), Weimarer Republik: Revolution, Verfassung und Krisenjahre 1918–1923 (50), Weimarer Republik: Goldene Zwanziger, Krise und Untergang 1924–1933 (50), NS-Diktatur: Machtübernahme, Ideologie, Propaganda und Terror (50), Verfolgung, Holocaust und Widerstand (50), NS-Außenpolitik und Zweiter Weltkrieg (50); **10:** Deutschland nach 1945: Besatzungszeit und doppelte Staatsgründung (49), Kalter Krieg: Supermächte zwischen Konfrontation und Entspannung (50), Zwei deutsche Staaten 1949–1989: Demokratie und Diktatur im Vergleich (50), Friedliche Revolution 1989/90 und Deutsche Einheit (48); **11/12:** Aufklärung, Revolution und Reform: Europa auf dem Weg in die Moderne (49), Nation und Nationalismus im „langen 19. Jahrhundert“: von 1815 bis zur Reichsgründung und zum Kaiserreich (49), Imperialismus, Erster Weltkrieg und Neuordnung 1919: Ursachen, Verlauf und Folgen (49), Weimarer Republik: Chancen, Belastungen und Scheitern der ersten deutschen Demokratie (49), Demokratie und Diktatur im 20. Jahrhundert: Sowjetunion, Faschismus in Italien und Totalitarismustheorien (49), Nationalsozialistische Herrschaft, Holocaust, Widerstand und Erinnerungskultur (49), Kalter Krieg und bipolare Weltordnung: von 1945 bis zum Ende des Ost-West-Konflikts (48), Zwei deutsche Staaten, Friedliche Revolution und Transformation nach 1990 (49) |
| Ethik | **9/10:** Zeit, Tradition und Fortschritt (57), Sterben, Tod und Trauer (53), Glück und Tugend: antike Glücksethiken (49), Pflicht und Nutzen: Kant und der Utilitarismus (50), Menschenbilder und Gesellschaftsmodelle (51), Hinduismus und Buddhismus (50), Chinesisches Denken und Gemeinsamkeiten der Religionen (50), Menschenwürde, Menschenrechte und Begründungen der Ethik (50), Suche nach Wahrheit: Vorsokratiker und Sokrates (51), Gerechtigkeit in der einen Welt (50); **11/12:** Was kann ich wissen? Erkenntnistheorie (48), Wahrheit, Argumentation und Wissenschaftskritik (48), Was soll ich tun? Freiheit und Determination (48), Verantwortung, Gerechtigkeit und Demokratie (48), Ökonomie, Wissenschaft und Nachhaltigkeit (48), Was darf ich hoffen? Religionsphilosophie (48), Was ist der Mensch? Philosophische Anthropologie (48), Mensch und Technik der Zukunft: Bioethik, KI und Enhancement (48) |
| Musik | **9/10:** Synkopen und Quintenzirkel (53), Solokonzert und Musik der Romantik (49), Volkslied und Kunstlied (50), Musik und Werbung (51), Musiknutzung im digitalen Raum (48), Pentatonik, Ganztonleiter und Polyrhythmik (51), Impressionismus und Expressionismus: Aufbruch in die Moderne (50), Von der Tonalität zur Atonalität: Zwölftontechnik (50), Musical: Aufbau, Figuren und musikalische Mittel (49), Filmmusik: Funktionen, Techniken und Bild-Ton-Beziehung (49) |
| Medienbildung und Informatik (MBI) | **9:** Komplexe Dokumente und KI-Schreibhilfen (50), Meinungsbildung: Filterblasen, Plattformen und KI (49), Desinformation, Hassrede und Quellenprüfung (49); **10:** Digitale Spielwelten analysieren und gestalten (49), Netzwerke, Internet und Namensauflösung (53), Netzsicherheit, Verschlüsselung und virtuelle Räume (49), Große Datenmengen erfassen, auswerten und visualisieren (54) |
| Französisch | **9:** Zukunft: futur simple und si-Sätze (Typ I) (56); **9/10:** Erzählen in der Vergangenheit: imparfait, passé composé und plus-que-parfait (62), Wünsche, Vorschläge und Hypothesen: conditionnel und si-Sätze (Typ II) (51), Pronomen y und en, Relativpronomen dont und lequel, mise en relief (51), Fragen und Wiedergabe: Inversionsfrage, indirekte Frage und indirekte Rede (49), Medien, soziale Netzwerke und KI: Meinung äußern und argumentieren (50), Geschichte und Gegenwart: Revolution, Résistance, Dekolonisation, Deutschland und Frankreich in Europa (53); **10:** subjonctif présent: il faut que, Wünsche und Gefühle (52); **11/12:** Modes de vie en transformation: Beziehungen, Engagement, Wohnen, Weltbild; subjonctif, gérondif, Passiv (50), Valeurs: Menschenrechte, Laizität, Migration und Integration; subjonctif nach Meinungsausdrücken (50), La France et l'Allemagne au cœur de l'Europe: Versöhnung, Einigung, Persönlichkeiten (57), La France et la francophonie: Regionen, Frankophonie, koloniales Erbe, politisches System (54), L'individu dans la société: Traditionen, Kunst, Musik, Literatur und Sport; si-Sätze Typ III (52), Le monde du travail: Berufsorientierung, Bewerbung, Arbeitsmarkt, Arbeitsbedingungen; conditionnel und si-Sätze (50), Les médias: Rolle der Medien, Desinformation, Datenschutz, KI und soziale Netzwerke (50), Les enjeux de la mondialisation: Klimawandel, Nachhaltigkeit, Umwelt und Globalisierung (49) |
| Latein | **9:** Konjunktiv: Formen und Funktionen (48), nd-Formen: Gerundium und Gerundivum (48), Steigerung und verba anomala (velle, nolle, malle, ferre, fieri, ire) (48); **9/10:** Deponentien und Semideponentien (48), Ablativus absolutus, Partizip und Infinitiv Futur (48); **11/12:** Konjunktiv im Haupt- und Nebensatz (51), Consecutio temporum und Oratio obliqua (51), Partizipialkonstruktionen, Infinitiv Futur und nd-Formen (52), Deponentien, verba anomala, Pronomina und Komparation (52), Stilmittel, Rhetorik und Metrik (50), Autoren, Gattungen und Texterschließung (49), Rom: Gesellschaft, Politik, Religion, Mythologie und Topografie (50), Stoa, Christentum, Fortleben der Antike und Wortschatz (49) |
| Russisch | **9/10:** Verbalaspekt: unvollendet und vollendet (56), Reflexive Verben und Kurzform des Passivpartizips (62), Personen beschreiben und vergleichen: Komparativ und Superlativ (67), Satzgefüge: что, чтобы, если (бы) und который (50), Verben der Bewegung, Wege und Reisen (50), Meinung äußern, argumentieren und diskutieren (62), Medien, soziale Netzwerke und künstliche Intelligenz (62), Natur, Wetter und Umweltschutz (71), Berufe, Praktikum und Zukunftspläne (63), Kunst, Literatur, Musik und Feste (66), Geografie, Städte und bedeutende Persönlichkeiten (66); **11/12:** Partizipien und Partizipialkonstruktionen (53), Adverbialpartizip (деепричастие) und Satzverkürzung (53), Präfigierte Verben der Bewegung (59), Präpositionen und Kasus sicher gebrauchen (63), Werte, Menschenrechte, Migration und Engagement (60), Deutschland und die postsowjetischen Länder: Geschichte und Zusammenarbeit (66), Arbeitswelt, Studium, Wissenschaft und Technik (71), Epochen der Kunst und Literatur: Romantik, Realismus, Impressionismus (75) |
| Italienisch | **9/10:** Zeiten: imperfetto, trapassato prossimo, futuro semplice (58), Wünsche und Bedingungen: condizionale und Konditionalsätze (60), congiuntivo: Meinung, Wunsch, Hoffnung, Zweifel (59), Pronomen: Objektpronomen, ci/ne, kombinierte Pronomen, Relativ- und Indefinitpronomen (64), Passiv, si impersonale, indirekte Rede und Adverbien (62), Wortbildung, Adjektive, Ordnungszahlen, Brüche und Prozente (64), Schule, Ausbildung, Berufe und Arbeitswelt (61), Reisen, Tourismus und Dienstleistungssituationen (59), Natur, Umwelt, Wetter und Leben in Stadt und Land (58), Medien, Werte, Zusammenleben und Traditionen (60), Kunst, Kultur, Persönlichkeiten und Wissenschaft (67); **11/12:** Literarische Zeiten: passato remoto, trapassato remoto und concordanza dei tempi (75), congiuntivo imperfetto und trapassato, Irreales und Wünsche (65), Satzbau und Textverknüpfung: Gerundio, Partizip, Relativsätze, Konnektoren, Passiv (56), Jugend im Wandel: Bildung, Zukunftspläne, Beziehungen und Engagement (63), Werte und Normen: Menschenrechte, Demokratie, Migration und Zusammenleben (63), Italien und Deutschland in Europa: Geschichte, Regionen, Wirtschaft und Wissenschaft (48), Kunst und Kultur: Rinascimento, Literatur, Neorealismo, Musik und Sport (50), Globalisierung, Nachhaltigkeit, Arbeitswelt und Medien im digitalen Zeitalter (67) |
| Sozialkunde | **11/12:** Sozialisation, Identität und soziale Rollen (48), Sozialer Wandel und Transformation moderner Gesellschaften (50), Soziale Ungleichheit und Sozialstruktur (52), Sozialpolitik, Gerechtigkeit und Sozialstaat im Vergleich (49), Herrschaftsformen, Demokratietheorien und politische Grundströmungen (48), Regierungssysteme, Wahlsysteme, Partizipation und Medien (50), Die Europäische Union: Institutionen, Politik und Zukunft (51), Internationale Beziehungen: Konflikte, UNO, NATO und globale Herausforderungen (53) |
| Wirtschaft und Recht | **11/12:** Soziale Marktwirtschaft, Wirtschaftsziele und Zielbeziehungen (51), Strukturwandel, Marktversagen und Nachhaltigkeit (49), Kreislaufmodell, Bruttoinlandsprodukt und Multiplikator (53), Konjunktur, Wirtschaftspolitik und Staatshaushalt (52), Unternehmen, Rechtsformen, Kosten und Gewinnschwelle (55), Marketing, Marktformen und Preisbildung (50), Investition, Finanzierung, Bilanz und Erfolg (59), Vertragslehre und Pflichtverletzungen beim Kauf (64) |
| Informatik | **11/12:** Formale Sprachen, Grammatiken und endliche Automaten (72), Turingmaschine, Berechenbarkeit und Komplexität (59), Rechnerarchitektur und Zahldarstellung (67), Digitaltechnik: Logikgatter, Flipflops und Addierwerke (81), Such- und Sortieralgorithmen, Rekursion (59), Dynamische Datenstrukturen, Graphen und Objektorientierung (64), Schichtenmodell, Routing und moderne Verschlüsselung (66), Wissensbasierte Systeme und maschinelles Lernen (66) |

Seit 0.1.53 gibt es außerdem **elf Themen direkt aus dem Schulalltag** in Klasse 7 (zusammen 546 Aufgaben): Fallanalyse,
Regeln und gemeinsames Entscheiden (Sozialkunde), Bilder beschreiben, Restaurant-Dialoge, Sporttexte und Fehlerkorrektur
(Englisch), Einzeller (Biologie), Notennamen mit Notenbild (Musik), Verzeichnisstrukturen (MBI) und Entscheidungen (Ethik).

Seit 0.1.43 haben viele Themen zusätzlich **Zufallsaufgaben**: Ein Generator baut die Aufgabe bei jedem Stellen mit
neuen Werten, geprüft wird genau wie in Mathe. Im Aufgabenkatalog stehen sie mit einem Beispiel und lassen sich
einzeln sperren. Physik 17, Chemie 10, Geografie 8, Biologie 5, Deutsch 11, Musik 3 (ab 0.1.53).

| Fach | Zufallsaufgaben (0.1.43) |
|---|---|
| Physik | Dichte, Masse und Volumen aus der Dichte, Durchschnittsgeschwindigkeit, Weg, Zeit, km/h ↔ m/s, Gewichtskraft, Auflagedruck, Ohmsches Gesetz, Wirkungsgrad, Arbeit und Leistung, Wärme, Celsius ↔ Kelvin, Reflexionsgesetz, Mittelwert von Messwerten, Lichtlaufzeit |
| Chemie | Molare Masse, Stoffmenge, Masse aus der Stoffmenge, Massenanteil, Protonen/Neutronen/Elektronen, Schalen, Verhältnisformel von Salzen, Ionenladung, pH-Wert, Erhaltung der Masse |
| Geografie | Maßstab (beide Richtungen), Ortszeit über Längengrade, Lage im Gradnetz, Klimadaten auswerten, Temperatur in der Höhe, Bevölkerungsdichte, natürliches Wachstum |
| Biologie | Vergrößerung am Mikroskop, Beine von Insekten und Spinnen, Vermehrung von Bakterien, Energiegehalt von Lebensmitteln, Herz und Blut |
| Deutsch | Präteritum, Perfekt/Plusquamperfekt/Futur I, Leitformen, Konjunktiv I und II, Steigerung, Aktiv → Passiv, Satzglieder, Wortarten, Personalpronomen, Komma bei Nebensätzen |
| Musik | Noten im Violin- und Bassschlüssel lesen, auch mit Hilfslinien und Vorzeichen (0.1.53) |

### Mathematik (150 Aufgabentypen)

| Klasse | Thema | Beispiele |
|---|---|---|
| 5–6 | Teilbarkeit | Teiler, ggT, kgV |
| 5–6 | Flächen und Volumen | Rechteck, Dreieck, Parallelogramm, Quader |
| 5–7 | Multiplikation, Division | Einmaleins, schriftlich, Dezimalzahlen, negative Zahlen, Sachaufgaben |
| 6–7 | Bruchrechnung | Kürzen, Erweitern, Vergleichen, alle Grundrechenarten, gemischte Zahlen, auf dem Zahlenstrahl setzen |
| 7 | Rationale Zahlen | Plus und Minus mit Vorzeichen, Klammern, Punkt vor Strich, vergleichen, ordnen, mal und geteilt, Betrag, Rechenketten, Temperatur, Kontostand, Zahlengerade (auch selbst setzen) |
| 6–7 | Koordinatensystem | Alle vier Quadranten, Punkte spiegeln, Abstände, Mittelpunkt, Verschieben, fehlender Eckpunkt, Flächen; Punkte selbst setzen, spiegeln und verschieben |
| 6–7 | Daten auswerten | Mittelwert, Median, Spannweite, fehlender Wert, relative Häufigkeit |
| 7 | Winkel | Winkel mit dem Geodreieck messen und zeichnen, Winkelarten, Neben- und Scheitelwinkel, Stufen- und Wechselwinkel, Winkelsumme im Dreieck und Viereck |
| 7 | Zuordnungen | Proportional, antiproportional erkennen, Dreisatz (auch zusammengesetzt), Wertetabellen mit Lücken, Graph, Preisvergleich, Rezepte |
| 7–8 | Prozentrechnung | Prozentwert, Grundwert, Prozentsatz, Rabatt, Zinsen |
| 7–8 | Terme | Aufstellen aus Text, Term und Text, Figuren, Wertetabellen, Minusklammer, Zusammenfassen, Ausmultiplizieren, Ausklammern, binomische Formeln (ab 8) |
| 7–9 | Lineare Gleichungen | ax + b = c, x auf beiden Seiten, Klammern, Zahlenrätsel, Gleichungswaage |
| 8–9 | Lineare Funktionen | Steigung, Funktionswert, Nullstelle, Funktionsgleichung aufstellen |
| 8–9 | Kreis und Zylinder | Umfang, Fläche, Volumen, Oberfläche |
| 9–10 | Potenzen und Wurzeln | Potenzgesetze, Zehnerpotenzen, Quadratwurzeln |
| 9 | Satz des Pythagoras | Hypotenuse, Kathete, Leiter und Diagonale |
| 9–10 | Quadratische Gleichungen | x² = c, Satz vom Nullprodukt, p-q-Formel |
| 9–10 | Quadratische Funktionen | Scheitelpunkt, Nullstellen, Funktionswerte |
| 10 | Trigonometrie | Seiten und Winkel mit sin, cos, tan, Sachaufgaben |
| 10 | Exponentielles Wachstum | Zinseszins, Wachstum und Abnahme |
| 11 | Exponentialfunktion und Logarithmus | Logarithmen, Exponentialgleichungen, ln |
| 11–12 | Differentialrechnung | Ableitungen, Steigung, Tangente, Extrem- und Wendestellen |
| 11–12 | Vektoren | Verbindungsvektor, Länge, Skalarprodukt, Orthogonalität, Mittelpunkt |
| 11–12 | Wahrscheinlichkeitsrechnung | Laplace, Baumdiagramm, Binomialkoeffizient, Binomialverteilung |
| 12 | Integralrechnung | Stammfunktionen, bestimmte Integrale, Flächen |

### Deutsch (1.249 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Wortarten (Wiederholung) | 24 |
| 5–6 | Verben: Zeitformen und Leitformen (Wiederholung) | 24 |
| 5–6 | Satzglieder (Wiederholung) | 24 |
| 7–8 | Aktiv und Passiv | 24 |
| 7–8 | Konjunktiv I und II | 24 |
| 7–8 | Pronomen | 24 |
| 7–8 | Attribute und Appositionen | 24 |
| 7–8 | Satzreihe, Satzgefüge und Nebensätze | 24 |
| 7–8 | Zeichensetzung | 24 |
| 7–8 | Rechtschreibung | 24 |
| 7–8 | Wortbedeutung und Wortbildung | 24 |
| 7–8 | Sprachebenen und Sprachwandel | 24 |
| 7–8 | Erzähltexte: Kurzgeschichte, Anekdote, Novelle | 24 |
| 7–8 | Figuren charakterisieren | 48 |
| 7–8 | Gedichte und Balladen | 24 |
| 7–8 | Sprachliche Bilder und Stilmittel | 24 |
| 7–8 | Sachtexte, Zeitung und Medien | 24 |
| 7–8 | Schreiben: Inhaltsangabe, Bericht, Erörterung | 24 |
| 7–8 | Texte lesen und verstehen | 24 |

### Geografie (1.246 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Kontinente und Ozeane (Wiederholung) | 24 |
| 5–6 | Staaten Europas (Wiederholung) | 24 |
| 7–8 | Gradnetz der Erde und Lagebestimmung | 24 |
| 7–8 | Schalenbau der Erde und Plattentektonik | 24 |
| 7–8 | Vulkane, Erdbeben und Tsunamis | 24 |
| 7–8 | Beleuchtungszonen und Klimafaktoren | 24 |
| 7–8 | Klimadiagramme lesen | 24 |
| 7–8 | Klima- und Vegetationszonen | 24 |
| 7–8 | Tourismus und Freizeit | 24 |
| 7–8 | Landwirtschaft und Ernährung | 24 |
| 7–8 | Energierohstoffe | 24 |
| 7–8 | Weltbevölkerung und Migration | 24 |
| 7–8 | Gesteine, Gesteinskreislauf und Erdgeschichte | 24 |
| 7–8 | Eis, Wasser und Wind formen die Erde | 24 |
| 7–8 | Afrika, Lateinamerika und Asien auf der Karte | 24 |
| 7–8 | Nachhaltigkeit, Wald und Klimaschutz | 48 |

### Chemie (1.298 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Stoffe und ihre Eigenschaften (Wiederholung) | 24 |
| 5–6 | Teilchenmodell und Aggregatzustände (Wiederholung) | 24 |
| 5–6 | Stoffgemische trennen (Wiederholung) | 24 |
| 7–8 | Laborgeräte, Brenner und Sicherheit | 24 |
| 7–8 | Chemische Reaktion und Energie | 24 |
| 7–8 | Atombau und Schalenmodell | 24 |
| 7–8 | Periodensystem der Elemente | 24 |
| 7–8 | Stoffmenge und molare Masse | 24 |
| 7–8 | Luft, Sauerstoff und Verbrennung | 24 |
| 7–8 | Wasserstoff | 24 |
| 7–8 | Wasser und Stoffgemische | 24 |
| 7–8 | Metalle, Metalloxide und Ionenbindung | 24 |
| 7–8 | Redoxreaktion, Hochofen und Korrosion | 24 |
| 7–8 | Säuren und saure Lösungen | 24 |
| 7–8 | Basen und basische Lösungen | 24 |
| 7–8 | Neutralisation | 24 |
| 7–8 | Salze | 24 |
| 7–8 | Teilchen, Bindungen und Stoffgruppen | 24 |

### Physik und Astronomie (1.437 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 7–8 | Physik und Astronomie kennenlernen | 24 |
| 7–8 | Masse, Volumen und Dichte | 24 |
| 7–8 | Weg, Zeit und Geschwindigkeit | 24 |
| 7–8 | Kraft, Gewichtskraft und Reibung | 24 |
| 7–8 | Druck und Auftrieb | 24 |
| 7–8 | Licht: Schatten, Reflexion und Brechung | 24 |
| 7–8 | Linsen, Auge und Kamera | 24 |
| 7–8 | Erde, Mond und Raumfahrt | 24 |
| 7–8 | Energie, Arbeit und Wirkungsgrad | 24 |
| 7–8 | Sonnensystem und Weltbilder | 24 |
| 7–8 | Ladung und Stromkreis | 24 |
| 7–8 | Stromstärke, Spannung und Widerstand | 24 |
| 7–8 | Wärmelehre | 24 |
| 7–8 | Temperatur und Thermometer | 48 |
| 7–8 | Ausdehnung bei Erwärmung | 48 |
| 7–8 | Wärmeübertragung und Wärmedämmung | 48 |
| 7–8 | Magnetismus und Elektromotor | 24 |
| 7–8 | Experimente und Versuchsprotokoll | 49 |

### Biologie (1.286 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 7–8 | Kennzeichen des Lebens | 48 |
| 7–8 | Wirbellose Tiere im Überblick | 24 |
| 7–8 | Weichtiere (Schnecken, Muscheln) | 24 |
| 7–8 | Ringelwürmer (Regenwurm) | 24 |
| 7–8 | Insekten | 24 |
| 7–8 | Spinnentiere und Krebstiere | 24 |
| 7–8 | Zellen: Pflanzen- und Tierzelle | 24 |
| 7–8 | Mikroskopieren | 24 |
| 7–8 | Bakterien und Viren | 24 |
| 7–8 | Sinnesorgane und Nervensystem | 24 |
| 7–8 | Ernährung und Verdauung | 24 |
| 7–8 | Pubertät, Sexualität und Verhütung | 24 |
| 7–8 | Einzeller: Pantoffeltierchen, Amöbe, Euglena | 51 |

### Englisch (1.758 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Simple present und present progressive | 50 |
| 5–6 | Adjektive und Steigerung (comparison) | 50 |
| 7–8 | Simple past und past progressive | 54 |
| 7–8 | Present perfect und past perfect | 50 |
| 7–8 | Zukunft: will-future und going to-future | 50 |
| 7–8 | Passiv (passive voice) | 49 |
| 7–8 | Bedingungssätze (if-clauses Typ I und II) | 49 |
| 7–8 | Relativsätze (relative clauses) | 52 |
| 7–8 | Indirekte Rede (reported speech) | 52 |
| 7–8 | Adjektiv oder Adverb (adverbs of manner) | 59 |
| 7–8 | Modalverben und Ersatzformen | 48 |
| 7–8 | Frageanhängsel (question tags) | 50 |
| 7–8 | -ing-Formen: Gerund und present participle | 51 |
| 7–8 | Wortschatz: Schule, Medien, Umwelt, UK und USA | 57 |
| 7–8 | Describing pictures: Bilder beschreiben | 51 |
| 7–8 | At the restaurant: Dialoge führen | 48 |
| 7–8 | Fitness and sports: Texte lesen und Wortschatz | 48 |
| 7–8 | Correcting mistakes: Fehler finden und verbessern | 49 |

### Spanisch (2. Fremdsprache) (1.411 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 6 | Begrüßen, Artikel, Plural und Zahlen bis 100 | 53 |
| 6 | Präsens: regelmäßige Verben, ser, estar und hay | 50 |
| 7–8 | Persönliches: Familie, Aussehen, Kleidung | 48 |
| 7–8 | Schule, Uhrzeit und Zahlen | 49 |
| 7–8 | Freizeit, Hobbys und gustar | 48 |
| 7–8 | Essen, Einkaufen und spanische Küche | 48 |
| 7–8 | Wohnort, Stadt, Weg und Wetter | 48 |
| 7–8 | Tagesablauf und reflexive Verben | 48 |
| 7–8 | Pläne und Pflichten: ir a, tener que, estar + gerundio | 48 |
| 7–8 | Vergangenheit: pretérito indefinido | 49 |

### Geschichte (1.481 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Das Römische Reich (Wiederholung) | 51 |
| 5–6 | Leben im Mittelalter (Wiederholung) | 48 |
| 7–8 | Renaissance, Humanismus, Erfindungen und Entdeckungen | 49 |
| 7–8 | Reformation und Dreißigjähriger Krieg | 50 |
| 7–8 | Absolutismus in Frankreich und Thüringen | 50 |
| 7–8 | Aufklärung und Reformabsolutismus | 49 |
| 7–8 | Französische Revolution | 48 |
| 7–8 | Napoleon und die Preußischen Reformen | 48 |
| 7–8 | Industrialisierung und Soziale Frage | 48 |
| 7–8 | Wiener Kongress, Vormärz und Revolution 1848/49 | 48 |
| 7–8 | Reichsgründung und Deutsches Kaiserreich | 48 |
| 7–8 | Imperialismus und Erster Weltkrieg | 49 |

### Ethik (1.537 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Judentum und Christentum | 49 |
| 5–6 | Mythen und Welterklärung | 49 |
| 7–8 | Erwachsenwerden: Freiheit und Verantwortung | 51 |
| 7–8 | Werte, Normen und Menschenrechte | 48 |
| 7–8 | Gewissen und Dilemma | 50 |
| 7–8 | Liebe, Freundschaft und Partnerschaft | 49 |
| 7–8 | Konflikte und Konfliktlösung | 49 |
| 7–8 | Der Islam | 50 |
| 7–8 | Judentum, Christentum und Islam im Vergleich | 49 |
| 7–8 | Mensch, Natur und Technik | 49 |
| 7–8 | Umweltethik und Verantwortung für die Natur | 49 |
| 7–8 | Wahrnehmung, Urteile und Vorurteile | 49 |
| 7–8 | Entscheidungen treffen: von Gewohnheit bis Gewissensfrage | 51 |

### Musik (1.166 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Notenschrift, Stammtöne und Vorzeichen (Wiederholung) | 54 |
| 5–6 | Instrumentenkunde (Wiederholung) | 50 |
| 7–8 | Notenwerte, Takte und Rhythmus | 53 |
| 7–8 | Tonleitern und Tonarten: Dur und Moll | 55 |
| 7–8 | Intervalle | 54 |
| 7–8 | Dreiklänge, Akkordsymbole, Kadenz und 4-Chord-Song | 59 |
| 7–8 | Motiv, Thema, Form und Blues | 49 |
| 7–8 | Stimme und Gehör | 49 |
| 7–8 | Rock- und Popmusik | 48 |
| 7–8 | Barock: Bach und das Concerto grosso | 48 |
| 7–8 | Wiener Klassik | 48 |
| 7–8 | Musiktheater und Opernhaus | 49 |
| 7–8 | Notennamen lesen und erweitern | 50 |

### Medienbildung und Informatik (MBI) (1.005 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Binärzahlen und Rastergrafiken | 63 |
| 5–6 | Informatiksysteme, Netzwerke und Internet | 49 |
| 7–8 | Daten, Information und Diagramme | 49 |
| 7–8 | Tabellenkalkulation | 49 |
| 7–8 | Digitale Medien: Formate, Codierung, Kompression | 49 |
| 7–8 | Urheberrecht, Recht am eigenen Bild und Barrierefreiheit | 49 |
| 7–8 | Social Media | 49 |
| 7–8 | Datenschutz, Datenspuren und sichere Passwörter | 49 |
| 7–8 | Suchmaschinen, Algorithmen und generative KI | 49 |
| 7–8 | Eingebettete Systeme: Sensoren und Aktoren | 49 |
| 7–8 | Algorithmen und Struktogramme | 49 |
| 7–8 | Datenbanken und Datenmodelle | 49 |
| 7–8 | Verzeichnisstrukturen: Dateien, Ordner und Pfade | 50 |
### Französisch (2. Fremdsprache) (1.457 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 6 | Begrüßen, Artikel, Plural und Zahlen | 61 |
| 6 | Präsens: -er-Verben, être, avoir, aller, faire; ne … pas und Fragen | 48 |
| 7–8 | Persönliches: Familie, Aussehen und Possessivbegleiter | 55 |
| 7–8 | Schule, Uhrzeit und Schule in Frankreich | 51 |
| 7–8 | Freizeit, Hobbys und Verben auf -ir und -re | 56 |
| 7–8 | Essen, Einkaufen und Teilungsartikel | 49 |
| 7–8 | Wohnort, Stadt, Weg und Wetter | 50 |
| 7–8 | Pläne: futur composé (aller + Infinitiv) | 48 |
| 7–8 | Vergangenheit: passé composé mit avoir und être | 48 |
| 7–8 | Objektpronomen und Relativpronomen | 49 |
| 7–8 | Adjektive: Angleichung, Komparativ und Superlativ | 54 |
| 7–8 | Landeskunde: Frankreich und Frankophonie | 52 |

### Latein (1.278 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Substantive: a-, o- und konsonantische Deklination | 62 |
| 5–6 | Verben: Präsens, Imperativ und esse | 58 |
| 7–8 | e- und u-Deklination, Adjektive und Adverbien | 54 |
| 7–8 | Imperfekt und Futur (auch esse, posse, ire) | 54 |
| 7–8 | Perfekt, Plusquamperfekt und Stammformen | 56 |
| 7–8 | Pronomen | 50 |
| 7–8 | Kasusfunktionen und Präpositionen | 49 |
| 7–8 | AcI (Akkusativ mit Infinitiv) | 48 |
| 7–8 | Passiv, Partizipien und Participium coniunctum | 50 |
| 7–8 | Grundwortschatz, Fremd- und Lehnwörter | 55 |
| 7–8 | Rom: Republik, Kaiserzeit und Imperium | 49 |
| 7–8 | Römischer Alltag, Religion und Mythen | 49 |

### Russisch (2. Fremdsprache) (1.711 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 6 | Kyrillische Schrift und Lesen | 65 |
| 6 | Begrüßen, Vorstellen und Höflichkeit | 53 |
| 7–8 | Familie, Genus und Possessivpronomen | 59 |
| 7–8 | Schule, Unterricht und Plural | 53 |
| 7–8 | Verben im Präsens: e- und i-Konjugation | 50 |
| 7–8 | Freizeit, Hobbys und Meinungen | 48 |
| 7–8 | Essen, Trinken und Akkusativ | 54 |
| 7–8 | Stadt, Wohnort und Präpositiv | 56 |
| 7–8 | Zahlen, Alter, Uhrzeit und Wochentage | 49 |
| 7–8 | Vergangenheit und Zukunft | 49 |

### Italienisch (2. Fremdsprache) (1.681 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 6 | Begrüßen, Artikel, Plural und Zahlen bis 100 | 61 |
| 6 | Präsens: Verben auf -are/-ere/-ire, essere, avere, c'è/ci sono, Fragen | 55 |
| 7–8 | Persönliches: Familie, Aussehen, Kleidung | 58 |
| 7–8 | Schule, Uhrzeit und Zahlen | 50 |
| 7–8 | Freizeit, Hobbys, piacere und Modalverben | 49 |
| 7–8 | Essen, Einkaufen und italienische Küche | 50 |
| 7–8 | Wohnort, Stadt, Weg und Wetter | 49 |
| 7–8 | Tagesablauf und reflexive Verben | 49 |
| 7–8 | Vergangenheit: passato prossimo | 50 |
| 7–8 | Landeskunde Italien: Städte, Geografie, Feste, Persönlichkeiten | 51 |

### Sozialkunde (ab Klasse 9, drei Themen ab Klasse 7) (1.100 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 7–8 | Fallanalyse: einen Fall Schritt für Schritt untersuchen | 50 |
| 7–8 | Regeln und ihre Funktionen | 48 |
| 7–8 | Gemeinsam entscheiden: Interessen, Abstimmung, Kompromiss | 50 |
| 9–10 | Grundgesetz und Grundrechte | 54 |
| 9–10 | Demokratie und Verfassungsprinzipien | 51 |
| 9–10 | Wahlen in Deutschland | 50 |
| 9–10 | Bundestag, Bundesrat, Bundesregierung, Bundespräsident, Bundesverfassungsgericht | 50 |
| 9–10 | Gesetzgebung des Bundes | 49 |
| 9–10 | Föderalismus und Thüringer Landtag | 49 |
| 9–10 | Parteien und politische Mitwirkung | 50 |
| 9–10 | Medien und Politik | 49 |
| 9–10 | Jugend und Recht | 50 |
| 9–10 | Die Europäische Union | 49 |
| 9–10 | Sozialstaat und sozialer Wandel | 50 |

### Wirtschaft und Recht (ab Klasse 9) (925 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 9 | Bedürfnisse, Güter, Nachhaltigkeit und Werbung | 51 |
| 9 | Geld, Konto und Haushaltsplan | 49 |
| 9 | Unternehmen, Wirtschaftskreislauf und Arbeitsteilung | 49 |
| 9 | Markt und Preisbildung | 49 |
| 9 | Berufswahl und Arbeitswelt | 49 |
| 9 | Rechtsordnung und Gerichte | 49 |
| 9 | Rechtliche Stellung Minderjähriger und Taschengeld | 49 |
| 9 | Kaufvertrag und Verbraucherschutz | 49 |
| 10 | Wirtschaftsordnungen und soziale Marktwirtschaft | 49 |
| 10 | Konjunktur, EU und Globalisierung | 49 |

### Informatik (ab Klasse 9) (1.030 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 9–10 | Algorithmen und Kontrollstrukturen | 50 |
| 9–10 | Variablen, Datentypen und Fehlersuche | 50 |
| 9–10 | Binär- und Hexadezimalzahlen | 54 |
| 9–10 | Logik und Boolesche Ausdrücke | 49 |
| 9–10 | Information, Codierung und Kompression | 49 |
| 9–10 | Datenbanken und SQL | 49 |
| 9–10 | Netzwerke und Internetprotokolle | 49 |
| 9–10 | Verschlüsselung und Kryptologie | 49 |
| 9–10 | Datenschutz und IT-Sicherheit | 48 |
| 9–10 | Modellierung: Objekte, Klassen und Automaten | 49 |

### Mensch – Natur – Technik (Klasse 5/6) (528 Aufgaben)

| Klasse | Thema | Aufgaben |
|---|---|---|
| 5–6 | Naturwissenschaftlich arbeiten und sicher experimentieren | 48 |
| 5–6 | Körper, Volumen und Masse messen | 48 |
| 5–6 | Stoffe und ihre Eigenschaften | 48 |
| 5–6 | Teilchenmodell und Aggregatzustände | 48 |
| 5–6 | Stoffgemische und Trennverfahren | 48 |
| 5–6 | Chemische Reaktionen und Verbrennung | 48 |
| 5–6 | Kohäsion, Adhäsion, Kapillarität und Bionik | 48 |
| 5–6 | Vielfalt der Lebewesen, Bau und Ernährung der Samenpflanzen | 48 |
| 5–6 | Blüte, Samen, Keimung und Nutzung der Pflanzen | 48 |
| 5–6 | Wirbeltiere und ihre Angepasstheit | 48 |
| 5–6 | Der Mensch: Skelett, Bewegung und Ernährung | 48 |
## Häufige Fragen

**Warum heißen die Sensoren noch `lernwelt` und `mathewelt`?**
Die App hieß bis 0.1.38 „Lernwelt“ und davor „Mathewelt“. Seit 0.1.39 heißt sie Lernorbit, die Namen von Sensoren,
Ereignissen, Datenbank und App-Slug bleiben aber gleich. So laufen Automationen, Karten und gespeicherte Daten ohne
Änderung weiter. Nur die Anzeigenamen (z. B. „Lernorbit heute“) sind neu.

**Ich habe die App noch über `github.com/BabyIsh88/lernwelt` eingetragen. Muss ich etwas ändern?**
Nein. Das Repository heißt seit Dezember 2026 `lernorbit`, GitHub leitet die alte Adresse aber dauerhaft weiter. Updates
kommen weiter an. Bitte die Adresse im App-Store nicht austauschen: Home Assistant würde die App sonst als neue App
behandeln, und sie müsste neu installiert werden.

**Braucht die App Internet oder ein Konto bei einem Anbieter?**
Nein. Sie läuft vollständig in deinem Home Assistant. Zum Installieren lädt Home Assistant den Code einmal von GitHub.
Nur wenn du das Klassenbuch einrichtest, ruft die App werktags die eigene Schule bei EduPage ab, mit dem Konto des
Kindes oder einem Elternkonto. Ohne diese Angaben geht nichts nach draußen.

**Kann das Kind schummeln?**
Die Lösung erscheint erst, wenn eine Aufgabe fertig ist. Vor dem letzten Versuch endet der Rechenweg genau vor dem Schritt, der das Ergebnis verrät.
Rollen prüft der Server, das Kinderkonto kommt nicht in den Elternbereich. Das Kind darf nur kein Administrator sein.

**Wie bringe ich die App auf den Stand des Unterrichts?**
Im Elternbereich unter „Lehrstoff der Woche“ eintragen, was dran war, z. B. `Ausmultiplizieren:leicht, Zusammenfassen`.
Die Unterthemen werden eingeschaltet, bekommen das dreifache Gewicht und auf Wunsch eine feste Stufe. Ein Minus davor
(`-Binomische Formeln`) schaltet ein Unterthema aus. Mit einem `input_text`-Helfer (Einstellungen → Lehrstoff-Textfeld)
geht das auch aus Home Assistant, z. B. per Sprachassistent oder Automation.
Nutzt die Schule EduPage, geht es auch automatisch: Mit den Zugangsdaten in der App-Konfiguration liest Lernorbit
das Klassenbuch des ganzen Schuljahrs und schlägt die passenden Themen vor (Fächer & Lernplan → Klassenbuch).

**Was ist, wenn ein Thema in der Schule noch gar nicht dran war?**
Mit „Hatten wir noch nicht“ wird die Aufgabe ersetzt und zählt nicht. Das geht in jedem Fach. Das Unterthema pausiert, bis die Eltern es unter „Heute“ oder im Aufgabenkatalog wieder freigeben.
Im Tagestraining geht das bis zu dreimal pro Serie, im Einstufungstest ohne Grenze.

**Gilt das für mein Bundesland?**
Zurzeit richtet sich Lernorbit nach den Lehrplänen für das Gymnasium in Thüringen. Vieles passt auch anderswo, aber
Reihenfolge und Klassenstufen können abweichen. Themen schaltest du im Elternbereich passend zum Unterricht ein und aus.
Weitere Bundesländer mit ihren eigenen Lehrplänen sind geplant.

**Was ist, wenn eine Aufgabe einen Fehler hat?**
Das Kind tippt auf „Aufgabe stimmt nicht“, die Aufgabe steht dann bei den Eltern unter „Wartet auf dich“. „Meldung
kopieren“ legt sie als Text in die Zwischenablage, damit du sie als [Issue](https://github.com/BabyIsh88/lernorbit/issues/new/choose) schicken kannst.

**Das Druckfenster öffnet sich nicht. Was tun?**
Die Home-Assistant-App auf Handy und Tablet öffnet es oft nicht. Am Computer im Browser geht es, dort auch „Als PDF speichern“.

**Wiederholen sich die Aufgaben nicht ständig?**
In Mathe werden die Zahlen jedes Mal neu erzeugt, in den anderen Fächern bei den Zufallsaufgaben auch. In den anderen Fächern hat jedes Thema mindestens 24 Aufgaben (neue Themen 48), und
die App nimmt zuerst die, die das Kind noch nie oder am längsten nicht gesehen hat. Bei zwei freigegebenen Themen und
drei Serien pro Woche wiederholt sich drei Wochen lang nichts. Je mehr Themen frei sind, desto länger.

**Unser Kind wechselt die Klasse oder hatte lange Pause. Wie fangen wir neu an?**
Elternbereich → Einstellungen → Klasse wählen, oder „Neu anfangen“. Danach kommt ein neuer Einstufungstest.

**Was zeigt der Vergleich mit den Schulnoten?**
Die App legt den Anteil „beim ersten Versuch richtig“ der 14 Tage vor der Arbeit neben die Note. Das ist ein grober Anhaltspunkt, keine Notenvorhersage.

**Kann ich eigene Aufgaben hinzufügen?**
Themen und Unterthemen legst du im Elternbereich an. Neue Aufgabentypen brauchen etwas Python, siehe [docs/erweitern.md](docs/erweitern.md).
Ideen für Aufgabentypen gern als [Issue](https://github.com/BabyIsh88/lernorbit/issues/new/choose).

**Darf ich Lernorbit weitergeben oder verändern?**
Ja, Lernorbit steht unter der GNU General Public License 3.0 (GPL-3.0). Du darfst es nutzen, verändern und
weitergeben. Gibst du eine veränderte Fassung weiter, muss sie ebenfalls unter der GPL-3.0 stehen und ihr Quellcode
mitgeliefert werden. Für fremde Bestandteile gelten deren Lizenzen, z. B. ODbL für die Ländernamen der Karten.
Alles steht in [NACHWEISE.md](NACHWEISE.md).

**Funktioniert das auch für mehrere Kinder?**
Noch nicht. Eine App-Installation ist für ein Kind gedacht.

## Geplant

Ideen für die nächsten Versionen, ohne feste Reihenfolge. Wünsche und Stimmen dazu gern als Issue.

- **Regelschule** (Hauptschul- und Realschulabschluss) mit eigenen Lehrplänen
- **Klasse 5/6 in allen Fächern**: eigene Themen für Klasse 5/6 (bis Klasse 12 gibt es sie seit 0.1.50)
- **Weitere Bundesländer**: Themen und Aufgaben nach den Lehrplänen weiterer Länder, auswählbar in den Einstellungen. Zurzeit gilt alles für das Gymnasium in Thüringen
- **Lernsträhne** auf der Startseite: „7 Lerntage am Stück“, Wochenenden und Ferien unterbrechen sie nicht
- **Zeichenblock** unter der Aufgabe zum Rechnen mit Finger oder Stift, ohne Papier
- **Vorlesen** von Textaufgaben mit der Stimme des Geräts
- **Klassenarbeit-Training**: Datum eintragen, die Woche davor übt genau diese Themen (die Probearbeit gibt es schon)
- **Druckansicht der Lernzielkontrolle** (Arbeitsblätter gibt es seit 0.1.54)
- **Abend-Hinweis an die Eltern**, wenn um 19 Uhr noch nicht angefangen wurde
- **Mehrere Kinder** in einer Installation

## Installation in Home Assistant

Voraussetzung: Home Assistant OS oder Supervised (dort gibt es den Bereich **Apps**), Prozessor amd64 oder aarch64.

1. **Einstellungen → Apps → App-Store** öffnen.
2. Oben rechts **⋮ → Repositories**, die Adresse dieses Repositorys einfügen
   (`https://github.com/BabyIsh88/lernorbit`) und **Hinzufügen**.
3. Liste neu laden (⋮ → Nach Updates suchen). **Lernorbit** erscheint unten in einem eigenen Abschnitt.
4. **Installieren**. Home Assistant baut die App dabei selbst; auf kleinen Geräten dauert das einige Minuten.
5. **In Seitenleiste anzeigen** einschalten und **Starten**.
6. Einrichtung wie unten beschrieben.

### Einrichtung (einmalig)

Frisch installiert ist niemand eingetragen, deshalb hat zunächst niemand Zugriff. Die App zeigt dann eine Einrichtungshilfe mit dem Benutzernamen des eigenen Kontos.

1. Das Kind braucht ein eigenes Home-Assistant-Konto, das **kein Administrator** ist (Einstellungen → Personen → Benutzer).
2. Einstellungen → Apps → Lernorbit → **Konfiguration**:
   - `parent_users`: ein oder mehrere Eltern als Benutzer-ID (32 Zeichen, Einstellungen → Personen → Benutzer, oder auf der Startseite der App ablesen). Namen werden aus Sicherheitsgründen nicht akzeptiert
   - `child_user`: das Konto des Kindes, ebenfalls als Benutzer-ID
3. Speichern, App **neu starten**, Lernorbit neu öffnen.
4. Im Elternbereich unter **Einstellungen → Klasse** die Klasse des Kindes wählen.
5. Optional: Namen für die Anrede, Anrede der Eltern (z. B. „Mama oder Papa“), Name der Belohnung, eine Vorsilbe für die Namen in Home Assistant, Ferien- und Feiertagssensoren, ein Textfeld für den Lehrstoff der Woche.

Optionale Beispiele für Benachrichtigungen und eine Dashboard-Kachel liegen in [`examples/`](examples/).

## Sicherheit

- Die Rolle (Eltern oder Kind) prüft der Server bei jeder Anfrage. Das Ausblenden von Knöpfen ist nicht der Schutz.
- Benutzerangaben werden nur vom Ingress-Proxy des Supervisors angenommen. Kein offener Port, keine PIN, kein gespeichertes Token.
- Für Home Assistant nutzt die App nur das vom Supervisor gesetzte `SUPERVISOR_TOKEN`.
- Das Konto des Kindes darf kein Administrator sein, sonst könnte es die App-Konfiguration ändern.
- Eingaben werden begrenzt: Anfragen über 64 KB lehnt die App ab, Antworten über 400 Zeichen oder unlesbare Eingaben (Riesenzahlen, tausend Klammern) bekommen eine freundliche Meldung, zählen nicht als Versuch und landen nicht in der Datenbank. Kopien für „Sicherung herunterladen“ und „Wiederherstellen“ werden danach gelöscht.
- `tests/test_sicherheit.py` prüft das bei jedem Lauf für alle Schnittstellen: Elternbereich für Kind, fremde Konten und Aufrufe ohne Home Assistant gesperrt, gefälschte Kopfzeilen wirkungslos, Lösungen bis zur Antwort verborgen, Unsinn-Eingaben ohne Absturz.
- EduPage-Zugangsdaten stehen nur in der App-Konfiguration von Home Assistant (Passwortfeld). Lernorbit legt sie nicht in seiner Datenbank oder in seinen Sicherungen ab und schreibt sie nicht ins Protokoll.

## Daten und Sicherung

`/data/mathewelt.sqlite` in der App, jede Nacht eine Kopie in `/data/backups/` (30 Tage). Die App ist Teil jeder HA-Sicherung.
Im Elternbereich gibt es zusätzlich „Sicherung herunterladen“ und „Wiederherstellen“. Mehr in [docs/wartung.md](docs/wartung.md).
Der Dateiname bleibt `mathewelt.sqlite`; beim ersten Start von Lernorbit wird eine Mathewelt-Datenbank automatisch auf die Fächer umgestellt (vorher Sicherung `vor-lernwelt-<Zeit>.sqlite`).

## Sensoren und Ereignisse

Optional mit Vorsilbe (Einstellungen → Namen in Home Assistant): aus „mia“ wird `sensor.mia_lernwelt_heute`, `sensor.mia_mathewelt_heute` und `mia_mathewelt_…`.

- `sensor.mathewelt_heute`: lernfrei, offen, einstufung, in_arbeit, geschafft, nicht_geschafft
- `sensor.mathewelt_sterne`: Mathesterne; Attribute fortschritt, ziel, genehmigt
- `sensor.lernwelt_<fach>` (mathe, deutsch, geografie, chemie, physik, biologie): Sternenstand des Fachs; Attribute heute, heute_text, aufgaben_heute, pflicht, eingeschaltet, fortschritt, ziel, offene_belohnungen
- `sensor.lernwelt_heute`: Zahl der heute geschafften Fächer; Attribute geplant, offen, pflicht_offen, alles_geschafft, lernfrei, faecher, sterne, text
- `sensor.mathewelt_woche`: erreichte Wochenziele (ohne Bonusziele); Attribute ziele (Liste mit ✓/○, Bonusziele mit „Bonus:“), ziele_gesamt, alle_geschafft, bonus_ziele, bonus_geschafft, abzeichen, neuestes_abzeichen, fehlerheft_offen, fehlerheft_faellig, lehrstoff, probearbeit (letzte Note), probearbeit_tag
- Ereignisse: `mathewelt_serie_abgeschlossen`, `mathewelt_fach_serie_abgeschlossen` (fach, fach_name, richtig, gesamt, stern), `mathewelt_belohnung_verdient` (mit fach), `mathewelt_belohnung_wunsch` (id, day, fach, fach_name; das Kind hat sich einen Tag gewünscht), `mathewelt_belohnung_genehmigt`, `mathewelt_wochenbericht` (mit faecher und gesamt), `mathewelt_alles_geschafft` (einmal am Tag, wenn alle geplanten Fächer erledigt sind), `mathewelt_nicht_im_unterricht` (mit fach, fach_name, unterthema, aufgabe), `mathewelt_aufgabe_gemeldet` (fach, fach_name, thema, aufgabe, grund, notiz), `mathewelt_abzeichen`, `mathewelt_klassenbuch` (freigeschaltet), `mathewelt_klassenbuch_mathe` (schwerpunkt, festigen, wiederholung; Mathe-Lehrstoff automatisch aus dem Klassenbuch gesetzt), `mathewelt_klassenbuch_vorschlag` (woche, schwerpunkt, wiederholung; unter der Woche zusätzlich unter_der_woche und neu), `mathewelt_kontrolle_offen` (day, done, total, angefangen, bis; Freitag bis Sonntag ab 19 Uhr, solange die Lernzielkontrolle offen ist)

Vorlagen für Benachrichtigungen (Erinnerung an offene Pflichtaufgaben, Fach geschafft, alles geschafft, Wochenbericht) stehen in [examples/automationen.yaml](examples/automationen.yaml), eine Kachel mit allen Fächern in [examples/dashboard_kachel.yaml](examples/dashboard_kachel.yaml).

## Ordner

```
repository.yaml              macht dieses Repo zu einem HA-App-Repository
mathewelt/                   die App: config.yaml, Dockerfile, run.sh, DOCS.md
mathewelt/backend/mathewelt/ Server (FastAPI), Rechenkern (mathcore/), Klassenbuch (klassenbuch.py)
mathewelt/backend/mathewelt/packs/  geprüfte Aufgaben der anderen Fächer (JSON)
mathewelt/frontend/          Oberfläche (ohne Build-Schritt, ES-Module), Bilder und Karten in bilder/
tests/                       pytest
examples/                    Beispiel-Automationen und Dashboard-Kachel
tools/gen_*.py, gen_karten.mjs  erzeugen Aufgabenpakete, Bilder und Karten
tools/demo_data.py           Beispielwoche für die lokale Vorschau
docs/                        Wartung, neue Aufgabentypen, Logo, Bilder für diese Seite
.github/                     Tests (GitHub Actions) und Vorlagen für Issues
```

## Entwickeln und lokal ausprobieren

```sh
python -m venv .venv && .venv/bin/pip install -r mathewelt/requirements.txt pytest httpx
.venv/bin/python -m pytest -q tests
.venv/bin/python tools/demo_data.py demo-data          # optional: Beispielwoche
cd mathewelt/backend && MATHEWELT_DEV=1 MATHEWELT_DATA=../../demo-data \
  ../../.venv/bin/python -m uvicorn mathewelt.app:app --port 8099
```

Dann http://localhost:8099 öffnen. Oben kann zwischen Kind- und Elternansicht gewechselt werden.
Der Vorschaumodus ist in der HA-App abgeschaltet (`run.sh` entfernt die Variablen).

Neue Version veröffentlichen: Änderungen hochladen und `version` in `mathewelt/config.yaml` erhöhen. Home Assistant bietet dann ein Update an.
Neue Aufgabentypen: [docs/erweitern.md](docs/erweitern.md).

## Mitmachen

Fehler, Ideen und neue Aufgabentypen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).
Sicherheitslücken bitte vertraulich melden, siehe [SECURITY.md](SECURITY.md).

## Lizenz und Nachweise

Copyright © 2026 BabyIsh88

Der Code und die eigenen Inhalte (Aufgaben, Lesetexte, Bilder, Logo) stehen seit Version 0.1.17 unter der
[GNU General Public License, Version 3](LICENSE) (GPL-3.0). Lernorbit darf genutzt, verändert und weitergegeben
werden; veränderte Fassungen müssen wieder unter der GPL-3.0 und mit Quellcode weitergegeben werden. Es gibt keine
Gewährleistung. Ältere Versionen bis 0.1.16 wurden unter der MIT-Lizenz veröffentlicht.

Fremde Bestandteile behalten ihre Lizenz. Die wichtigsten:

- **edupage-api** für das optionale Klassenbuch: GPL-3.0-or-later, passt zur Lizenz von Lernorbit. Nicht im
  Repository, Home Assistant lädt die Bibliothek beim Bauen der App.
- **Karten:** [Natural Earth](https://www.naturalearthdata.com/) (gemeinfrei) über world-atlas (ISC); Ländernamen aus
  [world-countries](https://github.com/mledoze/countries) (ODbL 1.0)
- **Server:** FastAPI (MIT), Starlette und Uvicorn (BSD-3-Clause), python-multipart und tzdata (Apache-2.0)
- **Themenauswahl** nach den Thüringer Lehrplänen für das Gymnasium. Lehrplantexte sind nicht enthalten.

Die vollständige Liste mit Links steht in **[NACHWEISE.md](NACHWEISE.md)**.
