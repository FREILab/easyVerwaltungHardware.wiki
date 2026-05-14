# RFID Door – Dokumentation und Entwicklung

Steuerung eines motorisierten Türriegels mit RFID-Authentifizierung. Historisch als Arduino-Sketch (`Programm.ino`); schrittweise Migration zu PlatformIO auf Arduino Uno R4 mit anschließender API-Modernisierung.

---

## Überblick

| Eigenschaft | Wert |
|-------------|------|
| **Plattform** | Arduino Uno R4 WiFi |
| **Firmware-Pfad** | `firmware/projects/DOOR_legacy/` |
| **Konnektivität** | WiFi (ESP32-S3 Koprozessor) |
| **Auth-API** | easyVerwaltung `check_key` (Legacy) |
| **OTA** | ✅ ArduinoOTA über WiFi |

> **Board-Upgrade:** Der Arduino Uno wird durch einen Uno R4 WiFi ersetzt; das Ethernet-Shield entfällt. Netzwerkverbindung läuft über das eingebaute WiFi-Modul. Erstflash per USB, danach OTA-fähig.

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
# server_ip, auth_token und machine_id eintragen
```

### 2. MAC-Adresse prüfen

Die MAC-Adresse steht auf dem Aufkleber des Ethernet-Shields. Im Quellcode in [src/main.cpp](../firmware/projects/DOOR_legacy/src/main.cpp) anpassen:

```cpp
byte mac[] = { 0x74, 0xD0, 0x2B, 0x19, 0x0E, 0x48 };
```

### 3. Bauen und Flashen

```bash
pio run -e door_01_usb --target upload
```

### 4. Seriellen Monitor

```bash
pio device monitor   # 9600 Baud
```

---

## Environments (platformio.ini)

| Environment | Ziel | Upload |
|-------------|------|--------|
| `door_01_usb` | Tür 1 | USB |
| `door_02_usb` | Tür 2 | USB |

---

## Migrationspfad

| Schritt | Projekt | Status | Details |
|---------|---------|--------|---------|
| Legacy Arduino-Sketch | — | ✅ Archiviert | `DOOR_legacy/Programm.ino`, Arduino Uno + Ethernet |
| PlatformIO + Uno R4 WiFi | `DOOR_legacy` | 🟡 Nächster Schritt | Arduino Uno R4 WiFi, Ethernet-Shield entfällt, WiFi + ArduinoOTA, `SERVER_HOST` statt IP, Legacy-API |
| easyVerwaltung-API | `DOOR_easyVerwaltung` | 📋 Geplant | `POST /api/service/machine/login`, eigenes Projekt |
| Custom PCB | — | 📋 Geplant | Ersetzt Breadboard-Aufbau; Pin-Belegung zu finalisieren |

---

## Offene Punkte

- [ ] MAC-Adresse aus Ethernet-Shield-Aufkleber ins Repo dokumentieren
- [ ] Reed-Kontakt-Logik verifizieren (HIGH = offen / LOW = offen?)
- [ ] Terrassen-Taster in State Machine einbinden
- [ ] `DOOR_legacy`: platformio.ini auf `uno_r4_wifi` einstellen, WiFiS3-Bibliothek einbinden
- [ ] `SERVER_HOST` (Netname) statt hardcoded IP in `secret.h` — analog zu `RFID_BOX_legacy`
- [ ] MAC-Adresse aus Ethernet-Shield-Aufkleber sichern (für Dokumentation), Shield danach entfernen

---

Zurück zur [Roadmap](Roadmap) · [Architektur-Überblick](Architektur-Ueberblick)
