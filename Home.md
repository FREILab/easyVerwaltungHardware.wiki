# easyVerwaltung Hardware - Projekt-Wiki

Willkommen im zentralen Wiki für das Hardware-Ökosystem der easyVerwaltung. Dieses Dokument dient als Einstiegspunkt und Wegweiser für die Entwicklung, Wartung und Skalierung sämtlicher physischer Komponenten.

## Vision & Ziel

Die Vision dieses Projekts ist die Vereinheitlichung aller "schlauen" Hardware-Komponenten im Verein. Ziel ist es, historisch gewachsene Insellösungen durch eine standardisierte, modulare Infrastruktur zu ersetzen. Dieses Ökosystem ermöglicht es Mitgliedern, mit einem einzigen RFID-Tag sämtliche vernetzten Dienste zu nutzen – vom Türzugang über die Maschinenfreischaltung bis zur Materialabrechnung.

## Navigation

Die Dokumentation ist in thematische Bereiche gegliedert, um einen schnellen Zugriff auf spezifische Informationen zu ermöglichen.

### Für Einsteiger

*   **[Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)**: Dein erster Anlaufpunkt, um mit der Entwicklung zu beginnen.
*   **[Dev-Kits: Node und Smart Terminal](Dev-Kits)**: Informationen zu den bereitgestellten Entwickler-Kits.

### Technische Dokumentation

*   **[Architektur-Überblick](Architektur-Ueberblick)**: Grundlegende Design-Prinzipien und Entscheidungen.
*   **[Hardware-Entwicklung](Hardware-Entwicklung)**: Alles zu Schaltplänen, Platinen-Layouts und mechanischer Konstruktion.
*   **[Software-Entwicklung](Software-Entwicklung)**: Details zur Firmware (C++) und den Terminal-Applikationen (Docker).

### Projekt-Module

*   **[Machine Node: Doku & Entwicklung](machine-node-Dokumentation)**: Das dezentrale Steuerungsmodul für Maschinen.
*   **[RFID Door: Doku & Entwicklung](rfid-door-Dokumentation)**: Motorisierter Türriegel mit RFID-Auth; `DOOR_legacy_ESPArdu` (RobotDyn ATmega328P + ESP8266) läuft stabil — `DOOR_easyVerwaltung` in Entwicklung.
*   **[Lasersaur HMI: Doku & Entwicklung](lasersaur-hmi-Dokumentation)**: Sensorik-Board für den Lasersaur (Temperaturen, Druck, Wasserdurchfluss); `LASERSAUR_HMI_ESPArdu` (Mega2560 + ESP8266) implementiert, noch nicht getestet.
*   **[Smart Terminal: Doku & Entwicklung](smart-terminal-Dokumentation)**: Das interaktive Hub für Werkstattbereiche.
*   **[Smart Terminal - 3D-Print-Server](smart-terminal-3D-Print-Server)**: Spezialisierte Variante für die 3D-Drucker-Flotte.

### Projektmanagement

*   **[Roadmap & Projektstatus](Roadmap)**: Einblick in den aktuellen Fortschritt und offene Aufgaben.
*   **Migrationspfad**: Von der alten RFID-Box zur neuen Machine-Node-Architektur — siehe [Machine Node](machine-node-Dokumentation#migrationspfad-von-der-alten-rfid-box-zum-machine-node).
*   **[Infrastruktur: Proxmox-Share](Proxmox-Share)**: Gemeinsamer Update-Ablageort für Nodes und Terminals — Share-Struktur, Manifest-Format, CI-Ablauf.
*   **[Deployment & Betrieb: Machine Node](machine-node-Deployment)**: Firmware-Deployment via Share/OTA, Fleet-Management für 30 Nodes.
*   **[Deployment & Betrieb: Smart Terminal](smart-terminal-Deployment)**: Docker-Deployment via Share, SD-Recovery, First-Boot-UX, Proxmox+GPIO, Repo-Struktur.

