# Hardware-Entwicklung

Dieses Projekt folgt dem Grundsatz: Hardware ist Code. Um die langfristige Wartbarkeit durch wechselnde Supporter zu garantieren, werden alle physischen Design-Daten mit derselben Sorgfalt behandelt wie der Software-Quelltext. Dieses Wiki dient dabei als Wegweiser zu den technischen Quelldateien im Repository.

## Single Source of Truth (GitHub)
Das primäre Ziel der Datenverwaltung ist die Eliminierung von Wissens-Silos. Alles, was zur Herstellung, Montage und Programmierung eines Moduls benötigt wird, muss in diesem Repository zu finden sein.

Die Ordnerstruktur ist wie folgt standardisiert:
*   `/hardware/[Modul-Name]/kicad/`: Schaltpläne und Board-Layouts.
*   `/hardware/[Modul-Name]/mechanical/`: CAD-Daten (STEP für Bearbeitung, STL für Druck).
*   `/hardware/[Modul-Name]/production/`: Fertigungsunterlagen, Gerber-Files und Stücklisten (BOM).
*   `/firmware/[Modul-Name]/`: Der zugehörige Quellcode (PlatformIO oder Docker-Konfiguration).

Jede Änderung an der Hardware muss über Commits und Pull-Requests nachvollziehbar dokumentiert werden.

## Open Source & Off-the-shelf Strategie
Kosten und Verfügbarkeit sind kritische Faktoren für die Skalierbarkeit im Verein. Wir folgen daher einer pragmatischen Design-Philosophie:
*   **Standard-Komponenten:** Wo immer möglich, verwenden wir weit verbreitete Module (z. B. MFRC522 RFID-Reader, Raspberry Pi, RP2040-basierte Boards). Dies reduziert die Abhängigkeit von speziellen Distributoren und senkt die Kosten.
*   **Wartbarkeit durch Austausch:** Die Hardware ist so modular aufgebaut, dass defekte Standard-Module innerhalb weniger Minuten ohne Lötarbeiten getauscht werden können (Einsatz von Steckverbindern statt Festverlöten).
*   **Open Source:** Alle Eigenentwicklungen stehen unter einer offenen Lizenz, um die Zusammenarbeit mit anderen Spaces zu ermöglichen.

## Custom Hardware (Gezielte Eigenentwicklung)
Eigenentwicklungen (Custom PCBs) werden dort eingesetzt, wo Standardkomponenten den Anforderungen an Formfaktor, EMV oder Sicherheit nicht genügen.
*   **Fokus Machine Node:** Da wir hier Netzspannung (230V) auf engstem Raum schalten und eine kompakte Bauform benötigen, ist ein Custom-PCB auf Basis des **ESP32-S3-WROOM-1-N16R8** die gesetzte Lösung (genuine Espressif-Modul, PCB-Antenne integriert; RP2040/Pico W wurde verworfen — zu komplexes OTA, inkompatibler Stack).
*   **Design-Vorgaben:** Eigenentwicklungen werden ausschließlich mit KiCad durchgeführt. Es ist auf ein klares Schaltungsdesign zu achten, das auch von Dritten ohne Einarbeitungszeit verstanden werden kann (saubere Beschriftung, klare Netznamen).
*   **Bauteil-Dokumentation:** In den jeweiligen Unterordnern müssen exakte Bezugsquellen gepflegt werden, damit Ersatzteile auch nach Jahren identifizierbar sind.

## Mechanische Integration und Gehäusedesign
Die Hardware muss den harten Bedingungen einer Werkstatt (Staub, Erschütterungen) standhalten.
*   **Robuste Gehäuse:** Alle Gehäuse werden für den 3D-Druck optimiert. Die Quelldaten liegen im STEP-Format vor, um Anpassungen an unterschiedliche Montagesituationen zu ermöglichen.
*   **Standard-Montage:** Wir nutzen standardisierte Befestigungspunkte (z. B. Hutschienen-Montage), um die Installation im gesamten Verein zu vereinheitlichen.

---

# Die Hardware-Plattformen

Dieses Kapitel bietet einen Überblick über die drei Hardware-Einstiegsstufen des Ökosystems. Detaillierte technische Spezifikationen, Schaltpläne und vollständige Stücklisten (BOM) sind auf den jeweiligen Modulseiten oder direkt im Repository verlinkt.

