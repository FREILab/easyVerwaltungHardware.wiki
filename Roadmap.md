# Roadmap & Projektstatus

Dieser Abschnitt bietet eine visuelle Übersicht über den aktuellen Reifegrad des Gesamtsystems sowie der einzelnen Hardware-Module. Ziel ist es, den Fortschritt transparent zu machen und gezielt zur Mitarbeit an offenen Punkten einzuladen.

---

## Makro-Roadmap: easyVerwaltung Hardware (Gesamtsystem)

Die Makro-Roadmap zeigt die übergeordnete Entwicklung des Ökosystems.

**Fortschritt: Phase 1 (Foundation) — aktiv**

| Phase | Status | Beschreibung |
|-------|--------|-------------|
| **Phase 0: Legacy** | ✅ Abgeschlossen | Alte RFID-Box (ESP32, Arduino IDE, MFRC522, proprietäre API) |
| **Phase 1: Foundation** | 🔄 Aktiv | PlatformIO-Migration, neues API-Design, PoC läuft |
| **Phase 2: Modularisierung** | 📋 Geplant | MachineNodes mit RP2040, lib/ProjectAPI, OTA-Fleet-Management |
| **Phase 3: Skalierung** | 📋 Geplant | Multi-Node-Flotte, Smart-Terminal-Integration, CI/CD |

---

## Modul-Roadmaps

Der Status der einzelnen Hardware-Plattformen im Detail.

### Machine Node (Basis-Komplexität)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Legacy RFID-Box (ESP32) | ✅ Abgeschlossen | Altes System mit MFRC522, Arduino IDE, HTTP-GET-Auth |
| PoC: PlatformIO-Migration | ✅ Abgeschlossen | Code in `firmware/projects/RFIDBOX_PoC/`, läuft auf ESP32 |
| OTA-Integration (alte Boxen) | ✅ Abgeschlossen | `ArduinoOTA` in RFIDBOX_PoC integriert, alle Nodes haben eigenen OTA-Hostname |
| IP → Hostname-Migration | ✅ Abgeschlossen | `SERVER_IP` → `SERVER_HOST` in allen Boxen; Voraussetzung für API-Migration |
| Neue API — erste Box migrieren | 🎯 Nächster Schritt | Eine alte Box von alter GET-API auf `POST /api/service/machine/login` umstellen |
| MachineNodes (RP2040) — Dev-Kit aufbauen | 🔄 In Entwicklung | Pico W + PN532 verdrahten, Firmware-Grundgerüst in `firmware/projects/MachineNodes/` |
| OTA-Fleet-Management | 📋 Geplant | Manifest-Server, A/B-Updates, Channel-Rollouts |

### Smart Terminal (Mittlere Komplexität)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| 3D-Print-Broker-Spezifikation | ✅ Abgeschlossen | Vollständige Feature-Spezifikation inkl. UI/UX |
| Dev-Kit aufbauen | 🔄 In Entwicklung | Raspberry Pi aufsetzen, Docker-Stack zum Laufen bringen |
| Docker-Stack-Design | 📋 Geplant | Proxy, Accounting, UI, Device-Agent |
| SD-Image-Build | 📋 Geplant | pi-gen-basiertes Image mit Kiosk-Modus |

### Main Terminal (Hohe Komplexität)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Konzeptphase | 📋 Geplant | Industrie-PC/x86, Scanner, Drucker |

---

## Migrationspfad: Von der alten RFID-Box zur neuen Architektur

### Ausgangslage (Legacy)
Die alte RFID-Box (`RFID-Box-3D`) basiert auf:
- **ESP32 Dev1** mit MFRC522 RFID-Reader
- **Arduino IDE** (`.ino`-Datei)
- **Alte API**: `GET /machine_try_login/{token}/{name}/{id}/{uid}`
- Authentifizierungs-Token in der URL (unsicher)
- Kein strukturiertes Session-Management

### Schritt 1: PlatformIO-Migration (✅ abgeschlossen)
Der Code wurde nach PlatformIO migriert (`firmware/projects/RFIDBOX_PoC/`):
- `platformio.ini` mit automatischen Dependency-Management
- Trennung von Secrets (`secret.h`) und Konfiguration (`settings.h`)
- CI/CD-fähig durch GitHub-Build-Flags
- Gleiche Hardware (ESP32 + MFRC522) — kein Umbau nötig

### Schritt 2a: OTA + Hostname (✅ abgeschlossen)
Beide Änderungen waren Voraussetzung für die API-Migration:
- **OTA (`ArduinoOTA`)** in RFIDBOX_PoC integriert — alle Boxen können jetzt Over-the-Air aktualisiert werden; jeder Node hat eigenen OTA-Hostname
- **`SERVER_IP` → `SERVER_HOST`** — Boxen verbinden sich per Hostname statt hardcoded IP; Server-Wechsel braucht keinen Reflash mehr

### Schritt 2b: Neue API — erste Box (🎯 nächster Schritt)
Die neue API (`embedded-machine-client-requirements.md`) ist spezifiziert. Nächste Aktion: **eine alte Box** von der GET-API auf die neue REST-API umstellen:
- **`POST /api/service/machine/login`** — JSON-basiert, mit Service-Token im Header
- **Heartbeat-Modus** für Dauersessions (z. B. Lasercutter)
- **Single-Modus** für einmalige Aktionen (z. B. Türöffnung)
- Sicher: Token im Header, nicht in der URL
- Klare Fehlercodes (`QUALIFICATION_MISSING`, `SESSION_TIMEOUT`, etc.)

### Schritt 3: MachineNodes (🔄 in Arbeit)
Die neue Architektur (`firmware/projects/MachineNodes/`) setzt auf:
- **RP2040 (Pico W / Pico 2 WH)** als Zielplattform
- **Modularer C++-Code** mit klarer Trennung:
  - `RFIDNode` — Zustandsmaschine und Kernlogik
  - `Pn532Reader` — RFID-Hardware-Abstraktion (PN532 via I2C)
  - `LegacyApiClient` — Übergangs-API-Client (alte API)
  - `OtaUpdateManager` — OTA-Update-Infrastruktur
- **ArduinoJson** für saubere JSON-Kommunikation
- **lib/ProjectAPI** als gemeinsame API-Bibliothek

### Hardware-Entwicklung
Parallel zur Firmware wird die Hardware weiterentwickelt:
- **RFIDBOX_PoC** (`hardware/RFIDBOX_Poc/`): KiCad-Schaltplan, CAD-Daten, BOM
- **Machine Node Custom PCB**: RP2040-basiert mit 230V-Relais, Hutschienenmontage

---

## Call to Action: Hier wird Unterstützung benötigt

### Aktuelle Aufgaben (Good First Issues)
1. **Neue API — erste Box** — Den `tryLoginID()` in einer alten Box durch `POST /api/service/machine/login` ersetzen (REST/JSON, Token im Header)
2. **Heartbeat-Logik** — Den Continuous-Server-Check durch den neuen Heartbeat-Mechanismus ersetzen
3. **OTA Fleet** — Manifest-Server aufsetzen und ersten Pull-OTA-Rollout durchführen

### Geplante Hardware-Module
* **RFID-Schrank-/Schublade-Steuerungsmodul** – Ein kompaktes RFID-Modul zur Authentifizierung und automatisierten Öffnung von Schränken und Schubladen. Ähnlich wie der Machine Node, aber spezialisiert auf Elektroschlösser und Zugangsverriegelung.

Schneller Einstieg fuer neue Mitwirkende:
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
