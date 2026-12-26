# Änderungen

## 0.1.55
- **Gleichungswaage:** neuer Mathe-Aufgabentyp „Waage-Modell“ (`gl.waage`, Thema Lineare Gleichungen, startet
  ausgeschaltet). Pakete (x) und Kugeln (1) liegen auf einer Waage. Das Kind tippt an, was es wegnimmt; fehlt auf der
  anderen Seite dasselbe noch, kippt die Waage. Am Ende teilt es beide Seiten durch 2 bis 5. Jeder Schritt steht als
  Gleichung darunter und bei den Eltern in den Ergebnissen. Leicht: x auf einer Seite, mittel und schwer: x auf beiden.
- Neue Fehlerarten: „am Ende nicht geteilt“ und „Zahl beim x nicht zuerst weggenommen“.
- „Schritt zurück“ und „Von vorn“; der Stand der Waage bleibt nach dem Neuladen auf dem Gerät erhalten.

## 0.1.54
- **Rechenweg Zeile für Zeile:** Bei Termen und Gleichungen (neun Aufgabentypen) kann das Kind jeden Schritt eintippen.
  „Rechenweg prüfen“ zeigt die erste Zeile, in der etwas nicht mehr stimmt, mit einem Tipp, und zählt nicht als Versuch.
  Ob das Endergebnis stimmt, sagt vor dem ersten Versuch nur „Antwort prüfen“. Die Eltern sehen den Rechenweg in den
  Ergebnissen.
- **Arbeitsblatt drucken** (Planen → Arbeitsblatt): Fach, Thema, bei Mathe auch Unterthema und Schwierigkeit wählen,
  1 bis 30 Aufgaben, dazu eine eigene Lösungsseite. Zählt nicht für Sterne und Lernstand.
- **„Aufgabe stimmt nicht“:** Das Kind meldet eine Aufgabe, die Eltern sehen sie unter „Wartet auf dich“ mit Lösung und
  Antwort und entscheiden. In allen Fächern außer Mathe lässt sich die Aufgabe dabei sperren. Neues Ereignis
  `mathewelt_aufgabe_gemeldet`. An Ergebnis und Sternen ändert eine Meldung nichts.

## 0.1.53
- **Elf neue Themen für Klasse 7/8** mit 546 Aufgaben, abgeleitet aus Klassenbuch-Einträgen ohne passendes Thema:
  - Sozialkunde: Fallanalyse, Regeln und ihre Funktionen, Gemeinsam entscheiden
  - Englisch: Describing pictures (mit gezeichneten Szenen), At the restaurant, Fitness and sports, Correcting mistakes
  - Biologie: Einzeller · Musik: Notennamen mit Notenbild und wechselnden Noten · Medienbildung: Verzeichnisstrukturen ·
    Ethik: Entscheidungen treffen
- **Klassenbuch ordnet besser zu:** keine Themen über der eingestellten Klasse mehr, neue Stichwörter (z. B. Los números,
  Notenlehre, Filtrieren), Akzente und kleine Tippfehler stören nicht. „Repaso“ und „Revision“ zählen für die Grundlagenthemen.
- Tests (LK, LZK, Kurzkontrolle, Kurztest) und Organisatorisches stehen nicht mehr als „kein passendes Thema“ da.
- Neuer Knopf **„Fehlende Themen kopieren“** in der Klassenbuch-Karte.
- Ein Fach, das die Schule früher unterrichtet als der Lehrplan (z. B. Sozialkunde in Klasse 7), erscheint, wenn es im
  EduPage-Stundenplan steht und es Themen für die Klasse gibt.

## 0.1.52
- **Ruhigere Kinderseite:** Nur eingeschaltete Fächer sind zu sehen (Start und Meine Sterne). Die Mathe-Zwischenseite
  entfällt, „Los geht's“ führt direkt in die Aufgaben. Blitzrunde und Probe-Klassenarbeit stehen im neuen Reiter „Üben“,
  freigegebene Zusatzübungen auch auf der Startseite.
- **Abzeichen kurz:** die drei nächsten mit Fortschritt, darunter die verdienten; alle übrigen zum Aufklappen.
- **Elternbereich mit vier Reitern:** Heute, Planen, Auswertung, Einstellungen, darunter die zugehörigen Seiten. Alte
  Adressen (z. B. in Benachrichtigungen) funktionieren weiter. Fehlerheft und Themenquoten stehen jetzt unter Auswertung,
  der Lehrstoff der Woche unter Planen, die Abzeichen bei Sterne & Belohnungen.
- **Kalender zum Planen** (ersetzt den Mathe-Wochenplan): Tag antippen und dort lernfrei (auch mehrere Tage am Stück),
  Umfang (neu: Aufgabenzahl nur für diesen Tag) und Themen festlegen, auf Wunsch für die restliche Woche.
- **Fächer & Lernplan:** eine Zeile je Fach mit Schalter, Einzelheiten beim Antippen. Ausgeschaltete Fächer sind
  eingeklappt und stehen nicht mehr in der Lernplan-Tabelle; ihre Pläne bleiben gespeichert.

## 0.1.51
- **Einstimmen auf die Schule:** Die letzten zwei Ferientage sind wieder normale Lerntage mit Stern. Gezählt wird Montag
  bis Freitag ohne Feiertage, Heiligabend und Silvester; Wochenenden bleiben frei. Einstellbar von „aus“ bis 5 Tage unter Einstellungen →
  Lernfreie Tage. Nur in Ferien ab 5 Werktagen und wenn der Ferien-Sensor das Ferienende kennt.
- Ein selbst eingetragener lernfreier Tag wird vom Ferien-Sensor nicht mehr überschrieben.

## 0.1.50
- **Alle Fächer bis Klasse 12** (Gymnasium Thüringen, nach den Lehrplänen): 263 neue Themen mit rund 13.900 Aufgaben,
  mindestens 48 je Thema, alle Texte selbst geschrieben, starten ausgeschaltet.
  - Deutsch und Englisch: Klasse 9/10 und 11/12.
  - Geschichte, Ethik, Geografie, Biologie, Chemie, Physik, Spanisch, Französisch, Latein, Russisch, Italienisch:
    Klasse 9/10 und 11/12 (Qualifikationsphase).
  - Sozialkunde, Wirtschaft und Recht, Informatik: zusätzlich Klasse 11/12.
  - Musik und Medienbildung und Informatik: Klasse 9/10 (der Lehrplan endet mit Klasse 10).
  - Damit über 24.000 Aufgaben außerhalb von Mathe.
- Klassenbuch: neue Stichwörter für alle neuen Themen. Passen zwei Themen gleich gut, gewinnt das Thema der früheren
  Klassenstufe (Grundlagen zuerst).
- Antwortprüfung: Zahlen mit Leerzeichen als Tausendertrenner („3 200 €“) werden als richtig erkannt.

## 0.1.49
- **Schulferien ohne Einrichtung:** Ist in den Einstellungen kein Ferien-Sensor eingetragen, sucht Lernorbit einmal am
  Tag selbst einen Schulferien-Sensor in Home Assistant (binary_sensor mit „schulferien“ oder „school_holiday“ im
  Namen, nicht der für morgen) und macht Ferientage lernfrei. Ein eingetragener Sensor hat immer Vorrang. Die
  Einstellungen zeigen, welcher Sensor gefunden wurde.

## 0.1.48
- Elternbereich, Karte „Heute je Fach“: Es stehen nur noch die Fächer da, die heute drankommen. Ausgeschaltete Fächer
  und Fächer ohne Aufgaben an diesem Tag sind ausgeblendet.

## 0.1.47
- **Fächer aus dem Stundenplan einschalten:** Nach dem EduPage-Abruf schaltet Lernorbit jedes Fach ein, das in den
  letzten vier Wochen im Stundenplan stand und zur eingestellten Klasse passt. Dabei werden die Themen freigegeben, die
  laut Klassenbuch schon dran waren, und das Fach bekommt einen Lernplan am Tag nach der Stunde. Jedes Fach wird nur
  einmal eingeschaltet; schalten die Eltern es aus, bleibt es aus. Passt noch kein Thema zum Unterrichtsstoff, wartet
  das Fach bis zum nächsten Abruf. Schalter „Fächer aus dem Stundenplan automatisch einschalten“ in der
  Klassenbuch-Karte (Standard an).

## 0.1.46
- **Acht weitere Fächer** (Gymnasium Thüringen), mindestens 48 Aufgaben je Thema, alle Texte selbst geschrieben,
  starten ausgeschaltet:
  - Französisch (621), Latein (634), Russisch (536), Italienisch (522): 2. Fremdsprache, Themen Klasse 7/8 mit
    Wiederholung aus Klasse 6; Antworten in der Fremdsprache werden genau geprüft (Russisch in kyrillischer Schrift,
    е statt ё erlaubt).
  - Sozialkunde (551), Wirtschaft und Recht (492), Informatik (496): ab Klasse 9, Themen 9/10, politisch neutral.
  - Mensch – Natur – Technik (528): Klasse 5/6.
- Damit sind es 20 Fächer und über 10.000 Aufgaben außerhalb von Mathe. Angezeigt werden nur die Fächer der Klasse.
- Klassenbuch: Bei mehreren passenden Fachnamen gewinnt der längste („Medienbildung und Informatik“ → MBI,
  „Informatik“ → Informatik).

## 0.1.45
- Sicherheit: Vier Muster der Mathe-Antwortprüfung (Einheit am Ende, Punktschreibweise, Trennzeichen bei mehreren
  Zahlen, „f(x) =“ vorne) arbeiten jetzt ohne verschachtelte Leerzeichen-Suche. Sehr lange Eingaben aus vielen
  Leerzeichen konnten die Prüfung vorher verlangsamen (CodeQL-Hinweise). Das Verhalten bei normalen Antworten bleibt gleich.

## 0.1.44
- **Sechs neue Fächer** nach den Lehrplänen für das Gymnasium in Thüringen, Aufgaben für Klasse 7/8 mit ein paar
  Wiederholungsthemen: Englisch (721 Aufgaben), Spanisch als zweite Fremdsprache (489), Geschichte (586), Ethik (591),
  Musik (616) und Medienbildung und Informatik (602), mindestens 48 je Thema. Alle Texte selbst geschrieben.
  Die Fächer starten ausgeschaltet.
- **Fächer nach Klassenstufe**: Ist eine Klasse eingestellt, erscheinen nur die Fächer, die es dort gibt (Chemie,
  Physik, Biologie ab 7, Spanisch ab 6, Musik und MBI bis 10). Ein schon eingeschaltetes Fach bleibt sichtbar,
  Sterne bleiben erhalten. Katalogthemen höherer Klassen kommen nicht dran und sind im Katalog markiert.
- **Klassenbuch**: Die neuen Fächer werden in EduPage erkannt (Fachnamen) und ihr Stoff den Themen zugeordnet; die
  Stichwörter stehen in `packs/klassenbuch/<fach>.json`. Englisch wird damit nicht mehr übergangen.
- Doku: „Gymnasium Thüringen, Klasse 5–12; Regelschule folgt“.

## 0.1.43
- **Zufallsaufgaben in Physik, Chemie, Geografie, Biologie und Deutsch**: 51 Aufgabenarten, die wie in Mathe bei
  jedem Stellen neue Zahlen bzw. Wörter bekommen, ausgewählt nach den Thüringer Lehrplänen Klasse 7/8: Physik 17
  (Dichte, Geschwindigkeit, Gewichtskraft, Auflagedruck, Ohmsches Gesetz, Wirkungsgrad, Arbeit und Leistung, Wärme,
  Kelvin, Reflexion, Mittelwert, Lichtlaufzeit …), Chemie 10 (molare Masse, Stoffmenge, Massenanteil, Atombau,
  Verhältnisformeln, Ionenladung, pH, Massenerhaltung), Geografie 8 (Maßstab, Ortszeit, Gradnetz, Klimadaten,
  Höhentemperatur, Bevölkerungsdichte und -wachstum), Biologie 5 (Mikroskop, Insekten und Spinnen, Bakterien,
  Energiegehalt, Herz), Deutsch 11 (Präteritum, Zeitformen, Leitformen, Konjunktiv I/II, Steigerung, Passiv,
  Satzglieder, Wortarten, Pronomen, Komma). Sie gehören zu bestehenden Themen und kommen nur, wenn das Thema
  freigegeben ist. Geprüft wird wie bei allen Aufgaben fest nach Regeln: Zahlen genau, die Einheit darf fehlen.
