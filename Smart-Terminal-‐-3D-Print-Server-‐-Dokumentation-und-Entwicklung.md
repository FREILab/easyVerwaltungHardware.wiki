# Smart Terminal: 3D-Print Broker & Accounting

Der 3D-Print Broker ist eine spezialisierte Ausprägung der Smart Terminals. Er fungiert als intelligente Vermittlungsschicht (Reverse Proxy) zwischen den Slicing-Clients (Notebooks) und der physischen 3D-Druckerflotte. Das System stellt sicher, dass Druckaufträge erst nach erfolgreicher Authentifizierung und Abrechnung via RFID an die Drucker freigegeben werden.

## Navigation

* [Home](Home.md)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung.md)

---

## Funktionsprinzip: Der PrusaLink-Proxy

Um den Workflow für die Nutzer so nahtlos wie möglich zu gestalten, agiert der Broker als transparenter Interceptor für das Prusa-Ökosystem.

* **Impersonierung:** Der Print Broker emuliert im Netzwerk vier eigenständige Prusa-Drucker-Endpunkte.
* **Job-Interception:** Slicer-Software (z. B. PrusaSlicer) sendet G-Code-Dateien per "Upload & Print" direkt an die IP des Brokers.
* **Staging Area:** Die Dateien werden nicht sofort gedruckt, sondern in einem lokalen Speicherbereich auf dem Pi gepuffert und in der UI-Warteschlange gelistet.
* **Freigabe-Logik:** Erst wenn am Terminal ein Job ausgewählt und per RFID-Scan bezahlt wurde, leitet der Broker die Datei an den echten Ziel-Drucker (via PrusaLink-Protokoll) weiter.

---

## Hardware-Spezifikationen

Aufgrund der hohen Anforderungen an die Responsiveness und die parallele Verarbeitung mehrerer Druck-Streams ist die Hardware-Wahl kritisch.

### Zentralkomponenten
* **Recheneinheit:** Raspberry Pi 4 (4GB RAM) oder Pi 5 für verzögerungsfreie UI-Interaktionen und schnelles File-Handling.
* **Display:** Hochwertiges 5" bis 7" kapazitives Touch-Display (min. 800x480px) mit hoher Bildwiederholrate für ein flüssiges Bediengefühl.
* **RFID-Reader:** USB-Industriestandard zur schnellen und zuverlässigen Identifikation der Mitgliedskarten.
* **Kühlung:** Aktive Kühlung, um thermisches Drosseln (Throttling) bei intensiven Rechenoperationen im 24/7-Betrieb zu verhindern.

---

## Software-Architektur & UI

Das System folgt strikt den Architektur-Prinzipien der Containerisierung und Programmiererfreundlichkeit.

### Software-Stack (Soll-Zielbild)

Die Plattform trennt bewusst zwischen einem stabilen Host-OS und schnell aktualisierbarer Applikationslogik.

* **Host-OS (immutable by policy):** Minimales Raspberry-Pi-OS-Image mit Docker Engine, Compose Plugin, Kiosk-Autostart und Health-Agent.
* **App-Layer (containerisiert):** Alle fachlichen Dienste laufen in Containern und werden versioniert aus der Registry bezogen.
* **Persistenz:** Lokale Daten (Job-Queue, Cache, Logs, Gerätekonfiguration) liegen ausschließlich in benannten Volumes unter `/var/lib/easyv/`.
* **Konfiguration:** Gerätebezogene Werte (Standort, Terminal-ID, Drucker-Mapping, API-URL) werden beim First-Boot gesetzt und als Environment-Datei gemountet.

### Kiosk-Frontend
* **Technologie:** Moderne Web-App (HTML/JS/CSS), optimiert für Touch-Eingaben.
* **Anzeige:** Kiosk-Modus ohne sichtbare OS-Elemente für maximale Immersion und Stabilität.
* **Features:**
    * Echtzeit-Liste aller eingegangenen Jobs in der Staging-Area.
    * Visuelle Vorschau (Thumbnails) direkt aus den G-Code-Metadaten.
    * Statusanzeige des Nutzerguthabens nach Karten-Scan.

### Backend & Logik (Docker-Stack)
Die gesamte Logik ist in isolierten Docker-Containern gekapselt:
* **Proxy-Container:** Handhabt die eingehenden API-Requests vom Slicer und simuliert die PrusaLink-Schnittstellen.
* **Accounting-Service:** Kommuniziert mit der easyVerwaltung-API zur Validierung von Guthaben und Buchung von Transaktionen.
* **UI-Server:** Stellt die Weboberfläche für den lokalen Kiosk-Browser bereit.
* **Device-Agent:** Meldet Heartbeat, Versionsstand und Gesundheitsdaten an das Backend und steuert Update-Freigaben.

