# Neue Aufgabentypen und Themen

## Aufgabenpaket für ein Fach (Biologie, Geografie, …)
Die Fächer außer Mathe holen ihre Aufgaben aus geprüften Paketen in `mathewelt/backend/mathewelt/packs/<fach>.json`
(Beispiel: `biologie.json`, erzeugt mit `tools/gen_biologie.py`). Ein Paket hat `subject`, `version`, `topics`
(`id`, `name`, `grade`, optional `sensitive` und `note`) und `tasks`. Jede Aufgabe hat `id`, `topic`, `format`, `q`,
`explain` und optional `hint`, je nach Format:

| Format | Felder |
|---|---|
| `mc` | `options`, `answer` (Index) |
| `multi` | `options`, `answer` (Liste von Indizes) |
| `tf` | `answer` (true/false) |
| `short` | `answers` (erlaubte Schreibweisen; `"strict": true` schaltet die Tippfehler-Toleranz ab, `"exact": true` zählt zusätzlich Groß- und Kleinschreibung und ß, gut für Rechtschreibung). Beginnt eine Antwort mit einer Zahl („2,7 g/cm³“), wird genau verglichen: 2,7 = 2.7 = 2,70, die Einheit darf fehlen, aber nicht falsch sein, und es gibt nie eine Tippfehler-Toleranz |
| `cloze` | `q` mit `___` je Lücke, `gaps` (je Lücke erlaubte Schreibweisen), optional `"exact": true` wie bei `short` |
| `match` | `pairs` ([[links, rechts], …], rechte Seiten verschieden), optional `distractors` |
| `order` | `items` in richtiger Reihenfolge |
| `image` | `image` (Datei in `frontend/bilder/` ohne .svg), `regions` (Kennung → Name), `answer` (Kennung) |
| `free` | `model` (Musterlösung), `criteria` (Prüfpunkte für die Eltern) |

Beim Start wird das Paket geprüft (`katalog.validate_pack`) und übernommen; Freigaben und Sperren der Eltern bleiben.
Aufgaben, die aus dem Paket verschwinden, werden nicht mehr gestellt. In SVG-Bildern trägt jedes antippbare Teil
`data-region="<kennung>"`; `tests/test_katalog.py` prüft, dass jede Kennung im Bild vorkommt. Auch `mc`, `tf` und
die anderen Formate können mit `image` ein Bild zeigen (zum Beispiel ein Klimadiagramm).

Bilder und Karten tragen keine `<title>` und keine Namen, sonst könnte man die Lösung ablesen. Felder mit Rahmen
(Diagramme A/B/C) bekommen `class="panel"` und ihr Rahmen `class="frame"`, dann wird beim Antippen nur der Rahmen
markiert. Dateien, die mit `karte_` beginnen, zeigt die App als Karte: Fläche einfärben statt Rand, mit Vergrößern.

Geografie: `tools/gen_karten.mjs` baut die Karten aus Natural Earth (Anleitung im Kopf der Datei, braucht Node und
einige npm-Pakete) und schreibt die deutschen Staatennamen nach `tools/karten_regionen.json`.
`tools/gen_geo_bilder.py` zeichnet Klimadiagramme, Bevölkerungsdiagramme und Schemabilder, `tools/gen_geografie.py`
erzeugt das Paket. `tests/test_geografie.py` prüft, dass jede Kartenaufgabe zu ihrer Karte passt.

Physik: `tools/gen_physik_bilder.py` zeichnet Schaltzeichen, Schaltungen, Optik- und Astronomiebilder,
`tools/gen_physik.py` erzeugt das Paket (Rechenaufgaben mit `calc(...)`).

Alle Generatoren haben `more(<thema>)`: Neue Aufgaben für ein bestehendes Thema kommen am Ende der Datei nach
`more(...)`, dann laufen die Nummern weiter und die alten Kennungen bleiben gleich. Ziel sind mindestens 24 Aufgaben je
Thema. Die App wählt zuerst nie gesehene, dann am längsten nicht gesehene Aufgaben (`katalog._pick`); mit 24 Aufgaben
je Thema wiederholt sich bei zwei Themen und drei Serien zu fünf Aufgaben pro Woche drei Wochen lang nichts.

Chemie: `tools/gen_chemie_bilder.py` zeichnet Laborgeräte, Gasbrenner, Trennverfahren, Schalenmodell, Periodensystem,
pH-Skala und Energiediagramme. `tools/gen_chemie.py` erzeugt das Paket; `formula(...)` legt Formel-Antworten an, bei
denen H₂O und H2O beide zählen.

