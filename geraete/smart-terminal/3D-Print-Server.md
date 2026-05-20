# Smart Terminal: 3D-Print Broker & Accounting
<a href="https://github.com/user-attachments/assets/c9b2d8f4-cd42-4aed-8d4b-dfb37e9982b9">
  <img src="https://github.com/user-attachments/assets/c9b2d8f4-cd42-4aed-8d4b-dfb37e9982b9" alt="3DPrint" width="600" />
</a>

Der 3D-Print Broker ist eine spezialisierte Ausprägung des Smart Terminals. Er fungiert als Vermittlungsschicht zwischen Slicing-Clients und der 3D-Druckerflotte: Druckaufträge werden erst nach RFID-Authentifizierung und Abrechnung an den Drucker weitergegeben.

## Projektstatus

| Meilenstein | Status | Details |
|-------------|--------|---------|
| Spezifikation (UI/UX, Feature-Set) | ✅ Abgeschlossen | Vollständige Feature-Spezifikation inkl. UI/UX |
| Dev-Kit aufbauen | 🔄 In Entwicklung | Raspberry Pi aufsetzen, Docker-Stack zum Laufen bringen |
| Docker-Stack-Design | 📋 Geplant | Backend (Python/FastAPI), UI (nginx), Device-Agent (Python) |
| SD-Image-Build | 📋 Geplant | pi-gen-basiertes Image mit Kiosk-Modus |
| G-Code Handling | 📋 Geplant | G-Code-Verarbeitung und Weiterleitung an Drucker |
| Abrechnungssystem (easyVerwaltung) | 📋 Geplant | Druckjobs erfassen und über easyVerwaltung abrechnen |

---

## Navigation

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](geraete/Dev-Kits)
* [Smart Terminal: Dokumentation & Entwicklung](geraete/smart-terminal/Dokumentation-und-Entwicklung)
* [Machine Node: Dokumentation & Entwicklung](geraete/machine-node/Dokumentation-und-Entwicklung)

---

## Funktionsprinzip

Der Broker emuliert die PrusaLink-Schnittstelle der echten Drucker. Aus Sicht des Slicers (z. B. PrusaSlicer) verhält sich der Pi wie vier separate Prusa-Drucker.

**Ablauf:**
1. Der Nutzer sliced sein Modell und sendet es per "Upload & Print" an den Broker.
2. Der Job landet in einer Staging-Queue — der Drucker startet noch nicht.
3. Am Terminal wählt der Nutzer seinen Job aus, hält die RFID-Karte vor und bestätigt die Bezahlung.
4. Der Broker leitet die Datei an den echten Zieldrucker weiter.

---

## Software-Architektur

Drei Docker-Container auf dem Raspberry Pi:

| Container | Sprache | Aufgabe |
|-----------|---------|---------|
| **backend** | Python / FastAPI | Hauptprogramm: PrusaLink-Emulation, Job-Queue, RFID-Session-Management, easyVerwaltung-API, Printer-Forwarding |
| **ui** | HTML / JS / CSS + nginx | Kiosk-Frontend — reine Darstellung, kommuniziert mit `backend` per REST |
| **device-agent** | Python | Hardware-HAL: RFID (SPI), GPIO (Relais), I²C — exponiert Events per WebSocket, Commands per REST |

Der Kiosk-Browser läuft auf dem Host-OS (Chromium, DSI-Display) und öffnet `localhost:80` — die UI des `ui`-Containers.

---

## Nutzeroberfläche (Anforderungen)

Die UI läuft lokal im Kiosk-Modus und muss touch-bedienbar sein.

**Druckliste:**
- Zeigt alle Jobs in der Staging-Queue mit Vorschaubild, Dateiname, Druckdauer, Filamentmenge und Preis.
- Jeder Job hat eine begrenzte Lebensdauer in der Queue; nach Ablauf verschwindet er automatisch.

**RFID-Session:**
- Karte vorhalten öffnet eine zeitlich begrenzte Session.
- Innerhalb der Session: Guthaben anzeigen, aufladen, Transaktionen einsehen.

**Druckstart:**
- Job auswählen → Preis bestätigen → Weitergabe an Drucker.
- Ohne aktive Session und ausreichend Guthaben kein Start.

---

## Drucker-Konfiguration

IP-Adressen und PrusaLink API-Tokens der vier Drucker liegen in `printers.json` auf dem Proxmox-Share — nicht im SD-Image, nicht auf dem easyVerwaltung-Server.

```
GET {OTA_MANIFEST_URL_BASE}/terminals/3d-print-server/printers.json
```

Das Backend lädt die Datei beim Start und wiederholt das Polling periodisch. Ändert sich eine IP oder ein Token, reicht es die Datei auf dem Share zu aktualisieren — kein Neustart des Pi nötig.

| Feld | Beschreibung |
|------|-------------|
| `id` | Interner Bezeichner (z. B. `prusa-01`) |
| `name` | Anzeigename in der UI (z. B. `Prusa MK4 #1`) |
| `ip` | Lokale IP des Druckers |
| `token` | PrusaLink API-Token (HTTP-Basic-Auth) |

→ Format und vollständiges Beispiel: [Infrastruktur: Proxmox-Share](infrastruktur/Proxmox-Share#printersjson-3d-print-server)

---

## Betrieb

- Updates erfolgen per OTA: neue Container-Images werden ohne SD-Karten-Tausch eingespielt.
- Bei schwerem Fehler: SD neu flashen, Gerät ist in Minuten wieder produktiv.
- Gerätespezifische Konfiguration (`TERMINAL_ID`) wird beim ersten Start provisioniert; Drucker-IPs und -Tokens kommen aus `printers.json` auf dem Share.

---

## Weiterführende Links
* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Smart Terminal: Dokumentation & Entwicklung](geraete/smart-terminal/Dokumentation-und-Entwicklung)
* [User Stories](geraete/smart-terminal/User-Stories-3D-Print-Server)
* [Roadmap & Projektstatus](Roadmap)
