# On-Device Software & Firmware

Die Software-Architektur dieses Projekts ist zweigeteilt, um den unterschiedlichen Anforderungen an Echtzeitfähigkeit, Benutzeroberflächen und Rechenleistung gerecht zu werden. Ein zentrales Element für beide Welten ist die Fähigkeit zur Fernwartung (OTA), um die Flotte von über 30 Geräten effizient zu verwalten.

---

## Over-The-Air Updates (OTA)

Bei einer Infrastruktur dieser Größenordnung ist der manuelle Zugriff auf die Hardware für Software-Updates ausgeschlossen. 

*   **Zentrales Deployment:** Sowohl die RP2040-Firmware als auch die Docker-Container der Terminals müssen über ein zentrales Management-System aktualisiert werden können.
*   **Sicherheits-Rollbacks:** Jedes Update-Verfahren muss so konzipiert sein, dass das Gerät bei einem fehlgeschlagenen Update automatisch auf die letzte funktionierende Version zurückfällt.
*   **Versionierung:** Jedes Gerät meldet seine aktuelle Software-Version bei jedem API-Call an die easyVerwaltung, um den Flottenstatus transparent zu halten.

---

## Embedded Firmware (Machine Nodes)

Die Firmware der Machine Nodes ist auf maximale Zuverlässigkeit und deterministisches Verhalten ausgelegt. Hier wird direkt mit der Hardware interagiert.

*   **Technologie-Stack:** C++ auf Basis von PlatformIO. Die Nutzung der RP2040-spezifischen PIO-Hardware (Programmable I/O) garantiert präzises Timing bei der Kommunikation mit RFID-Readern und Sensoren, unabhängig von der CPU-Auslastung durch Netzwerkaufgaben.
*   **State-Machine Architektur:** Die gesamte Logik ist als endlicher Automat implementiert. Dies verhindert undefinierte Zustände und sorgt dafür, dass die Maschine bei jedem Fehler (WLAN-Verlust, Sensorfehler) in einen definierten Sicherheitszustand wechselt.
*   **Offline-Sicherheit:** Falls die API nicht erreichbar ist, entscheidet der Node anhand lokaler Sicherheitsregeln, ob der Betrieb fortgesetzt werden darf oder die Maschine gesperrt wird.

---

## OS-Based Applikationen (Terminals)

Auf den Smart- und Main-Terminals steht die Programmiererfreundlichkeit im Vordergrund. Wir nutzen bewährte Web-Standards, um die Einstiegshürde für neue Entwickler so gering wie möglich zu halten.

*   **Web-Frontend im Kiosk-Modus:** Die Benutzeroberfläche wird als moderne Webseite (HTML/JS/CSS) realisiert. Diese läuft auf dem Terminal in einem abgesicherten Browser-Kiosk-Modus. Dies erlaubt schnelles Prototyping und einfache Anpassungen des Designs ohne Cross-Compiling-Aufwand.
*   **Containerisierung (Docker):** Die gesamte Applikations-Logik und der Webserver werden in Docker-Containern gekapselt. Das garantiert, dass die Software auf jedem Raspberry Pi identisch läuft und Updates (via Docker Pull) absolut zuverlässig funktionieren.
*   **Programmiererfreundlichkeit:** Durch den Einsatz von Web-Technologien können auch Entwickler ohne Embedded-Erfahrung UI-Elemente gestalten oder API-Anbindungen implementieren.
*   **Lokaler Cache:** Ein lokaler Dienst sorgt dafür, dass kritische UI-Zustände gepuffert werden, damit das Terminal auch bei instabiler Internetverbindung flüssig reagiert.

---

## API-Kommunikation & Datenverwaltung

Die Kommunikation zwischen Hardware und der easyVerwaltung erfolgt über eine strukturierte REST-Schnittstelle.

*   **Status-Reporting:** Jedes Gerät sendet regelmäßig Telemetriedaten (Heartbeat, Uptime, Signalstärke) an das Backend.
*   **Zentrale Logik:** Die Hardware ist "dumm". Sie trifft keine eigenständigen Entscheidungen über Berechtigungen oder Preise, sondern setzt die Antworten der API ("Access Granted/Denied") physisch um.
*   **Zentrales Logging:** Fehlermeldungen der Hardware werden an einen zentralen Log-Server übertragen, um Probleme aus der Ferne diagnostizieren zu können, bevor ein Techniker vor Ort sein muss.
