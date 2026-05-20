# Lasersaur HMI – Dokumentation und Entwicklung

Sensorik-Board für den Lasersaur-Laserschneider. Überwacht Kühlwassertemperaturen, Luftdruckdifferenzen über die Filtereinheiten, Wasserdurchfluss und Spiegeltemperaturen. Schaltet die Laserröhre bei Grenzwertüberschreitung über optische Relais ab.

---

## Projektübersicht

| Eigenschaft | `LASERSAUR_HMI_legacy` | `LASERSAUR_HMI_easyVerwaltung` |
|-------------|------------------------|-------------------------------|
| **Plattform** | Arduino Mega 2560 | Arduino Giga R1 WiFi (STM32H747) |
| **Konnektivität** | Ethernet (Ethernet2-Shield) | WiFi (integriert) |
| **Server-API** | Legacy HTTP-POST `/log` | easyVerwaltung API |
| **OTA** | ❌ – nicht verfügbar | ✅ ArduinoOTA via WiFi |
| **Firmware-Pfad** | `firmware/projects/LASERSAUR_HMI_legacy/` | `firmware/projects/LASERSAUR_HMI_easyVerwaltung/` |
| **Status** | 🟡 PlatformIO-Migration | 📋 Geplant |

> **Hinweis zur Migration:** Die Timer-Register-Konfiguration (`TCCR1A`, `TIMSK0/1`, `OCR0A`) im Legacy-Code ist AVR-spezifisch und muss für den STM32H747 des Giga R1 WiFi vollständig neu implementiert werden.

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
| Legacy Arduino-Sketch | — | ✅ Archiviert | `LASERSAUR_HMI_legacy/src/main.cpp`, Arduino Mega + Ethernet2 |
| PlatformIO-Migration | `LASERSAUR_HMI_legacy` | 🟡 Nächster Schritt | Arduino Mega, Ethernet2 bleibt, `SERVER_HOST` statt IP |
| easyVerwaltung-API | `LASERSAUR_HMI_easyVerwaltung` | 📋 Geplant | Giga R1 WiFi, OTA, AVR-Timer neu implementieren |

---

Zurück zur [Roadmap](Roadmap) · [Architektur-Überblick](projekt/Architektur-Ueberblick)
