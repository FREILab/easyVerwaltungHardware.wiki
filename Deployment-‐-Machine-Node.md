# Deployment & Betrieb: Machine Node

Machine Nodes sind eigenständige Embedded-Geräte (RP2040, ESP32) ohne Betriebssystem. Das komplette Verhalten steckt in der Firmware-Binary — kein Docker, kein Linux, keine Registry.

**Flottengröße: ~30 Nodes.** Manuelles Flashen ist bei dieser Anzahl ausgeschlossen. OTA ist keine optionale Funktion, sondern Betriebsvoraussetzung.

---

## Deployment-Modell

```
Mac (VS Code + PlatformIO) → git push → GitHub Actions → .bin-Artefakte → Manifest-Server → Nodes (OTA selbst-initiiert)
```

1. Entwickler editiert Firmware in VS Code (PlatformIO-Projekt unter `firmware/projects/`).
2. Push auf `main` triggert GitHub Actions: baut `.bin`-Dateien für alle Environments und Zielplattformen.
3. CI legt die Binaries + ein `manifest.json` auf den Manifest-Server (Netzwerk-Share oder HTTP-Server auf Proxmox).
4. Jeder Node prüft beim Boot und in regelmäßigen Intervallen den Manifest-Server auf neue Versionen.
5. Update verfügbar → Node lädt Binary, verifiziert Prüfsumme, flasht sich selbst, startet neu.

Kein manueller Eingriff an den Nodes nötig.

---

## OTA-Manifest-Server

Der Manifest-Server ist das Herzstück des Fleet-Managements. Er ist ein einfacher HTTP-Fileserver — keine Datenbank, kein spezielles Tool.

### Struktur

```
/ota/
  manifest.json          ← Versions-Index für alle Kanäle und Plattformen
  stable/
    rp2040/v1.4.bin
    rp2040/v1.4.sha256
    esp32/v1.4.bin
    esp32/v1.4.sha256
  beta/
    rp2040/v1.5-rc1.bin
    ...
```

### `manifest.json` (Beispiel)

```json
{
  "stable": {
    "rp2040": { "version": "1.4", "url": "/ota/stable/rp2040/v1.4.bin", "sha256": "abc123..." },
    "esp32":  { "version": "1.4", "url": "/ota/stable/esp32/v1.4.bin",  "sha256": "def456..." }
  },
  "beta": {
    "rp2040": { "version": "1.5-rc1", "url": "/ota/beta/rp2040/v1.5-rc1.bin", "sha256": "..." }
  }
}
```

### Kanal-System

| Kanal | Empfänger | Zweck |
|-------|-----------|-------|
| `stable` | Alle Produktivnodes | Getestete Releases |
| `beta` | Ausgewählte Testnodes | Vorabversionen validieren |
| `canary` | 1–2 Nodes | Riskante Änderungen zuerst testen |

Jeder Node kennt seinen Kanal als Build-Flag (`-DOTA_CHANNEL=\"stable\"`). Ein Rollout zu `stable` betrifft damit alle 30 Nodes — ein Rollout zu `canary` nur die explizit konfigurierten.

### Infrastruktur

Der Manifest-Server läuft auf Proxmox — entweder als:
- **Netzwerk-Share** (NFS/SMB): CI legt Dateien direkt ab, Nodes mounten oder fetchen per HTTP
- **Einfacher HTTP-Server** (nginx im LXC, ~10 Minuten Setup): Nodes fetchen `manifest.json` per HTTP

Der HTTP-Ansatz ist vorzuziehen — Nodes können per Standard-HTTP-Client das Manifest abfragen, ohne Share-Mounting-Logik in der Firmware.

---

## Rollout-Strategie bei 30 Nodes

30 Nodes gleichzeitig zu updaten birgt das Risiko, dass ein Bug die gesamte Flotte lahmlegt.

**Empfohlene Reihenfolge:**

1. Binary auf `canary` schieben → 1–2 Testnodes updaten, 24h beobachten.
2. Auf `beta` schieben → 5–10 Nodes, 48h beobachten.
3. Auf `stable` schieben → restliche Flotte updated sich automatisch in den nächsten Reboot-Zyklen.

Nodes updaten nicht sofort, sondern beim nächsten geplanten Check (z. B. beim Boot oder stündlich). Das verteilt den Download-Traffic natürlich.

---

## Rollback

Jeder Node kennt seine aktuell laufende Version. Bei einem fehlgeschlagenen Flash oder einem Boot-Loop nach Update:

- **Soft-Rollback:** Manifest-Server zeigt wieder die alte Version als `stable` → Nodes updaten sich zurück beim nächsten Check.
- **Hard-Rollback (Einzelgerät):** USB-Flash vor Ort — dauert < 5 Minuten pro Gerät.

Ein A/B-Partition-Schema (wie bei Android) ist auf RP2040 nicht ohne Weiteres umsetzbar. Der `OtaUpdateManager` im MachineNode-Projekt muss deshalb den Flash-Vorgang absichern (Prüfsumme vor dem Neustart verifiziern).

---

## Gerätekonfiguration

Jeder Node hat ein eigenes PlatformIO-Environment in `platformio.ini`. Maschinenname, Machine-ID, OTA-Hostname, Auth-Typ und OTA-Kanal sind versioniert im Repo — kein Spezialwissen auf dem Gerät selbst.

```ini
[pair_lathe_01]
extends = auth_permanent
build_flags =
    ${auth_permanent.build_flags}
    -DMACHINE_NAME=\"lathe\"
    -DMACHINE_ID=\"lathe-01\"
    -DOTA_HOSTNAME=\"lathe-01\"
    -DOTA_CHANNEL=\"stable\"
```

Secrets (WLAN-Passwort, Service-Token, Server-Hostname) kommen aus `platformio.secrets.ini` — gitignoriert, pro Entwicklermaschine manuell anlegen.

---

## Geräteaustausch

> Ziel: Neuer Node in < 10 Minuten wieder produktiv.

1. Neue Hardware (Pico W / ESP32) per USB anschließen.
2. Passendes Environment wählen (`pair_lathe_01`, etc.): `pio run -e pair_lathe_01 --target upload`
3. Ab da ist der Node im Netz und updated sich selbst weiter per OTA.

**Spare-Hardware vorhalten:** 3–5 vorbereitete Boards (Pico W / ESP32) im Schrank — nur flashen, Stecker umstecken, fertig.

---

## Versionstracking / Flottenüberblick

Jeder Node meldet seine aktuelle Firmware-Version bei jedem API-Heartbeat an die easyVerwaltung. Damit ist der Update-Status der gesamten Flotte jederzeit in der Verwaltungsoberfläche sichtbar — ohne separates Fleet-Management-Tool.

---

## Serveradresse: Hostname statt IP

```cpp
// platformio.secrets.ini
-DSERVER_HOST=\"dashboard.intern\"
-DOTA_SERVER=\"ota.intern\"
```

Server-Wechsel erfordert keinen Reflash der 30 Nodes — nur DNS anpassen.

---

## Verknüpfte Seiten

* [Infrastruktur: Proxmox-Share](Infrastruktur-‐-Proxmox-Share)
* [Machine Node: Dokumentation & Entwicklung](Machine-Node-‐-Dokumentation-und-Entwicklung)
* [Software-Entwicklung](Software-Entwicklung)
* [Deployment & Betrieb: Smart Terminal](Deployment-‐-Smart-Terminal)
* [Architektur-Überblick](Architektur-Ueberblick)
