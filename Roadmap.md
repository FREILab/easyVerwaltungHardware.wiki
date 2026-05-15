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
| Tür 1 auf OTA-Firmware flashen | ✅ Abgeschlossen | `DOOR_legacy`-Firmware, in Beobachtungsphase |
| Tür 2 auf OTA-Firmware flashen | 🟡 Nächster Schritt | Nach erfolgreicher Beobachtungsphase Tür 1 |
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

🟡 = sofort anpackbar &nbsp;·&nbsp; ✅ = abgeschlossen &nbsp;·&nbsp; 🎯 = gemeinsamer Meilenstein

<div style="display: flex; flex-wrap: wrap; gap: 20px;">

<div style="flex: 1; min-width: 300px; max-width: 400px;">

**⚙️ RFID Box · ESP32**
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'width': '100%', 'maxWidth': '400px'}, 'flowchart': {'direction': 'TB'}}}%%
flowchart TB
    ota["✅ OTA + Hostname"] --> eflash["🟡 Nodes flashen"] --> ms(["🎯 easyVerwaltung"]) --> easy["easyVerwaltung API"] --> heart["Heartbeat"] --> fleet["Fleet Migration"] --> manifest["Manifest Server"] --> pullota["Pull-OTA Rollout"]
    style ota     fill:#22c55e,color:#fff,stroke:#16a34a
    style eflash  fill:#f59e0b,color:#fff,stroke:#d97706
    style ms      fill:#6366f1,color:#fff,stroke:#4f46e5
```

</div>

<div style="flex: 1; min-width: 300px; max-width: 400px;">

**🚪 RFID Door · Arduino Uno R4**
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'width': '100%', 'maxWidth': '400px'}, 'flowchart': {'direction': 'TB'}}}%%
flowchart TB
    dpio["✅ Legacy archiviert"] --> dr4["✅ PlatformIO + OTA"] --> dflash1["✅ Tür 1\ngeflasht"] --> dflash2["🟡 Tür 2\nflashen"] --> ms(["🎯 easyVerwaltung"]) --> deasy["easyVerwaltung API"] --> dpcb["Custom PCB"]
    style dpio    fill:#22c55e,color:#fff,stroke:#16a34a
    style dr4     fill:#22c55e,color:#fff,stroke:#16a34a
    style dflash1 fill:#22c55e,color:#fff,stroke:#16a34a
    style dflash2 fill:#f59e0b,color:#fff,stroke:#d97706
    style ms      fill:#6366f1,color:#fff,stroke:#4f46e5
```

</div>

<div style="flex: 1; min-width: 300px; max-width: 400px;">

**🆕 Machine Node · Pico W**
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'width': '100%', 'maxWidth': '400px'}, 'flowchart': {'direction': 'TB'}}}%%
flowchart TB
    ms(["🎯 easyVerwaltung"]) --> devkit["🟡 Dev-Kit aufbauen"] --> fwbase["Firmware Grundgerüst"] --> fwota["OTA Firmware"] --> apiclient["easyVerwaltung API-Client"] --> pcb["Custom PCB"]
    style ms     fill:#6366f1,color:#fff,stroke:#4f46e5
    style devkit fill:#f59e0b,color:#fff,stroke:#d97706
```

</div>

<div style="flex: 1; min-width: 300px; max-width: 400px;">

**🔬 Lasersaur HMI · Arduino Mega**
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'width': '100%', 'maxWidth': '400px'}, 'flowchart': {'direction': 'TB'}}}%%
flowchart TB
    slegacy["✅ Legacy archiviert"] --> spio["🟡 PlatformIO Migration"] --> ms(["🎯 easyVerwaltung"]) --> seasy["easyVerwaltung API"]
    style slegacy fill:#22c55e,color:#fff,stroke:#16a34a
    style spio    fill:#f59e0b,color:#fff,stroke:#d97706
    style ms      fill:#6366f1,color:#fff,stroke:#4f46e5
```

</div>

<div style="flex: 1; min-width: 300px; max-width: 400px;">

**🖥️ Smart Terminal · Raspberry Pi**
```mermaid
%%{init: {'themeVariables': {'fontSize': '16px', 'width': '100%', 'maxWidth': '400px'}, 'flowchart': {'direction': 'TB'}}}%%
flowchart TB
    stkit["🟡 Dev-Kit aufbauen"] --> docker["Docker Stack"] --> image["SD-Image Build"] --> gcode["G-Code Handling"] --> ms(["🎯 easyVerwaltung"]) --> accounting["Abrechnungssystem"]
    style stkit fill:#f59e0b,color:#fff,stroke:#d97706
    style ms    fill:#6366f1,color:#fff,stroke:#4f46e5
```

</div>

</div>
