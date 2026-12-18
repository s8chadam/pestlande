---
name: wiki-update
description: Gibt eine Changelog-Übersicht, was sich in den Pestlande-Notizen (Docmost, MCP `notes`) in den letzten x Tagen getan hat. Nutzen bei "gib mir ein Update der letzten x Tage", "was hat sich im Wiki getan", "was ist neu in den Notizen", "Changelog der Notizen".
---

# Wiki-Update der letzten x Tage

Liefert eine Übersicht der neuen und geänderten Seiten im Docmost-Wiki. Nur lesen, nie schreiben.

## Eingabe

- `x` = Anzahl Tage aus der Anfrage. Ohne Angabe 7.
- Zeitfenster: von `jetzt − x Tage` bis jetzt. Das aktuelle Datum aus dem Systemkontext oder `date -u` nehmen, nie raten.

## Ablauf

1. `docmost_list_spaces` aufrufen. Alle Spaces einbeziehen, auf die der Account Zugriff hat.
2. Pro Space `docmost_recent_pages` mit dem Space-Slug aufrufen. Alle Aufrufe parallel.
3. Pro Space Seiten mit `updatedAt` innerhalb des Fensters behalten, den Rest verwerfen.
4. Jeder Aufruf liefert höchstens 20 Seiten, absteigend nach `updatedAt`. Liegt auch die letzte der 20 noch im Fenster, ist die Liste abgeschnitten. Dann fehlende Seiten mit `docmost_search` (Stichworte aus bekannten Bereichen wie Session, Mission, Stat Block) nachsuchen und dem Nutzer sagen, dass die Liste unvollständig sein kann.
5. Pro Seite entscheiden, ob sie neu oder geändert ist:
   - Die Seiten-ID ist eine UUIDv7. Die ersten 12 Hex-Zeichen (ohne Bindestrich) sind der Erstellzeitpunkt in Millisekunden seit Epoch. Liegt er im Fenster, ist die Seite neu, sonst geändert.
   - Berechnung: `date -u -r $(( 0x<12 Hex-Zeichen> / 1000 )) +%F`
   - Bei Seiten, die aus Trilium importiert wurden, kann der ID-Zeitpunkt der Importzeitpunkt sein. Das ist für die Einordnung akzeptabel.
6. Für Seiten, bei denen der Titel allein nicht erklärt, was sich getan hat, die Seite mit `docmost_get_page` lesen und in einem Satz sagen, worum es geht. Inhalt von Änderungen kann nicht verglichen werden, denn Docmost liefert hier keine Versionshistorie. Nie behaupten, was genau geändert wurde, wenn es nur der Titel und das Datum hergeben.
7. Eltern-Titel aus `docmost_get_page` zur Einordnung nutzen, wenn ein Titel allein mehrdeutig ist (zum Beispiel "Inventory", "Rulings").

## Ausgabe

Deutsch, knapp. Aufbau:

```
## Wiki-Update: <von> bis <bis> (<x> Tage)

<ein Satz: Anzahl neuer und geänderter Seiten, Anzahl Spaces>

### <Space-Name>
**Neu**
- [Titel](/s/<space-slug>/p/<slugId>) — <Datum>, <ein Satz worum es geht>
**Geändert**
- [Titel](/s/<space-slug>/p/<slugId>) — <Datum>, <Elternseite oder Einordnung>
```

- Spaces ohne Treffer weglassen. Gibt es insgesamt keine, das in einem Satz sagen.
- Neueste Seiten zuerst.
- Seiten derselben Elternseite, die am selben Tag entstanden sind, zu einer Zeile zusammenfassen (zum Beispiel "Session-Notizen 02, 06, 09").
- Links im Format `[Titel](/s/<space-slug>/p/<slugId>)`.

## Regeln

- Nur lesen. Keine Seite anlegen, ändern, verschieben oder löschen.
- Der Space `DDN` ist privates GM-Material. Die Übersicht bleibt im Chat und wird nicht in einen öffentlichen Space geschrieben.
- Ist `notes` nicht autorisiert, das melden und keinen anderen Zugang beschaffen.