Deutsch: `tools/gen_deutsch.py` erzeugt das Paket. Jede Aufgabe kann ein Feld `text` haben, einen Lesetext, der in
einem Kasten über der Frage steht. `spell(...)` und `cloze(..., exact=True)` legen Rechtschreibaufgaben an, bei denen
Groß- und Kleinschreibung zählen und es keine Tippfehler-Toleranz gibt. Alle Lesetexte sind selbst geschrieben.

Fehlerheft und „Hatten wir noch nicht“ gelten für jedes Paket ohne zusätzliche Felder. Das Fehlerheft (`lw_review`)
und die Meldungen (`lw_not_taught`) merken sich die Aufgaben-`id`. Ändere eine Aufgabe deshalb unter derselben
Kennung und lege neue Aufgaben mit neuen Kennungen an. Fällt eine Aufgabe aus dem Paket, wird sie auch aus dem
Fehlerheft nicht mehr gestellt. Ein pausiertes Thema (`subject_topics.paused`) bleibt eingeschaltet, liefert aber
keine Aufgaben, bis die Eltern es wieder freigeben.

## Neues Fach (ab 0.1.44)

1. In `mathewelt/backend/mathewelt/subjects.py` in `SUBJECTS` eintragen (Kennung, Name, Farbe, Symbol, aus, Sortierung) und in
   `GRADES` die Klassenstufen am Gymnasium. Bestehende Datenbanken bekommen das Fach beim nächsten Start (ausgeschaltet).
2. Paket mit `tools/gen_<fach>.py` erzeugen (Aufbau wie `tools/gen_englisch.py`), mindestens 48 Aufgaben je Thema.
3. `packs/klassenbuch/<fach>.json` mit `subject_words` (Teilwörter des EduPage-Fachnamens), `grades` und `keywords` je Thema.
4. Symbol in `frontend/icons.js`, Emoji in `frontend/lernwelt.js`, Abzeichen-Stil in `badges.SUBJECT_STYLE`.

Weitere Felder in `packs/klassenbuch/<fach>.json` (ab 0.1.53): `review` (`words`, `topics`) ordnet eine allgemeine
Wiederholung wie „Repaso“ mehreren Grundlagenthemen zu, `anywhere` nennt eindeutige Wörter, die auch dann zu diesem
Fach zählen, wenn die Stunde unter einem anderen Fach eingetragen ist. Einträge ohne Aufgaben (Tests,
Organisatorisches) stehen in `klassenbuch.TEST_RE`, `ORGA_WORDS` und `ORGA_SOFT`. `tools/gen_schulstoff_bilder.py`
zeichnet Notenbilder (`noten_…`), Szenen (`szene_…`), Einzeller und Ordnerbäume.

## Zufallsaufgaben in den Katalogfächern (ab 0.1.43)

`mathewelt/backend/mathewelt/katgen.py` enthält Generatoren, die bei jedem Stellen eine normale Katalogaufgabe
(`mc`, `short`, `cloze`, `tf`) mit neuen Werten bauen. Ein Generator ist eine Funktion mit dem Dekorator
`@gen("<fach>.<name>", "<fach>", "Titel")`, bekommt ein `random.Random` und gibt ein Aufgaben-Wörterbuch ohne `id` und
`topic` zurück. Hilfen: `calc(frage, wert, einheit, erklärung, tipp, nd)` für Rechenaufgaben (Zahl genau, Einheit darf
fehlen), `mc(frage, richtig, falsch, erklärung, tipp)`, `de()` für deutsche Zahlen. Rechne mit `Fraction`/`Decimal`,
damit die erlaubte Antwort exakt stimmt. Das Thema steht in `TOPICS`. Beim Start kommen alle Generatoren als Aufgaben
`gen.<kennung>` mit Format `gen` in `task_bank`; `katalog.start` erzeugt die Aufgabe und speichert sie in
`lw_tasks.gen`, alle Abfragen lesen Format und Daten von dort (`katalog.EFF`). `tests/test_katgen.py` erzeugt jeden
Generator 200-mal und prüft Paketregeln, eindeutige Auswahlantworten und dass die Musterlösung als richtig erkannt wird.

