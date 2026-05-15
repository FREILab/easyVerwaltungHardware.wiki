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
| Docker-Stack-Design | 📋 Geplant | Proxy, Accounting, UI, Device-Agent |
| SD-Image-Build | 📋 Geplant | pi-gen-basiertes Image mit Kiosk-Modus |
| G-Code Handling | 📋 Geplant | G-Code-Verarbeitung und Weiterleitung an Drucker |
| Abrechnungssystem (easyVerwaltung) | 📋 Geplant | Druckjobs erfassen und über easyVerwaltung abrechnen |

---

## Navigation

* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Dev-Kits: Node und Smart Terminal](Dev-Kits-‐-Node-und-Smart-Terminal)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung)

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

Der Stack läuft containerisiert auf einem Raspberry Pi. Die genaue Technologiewahl ist offen — folgende Zuständigkeiten müssen abgedeckt sein:

| Komponente | Aufgabe |
|------------|---------|
| **Proxy** | Nimmt G-Code-Uploads vom Slicer entgegen, puffert Jobs in der Staging-Queue |
| **UI** | Touch-Oberfläche für Job-Auswahl, RFID-Session und Guthabenverwaltung |
| **Accounting** | Kommuniziert mit der easyVerwaltung-API: Guthaben prüfen, Buchung auslösen |
| **Device-Agent** | Heartbeat, Gesundheitsstatus, Update-Kanal |

Das Host-OS ist ein schlankes Raspberry-Pi-Image, das den Docker-Stack beim Boot startet und einen Kiosk-Browser öffnet.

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

## Betrieb

- Updates erfolgen per OTA: neue Container-Images werden ohne SD-Karten-Tausch eingespielt.
- Bei schwerem Fehler: SD neu flashen, Gerät ist in Minuten wieder produktiv.
- Gerätespezifische Konfiguration (Terminal-ID, Drucker-Mapping, API-URL) wird beim ersten Start provisioniert.

---

## Weiterführende Links
* [Home](Home)
* [Onboarding: Entwicklungsstart](Onboarding-‐-Entwicklungsstart)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Roadmap & Projektstatus](Roadmap)
