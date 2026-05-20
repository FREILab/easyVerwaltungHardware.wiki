# Infrastruktur: Proxmox-Share

Der Proxmox-Share ist der zentrale Ablageort für alle Firmware- und Software-Artefakte. Ein einfacher HTTP-Server (nginx) liefert die Dateien aus. Nodes und Terminals nutzen denselben Share — gleicher Mechanismus, gleiche Manifest-Struktur.

---

## Share-Struktur

```
/share/
│
├── nodes/                               ← Machine Nodes (RP2040, ESP32)
│   ├── manifest.json
│   ├── stable/
│   │   ├── rp2040/
│   │   │   ├── v1.4.bin
│   │   │   └── v1.4.sha256
│   │   └── esp32/
│   │       ├── v1.4.bin
│   │       └── v1.4.sha256
│   └── beta/
│       └── rp2040/
│           ├── v1.5-rc1.bin
│           └── v1.5-rc1.sha256
│
└── terminals/                           ← Smart Terminals (Raspberry Pi)
    ├── roles.json                       ← Rollenliste für First-Boot-Kiosk
    │
    ├── 3d-print-server/
    │   ├── manifest.json
    │   ├── printers.json                ← Drucker-IPs + API-Tokens (wird vom Backend geladen)
    │   ├── stable/
    │   │   └── v1.4/
    │   │       ├── image.tar
    │   │       └── image.tar.sha256
    │   └── beta/
    │       └── v1.5-rc1/
    │           ├── image.tar
    │           └── image.tar.sha256
    │
    └── lasersaur-hmi/                   ← zukünftige Variante
        └── manifest.json
```

---

## manifest.json (Nodes)

```json
{
  "stable": {
    "rp2040": { "version": "1.4", "url": "/nodes/stable/rp2040/v1.4.bin", "sha256": "abc123..." },
    "esp32":  { "version": "1.4", "url": "/nodes/stable/esp32/v1.4.bin",  "sha256": "def456..." }
  },
  "beta": {
    "rp2040": { "version": "1.5-rc1", "url": "/nodes/beta/rp2040/v1.5-rc1.bin", "sha256": "..." }
  }
}
```

## manifest.json (Terminal)

```json
{
  "stable": { "version": "1.4",    "url": "/terminals/3d-print-server/stable/v1.4/image.tar",        "sha256": "..." },
  "beta":   { "version": "1.5-rc1","url": "/terminals/3d-print-server/beta/v1.5-rc1/image.tar",      "sha256": "..." }
}
```

## roles.json (First-Boot-Kiosk)

```json
[
  { "id": "3d-print-server",  "label": "3D-Print Server",  "manifest": "/terminals/3d-print-server/manifest.json" },
  { "id": "lasersaur-hmi",    "label": "Lasersaur HMI",    "manifest": "/terminals/lasersaur-hmi/manifest.json" }
]
```

---

## Wie CI den Share befüllt

**Nodes** (GitHub Actions):
```bash
# Binary bauen
pio run -e rp2040_stable
sha256sum .pio/build/rp2040/firmware.bin > firmware.sha256
# Auf Share ablegen (via SSH/SCP oder Mount)
scp firmware.bin proxmox:/share/nodes/stable/rp2040/v1.4.bin
scp firmware.sha256 proxmox:/share/nodes/stable/rp2040/v1.4.sha256
# manifest.json aktualisieren
ssh proxmox "update-manifest.sh nodes stable rp2040 1.4"
```

**Terminals** (GitHub Actions):
```bash
# Image bauen und exportieren
docker build -t smart-terminal:v1.4 .
docker save smart-terminal:v1.4 | gzip > image.tar
sha256sum image.tar > image.tar.sha256
# Auf Share ablegen
scp image.tar proxmox:/share/terminals/3d-print-server/stable/v1.4/image.tar
scp image.tar.sha256 proxmox:/share/terminals/3d-print-server/stable/v1.4/image.tar.sha256
# manifest.json aktualisieren
ssh proxmox "update-manifest.sh terminals/3d-print-server stable 1.4"
```

---

## Wie Geräte den Share nutzen

**Node** (im `OtaUpdateManager`):
```
GET /nodes/manifest.json
→ aktuelle Version mit laufender Version vergleichen
→ neu? → Binary laden → sha256 prüfen → flashen → Neustart
```

**Terminal** (Systemd-Timer, stündlich):
```
GET /terminals/3d-print-server/manifest.json
→ aktuelle Version mit laufender Version vergleichen
→ neu? → image.tar laden → sha256 prüfen → docker load → docker compose up -d
```

**First-Boot-Kiosk**:
```
GET /terminals/roles.json
→ Rollen anzeigen
→ Auswahl → manifest.json der Rolle laden → image.tar laden → docker load → Neustart
```

---

## printers.json (3D-Print Server)

Drucker-IPs und PrusaLink API-Tokens liegen in einer eigenen Datei auf dem Share — nicht im SD-Image, nicht per Server-API. Das Backend lädt sie beim Start und aktualisiert sie periodisch.

```json
[
  { "id": "prusa-01", "name": "Prusa MK4 #1", "ip": "192.168.1.101", "token": "abc123..." },
  { "id": "prusa-02", "name": "Prusa MK4 #2", "ip": "192.168.1.102", "token": "def456..." },
  { "id": "prusa-03", "name": "Prusa MK4 #3", "ip": "192.168.1.103", "token": "ghi789..." },
  { "id": "prusa-04", "name": "Prusa MK4 #4", "ip": "192.168.1.104", "token": "jkl012..." }
]
```

Ändert sich eine IP oder ein Token: Datei auf dem Share aktualisieren — beim nächsten Polling-Intervall des Backends greifen die neuen Werte, ohne dass das Gerät angefasst werden muss.

---

## Was der Share nicht enthält

| Kategorie | Wo es liegt |
|-----------|------------|
| Shared Secrets (`API_TOKEN`, `API_URL`) | Im SD-Image via GitHub Secrets gebacken (`/etc/smart-terminal/base.env`) |
| Gerätespezifische Config (`TERMINAL_ID`) | Beim First-Boot über die Touch-UI eingeben |

---

## Verknüpfte Seiten

* [Deployment & Betrieb: Machine Node](geraete/machine-node/Deployment)
* [Deployment & Betrieb: Smart Terminal](geraete/smart-terminal/Deployment)
