# Smart Terminal: 3D-Print-Server
<a href="https://github.com/user-attachments/assets/c9b2d8f4-cd42-4aed-8d4b-dfb37e9982b9">
  <img src="https://github.com/user-attachments/assets/c9b2d8f4-cd42-4aed-8d4b-dfb37e9982b9" alt="3DPrint" width="600" />
</a>

Das Smart Terminal ist die Geräteklasse für Werkstattbereiche mit Touch-Bedienung: Raspberry Pi, Docker, Web-UI im Kiosk. Einzige Ausprägung bisher ist der 3D-Print-Server. Er vermittelt zwischen PrusaSlicer und den vier Druckern: Ein Job startet erst nach RFID-Login, Einweisungsprüfung und Abbuchung. Code, Konfiguration und Tests: [software/SmartTerminal_3D_Print](https://github.com/FREILab/easyVerwaltungHardware/tree/main/software/SmartTerminal_3D_Print).

## Stand (Dez. 2026)

| Bereich | Status |
|---|---|
| Docker-Stack (backend, ui, device-agent), Kiosk auf Pi 5 + 5" DSI | ✅ Läuft im Demo-Betrieb (`main`) |
| PrusaLink-Emulation, `.gcode`/`.bgcode`-Parser, Queue | ✅ Fertig |
| Weiterleitung an echte Drucker (PrusaLink-Client) | ✅ Fertig |
| Abrechnung und Einweisungsprüfung über easyVerwaltung | ✅ Fertig auf `feature/smartterminal-easyverwaltung-live` (Draft-PR #14), gegen Testinstanz getestet |
| PN532, LED, Buzzer im device-agent | Offen |
| SD-Image und OTA-Publishing | Vorbereitet, Workflows deaktiviert |

## Ablauf

1. PrusaSlicer schickt den Job an `<Terminal-IP>:8101`–`8104` (ein Port pro Drucker). Der Job wartet 5 min in der Queue.
2. Nutzer wählt den Job am Terminal und hält die Karte vor.
3. Terminal prüft die Einweisung (`machine/login` am Maschinendienst) und autorisiert am Payment-Dienst (`payment/authorize`).
4. Nach Bestätigung: `payment/charge`, dann Upload und Start am Drucker. Guthaben und Minuslimit entscheidet der Server.

## Architektur

| Container | Aufgabe |
|---|---|
| backend (FastAPI) | PrusaLink-Emulation, Queue (SQLite), Sessions, easyVerwaltung-Client, Drucker-Weiterleitung |
| ui (nginx) | Touch-UI im Kiosk-Browser |
| device-agent | RFID (SPI), LED, Buzzer |

## Konfiguration

`config/terminal.env` auf dem Gerät (Vorlage `terminal.example.env`): easyVerwaltung-URL, Maschinen- und Payment-Dienst mit Token, Sachkonto/Kostenstelle, `EASYVERWALTUNG_READONLY` (Schreibsperre, Default an). Drucker-Zugänge in `config/printers*.json`. Secrets gehören nie ins Repo.

## Tests

`pytest` in `services/backend`, Testkonzept in vier Stufen (Entwicklung, Testinstanz, Pre-Release nur lesend gegen Produktion, nach Deployment): `docs/TESTKONZEPT.md` im Terminal-Ordner.

## Siehe auch
Einrichtung und Deployment: [scripts/README.md](https://github.com/FREILab/easyVerwaltungHardware/blob/main/software/SmartTerminal_3D_Print/scripts/README.md) · [User Stories](smart-terminal-User-Stories) · [Roadmap](Roadmap)
