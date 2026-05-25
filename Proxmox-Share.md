# Infrastruktur: Proxmox-Share

Der Proxmox-Share ist der zentrale Ablageort für alle Firmware- und Software-Artefakte. Ein einfacher HTTP-Server (nginx) liefert die Dateien aus. Nodes und Terminals nutzen denselben Share — gleicher Mechanismus, gleiche Manifest-Struktur.

---

## Share-Struktur

```
/share/
│
├── nodes/                               ← Machine Nodes
│   ├── fleet.json                       ← Node-ID → Channel + Projekt-Zuweisung (z.B. RFID_BOX_legacy)
│   ├── manifest.json
│   ├── stable/
│   │   └── RFID_BOX_legacy/
│   │       ├── v1.0.1.bin
│   │       └── v1.0.1.sha256
│   ├── beta/
│   │   └── RFID_BOX_legacy/
│   │       ├── v1.1.0-beta.1.bin
│   │       └── v1.1.0-beta.1.sha256
│   └── dev/
│       └── RFID_BOX_legacy/
│           ├── v1.1.0-dev.1.bin
│           └── v1.1.0-dev.1.sha256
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
    "RFID_BOX_legacy": { "version": "1.0.1",        "url": "/nodes/stable/RFID_BOX_legacy/v1.0.1.bin",        "sha256": "..." }
  },
  "beta": {
    "RFID_BOX_legacy": { "version": "1.1.0-beta.1", "url": "/nodes/beta/RFID_BOX_legacy/v1.1.0-beta.1.bin",  "sha256": "..." }
  },
  "dev": {
    "RFID_BOX_legacy": { "version": "1.1.0-dev.1",  "url": "/nodes/dev/RFID_BOX_legacy/v1.1.0-dev.1.bin",    "sha256": "..." }
  }
}
```

## fleet.json (Nodes)

Explizites Opt-in pro Node — nicht gelistete Nodes erhalten kein Update. Jeder Eintrag definiert Channel **und** Firmware-Projekt:

```json
{
  "nodes": {
    "xtool-01":        { "channel": "stable", "project": "easyVerwaltung"  },
    "3dprinter-01":    { "channel": "stable", "project": "easyVerwaltung"  },
    "metal-mill-01":   { "channel": "stable", "project": "RFID_BOX_legacy" },
    "wood-bandsaw-01": { "channel": "stable", "project": "easyVerwaltung"  }
  }
}
```

**Testlauf auf einzelnem Node:** `"channel": "beta"` setzen → Node zieht beim nächsten Check die Testversion → nach Abnahme wieder auf `"stable"`.

**Migration Legacy → easyVerwaltung:** `"project"` ändern → Device lädt beim nächsten Check automatisch die neue Firmware. Kein USB, kein physischer Zugriff. Rollback identisch.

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
# Generic Binary bauen (keine device-spezifischen Flags)
pio run -e generic
sha256sum .pio/build/generic/firmware.bin > firmware.sha256
# Auf Share ablegen (via SSH/SCP)
scp .pio/build/generic/firmware.bin proxmox:/share/nodes/stable/RFID_BOX_legacy/v1.0.1.bin
scp firmware.sha256 proxmox:/share/nodes/stable/RFID_BOX_legacy/v1.0.1.sha256
# manifest.json aktualisieren
ssh proxmox "update-node-manifest.sh stable RFID_BOX_legacy 1.0.1"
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

**Node** (im Firmware-OTA-Manager, beim Boot und alle 6h):
```
GET /nodes/fleet.json
→ eigene machine_id suchen → { channel, project } ermitteln
→ nicht gefunden → kein Update (fail-safe)
GET /nodes/manifest.json
→ manifest[channel][project] → version, url, sha256
→ project oder version verschieden? → Binary laden → sha256 prüfen → flashen → Neustart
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

## Zugriffsschutz (nginx Basic Auth)

Der Share ist per HTTP Basic Auth geschützt. nginx-Konfiguration (Ausschnitt):

```nginx
location /share/nodes/ {
    auth_basic "nodes";
    auth_basic_user_file /etc/nginx/.htpasswd_nodes;
}
```

Credentials:
- **Nodes (read-only):** `ota_share_user` / `ota_share_pass` – in `platformio.secrets.ini`, werden als Build-Flag in die Firmware gebacken
- **CI (read-write via SCP):** SSH-Key, kein HTTP-Zugriff nötig

---

## Was der Share nicht enthält

| Kategorie | Wo es liegt |
|-----------|------------|
| Shared Secrets (`API_TOKEN`, `API_URL`) | Im SD-Image via GitHub Secrets gebacken (`/etc/smart-terminal/base.env`) |
| Gerätespezifische Config (`TERMINAL_ID`) | Beim First-Boot über die Touch-UI eingeben |
| Node-Identity (`machine_id`, `ota_hostname`) | In NVS (ESP32 Preferences) – beim USB-Erstflash geschrieben |
| Share-Credentials (`ota_share_user/pass`) | In `platformio.secrets.ini` + GitHub Secrets, als Build-Flag in Firmware |

---

## Verknüpfte Seiten

* [Deployment & Betrieb: Machine Node](machine-node-Deployment)
* [Deployment & Betrieb: Smart Terminal](smart-terminal-Deployment)
