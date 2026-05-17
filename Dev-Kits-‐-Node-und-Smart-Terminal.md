# Dev-Kits: Node und Smart Terminal

Diese Seite fasst die beiden Entwicklungs-Kits kompakt zusammen.

## Navigation

* [Home](Home)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)

---

## 1) Machine Node DevKit

### Bild-Beschreibung

Kompakter Laboraufbau auf isolierender Grundplatte mit klarer Trennung in zwei Zonen:
* **Links (High-Voltage-Zone):** Trafo, Relais und 230V-Klemmen.
* **Rechts (Logic-Zone):** ESP32-S3-WROOM-1-N16R8 (Pins angelötet), PN532-Reader, OLED und Debug-Anschluesse.
* **Signalfluss:** RFID-Scan -> API-Check -> Relais-Freigabe -> Statusanzeige auf OLED/LED.

### Architektur-Bild

/TBD/

### Komponenten

| Kategorie | Komponente | Details |
| :--- | :--- | :--- |
| **Stromversorgung & Schutz** | Printtrafo | 1 VA, 24 V, 42 mA, RM 20 mm |
| | Brückengleichrichter | 80 V, 5 A |
| | Elektrolytkondensator (Elko) | Radial, 1.000 µF, 50 V |
| | DC/DC-Wandler (5 V) | TSR 1E, 1 A, 7-36/5.0 VDC |
| | DC/DC-Wandler (3,3 V) | R-78, 4,5-36 Vin, 3,3 Vout, 1000 mA |
| | Sicherungshalter | SCI 5x20 mm, Kabelmontage |
| **Mikrocontroller** | Zentraleinheit | ESP32-S3-WROOM-1-N16R8 (16 MB Flash, PCB-Antenne, Pins angelötet) |
| **Sensorik & Eingabe** | RFID/NFC-Modul | PN532 (SPI), inkl. Karte & Dongle |
| | Bedienelemente | 5x Tastermodul (bunte Drucktaster) |
| **Anzeige & Akustik** | Display | 0.91" 128x32 OLED Modul (weiß), I2C Interface |
| | LED-Ring | NeoPixel Ring mit 12 WS2812 5050 RGB LEDs |
| | Signalgeber | Aktiver Buzzer 3,3 V - 5 V (10 Stück) |
| **Aktorik (Schaltmodule)** | Relais (2-Kanal) | Soldered Modul, 30 V DC / 250 V AC, 10 A |
| | Relais (4-Kanal) | Low-Level Trigger Modul, 3.3 V / 3 V |
| **Signalverarbeitung** | Pegelwandler | I2C Level Konverter, 3.3 V - 5 V, bidirektional, 2-Kanal |

---

## 2) Smart Terminal DevKit

### Bild-Beschreibung

Interaktiver Kiosk-Aufbau mit Touch-Display, RFID-Eingabe und Docker-Services auf Raspberry Pi:
* **Frontend-Ebene:** Vollbild-Kiosk fuer Bedienung.
* **Service-Ebene:** Queue-, Accounting- und Device-Logik in Containern.
* **Integration:** Druck- oder Werkstatt-Workflows ueber API-Anbindung.

### Architektur-Bild

/TBD/

### Komponenten

| Kategorie | Komponente | Details |
| :--- | :--- | :--- |
| **Recheneinheit & Kühlung** | Raspberry Pi 5 | Deutlicher Performance-Schub für ein flüssiges UI-Erlebnis. |
| | Pi 5 Active Cooler | Absolut notwendig für den thermisch stabileren 24/7-Betrieb des Pi 5. |
| | Offizielles USB-C Netzteil (27W) | Stellt sicher, dass Pi 5 und alle Peripheriegeräte (NFC, LED, Display) genug Strom bekommen. |
| **Anzeige & Interaktion** | 5" DSI Capacitive Touch Display | Hochauflösend (720x1280), IPS-Panel mit Optical Bonding für beste Blickwinkel und Kontraste ohne Lufteinschluss. |
| | PN532 NFC-Modul | Für die Autorisierung der Nutzer am Terminal. |
| | NeoPixel Ring (12 LEDs) | Status-Visualisierung (z.B. Standby-Atmen, Lade-Animation). |
| | Aktiver Buzzer | Akustische Rückmeldung für Tastendruck oder Fehler. |
| **Systemkomponenten** | I2C Pegelwandler | Zur sauberen Trennung/Anpassung der 3,3V-Logik des Pi 5 an 5V-Komponenten (Buzzer/LED-Ring). |
| | MicroSD-Karte (32GB+) | Für das Betriebssystem und die Broker-Software. |

---

## Hinweis

Detaillierte System- und Feature-Beschreibungen bleiben auf den jeweiligen Modulseiten. Diese Seite dient als kompakte DevKit-Uebersicht.
