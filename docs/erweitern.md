# Neue Aufgabentypen und Themen

## Thema ohne Programmierung
Elternbereich → Themen → „Neues Thema“. Ein neues Thema bzw. Unterthema wird erst in Übungen genutzt,
wenn ihm ein geprüfter Aufgabentyp zugeordnet ist. Sonst steht dort „noch nicht unterstützt“.

## Neuer Aufgabentyp (Code)
1. In `mathewelt/backend/mathewelt/mathcore/` eine Funktion mit `@generator("thema.name", topic, subtopic, titel, beschreibung)` anlegen.
   Sie bekommt `rng` und `level` (1–3) und gibt mit `number_task`, `remainder_task` oder `compare_task` eine Aufgabe zurück:
   Text (Brüche als `{{f:3/4}}`, gemischte Zahlen als `{{m:1 1/2}}`), richtige Antwort, Hinweise, Rechenweg, Signatur (gegen Wiederholungen) und `expr` (unabhängige Probe).
2. Beim Start prüft der Selbsttest jeden Typ mehrfach: Die Beispielantwort muss akzeptiert werden und `expr` muss denselben Wert ergeben. Ein fehlerhafter Typ wird deaktiviert und im Log genannt.
3. Neue Typen werden nie automatisch aktiviert. Sie erscheinen im Elternbereich ausgeschaltet.
4. Tests laufen lassen: `python -m pytest -q tests`.

Antwortformen: `any`, `reduced` (gekürzt), `mixed`, `improper`, `decimal`, `integer`, `den:N` (bestimmter Nenner), Division mit Rest, Vergleich (<, >, =).

Ab Klasse 8 gibt es zusätzlich (in `mathcore/build.py`):
- `expr_task`: Antwort ist ein Term. Geprüft wird exakt als Polynom; `form` = `any`, `simplified` (zusammengefasst, ohne Klammern) oder `factored` (als Produkt mit Klammer).
- `set_task`: mehrere Zahlen, getrennt durch `;`. Mit `ordered=True` zählt die Reihenfolge (z. B. Scheitelpunkt x; y).
- `rounded_task`: gerundetes Ergebnis (π, Wurzeln, sin/cos/tan). Richtig ist jede Antwort mit höchstens so vielen Nachkommastellen, die höchstens eine halbe Einheit der letzten Stelle vom exakten Wert abweicht.

Neue Themen kommen in `TOPICS` in `mathcore/registry.py`, mit Klassenbereich (von, bis). Die Klassenwahl im Elternbereich nutzt diesen Bereich.
