# Mathewelt

Mathe-Training für ein Kind (Klasse 5–12) mit Sternen, Belohnungstag und Elternbereich.
Alles läuft lokal in Home Assistant, ohne Cloud und ohne eigenes Passwort.

## Einrichtung (einmalig)

Nach der Installation ist niemand eingetragen und niemand hat Zugriff.

1. Unter **Einstellungen → Personen → Benutzer** nachsehen, wie die Konten heißen.
   Das Kind braucht ein eigenes Konto, das **kein Administrator** ist.
   Tipp: Öffnet ein Konto die Mathewelt, zeigt sie Benutzername und ID dieses Kontos an.
2. Hier im Reiter **Konfiguration** eintragen:
   - `parent_users`: ein oder mehrere Eltern als Benutzer-ID (32 Zeichen, Einstellungen → Personen → Benutzer, oder auf der Startseite der App ablesen). Namen werden aus Sicherheitsgründen nicht akzeptiert
   - `child_user`: das Konto des Kindes, ebenfalls als Benutzer-ID
3. Speichern und die App **neu starten**.

Andere Konten haben keinen Zugriff. Die Rolle prüft der Server bei jeder Anfrage.

## Danach im Elternbereich
- **Einstellungen → Klasse**: Klasse des Kindes (5–12). Danach sind genau die Themen dieser Klasse aktiv.
- **Einstellungen → Namen**: So spricht die App jede Person an (Standard: Vorname aus Home Assistant).
- **Einstellungen → Belohnung**: Name der Belohnung für 5 Sterne (Standard „Belohnungstag“).
- **Einstellungen → Lernfreie Tage**: optional Ferien-Sensor und Arbeitstag-Sensor (z. B. aus der Workday-Integration).
- **Einstellungen → Fehlerheft**: wie viele Wiederholungsaufgaben pro Tagestraining (0 bis 5, Standard 3).
- **Themen**: Themen, Gewichtung, Schwierigkeit und Wochenplan.
- **Schulnoten**: Noten aus Klassenarbeiten eintragen und mit dem App-Lernstand vergleichen.

## Daten
`/data/mathewelt.sqlite`, nächtliche Kopien in `/data/backups/` (30 Tage). Teil jeder HA-Sicherung.

## In Home Assistant
- `sensor.mathewelt_heute`: lernfrei, offen, einstufung, in_arbeit, geschafft, nicht_geschafft
- `sensor.mathewelt_sterne`: Sterne gesamt, Attribute fortschritt, ziel, genehmigt
- Ereignisse: `mathewelt_serie_abgeschlossen`, `mathewelt_belohnung_verdient`, `mathewelt_belohnung_genehmigt`, `mathewelt_wochenbericht`, `mathewelt_nicht_im_unterricht`, `mathewelt_abzeichen`

Die Mathewelt schaltet nichts automatisch frei (keine Spielzeit, keine Geräte). Das machen die Eltern selbst.
