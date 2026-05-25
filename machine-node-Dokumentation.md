# Machine Node: Dokumentation & Entwicklung
<a href="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a">
  <img src="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a" alt="node" width="600" />
</a>

Der Machine Node ist das dezentrale Embedded-Modul zur sicheren Freischaltung von Vereinsmaschinen.

## Navigation

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits)
* [Smart Terminal: Dokumentation & Entwicklung](smart-terminal-Dokumentation)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](smart-terminal-3D-Print-Server)

---

## Rolle im Gesamtsystem

* Authentifizierung von Nutzern via RFID.
* Sichere Lastfreigabe ueber Relaisstufe.
* Erfassung von Maschinenstunden über Strommessung.
* Fail-Safe Verhalten bei API-/Netzwerk- oder Firmware-Fehlern.

---

## Sicherheitsrahmen

> [!CAUTION]
> Der Betrieb erfolgt in Umgebungen mit Netzspannung. Aufbau, Messung und Inbetriebnahme duerfen nur qualifiziert und nach Sicherheitsstandard erfolgen.

---

## Technische Leitplanken

* **Controller-Klasse:** ESP32-S3-WROOM-1-N16R8 (genuine Espressif, PCB-Antenne integriert).
* **Firmware-Prinzip:** Klare Zustandslogik mit Watchdog-Absicherung.
* **Backend-Kopplung:** Stateless Validierung gegen easyVerwaltung-API.
* **Wartung:** Einheitliche Firmware-Basis plus konfigurierbare Geraeteparameter.
* **Strommessung:** Zwei Varianten je nach Maschinentyp:
  * **Onboard** — für kleine Lasten (230V, z.B. 3D-Drucker), Sensor direkt auf der Platine.
  * **Extern** — Interface für Remote-Stromwandler an 400V-Geräten (Drehstrom), Sensor sitzt an der Maschine und wird per Kabel angebunden.

---

## Projektstruktur im Repository

Die Firmware befindet sich im Haupt-Repository unter `firmware/projects/`:

```
firmware/
├── lib/
│   └── ProjectAPI/                    # Gemeinsame API-Bibliothek (in Arbeit)
├── projects/
│   ├── RFID_BOX_legacy/               # ✅ Läuft produktiv (ESP32, MFRC522, Legacy-API)
│   │   ├── src/main.cpp
│   │   ├── include/settings.h         #   Maschinen-Konfiguration
│   │   ├── include/secret.h           #   Credentials (gitignoriert)
│   │   └── platformio.ini
│   │
│   ├── RFID_BOX_easyVerwaltung/       # 🧪 Getestet, Server nicht in Production (ESP32, neue API)
│   │   ├── src/main.cpp
│   │   ├── include/settings.h
│   │   └── platformio.ini
│   │
│   ├── DOOR_legacy/                   # 🗑 Scheduled for Deletion (Arduino Uno R4 WiFi — abgelöst durch ESPArdu)
│   │   ├── src/main.cpp
│   │   ├── include/settings.h
│   │   └── platformio.ini
│   │
│   ├── DOOR_legacy_ESPArdu/           # ✅ Stabil v1.0.0 (RobotDyn ATmega328P + ESP8266, OTA + Telnet)
│   │
│   ├── DOOR_easyVerwaltung/           # 🔧 In Entwicklung (Arduino Uno R4, neue API)
│   │
│   └── MachineNode_legacy/            # ✅ Stabil (ESP32-S3, PlatformIO, OTA)
│       ├── src/
│       │   └── main.cpp               #   Arduino-Sketch (WiFi, OTA, State Machine, PN532)
│       ├── include/
│       │   ├── settings.h             #   Maschinen-Konfiguration + SPI-Pins
│       │   └── secret.h               #   Credentials (gitignoriert)
│       └── platformio.ini             #   Environments pro Gerät, Secrets-Include

hardware/
└── RFIDBOX_Poc/                       # KiCad, CAD, BOM für die RFID-Box
    ├── pcb/                           #   Schaltplan + Board-Layout
    ├── cad/                           #   3D-Druck-Gehäuse
    └── bom/                           #   Stückliste
```

---

## Migrationspfad: Von der alten RFID-Box zum Machine Node

### Phase 0: Legacy (`RFID-Box-3D` — archiviert)
Die ursprüngliche RFID-Box für die 3D-Drucker:
- **ESP32 Dev1** + MFRC522 (SPI)
- Arduino IDE (`.ino`-Datei)
- Alte API: `GET /machine_try_login/{token}/{name}/{id}/{uid}`
- Token in der URL, kein JSON, kein Session-Management

### Phase 1: PlatformIO-PoC + OTA + Hostname (`RFID_BOX_legacy` — abgeschlossen)
Migration zu PlatformIO und Infrastruktur-Grundlagen für die API-Migration:
- `platformio.ini` mit automatischen Dependencies
- Trennung von Secrets und Konfiguration
- CI/CD-fähig (GitHub Build Flags)
- **`ArduinoOTA` integriert** — alle Boxen sind OTA-updatebar; jeder Node hat eigenen Hostname (`rfidbox-01`, `tuer-01`, etc.)
- **`SERVER_IP` → `SERVER_HOST`** — DNS-Auflösung statt hardcoded IP; kein Reflash bei Server-Wechsel
- Hardware unverändert: ESP32 + MFRC522

