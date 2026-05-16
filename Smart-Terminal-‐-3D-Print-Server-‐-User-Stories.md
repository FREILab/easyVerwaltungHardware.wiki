# Smart Terminal: 3D-Print Server — User Stories

Dieses Dokument beschreibt die Kernabläufe aus Nutzersicht. UI-Wireframes und Implementierungsdetails folgen separat.

---

## Gesamtübersicht

```mermaid
stateDiagram-v2
    direction TB

    [*] --> Warteschlange

    state "📋 Warteschlange" as Warteschlange
    state "📡 Karte vorhalten" as RFID_Warten
    state "💳 Zahlung bestätigen" as Zahlung
    state "🏛️ Bereich wählen" as Bereich_Wahl
    state "🏛️ Vereinsdruck bestätigen" as PIN
    state "✍️ Bereits bezahlt bestätigen" as Bereits_Bezahlt
    state "✅ Druck gestartet" as Erfolg
    state "📤 Druck an Drucker senden..." as Senden
    state "🔴 Drucker belegt" as Drucker_Belegt
    state "⚠️ Guthaben zu gering" as Fehler
    state "💰 Guthaben aufladen" as Aufladen
    state "⏳ Guthaben aufladen..." as Aufladen_Vorgang
    state "👤 Konto & Guthaben" as Konto
    state "📡 Karte vorhalten (Konto)" as RFID_Konto
    state "🚫 Keine Freigabe" as Keine_Freigabe
    state "🔑 BV / Einweisungs-Karte vorhalten" as BV_Karte
    state "✅ Nutzer freigeschaltet" as Freigeschaltet

    Warteschlange --> RFID_Warten : [„job.gco" · Drucken]
    Warteschlange --> RFID_Konto  : [Konto & Guthaben]

    RFID_Konto --> Konto          : Karte erkannt
    RFID_Konto --> Keine_Freigabe : keine Freigabe
    RFID_Konto --> Warteschlange  : [Zurück] · Timeout

    Keine_Freigabe --> BV_Karte      : [Freigabe beantragen]
    Keine_Freigabe --> Warteschlange : [Zurück]
    BV_Karte --> Freigeschaltet : Karte berechtigt
    BV_Karte --> BV_Karte       : Karte nicht berechtigt
    BV_Karte --> Keine_Freigabe : [Zurück]
    Freigeschaltet --> Konto    : automatisch nach 5 s

    RFID_Warten --> Warteschlange : [Zurück] · Timeout 60 s
    RFID_Warten --> Zahlung       : Karte erkannt

    Zahlung --> Senden          : [Druck starten] — Guthaben ausreichend
    Zahlung --> Bereich_Wahl    : [Vereinsdruck]
    Zahlung --> Bereits_Bezahlt : [Bereits bezahlt]
    Zahlung --> Fehler          : Guthaben zu gering
    Zahlung --> Warteschlange   : [Zurück]

    Bereits_Bezahlt --> Senden          : PIN korrekt + [Bestätigen]
    Bereits_Bezahlt --> Bereits_Bezahlt : PIN falsch
    Bereits_Bezahlt --> Zahlung         : [Zurück]

    Bereich_Wahl --> PIN     : Bereich gewählt
    Bereich_Wahl --> Zahlung : [Zurück]

    PIN --> Senden       : PIN korrekt + [Bestätigen]
    PIN --> PIN          : PIN falsch
    PIN --> Bereich_Wahl : [Zurück]

    Senden --> Erfolg         : Drucker angenommen
    Senden --> Drucker_Belegt : Drucker belegt
    Senden --> Zahlung        : [Abbrechen]

    Drucker_Belegt --> Zahlung       : [Zurück]
    Drucker_Belegt --> Warteschlange : [Abbrechen]

    Fehler --> Aufladen      : [Guthaben aufladen]
    Fehler --> Warteschlange : [Zurück] · Timeout 30 s

    Konto --> Aufladen      : [Guthaben aufladen]
    Konto --> Warteschlange : [Schließen] · Timeout

    Aufladen --> Aufladen_Vorgang : [Aufladen bestätigen]
    Aufladen --> Fehler  : [Zurück] (Druckflow)
    Aufladen --> Konto   : [Abbrechen] (Kontoansicht)

    Aufladen_Vorgang --> Zahlung  : Aufladung gebucht (Druckflow)
    Aufladen_Vorgang --> Konto    : Aufladung gebucht (Kontoansicht)
    Aufladen_Vorgang --> Aufladen_Vorgang : [Neu versuchen]
    Aufladen_Vorgang --> Aufladen         : [Zurück]

    Erfolg --> Warteschlange : automatisch nach 3 s · Job gelöscht

    note right of Warteschlange
        Jobs verfallen nach 5 min
        und verschwinden automatisch
    end note
```

