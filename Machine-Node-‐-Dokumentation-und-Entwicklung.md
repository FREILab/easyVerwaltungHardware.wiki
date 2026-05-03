# Machine Node: Dokumentation & Entwicklung

Der Machine Node ist das dezentrale Embedded-Modul zur sicheren Freischaltung von Vereinsmaschinen.

## Navigation

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)

---

## Rolle im Gesamtsystem

* Authentifizierung von Nutzern via RFID.
* Sichere Lastfreigabe ueber Relaisstufe.
* Fail-Safe Verhalten bei API-/Netzwerk- oder Firmware-Fehlern.

---

## Sicherheitsrahmen

> [!CAUTION]
> Der Betrieb erfolgt in Umgebungen mit Netzspannung. Aufbau, Messung und Inbetriebnahme duerfen nur qualifiziert und nach Sicherheitsstandard erfolgen.

---

## Technische Leitplanken

* **Controller-Klasse:** RP2040-basierter Node (z. B. Pico W).
* **Firmware-Prinzip:** Klare Zustandslogik mit Watchdog-Absicherung.
* **Backend-Kopplung:** Stateless Validierung gegen easyVerwaltung-API.
* **Wartung:** Einheitliche Firmware-Basis plus konfigurierbare Geraeteparameter.

---

## DevKit-Details

Die konkreten DevKit-Informationen (Bildbeschreibung, Architekturbild, Komponentenliste) sind zentral gepflegt unter:

* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)

---

## Weiterfuehrende Links

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)
