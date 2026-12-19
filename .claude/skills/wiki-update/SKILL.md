---
name: wiki-update
description: Gibt eine Changelog-Übersicht, was sich in den Pestlande-Notizen (Docmost, MCP `notes`) in den letzten x Tagen getan hat. Nutzen bei "gib mir ein Update der letzten x Tage", "was hat sich im Wiki getan", "was ist neu in den Notizen", "Changelog der Notizen".
---

# Wiki-Update der letzten x Tage

Liefert eine Übersicht der neuen und geänderten Seiten im Docmost-Space Pestlande („Pestilentia Mycotia“, Slug `PM`). Andere Spaces werden nie betrachtet. Nur lesen, nie schreiben.

## Eingabe

- `x` = Anzahl Tage aus der Anfrage. Ohne Angabe 7.
- Zeitfenster: von `jetzt − x Tage` bis jetzt. Das aktuelle Datum aus dem Systemkontext oder `date -u` nehmen, nie raten.

## Ablauf

1. `docmost_recent_pages` mit `space: "PM"` aufrufen. Nie ohne Space-Angabe, sonst kommen Seiten anderer Spaces.
2. Seiten mit `updatedAt` innerhalb des Fensters behalten, den Rest verwerfen. Seiten, deren URL nicht unter `/s/PM/` liegt, verwerfen.
3. Der Aufruf liefert höchstens 20 Seiten, absteigend nach `updatedAt`. Liegt auch die letzte der 20 noch im Fenster, ist die Liste abgeschnitten. Dann fehlende Seiten mit `docmost_search` nachsuchen, Treffer auf `/s/PM/` beschränken, und dem Nutzer sagen, dass die Liste unvollständig sein kann.
4. Pro Seite entscheiden, ob sie neu oder geändert ist:
   - Die Seiten-ID ist eine UUIDv7. Die ersten 12 Hex-Zeichen (ohne Bindestrich) sind der Erstellzeitpunkt in Millisekunden seit Epoch. Liegt er im Fenster, ist die Seite neu, sonst geändert.
   - Berechnung: `date -u -r $(( 0x<12 Hex-Zeichen> / 1000 )) +%F`
   - Bei Seiten, die aus Trilium importiert wurden, kann der ID-Zeitpunkt der Importzeitpunkt sein. Das ist für die Einordnung akzeptabel.
5. Für Seiten, bei denen der Titel allein nicht erklärt, was sich getan hat, die Seite mit `docmost_get_page` lesen und in einem Satz sagen, worum es geht. Inhalt von Änderungen kann nicht verglichen werden, denn Docmost liefert hier keine Versionshistorie. Nie behaupten, was genau geändert wurde, wenn es nur der Titel und das Datum hergeben.
6. Eltern-Titel aus `docmost_get_page` zur Einordnung nutzen, wenn ein Titel allein mehrdeutig ist (zum Beispiel "Rulings").
7. Jede Seite im Fenster mit `docmost_get_page` prüfen. Beginnt sie nicht mit einer gültigen Statuszeile nach `AGENTS.md`, unter **Ohne Status** auflisten.

## Ausgabe

Deutsch, knapp. Aufbau:

```
## Wiki-Update: <von> bis <bis> (<x> Tage)

<ein Satz: Anzahl neuer und geänderter Seiten>

**Neu**
- [Titel](/s/PM/p/<slugId>) — <Datum>, <ein Satz worum es geht>

**Geändert**
- [Titel](/s/PM/p/<slugId>) — <Datum>, <Elternseite oder Einordnung>

**Ohne Status** (nur wenn es solche Seiten gibt)
- [Titel](/s/PM/p/<slugId>)
```

- Gibt es keine Treffer, das in einem Satz sagen.
- Neueste Seiten zuerst.
- Seiten derselben Elternseite, die am selben Tag entstanden sind, zu einer Zeile zusammenfassen (zum Beispiel "Session-Notizen 02, 06, 09").
- Links im Format `[Titel](/s/PM/p/<slugId>)`.

## Regeln

- Nur lesen. Keine Seite anlegen, ändern, verschieben oder löschen.
- Nur der Space `PM` zählt. Seiten aus `dnd`, `DDN`, `general` oder anderen Spaces erscheinen nicht in der Übersicht, auch wenn sie in den Tool-Ergebnissen auftauchen.
- Die Übersicht bleibt im Chat und wird nicht ins Wiki geschrieben.
- Ist `notes` nicht autorisiert, das melden und keinen anderen Zugang beschaffen.