### Empfohlene Runtime-Komposition (Compose)

* `print-proxy`: Upload-Annahme, Staging, Weiterleitung an Ziel-Prusa.
* `accounting-api`: Authentifizierung und Buchung.
* `ui-kiosk`: Touch-Oberfläche inkl. Job-Auswahl.
* `device-agent`: Telemetrie, Rollout-Kanal, orchestrierte Updates.
* `reverse-proxy` (optional): TLS-Termination lokal für interne Services.

---

## Paket-Empfehlungen (Print, Abrechnung, Backend-API)

Ziel: Möglichst wenige Eigenbauten, stabile OSS-Bausteine und klarer Wartungspfad.

### 1) Print-Server und Job-Ingestion

Empfohlen (Node.js/TypeScript):
* `fastify`: Schneller HTTP-Server fuer Upload-Endpunkte und PrusaLink-nahe Routen.
* `@fastify/multipart`: Stabiler Datei-Upload fuer G-Code.
* `undici`: Performanter HTTP-Client fuer Weiterleitung an PrusaLink und Backend.
* `p-queue`: Begrenzte Parallelitaet fuer Upload/Weiterleitung und Retry-Steuerung.
* `file-type`: Validierung hochgeladener Dateien (Datei-Typ statt nur Endung).

Alternativen:
* `express` statt Fastify (bekannter, aber weniger performant).
* `got` statt undici (bequemer API-Layer, etwas mehr Overhead).

### 2) G-Code Metadaten und Preview

Empfohlen:
* `@sindresorhus/slugify`: Sichere Dateinamen fuer lokale Ablage.
* `gcode-parser` oder `gcode-toolpath`: Extraktion von Dauer, Filamentlaenge, Schichthoehe.
* Eigene Parser-Regeln fuer PrusaSlicer-Kommentare (z. B. estimated printing time).
* `sharp`: Normalisierung/Skalierung von Preview-Bildern.

Hinweis:
* Viele Slicer schreiben Preview-Daten in Kommentaren. Falls kein Bild enthalten ist, Fallback-Thumbnail nutzen.

### 3) Abrechnungslogik und Session-Flows

Empfohlen:
* `zod`: Strikte Validierung fuer Zahlungs- und Session-Payloads.
* `decimal.js`: Exakte Geldberechnung ohne Floating-Point-Fehler.
* `uuid`: Eindeutige Buchungs- und Idempotency-Keys.
* `ioredis`: Schneller Session-Store (30s RFID-Session, Queue-TTL 3 min).

Optional lokal ohne Redis:
* `better-sqlite3`: Falls alles auf einem Geraet bleibt und Redis vermieden werden soll.

### 4) Backend-API Integration

Empfohlen:
* `openapi-typescript` + `openapi-fetch`: Typisierte API-Clients gegen easyVerwaltung OpenAPI.
* `@fastify/swagger` und `@fastify/swagger-ui`: Eigene Broker-API dokumentieren.
* `p-retry`: Robuste Retry-Strategie bei temporaren Backend-Fehlern.

API-Muster:
* Idempotente Payment-Endpunkte mit Idempotency-Key.
* Klare Fehlercodes fuer zu wenig Guthaben, Session abgelaufen, Job abgelaufen.

### 5) RFID und Hardware-nahe Integration

Empfohlen:
* Nutzung eines USB-Readers im HID-Keyboard-Mode fuer maximale Robustheit.
* `node-hid` nur wenn Reader nicht als Keyboard fungiert.
* `evdev`-basierte Leseroutine (Linux) fuer entkoppelte Input-Events.

### 6) Echtzeit-UI und Countdown

Empfohlen:
* `socket.io` oder native WebSockets fuer Live-Updates der Queue und Session-Restzeit.
* `dayjs` fuer konsistente Zeitdarstellung.
* Clientseitige Intervallanzeige, serverseitig autoritative TTL in Redis/Backend.

### 7) Persistenz, Queue und Transaktionshistorie

Empfohlen Minimal-Setup:
* `redis`: TTL fuer Jobs (180s), Sessions (30s), Locks.
* `postgresql` (zentral im Backend): Transaktionen und Audit-Trail.

Falls lokal notwendig:
* `sqlite` fuer lokalen Journal-Cache bei Offline-Phasen.

