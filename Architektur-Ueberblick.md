# Architektur

Leitlinien für alle Geräte: 24/7-Betrieb in der Werkstatt, wartbar durch wechselnde Ehrenamtliche.

## Prinzipien

| Prinzip | Umsetzung |
|---|---|
| Zuverlässigkeit | Watchdog, State Machine, kein Blockieren bei Netzproblemen. Im Fehlerfall sicherer Zustand: Relais offen, Maschine aus. |
| Stateless Hardware | Nutzer, Berechtigungen, Preise liegen in easyVerwaltung. Geräte setzen nur die API-Antwort um. |
| Wenig Spezialwissen | Verbreitete Technik (PlatformIO/C++, Docker, REST, KiCad). Gerätespezifisches steht in Konfiguration, nicht im Code. |
| Eine Quelle | Code, Platinen und Doku im Repo [easyVerwaltungHardware](https://github.com/FREILab/easyVerwaltungHardware). Änderungen per Pull Request. |
| OTA | Bei ca. 30 Geräten Pflicht. Jedes Gerät meldet seine Version an easyVerwaltung. |
| Standardteile | Steckbare Module statt Festverlöten, Custom-PCB nur wo Sicherheit, EMV oder Bauform es verlangen. |
| 230 V und EMV | Kriech- und Luftstrecken einhalten, Filter und Layout gegen Einstreuung großer Maschinen. Details in den Layoutregeln der RFID-Box im Repo. |

## Geräteklassen

| Klasse | Basis | Beispiele |
|---|---|---|
| Embedded | ESP32 / ESP32-S3 / Arduino, PlatformIO | [RFID-Box](rfid-box-Dokumentation), Tür, Lasersaur-HMI |
| Smart Terminal | Raspberry Pi, Docker, Web-UI im Kiosk | [3D-Print-Server](smart-terminal-3D-Print-Server) |

Projektliste mit Status: [README im Repo](https://github.com/FREILab/easyVerwaltungHardware#readme).

## API zu easyVerwaltung

| | Legacy | Neu |
|---|---|---|
| Aufruf | `GET /machine_try_login/{token}/{name}/{id}/{uid}` | `POST /api/service/machine/login` (JSON) |
| Auth | Token in der URL | `X-Service-Token` im Header |
| Modi | – | `heartbeat` (Karte liegt dauerhaft an), `single` (einmalig) |
| Nutzer | `RFID_BOX_legacy`, `*_legacy` | `*_easyVerwaltung`, Smart Terminal |

Spezifikation: [machine-service.md](https://github.com/FREILab/easyVerwaltung/blob/test/docs/integrations/machine-service.md) und [payment-service.md](https://github.com/FREILab/easyVerwaltung/blob/test/docs/integrations/payment-service.md) im easyVerwaltung-Repo.

## Build und CI

Artefakte werden in GitHub Actions gebaut. `main` ist der Stand im Betrieb und gegen Löschen und Force-Push geschützt.
