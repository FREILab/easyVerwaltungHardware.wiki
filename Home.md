# easyVerwaltung Hardware - Projekt-Wiki

Willkommen im zentralen Wiki für das Hardware-Ökosystem der easyVerwaltung. Dieses Dokument dient als verbindliche Wissensbasis für die Entwicklung, Wartung und Skalierung sämtlicher physischer Komponenten und deren gerätenaher Logik.

## Navigation

* [Home](Home.md)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal.md)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)

---

## 1. Einleitung & Geltungsbereich (Scope)

### Zentralisierungsvision
Die Vision dieses Projekts ist die vollständige technische Überarbeitung und Vereinheitlichung aller "schlauen" Hardware-Komponenten innerhalb des Vereins. Das Ziel ist es, die historisch gewachsenen Insellösungen durch eine standardisierte, modulare Infrastruktur zu ersetzen. 

Dieses Ökosystem ermöglicht es Mitgliedern, mit einem einzigen Identifikationsmedium (RFID-Tag) sämtliche vernetzten Dienste des Vereins zu nutzen. Die Hardware-Infrastruktur bildet das Fundament für:

* **Tür- und Gebäudezugang:** Automatisierte Zutrittskontrolle für Vereinsräume.
* **Maschinenzugang:** Sicherheitsrelevante Freischaltung und Überwachung von Werkstattgeräten.
* **Getränkeabrechnung:** Bargeldlose Erfassung von Konsumvorgängen an Kiosksystemen.
* **Materialabrechnung:** Dokumentation und Abrechnung von Verbrauchsmaterialien (z. B. Schrauben, Holz, Filament).
* **Druckinfrastruktur:** Anbindung und Verwaltung von 2D- und 3D-Druckservern.

### Fokus der Dokumentation
Um die Wartbarkeit durch wechselnde Supporter zu gewährleisten, definiert dieses Wiki einen klaren Geltungsbereich. Es konzentriert sich ausschließlich auf die physische Hardware und die direkt auf den Geräten laufende Software (Firmware / On-Device-Logic).

Der Fokus liegt auf:
* **Hardware-Design:** Schaltpläne, PCB-Layouts, EMV-Maßnahmen und mechanische Gehäusekonstruktionen.
* **Firmware & Embedded Software:** C++ Code für Microcontroller (z. B. ESP32) sowie Docker-basierte Applikationen für Linux-Terminals (Raspberry Pi).
* **Lokale Sicherheit:** Hardware-Watchdogs, Präsenzerkennung und lokale Fallback-Routinen für den Offline-Betrieb.

### Schnittstellen & Co-Entwicklung
Die Hardware der easyVerwaltung ist kein isoliertes System, sondern Teil einer Client-Server-Architektur. Es wird hier eine strikte Grenze gezogen: Die serverseitige Logik, die globale Rechteverwaltung und die Datenbankpflege sind extern dokumentiert und nicht Bestandteil dieses Wikis.

Da sich das Gesamtsystem in einer aktiven Entwicklungsphase befindet, existieren viele benötigte Schnittstellen (APIs) aktuell noch nicht oder nur in Entwurfsform. Eine enge, iterative Zusammenarbeit mit dem Backend-Team der easyVerwaltung ist daher zwingend erforderlich, um die REST-Schnittstellen auf beiden Seiten parallel zu entwickeln und zu validieren. 

Für verbindliche Informationen zur Server-Infrastruktur und den verfügbaren API-Endpunkten ist die separate Dokumentation der easyVerwaltung-API zu konsultieren.

# 2. Roadmap & Projektstatus

Dieser Abschnitt bietet eine visuelle Übersicht über den aktuellen Reifegrad des Gesamtsystems sowie der einzelnen Hardware-Module. Ziel ist es, den Fortschritt transparent zu machen und gezielt zur Mitarbeit an offenen Punkten einzuladen.

---

## Makro-Roadmap: easyVerwaltung Hardware (Gesamtsystem)

Die Makro-Roadmap zeigt die übergeordnete Entwicklung des Ökosystems.

**Fortschritt: /TBD/



---

## Modul-Roadmaps

Der Status der einzelnen Hardware-Plattformen im Detail.

### Machine Node (Basis-Komplexität)
/TBD/

### Smart Terminal (Mittlere Komplexität)
/TBD/

### Main Terminal (Hohe Komplexität)
/TBD/

