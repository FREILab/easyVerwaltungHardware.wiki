# Smart Terminal: 3D-Print-Server — User Stories

Soll-Verhalten am Terminal. Technik siehe [3D-Print-Server](smart-terminal-3D-Print-Server).

## Grundregeln

- Kein Druckstart ohne aktive RFID-Session.
- Jeder Screen hat einen sichtbaren Abbruch, Inaktivität führt zurück zur Warteschlange.
- Jobs bleiben 5 min in der Queue. Verfällt ein Job mitten im Ablauf, kommt ein Hinweis und die Warteschlange.

## Abläufe

| ID | Situation | Verhalten |
|---|---|---|
| US-01a | Druck mit genug Guthaben | Job erscheint binnen 3 s mit Uhrzeit, Dauer, Kosten, Filament, Drucker. Drucken → Karte → Zahlung bestätigen → Abbuchung und Start. Bestätigung zeigt den Betrag, nach 3 s zurück. Drucker belegt: Meldung, keine Abbuchung. |
| US-01b | Guthaben zu gering | Meldung mit konkretem Fehlbetrag bzw. Restguthaben. Ist Minus erlaubt, kann trotzdem gedruckt werden, sonst Hinweis „Minus nicht möglich“. |
| US-01c | Nachdruck nach Fehldruck | „Bereits bezahlt“ mit PIN, keine Abbuchung, intern als Nachdruck markiert. Falsche PIN: Meldung, gleicher Screen. |
| US-01d | Vereinsdruck | Bereich wählen (aus easyVerwaltung-Metadaten), dann PIN. Keine Abbuchung vom Nutzer, Buchung auf den Bereich. Bereich steht auf der Bestätigung. |
| US-02a | Guthaben ansehen | Button „Konto & Guthaben“ immer sichtbar, Karte öffnet die Ansicht direkt. |
| US-02b | Guthaben aufladen | Nur aus aktiver Session, danach zurück zur Kontoansicht. Per Feature-Flag vorbereitet. |
| US-03 | Nutzer freischalten | Ohne Freigabe Hinweis nach Kartenscan, Freigabe per BV-Karte. Per Feature-Flag vorbereitet. |
| US-06 | Druckerstatus | Top-Bar zeigt je Drucker bereit, druckt oder offline. |

## Entscheidungen

- Druckerzuordnung kommt aus dem Slicer (Port 8101–8104), das Terminal wählt nicht um.
- Am RFID-Screen sind alle aktiven Jobs wählbar.
- Drucker offline zwischen Auswahl und Start: behandelt wie „Drucker belegt“.
- Vor dem Druck prüft das Terminal die Einweisung (siehe [3D-Print-Server](smart-terminal-3D-Print-Server#ablauf)).

## Geplant

US-04 Aufladen direkt aus dem Druckablauf, US-05 laufenden Druck abbrechen.