### 8) Security und Betrieb

Empfohlen:
* `helmet`: Security-Header.
* `@fastify/rate-limit`: Schutz gegen Upload-Missbrauch.
* `pino` + `pino-pretty`: Strukturierte Logs.
* `prom-client`: Metriken fuer Health und Alerting.

Container/Build:
* Distroless oder Alpine-Images, Non-Root User, Read-Only RootFS.
* Trivy-Scan und SBOM als Pflichtteil der Pipeline.

### 9) Konkrete Startempfehlung (pragmatisch)

Wenn ihr schnell startklar sein wollt, ist dieser Stack am einfachsten:

* Runtime: Node.js 22 LTS
* API/Proxy: fastify + multipart + undici
* Validation: zod
* Geldlogik: decimal.js
* Session/TTL: redis + ioredis
* Realtime: socket.io
* Logging: pino
* UI: vorhandenes Web-Frontend beibehalten

Damit erhaltet ihr:
* Sehr gute ARM-Performance auf Pi 4/5
* Saubere Typisierung und wenig Boilerplate
* Einfache Umsetzung fuer 30s Session und 3-Minuten Queue-Timeout

---

## Build- und Release-Konzept (GitHub)

Ziel ist eine reproduzierbare Supply Chain: Commit rein, signierte Artefakte raus.

### 1) Container-Build in GitHub Actions

* **Trigger:** Push auf `main`, Pull-Requests, Version-Tags (`v*`).
* **Build-System:** `docker/build-push-action` mit Buildx für `linux/arm64` und optional `linux/arm/v7`.
* **Registry:** Push nach GHCR (`ghcr.io/<org>/<repo>/<service>:<tag>`).
* **Artefakt-Qualität:** Unit-Tests, Image-Scan (z. B. Trivy), SBOM-Erzeugung und Signatur.

Ergebnis pro Service:
* Versioniertes Container-Image (Tag + immutable Digest)
* SBOM
* Sicherheits-Scan-Report

### 2) SD-Image-Build in GitHub Actions

* **Trigger:** Release-Tag oder manueller Workflow-Dispatch.
* **Image-Erstellung:** Pi-Image via `pi-gen` (oder äquivalent), inklusive:
    * Docker Engine + Compose Plugin
    * Systemd-Units für First-Boot-Provisioning und App-Start
    * Kiosk-Session (Autologin + Browser im Kiosk-Modus)
    * Vorbelegte Compose-Datei mit fixen Image-Digests
* **Output-Artefakte:**
    * `easyv-smart-terminal-<version>.img.zst`
    * `easyv-smart-terminal-<version>.img.zst.sha256`
    * `manifest.json` (Versionen, Digests, Build-Metadaten)

### 3) GitHub Release als Distributionspunkt

* Jeder freigegebene Build wird als GitHub Release publiziert.
* Release enthält Image, Checksumme, Changelog und bekannte Risiken.
* Optionale Signierung der Release-Artefakte (z. B. Cosign) für Vertrauensnachweis.



---

## Flashbares SD-Image (Provisioning-Flow)

Damit das Build-Artefakt direkt im Space einsetzbar ist, wird ein klarer Flash- und First-Boot-Ablauf definiert.

### Flash-Prozess

1. Release-Artefakt (`.img.zst`) und SHA256-Datei aus GitHub Releases laden.
2. Checksumme lokal prüfen.
3. Image mit Raspberry Pi Imager oder balenaEtcher auf SD-Karte schreiben.
4. Optional: Konfigurationsdatei auf der Boot-Partition ablegen (z. B. `easyv-firstboot.yaml`).
5. SD-Karte einlegen, Boot durchführen, Terminal provisioniert sich automatisch.

### First-Boot-Provisioning

Beim ersten Start:
* Hostname, Zeitzone und Locale setzen.
* Netzwerkprofil anwenden (LAN bevorzugt, WLAN optional).
* Terminal-ID und Standort aus Provisioning-Datei übernehmen.
* Compose-Stack starten und im Device-Register der easyVerwaltung anmelden.

---

## Update-Strategie (OTA)

Updates werden in drei Schichten getrennt, damit Risiken kontrollierbar bleiben.

### A) Applikations-Updates (Container, häufig)

* Device-Agent prüft regelmäßig auf freigegebene Versionen im zugewiesenen Kanal (`stable`, `beta`, `canary`).
* Update erfolgt als Pull neuer Digests und geordneter Container-Restart.
* Health-Checks entscheiden über Erfolg; bei Fehler automatisch Rollback auf letzte funktionierende Digests.