---

## Call to Action: Hier wird Unterstützung benötigt

/TBD/

Schneller Einstieg fuer neue Mitwirkende:
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)

# 3. Architektur-Prinzipien & Design-Entscheidungen

Die Architektur der easyVerwaltung Hardware basiert auf Prinzipien, die einen stabilen Betrieb in einer rauen Werkstattumgebung sowie eine langfristige Wartbarkeit durch wechselnde Teams garantieren sollen. Jede Design-Entscheidung wurde unter dem Aspekt der industriellen Zuverlässigkeit getroffen.

---

## 24/7 Zuverlässigkeit und Stabilität

Die Hardware-Komponenten sind für den Dauerbetrieb (24/7, 365 Tage im Jahr) ausgelegt. Ein Ausfall der Zugangskontrolle blockiert unmittelbar den Werkstattbetrieb, weshalb Stabilität oberste Priorität hat.

* **Software-Robustheit:** Die Firmware ist so konzipiert, dass sie Speicherlecks vermeidet und auch bei instabilen Netzwerkverbindungen nicht blockiert.
* **Hardware-Watchdogs:** Zur Absicherung gegen unvorhergesehene Software-Hänger werden Hardware-Watchdogs eingesetzt, die das System im Notfall autonom neu starten.
* **Fehlertoleranz:** Das System unterscheidet zwischen kritischen Fehlern und temporären Störungen und wechselt immer in den für den jeweiligen Kontext sichersten Zustand.

---

## Standardisierung vs. Fluktuation

Ein Kernproblem ehrenamtlicher oder wechselnder Strukturen ist der Wissensverlust bei personellen Veränderungen. Die Architektur begegnet diesem "Bus-Faktor" durch strikte Standardisierung.

* **Einheitliche Code-Basis:** Alle Machine Nodes nutzen denselben Kern-Code. Gerätespezifische Unterschiede werden ausschließlich über Konfigurationsdateien definiert.
* **Minimierung von Spezialwissen:** Durch die Verwendung weit verbreiteter Standards (C++, Docker, REST) wird die Einarbeitungszeit für neue Supporter minimiert.
* **Zentrales Management:** Alle projektrerelevanten Daten (Code, Platinen-Designs, Dokumentation) werden zentral in einem Repository verwaltet, um "Wissens-Inseln" zu verhindern.

---

## Erweiterbarkeit und Modulares Design

Das System ist nicht als statisches Produkt, sondern als wachsende Infrastruktur gedacht. Der modulare Aufbau stellt sicher, dass neue Anforderungen integriert werden können.

* **Zentrale Datenverwaltung (Stateless Hardware):** Um maximale Flexibilität zu gewährleisten, sind die Geräte "stateless". Variable Daten wie Nutzerdatenbanken, Schraubenpreise oder Filamentkosten werden niemals in der Hardware einprogrammiert. Diese Informationen liegen zentral auf dem Server (easyVerwaltung) und werden via API abgefragt.
* **Over-The-Air Updates (OTA):** Bei einer Flotte von 30+ Geräten ist der physische Zugriff für Wartungszwecke nicht skalierbar. OTA-Updates sind daher essenzieller Bestandteil der Architektur. Neue Features und Sicherheitsupdates werden zentral ausgerollt.
* **Software-Kapselung:** Die Trennung von hardwarenaher Steuerung (Firmware) und logischer Verarbeitung (Docker-Container) erlaubt unabhängige Updates.

---

## Automatisierung via Continuous Integration (GitHub Actions)

Um das Risiko lokaler Fehlkonfigurationen auszuschließen, wird der Build-Prozess vollständig in die Cloud verlagert.

* **GitHub Actions als Build-Instanz:** Die Erstellung der Binärdateien und Container-Images findet ausschließlich über GitHub Actions statt. Dies stellt sicher, dass jedes Artefakt in einer sauberen, vordefinierten Umgebung gebaut wird, die für jeden Entwickler identisch ist.
* **Single Source of Truth:** Nur Code, der die automatisierten Builds und Tests auf GitHub erfolgreich durchläuft, gilt als verifiziert. Wir verlassen uns nicht auf lokale Builds ("Works on my machine"), da diese durch individuelle Betriebssystem-Konfigurationen oder Compiler-Versionen korrumpiert sein können.
* **Automatisierte Dokumentation:** Auch die technische Dokumentation (z. B. Doxygen) wird bei jedem Push automatisch durch die CI-Pipeline aktualisiert, um sicherzustellen, dass Wiki und Code-Stand niemals auseinanderlaufen.

