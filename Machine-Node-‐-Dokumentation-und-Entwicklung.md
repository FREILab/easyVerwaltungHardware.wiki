# Machine Node: Dokumentation & Entwicklung
<a href="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a">
  <img src="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a" alt="node" width="600" />
</a>

Der Machine Node ist das dezentrale Embedded-Modul zur sicheren Freischaltung von Vereinsmaschinen.

## Navigation

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)

---

## Rolle im Gesamtsystem

* Authentifizierung von Nutzern via RFID.
* Sichere Lastfreigabe ueber Relaisstufe.
* Fail-Safe Verhalten bei API-/Netzwerk- oder Firmware-Fehlern.

---

## Sicherheitsrahmen

> [!CAUTION]
> Der Betrieb erfolgt in Umgebungen mit Netzspannung. Aufbau, Messung und Inbetriebnahme duerfen nur qualifiziert und nach Sicherheitsstandard erfolgen.

---

## Technische Leitplanken

* **Controller-Klasse:** RP2040-basierter Node (z. B. Pico 2 WH).
* **Firmware-Prinzip:** Klare Zustandslogik mit Watchdog-Absicherung.
* **Backend-Kopplung:** Stateless Validierung gegen easyVerwaltung-API.
* **Wartung:** Einheitliche Firmware-Basis plus konfigurierbare Geraeteparameter.

---

## Projektstruktur im Repository

Die Firmware befindet sich im Haupt-Repository unter `firmware/projects/`:

```
firmware/
├── lib/
│   └── ProjectAPI/              # Gemeinsame API-Bibliothek (in Arbeit)
├── projects/
│   ├── RFIDBOX_PoC/             # ✅ PlatformIO-Migration (ESP32, MFRC522)
│   │   ├── src/main.cpp         #   Läuft auf alter Hardware
│   │   ├── include/settings.h   #   Maschinen-Konfiguration
│   │   ├── include/secret.h     #   Credentials (gitignoriert)
│   │   └── platformio.ini       #   ESP32 + MFRC522 + ArduinoLog
│   │
│   └── MachineNodes/            # 🔄 Neue Architektur (RP2040/Pico W)
│       ├── src/                 #   Modularer C++-Code
│       │   ├── main/main.cpp    #   Einstiegspunkt
│       │   ├── core/            #   RFIDNode, StateMachine
│       │   ├── rfid/            #   Pn532Reader (PN532 via I2C)
│       │   └── services/        #   API-Client, OTA-Manager
│       ├── include/             #   Konfiguration
│       └── platformio.ini       #   Multi-Env (1P, 3P)
│
hardware/
└── RFIDBOX_Poc/                 # KiCad, CAD, BOM für die RFID-Box
    ├── pcb/                     #   Schaltplan + Board-Layout
    ├── cad/                     #   3D-Druck-Gehäuse
    └── bom/                     #   Stückliste
```

---

## Migrationspfad: Von der alten RFID-Box zum Machine Node

### Phase 0: Legacy (`RFID-Box-3D` — archiviert)
Die ursprüngliche RFID-Box für die 3D-Drucker:
- **ESP32 Dev1** + MFRC522 (SPI)
- Arduino IDE (`.ino`-Datei)
- Alte API: `GET /machine_try_login/{token}/{name}/{id}/{uid}`
- Token in der URL, kein JSON, kein Session-Management

### Phase 1: PlatformIO-PoC (`RFIDBOX_PoC` — läuft)
Migration zu PlatformIO bei gleichbleibender Hardware:
- `platformio.ini` mit automatischen Dependencies
- Trennung von Secrets und Konfiguration
- CI/CD-fähig (GitHub Build Flags)
- **Gleiche API** wie Legacy — nur Build-System modernisiert
- Hardware unverändert: ESP32 + MFRC522

### Phase 2: Neue API + Heartbeat (in Arbeit)
Die neue API ist spezifiziert in `docs/reference/embedded-machine-client-requirements.md`:
- **`POST /api/service/machine/login`** — JSON-Request, Service-Token im Header
- **Heartbeat-Modus**: Regelmäßige Sessions-Verlängerung
- **Single-Modus**: Einmalige Freigabe ohne Session
- Sicher: Kein Token in URLs, keine Secrets in Logs
- Klare Fehlercodes: `QUALIFICATION_MISSING`, `SESSION_TIMEOUT`, etc.

### Phase 3: MachineNodes (in Entwicklung)
Neue Architektur für RP2040 (Pico W / Pico 2 WH):
- **Modularer Aufbau**: RFIDNode-Klasse, Pn532Reader, ApiClient
- **PN532 via I2C** statt MFRC522 (mehr Features, weniger Pins)
- **ArduinoJson** für API-Kommunikation
- **OTA-Update-Manager** für Fleet-Management
- **Custom PCB** mit 230V-Relais und Hutschienenmontage

---

## API-Integration

### Aktuell (PoC)
```cpp
// Alte API: Token in URL, HTTP GET
String url = "http://" + String(SERVER_HOST) 
           + "/machine_try_login/" + AUTHENTICATION_TOKEN 
           + "/" + MACHINE_NAME + "/" + MACHINE_ID + "/" + uid;
http.GET();
```

### Ziel (neue API)
```cpp
// Neue API: JSON-Payload, Token im Header
POST /api/service/machine/login
X-Service-Token: <token>
Content-Type: application/json

{
  "serviceId": "svc_lathe_01",
  "rfid": "04AABBCCDD11",
  "mode": "heartbeat"
}
```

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
#define SERVER_HOST "easyverwaltung.freilab.local"
```

**Vorteile:**
- Server-Upgrade ohne Firmware-Update aller Nodes
- DNS/mDNS-Auflösung ermöglicht flexible Netzwerkkonfiguration
- Fallback auf IP möglich falls DNS nicht verfügbar
- Einheitlich in RFIDBOX_PoC und MachineNodes

### Umsetzung
1. **`SERVER_IP` → `SERVER_HOST`** in `secret.h` und `secret.h.example`
2. **mDNS-Resolver** im `main.cpp` (ESP32 unterstützt `mdns`-Bibliothek)
3. **Fallback-Logik**: Wenn Hostname nicht aufgelöst werden kann → direkte IP als Fallback
4. **Dokumentation** im Wiki aktualisieren

### Konfiguration pro Node
Jede Box bekommt in ihrer `secret.h`:
```cpp
// Server-Hostname (DNS/mDNS) — bei Server-Umzug nur hier ändern
#define SERVER_HOST "easyverwaltung.freilab.local"

// Optional: Fallback-IP falls DNS nicht verfügbar
// #define SERVER_IP_FALLBACK "192.168.178.79"
```

---

## DevKit-Details

Die konkreten DevKit-Informationen (Bildbeschreibung, Architekturbild, Komponentenliste) sind zentral gepflegt unter:

* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)

---

## Weiterfuehrende Links

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)
* [Roadmap & Projektstatus](Roadmap)
