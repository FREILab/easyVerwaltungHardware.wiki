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
| MachineNodes (RP2040) | 🔄 In Entwicklung | Neues modulares System in `firmware/projects/MachineNodes/` |
| Neue API (REST/JSON) | 🔄 In Entwicklung | `POST /api/service/machine/login` + Heartbeat-Mechanismus |
| OTA-Fleet-Management | 📋 Geplant | Manifest-Server, A/B-Updates, Channel-Rollouts |

### Smart Terminal (Mittlere Komplexität)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| 3D-Print-Broker-Spezifikation | ✅ Abgeschlossen | Vollständige Feature-Spezifikation inkl. UI/UX |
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

### Schritt 2: Neue API (🔄 in Arbeit)
Die neue API (`embedded-machine-client-requirements.md`) definiert:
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
1. **RFID-Box flashen und testen** — Die migrierte PoC-Firmware auf einem ESP32 testen
2. **Neue API implementieren** — Den `tryLoginID()` durch die neue REST-API ersetzen
3. **Heartbeat-Logik** — Den Continuous-Server-Check durch den neuen Heartbeat-Mechanismus ersetzen
4. **OTA-Test** — Erste OTA-Updates mit dem Manifest-Server durchführen
5. **DNS-Hostname statt Hardcoded-IP** — ✅ Umgesetzt: `SERVER_IP` → `SERVER_HOST` mit DNS-Resolution und Fallback-IP
   - Ermöglicht Server-Upgrade ohne Reflash aller Nodes
   - Implementiert in RFIDBOX_PoC und MachineNodes
   - Voraussetzung für OAT-Rollout

### Geplante Hardware-Module
* **RFID-Schrank-/Schublade-Steuerungsmodul** – Ein kompaktes RFID-Modul zur Authentifizierung und automatisierten Öffnung von Schränken und Schubladen. Ähnlich wie der Machine Node, aber spezialisiert auf Elektroschlösser und Zugangsverriegelung.

Schneller Einstieg fuer neue Mitwirkende:
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
