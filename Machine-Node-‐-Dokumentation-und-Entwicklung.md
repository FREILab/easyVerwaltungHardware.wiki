# Machine Node: Dokumentation & Entwicklung

Der Machine Node ist das dezentrale Steuerungsmodul für die direkte Interaktion mit Vereinsgeräten. Er ermöglicht die sichere Freischaltung von Maschinen basierend auf dem Mitgliedsstatus in der easyVerwaltung. Diese Seite dokumentiert den Aufbau des offiziellen DevKits und die technischen Spezifikationen für die Serie.

## Navigation

* [Home](Home.md)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)

---

## Sicherheitshinweise

> [!CAUTION]
> **GEFAHR:** Der Machine Node verarbeitet **230V Netzspannung**. Arbeiten am offenen System, insbesondere Messungen unter Spannung, dürfen nur von qualifizierten Personen durchgeführt werden. Ein fehlerhafter Aufbau kann lebensgefährlich sein oder Brände verursachen. **Sicherheit hat oberste Priorität.**

---

## Das Node DevKit (Test- & Entwicklungs-Rig)

Das DevKit ist als Evaluierungsplattform für die finale Hardware-Revision konzipiert. Es bildet die komplette Kette von der Stromversorgung bis zur Lastschaltung ab.

### Komponentenliste (BOM)

| Kategorie | Bauteil | Zweck |
| :--- | :--- | :--- |
| **Power** | Print-Trafo (230V / 24VAC) | Galvanische Trennung & Basispannung für Relais |
| | Brückengleichrichter & Lade-Elko | Gleichrichtung & Pufferung der Rohspannung |
| | Buck-Converter (IC + Spule) | Effiziente Step-Down Regelung auf 5V/3.3V |
| **Logic** | Raspberry Pi Pico W | Hauptsteuerung (RP2040) & WLAN-Stack |
| | 2x NFC-Modul (Test-Setup) | Vergleichstest zweier Chipsätze auf Leseperformance |
| | **0.96" OLED I2C** | **Zentrale Informationsausgabe für Nutzer** |
| | Externer Hardware-Watchdog | Hard-Reset bei Software-Blockaden |
| **Aktorik** | Songle Relais (24V Spule) | Schalten der Last (min. 16A Schaltleistung) |
| | BC547 Transistor + Diode | Treiberstufe & Freilaufschutz für die Spule |
| | Status-LEDs | Optisches Feedback (Power, Auth, WLAN) |
| **Anschluss** | Schraubklemmen | Sicherer Anschluss von 230V und Sensorik |
| | Lochrasterplatinen | Trägermaterial für die Logik-Schaltung |

---

## Benutzeroberfläche (OLED Display)

Das 0.96" I2C OLED-Display ist die primäre Schnittstelle zur Kommunikation mit dem Nutzer direkt an der Maschine. Es visualisiert den aktuellen Gerätestatus und führt durch den Authentifizierungsprozess.

### Anzeige-Inhalte
* **Startup-Meldungen:** Während des Boot-Vorgangs zeigt das Display den Fortschritt der Initialisierung an (Selbsttest der Hardware, Aufbau der WLAN-Verbindung und Status des API-Heartbeats).
* **Nutzer-Identifikation:** Nach einem erfolgreichen RFID-Scan wird der im System hinterlegte Nutzername angezeigt, um die Freischaltung der Maschine persönlich zu bestätigen.
* **Fehler- und Statusmeldungen:** Im Störungsfall werden klare Fehlermeldungen ausgegeben (z. B. "Zugriff verweigert", "Tag unbekannt", "API-Verbindung unterbrochen" oder Meldungen des Hardware-Watchdogs bei Systeminstabilität).

---

## Aufbau-Methodik: Das Labor-Rig

Für die Entwicklung wird ein stabiler und gleichzeitig flexibler Aufbau empfohlen, um sowohl die schweren Leistungskomponenten als auch die feine Logik sicher handhaben zu können.

### Mechanischer Brettaufbau
Um mechanischen Stress auf Lötstellen zu vermeiden und die Sicherheit zu erhöhen, werden alle Komponenten auf einer isolierenden Grundplatte (z. B. ein Holzbrett oder eine Kunststoffplatte) fixiert.
* **Zonierung:** Physische Trennung in eine **High-Voltage-Zone** (Trafo, 230V-Klemmen) und eine **Logic-Zone** (Pico W, NFC, Display). 

### Verdrahtung mit Fädeltechnik
Während die Leistungspfade mit stabilen Schaltdrähten ausgeführt werden, erfolgt die Logik-Verdrahtung auf der Lochrasterplatine mittels **Fädeltechnik** (emaillierter Kupferdraht):
* **Signalintegrität:** Kurze Signalwege für I2C (Display) und SPI (NFC).
* **Wartung:** Die Pin-Belegung in der Firmware-Dokumentation (`pinout.h`) muss exakt mit dem physischen Aufbau übereinstimmen.

---

## Hardware-Design & EMV

### Spannungsversorgung
Der 24V-Pfad versorgt direkt die Relais-Spulen. Dies verhindert, dass Schaltvorgänge der Relais die Logikspannung des RP2040 stören. Der Buck-Converter erzeugt aus der 24V-Schiene die stabilen Spannungen für den Mikrocontroller und die Sensoren.

### EMV-Maßnahmen & NFC-Evaluierung
* **Filterung:** Einsatz von Entstörkondensatoren an den NFC-Modulen und Optokopplern an den digitalen Eingängen.
* **NFC-Vergleichstest:** Gleichzeitiger Betrieb zweier unterschiedlicher NFC-Module zur Ermittlung des stabilsten Chipsatzes unter realen Werkstattbedingungen.

---

## Firmware & RP2040 Besonderheiten

### PIO (Programmable I/O)
Die NFC-Kommunikation und zeitkritische Signalerfassung erfolgen über die PIO-State-Machines des RP2040. Dies entlastet die CPU-Kerne vollständig von Timing-Aufgaben.

### Software-Architektur
* **Stateless Design:** Jede Karte wird in Echtzeit gegen die easyVerwaltung API geprüft.
* **Fail-Safe Logic:** Bei Verlust der API-Verbindung oder Watchdog-Timeout fällt das System automatisch in den sichersten Zustand (Relais geöffnet).

---

## Onboarding: Erste Schritte

1. **Mechanik:** Fixierung von Trafo und Relais-Stufe auf dem Montagebrett.
2. **Lochraster-Vorbereitung:** Montage des Pico W (idealerweise auf Buchsenleisten).
3. **Verdrahtung:** Fädeln der Verbindungen zu den NFC-Modulen, dem OLED und den LEDs gemäß Referenz-Schaltplan.
4. **Sicherheits-Check:** Prüfung aller Verbindungen auf Kurzschlüsse, insbesondere zwischen Netzspannung und Logik.
5. **Inbetriebnahme:** Zuerst Logikspannung (USB) testen, 230V-Netzspannung erst bei stabilem Systemlauf zuschalten.

---

## Weiterführende Links
* [Home](Home.md)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)
* [[Schaltpläne & Gerber-Files]]
* [[Gehäuse-Vorlagen (STEP/STL)]]
* [[API-Spezifikation für Hardware-Nodes]]