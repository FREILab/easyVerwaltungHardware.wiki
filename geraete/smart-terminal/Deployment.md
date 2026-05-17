# Deployment & Betrieb: Smart Terminal

Smart Terminals sind Raspberry-Pi-Geräte unter Linux. Der User-Code (UI, Abrechnungssystem, PrusaLink-API) läuft in Docker-Containern.

**Rahmenbedingungen:**
- GPIO-Peripherie: RFID (SPI), Display (DSI + Touch), Relais (GPIO), I²C-Sensoren
- Netzwerk: gemischt — LAN und WiFi, je nach Standort
- Flottengröße: 1–3 Geräte im ersten Jahr

---

## Update-Mechanismus: Proxmox-Share

Derselbe Ablageort wie bei den Machine Nodes — ein HTTP-Server auf dem Proxmox-Share. CI legt Artefakte ab, Geräte holen sie selbst.

```mermaid
flowchart LR
    dev["💻 VS Code\nWindows · macOS · Linux"]
    gh["⚙️ GitHub Actions"]
    share["🗄️ Proxmox-Share\nHTTP-Server"]
    pi["🍓 Raspberry Pi\nSystemd-Timer · stündlich"]

    dev -->|git push| gh
    gh -->|"docker build\ndocker save → image.tar\n+ manifest.json"| share
    share -->|"manifest.json lesen\nVersion neu?\n→ image.tar laden\n→ sha256 prüfen\n→ docker load\n→ docker compose up -d"| pi

    style dev   fill:#334155,color:#f1f5f9,stroke:#475569
    style gh    fill:#1e3a5f,color:#f1f5f9,stroke:#2563eb
    style share fill:#1e3a5f,color:#f1f5f9,stroke:#2563eb
    style pi    fill:#14532d,color:#f1f5f9,stroke:#16a34a
```

**Struktur auf dem Share:**

```
/smart-terminal/
  manifest.json
  stable/
    v1.4/
      smart-terminal.tar
      smart-terminal.tar.sha256
  beta/
    v1.5-rc1/
      smart-terminal.tar
      ...
```

**`manifest.json` (Beispiel):**

```json
{
  "stable": { "version": "1.4", "url": "/smart-terminal/stable/v1.4/smart-terminal.tar", "sha256": "abc123..." },
  "beta":   { "version": "1.5-rc1", "url": "/smart-terminal/beta/v1.5-rc1/smart-terminal.tar", "sha256": "..." }
}
```

Rollback: im `manifest.json` auf die alte Version zeigen — Pi lädt beim nächsten Check die vorherige Version.

---

## Szenarien

### 1 — Entwicklung (Dev Kit)

Ziel: Änderung im Code → läuft sofort auf dem Pi, ohne CI-Umweg.

#### Schritt 0 — Einmalige Ersteinrichtung (nur beim allerersten Mal)

Standard Pi OS Lite mit Pi Imager flashen — **kein Custom Image nötig**:

| Pi Imager Option | Wert |
|-----------------|------|
| Hostname | `smartterminal-dev` |
| SSH | aktivieren, eigenen Public Key eintragen |
| WiFi | SSID + Passwort |

Nach dem ersten Boot — IP via Router-UI oder `ping smartterminal-dev.local` finden — einmalig Bootstrap-Skript ausführen:

```bash
ssh MY_USER_NAME@smartterminal-dev.local \
  "git clone https://github.com/yourorg/easyVerwaltungHardware.git ~/easyVerwaltung && \
   bash ~/easyVerwaltung/software/SmartTerminal_3D_Print/scripts/setup-dev.sh"
```

Das Skript installiert Docker, richtet den dev-boot-screen-Service ein und fragt am Ende ob neu gestartet werden soll. **Danach ist dieser Schritt nie wieder nötig.**

Das Repository liegt danach unter `~/easyVerwaltung/` auf dem Pi.

---

#### Schritt 1 — VS Code Remote SSH einrichten (einmalig auf dem Entwickler-PC)

**1. Extension installieren**

In VS Code die Extension **Remote - SSH** (`ms-vscode-remote.remote-ssh`) installieren:

```
Extensions (Ctrl+Shift+X) → "Remote - SSH" suchen → Install
```

**2. SSH-Config eintragen** (optional, erspart das Eintippen des Hostnamens)

Datei `~/.ssh/config` öffnen (anlegen falls nicht vorhanden) und eintragen:

```
Host smartterminal-dev
    HostName smartterminal-dev.local
    User MY_USER_NAME
    IdentityFile ~/.ssh/id_ed25519
```