## Machine Node (Basis-Komplexität)
Der Machine Node ist das dezentrale Steuerungsmodul für die direkte Interaktion mit Endgeräten. Er ist für die Montage innerhalb oder unmittelbar an Maschinen konzipiert.

*   **Kernaufgabe:** Authentifizierung via RFID, Schalten von Lasten (Relais) und Überwachung des Maschinenzustands (Präsenzerkennung).
*   **Technische Basis:** ESP32-S3-WROOM-1-N16R8 (C++ / PlatformIO + Arduino Framework), identischer Stack wie RFID_BOX_legacy — ArduinoOTA, WDT, WiFi-Reconnect out of the box.
*   **Konnektivität:** Integration einer stabilen WLAN-Anbindung zur Kommunikation mit der easyVerwaltung API.
*   **Aktueller Stand:**
  * **RFID_BOX_legacy:** ✅ Stabil, alle Nodes OTA-updatebar
  * **MachineNode_legacy:** ✅ Stabil (ESP32-S3, PN532, PlatformIO)
  * **Custom PCB (ESP32-S3):** 📋 Geplant — 230V-Relais, Hutschienenmontage, Strommessung (onboard + externes Interface)
*   **Produktionsdaten:** Alle Schaltpläne und Gerber-Files liegen unter `./hardware/[Modul-Name]/production/`.

**[Machine Node: Dokumentation & Entwicklung](machine-node-Dokumentation)**

### Migrationspfad: Von der alten RFID-Box zum Machine Node

Die Entwicklung erfolgt in drei Phasen:

1. **RFIDBOX_PoC** (✅ abgeschlossen) — PlatformIO-Migration der alten ESP32-RFID-Box. Gleiche Hardware, modernes Build-System.
2. **Neue API** (🔄 in Arbeit) — Umstellung von `GET /machine_try_login/{token}/...` auf `POST /api/service/machine/login` mit JSON-Payload und Service-Token im Header.
3. **MachineNodes** (🔄 in Arbeit) — Neue RP2040-Architektur mit PN532-Reader, OTA-Updates und modularem C++-Code.

Details zum Migrationspfad: [Machine Node: Dokumentation & Entwicklung](machine-node-Dokumentation)

## Smart Terminal (Mittlere Komplexität)
Das Smart Terminal agiert als interaktives Hub für Maschinengruppen oder spezifische Werkstattbereiche.

*   **Kernaufgabe:** Visualisierung von Statusmeldungen, Nutzerführung über Touch-Displays und Koordination lokaler Nodes.
*   **Technische Basis:** Raspberry Pi Architektur (Docker-basiert).
*   **Produktionsdaten:** Gehäusezeichnungen und Hardware-Konfigurationslisten liegen unter `./hardware/smart-terminal/production/`.

**[Smart Terminal: Dokumentation & Entwicklung](smart-terminal-Dokumentation)**

Spezialisierte Ausprägung:
*   **3D-Print Broker:** [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](smart-terminal-3D-Print-Server)

## Main Terminal (Hohe Komplexität)
Das Main Terminal stellt die zentrale administrative Schnittstelle des Vereins dar.

*   **Kernaufgabe:** Registrierung neuer Mitglieder/RFID-Karten, Kiosk-System für Materialabrechnung und zentrale Systemverwaltung.
*   **Technische Basis:** Industrie-PC / x86-Plattform mit erweiterter Peripherie (Scanner, Drucker).
*   **Produktionsdaten:** Spezifikationen der verwendeten Industriekomponenten liegen unter `./hardware/main-terminal/production/`.

**Detaillierte Dokumentation des Main Terminals: in Vorbereitung**

## Modulübergreifende Hardware-Vorgaben
Unabhängig vom Modultyp müssen alle Hardware-Erweiterungen folgende Mindestanforderungen erfüllen:

1.  **Sicherheitszonen:** Strenge physische Trennung von Niederspannung und Netzspannung auf allen PCBs (min. 8mm Creepage).
2.  **EMV-Schutz:** Zwingende Filterung an den Eingängen und Schirmung kritischer Signalleitungen, um Fehlauslösungen durch Industriemotoren und Frequenzumrichter zu vermeiden.
3.  **24/7 Stabilität:** Hardware-Komponenten müssen für den dauerhaften Betrieb unter thermischer Last und Vibration ausgelegt sein.
4.  **Wartungsfreundlichkeit:** Verwendung von steckbaren Terminals, um den Austausch von Modulen ohne Lötarbeiten im Feld zu ermöglichen.
