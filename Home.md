# easyVerwaltung Hardware - Projekt-Wiki

Willkommen im zentralen Wiki für das Hardware-Ökosystem der easyVerwaltung. Dieses Dokument dient als Einstiegspunkt und Wegweiser für die Entwicklung, Wartung und Skalierung sämtlicher physischer Komponenten.

## Vision & Ziel

Die Vision dieses Projekts ist die Vereinheitlichung aller "schlauen" Hardware-Komponenten im Verein. Ziel ist es, historisch gewachsene Insellösungen durch eine standardisierte, modulare Infrastruktur zu ersetzen. Dieses Ökosystem ermöglicht es Mitgliedern, mit einem einzigen RFID-Tag sämtliche vernetzten Dienste zu nutzen – vom Türzugang über die Maschinenfreischaltung bis zur Materialabrechnung.

## Navigation

Die Dokumentation ist in thematische Bereiche gegliedert, um einen schnellen Zugriff auf spezifische Informationen zu ermöglichen.

### Für Einsteiger

*   **[Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)**: Dein erster Anlaufpunkt, um mit der Entwicklung zu beginnen.
*   **[Dev-Kits: Node und Smart Terminal](geraete/Dev-Kits)**: Informationen zu den bereitgestellten Entwickler-Kits.

### Technische Dokumentation

*   **[Architektur-Überblick](projekt/Architektur-Ueberblick)**: Grundlegende Design-Prinzipien und Entscheidungen.
*   **[Hardware-Entwicklung](projekt/Hardware-Entwicklung)**: Alles zu Schaltplänen, Platinen-Layouts und mechanischer Konstruktion.
*   **[Software-Entwicklung](projekt/Software-Entwicklung)**: Details zur Firmware (C++) und den Terminal-Applikationen (Docker).

### Projekt-Module

*   **[Machine Node: Doku & Entwicklung](geraete/machine-node/Dokumentation-und-Entwicklung)**: Das dezentrale Steuerungsmodul für Maschinen.
*   **[RFID Door: Doku & Entwicklung](geraete/rfid-door/Dokumentation-und-Entwicklung)**: Motorisierter Türriegel mit RFID-Auth; Arduino Uno R4 WiFi, PlatformIO-Migration geplant.
*   **[Lasersaur HMI: Doku & Entwicklung](geraete/lasersaur-hmi/Dokumentation-und-Entwicklung)**: Sensorik-Board für den Lasersaur (Temperaturen, Druck, Wasserdurchfluss); Arduino Mega, PlatformIO-Migration geplant.
*   **[Smart Terminal: Doku & Entwicklung](geraete/smart-terminal/Dokumentation-und-Entwicklung)**: Das interaktive Hub für Werkstattbereiche.
*   **[Smart Terminal - 3D-Print-Server](geraete/smart-terminal/3D-Print-Server)**: Spezialisierte Variante für die 3D-Drucker-Flotte.

### Projektmanagement

*   **[Roadmap & Projektstatus](Roadmap)**: Einblick in den aktuellen Fortschritt und offene Aufgaben.
*   **Migrationspfad**: Von der alten RFID-Box zur neuen Machine-Node-Architektur — siehe [Machine Node](geraete/machine-node/Dokumentation-und-Entwicklung#migrationspfad-von-der-alten-rfid-box-zum-machine-node).
*   **[Infrastruktur: Proxmox-Share](infrastruktur/Proxmox-Share)**: Gemeinsamer Update-Ablageort für Nodes und Terminals — Share-Struktur, Manifest-Format, CI-Ablauf.
*   **[Deployment & Betrieb: Machine Node](geraete/machine-node/Deployment)**: Firmware-Deployment via Share/OTA, Fleet-Management für 30 Nodes.
*   **[Deployment & Betrieb: Smart Terminal](geraete/smart-terminal/Deployment)**: Docker-Deployment via Share, SD-Recovery, First-Boot-UX, Proxmox+GPIO, Repo-Struktur.

