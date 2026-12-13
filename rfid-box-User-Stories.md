# RFID-Box — User Stories

Soll-Verhalten aus Nutzersicht. Modi siehe [RFID-Box](rfid-box-Dokumentation#betriebsmodi).

## Grundregel

Relais schließt nur bei gültiger, berechtigter Karte. In jedem anderen Fall bleibt es offen oder öffnet: Boot, Fehler, Ablehnung, Karte weg.

## Abläufe

| ID | Situation | Verhalten |
|---|---|---|
| US-00 | Boot | OLED zeigt jeden Schritt (HW, WLAN, API). Fehler bleiben stehen. Relais offen. Bereit in unter 10 s. |
| US-01a | Karte, `onetime`, berechtigt | Prüfen in unter 1 s, Relais zu, OLED zeigt Nutzernamen. |
| US-01b | Stop-Taster, `onetime` | Relais sofort offen, rote LED 2 s, zurück zu Bereit. |
| US-01c / 02c | Karte nicht berechtigt | Relais bleibt offen, rote LED 2 s, zurück zu Bereit. Unbekannt und nicht eingewiesen sehen gleich aus. |
| US-02a | Karte, `permanent`, berechtigt | Wie US-01a, Karte muss liegen bleiben. |
| US-02b | Karte gezogen, `permanent` | Nach max. 5 s Relais offen, rote LED 2 s, Bereit. |
| US-02d | Heartbeat schlägt fehl | Keine Änderung, Maschine läuft weiter. Ende nur durch Karte ziehen oder Stop. |
| US-02e | WLAN weg | Keine Änderung, Kartencheck läuft lokal weiter, WLAN-Reconnect im Hintergrund. |

## Signale (vorläufig)

| Zustand | LED | Buzzer |
|---|---|---|
| Bereit | Blau blinkt | – |
| Prüfen | Gelb | – |
| Freigegeben | Grün | kurz |
| Abgelehnt | Rot blinkt | 2× kurz |
| Server nicht erreichbar | Rot dauerhaft | – |

## Offen

- Endgültige LED-/Buzzer-Belegung.
- Toleranzfenster bei kurzem API-Ausfall im Modus `permanent`.
- Wartungs-Override.
- Unterschiedliche Meldung für „nicht eingewiesen“ und „Karte unbekannt“.