---

## Sicherheit und EMV-Design (Elektromagnetische Verträglichkeit)

Da die Geräte in direkter Nähe zu leistungsstarken Elektromotoren und Frequenzumrichtern betrieben werden, ist der Schutz vor Störungen essenziell.

* **230V-Isolation:** Strenge Einhaltung von Kriech- und Luftstrecken auf den PCBs zur Trennung von Niederspannung und Niedervolt.
* **EMV-Maßnahmen:** Einsatz von Filtern, Schirmung und optimiertem Layer-Design auf den Platinen, um Fehlauslösungen durch induktive oder kapitive Einstreuungen (z. B. durch Anlaufen großer Maschinen) zu verhindern.
* **Sicherer Zustand (Fail-Safe):** Bei Stromausfall oder Systemabsturz fallen alle Last-Relais automatisch in den geöffneten Zustand (Maschine aus), um unkontrollierte Wiederanläufe zu verhindern.

# 4. Hardware-Entwicklung & Datenverwaltung

Dieses Projekt folgt dem Grundsatz: Hardware ist Code. Um die langfristige Wartbarkeit durch wechselnde Supporter zu garantieren, werden alle physischen Design-Daten mit derselben Sorgfalt behandelt wie der Software-Quelltext. Dieses Wiki dient dabei als Wegweiser zu den technischen Quelldateien im Repository.

## Single Source of Truth (GitHub)
Das primäre Ziel der Datenverwaltung ist die Eliminierung von Wissens-Silos. Es ist strikt untersagt, aktuelle Entwicklungsstände auf privaten Cloud-Speichern oder lokalen Festplatten zu führen. Alles, was zur Herstellung, Montage und Programmierung eines Moduls benötigt wird, muss in diesem Repository zu finden sein.

Die Ordnerstruktur ist wie folgt standardisiert:
* `/hardware/[Modul-Name]/kicad/`: Schaltpläne und Board-Layouts.
* `/hardware/[Modul-Name]/mechanical/`: CAD-Daten (STEP für Bearbeitung, STL für Druck).
* `/hardware/[Modul-Name]/production/`: Fertigungsunterlagen, Gerber-Files und Stücklisten (BOM).
* `/firmware/[Modul-Name]/`: Der zugehörige Quellcode (PlatformIO oder Docker-Konfiguration).

Jede Änderung an der Hardware muss über Commits und Pull-Requests nachvollziehbar dokumentiert werden.

## Open Source & Off-the-shelf Strategie
Kosten und Verfügbarkeit sind kritische Faktoren für die Skalierbarkeit im Verein. Wir folgen daher einer pragmatischen Design-Philosophie:
* **Standard-Komponenten:** Wo immer möglich, verwenden wir weit verbreitete Module (z. B. MFRC522 RFID-Reader, Raspberry Pi, RP2040-basierte Boards). Dies reduziert die Abhängigkeit von speziellen Distributoren und senkt die Kosten.
* **Wartbarkeit durch Austausch:** Die Hardware ist so modular aufgebaut, dass defekte Standard-Module innerhalb weniger Minuten ohne Lötarbeiten getauscht werden können (Einsatz von Steckverbindern statt Festverlöten).
* **Open Source:** Alle Eigenentwicklungen stehen unter einer offenen Lizenz, um die Zusammenarbeit mit anderen Spaces zu ermöglichen.

## Custom Hardware (Gezielte Eigenentwicklung)
Eigenentwicklungen (Custom PCBs) werden dort eingesetzt, wo Standardkomponenten den Anforderungen an Formfaktor, EMV oder Sicherheit nicht genügen.
* **Fokus Machine Node:** Da wir hier Netzspannung (230V) auf engstem Raum schalten und eine kompakte Bauform benötigen, ist ein Custom-PCB auf Basis der RP2040-Architektur die gesetzte Lösung.
* **Design-Vorgaben:** Eigenentwicklungen werden ausschließlich mit KiCad durchgeführt. Es ist auf ein klares Schaltungsdesign zu achten, das auch von Dritten ohne Einarbeitungszeit verstanden werden kann (saubere Beschriftung, klare Netznamen).
* **Bauteil-Dokumentation:** In den jeweiligen Unterordnern müssen exakte Bezugsquellen gepflegt werden, damit Ersatzteile auch nach Jahren identifizierbar sind.

