# Roadmap & Projektstatus

Übersicht über den aktuellen Reifegrad des Gesamtsystems und der einzelnen Hardware-Module.

---

## Gesamtsystem

easyVerwaltung läuft als internes Testsystem. Nächster Meilenstein ist die Open Beta: stabile API, Health-Check, mindestens ein Gerät produktiv.

| Phase | Status | Inhalt |
|---|---|---|
| 0 Legacy | ✅ Abgeschlossen | Alte RFID-Box, Arduino IDE, proprietäre API |
| 1 Foundation | Aktiv | PlatformIO, OTA, Hostnamen, neue API |
| 2 Modularisierung | Geplant | Neue RFID-Box (ESP32-S3), gemeinsame easyAPI-Lib, OTA-Fleet-Management |
| 3 Skalierung | Geplant | Flotte, Smart Terminals produktiv, CI/CD |

## Module

| Modul | Stand | Nächster Schritt |
|---|---|---|
| RFID-Box Legacy (`RFID_BOX_legacy`) | ✅ Alle Boxen im Betrieb, OTA + Telnet | – |
| RFID-Box Legacy mit neuer API (`RFID_BOX_easyVerwaltung`) | Login getestet, Server noch nicht produktiv | Health-Check ([#60](https://github.com/FREILab/easyVerwaltung/issues/60)) |
| RFID-Box neu (`MachineNode_*`, `hardware/projects/RFID_BOX`) | Firmware-Prototyp stabil, Platine in Entwicklung | API-Client, Platine fertigstellen |
| Tür (`DOOR_legacy_ESPArdu`) | ✅ Stabil, [v1.0.0](https://github.com/FREILab/easyVerwaltungHardware/releases/tag/door-legacy-espardu%2Fv1.0.0), beide Türen | `DOOR_easyVerwaltung` (neue API) |
| Lasersaur-HMI (`LASERSAUR_HMI_ESPArdu`) | Implementiert, nicht getestet | Test, dann `LASERSAUR_HMI_easyVerwaltung` (Giga R1) |
| Smart Terminal 3D-Print | Demo-Betrieb auf `main`, easyVerwaltung-Anbindung auf Draft-PR #14 | device-agent (PN532, LED, Buzzer), Rollout mit easyVerwaltung |
| OTA-Fleet-Management | Geplant | Erst wenn easyVerwaltung auf einem Gerät produktiv läuft |
