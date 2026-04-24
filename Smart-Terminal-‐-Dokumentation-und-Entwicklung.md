# Smart Terminal: Dokumentation & Entwicklung

Das Smart Terminal ist die modulare Mittelstufe zwischen dem einfachen Machine Node und einem vollwertigen Main Terminal. Es kombiniert lokale Interaktion (Touch/RFID) mit containerisierter Logik auf Linux-Basis.

---

## Rolle im Gesamtsystem

* **Nutzerinteraktion:** Anzeige von Status, Eingaben über Touch und RFID-basierte Authentifizierung.
* **Orchestrierung:** Koordination lokaler Dienste in einem Werkstattbereich (z. B. Druck-Hub, Materialstation).
* **API-Anbindung:** Kommunikation mit der easyVerwaltung über klar definierte REST-Schnittstellen.

---

## Geplante Ausprägungen

* **3D-Print Broker & Accounting:** [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)

Weitere Varianten können auf derselben technischen Basis ergänzt werden.

---

## Technische Leitplanken

* **Hardware-Basis:** Raspberry Pi (vorzugsweise Pi 4 oder Pi 5), Touch-Display, RFID-Reader.
* **Software-Basis:** Docker-Container für UI, Service-Logik und Schnittstellen.
* **Betriebsmodell:** Kiosk-Frontend für robuste 24/7-Nutzung im Werkstattalltag.
* **Wartbarkeit:** OTA-Updates und reproduzierbare Deployments über CI/CD.

---

## Software-Lifecycle-Standard (alle Smart-Terminals)

Für alle Smart-Terminal-Varianten gilt derselbe Auslieferungsprozess:

1. **Build in GitHub:** Container und SD-Image werden reproduzierbar in GitHub Actions gebaut.
2. **Release-Artefakt:** Das Ergebnis ist ein versioniertes, flashbares `.img.zst` mit Prüfsumme.
3. **Provisioning:** Beim ersten Start konfiguriert sich das Gerät über eine deklarative First-Boot-Datei.
4. **OTA-Betrieb:** Applikationsupdates erfolgen über Container-Rollouts mit Health-Check und Rollback.
5. **OS-Lifecycle:** Host-OS wird nur geplant und versioniert aktualisiert, nicht ad hoc im Feld.

Details und konkrete Ausprägung sind auf der 3D-Print-Server-Seite dokumentiert.

---

## Verknüpfte Seiten

* Projektübersicht: [Home](Home.md)
* DevKit-Uebersicht: [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal.md)
* Einstieg fuer neue Mitwirkende: [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart.md)
* Dezentraler Knoten (Embedded): [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung.md)
* Spezifische Terminal-Ausprägung: [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)