> `IdentityFile` anpassen falls der eigene Key anders heißt (`id_rsa`, etc.).

**3. Mit dem Pi verbinden**

```
F1 → "Remote-SSH: Connect to Host…" → smartterminal-dev
```

Oder ohne SSH-Config: direkt `MY_USER_NAME@smartterminal-dev.local` eingeben.

VS Code öffnet ein neues Fenster und installiert den Remote-Server auf dem Pi (einmalig, ~1 Minute).

**4. Projektordner öffnen**

Im Remote-Fenster:

```
File → Open Folder → /home/MY_USER_NAME/easyVerwaltung/software/SmartTerminal_3D_Print
```

Ab jetzt: Dateien bearbeiten, Terminal öffnen (`Ctrl+ö`) und `docker compose up --build` direkt auf dem Pi ausführen.

**5. Lokale Drucker-Config anlegen** (kein Share-Zugriff nötig)

```bash
cp config/printers.example.json config/printers.dev.json
# printers.dev.json öffnen und echte IPs + Tokens eintragen
```

`docker-compose.override.yml` mountet `config/` in den Backend-Container und setzt `PRINTERS_CONFIG_FILE=/config/printers.dev.json`. Das Backend liest diese Datei statt die Share-URL abzurufen — der easyVerwaltung-Server muss nicht erreichbar sein.

> `printers.dev.json` ist gitignored — Tokens landen nicht im Repo.

---

#### Verbindung herstellen

Der Dev-Kit-Pi zeigt beim Boot automatisch seine Verbindungsinfos auf dem DSI-Display — kein IP-Nachschlagen nötig:

```
┌──────────────────────────────────────┐
│  DEV KIT  Smart Terminal 3D-Print   │
│                                      │
│  Hostname   smartterminal-dev.local  │
│  IP         192.168.1.42             │
│                                      │
│  VS Code → Remote SSH                │
│  ssh MY_USER_NAME@smartterminal-dev.local  │
│                                      │
│  Weiter zu localhost in 30s …        │
└──────────────────────────────────────┘
```

Der Bildschirm bleibt 30 Sekunden — genug Zeit damit der Docker-Stack hochfährt — und leitet dann automatisch zur App weiter.

**Voraussetzungen (einmalig, per Pi Imager beim Flashen):**
- Hostname auf `smartterminal-dev` setzen → ergibt `smartterminal-dev.local` via mDNS
- Eigenen SSH Public Key eintragen (unter "Allow public-key authentication only")
- Danach immer: `ssh MY_USER_NAME@smartterminal-dev.local` — keine IP, kein Passwort

#### Entwicklungs-Workflow

```
Entwickler (VS Code Remote SSH) ──SSH──► Dev-Kit-Pi
                                          └─ docker compose up --build
```

- VS Code verbindet sich per **Remote SSH** direkt mit dem Dev-Kit-Pi.
- Code liegt auf dem Pi, Änderungen sind sofort sichtbar — kein Push, kein CI.
- `docker compose up --build` baut das Image lokal auf dem Pi und startet den Stack neu.
- `docker-compose.override.yml` aktiviert `uvicorn --reload` im Backend und Volume-Mounts für alle Services.

Wenn eine Änderung bereit ist: `git push` → CI baut Image → landet per Share-Update auf Produktivgeräten.

---

### 2 — First Boot

Ziel: Neues Gerät ohne manuellen Zwischenschritt in Betrieb nehmen.

**Konfiguration in zwei Schichten:**

| Schicht | Inhalt | Herkunft |
|---------|--------|----------|
| **Shared** | `API_TOKEN`, `API_URL`, `OTA_MANIFEST_URL`, `OTA_CHANNEL` | Im SD-Image eingebacken — via GitHub Secrets beim CI-Build |
| **Gerätespezifisch** | `TERMINAL_ID` | Beim First-Boot über die Touch-UI eingeben |
| **Share-basiert (3D-Print-Server)** | Drucker-IPs, Drucker-Mapping | `printers.json` auf dem Proxmox-Share (wird vom Backend geladen), nicht im SD-Image |

Der manuelle Copy-Schritt (`terminal.env` auf Boot-Partition) entfällt vollständig.

**Workflow:**