## Mechanische Integration und Gehäusedesign
Die Hardware muss den harten Bedingungen einer Werkstatt (Staub, Erschütterungen) standhalten.
* **Robuste Gehäuse:** Alle Gehäuse werden für den 3D-Druck optimiert. Die Quelldaten liegen im STEP-Format vor, um Anpassungen an unterschiedliche Montagesituationen zu ermöglichen.
* **Standard-Montage:** Wir nutzen standardisierte Befestigungspunkte (z. B. Hutschienen-Montage), um die Installation im gesamten Verein zu vereinheitlichen.

---

# 5. Die Hardware-Plattformen

Dieses Kapitel bietet einen Überblick über die drei Hardware-Einstiegsstufen des Ökosystems. Detaillierte technische Spezifikationen, Schaltpläne und vollständige Stücklisten (BOM) sind auf den jeweiligen Modulseiten oder direkt im Repository verlinkt.

## Machine Node (Basis-Komplexität)
Der Machine Node ist das dezentrale Steuerungsmodul für die direkte Interaktion mit Endgeräten. Er ist für die Montage innerhalb oder unmittelbar an Maschinen konzipiert.

* **Kernaufgabe:** Authentifizierung via RFID, Schalten von Lasten (Relais) und Überwachung des Maschinenzustands (Präsenzerkennung).
* **Technische Basis:** RP2040-Architektur (C++ / PlatformIO). Die Nutzung der PIO-Einheiten (Programmable I/O) ermöglicht eine präzise, jitterfreie Ansteuerung der Peripherie und entlastet den Hauptprozessor für die Netzwerkkommunikation.
* **Konnektivität:** Integration einer stabilen WLAN-Anbindung zur Kommunikation mit der easyVerwaltung API.
* **Produktionsdaten:** Alle Schaltpläne und Gerber-Files liegen unter `./hardware/machine-node/production/`.

**[Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung.md)**

## Smart Terminal (Mittlere Komplexität)
Das Smart Terminal agiert als interaktives Hub für Maschinengruppen oder spezifische Werkstattbereiche.

* **Kernaufgabe:** Visualisierung von Statusmeldungen, Nutzerführung über Touch-Displays und Koordination lokaler Nodes.
* **Technische Basis:** Raspberry Pi Architektur (Docker-basiert).
* **Produktionsdaten:** Gehäusezeichnungen und Hardware-Konfigurationslisten liegen unter `./hardware/smart-terminal/production/`.

**[Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)**

Spezialisierte Ausprägung:
* **3D-Print Broker:** [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)

## Main Terminal (Hohe Komplexität)
Das Main Terminal stellt die zentrale administrative Schnittstelle des Vereins dar.

* **Kernaufgabe:** Registrierung neuer Mitglieder/RFID-Karten, Kiosk-System für Materialabrechnung und zentrale Systemverwaltung.
* **Technische Basis:** Industrie-PC / x86-Plattform mit erweiterter Peripherie (Scanner, Drucker).
* **Produktionsdaten:** Spezifikationen der verwendeten Industriekomponenten liegen unter `./hardware/main-terminal/production/`.

**Detaillierte Dokumentation des Main Terminals: in Vorbereitung**

## Modulübergreifende Hardware-Vorgaben
Unabhängig vom Modultyp müssen alle Hardware-Erweiterungen folgende Mindestanforderungen erfüllen:

1. **Sicherheitszonen:** Strenge physische Trennung von Niederspannung und Netzspannung auf allen PCBs (min. 8mm Creepage).
2. **EMV-Schutz:** Zwingende Filterung an den Eingängen und Schirmung kritischer Signalleitungen, um Fehlauslösungen durch Industriemotoren und Frequenzumrichter zu vermeiden.
3. **24/7 Stabilität:** Hardware-Komponenten müssen für den dauerhaften Betrieb unter thermischer Last und Vibration ausgelegt sein.
4. **Wartungsfreundlichkeit:** Verwendung von steckbaren Terminals, um den Austausch von Modulen ohne Lötarbeiten im Feld zu ermöglichen.

# 6. On-Device Software & Firmware