- Aufgabenkatalog: Zufallsaufgaben mit Abzeichen und einem Beispiel, einzeln sperrbar.
- Fehlerheft: Eine Zufallsaufgabe kommt mit neuen Werten wieder.
- Minuszeichen „−“ wird bei Zahlenantworten wie „-“ gelesen.
- Doku: Lernorbit richtet sich zurzeit nach den Lehrplänen für das Gymnasium in Thüringen; weitere Bundesländer
  sind geplant.
- Datenbank: neue Spalte `lw_tasks.gen` (wird beim Start automatisch angelegt).

## 0.1.42
- Das GitHub-Repository heißt jetzt `BabyIsh88/lernorbit` (vorher `lernwelt`). Alle Links in App, Doku und Store-Angaben
  zeigen auf die neue Adresse. Wer die App über die alte Adresse eingetragen hat, muss nichts ändern: GitHub leitet
  weiter, Updates kommen wie gewohnt.

## 0.1.41
- Vorbereitung für die Veröffentlichung: In drei Physik-Aufgaben und in den Tests heißt das Beispielkind jetzt „Mia“
  (wie in der Doku und auf den Bildschirmfotos). Sonst keine Änderungen.

## 0.1.40
- **Modernes Design passend zum neuen Logo**, für Kind und Eltern, hell und dunkel:
  - Farben aus dem Logo: Violett-Pink-Verlauf für Hauptknöpfe, Fortschrittsbalken, Schalter und aktive Reiter;
    Gold für Sterne. Hintergrund mit sanftem violett-pinkem Schimmer, Karten mit feinem Rand und weicheren Schatten.
  - Kinderseite erwachsener, für Teenager: dunkle Begrüßungskarte mit violett-pinkem Leuchten, feiner Umlaufbahn
    und kleinem Funkelstern; schlichte Linien-Symbole statt Emojis (Menüleiste, Fächer, Mathe-Karte, Hilfe); flache
    Zifferntasten; kleinere Rundungen und ruhigere Schrift; schwebende Menüleiste unten.
  - Elternbereich: Reiter als Pillenleiste, Kacheln mit farbiger Statuslinie (grün erledigt, violett offen,
    orange Achtung), Abschnittsüberschriften mit Verlaufsstrich.
- **Schrift Inter** wird jetzt mit der App ausgeliefert (lokal, kein Internet nötig, SIL Open Font License, siehe
  NACHWEISE.md). Vorher hing das Aussehen von der Systemschrift des Tablets ab.
- Das App-Protokoll meldet beim Start jetzt „Lernorbit gestartet“ statt „Mathewelt gestartet“.
- Keine Änderungen an Daten, Aufgaben, Sensoren oder Ereignissen.

## 0.1.39
- **Neuer Name: Lernorbit** (bisher „Lernwelt“). Der Name „Lernwelt“ ist in Deutschland schon mehrfach vergeben
  (Lernsoftware, Landesportale, Nachhilfe). Alle Texte in der App, im Elternbereich, in Meldungen und in der Doku
  heißen jetzt „Lernorbit“.
- **Neues, moderneres Logo**: flacher Planet mit Verlauf von Violett zu Pink, goldenem Ring und Funkelstern; im
  Schriftzug „lernorbit“ ist das „o“ ein kleiner Planet. Als App-Symbol (Home Assistant, Tablet-Startbildschirm,
  Favicon) der weiße Planet auf einer Kachel mit Farbverlauf. Das Buch aus dem alten Logo ist weg.
- **Bleibt gleich**: App-Slug `mathewelt`, Datenbank `mathewelt.sqlite`, Sensoren (`sensor.*lernwelt_*`,
  `sensor.*mathewelt_*`) und Ereignisse. Automationen, Karten und gespeicherte Daten laufen ohne Änderung weiter; nur
  Anzeigenamen wie „Lernorbit heute“ sind neu.

## 0.1.38
- **Sicherheitsprüfung**: Rollentrennung, Lösungen und Eingaben für alle Schnittstellen geprüft. Die Trennung von Kind
  und Eltern hält überall (auch mit gefälschten Kopfzeilen), Lösungen bleiben bis zur Antwort verborgen. Behoben:
  - Sehr lange oder unsinnige Antworten (über 4.300 Ziffern, tausende Klammern) führten zu einem Serverfehler; jetzt
    kommt „Diese Eingabe kann ich nicht lesen“ bzw. „Die Antwort ist zu lang“, ohne dass ein Versuch zählt.
  - Antworten wurden ungeprüft mit beliebigen Zusatzfeldern gespeichert (auch mehrere MB); jetzt höchstens 400 Zeichen,
    Anfragen über 64 KB werden abgelehnt (außer „Wiederherstellen“).
  - Anfragen ohne gültiges JSON oder mit falschem Format ergaben einen Serverfehler statt einer Meldung (400).
  - „Sicherung herunterladen“ und „Wiederherstellen“ ließen eine Kopie der Datenbank im Zwischenordner liegen.
- **Lernfrei trotz angefangenem Training**: Im Mathe-Wochenplan hat ein Tag mit begonnenem, aber nicht fertigem
  Training jetzt „Trotzdem lernfrei machen“ (vorher fehlte der Knopf, sobald das Kind angefangen hatte). Der Tag zählt
  dann als frei statt ausgefallen, und es gibt keine Erinnerung mehr.
- **Zwei neue Themen** (aus Vertretungsstunden im Klassenbuch, die bisher kein Thema fanden): Physik „Experimente und
  Versuchsprotokoll“ (49 Aufgaben: Aufbau eines Protokolls, Beobachtung und Auswertung, Messwerttabellen und Diagramme,
  Mittelwert, Fehlerquellen, nur eine Größe verändern) und Geografie „Nachhaltigkeit, Wald und Klimaschutz“ (48 Aufgaben:
  nachhaltige Forstwirtschaft, Mischwald und Waldumbau, Borkenkäfer, Weihnachtsbäume, ökologischer Fußabdruck,
  Treibhauseffekt, Nationalpark Hainich). Beide sind zuerst aus; das Klassenbuch ordnet passende Einträge jetzt zu.
- Neue Datei `tests/test_sicherheit.py` mit 19 Tests, die alle Eltern- und Kinder-Schnittstellen automatisch abdecken,
  dazu 3 Tests für die neuen Themen (insgesamt 1403).

## 0.1.37
- **Ziehen und Setzen**: Acht neue Mathe-Aufgabentypen, bei denen das Kind nicht tippt, sondern in einer Zeichnung
  setzt. Zahlenstrahl: Bruch oder Dezimalzahl auf dem Zahlenstrahl setzen (`frac.zahlenstrahl`), rationale Zahl auf der
  Zahlengerade setzen (`rat.zahlenstrahl_setzen`); Antippen oder Ziehen rastet auf die Striche ein, ◀ ▶ schieben um einen
  Strich. Koordinatensystem: Punkte setzen, gespiegelte und verschobene Punkte setzen, fehlenden Eckpunkt setzen
  (`koord.setzen`, `koord.spiegeln_setzen`, `koord.verschieben_setzen`, `koord.eckpunkt_setzen`); Punkte lassen sich
  verschieben und neu setzen. Geodreieck: Winkel messen (`winkel.messen`, auf 2° genau) und Winkel zeichnen
  (`winkel.zeichnen`, auf 1° genau); das Geodreieck lässt sich verschieben und drehen (Knopf ↻, ⟲ ⟳ um 1°), es rastet am
  Scheitel und am Schenkel ein. Auf Stufe 1 liegt es schon richtig, auf Stufe 2 am Scheitel, auf Stufe 3 frei.
  Fehler werden erkannt: x und y vertauscht, Vorzeichen, einen Strich daneben, Kehrwert, falsche Skala am Geodreieck
  (180° − Winkel), überstumpfer Winkel (360° − Winkel), „2 von 3 Punkten stimmen schon“. Nach dem letzten Versuch zeigt
  die Zeichnung die richtige Lage grün. Neue Prüfarten `numberline`, `points`, `angle`, Zahlen mit Toleranz (`tol`).
  Wie immer bei einem Update **ausgeschaltet**; einschalten unter Mathe-Themen (bei neuen Installationen schaltet die
  Klasse sie ein). Das Klassenbuch ordnet „Winkel messen“ jetzt dem neuen Typ zu.
- **Ferien-Fitness**: An Ferientagen (Montag bis Freitag, erkannt über den Ferien-Sensor oder einen von Hand
  eingetragenen freien Tag mit „Ferien“ im Namen) zeigt die Startseite eine freiwillige Mini-Runde Mathe, etwa 10
  Minuten (4 bis 12 Aufgaben nach dem gemessenen Tempo, bis zur Hälfte aus dem Fehlerheft). Kein Stern, keine Pflicht,
  keine Erinnerung; dafür die Abzeichen „Ferien-Fit“ (1 Tag), „Ferien-Profi“ (5) und „Ferien-Held“ (10). Einstellungen →
  Lernen → „Ferien-Fitness“ (an/aus, 5, 10 oder 15 Minuten; Standard an, 10 Minuten). Sensor `sensor.mathewelt_heute`
  hat das neue Attribut `ferien_fitness` (offen, in_arbeit, geschafft oder leer); `mathewelt_serie_abgeschlossen` hat
  das neue Feld `art` (z. B. `ferien`). Beispiel-Automation in `examples/automationen.yaml`.
- 3 neue Abzeichen (insgesamt 77), 26 neue Tests (insgesamt 1381).

## 0.1.36
- **Wochenstreifen auf der Startseite**: In der Begrüßung stehen Montag bis Freitag als kleine Felder mit Stern, Haken,
  „heute“, ausgefallen oder frei, dazu die Mathesterne und „Noch 2 Sterne bis zum Belohnungstag“ (oder „Belohnungstag
  verdient!“). Freitags nach der Lernzielkontrolle und am Wochenende übernimmt der Wochenrückblick „Meine Woche“, in
  Ferienwochen ohne Lerntag erscheint nichts.
- **Etappen im Mathe-Tagestraining**: Das Tagestraining ist in 3 Etappen geteilt (im Fortschrittsbalken als Lücke zu sehen,
  oben „Etappe 2 von 3“). Nach jeder Etappe kommt „Etappe 1 von 3 geschafft!“ mit „Weiter“ oder „☕ 2 Minuten Pause“.
  Die Pause läuft als Countdown, auch nach dem Neuladen weiter, und zählt nicht als Übungszeit (weder für die
  45 Minuten noch für die Zeit je Aufgabe). Erst ab 8 Aufgaben, nicht bei der Lernzielkontrolle, der Einstufung, der
  Probearbeit oder der Nachbearbeitung. Einstellbar unter Einstellungen → Lernen → „Etappen im Mathe-Tagestraining“
  (aus, 2, 3 oder 4; Standard 3).
- **Wunschtag für die Belohnung**: Liegt eine Belohnung bereit, tippt das Kind auf einen der nächsten vier Samstage oder
  Sonntage („Welcher Tag wäre dir am liebsten?“) und kann den Wunsch ändern, bis die Eltern entschieden haben. Im
  Elternbereich steht der Wunsch unter „Wartet auf dich“ und bei der Belohnung, der Wunschtag ist schon ausgewählt, ein
  Tipp auf „Genehmigen“ genügt. Festlegen und einlösen können weiter nur die Eltern. Neues Ereignis
  `mathewelt_belohnung_wunsch` (id, day, fach, fach_name); Beispiel-Automation in `examples/automationen.yaml`.
