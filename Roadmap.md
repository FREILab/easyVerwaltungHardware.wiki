# Roadmap & Projektstatus

Übersicht über den aktuellen Reifegrad des Gesamtsystems und der einzelnen Hardware-Module.

---

## Gesamtsystem

| Phase | Status | Beschreibung |
|-------|--------|-------------|
| **Phase 0: Legacy** | ✅ Abgeschlossen | Alte RFID-Box (ESP32, Arduino IDE, MFRC522, proprietäre API) |
| **Phase 1: Foundation** | 🔄 Aktiv | PlatformIO-Migration, OTA, Hostname-Migration, neue API |
| **Phase 2: Modularisierung** | 📋 Geplant | MachineNode mit RP2040, lib/ProjectAPI, OTA-Fleet-Management |
| **Phase 3: Skalierung** | 📋 Geplant | Multi-Node-Flotte, Smart-Terminal-Integration, CI/CD |

---

## RFID Box (ESP32)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Legacy RFID-Box (ESP32) | ✅ Abgeschlossen | ESP32 + MFRC522, Arduino IDE, HTTP-GET-Auth |
| PlatformIO-Migration | ✅ Abgeschlossen | `firmware/projects/RFID_BOX_legacy/`, Secrets getrennt, CI/CD-fähig |
| OTA-Integration | ✅ Abgeschlossen | `ArduinoOTA` aktiv, jeder Node hat eigenen OTA-Hostname |
| IP → Hostname | ✅ Abgeschlossen | `SERVER_HOST` statt hardcoded IP, kein Reflash bei Server-Wechsel |
| Alle RFID-Box-Nodes auf OTA-Firmware flashen | 🟡 Nächster Schritt | Alle physischen Geräte mit `RFID_BOX_legacy`-Firmware bespielen |
| easyVerwaltung-API (`RFID_BOX_easyVerwaltung`) | 📋 Geplant | Implementiert, ungetestet — auf Hardware validieren |
| OTA-Fleet-Management | 📋 Geplant | Manifest-Server, A/B-Updates, Channel-Rollouts |

## RFID Door (Arduino Uno R4)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Legacy Arduino-Sketch | ✅ Abgeschlossen | Arduino Uno + Ethernet, proprietäre API, `Programm.ino` archiviert |
| PlatformIO-Migration (`DOOR_legacy`) | ✅ Abgeschlossen | Arduino Uno R4 WiFi, Ethernet-Shield entfällt, WiFi, Legacy-API |
| OTA-Integration | ✅ Abgeschlossen | ArduinoOTA aktiv, WDT, WiFi-Reconnect, Blocking-Timeouts — 24/7-stabil |
| Door-Node auf OTA-Firmware flashen | 🟡 Nächster Schritt | Physisches Gerät dauerhaft mit `DOOR_legacy`-Firmware bespielen |
| easyVerwaltung-API (`DOOR_easyVerwaltung`) | 📋 Geplant | `POST /api/service/machine/login`, eigenes Projekt |
| Custom PCB | 📋 Geplant | Ersetzt Breadboard-Aufbau; Pin-Belegung zu finalisieren |

## Machine Node (Pico W)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Dev-Kit aufbauen | 🔄 In Entwicklung | Pico W + PN532 verdrahten, Firmware-Grundgerüst |
| OTA-Firmware | 📋 Geplant | WDT, WiFi-Reconnect, Stabilität — direkt easyVerwaltung-ready |
| easyVerwaltung-API | 📋 Geplant | `POST /api/service/machine/login`, API-Client |
| Custom PCB | 📋 Geplant | Ersetzt Breadboard-Aufbau |

## Lasersaur HMI (Arduino Mega)

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Legacy Arduino-Sketch | ✅ Abgeschlossen | Arduino Mega + Ethernet2, proprietäre HTTP-POST API, `Lasersaur HMI_Software.ino` archiviert |
| PlatformIO-Migration (`LASERSAUR_HMI_legacy`) | 🟡 Nächster Schritt | Arduino Mega, Ethernet2-Shield bleibt, Legacy-API, `SERVER_HOST` statt IP |
| easyVerwaltung-API (`LASERSAUR_HMI_easyVerwaltung`) | 📋 Geplant | Giga R1 WiFi, OTA via ArduinoOTA, AVR-Timer neu implementieren |

## Smart Terminal

