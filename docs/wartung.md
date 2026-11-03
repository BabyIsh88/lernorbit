# Wartung, Sicherung, Wiederherstellung

## Daten
Alles liegt in `/data` der App: `mathewelt.sqlite` (SQLite, WAL) und `backups/`.
`/data` ist Teil jeder Home-Assistant-Sicherung (lokal und Nabu Casa).

## Sicherungen
- **Automatisch:** jede Nacht um 02:00 eine Kopie in `/data/backups/`, die letzten 30 werden behalten.
- **Mit HA:** die tägliche HA-Sicherung enthält die App inklusive Daten (`backup: hot`).
- **Von Hand:** Elternbereich → Einstellungen → „Sicherung herunterladen“ lädt eine `.sqlite`-Datei herunter.

## Wiederherstellen
- Elternbereich → Einstellungen → Datei wählen → „Wiederherstellen“: Die Datei wird geprüft (Integrität, Tabellen). Vorher legt die App selbst eine Sicherung des aktuellen Stands an.
- Alternativ die App aus einer HA-Sicherung wiederherstellen (Einstellungen → System → Sicherungen → Sicherung → nur „Mathewelt“ auswählen).

## Rollen
Eltern und Kind stehen in der App-Konfiguration (`parent_users`, `child_user`). Wer dort nicht steht, bekommt keinen Zugriff.
Die Rolle wird bei jeder Anfrage auf dem Server geprüft. Kopfzeilen werden nur vom Ingress-Proxy des Supervisors (172.30.32.2) angenommen.
Es gibt keinen offenen Port, keine PIN und kein gespeichertes Token. Für HA nutzt die App das vom Supervisor gesetzte `SUPERVISOR_TOKEN`.

## Protokolle
Einstellungen → Apps → Mathewelt → Protokoll. Änderungen durch Eltern stehen zusätzlich im Elternbereich unter Themen → Änderungsverlauf bzw. unter Einstellungen → „Protokoll der Elternänderungen“.

## Update
Neue Version auf GitHub hochladen und dabei `version` in `mathewelt/config.yaml` erhöhen. In HA unter Apps → App-Store → ⋮ → „Nach Updates suchen“, dann bei der Mathewelt „Aktualisieren“. Die Datenbank wird beim Start automatisch ergänzt; vorhandene Daten bleiben.
