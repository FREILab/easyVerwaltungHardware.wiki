# Onboarding: Entwicklungsstart

Diese Seite ist der praktische Einstieg fuer neue Supporter im Makerspace. Ziel: In 30-60 Minuten lokal starten, erste Aenderung machen und einen Pull Request erstellen.

## Zielgruppe

* Ehrenamtliche ohne tiefe Embedded- oder DevOps-Erfahrung
* Neue Mitwirkende in Firmware, Terminal-UI oder Infrastruktur

---

## 1) Wichtige Links

* Hardware-Repository (Code, Hardware, CI): https://github.com/FREILab/easyVerwaltungHardware
* Wiki-Startseite: [Home](Home)
* Machine Node Doku: [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung)
* Smart Terminal Doku: [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* 3D-Print Terminal Doku: [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)

Wenn sich Repo-URLs aendern, gilt immer die in [Home](Home) verlinkte Hauptquelle.

---

## 2) Tooling auf dem Laptop

Alle hier genannten Tools sind kostenlos und laufen auf Windows, macOS und Linux.

Pflicht:
* Git (Kommandozeile oder ein Client wie GitHub Desktop)
* VS Code
* Docker Desktop (oder eine andere Docker-Engine)

VS Code Extensions:
* PlatformIO IDE (fuer RP2040 Firmware)
* C/C++ (Microsoft)
* Docker
* EditorConfig
* YAML
* Markdown All in One

Optional:
* GitLens
* Dev Containers

---

## 3) Repository klonen und in VS Code oeffnen

```bash
git clone https://github.com/FREILab/easyVerwaltungHardware.git
cd easyVerwaltungHardware
code .
```

Empfehlung fuer den Einstieg:
* Arbeite immer in einem eigenen Branch.
* Kleine, klar getrennte Commits.

```bash
git checkout -b feat/onboarding-first-step
```

---

## 4) Projektstruktur verstehen (Dateien und Ordner)

Typische Struktur im Repo:

* `/firmware/` -> Embedded-Code fuer Machine Nodes (PlatformIO)
* `/hardware/` -> KiCad, CAD, BOM, Fertigungsdaten
* `/terminal/` oder `/services/` -> Smart-Terminal Dienste (Container/Web)
* `/.github/workflows/` -> CI/CD, Container-Build, Image-Build, Releases
* `/docs/` oder Wiki -> Architektur, Betriebsregeln, Onboarding

Wichtige Dateien fuer den Start:

* `platformio.ini` (Firmware-Buildprofile)
* `docker-compose.yml` (lokaler Terminal-Stack)
* `.env.example` (lokale Konfiguration)
* `README.md` (Projekt-spezifische Kommandos)

Hinweis: Falls Ordnernamen im Repo abweichen, zuerst `README.md` im Root lesen und dann dieser Anleitung folgen.

---

## 5) Einstiegspfad A: Machine Node (PlatformIO)

Wann dieser Pfad passt:
* Du willst Firmware anfassen, Sensorik testen, RP2040-Code bauen.

Schritte:
1. In VS Code PlatformIO oeffnen.
2. Firmware-Ordner mit `platformio.ini` waehlen.
3. Build starten (PlatformIO: Build).
4. Optional an Dev-Hardware flashen (nur Niedervolt-Testaufbau).

Typische Aufgaben fuer Einsteiger:
* Textausgabe/OLED-Meldung anpassen
* Pin-Config dokumentieren
* Kleine Bugfixes in State-Machine

Sicherheitsregel:
* Keine 230V-Tests ohne qualifizierte Aufsicht.

---

## 6) Einstiegspfad B: Smart Terminal (Docker/Web)

Wann dieser Pfad passt:
* Du willst UI, API-Integration oder Queue-Logik entwickeln.

Schritte:
1. Terminal-Service-Ordner oeffnen.
2. Konfig aus `.env.example` nach `.env` uebernehmen.
3. Stack lokal starten.

```bash
docker compose up -d
```

4. Logs ansehen und Health pruefen.

```bash
docker compose ps
docker compose logs -f
```

Typische Einsteiger-Aufgaben:
* UI-Texte und Dialog-Flow verbessern
* Countdown- und Session-Anzeige bauen
* API-Fehlermeldungen sauber anzeigen

---

## 7) Entwicklungsregeln fuer Neulinge

* Erst lesen, dann aendern: relevante Wiki-Seite + README.
* Keine Geheimnisse committen (`.env`, Tokens, Schluessel).
* Jede Aenderung muss lokal baubar sein.
* Pull Request immer mit kurzer Testbeschreibung.

PR-Template (minimal):
* Was wurde geaendert?
* Warum?
* Wie getestet?
* Risiko/Rollback?

---

## 8) Der erste sinnvolle Beitrag (60-Minuten-Task)

Empfehlung:
1. Smart-Terminal UI: kleinen Text-/Dialog-Fix umsetzen.
2. Lokal starten und pruefen.
3. Screenshot oder kurze Notiz fuer den PR.
4. Pull Request erstellen und Feedback einarbeiten.

So lernt man in kurzer Zeit den kompletten Weg: Clone -> Build -> Test -> PR -> Review.

---

## 9) Hilfe und Mentoring

* Blocker frueh melden, nicht lange alleine steckenbleiben.
* Bei Embedded-Themen immer mit erfahrenem Buddy pairen.
* Bei CI/CD-Fragen zuerst Workflow-Dateien lesen, dann im Team fragen.

Ziel ist nicht Hero-Mode, sondern nachhaltige Wartbarkeit durch viele Mitwirkende.