```mermaid
flowchart LR
    ci["⚙️ GitHub Actions\nSD-Image Build"]
    imager["💻 Pi Imager\nFlashen + WiFi/SSH"]
    pi["🍓 Raspberry Pi"]
    ui["👆 First-Boot UI\n(Touch)"]
    prod["✅ Produktivmodus"]

    ci -->|"Shared Secrets\nins Image gebacken\n(API_TOKEN etc.)"| imager
    imager -->|"SD einsetzen\n→ starten"| pi
    pi -->|"TERMINAL_ID eingeben"| ui
    ui -->|"image.tar vom Share\ndocker load\ndocker compose up"| prod

    style ci   fill:#1e3a5f,color:#f1f5f9,stroke:#2563eb
    style imager fill:#334155,color:#f1f5f9,stroke:#475569
    style pi   fill:#14532d,color:#f1f5f9,stroke:#16a34a
    style ui   fill:#4a1d96,color:#f1f5f9,stroke:#7c3aed
    style prod fill:#14532d,color:#f1f5f9,stroke:#16a34a
```

**SD-Image Build (GitHub Actions):**
Shared Secrets werden beim CI-Build als `base.env` ins Image gebacken — landen unter `/etc/smart-terminal/base.env` auf dem Pi:

```yaml
# .github/workflows/sd-image.yml (Auszug)
- name: Inject shared config
  run: |
    cat > stage-custom/base.env <<EOF
    API_URL=${{ secrets.API_URL }}
    API_TOKEN=${{ secrets.API_TOKEN }}
    OTA_MANIFEST_URL=${{ secrets.OTA_MANIFEST_URL }}
    OTA_CHANNEL=stable
    EOF
```

**First-Boot-Service:**
`firstboot.sh` merged `base.env` (im Image) mit der gerätespezifischen Config aus der Touch-UI zu `/opt/smart-terminal/config/terminal.env`:

```bash
cat /etc/smart-terminal/base.env > /opt/smart-terminal/config/terminal.env
echo "TERMINAL_ID=${TERMINAL_ID}" >> /opt/smart-terminal/config/terminal.env
# Drucker-IPs: nicht lokal im terminal.env — kommen aus printers.json auf dem Proxmox-Share.
```

Hinweis: Der 3D-Print-Server nutzt aktuell den share-basierten `printers.json`-Pfad.
Eine spaetere API-basierte Druckerzuordnung fuer andere Terminal-Rollen bleibt davon unberuehrt.

---

### 3 — Update (User-Code)

Ziel: Neue Version automatisch auf dem Pi — kein manueller Eingriff.

```
git push → GitHub Actions → image.tar + manifest.json → Proxmox-Share
                                                              ▲
                                    Pi (Systemd-Timer, stündlich)
                                      → manifest.json lesen
                                      → Version neu? → tar laden → docker load → docker compose up -d
```

Der Pi prüft regelmäßig das `manifest.json`. Ist die Version neu, lädt er das Tar, verifiziert die Prüfsumme und startet die Container rolling neu. Kein Gerät muss angefasst werden.

---

### 4 — Security Updates (OS)

Ziel: OS-Sicherheitspatches einspielen, ohne Tastatur oder Monitor.

```
unattended-upgrades (Cron, automatisch)
  → apt upgrade (nur Security-Pakete, keine Major-Upgrades)
  → Reboot bei Kernel-Update (konfigurierbares Zeitfenster, z. B. 03:00 Uhr)
```

Docker-Stack läuft nach Reboot automatisch wieder hoch (Restart-Policy `always`).

---

### 5 — Wartung (größere Eingriffe)

Ziel: OS-Pakete, Konfigurationsänderungen oder Migrationen einspielen.

```
Ansible (Proxmox-LXC) ──SSH──► Pi → Playbook ausführen
```

- Paketinstallation, Konfigurationsdateien schreiben, Dienste neustarten — alles per Ansible-Playbook von Proxmox aus.
- Größere OS-Upgrades: neues SD-Image in CI bauen, Pi reflashen; Konfigurationspartition bleibt erhalten.
- App-seitige Migrationen (Datenbankschema etc.) laufen als Init-Container beim `docker compose up`.

---

## Geräteaustausch (Pi / SD-Karte)

> Ziel: Kaputten Pi oder kaputte SD in < 10 Minuten ersetzen.

- CI baut ein flashbares `.img.zst` (Raspberry Pi OS Lite + Docker + First-Boot-Kiosk).
- Neue SD flashen → Pi einstecken → First-Boot-Kiosk läuft durch → fertig (s. Szenario 2).
- Gerätespezifische Config kommt beim First-Boot vom Share.

**Spare-Karten vorhalten:** 2–3 vorgeflashte SD-Karten im Schrank. Austauschzeit: < 5 Minuten.

