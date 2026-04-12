# easyVerwaltung Hardware - Projekt-Wiki

Willkommen im zentralen Wiki für das Hardware-Ökosystem der easyVerwaltung. Dieses Dokument dient als verbindliche Wissensbasis für die Entwicklung, Wartung und Skalierung sämtlicher physischer Komponenten und deren gerätenaher Logik.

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