| Meilenstein | Status | Details |
|-------------|--------|---------|
| 3D-Print-Broker-Spezifikation | ✅ Abgeschlossen | Vollständige Feature-Spezifikation inkl. UI/UX |
| Dev-Kit aufbauen | 🔄 In Entwicklung | Raspberry Pi aufsetzen, Docker-Stack zum Laufen bringen |
| Docker-Stack-Design | 📋 Geplant | Proxy, Accounting, UI, Device-Agent |
| SD-Image-Build | 📋 Geplant | pi-gen-basiertes Image mit Kiosk-Modus |
| G-Code Handling | 📋 Geplant | G-Code-Verarbeitung und Weiterleitung an Drucker |
| Abrechnungssystem (easyVerwaltung) | 📋 Geplant | Druckjobs erfassen und über easyVerwaltung abrechnen |

## Main Terminal

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Konzeptphase | 📋 Geplant | Industrie-PC/x86, Scanner, Drucker |

---

## Arbeitspakete & Abhängigkeiten

🟡 = sofort anpackbar &nbsp;·&nbsp; ✅ = abgeschlossen &nbsp;·&nbsp; gestrichelt = Erfahrung/Wissen fließt rüber

```mermaid
flowchart LR

    subgraph esp32["⚙️ RFID Box · ESP32"]
        direction LR
        ota["✅ OTA + Hostname\nRFID_BOX_legacy"]
        eflash["🟡 Alle Nodes flashen\nDeployment"]
        easy["easyVerwaltung API\nRFID_BOX_easyVerwaltung"]
        heart["Heartbeat-Modus"]
        fleet["Alle Boxen\nmigrieren"]
        manifest["Manifest-Server\naufsetzen"]
        pullota["Pull-OTA\nRollout"]
        ota --> eflash
        easy --> heart --> fleet --> manifest --> pullota
    end

    subgraph door["🚪 RFID Door · Arduino Uno R4"]
        direction LR
        dpio["✅ Legacy-Sketch\narchiviert"]
        dr4["✅ PlatformIO + OTA\nDOOR_legacy"]
        dflash["🟡 Node flashen\nDeployment"]
        deasy["easyVerwaltung API\nDOOR_easyVerwaltung"]
        dpcb["Custom PCB\nDesign + Fertigung"]
        dpio --> dr4 --> dflash
        deasy --> dpcb
    end

    subgraph picow["🆕 Machine Node · Pico W"]
        direction LR
        devkit["🟡 Dev-Kit aufbauen\nPico W + PN532"]
        fwbase["Firmware-Grundgerüst\nWiFi · RFID · States"]
        fwota["OTA-Firmware\nWDT · Reconnect · Stabilität"]
        apiclient["API-Client\neasyVerwaltung"]
        pcb["Custom PCB\nDesign + Fertigung"]
        devkit --> fwbase --> fwota --> apiclient --> pcb
    end

    subgraph sammel["🔬 Lasersaur HMI · Arduino Mega"]
        direction LR
        slegacy["✅ Legacy-Sketch\narchiviert"]
        spio["🟡 PlatformIO-Migration\nLASERSAUR_HMI_legacy"]
        seasy["easyVerwaltung API\nLASERSAUR_HMI_easyVerwaltung"]
        slegacy --> spio
    end

    subgraph st["🖥️ Smart Terminal · Raspberry Pi"]
        direction LR
        stkit["🟡 Dev-Kit aufbauen\nRaspberry Pi"]
        docker["Docker Stack\nimplementieren"]
        image["SD-Image Build\npi-gen"]
        gcode["G-Code Handling"]
        accounting["Abrechnungssystem\neasyVerwaltung"]
        stkit --> docker --> image --> gcode --> accounting
    end

    milestone(["🎯 easyVerwaltung\nAPI-Migration"])

    eflash  --> milestone
    dflash  --> milestone
    spio    --> milestone

    milestone --> easy
    milestone --> deasy
    milestone --> devkit
    milestone --> seasy

    easy -. "API-Erfahrung" .-> apiclient
    easy -. "API-Erfahrung" .-> deasy

    style ota       fill:#22c55e,color:#fff,stroke:#16a34a
    style dpio      fill:#22c55e,color:#fff,stroke:#16a34a
    style dr4       fill:#22c55e,color:#fff,stroke:#16a34a
    style slegacy   fill:#22c55e,color:#fff,stroke:#16a34a
    style eflash    fill:#f59e0b,color:#fff,stroke:#d97706
    style dflash    fill:#f59e0b,color:#fff,stroke:#d97706
    style stkit     fill:#f59e0b,color:#fff,stroke:#d97706
    style milestone fill:#6366f1,color:#fff,stroke:#4f46e5
```

---

## Geplante Hardware-Module

* **RFID-Schrank-/Schublade-Steuerungsmodul** — Kompaktes RFID-Modul zur Authentifizierung und automatisierten Öffnung von Schränken und Schubladen. Ähnlich wie der Machine Node, aber spezialisiert auf Elektroschlösser.

---

Schneller Einstieg für neue Mitwirkende: [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