### Externe Ereignisse

- **PC sendet Job per PrusaSlicer → Upload & Print:** Terminal piepst, neuer Job erscheint oben in der Warteschlange.
- **Job-TTL läuft ab (5 min):** Job verschwindet automatisch aus der Warteschlange. Befindet sich der Nutzer gerade im Druckflow für diesen Job, wird er mit einer Fehlermeldung zurück zur Warteschlange geleitet.

---

## US-01a: Persönlicher Druck — Guthaben vorhanden

> **Als Werkstattnutzer** möchte ich einen Job aus der Queue auswählen, mich per RFID ausweisen und den Druck direkt von meinem Guthaben bezahlen und starten.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "💳 Zahlung bestätigen" as Z
    state "📤 Druck an Drucker senden..." as S
    state "🔴 Drucker belegt" as DB
    state "✅ Druck gestartet" as E

    W --> R : [„job.gco" · Drucken]
    R --> W : [Zurück] · Timeout 60 s
    R --> Z : Karte erkannt

    Z --> S : [Druck starten]
    Z --> W : [Zurück]

    S --> E  : Drucker angenommen
    S --> DB : Drucker belegt
    S --> Z  : [Abbrechen]

    DB --> Z : [Zurück]
    DB --> W : [Abbrechen]

    E --> W : automatisch nach 3 s
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Warteschlange** | Top-Bar: Drucker-Status für alle 4 Drucker (bereit / druckt / offline). Alle Jobs; neuester oben. Pro Job: Uhrzeit des Uploads, Druckzeit, Kosten, Filament (g), Drucker (1–4) | — |
| **Karte vorhalten** | Ausgewählter Job; Aufforderung RFID zu scannen | [Zurück] → Warteschlange |
| **Zahlung bestätigen** | Name des Nutzers, Guthaben, Druckkosten, Guthaben nach Druck; Buttons: [Druck starten] · [Vereinsdruck] · [Zurück] | [Zurück] → Warteschlange |
| **Druck an Drucker senden...** | Ladeindikator; Job wird an Drucker übermittelt | [Abbrechen] → Zahlung bestätigen |
| **Drucker belegt** | Hinweis: Drucker nimmt keinen Auftrag an; Buttons: [Zurück] · [Abbrechen] | [Abbrechen] → Warteschlange |
| **Druck gestartet** | Bestätigung + gebuchter Betrag; automatischer Rücksprung nach 3 s | — |

### Akzeptanzkriterien

- [ ] Neuer Job erscheint innerhalb von 3 s nach Upload in der Warteschlange
- [ ] Job enthält: Uhrzeit, Druckdauer, Kosten, Filamentmenge, Drucker-Nummer
- [ ] Job verschwindet nach 5 min automatisch aus der Warteschlange
- [ ] Verfällt ein Job während des Druckflows (RFID- oder Zahlungs-Screen), wird der Nutzer mit Hinweis zurück zur Warteschlange geleitet
- [ ] RFID-Screen öffnet sich direkt nach [„job.gco" · Drucken], ohne weiteren Tap
- [ ] Karte-Scan löst Übergang zu Zahlung in < 1 s aus
- [ ] Guthaben wird erst abgebucht, sobald der Drucker den Job angenommen hat
- [ ] Bei belegtem Drucker: Fehlermeldung, kein Abbuchung, Rückkehr zu Zahlung bestätigen
- [ ] Nach erfolgreichem Druck: Kontoabbuchung wird auf dem Bestätigungs-Screen angezeigt
- [ ] Automatische Rückkehr in die Warteschlange nach 3 s, Job wird aus der Queue gelöscht
- [ ] Kein Druckstart möglich ohne aktive RFID-Session

---

## US-01b: Persönlicher Druck — Guthaben zu gering

> **Als Werkstattnutzer** möchte ich, wenn mein Guthaben für einen Job nicht reicht, direkt am Terminal aufladen und danach den Druck ohne erneute Navigation starten können.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "💳 Zahlung bestätigen" as Z
    state "⚠️ Guthaben zu gering" as F
    state "💰 Guthaben aufladen" as A
    state "⏳ Guthaben aufladen..." as AL
    state "📤 Druck an Drucker senden..." as S
    state "🔴 Drucker belegt" as DB
    state "✅ Druck gestartet" as E

    W --> R : [„job.gco" · Drucken]
    R --> W : [Zurück] · Timeout 60 s
    R --> Z : Karte erkannt

    Z --> F : Guthaben zu gering
    Z --> W : [Zurück]

    F --> A : [Guthaben aufladen]
    F --> W : [Zurück] · Timeout 30 s

    A --> AL : [Aufladen bestätigen]
    A --> F  : [Zurück]

    AL --> Z : Aufladung gebucht
    AL --> AL : [Neu versuchen]
    AL --> A  : [Zurück]

    Z --> S : [Druck starten] — Guthaben ausreichend

    S --> E  : Drucker angenommen
    S --> DB : Drucker belegt
    S --> Z  : [Abbrechen]

    DB --> Z : [Zurück]
    DB --> W : [Abbrechen]

    E --> W : automatisch nach 3 s
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Guthaben zu gering** | Fehlbetrag (z. B. „Es fehlen 0,37 €"); Buttons: [Guthaben aufladen] · [Zurück] | [Zurück] → Warteschlange |
| **Guthaben aufladen** | Aktuelles Guthaben, Eingabe des Betrags; Button [Aufladen bestätigen] | [Zurück] → Guthaben zu gering |
| **Guthaben aufladen...** | Fortschrittsanzeige; bei Fehler: Fehlermeldung mit Ursache; Buttons: [Neu versuchen] · [Zurück] | [Zurück] → Guthaben aufladen |
| **Druck an Drucker senden...** | Ladeindikator; Job wird an Drucker übermittelt | [Abbrechen] → Zahlung bestätigen |
| **Drucker belegt** | Hinweis: Drucker nimmt keinen Auftrag an; Buttons: [Zurück] · [Abbrechen] | [Abbrechen] → Warteschlange |
| **Druck gestartet** | Bestätigung + gebuchter Betrag; automatischer Rücksprung nach 3 s | — |

### Akzeptanzkriterien

- [ ] Fehlmeldung zeigt den konkreten Fehlbetrag, nicht nur „Fehler"
- [ ] [Guthaben aufladen] führt direkt zum Auflade-Screen, ohne erneuten RFID-Scan
- [ ] Nach Aufladung: automatischer Rücksprung zu Zahlung bestätigen mit aktualisiertem Guthaben
- [ ] Jeder Screen hat eine sichtbare Abbruchmöglichkeit

---

## US-01c: Erneuter Druck nach Fehldruck — Bereits bezahlt

> **Als Werkstattnutzer** möchte ich einen Job erneut drucken können, wenn der erste Druck fehlgeschlagen ist, ohne nochmals zu bezahlen — indem ich per PIN und Bestätigung erkläre, dass ich bereits gezahlt habe.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "💳 Zahlung bestätigen" as Z
    state "✍️ Bereits bezahlt bestätigen" as BB
    state "📤 Druck an Drucker senden..." as S
    state "🔴 Drucker belegt" as DB
    state "✅ Druck gestartet" as E

    W --> R : [„job.gco" · Drucken]
    R --> W : [Zurück] · Timeout 60 s
    R --> Z : Karte erkannt

    Z --> BB : [Bereits bezahlt]
    Z --> W  : [Zurück]

    BB --> S  : PIN korrekt + [Bestätigen]
    BB --> BB : PIN falsch
    BB --> Z  : [Zurück]

    S --> E  : Drucker angenommen
    S --> DB : Drucker belegt
    S --> Z  : [Abbrechen]

    DB --> Z : [Zurück]
    DB --> W : [Abbrechen]

    E --> W : automatisch nach 3 s
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Zahlung bestätigen** | Name des Nutzers, Guthaben, Druckkosten, Guthaben nach Druck; Buttons: [Druck starten] · [Bereits bezahlt] · [Vereinsdruck] · [Zurück] | [Zurück] → Warteschlange |
| **Bereits bezahlt bestätigen** | Text: *„Ich bestätige, dass ich den Druckjob bereits bezahlt habe"*; Numpad zur PIN-Eingabe; Button [Bestätigen] | [Zurück] → Zahlung bestätigen |
| **Druck an Drucker senden...** | Ladeindikator; Job wird an Drucker übermittelt | [Abbrechen] → Zahlung bestätigen |
| **Drucker belegt** | Hinweis: Drucker nimmt keinen Auftrag an; Buttons: [Zurück] · [Abbrechen] | [Abbrechen] → Warteschlange |
| **Druck gestartet** | Bestätigung (ohne Abbuchung — bereits bezahlt); automatischer Rücksprung nach 3 s | — |

### Akzeptanzkriterien

- [ ] [Bereits bezahlt] ist auf dem Zahlungs-Screen für alle Nutzer sichtbar
- [ ] Bestätigungstext ist vollständig und lesbar auf dem PIN-Screen
- [ ] PIN-Eingabe: Falsche PIN → Fehlermeldung, Nutzer bleibt auf dem Screen
- [ ] Korrekte PIN → Druck startet ohne Guthabenabzug
- [ ] Der Druck wird intern als „Bereits bezahlt / Nachdruck" markiert

---

## US-01d: Vereinsdruck

> **Als Werkstattnutzer** möchte ich einen Job auf Kosten des Vereins drucken können, indem ich den Bereich angebe, dem der Druck angerechnet wird — damit der Verein die Kosten transparent intern verbuchen kann.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "💳 Zahlung bestätigen" as Z
    state "🏛️ Bereich wählen" as B
    state "🏛️ Vereinsdruck bestätigen" as P
    state "📤 Druck an Drucker senden..." as S
    state "🔴 Drucker belegt" as DB
    state "✅ Druck gestartet" as E

    W --> R : [„job.gco" · Drucken]
    R --> W : [Zurück] · Timeout 60 s
    R --> Z : Karte erkannt

    Z --> B : [Vereinsdruck]
    Z --> W : [Zurück]

    B --> P : Bereich gewählt
    B --> Z : [Zurück]

    P --> S : PIN korrekt + [Bestätigen]
    P --> P : PIN falsch
    P --> B : [Zurück]

    S --> E  : Drucker angenommen
    S --> DB : Drucker belegt
    S --> Z  : [Abbrechen]

    DB --> Z : [Zurück]
    DB --> W : [Abbrechen]

    E --> W : automatisch nach 3 s
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Zahlung bestätigen** | Name des Nutzers, Guthaben, Druckkosten, Guthaben nach Druck; Buttons: [Druck starten] · [Vereinsdruck] · [Bereits bezahlt] · [Zurück] | [Zurück] → Warteschlange |
| **Bereich wählen** | Liste der Vereins-Bereiche (z. B. Vorstand, Werkstatt, Projekt X); Auswahl löst Weitersprung direkt aus | [Zurück] → Zahlung bestätigen |
| **Vereinsdruck bestätigen** | Gewählter Bereich, Numpad zur PIN-Eingabe; Button [Bestätigen] | [Zurück] → Bereich wählen |
| **Druck an Drucker senden...** | Ladeindikator; Job wird an Drucker übermittelt | [Abbrechen] → Zahlung bestätigen |
| **Drucker belegt** | Hinweis: Drucker nimmt keinen Auftrag an; Buttons: [Zurück] · [Abbrechen] | [Abbrechen] → Warteschlange |
| **Druck gestartet** | Bestätigung mit gewähltem Bereich (Abbuchung auf Vereinsbereich); automatischer Rücksprung nach 3 s | — |

### Akzeptanzkriterien

- [ ] [Vereinsdruck] ist für alle Nutzer sichtbar und wählbar
- [ ] Nach [Vereinsdruck] muss ein Bereich ausgewählt werden — ohne Auswahl kein Weiter
- [ ] Nach Bereichsauswahl wird eine PIN abgefragt
- [ ] Falsche PIN → Fehlermeldung, erneute Eingabe möglich (kein Rückwurf zur Warteschlange)
- [ ] Vereinsdruck bucht keinen Betrag vom persönlichen Nutzerguthaben ab
- [ ] Druck wird intern dem gewählten Bereich angerechnet
- [ ] Gewählter Bereich erscheint auf der Bestätigungsanzeige

---

## US-02a: Guthaben abfragen

> **Als Werkstattnutzer** möchte ich jederzeit mein aktuelles Guthaben am Terminal einsehen können, ohne einen Druck starten zu müssen.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "👤 Konto & Guthaben" as K

    W --> R : [Konto & Guthaben]
    R --> K : Karte erkannt
    R --> W : [Zurück] · Timeout

    K --> W : [Schließen] · Timeout
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Karte vorhalten** | Aufforderung RFID zu scannen | [Zurück] → Warteschlange |
| **Konto & Guthaben** | Name des Nutzers, aktuelles Guthaben, letzte Transaktionen; Button [Guthaben aufladen → US-02b] | [Schließen] → Warteschlange |

### Akzeptanzkriterien

- [ ] [Konto & Guthaben]-Button ist in der Warteschlange jederzeit sichtbar
- [ ] Karte-Scan öffnet Kontoansicht direkt, ohne weiteren Tap
- [ ] Guthaben und Transaktionen werden in Echtzeit aus easyVerwaltung geladen
- [ ] Inaktivität (Timeout) führt automatisch zurück zur Warteschlange

---

## US-02b: Guthaben aufladen

> **Als Werkstattnutzer** möchte ich mein Guthaben direkt am Terminal aufladen können, damit ich anschließend drucken kann.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "👤 Konto & Guthaben" as K
    state "💰 Guthaben aufladen" as A
    state "⏳ Guthaben aufladen..." as AL

    W --> R : [Konto & Guthaben]
    R --> K : Karte erkannt
    R --> W : [Zurück] · Timeout

    K --> A : [Guthaben aufladen]
    K --> W : [Schließen] · Timeout

    A --> AL : [Aufladen bestätigen]
    A --> K  : [Abbrechen]

    AL --> K : Aufladung gebucht
    AL --> AL : [Neu versuchen]
    AL --> A  : [Zurück]
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Karte vorhalten** | Aufforderung RFID zu scannen | [Zurück] → Warteschlange |
| **Konto & Guthaben** | Name des Nutzers, aktuelles Guthaben, letzte Transaktionen; Button [Guthaben aufladen] | [Schließen] → Warteschlange |
| **Guthaben aufladen** | Aktuelles Guthaben, Eingabe des Betrags; Button [Aufladen bestätigen] | [Abbrechen] → Konto & Guthaben |
| **Guthaben aufladen...** | Fortschrittsanzeige; bei Fehler: Fehlermeldung mit Ursache; Buttons: [Neu versuchen] · [Zurück] | [Zurück] → Guthaben aufladen |

### Akzeptanzkriterien

- [ ] Aufladung ist nur aus einer aktiven RFID-Session heraus möglich
- [ ] Guthaben wird nach Aufladung sofort aktualisiert angezeigt
- [ ] Nach Aufladung: Rücksprung zu Konto & Guthaben (nicht zur Warteschlange)

---

## US-03: Nutzer freischalten

> **Als neuer Werkstattnutzer** möchte ich mich am Terminal freischalten lassen, damit ich Druckaufträge bezahlen und ausführen kann.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Warteschlange

    state "📋 Warteschlange" as W
    state "📡 Karte vorhalten" as R
    state "🚫 Keine Freigabe" as NF
    state "🔑 BV / Einweisungs-Karte vorhalten" as BV
    state "✅ Nutzer freigeschaltet" as FS
    state "👤 Konto & Guthaben" as K

    W --> R  : [Konto & Guthaben]
    R --> NF : Karte erkannt — keine Freigabe
    R --> W  : [Zurück] · Timeout

    NF --> BV : [Freigabe beantragen]
    NF --> W  : [Zurück]

    BV --> FS  : Karte berechtigt
    BV --> BV  : Karte nicht berechtigt
    BV --> NF  : [Zurück]

    FS --> K : automatisch nach 5 s
```

### Screens

| Screen | Angezeigte Informationen | Abbruch |
|--------|--------------------------|---------|
| **Karte vorhalten** | Nutzer hält eigene RFID-Karte vor | [Zurück] → Warteschlange |
| **Keine Freigabe** | Hinweis: noch keine Freigabe erteilt; Button [Freigabe beantragen] | [Zurück] → Warteschlange |
| **BV / Einweisungs-Karte vorhalten** | Berechtigte Person hält Karte vor; Hinweis welche Karten berechtigt sind | [Zurück] → Keine Freigabe |
| **Nutzer freigeschaltet** | Bestätigung; automatischer Rücksprung zu Konto & Guthaben mit Kontostand | — |

### Akzeptanzkriterien

- [ ] Nutzer ohne Freigabe sehen nach Kartenscan sofort den Hinweis „Keine Freigabe"
- [ ] [Freigabe beantragen] öffnet den BV-Karten-Screen ohne erneuten Nutzer-Scan
- [ ] Nicht berechtigte BV-Karte → Fehlermeldung, erneuter Scan möglich (kein Rückwurf)
- [ ] Berechtigte Karte → Nutzer wird freigeschaltet, landet auf Konto & Guthaben mit Kontostand
- [ ] Freischaltung ist in easyVerwaltung protokolliert

---

## US-06: Drucker-Status auf einen Blick

> **Als Werkstattnutzer** möchte ich jederzeit sehen, welche Drucker gerade verfügbar, belegt oder offline sind, ohne einen Druckvorgang starten zu müssen.

Kein separater Flow — der Drucker-Status ist dauerhaft in der Top-Bar der Warteschlange sichtbar.

### Screen

| Element | Inhalt |
|---------|--------|
| **Top-Bar (Warteschlange)** | Status aller 4 Drucker: **bereit** · **druckt** · **offline** |

### Akzeptanzkriterien

- [ ] Top-Bar ist auf dem Warteschlange-Screen immer sichtbar, unabhängig vom Scroll-Zustand der Job-Liste
- [ ] Status wird regelmäßig vom Backend abgefragt und aktualisiert
- [ ] Drei Zustände: *bereit* (Drucker wartet auf Job), *druckt* (Auftrag läuft), *offline* (nicht erreichbar)

---

## Entscheidungen

| Frage | Entscheidung |
|-------|-------------|
| Kann der Nutzer beim RFID-Screen einen anderen Job auswählen? | Ja — beim RFID-Screen werden alle aktiven Queue-Jobs zur Auswahl angezeigt; der Nutzer kann jeden davon starten. |
| Was passiert, wenn der Ziel-Drucker zwischen Auswahl und Bestätigung offline geht? | Abgefangen durch den bestehenden „Drucker belegt"-Mechanismus beim Sendevorgang. |
| Manuelle Druckerauswahl durch den Nutzer oder automatische Verteilung? | Druckerzuweisung erfolgt beim Upload im Slicer (PrusaSlicer); der Print Server greift hier nicht ein. |
| Woher kommt die Liste der Vereins-Bereiche? | Initial hardgecoded; easyVerwaltung-Anbindung wird nicht für den ersten Start benötigt. |

---

## Weitere Stories (geplant)

| ID | Titel | Status |
|----|-------|--------|
| US-04 | Guthaben aufladen (aus Druckflow) | 📋 Geplant |
| US-05 | Laufenden Druck abbrechen | 📋 Geplant |

---

## Weiterführende Links

* [3D-Print Server: Dokumentation & Entwicklung](Smart-Terminal-‐-3D-Print-Server-‐-Dokumentation-und-Entwicklung)
* [Smart Terminal: Dokumentation & Entwicklung](Smart-Terminal-‐-Dokumentation-und-Entwicklung)
* [Roadmap & Projektstatus](Roadmap)
