# Sicherheit

Die Mathewelt verwaltet Lerndaten von Kindern. Sicherheitsprobleme nehmen wir deshalb besonders ernst.

## Unterstützte Versionen

Sicherheitsupdates gibt es für die jeweils neueste Version.

## Eine Sicherheitslücke melden

Bitte **kein öffentliches Issue** anlegen. Melde die Lücke vertraulich über
**Security → Report a vulnerability** in diesem Repository (private Sicherheitsmeldung von GitHub).

Hilfreich sind:
- welche Version betroffen ist
- wie man das Problem nachstellen kann
- was ein Angreifer damit erreichen könnte

Du bekommst in der Regel innerhalb einer Woche eine Antwort. Wenn die Lücke bestätigt ist, kommt so schnell wie möglich
eine korrigierte Version, und wir nennen dich auf Wunsch in den Änderungen.

## Wie die App geschützt ist

- Erreichbar nur über Home Assistant (Ingress), kein offener Port.
- Die Rolle (Eltern oder Kind) prüft der Server bei jeder Anfrage. Benutzerangaben werden nur vom Ingress-Proxy des Supervisors angenommen.
- Keine Passwörter, keine PIN, keine gespeicherten Tokens. Für Home Assistant nutzt die App nur das vom Supervisor gesetzte `SUPERVISOR_TOKEN`.
- Alle Daten bleiben lokal in `/data` der App, ohne Cloud-Dienst.
- Das Konto des Kindes darf kein Administrator sein.
