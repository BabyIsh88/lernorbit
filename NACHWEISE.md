# Nachweise und Lizenzen

Lernorbit selbst steht unter der [GNU General Public License, Version 3](LICENSE) (GPL-3.0), Copyright © 2026
BabyIsh88. Versionen bis 0.1.16 wurden unter der MIT-Lizenz veröffentlicht. Lernorbit nutzt fremde Bibliotheken, Kartendaten und
Lehrpläne. Hier steht, was woher kommt und unter welcher Lizenz es steht.

**Inhalt:** [Eigene Inhalte](#eigene-inhalte) · [Bibliotheken in der App](#bibliotheken-in-der-app) ·
[EduPage-Anbindung](#edupage-anbindung-optional) · [Kartendaten](#kartendaten) · [Lehrpläne](#lehrpläne) ·
[Werkzeuge](#werkzeuge-nur-für-die-entwicklung) · [Marken](#marken) · [Fehlt etwas?](#fehlt-etwas)

## Eigene Inhalte

Diese Inhalte sind für Lernorbit geschrieben bzw. gezeichnet und stehen wie der Code unter der GPL-3.0:

- **Programmcode** von Server und Oberfläche (`mathewelt/backend`, `mathewelt/frontend`), Tests und Werkzeuge
- **Aufgaben aller Fächer** (`mathewelt/backend/mathewelt/packs/*.json`, erzeugt aus `tools/gen_*.py`) mit Lösungen,
  Hinweisen und Erklärungen. Die Mathe-Aufgaben erzeugt die App jedes Mal neu.
- **Lesetexte, Gedichte und Zeitungsmeldungen** in den Deutsch-Aufgaben. Alle Texte sind eigens geschrieben, es gibt
  keine Auszüge aus Büchern oder Schulbüchern. Figuren wie „Jonas“ oder „Paula“ sind ausgedacht.
- **Bilder und Schemazeichnungen** (Laborgeräte, Schaltzeichen, Mondphasen, Klimadiagramme, Periodensystem usw.)
  in `mathewelt/frontend/bilder/`, erzeugt aus `tools/gen_*_bilder.py`
- **Logo, App-Symbol und Abzeichen-Grafiken**. Der Schriftzug im Logo ist in Pfade umgewandelt (Schrift Inter, siehe unten).
- **Bildschirmfotos** in `docs/bilder/`, aufgenommen mit erfundenen Beispieldaten

Emojis (z. B. 🧮 📖 🌍) zeichnet das Gerät mit seiner eigenen Emoji-Schrift. Die App liefert keine Emoji-Grafiken mit.

## Bibliotheken in der App

Home Assistant installiert diese Python-Pakete beim Bauen der App aus [`mathewelt/requirements.txt`](mathewelt/requirements.txt).
Sie liegen nicht in diesem Repository.

| Paket | Wofür | Lizenz |
|---|---|---|
| [FastAPI](https://github.com/fastapi/fastapi) | Webserver und Schnittstelle | MIT |
| [Starlette](https://github.com/encode/starlette) | Grundlage von FastAPI | BSD-3-Clause |
| [Pydantic](https://github.com/pydantic/pydantic) | Prüfen der Eingaben | MIT |
| [Uvicorn](https://github.com/encode/uvicorn) | startet den Server | BSD-3-Clause |
| [python-multipart](https://github.com/Kludex/python-multipart) | Hochladen einer Sicherung | Apache-2.0 |
| [tzdata](https://github.com/python/tzdata) | Zeitzone Europe/Berlin | Apache-2.0 |
| [edupage-api](https://github.com/EdupageAPI/edupage-api) | Klassenbuch abrufen (optional) | **GPL-3.0-or-later** |
| [Requests](https://github.com/psf/requests) | wird von edupage-api genutzt | Apache-2.0 |

Dazu kommen kleinere Hilfspakete dieser Bibliotheken (u. a. AnyIO, h11, Click, idna, urllib3, charset-normalizer,
certifi, typing-extensions, annotated-types). Sie stehen unter MIT, BSD, Apache-2.0, PSF bzw. MPL-2.0 (certifi).

Die App läuft im offiziellen Python-Basis-Image von Home Assistant
([home-assistant/docker-base](https://github.com/home-assistant/docker-base), Apache-2.0), siehe
[`mathewelt/build.yaml`](mathewelt/build.yaml).

Die Oberfläche kommt ohne fremde JavaScript-Bibliotheken oder CDN aus. Alles in `mathewelt/frontend/` ist eigener
Code, mit einer Ausnahme:

## Schrift Inter

Seit 0.1.40 liefert die App die Schrift **Inter** mit (© The Inter Project Authors, https://github.com/rsms/inter),
damit die Oberfläche auf jedem Gerät gleich aussieht. Sie steht unter der
[SIL Open Font License 1.1](https://openfontlicense.org/). Die Dateien in `mathewelt/frontend/fonts/` sind
verkleinerte Teilmengen (nur lateinische Buchstaben und Rechenzeichen) der Schnitte Regular, SemiBold, Bold und
ExtraBold. Der Lizenztext liegt daneben in `mathewelt/frontend/fonts/OFL.txt`. Die Schrift wird lokal aus der App
geladen, nicht aus dem Internet.

## EduPage-Anbindung (optional)

Für das Klassenbuch nutzt Lernorbit die Bibliothek **edupage-api** (© EdupageAPI-Mitwirkende), die unter der
[GNU General Public License v3.0 oder später](https://www.gnu.org/licenses/gpl-3.0.html) steht.

- Die Bibliothek ist nicht in diesem Repository enthalten. Home Assistant lädt sie beim Bauen der App von PyPI.
- Lernorbit nutzt sie unverändert und spricht sie nur in `mathewelt/backend/mathewelt/klassenbuch.py` an.
- Lernorbit und edupage-api stehen beide unter der GPL-3.0 und passen damit zusammen. Wer eine fertig gebaute App
  weitergibt, gibt den Quellcode beider Teile mit bzw. verweist darauf: Lernorbit in diesem Repository,
  edupage-api unter <https://github.com/EdupageAPI/edupage-api>.
- Die Anbindung ist inoffiziell und nicht von EduPage unterstützt. Zugangsdaten stehen nur in der App-Konfiguration
  von Home Assistant und gehen nur an die eigene Schule bei EduPage.

## Kartendaten

Die Karten für Geografie (`mathewelt/frontend/bilder/karte_*.svg`) sind mit `tools/gen_karten.mjs` erzeugt.

- **Ländergrenzen:** [Natural Earth](https://www.naturalearthdata.com/), gemeinfrei (Public Domain). „Made with
  Natural Earth. Free vector and raster map data @ naturalearthdata.com.“ Aufbereitet über das npm-Paket
  [world-atlas](https://github.com/topojson/world-atlas) (ISC).
- **Ländernamen, Ländercodes und Regionen:** [world-countries](https://github.com/mledoze/countries) von Mohammed Le
  Doze, Daten unter der [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
  Die daraus abgeleitete Zuordnung der Kartenflächen (`tools/karten_regionen.json`) steht ebenfalls unter der ODbL.
- Grenzen und Namen dienen dem Lernen. Sie sind keine Aussage zu umstrittenen Gebieten.

## Lehrpläne

Auswahl und Zuschnitt der Themen orientieren sich an den Lehrplänen des Freistaats Thüringen für das Gymnasium:

- Biologie, Chemie, Deutsch, Physik und Astronomie: Lehrpläne in der Erprobungsfassung ab 2026/27 (ab Klasse 7)
- Mathematik: für Klasse 5 bis 8 die Erprobungsfassung ab 2026/27, darüber die bisherigen Lehrpläne
- Geografie: Lehrplan 2012
- Chemie Klasse 7/8 zusätzlich Vorwissen aus Mensch-Natur-Technik (Klasse 5/6)

Die Lehrpläne sind nur Grundlage für die Themenliste. Es sind keine Lehrplantexte in der App oder in diesem
Repository enthalten. Die Lehrpläne gibt es beim [Thüringer Schulportal](https://www.schulportal-thueringen.de/).

## Werkzeuge (nur für die Entwicklung)

Diese Pakete braucht man nur, wenn man Karten neu erzeugt oder die Tests laufen lässt. In der App stecken sie nicht.

| Paket | Wofür | Lizenz |
|---|---|---|
| [d3-geo](https://github.com/d3/d3-geo) | Kartenprojektion | ISC |
| [topojson-client](https://github.com/topojson/topojson-client) | Kartendaten lesen | ISC |
| [polygon-clipping](https://github.com/mfogel/polygon-clipping) | Kartenausschnitte | MIT |
| [pytest](https://github.com/pytest-dev/pytest) | Tests | MIT |
| [HTTPX](https://github.com/encode/httpx) | Tests der Schnittstelle | BSD-3-Clause |
| [Playwright](https://github.com/microsoft/playwright) | Bildschirmfotos für diese Seite | Apache-2.0 |

Die Abzeichen oben in der README kommen von [shields.io](https://shields.io/).

## Marken

Home Assistant ist eine Marke der Open Home Foundation. EduPage ist eine Marke der asc Applied Software Consultants,
s.r.o. Lernorbit ist ein privates Projekt und mit keinem dieser Anbieter verbunden.

## Fehlt etwas?

Wenn hier ein Nachweis fehlt oder falsch ist, bitte ein [Issue](https://github.com/BabyIsh88/lernorbit/issues/new/choose)
anlegen. Wir korrigieren das schnell.
