
# UI-Fenster und Screens – Smart Terminal 3D-Print Server

In diesem Dokument werden alle relevanten UI-Fenster/Screens des Smart Terminals beschrieben. Für jeden Screen werden Zweck, angezeigte Informationen, Interaktionen und besondere UI-Elemente (z. B. Footer, Timeout-Indikator, Fortschrittsanzeigen) dokumentiert.

## Übersicht der Screens

---

## Warteschlange


**Zweck:** Übersicht aller Druckjobs, Einstiegspunkt für alle Aktionen.

 


**Angezeigte Informationen:**
- Liste aller Druckjobs (neuester oben), inkl. Uhrzeit, Druckdauer, Kosten, Filamentmenge, Drucker-Nummer
- Prominente Druckerübersicht: Jeder Drucker als große Kachel mit Icon, farblicher Status (z. B. grün = bereit, blau = druckt, grau = offline) und Textstatus ("Bereit", "Druckt", "Offline")
- Top-Bar: Status aller Drucker (wie oben, ggf. als kompakte Übersicht)

 


**Interaktionen:**
- Job auswählen (Drucken)
- [Konto & Guthaben] öffnen

 


**Besondere UI-Elemente:**
---

## Karte vorhalten (RFID)

**Zweck:** Nutzer identifiziert sich für eine Aktion (z. B. Drucken, Konto).

**Angezeigte Informationen:**
- Ausgewählter Job (beim Drucken)
- Aufforderung, RFID-Karte zu scannen

**Interaktionen:**
- Karte scannen
- [Zurück] zur Warteschlange

**Besondere UI-Elemente:**
- Timeout-Indikator (Kreis, füllt sich blau)
- Positives LED-Feedback bei Erfolg

---

## Zahlung bestätigen

**Zweck:** Nutzer bestätigt und bezahlt den Druckjob.

**Angezeigte Informationen:**
- Name, aktuelles Guthaben, Druckkosten, Guthaben nach Druck
- Buttons: [Druck starten], [Vereinsdruck], [Bereits bezahlt], [Zurück]

**Interaktionen:**
- Button wählen
- [Zurück] zur Warteschlange

**Besondere UI-Elemente:**
- Timeout-Indikator

---

## Bereits bezahlt bestätigen (PIN)

**Zweck:** Nachdruck ohne erneute Zahlung, PIN-Eingabe erforderlich.

**Angezeigte Informationen:**
- Bestätigungstext, Numpad für PIN

**Interaktionen:**
- PIN eingeben, [Bestätigen], [Zurück]

**Besondere UI-Elemente:**
- PIN als Sternchen
- Fehlermeldung bei falscher PIN
- Timeout-Indikator

---

## Bereich wählen (Vereinsdruck)

**Zweck:** Auswahl des Vereinsbereichs für Vereinsdruck.

**Angezeigte Informationen:**
- Liste der Bereiche

**Interaktionen:**
- Bereich wählen, [Zurück]

**Besondere UI-Elemente:**
- Timeout-Indikator

---

## Vereinsdruck bestätigen (PIN)

**Zweck:** Vereinsdruck per PIN bestätigen.

**Angezeigte Informationen:**
- Gewählter Bereich, Numpad für PIN

**Interaktionen:**
- PIN eingeben, [Bestätigen], [Zurück]

**Besondere UI-Elemente:**
- PIN als Sternchen
- Fehlermeldung bei falscher PIN
- Timeout-Indikator

---

## Druck an Drucker senden...

**Zweck:** Job wird an Drucker übermittelt.

**Angezeigte Informationen:**
- Ladeindikator, ggf. Fortschrittsbalken/Prozentanzeige bei Upload

**Interaktionen:**
- [Abbrechen] → Zahlung bestätigen

**Besondere UI-Elemente:**
- Fortschrittsanzeige (Spinner, ggf. Prozent)

---

## Drucker belegt

**Zweck:** Drucker nimmt keinen Auftrag an.

**Angezeigte Informationen:**
- Fehlermeldung, Buttons: [Zurück], [Abbrechen]

**Interaktionen:**
- [Zurück], [Abbrechen]

**Besondere UI-Elemente:**
- Fehler-Icon/Farbe

---

## Druck gestartet

**Zweck:** Bestätigung, dass der Druck gestartet wurde.

**Angezeigte Informationen:**
- Bestätigungstext (z. B. "Druck gestartet")
- Gebuchter Betrag oder Bereich

**Interaktionen:**
- Keine aktive Interaktion, automatischer Rücksprung nach 3 s

**Besondere UI-Elemente:**
- Countdown/Timeout-Indikator

---

## Guthaben zu gering

**Zweck:** Nutzer wird informiert, dass das Guthaben nicht reicht.

**Angezeigte Informationen:**
- Fehlbetrag, Buttons: [Guthaben aufladen], [Zurück]

**Interaktionen:**
- [Guthaben aufladen], [Zurück]

**Besondere UI-Elemente:**
- Fehler-Icon/Farbe
- Timeout-Indikator

---

## Guthaben aufladen

**Zweck:** Nutzer kann Guthaben aufladen.

**Angezeigte Informationen:**
- Aktuelles Guthaben, Eingabefeld für Betrag, Button [Aufladen bestätigen]

**Interaktionen:**
- Betrag eingeben, [Aufladen bestätigen], [Zurück]/[Abbrechen]

**Besondere UI-Elemente:**
- Timeout-Indikator

---

## Guthaben aufladen... (Vorgang)

**Zweck:** Fortschritt und Status beim Aufladen anzeigen.

**Angezeigte Informationen:**
- Fortschrittsanzeige (z. B. Spinner oder Prozentbalken)
- Ggf. Fehlermeldung bei Problemen
- Buttons: [Neu versuchen], [Zurück]

**Interaktionen:**
- [Neu versuchen] bei Fehler
- [Zurück] zur vorherigen Ansicht

**Besondere UI-Elemente:**
- Fortschrittsanzeige (Spinner, ggf. Prozent)

---

## Konto & Guthaben

**Zweck:** Übersicht über Kontostand und Transaktionen.

**Angezeigte Informationen:**
- Name, aktuelles Guthaben, letzte Transaktionen, Button [Guthaben aufladen]

**Interaktionen:**
- [Guthaben aufladen], [Schließen]

**Besondere UI-Elemente:**
- Timeout-Indikator

---

## Keine Freigabe

**Zweck:** Nutzer hat keine Freigabe für Druckaufträge.

**Angezeigte Informationen:**
- Hinweistext, Button [Freigabe beantragen]

**Interaktionen:**
- [Freigabe beantragen], [Zurück]

**Besondere UI-Elemente:**
- Fehler-Icon/Farbe

---

## BV / Einweisungs-Karte vorhalten

**Zweck:** Berechtigte Person gibt Nutzer frei.

**Angezeigte Informationen:**
- Hinweistext, Aufforderung Karte zu scannen

**Interaktionen:**
- Karte scannen, [Zurück]

**Besondere UI-Elemente:**
- Timeout-Indikator

---

## Nutzer freigeschaltet

**Zweck:** Bestätigung der erfolgreichen Freischaltung.

**Angezeigte Informationen:**
- Bestätigungstext (z. B. "Nutzer freigeschaltet")

**Interaktionen:**
- Keine aktive Interaktion, automatischer Rücksprung nach 5 s

**Besondere UI-Elemente:**
- Countdown/Timeout-Indikator
