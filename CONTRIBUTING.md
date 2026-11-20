# Mitmachen

Schön, dass du die Lernwelt besser machen willst! Fehler melden, Ideen vorschlagen und Code beitragen ist willkommen.
Bitte halte dich an den [Verhaltenskodex](CODE_OF_CONDUCT.md).

## Fehler melden oder Ideen vorschlagen

- Lege ein [Issue](../../issues) an und beschreibe kurz, was passiert ist und was du erwartet hast.
- Nenne die Version der App (Einstellungen → Apps → Lernwelt) und deine Home-Assistant-Version.
- **Keine echten Namen oder Lerndaten von Kindern** in Issues, Screenshots oder Logs.
- Sicherheitslücken bitte nicht öffentlich melden, sondern wie in [SECURITY.md](SECURITY.md) beschrieben.

## Neue Aufgabentypen

Die meisten Beiträge sind neue Aufgabentypen. Wie das geht, steht in [docs/erweitern.md](docs/erweitern.md).
Die wichtigsten Regeln:

1. **Richtig oder falsch entscheidet der Code, nie eine KI.** Jede Lösung wird exakt geprüft (Brüche statt Gleitkommazahlen, Terme als Polynome).
2. Jeder Generator liefert Hinweise, einen Lösungsweg und eine Beispielantwort. Der Selbsttest beim Start prüft das.
3. Aufgaben mit Text sind freundlich, altersgerecht und auf Deutsch.
4. Neue Aufgabentypen erscheinen nach einem Update ausgeschaltet. Die Eltern entscheiden, was aktiv ist.
5. Fremde Inhalte (Bibliotheken, Daten, Bilder, Texte) nur mit passender Lizenz und mit Eintrag in [NACHWEISE.md](NACHWEISE.md). Lesetexte bitte selbst schreiben, keine Auszüge aus Büchern.

## Entwickeln

```sh
python -m venv .venv && .venv/bin/pip install -r mathewelt/requirements.txt pytest httpx
.venv/bin/python -m pytest -q tests
```

Die Vorschau ohne Home Assistant steht in der [README](README.md#entwickeln-und-lokal-ausprobieren).

## Pull Requests

- Ein Thema pro Pull Request, mit kurzer Beschreibung auf Deutsch.
- Alle Tests müssen grün sein (läuft automatisch über GitHub Actions).
- Neue Funktionen bekommen Tests. Für einen neuen Aufgabentyp reicht meist, dass der Selbsttest und die Generator-Tests durchlaufen.
- Erhöhe `version` in `mathewelt/config.yaml` und ergänze `mathewelt/CHANGELOG.md`.

Mit deinem Beitrag bist du einverstanden, dass er unter der [GNU General Public License, Version 3](LICENSE) (GPL-3.0) veröffentlicht wird.