- 13 neue Tests (insgesamt 1331).

## 0.1.35
- **Wochenrückblick für das Kind**: Ab Freitag nach der Lernzielkontrolle und am Wochenende zeigt die Startseite
  die Karte „Meine Woche“: Lerntage Montag bis Freitag mit Stern oder Haken, Aufgaben und Sterne der Woche, das
  Ergebnis der Kontrolle, was besser geworden ist (Vergleich mit der Vorwoche), was schon richtig gut klappt, was
  nächste Woche weiter geübt wird und neue Abzeichen. Ohne Noten oder Stufen. Ferienwochen ohne Übung zeigen nichts.
- 4 neue Tests (insgesamt 1318).

## 0.1.34
- **Festigen über das ganze Schuljahr**: Zum Festigen zählt jetzt der Unterrichtsstoff seit 1. August, nicht nur der
  letzten 6 Wochen. Bewertet werden die letzten 15 Aufgaben je Thema beim ersten Versuch (vorher: alles der letzten
  4 Wochen). So kommt alter Stoff, der noch nicht sitzt, wieder öfter dran, und wer sich verbessert hat, fällt raus.
  Mathe: höchstens 6 Themen zum Festigen, die unsichersten zuerst; Stoff von vor mehr als 6 Wochen nur, wenn das
  Thema eingeschaltet ist (Abgeschaltetes bleibt aus). Die anderen Fächer festigen genauso über das ganze Schuljahr.
- 5 neue Tests (insgesamt 1314).

## 0.1.33
- **Mathe-Lehrstoff automatisch aus dem EduPage-Klassenbuch** (Standard an, abschaltbar unter Fächer & Lernplan →
  Klassenbuch): Nach jedem Abruf (werktags ab 15 Uhr) und nach einem Neustart wird der Mathe-Stoff der letzten 7 Tage
  ohne Freigabe Lehrstoff der Woche, mit Festigen und Wiederholung wie im Wochenvorschlag. Ohne Mathe-Stoff (Ferien)
  bleibt alles, wie es ist. Neues Ereignis `mathewelt_klassenbuch_mathe` (schwerpunkt, festigen, wiederholung).
  Die Karte „Lehrstoff der Woche“ zeigt dann nur noch an, was gilt; von Hand eintragen und das Textfeld aus
  Home Assistant sind in dieser Zeit aus.
- **Textfeld überschreibt nichts mehr**: Der Lehrstoff aus dem Home-Assistant-Textfeld wird nur noch übernommen, wenn sich
  der Text im Feld ändert. Vorher wurde jeder andere Lehrstoff (von Hand oder aus dem Wochenvorschlag) nach 5 Minuten
  wieder mit dem alten Feldtext überschrieben.
- **Nach einem Update gleich die neue Seite**: Die Seitendateien werden mit „no-cache“ ausgeliefert. Browser und Tablet
  fragen dadurch jedes Mal kurz nach, ob es eine neue Version gibt, statt die alte Seite weiter zu zeigen.
- 9 neue Tests (insgesamt 1309).

## 0.1.32
- **Lehrstoff der Woche kommt wirklich öfter**: Bisher bekam der Schwerpunkt nur innerhalb seines Themas ein höheres
  Gewicht. Mit vielen aktiven Themen (z. B. alle Themen der Klasse 7) kam er dadurch kaum dran, etwa eine Aufgabe pro
  Woche, und das Wochenziel „10 Aufgaben … gleich richtig“ war kaum zu schaffen. Jetzt bekommt der Lehrstoff einen
  **festen Anteil** des Mathe-Tagestrainings: Standard 25 % (bei 16 Aufgaben 4), mindestens 2, höchstens die Hälfte,
  bei mehreren Schwerpunkten gleichmäßig verteilt. Einstellbar unter Einstellungen → „Anteil Lehrstoff der Woche“
  (aus, 15, 25, 35, 50 %). Ein eigener Tagesplan hat Vorrang; die Freitagskontrolle bleibt unverändert.
- **Fehlerheft: fast Ausgebügeltes verfällt nicht mehr**: Einträge, die schon ein- oder zweimal geklappt hatten, warteten
  hinter vielen neuen Einträgen und wurden nach 4 Wochen aufgegeben, obwohl sie fast geschafft waren. Jetzt kommen sie
  zuerst dran. Nach 4 Wochen geht nur noch zurück, was noch nie geklappt hat, alles andere spätestens nach 8 Wochen.
  Gilt auch für die anderen Fächer (Reihenfolge).
- **Meldung zur offenen Lernzielkontrolle genauer**: Wurde die Kontrolle am Freitag nur geöffnet, aber noch keine Aufgabe
  beantwortet, meldet `mathewelt_kontrolle_offen` jetzt `angefangen: false` und „heute Abend“ statt „Sonntagabend“
  (nur eine angefangene Kontrolle läuft übers Wochenende weiter).
- 10 neue Tests (insgesamt 1300).

## 0.1.31
- **Lernzielkontrolle am Wochenende fertig machen**: Eine am Freitag angefangene Lernzielkontrolle kann bis Sonntagabend
  weiterbearbeitet werden (auch die Nachbearbeitung). Der Stern zählt für den Freitag. Auf der Startseite steht dann
  „Deine Lernzielkontrolle vom Freitag ist noch offen“ mit „Fertig machen“. Am Montag verfällt sie wie bisher.
- **Meldung, wenn die Lernzielkontrolle offen ist**: Freitag, Samstag und Sonntag ab 19 Uhr einmal am Abend das neue
  Ereignis `mathewelt_kontrolle_offen` (day, done, total, angefangen, bis), z. B. für eine Push-Nachricht an die Eltern.
  Freitags auch, wenn sie noch gar nicht angefangen ist.
- **Fehlerheft läuft nicht mehr voll**: Fällige Einträge kommen auch dann dran, wenn ihr Thema heute nicht im Plan steht
  (sie ersetzen eine Aufgabe des am stärksten vertretenen Unterthemas). Standard jetzt **4 statt 3** pro Tag; wo noch der
  alte Standard 3 eingestellt war, wird einmalig auf 4 umgestellt. Einträge, die nach 4 Wochen noch offen sind, gehen ins
  normale Üben zurück (zählen als „aufgegeben“).
- **Wochenziele: freiwillige Fächer sind Bonusziele**: Die Sterne-Ziele der freiwilligen Fächer stehen unter „Bonus“ und
  zählen nicht mehr für „alle Wochenziele geschafft“ (und die Wochenziel-Abzeichen). Der Sensor `sensor.mathewelt_woche`
  zählt nur noch die Pflichtziele; neue Attribute `bonus_ziele` und `bonus_geschafft`.
- **Mathe-Aufgabenzahl vorsichtiger**: Waren die letzten 3 Tagestrainings langsamer als der 4-Wochen-Schnitt, plant die
  Lernwelt mit diesem Tempo („zuletzt langsamer“). Bei einem neuen Lehrstoff-Schwerpunkt (in 4 Wochen weniger als 10 Aufgaben)
  rechnet sie 20 % mehr Zeit je Aufgabe ein („neues Thema“). So endet das Training seltener erst nach 45 Minuten.
- „Welcher Text passt zum Term?“ erzeugt keine Terme mit „· 1“ mehr.
- 12 neue Tests (insgesamt 1290).

## 0.1.30
- **Wochenbericht immer aktuell und nur für seine Woche**: Die laufende Woche steht oben in der Auswahl und wird bei jedem Öffnen
  neu berechnet (ohne Knopf) und jeden Lerntag ab 20 Uhr gespeichert. Die Meldung an Home Assistant kommt weiter einmal freitags.
  Stärken, Förderbedarf und Fehler zählen nur Montag bis Sonntag dieser Woche.
- **Häufigste Fehler gerechter gezählt**: Jede Aufgabe zählt je Fehlerart nur einmal (drei falsche Versuche sind ein Fehler),
  ohne Einstufung und ohne Nachbearbeitung.
- Im Bericht erklärt „So wird gerechnet“ die Regeln (Erstversuch, Stärken ab 3 Aufgaben und 85 %, Förderbedarf ab 2 Aufgaben unter 60 %).
- 3 neue Tests (insgesamt 1278).

## 0.1.29
- **Startseite mit einem großen Mathe-Knopf**: Oben steht nur noch Mathe mit Aufgabenzahl, etwa Minuten und ab wie vielen
  richtigen es den Stern gibt, dazu ein großer Knopf direkt in die Aufgaben („Los geht's“, „Weitermachen“ mit Fortschritt,
  „Ergebnis ansehen“). Die freiwilligen Fächer stehen darunter klein unter „Extra-Sterne sammeln“.
- **Neue Abzeichen als kurzes Fenster** statt als Karte oben auf der Startseite (auch nach einer Serie).
- **Klarere Aufgabenseite**: Im Hochformat steht der Hinweis direkt unter der Aufgabe, die Rückmeldung direkt unter dem Antwortfeld.
  Nach einem Fehler bleibt die letzte Antwort im Feld, damit sie nur verbessert werden muss. Der Prüfen-Knopf sagt, was fehlt
  („Erst Antwort eingeben“, „Antwort ändern, dann prüfen“). „Hatten wir noch nicht“ steckt im Menü „⋯“ oben rechts.
- **Übungszeit im Tagestraining**: Oben steht „noch ca. X Min.“. Ab 45 Minuten aktiver Übungszeit (lange Pausen zählen nicht) und
  mindestens 8 fertigen Aufgaben kommt „Super gearbeitet! Für heute reicht's“: Mit „Für heute fertig“ fallen die unangefangenen
  Aufgaben weg, der Stern zählt anteilig (80 % der bearbeiteten). „Ich mache noch weiter“ ist auch möglich.
- 19 neue Tests (insgesamt 1275).

## 0.1.28
- **Richtig gut darf kürzer sein**: Sitzt Mathe sicher und stabil, reichen 15 Aufgaben, bei „klappt gut“ 20, auch wenn das
  Tagestraining dann unter 30 Minuten bleibt. Wer langsamer ist, bleibt bei mindestens 30 Minuten; höchstens 45 gilt weiter.
- 2 neue Tests (insgesamt 1256).

## 0.1.27
- **Mathe-Tagestraining 30 bis 45 Minuten**: Mindestens 30, höchstens 45 Minuten. Der Lernstand legt die Übungszeit fest
  (sicher und stabil 30, gut 33, meistens richtig 36, unsicher 40, viele Fehler 45 Minuten, zuletzt deutlich schwächer +5,
  mit wenig Ergebnissen 35), die gemessene Zeit je Aufgabe macht daraus die Aufgabenzahl (8 bis 40). Schnelle Tage werden auf
  30 Minuten aufgefüllt, langsame nie länger als 45 Minuten. Die Zeit je Aufgabe ist jetzt der Durchschnitt der letzten 4 Wochen
  (Pausen zählen weiter höchstens 5 Minuten), damit auch lange Aufgaben richtig zählen. Stern weiter ab 80 % richtig.
- Im Lernplan steht bei Mathe, wie lange die letzten Tagestrainings wirklich gedauert haben.
- Tests angepasst und ergänzt (insgesamt 1254).

## 0.1.26
- **Mathe Mo–Do nach Lernstand**: Die Lernwelt wählt die Zahl der Mathe-Aufgaben selbst, 8 bis 20: sicher und stabil 12, gut 14,
  meistens richtig 16, unsicher 18, viele Fehler 20, zuletzt deutlich schwächer +2, mit wenig Ergebnissen 15. Höchstens etwa
  30 Minuten: Die App misst die Zeit je Aufgabe (Pausen zählen höchstens 5 Minuten) und kürzt, wenn es länger würde. Stern ab 80 %
  richtig (wie bisher 12 von 15). Unter Fächer & Lernplan abschaltbar (dann fest 15).
