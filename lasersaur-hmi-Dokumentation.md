# Lasersaur HMI – Dokumentation und Entwicklung

Sensorik-Board für den Lasersaur-Laserschneider. Überwacht Kühlwassertemperaturen, Luftdruckdifferenzen über die Filtereinheiten, Wasserdurchfluss und Spiegeltemperaturen. Schaltet die Laserröhre bei Grenzwertüberschreitung über optische Relais ab.

---

## Projektübersicht

| Eigenschaft | `LASERSAUR_HMI_legacy` | `LASERSAUR_HMI_ESPArdu` | `LASERSAUR_HMI_easyVerwaltung` |
|-------------|------------------------|--------------------------|-------------------------------|
| **Plattform** | Arduino Mega 2560 | Mega2560 WiFi R3 (ATmega2560 + ESP8266) | Arduino Giga R1 WiFi (STM32H747) |
| **Konnektivität** | Ethernet (Ethernet2-Shield) | WiFi via ESP8266, OTA + Telnet-Debug | WiFi (integriert) |
| **Server-API** | Legacy HTTP-POST | Legacy | easyVerwaltung API |
| **OTA** | ❌ nicht verfügbar | ✅ ESP8266 OTA + Telnet | ✅ ArduinoOTA via WiFi |
| **Firmware-Pfad** | `firmware/projects/LASERSAUR_HMI_legacy/` | `firmware/projects/LASERSAUR_HMI_ESPArdu/` | `firmware/projects/LASERSAUR_HMI_easyVerwaltung/` |
| **Status** | ✅ Stabil (nicht mit neuem Server getestet) — wird ersetzt | 🟡 Implementiert, nicht getestet | 🔧 In Entwicklung |

> **Aktueller Stand:** `LASERSAUR_HMI_legacy` (Mega + Ethernet) läuft stabil, wurde aber noch nicht mit dem neuen Server getestet und wird direkt durch `LASERSAUR_HMI_ESPArdu` ersetzt. Die Timer-Register-Konfiguration (`TCCR1A`, `TIMSK0/1`, `OCR0A`) ist AVR-spezifisch und muss für den STM32H747 des Giga R1 WiFi in `LASERSAUR_HMI_easyVerwaltung` vollständig neu implementiert werden.

---

## Hardware-Komponenten

| Bauteil | Funktion |
|---------|----------|
| **Arduino Mega 2560** (legacy) / **Giga R1 WiFi** (easyVerwaltung) | Haupt-Mikrocontroller |
| **Ethernet2-Shield** (nur legacy) | Netzwerkverbindung |
| **Adafruit MPL3115A2 (×4)** | Luftdrucksensoren (über I2C-Mux) |
| **Adafruit MCP9808 (×4)** | Temperaturmessung Lasersaur-Spiegel |
| **I2C-Mux TCA9548A** | Multiplexer für mehrere I2C-Geräte gleicher Adresse |
| **LiquidCrystal_I2C** | LCD-Anzeige |
| **Optische Relais** | Abschaltung Laserröhre und Kompressor |

---

## Gemessene Werte

| Kanal | Beschreibung | Abschaltkriterium |
|-------|-------------|-------------------|
| `WaterBT` | Kühlwassertemperatur vor der Röhre | Ja |
| `WaterAT` | Kühlwassertemperatur nach der Röhre | Ja |
| `PresF1` | Druckdifferenz Grobfilter | — |
| `PresF2` | Druckdifferenz Feinfilter | — |
| `PresF3` | Druckdifferenz Aktivkohlefilter | — |
| `WaterFlow` | Wasserdurchfluss vom Chiller | Ja |
| `T1`–`T4` | Spiegeltemperaturen (Laserstrahlengang) | Ja (Temperaturgradient) |

---

## State Machine / Fehlerlogik

Überschreiten Temperatur, Durchfluss oder Temperaturgradient definierte Schwellwerte, werden Fehler-Flags gesetzt (`Errors`). Die LCD-Anzeige wechselt in den Fehleranzeigemodus und die Laserröhre wird über das optische Relais abgeschaltet.

---

## Projekt-Setup (LASERSAUR_HMI_legacy)

### 1. Secrets anlegen

```bash
cp platformio.secrets.ini.example platformio.secrets.ini
# server_host und auth_token eintragen
```

### 2. Bauen und Flashen

```bash
pio run -e lasersaur_hmi_usb --target upload
```

### 3. Seriellen Monitor

```bash
pio device monitor   # 115200 Baud
```

---

## Migrationspfad

| Schritt | Projekt | Status | Details |
|---------|---------|--------|---------|
| Legacy Arduino-Sketch | — | ✅ Archiviert | Arduino Mega + Ethernet2, proprietäre HTTP-POST API |
| PlatformIO-Migration | `LASERSAUR_HMI_legacy` | ✅ Abgeschlossen | Arduino Mega + Ethernet-Shield, stabil — noch nicht mit neuem Server getestet; wird durch `LASERSAUR_HMI_ESPArdu` ersetzt |
| Neues HMI-Board (ATmega + ESP8266) | `LASERSAUR_HMI_ESPArdu` | 🟡 Implementiert, nicht getestet | Mega2560 WiFi R3 (ATmega2560 + ESP8266), Legacy-API, OTA + Telnet-Debug |
| easyVerwaltung-API | `LASERSAUR_HMI_easyVerwaltung` | 🔧 In Entwicklung | Arduino Giga R1 WiFi, OTA, AVR-Timer neu implementieren |

---

Zurück zur [Roadmap](Roadmap) · [Architektur-Überblick](Architektur-Ueberblick)