### B) Konfigurations-Updates (leichtgewichtig)

* Drucker-Mappings, Preisregeln, Feature-Flags und UI-Texte werden zentral vom Backend geliefert.
* Lokaler Cache hält den letzten gültigen Stand für Offline-Phasen.

### C) Host-OS-Updates (selten, kontrolliert)

* Keine unkontrollierten `apt upgrade`-Läufe im Feld.
* OS-Updates als neue, getestete SD-Image-Version mit geplanter Wartung.
* Für kritische Security-Fixes optionales Hotfix-Fenster mit vorherigem Backup und Rückfallplan.

### Rollout-Regeln

* **Staged Rollout:** Erst 1-2 Testgeräte, dann Teilflotte, dann Vollausrollung.
* **Wartungsfenster:** Reboots nur in definierten Zeitfenstern.
* **Telemetriepflicht:** Update gilt erst als erfolgreich, wenn Heartbeat + Funktionsprobe erfolgreich sind.

---

## Betriebssicherheit und Recovery

* **Watchdog für Services:** Systemd und Docker Healthchecks starten fehlerhafte Dienste automatisch neu.
* **Offline-Fallback:** Bereits autorisierte Jobs in der lokalen Queue bleiben bedienbar; neue Buchungen folgen klaren Offline-Regeln.
* **Schnelle Wiederherstellung:** Bei schwerem Fehler: SD neu flashen, Provisioning-Datei einspielen, Gerät ist in Minuten wieder produktiv.

---

## Deployment & Wartung (Kurzfassung)

Um die Wartbarkeit durch wechselnde Teams sicherzustellen, ist das Deployment hochgradig automatisiert.

* **Standard-Image:** Build in GitHub Actions, Veröffentlichung als flashbares Release-Artefakt.
* **OTA-Updates:** Container- und Konfigurationsupdates zentral gesteuert über Device-Agent und Rollout-Kanäle.
* **Stateless Host:** Gerätelogik läuft containerisiert, gerätespezifische Werte sind deklarativ provisioniert.

---

## Mindest-Workflows in GitHub (Blueprint)

Für einen sofort umsetzbaren Start reichen drei Workflows im Repository:

1. **`container-build.yml`**
    * Baut alle Service-Container für ARM
    * Führt Tests + Security-Scan durch
    * Pusht Images nach GHCR

2. **`sd-image-build.yml`**
    * Baut aus definiertem Base-Setup ein Raspberry-Pi-Image
    * Packt das Ergebnis als `.img.zst`
    * Erzeugt SHA256 und Manifest

3. **`release.yml`**
    * Erstellt GitHub Release bei Tag
    * Hängt Image, Checksummen und Changelog an
    * Markiert den Rollout-Kanal (`stable`/`beta`)

### Definition of Done pro Release

Ein Release gilt nur dann als auslieferbar, wenn alle Punkte erfüllt sind:

* Container-Images liegen mit immutable Digest in GHCR vor.
* Das SD-Image ist als Release-Artefakt verfügbar und Prüfsumme validiert.
* Changelog enthält Breaking Changes, Migrationsschritte und Rollback-Hinweis.
* Mindestens ein Referenzgerät im `canary`-Kanal meldet erfolgreichen Health-Status.

---

## Feature-Spezifikation (UI und Nutzerfluss)

Dieser Abschnitt beschreibt das gewünschte Verhalten der Oberfläche verbindlich.

### Startzustand

* Die Druckliste ist beim Öffnen der Oberfläche standardmäßig leer.
* Im Kopfbereich ist immer der Punkt **Guthaben** sichtbar.
* Es gibt keine aktive Nutzer-Session, bis eine RFID-Karte gelesen wurde.

### Guthaben-Dialog und RFID-Session

Beim Klick auf **Guthaben**:
* Es öffnet sich ein Fenster mit dem Hinweis: Karte vorhalten.
* Nach erfolgreichem RFID-Read werden Name und aktuelles Guthaben angezeigt.
* Die Session bleibt exakt 30 Sekunden aktiv.
* Sichtbarer Session-Timer zeigt die Restzeit an.
* Nach Ablauf wird die Session automatisch beendet und sensible Daten ausgeblendet.

Pflichtaktionen im Guthaben-Fenster:
* **Aufladen**
* **Transaktionen**
* **Schließen**

### Aufladen

