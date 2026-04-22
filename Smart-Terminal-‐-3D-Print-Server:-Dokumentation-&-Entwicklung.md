# Smart Terminal: 3D-Print Broker & Accounting

Der 3D-Print Broker ist eine spezialisierte Ausprägung der Smart Terminals. Er fungiert als intelligente Vermittlungsschicht (Reverse Proxy) zwischen den Slicing-Clients (Notebooks) und der physischen 3D-Druckerflotte. Das System stellt sicher, dass Druckaufträge erst nach erfolgreicher Authentifizierung und Abrechnung via RFID an die Drucker freigegeben werden.

## Navigation

* [Home](Home.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal:-Dokumentation-&-Entwicklung.md)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node:-Dokumentation-&-Entwicklung.md)

---

## Funktionsprinzip: Der PrusaLink-Proxy

Um den Workflow für die Nutzer so nahtlos wie möglich zu gestalten, agiert der Broker als transparenter Interceptor für das Prusa-Ökosystem.

* **Impersonierung:** Der Print Broker emuliert im Netzwerk vier eigenständige Prusa-Drucker-Endpunkte.
* **Job-Interception:** Slicer-Software (z. B. PrusaSlicer) sendet G-Code-Dateien per "Upload & Print" direkt an die IP des Brokers.
* **Staging Area:** Die Dateien werden nicht sofort gedruckt, sondern in einem lokalen Speicherbereich auf dem Pi gepuffert und in der UI-Warteschlange gelistet.
* **Freigabe-Logik:** Erst wenn am Terminal ein Job ausgewählt und per RFID-Scan bezahlt wurde, leitet der Broker die Datei an den echten Ziel-Drucker (via PrusaLink-Protokoll) weiter.

---

## Hardware-Spezifikationen

Aufgrund der hohen Anforderungen an die Responsiveness und die parallele Verarbeitung mehrerer Druck-Streams ist die Hardware-Wahl kritisch.

### Zentralkomponenten
* **Recheneinheit:** Raspberry Pi 4 (4GB RAM) oder Pi 5 für verzögerungsfreie UI-Interaktionen und schnelles File-Handling.
* **Display:** Hochwertiges 5" bis 7" kapazitives Touch-Display (min. 800x480px) mit hoher Bildwiederholrate für ein flüssiges Bediengefühl.
* **RFID-Reader:** USB-Industriestandard zur schnellen und zuverlässigen Identifikation der Mitgliedskarten.
* **Kühlung:** Aktive Kühlung, um thermisches Drosseln (Throttling) bei intensiven Rechenoperationen im 24/7-Betrieb zu verhindern.

---

## Software-Architektur & UI

Das System folgt strikt den Architektur-Prinzipien der Containerisierung und Programmiererfreundlichkeit.

### Kiosk-Frontend
* **Technologie:** Moderne Web-App (HTML/JS/CSS), optimiert für Touch-Eingaben.
* **Anzeige:** Kiosk-Modus ohne sichtbare OS-Elemente für maximale Immersion und Stabilität.
* **Features:**
    * Echtzeit-Liste aller eingegangenen Jobs in der Staging-Area.
    * Visuelle Vorschau (Thumbnails) direkt aus den G-Code-Metadaten.
    * Statusanzeige des Nutzerguthabens nach Karten-Scan.

### Backend & Logik (Docker-Stack)
Die gesamte Logik ist in isolierten Docker-Containern gekapselt:
* **Proxy-Container:** Handhabt die eingehenden API-Requests vom Slicer und simuliert die PrusaLink-Schnittstellen.
* **Accounting-Service:** Kommuniziert mit der easyVerwaltung-API zur Validierung von Guthaben und Buchung von Transaktionen.
* **UI-Server:** Stellt die Weboberfläche für den lokalen Kiosk-Browser bereit.



---

## Deployment & Wartung

Um die Wartbarkeit durch wechselnde Teams sicherzustellen, ist das Deployment hochgradig automatisiert.

* **Standard-Image:** Auslieferung über ein vorkonfiguriertes SD-Karten-Image. Nach dem ersten Bootvorgang werden alle Applikations-Container automatisch via Docker-Pull auf den neuesten Stand gebracht.
* **OTA-Updates:** Software-Aktualisierungen und UI-Anpassungen erfolgen zentral über GitHub Actions. Ein physischer Zugriff auf die Hardware ist für Updates nicht erforderlich.
* **Stateless Host:** Alle spezifischen Konfigurationen liegen in den Docker-Volumes oder werden dynamisch vom Backend bezogen.

---

## Workflow: Vom Slicer zum fertigen Druck

1. **Slicing:** Der Nutzer bereitet sein Modell im Slicer vor und wählt einen der virtuellen Drucker-Endpunkte aus.
2. **Upload:** Durch Klick auf "Upload & Print" wird das File an den Broker gesendet.
3. **Auswahl:** Der Nutzer geht zum Drucker-Hub. Sein Job erscheint sofort flüssig in der Liste auf dem Touchscreen.
4. **Bezahlung:** Job anklicken -> Vorschau prüfen -> RFID-Karte vorhalten.
5. **Druckstart:** Bei Erfolg (Bestätigung durch Backend-API) reicht der Broker die Datei an den echten Prusa weiter, woraufhin dieser den Druckvorgang startet.

---

## Weiterführende Links
* [Home](Home.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal:-Dokumentation-&-Entwicklung.md)
* [[PrusaLink Proxy-Spezifikation]]
* [[UI-Styleguide für Smart Terminals]]
* [[Setup-Anleitung: Docker-Compose für Print-Broker]]