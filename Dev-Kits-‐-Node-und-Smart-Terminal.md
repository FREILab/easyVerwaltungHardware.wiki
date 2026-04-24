# Dev-Kits: Node und Smart Terminal

Diese Seite fasst die beiden Entwicklungs-Kits kompakt zusammen.

## Navigation

* [Home](Home.md)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung.md)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung.md)

---

## 1) Node DevKit

### Bild-Beschreibung

Kompakter Laboraufbau auf isolierender Grundplatte mit klarer Trennung in zwei Zonen:
* **Links (High-Voltage-Zone):** Trafo, Relais und 230V-Klemmen.
* **Rechts (Logic-Zone):** Pico W, NFC-Reader, OLED und Debug-Anschluesse.
* **Signalfluss:** RFID-Scan -> API-Check -> Relais-Freigabe -> Statusanzeige auf OLED/LED.

### Architektur-Bild

```mermaid
flowchart LR
  U[RFID Karte] --> R[NFC Reader]
  R --> C[Pico W Controller]
  C --> A[easyVerwaltung API]
  C --> D[OLED Display]
  C --> L[Status LEDs]
  C --> K[Relais Treiber]
  K --> M[Maschine / Last]
```

### Komponenten

| Kategorie | Komponente | Zweck |
| :--- | :--- | :--- |
| Controller | Raspberry Pi Pico W | Hauptsteuerung, WLAN |
| Identifikation | NFC-Reader | Karten-Scan |
| Anzeige | 0.96" OLED (I2C) | Nutzer-Feedback |
| Schalten | Relais + Treiberstufe | Lastfreigabe |
| Versorgung | 24V Versorgung + Buck | 5V/3.3V Logikspannung |
| Schutz | Hardware-Watchdog | Auto-Recovery bei Haengern |

---

## 2) Smart Terminal DevKit

### Bild-Beschreibung

Interaktiver Kiosk-Aufbau mit Touch-Display, RFID-Eingabe und Docker-Services auf Raspberry Pi:
* **Frontend-Ebene:** Vollbild-Kiosk fuer Bedienung.
* **Service-Ebene:** Queue-, Accounting- und Device-Logik in Containern.
* **Integration:** Druck- oder Werkstatt-Workflows ueber API-Anbindung.

### Architektur-Bild

```mermaid
flowchart LR
  N[Nutzer] --> T[Touch UI im Kiosk]
  N --> X[RFID Reader]
  T --> S[UI Service]
  X --> S
  S --> Q[Queue / Session Service]
  Q --> B[easyVerwaltung Backend]
  Q --> P[PrusaLink / Zielsystem]
  S --> G[Device Agent]
  G --> B
```

### Komponenten

| Kategorie | Komponente | Zweck |
| :--- | :--- | :--- |
| Recheneinheit | Raspberry Pi 4/5 | Host fuer Kiosk und Container |
| Anzeige | 5"-7" Touch-Display | Bedienoberflaeche |
| Identifikation | USB-RFID Reader | Authentifizierung |
| Runtime | Docker + Compose | Isolierte Services |
| Software | UI, Queue, Accounting, Device-Agent | Betriebslogik |
| Betrieb | Aktive Kuehlung + SD-Image | Stabiler 24/7-Einsatz |

---

## Hinweis

Detaillierte System- und Feature-Beschreibungen bleiben auf den jeweiligen Modulseiten. Diese Seite dient als kompakte DevKit-Uebersicht.