- **Reihenfolge nach Thema und Stärke**: Tagestraining mit zwei sicheren Aufgaben zum Warmwerden, dann die Unterthemen mit dem
  meisten Übungsbedarf am Stück, zum Schluss eine sichere Aufgabe. Die Lernzielkontrolle am Freitag bleibt bei 20 Aufgaben, ist
  jetzt nach Themen geordnet wie eine Klassenarbeit (je Thema das Sicherste zuerst) und nutzt wie bisher die Stufe des Kindes.
- Kinderseite nennt die Zahl, die Minuten und ab wie vielen richtigen es den Stern gibt; der Lernplan zeigt die Mathe-Zahl mit Grund.
- 12 neue Tests (insgesamt 1253).

## 0.1.25
- **Aufgabenzahl nach Lernstand**: In den freiwilligen Fächern wählt die Lernwelt selbst, wie viele Aufgaben an einem Lerntag
  kommen. Grundlage sind die Ergebnisse der letzten 4 Wochen (ohne heute, damit die Zahl über den Tag gleich bleibt): sicher und
  stabil 4, gut 5, meistens richtig 6, unsicher 8, viele Fehler 10; zuletzt deutlich schwächer +2, viel im Fehlerheft +1,
  höchstens 12; mit weniger als 10 Ergebnissen 6. Im Lernplan setzt du nur noch, an welchen Tagen ein Fach drankommt, und siehst
  je Fach die aktuelle Zahl mit Begründung. Abschaltbar mit „Aufgabenzahl automatisch nach Lernstand“ (Standard an). Mathe bleibt fest.
- 9 neue Tests (insgesamt 1241).

## 0.1.24
- **Nur Mathe ist Pflicht**: Alle anderen Fächer sind freiwillig. Wer sie macht, sammelt dort wie bisher Sterne, jetzt als
  Extra-Sterne. Das gilt auch für schon gespeicherte Lernpläne; der Haken „Pflicht“ im Lernplan entfällt, die Aufgabenzahl je
  Wochentag bleibt einstellbar. Auch der Lernplan nach Stundenplan schlägt nur noch freiwillige Tage vor.
- Kinderseite: Ist Mathe geschafft, steht dort „Mathe ist geschafft! Wenn du magst, sammelst du in … noch Extra-Sterne.“
  Im Tagesplan steht bei den anderen Fächern „freiwillig ⭐ Extra-Stern“.
- Home Assistant: `pflicht_offen` enthält nur noch Mathe; „alles geschafft“ meldet weiterhin, wenn wirklich alle geplanten Fächer
  erledigt sind (jetzt ein Extra-Erfolg).
- 2 neue Tests (insgesamt 1232).

## 0.1.23
- **Mathe-Plan unter der Woche anpassen**: Kommt neuer Mathe-Stoff ins Klassenbuch, schlägt die Lernwelt vor, die laufende Woche
  anzupassen. Neue Themen sind mit „neu“ markiert, übernommen gilt es sofort für Aufgaben, die noch nicht begonnen sind. Das passiert
  nach „Jetzt abrufen“ immer und nach dem automatischen Abruf (werktags ab 15 Uhr), wenn „Mathe-Vorschlag auch unter der Woche bei
  neuem Stoff“ eingeschaltet ist (Standard aus). Derselbe Stoff wird nicht zweimal vorgeschlagen, auch nicht nach „Ablehnen“.
- Ereignis `mathewelt_klassenbuch_vorschlag` hat unter der Woche zusätzlich `unter_der_woche: true` und `neu`; Beispiel-Automation angepasst.
- 5 neue Tests (insgesamt 1230).

## 0.1.22
- **Schönere Kinderseiten**: einheitliche Farben, besser lesbar im dunklen Design, größere Touchflächen, Tagesfortschritt in der
  Begrüßung („1 von 3 erledigt“), Fachkacheln mit Symbolfläche, größere Aufgabe und größeres Antwortfeld, klare Knopfreihe
  („Antwort prüfen“, „💡 Hilfe“), Rückmeldung mit Symbol und kurzer Animation (entfällt bei „weniger Bewegung“), gut sichtbarer
  Fokusrahmen. Andere Fächer bedienen sich wie Mathe („Antwort prüfen“, „Nächste Aufgabe →“).
- **Übersichtlicherer Elternbereich**: Kacheln für heute, diese Woche, Sterne und offene Belohnungen; neue Karte „Wartet auf dich“
  (Belohnungen, freie Antworten prüfen, pausierte Themen, Lehrstoff-Fehler, Klassenbuch-Vorschläge). Reiter mit Symbolen, Tabellen
  werden auf dem Handy zu Karten, Knöpfe bestätigen kurz „✓ Gespeichert“ und lösen nichts doppelt aus. Mathe-Themen klappbar mit
  Hinweis auf ungespeicherte Änderungen, Einstellungen in Bereiche gegliedert, Sterne & Belohnungen mit erklärtem Ablauf.
- **43 neue Mathe-Aufgabentypen für Klasse 7**: Zuordnungen (erkennen, Dreisatz mit Zwischenschritt und zusammengesetzt, Alltag,
  Faktor, Lücken, Graph, Preisvergleich), rationale Zahlen (Betrag und Gegenzahl, Klammern, Rechenketten, Temperatur, Kontostand,
  Zahlengerade, fehlende Zahl, Höhen), Terme (zwei Variablen, gleichartige Glieder, Minusklammer, Term und Text, Figuren,
  Wertetabelle, Produkte), Koordinaten (Mittelpunkt, Verschieben, fehlender Eckpunkt, Flächen), Brüche und Dezimalzahlen gemischt,
  Rückwärtsrechnen, Einsetzen, Prozent-Grundlagen. Neue Themen **Winkel** und **Daten auswerten**.
- Neue Aufgabentypen kommen bei bestehenden Installationen **ausgeschaltet** dazu. Einschalten über den Elternbereich,
  „Lehrstoff der Woche“ oder den Klassenbuch-Vorschlag. Das Klassenbuch erkennt jetzt auch Winkel- und Statistik-Stoff.
- **Verständlichere Mathe-Aufgaben**: Texte, Hinweise und Rechenwege von rund 45 Aufgabentypen überarbeitet (klarere Fragen,
  realistische Preise und Sachaufgaben, Einheiten, ausführlichere Rechenwege). Zinssatz ausdrücklich „pro Jahr“; Ergebnisse wie 1/3
  werden ausdrücklich als Bruch verlangt.
- Fehler behoben: Bruch-Ergebnisse, die sich als Dezimalzahl nicht eintippen ließen, „Jonass Mutter“, kgV-Hinweis passte nicht zum
  Rechenweg, Brüche in „Rationale Zahlen“ Stufe 2, Dezimal-Teilen Stufe 1 ohne Komma, Gleitkomma-Reste im Rechenweg, ein Hinweis
  verriet das Ergebnis. Ein Update zieht eine für später geplante Lernplan-Änderung nicht mehr auf heute vor. Temperaturen dürfen
  mit „°C“ eingegeben werden.
- Neuer automatischer Verständlichkeits-Test für alle Mathe-Aufgaben; 391 neue Tests (insgesamt 1225). Neue Bilder in der Doku.

## 0.1.21
- **Lernplan der nächsten Woche ansehen**: Ist ein Lernplan vorgemerkt (z. B. nach „Lernplan übernehmen“), zeigt die Lernplan-Tabelle zwei Knöpfe: „Gilt jetzt“ und „Ab Mo …“. So sieht man den kommenden Plan schon vorher und kann ihn mit „ab nächster Woche“ noch ändern.

## 0.1.20
- **Vorsilbe für Home Assistant**: Unter Einstellungen → Namen in Home Assistant lässt sich eine Vorsilbe setzen.
  Mit „mia“ heißen Sensoren `sensor.mia_lernwelt_heute`, `sensor.mia_mathewelt_heute` usw. und Ereignisse
  `mia_mathewelt_…`. Ohne Vorsilbe bleibt alles wie bisher.
- **Anrede der Eltern**: Statt „deine Eltern“ kann die Lernwelt z. B. „Mama oder Papa“ sagen (Einstellungen →
  Anrede der Eltern). Gilt auf allen Kinderseiten, in Meldungen und im Sensor-Text „wartet auf …“.
- **Neue Mathe-Aufgaben für Klasse 7**: rationale Zahlen vergleichen, ordnen, multiplizieren und dividieren; neues
  Thema Koordinatensystem (alle vier Quadranten, spiegeln, Abstände); Terme aus Text aufstellen.
- Store-Text aktualisiert (98 Aufgabentypen, alle Fächer) und eigenes Logo für das dunkle Design (`dark_logo.png`).
- 34 neue Tests (insgesamt 834).

## 0.1.19
- **Festigen, bis es sitzt**: Was in den letzten 6 Wochen im Unterricht dran war und in den letzten 4 Wochen noch
  nicht sicher klappt (unter 80 % beim ersten Versuch richtig, mindestens 5 Aufgaben), kommt öfter dran: unter 50 %
  2,5-fach, unter 65 % doppelt, unter 80 % 1,5-fach. Wird es besser, sinkt das Gewicht von selbst.
- In Mathe steht das als eigener Abschnitt „Festigen“ im Wochenvorschlag (mit Quote); übernommen gilt das Gewicht,
  beim nächsten Vorschlag ohne das Thema bekommt es sein altes Gewicht zurück. In den anderen Fächern wirkt es
  automatisch zusammen mit der Klassenbuch-Gewichtung.
- 3 neue Tests (insgesamt 800).

## 0.1.18
- **Mathe-Wochenvorschlag aus dem Klassenbuch**: Freitags nach dem Abruf schlägt die Lernwelt die Mathe-Themen der
  nächsten Woche vor. Schwerpunkt ist der Stoff der letzten Woche (dreifaches Gewicht), Wiederholung der Stoff von
  vor 2 bis 4 Wochen. Neue Unterthemen starten auf „leicht“. Jedes Thema lässt sich abwählen, die Stufe ändern;
  es gilt erst nach „Übernehmen“. Ereignis `mathewelt_klassenbuch_vorschlag` für eine Benachrichtigung.
- **Mathe nie mehr automatisch**: „passende Themen automatisch freischalten“ gilt nur noch für die anderen Fächer.
- **Lernplan nach Stundenplan**: Aus den Stunden der letzten vier Wochen schlägt die Lernwelt vor, jedes Fach am
  Schultag nach der Stunde zu üben (Freitag → Montag). Mit „Lernplan übernehmen“ gilt er ab morgen bzw. ab Montag.
- 8 neue Tests (insgesamt 797).
- Das Repository heißt jetzt `BabyIsh88/lernwelt`; alle Links sind angepasst. Die alte Adresse leitet weiter.

## 0.1.17
- **Aufgaben nach dem Klassenbuch verteilen (außer Mathe)**: In Deutsch, Geografie, Chemie, Physik und Biologie
  kommt ein Thema umso öfter, je kürzer es im Unterricht her ist. Gerade dran: etwa viermal so oft wie ein Thema,
  das lange zurückliegt oder nie im Klassenbuch stand; der Vorsprung halbiert sich alle drei Wochen. Fehlerheft und
  „Neues zuerst“ bleiben wie bisher. Ohne Klassenbuch-Einträge ändert sich nichts.
- Die Klassenbuch-Karte zeigt je freigeschaltetem Thema den ungefähren Anteil der Aufgaben und hat einen Schalter
  „neuer Stoff öfter, älterer seltener“ (Einstellung `klassenbuch_gewichtung`, Standard an).
- 6 neue Tests (insgesamt 789).
- **Neue Lizenz: GPL-3.0** statt MIT. Die Lernwelt darf weiter frei genutzt, verändert und weitergegeben werden;
  veränderte Fassungen müssen wieder offen unter der GPL-3.0 stehen. Versionen bis 0.1.16 bleiben MIT.
- **Dokumentation**: neue Seite [NACHWEISE.md](../NACHWEISE.md) mit allen fremden Bestandteilen und Lizenzen
  (u. a. edupage-api unter GPL-3.0, Kartendaten Natural Earth und world-countries/ODbL), README überarbeitet
  (Überblick, Navigation, Klassenbuch in den Fragen, Datenschutz-Hinweis zu EduPage).

