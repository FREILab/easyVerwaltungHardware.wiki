# UX-Konzept für das Smart Terminal

## Grundprinzipien

- **Minimale Interaktionen:** Jeder Ablauf ist so kurz wie möglich gehalten. Nutzer erreichen ihr Ziel mit wenigen, klaren Schritten.
- **Selbsterklärende Bedienung:** Alle Texte sind eindeutig, Buttons klar beschriftet. Icons und Farben unterstützen die Orientierung.
- **Jederzeit Abbruch möglich:** Jeder Screen bietet eine sichtbare [Zurück]- oder [Abbrechen]-Option, um unbeabsichtigte Aktionen zu vermeiden.
- **Transparenz:** Kosten, Guthaben und relevante Statusinformationen werden immer klar und aktuell angezeigt.
- **Fehlertoleranz:** Bei Fehleingaben (z. B. falsche PIN) bleibt der Nutzer im aktuellen Kontext und erhält eine verständliche Rückmeldung.

## UI-Elemente

- **Footer:** Am unteren Rand jedes Screens werden dauerhaft Uhrzeit und Druckerstatus (bereit, druckt, offline) angezeigt. So sind wichtige Informationen immer präsent.
- **Top-Bar:** Zeigt ggf. den aktuellen Nutzer, Job-Infos oder Warnungen an.
- **Fortschrittsanzeigen:** Bei allen langwierigen Aktionen (z. B. Aufladen, Druckstart, Kommunikation mit Backend) wird eine Fortschrittsanzeige (z. B. Spinner, Ladebalken oder animiertes Icon) eingeblendet, damit der Nutzer immer sieht, dass etwas passiert. Bei Datei-Uploads wird eine Prozentanzeige (z. B. „47 % hochgeladen“) verwendet, um den Fortschritt besonders transparent darzustellen.
- **Timeout-Indikator:** Auf allen Seiten mit Timeout (z. B. RFID-Scan, Zahlungsbestätigung, Warteschlange) wird ein dezenter, aber konsistenter Timeout-Indikator angezeigt. Standard ist ei[text](about:blank#blocked)n weißer, hohler Kreis, der sich im Verlauf der Zeit blau füllt (Kreis-Progressbar). So ist die verbleibende Zeit bis zum automatischen Abbruch jederzeit visuell erkennbar – auch beim Ablauf von ungenutzten Jobs.

## Interaktionsfeedback

- **Akustisch:**  
	- Piepton bei erfolgreichem RFID-Scan und bei Button-Press (nicht bei PIN-Eingabe).
	- Kein Ton bei PIN-Eingabe, um Diskretion zu wahren.
- **Visuell (RGB-LED/Neopixel):**
	- LED blinkt kurz auf, wenn ein neuer Job eintrifft.
	- LED rotiert um den RFID-Reader, wenn eine Karte erwartet wird.
	- Bei erfolgreichem RFID-Lesen leuchtet die LED kurz grün auf (positives Feedback).
	- Farbgebung unterstützt Status (z. B. grün = bereit, rot = Fehler, gelb = warten).

## Eingaben

- **PIN-Eingabe:**  
	- Ziffern werden als Sternchen (•) angezeigt.
	- Fehlerhafte Eingaben führen zu einer klaren Fehlermeldung, ohne den Screen zu verlassen.

## Barrierefreiheit & Robustheit

- **Große Buttons und klare Kontraste** für Touch-Bedienung.
- **Keine versteckten Aktionen:** Alle Funktionen sind sichtbar und erreichbar.
- **Timeouts** führen immer zurück zur Startansicht (Warteschlange).

---

Dieses Konzept sorgt für eine einfache, sichere und transparente Bedienung – ideal für Nutzer ohne Vorkenntnisse.