## Thema ohne Programmierung
Elternbereich → Planen → Mathe-Themen → „Neues Thema“. Ein neues Thema bzw. Unterthema wird erst in Übungen genutzt,
wenn ihm ein geprüfter Aufgabentyp zugeordnet ist. Sonst steht dort „noch nicht unterstützt“.

## Neuer Aufgabentyp (Code)
1. In `mathewelt/backend/mathewelt/mathcore/` eine Funktion mit `@generator("thema.name", topic, subtopic, titel, beschreibung)` anlegen.
   Sie bekommt `rng` und `level` (1–3) und gibt mit `number_task`, `remainder_task` oder `compare_task` eine Aufgabe zurück:
   Text (Brüche als `{{f:3/4}}`, gemischte Zahlen als `{{m:1 1/2}}`), richtige Antwort, Hinweise, Rechenweg, Signatur (gegen Wiederholungen) und `expr` (unabhängige Probe).
2. Beim Start prüft der Selbsttest jeden Typ mehrfach: Die Beispielantwort muss akzeptiert werden und `expr` muss denselben Wert ergeben. Ein fehlerhafter Typ wird deaktiviert und im Log genannt.
3. Neue Typen werden nie automatisch aktiviert. Sie erscheinen im Elternbereich ausgeschaltet.
4. Tests laufen lassen: `python -m pytest -q tests`.
5. `tests/test_aufgaben_check.py` erzeugt viele Aufgaben aller Typen und sucht typische Fehler, die der Selbsttest nicht
   sieht: Einzahl/Mehrzahl („1 Flaschen“), Geld ohne Cent, Klammern um positive Zahlen, Beispiele, die die Lösung
   verraten, und Näherungswerte im Rechenweg, die beim Runden zur falschen Lösung führen.

Tipps für Texte und Rechenwege:
- Geldbeträge mit `eur(x)` schreiben (3,60), negative Zahlen mit `paren(x)` bzw. `pfm(x)` in Klammern.
- Näherungswerte im Rechenweg mit `approx(x, stellen)` (build.py) oder `approx_text` (numbers.py): mindestens zwei
  Stellen mehr als die Lösung, damit man beim Abschreiben richtig rundet. Wenn möglich exakt mit `Fraction` rechnen
  und den Bruch an `rounded_task` geben.
- Teilrechnungen in derselben Reihenfolge wie die Aufgabe schreiben.
- Typische Fehler als `misconceptions` an die Antwort hängen: `[{"value": "16x+9", "code": "first_only", "hint": "…"}]`
  (bei Zahlen über `number_task(..., misconceptions=…)`, bei Termen direkt in `task.answer`). Trifft eine Antwort
  genau diesen Wert, sieht das Kind den Hinweis und die Eltern sehen den Fehler unter „Fehlerarten“. Für neue Codes
  einen Text in `ERROR_LABELS` und einen Tipp in `ERROR_TIPS` (service.py) eintragen.

Antwortformen: `any`, `reduced` (gekürzt), `mixed`, `improper`, `decimal`, `integer`, `den:N` (bestimmter Nenner), Division mit Rest, Vergleich (<, >, =).

Ab Klasse 8 gibt es zusätzlich (in `mathcore/build.py`):
- `expr_task`: Antwort ist ein Term. Geprüft wird exakt als Polynom; `form` = `any`, `simplified` (zusammengefasst, ohne Klammern) oder `factored` (als Produkt mit Klammer).
- `set_task`: mehrere Zahlen, getrennt durch `;`. Mit `ordered=True` zählt die Reihenfolge (z. B. Scheitelpunkt x; y).
- `rounded_task`: gerundetes Ergebnis (π, Wurzeln, sin/cos/tan). Richtig ist jede Antwort mit höchstens so vielen Nachkommastellen, die höchstens eine halbe Einheit der letzten Stelle vom exakten Wert abweicht.

