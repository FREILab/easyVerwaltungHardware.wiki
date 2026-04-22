# Smart Terminal: Dokumentation & Entwicklung

Das Smart Terminal ist die modulare Mittelstufe zwischen dem einfachen Machine Node und einem vollwertigen Main Terminal. Es kombiniert lokale Interaktion (Touch/RFID) mit containerisierter Logik auf Linux-Basis.

---

## Rolle im Gesamtsystem

* **Nutzerinteraktion:** Anzeige von Status, Eingaben über Touch und RFID-basierte Authentifizierung.
* **Orchestrierung:** Koordination lokaler Dienste in einem Werkstattbereich (z. B. Druck-Hub, Materialstation).
* **API-Anbindung:** Kommunikation mit der easyVerwaltung über klar definierte REST-Schnittstellen.

---

## Geplante Ausprägungen

* **3D-Print Broker & Accounting:** [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server:-Dokumentation-&-Entwicklung.md)

Weitere Varianten können auf derselben technischen Basis ergänzt werden.

---

## Technische Leitplanken

* **Hardware-Basis:** Raspberry Pi (vorzugsweise Pi 4 oder Pi 5), Touch-Display, RFID-Reader.
* **Software-Basis:** Docker-Container für UI, Service-Logik und Schnittstellen.
* **Betriebsmodell:** Kiosk-Frontend für robuste 24/7-Nutzung im Werkstattalltag.
* **Wartbarkeit:** OTA-Updates und reproduzierbare Deployments über CI/CD.

---

## Verknüpfte Seiten

* Projektübersicht: [Home](Home.md)
* Dezentraler Knoten (Embedded): [Machine Node: Dokumentation & Entwicklung](Machine-Node:-Dokumentation-&-Entwicklung.md)
* Spezifische Terminal-Ausprägung: [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server:-Dokumentation-&-Entwicklung.md)