### Phase 2: Neue API (`RFID_BOX_easyVerwaltung` — implementiert, ungetestet ⚠️)
Eine RFID-Box (ESP32) mit der easyVerwaltung-API. Implementierung vorhanden, muss auf Hardware validiert werden:
- **`tryLoginID()` ersetzt** durch `POST /api/service/machine/login` (JSON, Service-Token im Header)
- **Heartbeat-Modus** — kontinuierlicher Server-Check über die neue API
- **Single-Modus** für Boxen mit `auth_onetime`

Die neue API ist spezifiziert in `docs/reference/embedded-machine-client-requirements.md`.

### Phase 3: MachineNode (in Entwicklung)
Neue Architektur auf Basis **ESP32-S3-WROOM-1-N16R8** (genuine Espressif-Modul, kein Clone-Problem):
- **Dev-Kit aufbauen** — ESP32-S3-WROOM-1-N16R8 (Pins angelötet) mit PN532 verdrahten und Firmware-Grundgerüst zum Laufen bringen
- **PlatformIO + Arduino Framework** — identischer Stack wie RFID_BOX_legacy, keine CMake-Komplexität
- **PN532 via SPI** für RFID-Authentifizierung
- **ArduinoOTA** für Firmware-Updates über WLAN (wie RFID-Boxen)
- **16 MB Flash** — 2× OTA-Partition à ~7 MB, komfortabler Headroom
- **Custom PCB** mit 230V-Relais, Hutschienenmontage und integrierter PCB-Antenne

---

## Server-Konfiguration: Hostname statt Hardcoded-IP

### Problem
Bisher war der Server (`SERVER_IP`) als feste IP-Adresse (`192.168.178.79`) in `secret.h` hardcoded.  
Das bedeutet: Bei einem Server-Upgrade (neue Hardware, neue IP) müssten **alle** RFID-Boxen neu geflasht werden.

### Lösung: Netname / Hostname
Statt einer IP-Adresse wird jetzt ein **auflösbarer Hostname** verwendet:

```cpp
// ALT (hardcoded IP)
#define SERVER_IP "192.168.178.79"

// NEU (auflösbarer Hostname)
#define SERVER_HOST "dashboard.intern"
```

**Vorteile:**
- Server-Upgrade ohne Firmware-Update aller Nodes
- DNS/mDNS-Auflösung ermöglicht flexible Netzwerkkonfiguration
- Fallback auf IP möglich falls DNS nicht verfügbar
- Einheitlich in RFID_BOX_legacy und MachineNode

### Umsetzung (✅ abgeschlossen)
- **`SERVER_IP` → `SERVER_HOST`** in `secret.h` umgestellt
- **`ArduinoOTA`** aktiviert; alle Boxen haben eigenen OTA-Hostname in `platformio.ini`
- Voraussetzung für API-Migration erfüllt

### Konfiguration pro Node
Jede Box wird über ein eigenes PlatformIO-Environment in `platformio.ini` konfiguriert. Dort sind Maschinenname, Machine-ID, OTA-Hostname und der Auth-Typ festgelegt:

```ini
[pair_lathe_01]
extends = auth_permanent   ; Karte muss dauerhaft anliegen
build_flags =
    ${auth_permanent.build_flags}
    -DMACHINE_NAME=\"lathe\"
    -DMACHINE_ID=\"lathe-01\"
    -DOTA_HOSTNAME=\"lathe-01\"

[pair_door_01]
extends = auth_onetime     ; einmaliges Einlesen reicht
build_flags =
    ${auth_onetime.build_flags}
    -DMACHINE_NAME=\"tuer\"
    -DMACHINE_ID=\"tuer-01\"
    -DOTA_HOSTNAME=\"tuer-01\"
```

`auth_permanent` hält die Maschine nur frei solange die Karte anliegt und prüft den Server kontinuierlich. `auth_onetime` schaltet nach einmaligem Einlesen frei. Secrets (WLAN, Server-Hostname, Auth-Token) kommen aus `platformio.secrets.ini` (nicht in Git) und werden als Build-Flags injiziert.

---

## Hardware-Entscheidung: ESP32-S3 statt Pico W

Die ursprüngliche Planung sah den Raspberry Pi Pico 2 W (RP2040) mit Pico SDK + CMake vor. Dieser Ansatz wurde verworfen, weil:

- **OTA zu komplex:** RP2040 hat kein eingebautes OTA-Subsystem — jede Update-Logik musste selbst implementiert werden (`ota.c`).
- **Anderer Stack:** Pico SDK + CMake ist inkompatibel mit dem bewährten PlatformIO+ArduinoOTA-Workflow der RFID-Boxen.
- **Clone-Problem:** Die bisherigen ESP32-Nodes (Clones) sterben in der Maschinenumgebung weg. Lösung: genuine Espressif-Module (ESP32-S3-WROOM-1-N16R8) direkt von Mouser/Digikey.

Der ESP32-S3-WROOM-1-N16R8 bietet denselben PlatformIO+ArduinoOTA-Stack wie die RFID-Boxen — ohne Mehraufwand.

---

## DevKit-Details

Die konkreten DevKit-Informationen (Bildbeschreibung, Architekturbild, Komponentenliste) sind zentral gepflegt unter:

* [Dev-Kits: Node und Smart Terminal](Dev-Kits)

---

## Weiterfuehrende Links

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits)
* [Smart Terminal: Dokumentation & Entwicklung](smart-terminal-Dokumentation)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](smart-terminal-3D-Print-Server)
* [Roadmap & Projektstatus](Roadmap)