Die Software-Architektur dieses Projekts ist zweigeteilt, um den unterschiedlichen Anforderungen an Echtzeitfähigkeit, Benutzeroberflächen und Rechenleistung gerecht zu werden. Ein zentrales Element für beide Welten ist die Fähigkeit zur Fernwartung (OTA), um die Flotte von über 30 Geräten effizient zu verwalten.

---

## Over-The-Air Updates (OTA)

Bei einer Infrastruktur dieser Größenordnung ist der manuelle Zugriff auf die Hardware für Software-Updates ausgeschlossen. 

* **Zentrales Deployment:** Sowohl die RP2040-Firmware als auch die Docker-Container der Terminals müssen über ein zentrales Management-System aktualisiert werden können.
* **Sicherheits-Rollbacks:** Jedes Update-Verfahren muss so konzipiert sein, dass das Gerät bei einem fehlgeschlagenen Update automatisch auf die letzte funktionierende Version zurückfällt.
* **Versionierung:** Jedes Gerät meldet seine aktuelle Software-Version bei jedem API-Call an die easyVerwaltung, um den Flottenstatus transparent zu halten.

---

## Embedded Firmware (Machine Nodes)

Die Firmware der Machine Nodes ist auf maximale Zuverlässigkeit und deterministisches Verhalten ausgelegt. Hier wird direkt mit der Hardware interagiert.

* **Technologie-Stack:** C++ auf Basis von PlatformIO. Die Nutzung der RP2040-spezifischen PIO-Hardware (Programmable I/O) garantiert präzises Timing bei der Kommunikation mit RFID-Readern und Sensoren, unabhängig von der CPU-Auslastung durch Netzwerkaufgaben.
* **State-Machine Architektur:** Die gesamte Logik ist als endlicher Automat implementiert. Dies verhindert undefinierte Zustände und sorgt dafür, dass die Maschine bei jedem Fehler (WLAN-Verlust, Sensorfehler) in einen definierten Sicherheitszustand wechselt.
* **Offline-Sicherheit:** Falls die API nicht erreichbar ist, entscheidet der Node anhand lokaler Sicherheitsregeln, ob der Betrieb fortgesetzt werden darf oder die Maschine gesperrt wird.

---

## OS-Based Applikationen (Terminals)

Auf den Smart- und Main-Terminals steht die Programmiererfreundlichkeit im Vordergrund. Wir nutzen bewährte Web-Standards, um die Einstiegshürde für neue Entwickler so gering wie möglich zu halten.

* **Web-Frontend im Kiosk-Modus:** Die Benutzeroberfläche wird als moderne Webseite (HTML/JS/CSS) realisiert. Diese läuft auf dem Terminal in einem abgesicherten Browser-Kiosk-Modus. Dies erlaubt schnelles Prototyping und einfache Anpassungen des Designs ohne Cross-Compiling-Aufwand.
* **Containerisierung (Docker):** Die gesamte Applikations-Logik und der Webserver werden in Docker-Containern gekapselt. Das garantiert, dass die Software auf jedem Raspberry Pi identisch läuft und Updates (via Docker Pull) absolut zuverlässig funktionieren.
* **Programmiererfreundlichkeit:** Durch den Einsatz von Web-Technologien können auch Entwickler ohne Embedded-Erfahrung UI-Elemente gestalten oder API-Anbindungen implementieren.
* **Lokaler Cache:** Ein lokaler Dienst sorgt dafür, dass kritische UI-Zustände gepuffert werden, damit das Terminal auch bei instabiler Internetverbindung flüssig reagiert.

---

## API-Kommunikation & Datenverwaltung

Die Kommunikation zwischen Hardware und der easyVerwaltung erfolgt über eine strukturierte REST-Schnittstelle.

* **Status-Reporting:** Jedes Gerät sendet regelmäßig Telemetriedaten (Heartbeat, Uptime, Signalstärke) an das Backend.
* **Zentrale Logik:** Die Hardware ist "dumm". Sie trifft keine eigenständigen Entscheidungen über Berechtigungen oder Preise, sondern setzt die Antworten der API ("Access Granted/Denied") physisch um.
* **Zentrales Logging:** Fehlermeldungen der Hardware werden an einen zentralen Log-Server übertragen, um Probleme aus der Ferne diagnostizieren zu können, bevor ein Techniker vor Ort sein muss.