## 0.1.16
- **Elternbereich aufgeräumt**: Die Reiter „Mathe-Themen“ und „Mathe-Wochenplan“ sind weg. Beide Seiten erreicht man
  jetzt unter „Fächer & Lernplan“ über zwei Knöpfe bei Mathematik, oben auf den Seiten geht es mit
  „← Fächer & Lernplan“ zurück. Die Seiten selbst sind unverändert.

## 0.1.15
- **21 neue Abzeichen (jetzt 74)**: Sternenkrone (500 Sterne in allen Fächern), Unbesiegbar (50 Tage in Folge),
  Vier volle Wochen, Lern-Legende (200 Lerntage), Ein Jahr dabei, Wochenend-Profi, Wissensgigant (5000 Aufgaben),
  Lexikon (1000 Aufgaben ohne Mathe), Fehler-Champion (100), Glasklar (25 fehlerfreie Serien), Kontroll-Profi,
  Blitz-Legende (50 Runden), Ziel-Legende (20 Wochen), Prüfungs-Routine, Dreifach-Ass, Volltreffer (alle 6 Fächer
  an einem Tag), Vorbild (50 Tage alles geschafft), Themen-Sammler und Themen-Champion (5/15 Profi-Abzeichen),
  Abzeichen-Sammler und Abzeichen-Schatz (25/50 andere Abzeichen).
- **Je Fach drei neue**: „Legende“ (100 Sterne), „Forscher“ (6 Themen mit je 5 richtigen Aufgaben), „Ass“
  (3 Profi-Themen). Damit hat jedes Fach zehn eigene Abzeichen.
- Alle Abzeichen werden rückwirkend aus den gespeicherten Ergebnissen vergeben. 9 neue Tests (insgesamt 783).

## 0.1.14
- **Doppelt so viele Aufgaben in den neuen Themen**: „Temperatur und Thermometer“, „Ausdehnung bei Erwärmung“,
  „Wärmeübertragung und Wärmedämmung“, „Kennzeichen des Lebens“ und „Figuren charakterisieren“ haben jetzt je 48
  statt 24 Aufgaben (Deutsch mit einem zweiten Lesetext). 120 neue Aufgaben, alte Aufgaben unverändert.
  Neue Themen bekommen ab jetzt immer 48 Aufgaben.

## 0.1.13
- **Neue Themen nach echtem Klassenbuch**: Physik bekommt zur Wärmelehre drei weitere Themen mit je 24 Aufgaben:
  „Temperatur und Thermometer“, „Ausdehnung bei Erwärmung“ (Metallstab, Bimetall, Kugel-Ring-Versuch, Anomalie des
  Wassers) und „Wärmeübertragung und Wärmedämmung“ (Leitung, Strömung, Strahlung, Leidenfrost-Effekt).
  Neu sind außerdem „Kennzeichen des Lebens“ in Biologie und „Figuren charakterisieren“ in Deutsch (mit eigenem Lesetext).
  120 neue Aufgaben, alte Aufgaben unverändert.
- **Klassenbuch erkennt mehr**: Stichwörter für Physik, Chemie, Biologie, Deutsch und Geografie (z. B.
  „Plattenbewegungen“ → Plattentektonik, „Laborführerschein“ → Laborgeräte und Sicherheit, „LK Thermo“ → Temperatur).
  „(Vertretung) Name:“ am Anfang wird überlesen.
- **Lektüre und Organisatorisches**: Eine Lektüre (z. B. „Buchtitel Kapitel 1-2“) erkennt die Lernwelt am Wort
  „Kapitel“ und am wiederkehrenden Titel und zeigt sie als „Lektüre, keine Aufgaben“. Arbeitsplan, Exkursion,
  Wandertag usw. stehen als „Organisatorisches“ im eingeklappten Bereich.
- 1 neuer Test mit typischen Klassenbuch-Einträgen (insgesamt 774).

## 0.1.12
- **Lehrstoff aus dem EduPage-Klassenbuch**: Optional meldet sich die Lernwelt mit dem Schülerkonto des Kindes (oder
  einem Elternkonto) bei EduPage an und liest den eingetragenen Lehrstoff. Der erste Abruf holt das ganze Schuljahr ab
  1. August, danach werktags ab 15 Uhr die neuen Tage. Neue Optionen `edupage_username`, `edupage_password`,
  `edupage_subdomain`, `edupage_child`.
- Die Lernwelt ordnet den Lehrstoff den Themen zu (Mathe bis zum Unterthema, z. B. „Terme ausklammern“ → Terme →
  Ausklammern; die anderen Fächer zum Katalogthema) und zeigt im Elternbereich unter „Fächer & Lernplan“ je Thema,
  wie oft und wann zuletzt es dran war.
- Standard sind Vorschläge („Freischalten“, „Passt nicht“, „Alle neuen freischalten“). Wahlweise schaltet die Lernwelt
  passende Themen nach jedem Abruf selbst frei und meldet das mit dem Ereignis `mathewelt_klassenbuch`.
  In Mathe wird der Stoff der letzten Woche „Lehrstoff der Woche“ und kommt öfter dran.
- 11 neue Tests (insgesamt 773), einer davon prüft den Abrufweg mit einer nachgebauten EduPage-Bibliothek.

## 0.1.11
- **18 neue Abzeichen** (jetzt 53 plus die Abzeichen je Fach): Universalgenie (5 Fächer an einem Tag),
  Pflichtbewusst (20 Tage alles erledigt), Sternschnuppen, Milchstraße und Universum (50, 150, 300 Sterne in allen
  Fächern zusammen), Treue Seele, Gewohnheitstier und Hundert Tage (an 10, 30, 100 Tagen gelernt), Wochenend-Held
  (am Wochenende freiwillig geübt), Monatsheld (30 Lerntage in Folge), Makellos (10 fehlerfreie Serien in allen
  Fächern), Fehler-Bezwinger (50 aus dem Fehlerheft), Wissensdurst und Bücherwurm (100 und 500 Aufgaben ohne Mathe),
  Wissensriese (2000 Aufgaben), Blitz-Meister (25 Blitzrunden), Zielprofi (10 Wochen alle Ziele), Prüfungsprofi
  (3 Probearbeiten).
- **Vier neue Abzeichen je Fach**: „<Fach>-Experte“ (25 Sterne), „<Fach>-Meister“ (50 Sterne), „<Fach>-Entdecker“
  (in 3 Themen je 5 Aufgaben richtig) und „<Fach>-Fehlerjäger“ (5 Fehlerheft-Aufgaben im Fach ausgebügelt).
- Drei neue Symbole: Sonne, Unendlich, Gehirn.
- 5 neue Tests (insgesamt 762).

## 0.1.10
- **Abzeichen für alle Fächer**: Je eingeschaltetes Fach „<Fach>-Start“ (erster Stern), „<Fach>-Fan“ (10 Sterne) und
  „<Fach> fehlerfrei“ (eine Serie komplett beim ersten Versuch richtig), jeweils mit eigenem Symbol und eigener Farbe.
  „Profi“ gibt es jetzt auch für jedes Thema der anderen Fächer (10 richtige hintereinander); diese erscheinen erst,
  wenn sie verdient sind. Neu fächerübergreifend: Vielseitig, Alleskönner, Alles erledigt, Volles Programm.
  Fehler-Detektiv/-Profi/-Meister und Fleißig/Super fleißig zählen jetzt alle Fächer, der Mathe-Marathon bleibt Mathe.
- **Wochenziele für alle Fächer**: Für jedes eingeschaltete Fach mit Plan gibt es ein Ziel „<Fach>: X Sterne sammeln“
  (so viele wie Lerntage im Plan, ab 4 darf einer fehlen). Das Fehlerheft-Ziel zählt alle Fächer.
- Die Lernwelt-Startseite zeigt neue Abzeichen und die Wochenziele, das Ergebnis einer Fach-Serie neue Abzeichen.
- 8 neue Tests (insgesamt 757).

## 0.1.9
- **Mehr Abwechslung in allen Katalogfächern**: 814 neue geprüfte Aufgaben, jetzt mindestens 24 je Thema.
  Biologie 264, Geografie 360, Physik 336, Chemie 432 und Deutsch 432 Aufgaben. Deutsch hat vier neue eigene
  Lesetexte (Kurzgeschichte, Gedicht, Zeitungsbericht, Erzählung).
- **Bessere Auswahl**: Die App nimmt zuerst Aufgaben, die das Kind noch nie gesehen hat, dann die, die am längsten
  zurückliegen. Bei zwei freigegebenen Themen und drei Serien pro Woche wiederholt sich drei Wochen lang keine Aufgabe,
  bei drei Themen mindestens vier Wochen lang.
- Alte Aufgabenkennungen bleiben gleich, Fehlerheft, Freigaben und Sperren bleiben erhalten.
- **Neues Logo**: Planet mit aufgeschlagenem Buch und Schriftzug „Lernwelt“ statt der Rechenzeichen und „Mathewelt“ (App-Symbol, Startseite, GitHub).
- Kleinigkeiten: Die Meldung beim Einschalten eines Fachs ohne freigegebene Themen ist verständlicher, nachts
  begrüßt die App nicht mehr mit „Guten Morgen“, zwei fast doppelte Aufgaben (Chemie, Geografie) sind ersetzt.
- Neuer Test prüft jede Aufgabe aller Pakete: Jede erlaubte Lösung wird als richtig erkannt, jedes Thema hat
  mindestens 24 Aufgaben. Ein Test, der mit dem größeren Biologie-Paket manchmal fehlschlug, ist jetzt stabil
  (insgesamt 749 Tests).

## 0.1.8
- **Fehlerheft für alle Fächer**: Was in Deutsch, Geografie, Chemie, Physik oder Biologie beim ersten Versuch falsch
  war, kommt nach 1, 3 und 7 Tagen wieder, mit neu gemischten Antworten und dem Hinweis „Aus deinem Fehlerheft“.
  Nach drei richtigen Runden ist die Aufgabe ausgebügelt, ein Fehler fängt von vorn an, nach 3 Fehlversuchen gibt die
  App auf. Höchstens 3 Fehlerheft-Aufgaben pro Serie (Einstellung wie bei Mathe), mindestens eine Aufgabe bleibt neu.
  Eltern und Kind sehen den Stand je Fach in der Fehlerheft-Karte, Home Assistant in `fehlerheft_offen` und
  `fehlerheft_faellig` der Fach-Sensoren.
- **„Hatten wir noch nicht“ in allen Fächern**: Das Kind kann eine Aufgabe melden, sie wird sofort durch eine andere
  ersetzt und zählt nicht. Das Unterthema pausiert. Bis zu 3-mal pro Serie. Eltern geben es unter Übersicht →
  „Andere Fächer: noch nicht im Unterricht“ oder im Aufgabenkatalog wieder frei. Das Ereignis
  `mathewelt_nicht_im_unterricht` enthält jetzt auch fach und fach_name.
- **Abschlusstests**: Rechte (Kind kommt nicht an Elternfunktionen), Neustart mit offener Serie, Wochenwechsel mit
  neuem Lernplan, App-Update mit geändertem Aufgabenpaket, Übernahme einer Datenbank aus 0.1.7 und Wiederherstellen
  einer Sicherung.
- 14 neue Tests (insgesamt 739).

## 0.1.7
- **Wochenbericht für alle Fächer**: Eine Übersicht zeigt je Fach Serien, Aufgaben, Quote im ersten Versuch und
  Sterne. Für Deutsch, Geografie, Chemie, Physik und Biologie gibt es zusätzlich die Themen, Stärken, Förderbedarf
  und die falsch gelösten Aufgaben. Ältere Berichte bekommen die Übersicht beim Öffnen dazu.
- **Neue Sensoren**: `sensor.lernwelt_<fach>` je Fach (Sternenstand, heutiger Stand, Pflicht, Belohnungen) und
  `sensor.lernwelt_heute` (wie viele Fächer heute geschafft sind, was noch offen ist). Die Mathe-Sensoren bleiben
  unverändert.
