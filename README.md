# Mathewelt für Home Assistant

Mathe-Training für ein Kind der Klassen 5–7 als Home-Assistant-App (früher „Add-on“).
Das Kind lernt auf dem Tablet in der Home-Assistant-App, die Eltern steuern alles im Elternbereich derselben App.
Alles läuft lokal, ohne Cloud-Dienst, ohne eigenes Passwort und ohne offenen Port.

## Was die App macht

| Bereich | Regel |
|---|---|
| Mo–Do | Tagestraining mit 15 Aufgaben, Stern ab 12 richtigen |
| Freitag | Lernzielkontrolle mit 20 Aufgaben zu den Wochenthemen, Stern ab 16, Lernstandsstufe |
| Sa/So | lernfrei; Ferien und Feiertage optional über HA-Sensoren |
| Sterne | 5 Sterne = Belohnungstag (Name einstellbar). Nur Eltern genehmigen (Sa/So) und lösen ein (−5 Sterne). Es wird nichts automatisch freigeschaltet. |
| Einstufung | 12 Aufgaben ohne Stern beim ersten Start, setzt die Startschwierigkeit |
| Aufgaben | 23 Aufgabentypen: Multiplikation, Division, Bruchrechnung, je 3 Stufen |
| Prüfung | exakt und deterministisch (Brüche, gemischte Zahlen, Dezimalzahlen mit Komma), mit Fehlerdiagnose, keine KI-Bewertung |
| Hilfe | bis 3 Versuche, Hinweis nach dem 1. Fehler, Rechenweg nach dem 2., Nachbearbeitung am selben Tag |
| Anpassung | Stufe steigt bei ≥ 85 %, sinkt bei ≤ 40 %; automatischer Wochenplan nach Übungsbedarf (abschaltbar) |
| Blitzrunde | freiwilliges Einmaleins auf Zeit, ohne Sterne |
| Elternbereich | Übersicht, Ergebnisse, Themen (Gewicht, Anzahl, Schwierigkeit), Wochenplan, Sterne & Belohnungen, Wochenberichte, Einstellungen, Sicherung/Wiederherstellung |

## Installation in Home Assistant

Voraussetzung: Home Assistant OS oder Supervised (dort gibt es den Bereich **Apps**), Prozessor amd64 oder aarch64.

1. **Einstellungen → Apps → App-Store** öffnen.
2. Oben rechts **⋮ → Repositories**, die Adresse dieses Repositorys einfügen
   (`https://github.com/BabyIsh88/mathewelt`) und **Hinzufügen**.
3. Liste neu laden (⋮ → Nach Updates suchen). Die **Mathewelt** erscheint unten in einem eigenen Abschnitt.
4. **Installieren**. Home Assistant baut die App dabei selbst; auf kleinen Geräten dauert das einige Minuten.
5. **In Seitenleiste anzeigen** einschalten und **Starten**.
6. Einrichtung wie unten beschrieben.

### Einrichtung (einmalig)

Frisch installiert ist niemand eingetragen, deshalb hat zunächst niemand Zugriff. Die App zeigt dann eine Einrichtungshilfe mit dem Benutzernamen des eigenen Kontos.

1. Das Kind braucht ein eigenes Home-Assistant-Konto, das **kein Administrator** ist (Einstellungen → Personen → Benutzer).
2. Einstellungen → Apps → Mathewelt → **Konfiguration**:
   - `parent_users`: ein oder mehrere Eltern (Benutzername, Anzeigename oder Benutzer-ID)
   - `child_user`: das Konto des Kindes
3. Speichern, App **neu starten**, Mathewelt neu öffnen.
4. Im Elternbereich unter **Einstellungen** optional: Namen für die Anrede, Name der Belohnung, Ferien- und Feiertagssensoren.

Optionale Beispiele für Benachrichtigungen und eine Dashboard-Kachel liegen in [`examples/`](examples/).

## Sicherheit

- Die Rolle (Eltern oder Kind) prüft der Server bei jeder Anfrage. Das Ausblenden von Knöpfen ist nicht der Schutz.
- Benutzerangaben werden nur vom Ingress-Proxy des Supervisors angenommen. Kein offener Port, keine PIN, kein gespeichertes Token.
- Für Home Assistant nutzt die App nur das vom Supervisor gesetzte `SUPERVISOR_TOKEN`.
- Das Konto des Kindes darf kein Administrator sein, sonst könnte es die App-Konfiguration ändern.

## Daten und Sicherung

`/data/mathewelt.sqlite` in der App, jede Nacht eine Kopie in `/data/backups/` (30 Tage). Die App ist Teil jeder HA-Sicherung.
Im Elternbereich gibt es zusätzlich „Sicherung herunterladen“ und „Wiederherstellen“. Mehr in [docs/wartung.md](docs/wartung.md).

## Sensoren und Ereignisse

- `sensor.mathewelt_heute`: lernfrei, offen, einstufung, in_arbeit, geschafft, nicht_geschafft
- `sensor.mathewelt_sterne`: Sterne gesamt; Attribute fortschritt, ziel, genehmigt
- Ereignisse: `mathewelt_serie_abgeschlossen`, `mathewelt_belohnung_verdient`, `mathewelt_belohnung_genehmigt`, `mathewelt_wochenbericht`

## Ordner

```
repository.yaml              macht dieses Repo zu einem HA-App-Repository
mathewelt/                   die App: config.yaml, Dockerfile, run.sh, DOCS.md
mathewelt/backend/mathewelt/ Server (FastAPI) und Rechenkern (mathcore/)
mathewelt/frontend/          Oberfläche (ohne Build-Schritt, ES-Module)
tests/                       pytest
examples/                    Beispiel-Automationen und Dashboard-Kachel
tools/demo_data.py           Beispielwoche für die lokale Vorschau
docs/                        Wartung, neue Aufgabentypen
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