Für mehr Zuverlässigkeit: **USB-SSD** statt SD-Karte (Pi 4/5 unterstützt USB-Boot nativ, kein Write-Wear-Problem).

**Netzwerkboot (PXE) scheidet aus** — WiFi-Terminals haben beim Boot kein Netz.

---

## Proxmox + GPIO

**KVM-VMs haben keinen GPIO-Zugriff.** Pi bleibt der Laufzeit-Host, Proxmox ist reine Infrastruktur.

```
Pi (Docker-Host)                        Proxmox
┌───────────────────────────┐          ┌──────────────────────────────┐
│ docker-compose.yml        │          │ HTTP-Server auf Share        │
│   ├── backend (FastAPI)   │◄─ LAN ──►│   manifest.json              │
│   ├── ui (nginx)          │          │   image.tar (pro Version)    │
│   └── device-agent        │          ├──────────────────────────────┤
│                           │          │ Ansible Controller           │
│ /dev/spidev0.0  (RFID)    │          │ Monitoring (optional)        │
│ /dev/gpiochip0  (Relais)  │          └──────────────────────────────┘
│ /dev/i2c-1      (Sensoren)│
│ /dev/input/eventX (Touch) │
└───────────────────────────┘
```

### Display: DSI mit Touch

DSI wird auf OS-Ebene per Device-Tree-Overlay initialisiert — kein Docker-Device-Mapping für das Display. Der Kiosk-Browser läuft auf dem Host-OS und rendert auf den DSI-Framebuffer. Touch-Input kommt per I²C vom Panel-Controller und wird als `/dev/input/eventX` exponiert.

### Docker-Device-Mapping

```yaml
# docker-compose.yml (Auszug — nur device-agent hat GPIO-Zugriff)
services:
  device-agent:
    image: smart-terminal-device-agent:latest
    devices:
      - /dev/spidev0.0:/dev/spidev0.0        # RFID-Reader
      - /dev/gpiochip0:/dev/gpiochip0        # Relais, LEDs, Taster
      - /dev/i2c-1:/dev/i2c-1                # Sensoren + DSI Touch-Controller
      - /dev/input/event0:/dev/input/event0  # Touch-Events
    group_add:
      - "spi"
      - "gpio"
      - "i2c"
      - "input"
```

---

## Repo-Struktur (Smart Terminal)

```
software/SmartTerminal_3D_Print/         (im Haupt-Repo easyVerwaltungHardware)
│
├── docker-compose.yml                   ← Produktion
├── docker-compose.override.yml          ← Dev: Volume-Mounts, uvicorn --reload
│
├── services/
│   ├── backend/                         ← Hauptprogramm (Python / FastAPI)
│   │   ├── Dockerfile
│   │   └── src/
│   │       ├── main.py                  ← FastAPI-App, Router-Einbindung
│   │       ├── rfid/                    ← hört device-agent (WebSocket)
│   │       ├── jobs/                    ← Job-Queue, Staging, Timer
│   │       ├── payment/                 ← easyVerwaltung-API
│   │       ├── printer/                 ← PrusaLink-Emulation + Forwarding
│   │       └── api/                     ← REST-Endpunkte für die UI
│   ├── ui/                              ← statisches HTML/JS/CSS (nginx)
│   │   ├── Dockerfile
│   │   └── src/
│   └── device-agent/                    ← Hardware-HAL (Python)
│       ├── Dockerfile
│       └── src/
│
├── config/
│   └── terminal.example.env             ← Vorlage (gitignoriert: terminal.env)
│
└── scripts/
  ├── first-boot.sh                    ← merged /etc/smart-terminal/base.env (+ Legacy-Fallback /boot/terminal.env), startet Stack
    └── update-check.sh                  ← Systemd-Timer, stündlich
```

**CI baut drei Images, packt sie in ein Tar:**

```bash
docker save smart-terminal-backend:latest \
            smart-terminal-ui:latest \
            smart-terminal-device-agent:latest > image.tar
```

---

## Offene Fragen

1. **Proxmox als User-Code-Host:** Für spätere Terminal-Varianten *ohne* GPIO (z. B. reine Dashboard-Terminals) — soll dort User-Code in Proxmox-VMs laufen?

---

## Verknüpfte Seiten

* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal - 3D-Print-Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)
* [Infrastruktur: Proxmox-Share](Infrastruktur-‐-Proxmox-Share)
* [Deployment & Betrieb: Machine Node](Deployment-‐-Machine-Node)
* [Software-Entwicklung](Software-Entwicklung)
* [Architektur-Überblick](Architektur-Ueberblick)