- **Neues Ereignis** `mathewelt_alles_geschafft`, einmal am Tag, sobald alle geplanten Fächer erledigt sind. Das
  Ereignis `mathewelt_wochenbericht` enthält jetzt eine Zeile je Fach.
- **Vorlagen**: Benachrichtigungen (Erinnerung an offene Pflichtfächer, Fach geschafft, alles geschafft) und eine
  Dashboard-Kachel mit allen Fächern in `examples/`.
- 6 neue Tests (insgesamt 725).

## 0.1.6
- **Deutsch** ist da, damit sind alle sechs Fächer fertig: 214 geprüfte Aufgaben für Klasse 7/8 (Gymnasium Thüringen,
  Lehrplan 2026/27) in 18 Themen: Aktiv und Passiv, Konjunktiv I und II mit indirekter Rede, Pronomen, Attribute und
  Appositionen, Satzreihe und Satzgefüge, Zeichensetzung, Rechtschreibung, Wortbedeutung und Wortbildung,
  Sprachebenen und Sprachwandel, Erzähltexte (Kurzgeschichte, Anekdote, Novelle), Gedichte und Balladen, Stilmittel,
  Sachtexte und Medien, Schreiben (Inhaltsangabe, Bericht, Erörterung) und Textverstehen. Dazu drei
  Wiederholungsthemen aus Klasse 5/6 (Wortarten, Zeitformen, Satzglieder). Alle Themen sind zuerst aus.
- **Lesetexte**: Eine Aufgabe kann einen kurzen Text mitbringen, der in einem Kasten über der Frage steht. Alle Texte
  und Gedichte sind für die Lernwelt geschrieben.
- **Genaue Rechtschreibprüfung**: Bei Rechtschreibaufgaben zählen Groß- und Kleinschreibung, das/dass und ß, ohne
  Tippfehler-Toleranz. Andere Aufgaben bleiben tolerant.
- **Mathe abwechslungsreicher**: doppelt so viele Vorlagen für Sachaufgaben, damit sich Texte nicht ständig
  wiederholen. Antiproportionale Zuordnung 8 statt 3 Geschichten (Pumpen, Bagger, Busmiete, Kisten, Lesen …),
  proportionale Zuordnung 14 statt 6 Waren, Sachaufgaben zur Division 7 statt 3 (Geschenkband, Wandern, Tische,
  Packungspreis), zur Multiplikation 8 statt 4 (Zug, Taschengeld, Wasserverbrauch, Laufbahn), mit Brüchen 7 statt 4
  (Minuten einer Stunde, Wassertank, vom Teil aufs Ganze). Größere Zahlenräume auf Stufe 1 bei Teilern, kgV,
  Kürzen, Erweitern, Brüchen und Dezimalzahlen sowie beim großen Einmaleins.
- Rechenweg sagt jetzt „1 Ei übrig“ statt „1 Eier übrig“.
- 7 neue Tests (insgesamt 719).

## 0.1.5
- **Chemie** ist da: 222 geprüfte Aufgaben für Klasse 7/8 (Gymnasium Thüringen, Lehrplan 2026/27) in 18 Themen:
  Laborgeräte, Brenner und Sicherheit, chemische Reaktion und Energie, Atombau und Schalenmodell, Periodensystem,
  Stoffmenge und molare Masse, Luft, Sauerstoff und Verbrennung, Wasserstoff, Wasser und Stoffgemische, Metalle und
  Ionenbindung, Redoxreaktion, Hochofen und Korrosion, Säuren, Basen, Neutralisation, Salze sowie Teilchen, Bindungen
  und Stoffgruppen. Dazu drei Wiederholungsthemen aus Mensch-Natur-Technik (Stoffe, Teilchenmodell, Trennverfahren).
  Alle Themen sind zuerst aus.
- **7 neue Bilder**: Laborgeräte, Gasbrenner mit Flamme, vier Trennverfahren, Schalenmodell, Periodensystem der ersten
  20 Elemente, pH-Skala mit Universalindikator-Farben und Energiediagramme (exotherm/endotherm).
- **Formeln** dürfen mit normalen Ziffern getippt werden: H2O zählt wie H₂O, Ca(OH)2 wie Ca(OH)₂.
- **Physik**: 126 neue Aufgaben, jetzt 281 (18 bis 23 je Thema). Mehr Rechenaufgaben (41 statt 15), zum Beispiel
  Mittelwert, Dichte, km/h in m/s, Gewichtskraft auf dem Mond, Druck in N/cm², Auftrieb, Brechkraft, Leistung,
  Kilowattstunden, Reihen- und Parallelschaltung sowie Kelvin. 15 weitere Bildaufgaben mit den vorhandenen Bildern.
- 6 neue Tests (insgesamt 712).

## 0.1.4
- **Physik und Astronomie** ist da: 155 geprüfte Aufgaben für Klasse 7/8 (Gymnasium Thüringen, Lehrplan 2026/27)
  in 14 Themen: Physik und Astronomie kennenlernen, Masse und Dichte, Geschwindigkeit, Kraft und Reibung, Druck und
  Auftrieb, Licht, Linsen und Auge, Erde und Mond, Energie und Wirkungsgrad, Sonnensystem und Weltbilder, Ladung und
  Stromkreis, Stromstärke, Spannung und Widerstand, Wärmelehre sowie Magnetismus. Alle Themen sind zuerst aus.
- **13 neue Bilder**: Schaltzeichen, Reihen- und Parallelschaltung, Kern- und Halbschatten, Spiegel, Sammel- und
  Zerstreuungslinse, Brennpunkt, Mondphasen, Mondbahn, Sonnen- und Mondfinsternis, Planeten, Teilchenmodell,
  Erwärmungskurve von Wasser und Stabmagnet mit Feldlinien.
- **Rechenaufgaben** (Dichte, Geschwindigkeit, ohmsches Gesetz, Wirkungsgrad …): Zahlen werden genau geprüft.
  2,5 und 2.5 zählen gleich, die Einheit darf fehlen, aber nicht falsch sein. Bei Zahlen gibt es keine
  Tippfehler-Toleranz mehr, auch nicht in anderen Fächern.
- Zwei Tests, die je nach Zufallsauswahl selten fehlschlugen, sind jetzt stabil. 5 neue Tests (insgesamt 706).

## 0.1.3
- **Geografie** ist da: 171 geprüfte Aufgaben für Klasse 7/8 (Gymnasium Thüringen) in 15 Themen: Kontinente und
  Ozeane, Staaten Europas (beide als Wiederholung aus Klasse 5/6), Gradnetz, Schalenbau und Plattentektonik, Vulkane
  und Erdbeben, Beleuchtungszonen und Klimafaktoren, Klimadiagramme lesen, Klima- und Vegetationszonen, Tourismus,
  Landwirtschaft, Energierohstoffe, Weltbevölkerung, Gesteine und Erdgeschichte, Eis, Wasser und Wind sowie Afrika,
  Lateinamerika und Asien auf der Karte. Alle Themen sind zuerst aus.
- **Karten zum Antippen**: Welt mit Kontinenten, Ozeanen, Gradnetz, Beleuchtungszonen und Punkten A–F, dazu Europa,
  Afrika, Mittel- und Südamerika sowie Süd- und Südostasien mit allen Staaten. Grundlage sind echte Kartendaten
  (Natural Earth). Mit + und − lässt sich die Karte vergrößern und verschieben.
- **Bilder zu Aufgaben**: Auswahl- und Richtig/falsch-Aufgaben können ein Bild zeigen, etwa acht Klimadiagramme
  (Erfurt, Moskau, Brest, Jakutsk, Kairo, Kano, Manaus, Mumbai). Neu gezeichnet: Schalenbau der Erde, Plattengrenzen,
  Gesteinskreislauf und drei Formen von Bevölkerungsdiagrammen.
- Nach der Auflösung zeigt das Bild die richtige Stelle grün und eine falsch angetippte rot. Im Aufgabenkatalog
  sehen Eltern jedes Bild mit markierter Lösung.
- 8 neue Tests (insgesamt 701), darunter: Jede Kartenaufgabe passt zu ihrer Karte, Karten verraten keine Namen,
  die richtige Stelle kommt erst nach der Auflösung aufs Tablet.

## 0.1.2
- **Biologie** ist das erste Fach nach Mathe: 122 geprüfte Aufgaben in 11 Themen für Klasse 7/8 (Gymnasium
  Thüringen): Wirbellose, Weichtiere, Ringelwürmer, Insekten, Spinnen- und Krebstiere, Pflanzen- und Tierzelle,
  Mikroskopieren, Bakterien und Viren, Sinnesorgane und Nerven, Ernährung und Verdauung sowie Pubertät, Sexualität
  und Verhütung. Alle Themen sind zuerst aus; das Thema Pubertät ist als sensibel markiert und fragt vor dem
  Einschalten nach.
- **Aufgabenkatalog** im Elternbereich (Fächer & Lernplan → Aufgabenkatalog): jedes Thema mit allen Aufgaben,
  Lösungen, Tipps und Erklärungen ansehen, Themen freigeben (= einschalten), einzelne Aufgaben sperren. Ein Fach lässt
  sich einschalten, sobald mindestens ein Thema freigegeben ist.
- **Neun Aufgabenformate**: Auswahl, Mehrfachauswahl, richtig/falsch, Kurzantwort (kleine Tippfehler werden in
  Sachfächern akzeptiert), Lückentext, Zuordnung, Reihenfolge, Bild antippen (Tier- und Pflanzenzelle, Insekt) und
  freie Antwort. Zwei Versuche je Aufgabe, nach dem ersten ein Tipp, danach Lösung und Erklärung. Die Lösung bleibt
  immer auf dem Server.
- **Fachserien**: Am Lerntag kommen so viele Aufgaben, wie im Lernplan stehen, gemischt aus den freigegebenen
  Themen. Falsch gelöste Aufgaben kommen in den nächsten Tagen gezielt wieder. Der Stern gibt es nach der
  Erfolgsregel des Fachs (Standard 80 %, Nachbearbeitung zählt), höchstens einen je Fach und Tag.
- **Elternprüfung**: Freie Antworten landen in der Prüfliste (Übersicht → „Jetzt prüfen“). Der Stern kommt, wenn alle
  Antworten der Serie bewertet sind. Ein Hinweis an das Kind ist möglich.
- Startseite und Fachkacheln führen direkt zur Fachseite. Neues Ereignis `mathewelt_fach_serie_abgeschlossen`.
- Neue Tabellen `subject_topics`, `task_bank`, `lw_sessions`, `lw_tasks`. Aufgabenpakete liegen als JSON in
  `backend/mathewelt/packs/`, Bilder in `frontend/bilder/`.
- 19 neue Tests (insgesamt 693), darunter Paketprüfung, alle Formate, Sternregel und Elternprüfung.

## 0.1.1
- Neue Startseite der Lernwelt: Begrüßung, „Mein Plan für heute“ über alle Fächer und sechs farbige Fachkacheln
  (Hochformat 2, Querformat 3 je Zeile) mit Sternreihe, Stand und ob das Fach heute Pflicht ist. Die bisherige
  Mathe-Startseite liegt jetzt hinter der Mathe-Kachel bzw. „Los geht's“.
- „Meine Sterne“ zeigt alle sechs Sternenkonten untereinander, mit offenen und eingelösten Belohnungen und einem
  aufklappbaren Verlauf. Liegt in einem Fach eine Belohnung bereit, nennt die Glückwunschmeldung das Fach.
- Elternbereich → „Fächer & Lernplan“: Fächer einschalten (erst, wenn es geprüfte Aufgaben gibt), Erfolgsregel
  (Stern ab x % richtig, Nachbearbeitung zählt ja/nein) und Farbe. Lernplan als Raster Wochentag × Fach mit
  Aufgabenzahl und Pflicht; gilt sofort, ab morgen oder ab nächster Woche. Mathematik ist fest (15/15/15/15/20) und
  wird durch andere Fächer nie gekürzt.
