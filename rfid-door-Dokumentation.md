# RFID Door – Dokumentation und Entwicklung

Steuerung eines motorisierten Türriegels mit RFID-Authentifizierung.

---

## Projektübersicht

| Eigenschaft | `DOOR_legacy_ESPArdu` | `DOOR_legacy` | `DOOR_easyVerwaltung` |
|-------------|----------------------|---------------|----------------------|
| **Plattform** | RobotDyn UNO+WiFi R3 (ATmega328P + ESP8266) | Arduino Uno R4 WiFi | Arduino Uno R4 WiFi |
| **Firmware-Pfad** | `firmware/projects/DOOR_legacy_ESPArdu/` | `firmware/projects/DOOR_legacy/` | `firmware/projects/DOOR_easyVerwaltung/` |
| **Konnektivität** | WiFi via ESP8266, OTA + Telnet-Debug | WiFi (onboard, direkte IP, kein mDNS) | WiFi (onboard, mDNS) |
| **Auth-API** | Legacy | Legacy | easyVerwaltung |
| **Status** | ✅ Stabil — [v1.0.0](https://github.com/FREILab/easyVerwaltungHardware/releases/tag/door-legacy-espardu%2Fv1.0.0) | Scheduled for Deletion | 🔧 In Entwicklung |

> **Aktuelles Produktivsystem:** `DOOR_legacy_ESPArdu` (RobotDyn UNO+WiFi R3). `DOOR_legacy` (UNO R4 WiFi) war ein Zwischenschritt und wird nicht weiter betrieben.

---

## Hardware-Komponenten

| Bauteil | Funktion |
|---------|----------|
| **Arduino Uno R4 WiFi** | Haupt-Mikrocontroller + WiFi (ESP32-S3) |
| **MFRC522** | RFID-Leser (SPI) |
| **A4988 / DRV8825** | Schrittmotor-Treiber |
| **Schrittmotor** | Betätigt den Türriegel |
| **74HC595** | Schieberegister für LEDs, Buzzer, Motor-Enable |
| **Endschalter** | Heimposition des Motors (Riegel eingefahren) |
| **Reed-Kontakt** | Erkennt ob Tür physisch offen ist |
| **Taster Abschließen** | Manuelles Schließen der Tür |
| **Taster Terrasse** | Zukünftige Erweiterung |

---

## Pin-Belegung (Arduino Uno R4)

| Signal | Pin | Hinweis |
|--------|-----|---------|
| RFID RST | 5 | |
| RFID SS | 6 | |
| STEP | 2 | |
| DIR | 3 | |
| SR SER | 7 | Schieberegister Serial Data |
| SR RCLK | 8 | Latch |
| SR SRCLK | 9 | Clock |
| Endschalter | A0 | INPUT_PULLUP, aktiv LOW |
| Reed | A1 | INPUT_PULLUP, aktiv LOW |
| Abschließen | A2 | INPUT_PULLUP, aktiv LOW |
| Terrasse | A3 | INPUT_PULLUP, aktiv LOW |

### Schieberegister-Ausgänge (74HC595, aktiv LOW)

| Bit (Q) | Funktion |
|---------|----------|
| Q0 | Motor Enable |
| Q1 | Summer (Buzzer) |
| Q2 | Grüne LED |
| Q3 | Gelbe LED |
| Q4 | Rote LED |

---

## State Machine

```
STANDBY ──(Karte gelesen)──► IDENTIFICATION ──(Auth OK)──► DOOR_OPEN
                                              └─(Auth fail/Fehler)──► RESET ──► STANDBY
STANDBY / DOOR_OPEN ──(Schließ-Taster)──► CLOSING ──► STANDBY
```

| State | LEDs | Bedeutung |
|-------|------|-----------|
| `STANDBY` | Gelb | Wartet auf RFID |
| `IDENTIFICATION` | Gelb + Grün | Server-Check läuft |
| `DOOR_OPEN` | Grün | Tür offen |
| `CLOSING` | Rot + Gelb + Grün | Motor schließt |
| `RESET` | Rot (2 s) | Abgelehnt / Fehler |

### Retry-Logik

Wird zweimal dieselbe Karte gescannt, öffnet `openDoor(forceOpen=true)` den Riegel auch dann, wenn der Endschalter keine Heimposition meldet (z. B. manuell verschobener Riegel).

---

## Projekt-Setup

### 1. Secrets anlegen

```bash
cp platformio.secrets.ini.example platformio.secrets.ini
```

Folgende Felder ausfüllen:

| Key | Beschreibung |
|-----|-------------|
| `server_ip` | IP oder Hostname des easyVerwaltung-Servers |
| `auth_token` | API-Token |
| `machine_id` | z. B. `tuer-01` |
| `wifi_ssid` | WLAN-Netzwerkname |
| `wifi_password` | WLAN-Passwort |
| `ota_ip_door_01` | Aktuelle IP von Tür 1 (für OTA-Upload) |
| `ota_ip_door_02` | Aktuelle IP von Tür 2 (für OTA-Upload) |

### 2. Erstflash per USB

Doppelklick auf Reset-Knopf (orange LED pulsiert) → sofort uploaden:

```bash
pio run -e door_01_usb --target upload
```

### 3. MAC-Adresse ermitteln

Der Serial Monitor (9600 Baud) gibt beim Start die MAC-Adresse aus:

```
Verbunden, IP: 10.30.x.x
MAC: AA:BB:CC:DD:EE:FF
[OTA] Bereit: tuer-01
```

Die MAC-Adresse für eine **DHCP-Reservation** im Router eintragen — so bekommt das Board immer dieselbe IP und `ota_ip_door_01` muss nicht geändert werden.

### 4. OTA-Upload

```bash
pio run -e door_01_ota --target upload
```

---

## Environments (`platformio.ini`)

| Environment | Ziel | Upload |
|-------------|------|--------|
| `door_01_usb` | Tür 1 | USB (sam-ba, Doppel-Reset nötig) |
| `door_02_usb` | Tür 2 | USB |
| `door_01_ota` | Tür 1 | WiFi (via `ota_ip_door_01` aus secrets) |
| `door_02_ota` | Tür 2 | WiFi (via `ota_ip_door_02` aus secrets) |

---

## OTA-Implementierung

Der Arduino Uno R4 WiFi läuft auf `renesas-ra` — PlatformIO hat hierfür kein natives OTA-Protokoll wie `espota` (ESP32). Stattdessen:

- Firmware: `jandrassy/ArduinoOTA` mit `WiFiS3` und `InternalStorage`
- Upload-Script: `upload_ota.py` (Python, direktes HTTP auf Port 65280)

**Warum kein mDNS (`tuer-01.local`)?**  
Der ESP32-S3 WiFi-Koprozessor exponiert kein natives mDNS nach außen. Die Software-mDNS-Implementierung von `jandrassy/ArduinoOTA` via UDP-Multicast funktioniert auf verwalteten Netzwerken (Multicast-Blockierung) nicht zuverlässig. Daher wird die IP direkt in `platformio.secrets.ini` gepflegt. Langfristige Lösung: DHCP-Reservation im Router.

---

## Migrationspfad

| Schritt | Projekt | Status | Details |
|---------|---------|--------|---------|
| Legacy Arduino-Sketch | — | ✅ Archiviert | Arduino Uno + Ethernet, proprietäre API |
| PlatformIO + Uno R4 WiFi | `DOOR_legacy` | ✅ — Scheduled for Deletion | Zwischenschritt; abgelöst durch `DOOR_legacy_ESPArdu` |
| Neues Tür-System (ATmega + ESP8266) | `DOOR_legacy_ESPArdu` | ✅ Abgeschlossen | RobotDyn UNO+WiFi R3, Legacy-API, OTA + Telnet, beide Türen — v1.0.0 |
| easyVerwaltung-API | `DOOR_easyVerwaltung` | 🔧 In Entwicklung | UNO R4 WiFi, `POST /api/service/machine/login` |
| Custom PCB | — | 📋 Geplant | Ersetzt Breadboard-Aufbau; Pin-Belegung zu finalisieren |

---

## Offene Punkte

- [ ] DHCP-Reservation im Router einrichten → feste IP, kein manuelles Pflegen von `ota_ip_door_01`
- [ ] Reed-Kontakt-Logik verifizieren (HIGH = offen / LOW = offen?)
- [ ] Terrassen-Taster in State Machine einbinden
- [ ] Migration auf `DOOR_easyVerwaltung` (neue API)

---

Zurück zur [Roadmap](Roadmap) · [Architektur-Überblick](Architektur-Ueberblick)
