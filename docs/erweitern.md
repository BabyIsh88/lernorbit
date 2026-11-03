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
