# Roadmap & Projektstatus

Übersicht über den aktuellen Reifegrad des Gesamtsystems und der einzelnen Hardware-Module.

---

## Gesamtsystem

| Phase | Status | Beschreibung |
|-------|--------|-------------|
| **Phase 0: Legacy** | ✅ Abgeschlossen | Alte RFID-Box (ESP32, Arduino IDE, MFRC522, proprietäre API) |
| **Phase 1: Foundation** | 🔄 Aktiv | PlatformIO-Migration, OTA, Hostname-Migration, neue API |
| **Phase 2: Modularisierung** | 📋 Geplant | MachineNodes mit RP2040, lib/ProjectAPI, OTA-Fleet-Management |
| **Phase 3: Skalierung** | 📋 Geplant | Multi-Node-Flotte, Smart-Terminal-Integration, CI/CD |

---

## Machine Node

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Legacy RFID-Box (ESP32) | ✅ Abgeschlossen | ESP32 + MFRC522, Arduino IDE, HTTP-GET-Auth |
| PlatformIO-Migration | ✅ Abgeschlossen | `firmware/projects/RFIDBOX_PoC/`, Secrets getrennt, CI/CD-fähig |
| OTA-Integration | ✅ Abgeschlossen | `ArduinoOTA` aktiv, jeder Node hat eigenen OTA-Hostname |
| IP → Hostname | ✅ Abgeschlossen | `SERVER_HOST` statt hardcoded IP, kein Reflash bei Server-Wechsel |
| Neue API — erste Box | 🎯 Nächster Schritt | `tryLoginID()` durch `POST /api/service/machine/login` ersetzen |
| MachineNodes — Dev-Kit aufbauen | 🔄 In Entwicklung | Pico W + PN532 verdrahten, Firmware-Grundgerüst |
| OTA-Fleet-Management | 📋 Geplant | Manifest-Server, A/B-Updates, Channel-Rollouts |

## Smart Terminal

| Meilenstein | Status | Details |
|-------------|--------|---------|
| 3D-Print-Broker-Spezifikation | ✅ Abgeschlossen | Vollständige Feature-Spezifikation inkl. UI/UX |
| Dev-Kit aufbauen | 🔄 In Entwicklung | Raspberry Pi aufsetzen, Docker-Stack zum Laufen bringen |
| Docker-Stack-Design | 📋 Geplant | Proxy, Accounting, UI, Device-Agent |
| SD-Image-Build | 📋 Geplant | pi-gen-basiertes Image mit Kiosk-Modus |

## Main Terminal

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Konzeptphase | 📋 Geplant | Industrie-PC/x86, Scanner, Drucker |

---

## Arbeitspakete & Abhängigkeiten

🟡 = sofort anpackbar &nbsp;·&nbsp; ✅ = abgeschlossen &nbsp;·&nbsp; gestrichelt = Erfahrung/Wissen fließt rüber

```mermaid
flowchart LR

    subgraph esp32["⚙️ Alte Box · ESP32"]
        direction LR
        ota["✅ OTA + Hostname"]
        api1["🟡 API-Migration\neine Box"]
        heart["Heartbeat-Modus"]
        fleet["Alle Boxen\nmigrieren"]
        manifest["Manifest-Server\naufsetzen"]
        pullota["Pull-OTA\nRollout"]
        ota --> api1 --> heart --> fleet --> manifest --> pullota
    end

    subgraph picow["🆕 Machine Node · Pico W"]
        direction LR
        devkit["🟡 Dev-Kit aufbauen\nPico W + PN532"]
        fwbase["Firmware-Grundgerüst\nWiFi · RFID · States"]
        apiclient["API-Client\neasyVerwaltung"]
        pcb["Custom PCB\nDesign + Fertigung"]
        devkit --> fwbase --> apiclient --> pcb
    end

    subgraph st["🖥️ Smart Terminal · Raspberry Pi"]
        direction LR
        stkit["🟡 Dev-Kit aufbauen\nRaspberry Pi"]
        docker["Docker Stack\nimplementieren"]
        image["SD-Image Build\npi-gen"]
        stkit --> docker --> image
    end

    api1 -. "API-Erfahrung" .-> apiclient

    style ota       fill:#22c55e,color:#fff,stroke:#16a34a
    style api1      fill:#f59e0b,color:#fff,stroke:#d97706
    style devkit    fill:#f59e0b,color:#fff,stroke:#d97706
    style stkit     fill:#f59e0b,color:#fff,stroke:#d97706
```

---

## Geplante Hardware-Module

* **RFID-Schrank-/Schublade-Steuerungsmodul** — Kompaktes RFID-Modul zur Authentifizierung und automatisierten Öffnung von Schränken und Schubladen. Ähnlich wie der Machine Node, aber spezialisiert auf Elektroschlösser.

---

Schneller Einstieg für neue Mitwirkende: [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
