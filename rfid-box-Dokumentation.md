# RFID-Box
<a href="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a">
  <img src="https://github.com/user-attachments/assets/2bc81965-a61b-480e-861d-2d4ca1b6df5a" alt="node" width="600" />
</a>

Sitzt zwischen Netzstecker und Maschine und schaltet nach RFID-Login frei. Ca. 30 Geräte im Verein.

> [!CAUTION]
> Netzspannung. Aufbau, Messung und Inbetriebnahme nur durch qualifizierte Personen.

## Generationen der RFID-Box

| | Legacy | Neu |
|---|---|---|
| Controller | ESP32 Dev1 (Clone) | ESP32-S3-WROOM-1-N16R8 (Espressif) |
| Leser | MFRC522 | PN532 (SPI) |
| Firmware | `RFID_BOX_legacy` (Legacy-API), `RFID_BOX_easyVerwaltung` | `MachineNode_legacy`, `MachineNode_easyVerwaltung` |
| Platine | `hardware/projects/RFID_BOX_Legacy` | `hardware/projects/RFID_BOX` (RFID-Board, IO-Boards 230 V / 24 V) |
| Status | ✅ Im Betrieb, alle Boxen per OTA aktualisierbar | In Entwicklung |

„Machine Node“ war der Arbeitsname der neuen Generation, daher die Ordnernamen `MachineNode_*`.

## Betriebsmodi

| Modus | Verhalten |
|---|---|
| `auth_permanent` | Karte muss anliegen. Karte weg → Maschine aus. Heartbeat zum Server. |
| `auth_onetime` | Einmal einlesen, Maschine läuft bis Stop-Taster. |

Abläufe im Detail: [User Stories](rfid-box-User-Stories).

## Entscheidungen

- **ESP32-S3 statt Pico W (RP2040):** RP2040 hat kein fertiges OTA, Pico SDK passt nicht zum PlatformIO/ArduinoOTA-Stack. Geklonte ESP32 fallen in der Maschinenumgebung aus, daher Original-Module.
- **Hostname statt IP:** Server als `server_ip = dashboard.intern` in den Secrets. Serverwechsel braucht nur DNS, keinen Reflash.
- **Konfiguration pro Gerät:** je ein PlatformIO-Environment mit Maschinenname, ID, OTA-Hostname und Modus. Nichts Gerätespezifisches auf dem Gerät selbst.
- **Strommessung:** onboard für 230-V-Kleinlasten, externer Wandler für 400-V-Maschinen.

## OTA und Rollout

| Phase | Mechanismus | Status |
|---|---|---|
| 1 | ArduinoOTA per `pio run -e <gerät>_ota -t upload` | ✅ Aktiv |
| 2 | Manifest-Server, Geräte holen Updates selbst (Kanäle canary, beta, stable) | Geplant, Plan in `OTA_FLEET_PLAN.md` |

Rollback: altes Environment erneut flashen, notfalls USB vor Ort (unter 5 min). Ersatz: 3–5 vorbereitete Boards vorhalten.