Der Aufladen-Dialog bietet feste Beträge und einen freien Betrag:
* 5 EUR
* 10 EUR
* 20 EUR
* Custom

Ablauf Aufladen:
1. Betrag auswählen oder im Custom-Feld eingeben.
2. Nutzer muss explizit bestätigen, dass das Bargeld eingeworfen wurde.
3. Erst dann wird die Buchung ausgelöst.
4. Erfolg oder Fehler wird klar als Ergebnisdialog angezeigt.

Regeln:
* Ohne Bestätigung kein Booking.
* Custom-Betrag hat eine Mindestvalidierung (numerisch, > 0).

### Transaktionen

Im Bereich **Transaktionen** werden die letzten Systemtransaktionen angezeigt.

Inhalte pro Eintrag:
* Zeitstempel
* Typ (Aufladung, Druckzahlung, Korrektur)
* Betrag
* Ergebnisstatus
* Bei Druckzahlungen: G-Code-Dateiname

Der Dialog enthält immer einen gut sichtbaren **Schließen**-Button.

### Druckliste und Job-Karten

Sobald ein Druckauftrag hochgeladen wird, erscheint er in der Liste als Job-Karte.

Pflichtfelder pro Job:
* Dateiname
* Modell-Preview (Bild aus G-Code)
* Preis
* Geschätzte Druckdauer
* Filamentmenge
* Filamentlänge

Interaktion:
* Nutzer kann einen Job auswählen.
* Button **Starten** öffnet den Bezahl-Dialog.

### Bezahl-Dialog beim Starten

Beim Starten eines Jobs erscheint ein Zahlungsfenster mit:
* Zusammenfassung des Jobs
* Zu zahlendem Betrag
* **Bezahlung bestätigen**
* **Abbrechen**

Erst bei **Bezahlung bestätigen** wird der Bezahlvorgang ausgelöst und der Druck freigegeben.
Bei **Abbrechen** bleibt der Job in der Queue, sofern er noch nicht abgelaufen ist.

### Queue-Ablaufzeit und visueller Countdown

Jeder neu eingehende Job hat eine Lebensdauer von 3 Minuten in der Queue.

Regeln:
* Nach 3 Minuten ohne Start verschwindet der Job automatisch.
* Pro Job wird ein kleiner runder Countdown angezeigt (Restzeit).
* Die Anzeige läuft kontinuierlich herunter und ist direkt auf der Job-Karte sichtbar.
* Ist die Restzeit abgelaufen, wird die Karte entfernt und die Liste aktualisiert.

---

## Akzeptanzkriterien (testbar)

1. Beim initialen Laden der UI ist die Druckliste leer, sofern kein neuer Upload eingetroffen ist.
2. Klick auf **Guthaben** öffnet immer den RFID-Wartezustand.
3. Nach Karten-Read ist die Session genau 30 Sekunden gültig.
4. Aufladen ohne Bargeld-Bestätigung ist technisch blockiert.
5. Transaktionsliste zeigt bei Druckbuchungen den G-Code-Dateinamen an.
6. Jeder neue Upload erscheint als Job mit Preview, Preis, Dauer, Filamentmenge und Filamentlänge.
7. Klick auf **Starten** öffnet den Bezahl-Dialog mit Bestätigen/Abbrechen.
8. Nicht gestartete Jobs verschwinden nach 3 Minuten automatisch aus der Queue.
9. Jeder Job zeigt während der Gültigkeit einen runden visuellen Countdown.

---

## Workflow: Vom Slicer zum fertigen Druck

1. **Slicing:** Der Nutzer bereitet sein Modell im Slicer vor und wählt einen der virtuellen Drucker-Endpunkte aus.
2. **Upload:** Durch Klick auf "Upload & Print" wird das File an den Broker gesendet.
3. **Auswahl:** Der Nutzer geht zum Drucker-Hub. Sein Job erscheint sofort flüssig in der Liste auf dem Touchscreen.
4. **Session:** Über **Guthaben** RFID-Karte vorhalten, Guthaben anzeigen und aktive 30s Session nutzen.
5. **Bezahlung & Start:** Job anklicken -> **Starten** -> Zahlungsdialog mit **Bezahlung bestätigen** oder **Abbrechen**. Bei Bestätigung wird der Job an den echten Prusa weitergereicht.

---

## Weiterführende Links
* [Home](Home.md)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [[PrusaLink Proxy-Spezifikation]]
* [[UI-Styleguide für Smart Terminals]]
* [[Setup-Anleitung: Docker-Compose für Print-Broker]]