- Übersicht im Elternbereich: „Heute je Fach“ und offene Belohnungen aller Fächer. Die Reiter für Mathe heißen jetzt
  „Mathe-Themen“ und „Mathe-Wochenplan“.
- Neue Tabelle `subject_plans` (versionierter Lernplan), Änderungen stehen im Protokoll.
- 14 neue Tests (insgesamt 674).

## 0.1.0 (Lernwelt)
Aus der Mathewelt wird die **Lernwelt**. Die Versionszählung beginnt neu; die Mathewelt endet mit 0.6.9.
Wie der Umstieg geht, steht in `docs/wartung.md` unter „Umstieg von der Mathewelt 0.6.x“.
- Sechs Fächer: Mathematik, Deutsch, Geografie, Chemie, Physik und Biologie. Mathematik ist eingeschaltet und läuft
  genau wie bisher (15 Aufgaben Mo–Do, 20 am Freitag, Stern ab 12 bzw. 16). Die anderen Fächer sind angelegt, aber
  noch aus; ihre Aufgaben kommen in den nächsten Versionen.
- Jedes Fach hat ein eigenes Sternenkonto. Pro Fach gibt es höchstens einen Stern am Tag, mehrere Fächer am selben Tag
  sind möglich. 5 Sterne im selben Fach ergeben eine Belohnung; Sterne verschiedener Fächer werden nie zusammengezählt.
  Beim Einlösen werden nur die 5 Sterne dieses Fachs abgezogen.
- Belohnungen zählen je Fach (Mathematik Nr. 1, Physik Nr. 1 …). Das Ereignis `mathewelt_belohnung_verdient` nennt
  zusätzlich `fach` und `fach_name`.
- Elternbereich → Sterne & Belohnungen: Übersicht aller Sternenkonten, Korrektur mit Fachauswahl, Fach in der Liste
  der Sternbewegungen und bei den Belohnungen. Das Kind sieht seine „Mathesterne“.
- Bestehende Daten werden beim ersten Start automatisch umgestellt: alle Sterne, Einlösungen und offenen Belohnungen
  kommen unverändert ins Konto Mathematik. Vorher entsteht `/data/backups/vor-lernwelt-<Zeit>.sqlite`. Die Umstellung
  läuft in einem Schritt und prüft Sternestand, Fortschritt, offene Belohnungen und Anzahl der Buchungen vorher und
  nachher; weicht etwas ab, wird alles zurückgenommen.
- Wiederherstellen einer Sicherung stellt alte Mathewelt-Sicherungen ebenfalls um. Klappt das nicht, holt die App den
  Stand vor dem Wiederherstellen automatisch zurück.
- „Neu anfangen“ löscht nur Mathe-Daten; Sterne anderer Fächer bleiben.
- Name in Home Assistant jetzt „Lernwelt“ mit Schul-Symbol. Der Slug `mathewelt`, die Sensoren und Ereignisse bleiben
  gleich, damit Dashboards und Automationen weiterlaufen.
- 15 neue Tests für Fächer, Sternenkonten und die Umstellung (insgesamt 660).

## 0.6.9
- Dreisatz-Aufgaben in ganzen Sätzen: „6 m Stoff kosten 18 €. Wie viel kosten 9 m Stoff?“ statt
  „Stoff: 6 m kosten 18 €“. Auch Rechenweg und Tipp nennen die Ware („1 Heft kostet …“ statt „1 Stück kostet …“).
  Ein neuer Test prüft, dass keine Aufgabe mehr mit „Wort: Zahl“ beginnt („Stoff: 6 m kosten …“).

## 0.6.8
- Probe-Klassenarbeit: Das Kind wählt ein Thema und schreibt 10 Aufgaben von leicht bis schwer in 20 Minuten.
  Wie in einer echten Arbeit gibt es keine Hilfe, einen Versuch pro Aufgabe und keine Rückmeldung während der Arbeit.
  Die Restzeit läuft oben mit (die Zeit kommt vom Server, nicht von der Uhr des Tablets). Ist die Zeit um, wird
  abgegeben. Danach gibt es Note, Auswertung pro Unterthema und die Fehler mit Lösungsweg. Keine Sterne, kein
  Fehlerheft, keine Stufenänderung.
- Wochenziele auf der Startseite und im Elternbereich, automatisch aus dem Lernstand: Sterne der Woche (bei 4 oder 5
  Lerntagen darf einer fehlen), 3 Fehlerheft-Aufgaben richtig wiederholen, 10 Aufgaben aus dem Lehrstoff der Woche
  gleich richtig, 3 Blitzrunden.
- 16 neue Abzeichen (jetzt 31 plus „Profi“ je Thema): Sternenmeer, Galaxie, Legende, Perfektionist, Fehler-Meister,
  Mathe-Marathon, Rechenrakete, Blitz-Fan, Generalprobe, Gut vorbereitet, Klassenarbeits-Ass, Ziel erreicht,
  Zielstrebig, Nicht aufgegeben, Allrounder und Gipfelstürmer. Neue Symbole: Uhr, Zielscheibe, Krone, Herz, Planet,
  Kompass.
- Neuer Sensor `sensor.mathewelt_woche` für eine Tagesübersicht im Dashboard (Wochenziele, Abzeichen, Fehlerheft,
  Lehrstoff, letzte Probearbeit). Beispielkarte in `examples/dashboard_kachel.yaml`.
- Elternbereich: Probearbeiten stehen in den Tabellen als „Probearbeit Thema“ mit Note.

## 0.6.7
- Ausmultiplizieren in Stufen wie im Unterricht: leicht nur Zahl · Klammer, mittel Minus vor der Klammer und x · Klammer,
  schwer zwei Klammern und Summen wie 3(x + 2) − 2(x − 4). Der Rechenweg zeigt jedes Teilprodukt einzeln
  („(−2) · (−5) = 10“). Vor dem letzten Versuch steht nur die Anleitung, nicht die Teilprodukte.
- Typische Fehler bei Termen werden erkannt und bekommen einen passenden Hinweis: nur das erste Glied malgenommen,
  Minus vor der Klammer nicht auf alle Glieder angewendet, bei zwei Klammern nur zwei statt vier Produkte, ein
  Vorzeichen falsch, Hochzahl falsch, ein Glied vergessen. Bei Zahlen neu: Zahlendreher und „um 1 daneben“.
- Elternbereich: „Fehlerarten“ statt einer reinen Liste. Zu jedem Fehlermuster stehen die betroffenen Unterthemen,
  bis zu drei echte Beispiele (Aufgabe, Antwort, Lösung) und ein Tipp, wie man zu Hause helfen kann.
- Lehrstoff der Woche (Elternübersicht): eintragen, was in der Schule dran ist, z. B.
  `Ausmultiplizieren:leicht, Zusammenfassen`. Die Unterthemen werden sofort eingeschaltet, kommen dreimal so oft und
  auf Wunsch auf einer festen Stufe. Der Schwerpunkt der Vorwoche bleibt eingeschaltet, mit seinem alten Gewicht.
  Optional liest die App den Text aus einem `input_text`-Helfer in Home Assistant (Einstellungen → Lehrstoff-Textfeld).
- Rechenkästchen: Schriftliches Malnehmen und Teilen kann das Kind selbst im Kästchenraster rechnen. „Kästchen prüfen“
  zählt nicht als Versuch und markiert nur das erste falsche Kästchen, mit einem Hinweis wie „Schau beim Abziehen
  noch einmal genau hin“. Überträge darf man weglassen.
- Fehlerheft mit verteiltem Wiederholen: Eine falsche Aufgabe kommt nach 1, 3 und 7 Tagen wieder und ist erst nach
  drei richtigen Runden ausgebügelt. Bei einem Fehler beginnt es wieder bei Runde 1. Ältere Datenbanken bekommen die
  neue Spalte beim Start automatisch.

## 0.6.6
- Aufgaben mit Rest: Über jedem Feld steht jetzt „Ergebnis“ bzw. „Rest“, und das Feld, in das das Zahlenfeld
  gerade schreibt, bleibt farbig umrandet. Vorher verschwand die Markierung beim ersten Tastendruck, und man sah
  nicht mehr, ob die Ziffer ins Ergebnis oder in den Rest geht. So landeten Zahlen leicht im falschen Feld.
- Die Tasten des Zahlenfelds nehmen dem Eingabefeld den Fokus nicht mehr weg (gilt für alle Aufgaben).
- Rest-Aufgaben nachgeprüft: Aufgabe, Lösung, Rechenweg, Probe und Kästchenraster nennen immer dieselben Zahlen.
  Neuer Test dafür in `tests/test_aufgaben_check.py`.

## 0.6.5
Aufgaben-Check: Aus allen Aufgabentypen wurden je 180 Aufgaben erzeugt und unabhängig nachgerechnet. Alle Lösungen
stimmten. Gefunden und behoben wurden Fehler in Rechenwegen, Texten und bei der Prüfung:
- Einmaleins: Die Teilrechnungen im Rechenweg standen manchmal mit vertauschten Zahlen da (Aufgabe 8 · 4, Rechenweg
  „4 · 4 + 4 · 4“ ohne Erklärung). Jetzt steht zuerst, welche Zahl zerlegt wird, und die Teilrechnungen haben dieselbe
  Reihenfolge wie die Aufgabe. Zerlegt wird wie in der Schule: ab 11 in Zehner und Einer, 6 bis 9 in 5 + Rest
  (Kernaufgaben). Mal 10 wird direkt gerechnet.
- Rundungsfallen: Einige Rechenwege zeigten Zwischenergebnisse, die beim Abschreiben zur falschen Lösung führen
  (z. B. Leiter „h ≈ 3,75 m“, richtig gerundet 3,7 m; Zylinder „≈ 2261,95“, richtig 2261,9). Näherungswerte stehen
  jetzt mit genug Stellen da. Zinseszins, Wachstum und Binomialverteilung rechnen exakt mit Brüchen, damit genau
  kaufmännisch gerundet wird (3306,25 wird 3306,3).
- Wertverlust beim Auto wird auf Cent gerundet statt auf eine Nachkommastelle.
- Geldbeträge stehen immer mit Cent da: 3,60 € statt 3,6 €, in Aufgaben, Rechenwegen und Lösungen.
- Die Lösung steht als Bruch da, wenn der Rechenweg mit einem Bruch endet (3/4 statt 0,75, z. B. bei Bruchteilen,
  Gleichungen und Wahrscheinlichkeiten).
- Bruchteil-Aufgaben: Das Beispiel „z. B. 3/8“ war manchmal genau die Lösung. Jetzt steht dort ein Beispiel, das nie
  die Lösung ist. Beim Erweitern steht kein irreführendes Beispiel wie „6/6“ mehr.
- Einzahl und Mehrzahl: „1 Flasche kostet“, „Genommen wird 1 Teil“, „Für das übrige 1 Kind“, „1 Ganzes ist …“.
- Bruch-Sachaufgaben: kein doppelter Schritt mehr, wenn der Zähler 1 ist. Statt „Schulweg 45 km gelaufen“ gibt es
  eine Radtour.
- Malnehmen mit Kommazahlen: „Komma setzen: 15,450 = 15,45“ statt nur „15,45“ nach „15 450“.
- Funktionswerte: kein „1 · x²“ mehr. Steigung, Tangente und Integral: keine Klammern mehr um positive Zahlen
  („6 − 2“ statt „6 − (2)“). Logarithmus: kein doppelter letzter Schritt.
- Prüfung: Koordinaten und Punkte so, wie sie in der Lösung stehen, werden angenommen (P'(2 | −3), S(−3 | 6),
  M = (1; 2; 3)), beim Ordnen auch „−7 < −2 < 4“. Terme mit hochgestellten Zahlen wie x⁷ oder x¹², mit x^(7) und mit
  Namen davor („u = 2x + 20“) werden gelesen.
- Neuer Test `tests/test_aufgaben_check.py` prüft das alles bei jedem Lauf.

