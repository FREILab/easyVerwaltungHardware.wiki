# RFID Door PoC – Dokumentation und Entwicklung

Steuerung eines motorisierten Türriegels mit RFID-Authentifizierung. Historisch als Arduino-Sketch (`Programm.ino`); jetzt auf PlatformIO migriert mit sauberem Build-System und Secrets außerhalb des Repositorys.

---

## Überblick

| Eigenschaft | Wert |
|-------------|------|
| **Plattform** | Arduino Uno + Ethernet-Shield (W5100) |
| **Firmware-Pfad** | `firmware/projects/RFID_Door_Poc/` |
| **Konnektivität** | Ethernet (DHCP) |
| **Auth-API** | easyVerwaltung `check_key` (Legacy) |
| **OTA** | ❌ – nicht verfügbar auf Arduino Uno |

> **Phase 2 – Hardware-Upgrade:** OTA und WiFi erfordern einen Wechsel auf ESP32. Bis dahin: Erstflash per USB.

---

## Hardware-Komponenten

| Bauteil | Funktion |
|---------|----------|
| **Arduino Uno** | Haupt-Mikrocontroller |
| **Ethernet-Shield (W5100)** | Netzwerkverbindung |
| **MFRC522** | RFID-Leser (SPI) |
| **A4988 / DRV8825** | Schrittmotor-Treiber |
| **Schrittmotor** | Betätigt den Türriegel |
| **74HC595** | Schieberegister für LEDs, Buzzer, Motor-Enable |
| **Endschalter** | Heimposition des Motors (Riegel eingefahren) |
| **Reed-Kontakt** | Erkennt ob Tür physisch offen ist |
| **Taster Abschließen** | Manuelles Schließen der Tür |
| **Taster Terrasse** | Zukünftige Erweiterung |

---

## Pin-Belegung (Arduino Uno)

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
| Ethernet SS | 10 | Fest durch Ethernet-Shield |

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

Die MAC-Adresse steht auf dem Aufkleber des Ethernet-Shields. Im Quellcode in [src/main.cpp](../firmware/projects/RFID_Door_Poc/src/main.cpp) anpassen:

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

| Schritt | Status | Details |
|---------|--------|---------|
| Legacy Arduino-Sketch | ✅ Archiviert | `RFID_Door_Poc/Programm.ino` |
| PlatformIO-Migration | ✅ Abgeschlossen | Uno + Ethernet, `src/main.cpp`, Secrets via Build-Flags |
| easyVerwaltung-API | 📋 Geplant | neuen `machine_try_login`-Endpoint einbinden |
| Hardware-Upgrade ESP32 | 📋 Geplant | WiFi + OTA erfordern neues Board |
| Custom PCB | 📋 Geplant | Ersetzt Breadboard-Aufbau |

---

## Offene Punkte

- [ ] MAC-Adresse aus Ethernet-Shield-Aufkleber ins Repo dokumentieren
- [ ] Reed-Kontakt-Logik verifizieren (HIGH = offen / LOW = offen?)
- [ ] Terrassen-Taster in State Machine einbinden
- [ ] ESP32-Migration planen (WiFi, OTA, neues API)

---

Zurück zur [Roadmap](Roadmap) · [Architektur-Überblick](Architektur-Ueberblick)