Zum Ziehen und Setzen (ab 0.1.37, Beispiele in `mathcore/gen_board.py`): `task.input` = `numberline`, `points` oder
`angle`, dazu `task.board` mit der Zeichnung (`kind` = `numberline`, `coord`, `angle`, `angle_draw`) und
`task.answer` mit `type`:
- `numberline`: `value`, `min`, `step`, `ticks`; das Kind schickt `{"tick": n}`.
- `points`: `points` = `{"A'": [x, y]}`; das Kind schickt `{"points": {...}}`. Erkennt `xy_swapped`, `sign`, `partly`.
- `angle`: `value`, `tol` und `near` (z. B. `wrong_scale` = 180° − Winkel); das Kind schickt `{"deg": d}`.
- Zahlen mit Toleranz: bei `type: number` `tol` setzen (z. B. Winkel messen auf 2° genau), `near` wie oben.
- Gleichungswaage (ab 0.1.55, `mathcore/gen_waage.py`, `frontend/waage.js`): `board` mit `kind` = `scale` und
  `left`/`right` = `{"x": Pakete, "n": Kugeln}`. `task.input` bleibt `number`, geprüft wird die eingetragene Zahl. Die
  Schritte kommen über `with_lines` als Rechenweg mit.
Die Lösung (`board_solution`) bekommt das Kind erst, wenn die Aufgabe fertig ist.

## Rechenweg
Jeder Schritt ist ein Text in `steps`. Beginnt er mit drei Leerzeichen, ist er ein Teilschritt und wird eingerückt.
Das Kind klickt sich Schritt für Schritt durch. `reveal` (Index des ersten Schritts, der das Ergebnis verrät) sorgt dafür,
dass der Weg vor dem letzten Versuch genau davor endet. Ohne `reveal` wird nur der letzte Schritt zurückgehalten.

- Brüche: `mathcore/fracsteps.py` mit `Way()` und den Bausteinen `mixed_to_improper`, `improper_to_mixed`,
  `common_denominator`, `expand`, `reduce` (Teilerlisten, große Zahlen schrittweise) und `finish`. `way.result_here()`
  vor dem verratenden Schritt aufrufen, am Ende `way.apply(task)`.
- Schriftlich: `mathcore/written.py` (`written_mult`, `written_div`) liefert Raster und Schritte. Im Raster steht pro
  Kästchen, in welchem Schritt die Ziffer geschrieben wird (`at`), pro Schritt die Kästchen, mit denen gerechnet wird
  (`focus`), und `reveal`. Das Frontend (`writtenGrid` in `frontend/core.js`) baut daraus das wachsende Raster.

## Rechenweg selbst eintippen (ab 0.1.54)
`with_lines(task, start)` (build.py) bietet bei Termen und linearen Gleichungen das Eintippen Zeile für Zeile an.
`start` ist die Ausgangszeile, z. B. `with_lines(expr_task(...), "3(x+2)-x")` oder `"4(x+3)=3x+11"`. Geprüft wird in
`mathcore/rechenweg.py`: Terme müssen gleich bleiben, Gleichungen dieselbe Lösung behalten. `tests/test_0154.py` prüft,
dass Startzeile und Lösung jedes solchen Aufgabentyps zusammenpassen.

## Textmarker
`frontend/marker.js`. Erscheint bei Unterthemen mit „sach“ im Namen und bei Aufgabentexten ab 12 Wörtern.
Rechen-Markup wie `{{f:3/4}}` bleibt beim Markieren ein Wort. Gespeichert wird im Browser (`localStorage`) pro Aufgabe.

## Bildhilfe zu einer Aufgabe
`number_task(..., visual={...})` oder danach `task.visual = {...}`. Das Bild erscheint erst mit dem Hinweis.
- `{"kind": "bars", "bars": [{"n": 2, "d": 5, "label": "2/5"}]}`: Bruchstreifen (bis 3 Streifen)
- `{"kind": "pie", "n": 3, "d": 8}`: Bruchkreis
- `{"kind": "dots", "rows": 4, "cols": 7}`: Punktefeld (bis 12 × 12)
- `{"kind": "numberline", "min": -10, "max": 10, "points": [{"x": -3, "label": "Start"}]}`: Zahlenstrahl
- `{"kind": "coord", "min": -6, "max": 6, "points": [{"x": 2, "y": -3, "label": "P"}]}`: Koordinatensystem

Das Bild darf helfen, aber nicht die Lösung verraten. Gezeichnet wird es in `frontend/visual.js`.

## Abzeichen
Liste in `backend/mathewelt/badges.py` (`BADGES`: Name, wie man es bekommt, Symbol, Farbe). Ob ein Abzeichen verdient ist,
wird immer aus den gespeicherten Ergebnissen berechnet (`earned_codes`). Symbole stehen in `frontend/visual.js` (`ICONS`).

Neue Themen kommen in `TOPICS` in `mathcore/registry.py`, mit Klassenbereich (von, bis). Die Klassenwahl im Elternbereich nutzt diesen Bereich.
