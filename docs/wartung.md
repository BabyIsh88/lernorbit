# Wartung, Sicherung, Wiederherstellung

## Daten
Alles liegt in `/data` der App: `mathewelt.sqlite` (SQLite, WAL) und `backups/`.
`/data` ist Teil jeder Home-Assistant-Sicherung (lokal und Nabu Casa).

## Sicherungen
- **Automatisch:** jede Nacht um 02:00 eine Kopie in `/data/backups/`, die letzten 30 werden behalten.
- **Mit HA:** die tägliche HA-Sicherung enthält die App inklusive Daten (`backup: hot`).
- **Von Hand:** Elternbereich → Einstellungen → „Sicherung herunterladen“ lädt eine `.sqlite`-Datei herunter.

## Wiederherstellen
- Elternbereich → Einstellungen → Datei wählen → „Wiederherstellen“: Die Datei wird geprüft (Integrität, Tabellen). Vorher legt die App selbst eine Sicherung des aktuellen Stands an. Sicherungen der Mathewelt 0.6.x werden dabei auf die Fächer umgestellt; klappt das nicht, bleibt der vorherige Stand.
- Alternativ die App aus einer HA-Sicherung wiederherstellen (Einstellungen → System → Sicherungen → Sicherung → nur „Lernwelt“ bzw. „Mathewelt“ auswählen).

## Umstieg von der Mathewelt 0.6.x auf die Lernwelt 0.1.0

Mit der Lernwelt beginnt die Versionszählung neu bei 0.1.0. Home Assistant bietet ein Update aber nur an, wenn die
neue Nummer größer ist. Der Umstieg geht deshalb einmalig über Neuinstallation und Wiederherstellen:

1. Elternbereich → Einstellungen → **Sicherung herunterladen** und die `.sqlite`-Datei aufheben.
2. Zusätzlich eine Home-Assistant-Sicherung anlegen (Einstellungen → System → Sicherungen), mit der App.
3. Benutzer-IDs aus der Konfiguration der App notieren (`parent_users`, `child_user`).
4. App **deinstallieren** (dabei wird `/data` gelöscht, deshalb Schritt 1).
5. Im App-Store nach Updates suchen, die **Lernwelt** installieren, Benutzer-IDs wieder eintragen, starten.
6. Elternbereich → Einstellungen → Datei aus Schritt 1 wählen → **Wiederherstellen**.

Beim Wiederherstellen stellt die App die Datei automatisch auf die Fächer um: Alle bisherigen Sterne, Einlösungen und
offenen Belohnungen landen unverändert im Konto **Mathematik**. Die Umstellung läuft in einem Schritt mit Prüfung
vorher und nachher (Sternestand, Fortschritt, offene Belohnungen, Anzahl der Buchungen). Weicht etwas ab, wird alles
zurückgenommen und der vorherige Stand bleibt. Der Slug `mathewelt` bleibt gleich, deshalb funktionieren Sensoren,
Ereignisse, Dashboard-Karten und Automationen weiter.

Wer lieber nichts deinstalliert, kann auch auf der Mathewelt 0.6.9 bleiben. Eine bestehende 0.6.x-Datenbank wird beim
ersten Start der 0.1.0 genauso umgestellt; vorher legt die App `/data/backups/vor-lernwelt-<Zeit>.sqlite` an.

## Neu anfangen
Elternbereich → Einstellungen → „Neu anfangen“ (zur Bestätigung NEU eingeben). Gelöscht werden Übungen, Ergebnisse,
Stufen, Fehlerheft, Blitzrunden und Wochenberichte, wahlweise auch Mathesterne, Mathe-Belohnungen und Abzeichen.
Sterne und Belohnungen anderer Fächer bleiben immer.
Themen, Einstellungen, Namen, Wochenpläne, lernfreie Tage, „Hatten wir noch nicht“, Schulnoten und das Protokoll bleiben.
Vorher entsteht `/data/backups/vor-neuanfang-<Zeit>.sqlite`. Mit dieser Datei lässt sich der alte Stand über
„Wiederherstellen“ zurückholen (Datei vorher z. B. per Samba oder Studio Code Server aus dem App-Ordner holen).

## Rollen
Eltern und Kind stehen in der App-Konfiguration (`parent_users`, `child_user`). Wer dort nicht steht, bekommt keinen Zugriff.
Die Rolle wird bei jeder Anfrage auf dem Server geprüft. Kopfzeilen werden nur vom Ingress-Proxy des Supervisors (172.30.32.2) angenommen.
Es gibt keinen offenen Port, keine PIN und kein gespeichertes Token. Für HA nutzt die App das vom Supervisor gesetzte `SUPERVISOR_TOKEN`.

## Protokolle
Einstellungen → Apps → Lernwelt → Protokoll. Änderungen durch Eltern stehen zusätzlich im Elternbereich unter Fächer & Lernplan → Mathe-Themen → Änderungsverlauf und unter Einstellungen → „Protokoll“ (Übungsstarts des Kindes zuschaltbar).

## Update
Neue Version auf GitHub hochladen und dabei `version` in `mathewelt/config.yaml`, `APP_VERSION` in `service.py`, das Versions-Abzeichen in der README und `CHANGELOG.md` anpassen. In HA unter Apps → App-Store → ⋮ → „Nach Updates suchen“, dann bei der Lernwelt „Aktualisieren“. Die Datenbank wird beim Start automatisch ergänzt; vorhandene Daten bleiben. Vorher lohnt sich eine Sicherung nur dieser App (Einstellungen → System → Sicherungen → Sicherung erstellen → Teilsicherung, nur die Lernwelt). Ändern sich Name oder Symbol in der Seitenleiste (`panel_title`, `panel_icon`), zeigt Home Assistant das erst nach einem Neustart von Home Assistant an; die Update-Karte kann bis dahin auch noch den alten Namen tragen.
