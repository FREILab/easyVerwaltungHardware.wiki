# Onboarding: Entwicklungsstart

Für neue Mitwirkende. Werkzeuge, Repo-Struktur und Einrichtung stehen in der [README im Repo](https://github.com/FREILab/easyVerwaltungHardware#readme), Details je Projekt in dessen README.

## Einstieg

- Erst lesen: [Architektur](Architektur-Ueberblick), dann die Seite und README des Projekts.
- Firmware: [RFID-Box](rfid-box-Dokumentation). Terminal und Web-UI: [3D-Print-Server](smart-terminal-3D-Print-Server).

## Regeln

- Eigener Branch, kleine Commits, Pull Request nach `main`. `main` ist der Stand im Betrieb.
- Keine Secrets committen (`.env`, `*.secrets.ini`, Tokens).
- Jede Änderung muss lokal bauen bzw. die Tests bestehen.
- Keine Tests an 230 V ohne qualifizierte Aufsicht.
- PR-Beschreibung: Was, warum, wie getestet, Risiko/Rollback.

## Erster Beitrag (ca. 60 min)

Einen kleinen Text- oder Dialog-Fix in der Terminal-UI umsetzen, lokal per `docker compose up` prüfen, Screenshot in den PR. So läuft einmal der ganze Weg von Clone bis Review.

## Hilfe

Blocker früh melden. Bei Embedded-Themen mit jemand Erfahrenem pairen.