## 0.6.4
- Vollständiger Rechenweg beim schriftlichen Malnehmen: Jede Ziffer jeder Teilzeile ist ein eigener Schritt mit
  Merkzahl („2 · 4 = 8, dazu die gemerkte 1 = 9“), danach wird Spalte für Spalte mit Übertrag addiert.
- Vollständiger Rechenweg beim schriftlichen Teilen: jede Runde mit den vier Schritten Teilen, Malnehmen, Abziehen,
  Herunterholen.
- Das Kästchenraster wächst beim Durchklicken Ziffer für Ziffer. Die Ziffern, mit denen gerade gerechnet wird, sind
  blau umrandet, die neu geschriebene Ziffer ist gelb. Die Liste der Schritte bleibt beim aktuellen Schritt.
- Vollständiger Rechenweg bei Brüchen und gemischten Zahlen: Umwandeln (Ganze in Bruchteile und zurück, mit
  Probe), gemeinsamen Nenner über Vielfache finden, beide Brüche erweitern, rechnen, mit Teilerlisten kürzen
  (große Zahlen Schritt für Schritt), Kehrwert beim Teilen, Ergebnis auch als gemischte Zahl.
- Vor dem letzten Versuch endet der Rechenweg genau vor dem Schritt, der das Ergebnis verrät (neues Feld `reveal`).
  Aufgaben aus älteren Versionen werden wie bisher angezeigt.
- Die Versionsnummer steht klein ganz unten auf jeder Seite (Kind und Eltern).
- Textmarker bei Sachaufgaben und längeren Texten: Wörter antippen oder darüberwischen, in Gelb, Grün oder Blau,
  mit Radierer. Die Markierungen bleiben auf dem Gerät gespeichert, auch nach dem Neuladen.

## 0.6.3
- Abzeichen, die nach einem Update rückwirkend vergeben werden, lösen kein Home-Assistant-Ereignis mehr aus
  (sonst kämen viele Benachrichtigungen auf einmal).
- Dokumentation: häufige Fragen und geplante Funktionen in der README, Ablauf eines Tages und „Neu anfangen“ in der
  App-Dokumentation, Bildhilfen und Abzeichen in docs/erweitern.md, zwei neue Beispiel-Automationen
  (neues Abzeichen, „Hatten wir noch nicht“).

## 0.6.2
- Einstufungstest: „Hatten wir noch nicht“ geht ohne Begrenzung. Ist nichts mehr übrig, fällt die Aufgabe weg und die
  Einstufung wird kürzer. Im Tagestraining bleibt es bei höchstens 3 pro Serie.

## 0.6.1
- Elternbereich → Einstellungen → „Neu anfangen“: löscht den Lernverlauf (Übungen, Ergebnisse, Stufen, Fehlerheft,
  Blitzrunden, Wochenberichte) und startet mit dem Einstufungstest. Themen, Einstellungen, Wochenpläne, Schulnoten und
  Protokoll bleiben, Sterne, Belohnungen und Abzeichen wahlweise auch. Vorher wird automatisch gesichert.

## 0.6.0
- Fehlerheft: Was beim ersten Versuch nicht geklappt hat, kommt drei Tage später mit neuen Zahlen im Tagestraining
  wieder (bis zu 3 pro Tag, einstellbar 0 bis 5, ersetzt normale Aufgaben). Klappt es, ist es ausgebügelt; nach drei
  Fehlversuchen gibt die App die Aufgabe auf. Das Kind sieht „Aus deinem Fehlerheft“, die Eltern eine Übersicht.
- Abzeichen: 15 Abzeichen mit eigener Grafik (erster Stern, Serien, volle Woche, fehlerfrei, Fehlerheft, Blitzrunde …)
  und „Profi“ je Thema. Neue Abzeichen erscheinen auf der Startseite und nach der Serie, alle unter „Meine Sterne“.
  Abzeichen ändern nichts an Sternen und Belohnungen. Home-Assistant-Ereignis `…_abzeichen`.
- Bildhilfen: Zum Hinweis gibt es bei Brüchen Kreise und Streifen, beim Einmaleins ein Punktefeld und bei negativen
  Zahlen einen Zahlenstrahl (Koordinatensystem als Vorlage vorhanden).
- Schulnoten: Neuer Elternbereich „Schulnoten“. Noten aus Tests eintragen, die App vergleicht sie mit dem Lernstand der
  14 Tage davor in denselben Themen.

## 0.5.5
- Sicherheit: Eltern und Kind werden nur noch über die Benutzer-ID erkannt, nicht mehr über Benutzer- oder Anzeigenamen.
  Wer in der Konfiguration Namen eingetragen hat, muss sie durch die 32-stellige ID ersetzen (steht auch auf der
  Startseite der App). Namen werden ignoriert und im Protokoll der App gemeldet.
- Antwortprüfung: „1.200“ mit Tausenderpunkt gilt als 1200 (der Punkt als Komma bleibt erlaubt), Antworten wie „(−3)“
  und „12,50 €“ oder „8 cm“ werden gelesen.
- Eine Serie, die vor Mitternacht begonnen wurde, kann bis 1 Uhr fertig gemacht werden und zählt für den Vortag.
- Elternbereich: Datum in Ortszeit (kurz nach Mitternacht nicht mehr der Vortag), Wochentabelle passt auf das
  iPad hochkant, Protokoll in verständlichen Worten und ohne Übungsstarts des Kindes (zuschaltbar), Wochenplan zeigt
  für vergangene Tage die tatsächlich geübten Aufgaben, kein doppelter Wochentag mehr.
- „Mein Fortschritt“ beginnt mit der ersten Übungswoche statt mit leeren Wochen; Zifferntastatur auf dem iPad breiter.
- Aufgaben: „mit einer Null“ statt „mit 1 Nullen“, kein „Erweitern mit 1“, „Kürzen mit 1“ oder „Teilen durch 1“,
  keine zu leichten Aufgaben wie „· 1“, „0,7 : 0,7“ oder „kostet 1 €“, keine sichtbare 1 vor dem x beim Einsetzen.
- Oberstufe: Hochzahlen hochgestellt statt mit ^, Brüche als echte Brüche, Minuszeichen statt Bindestrich,
  Scheitelpunkt ohne überflüssige Klammer, Grad ohne Leerzeichen (60,0°).

## 0.5.4
- Lösungsweg vor dem letzten Versuch ohne Ergebnis: Der Rechenweg endet vor dem letzten Schritt, beim schriftlichen
  Malnehmen vor dem Addieren der Zeilen, beim Teilen vor der letzten Ergebnisziffer. Das Ergebnis erscheint erst,
  wenn die Aufgabe fertig ist. So kann das Kind die Lösung nicht einfach abtippen.

## 0.5.3
- Rechenwege: Negative Zahlen stehen nach Mal- und Geteiltzeichen in Klammern („4 · (−1)“ statt „4 · −1“), auch bei
  linearen Funktionen, Scheitelpunkt und Skalarprodukt. Keine „1x“, „+ 0“ oder überflüssiges „: 1“ mehr in den Schritten.
- Brüche: Satzzeichen und Vorzeichen bleiben beim Bruch, ein „?“ rutscht nicht mehr allein in die nächste Zeile.
- Fortschrittsbalken bricht auf dem Handy bei 20 Aufgaben nicht mehr in eine zweite Zeile um.
- „Mein Fortschritt“: Tage vor dem ersten Üben gelten nicht mehr als verpasst; Legende ordentlich ausgerichtet.
- Elternbereich: Wochenwechsel kompakt in einer Zeile, Wochenvorschau nach Themen gegliedert, Protokoll mit deutschen
  Bezeichnungen und kurzem Datum, Dateiauswahl für die Wiederherstellung als deutscher Knopf.

## 0.5.2
- „Schritt für Schritt“ zum Durchklicken: Mit „Nächster Schritt“ erscheint ein Schritt nach dem anderen, das Kästchenraster
  wächst dabei Zeile für Zeile und die Ergebnisziffern beim Teilen kommen nach und nach. „Zurück“ und „Alles zeigen“ gibt es auch.

## 0.5.1
- Schriftliches Malnehmen und Teilen zeigen den Rechenweg jetzt wie im Rechenheft: Kästchenraster mit Strichen,
  Überträgen und kurzen Notizen, darunter jeder Schritt einzeln (Ziffer für Ziffer mit „merke“, Abziehen und Herunterholen).
- Schriftliches Malnehmen folgt der in Deutschland üblichen Reihenfolge: mit der ersten Ziffer des zweiten Faktors beginnen.

## 0.5.0
- Neue Themen: Teilbarkeit (Teiler, ggT, kgV) und Flächen und Volumen (Rechteck, Dreieck, Parallelogramm, Quader) für Klasse 5–6,
  Zuordnungen (proportional, antiproportional, Wertetabellen) und rationale Zahlen (Vorzeichenregeln) für Klasse 7. 91 Aufgabentypen in 23 Themen.
- Terme und lineare Gleichungen beginnen ab Klasse 7, binomische Formeln erst ab Klasse 8.
- Klassenwahl mit „Stoff der Vorklasse wiederholen“: Die Themen der Vorklasse kommen mit halbem Gewicht dazu.
- Knopf „Hatten wir noch nicht“ für das Kind: Die Aufgabe wird durch eine andere ersetzt und zählt nicht (höchstens 3-mal pro Serie).
  Das Unterthema pausiert, bis die Eltern es in der Übersicht wieder freigeben. Ereignis `mathewelt_nicht_im_unterricht`.

## 0.4.2
- Fehler behoben: Wenn die Eltern am selben Tag eine neue Einstufung auslösen, startet jetzt ein neuer Test statt des alten, schon fertigen.

## 0.4.1
- Elternbereich: Jede Serie zeigt die Bearbeitungszeit und von wann bis wann gerechnet wurde, jede Aufgabe ihre eigene Zeit.
  Lücken über 10 Minuten zählen als Pause und nicht mit. Die Zeiten werden aus den gespeicherten Antwortzeitpunkten berechnet,
  gelten also auch für ältere Serien.

## 0.4.0
- Klasse 11 und 12: Exponentialfunktion und Logarithmus, Differentialrechnung (Ableitung, Tangente,
  Extrem- und Wendestellen), Vektoren, Wahrscheinlichkeitsrechnung, Integralrechnung (19 neue Aufgabentypen, insgesamt 80).
- Stammfunktionen werden mit beliebiger Konstante akzeptiert (auch mit „+ C“).
- Klassenwahl im Elternbereich jetzt von 5 bis 12.
- Elternbereich: Beim Einstufungstest steht pro Thema, wie viele Aufgaben im Erstversuch richtig waren und welche Stufe daraus wurde.
  In jeder Serie sieht man zusätzlich, wie viele Hinweise gezeigt wurden.

## 0.3.0
- Neue Themen für Klasse 7 bis 10: Prozentrechnung, Terme, lineare Gleichungen, lineare Funktionen,
  Kreis und Zylinder, Potenzen und Wurzeln, Satz des Pythagoras, quadratische Gleichungen und Funktionen,
  Trigonometrie, exponentielles Wachstum (38 neue Aufgabentypen, insgesamt 61).
- Eltern wählen im Elternbereich die Klasse des Kindes. Dann sind genau die passenden Themen aktiv.
- Neue Antwortarten mit exakter Prüfung: Terme (z. B. 3x² − 2x + 1), mehrere Lösungen (3; −2), gerundete Ergebnisse.
- Eigenes Tastenfeld für Terme mit x, Hochzahl und Klammern.
- Neues Logo, auch als Favicon, Homescreen-Symbol und in der Kopfzeile.

## 0.2.2
- Bessere Darstellung auf dem Smartphone: Lernen, Blitzrunde und Elternbereich.

## 0.2.1
- Erste öffentliche Version: keine vorbelegten Konten, Einrichtungshilfe beim ersten Öffnen.
- Belohnungsname im Elternbereich einstellbar.
- Ferien- und Arbeitstag-Sensoren sind leer und werden bei Bedarf im Elternbereich eingetragen.
