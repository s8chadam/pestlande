---
name: concept-art
description: Erzeugt Pestlande-Artwork im festen Artstyle über Codex. Nutzen bei "mach mir ein Bild", "kreiere Concept Art", "Artwork zu ...", "visualisiere ...".
---

# Concept Art

Der Artstyle steht in [master-prompt.md](master-prompt.md). Das Skript hängt ihn an jede Beschreibung an; ihn nicht selbst wiederholen oder umformulieren.

## Ablauf

1. Aus dem Wunsch eine kurze Beschreibung machen: nur was dargestellt wird. Nennt der Mensch eine Figur oder einen Ort aus dem Wiki, die Seite im Space `PM` lesen und nur belegte Details übernehmen. Ist `notes` nicht verbunden, ohne Wiki-Details weitermachen.
2. Referenzbilder, die der Mensch mitgibt, als lokale Dateien übergeben. Bilder von Wiki-Seiten lädt `docmost_download_image` herunter.
   Die Stilvorlage muss einmalig nach `~/.cache/pestlande-concept-art/style-seed.jpg`: `docmost_download_image` mit `/api/files/01a1412a-e02a-701c-b255-7a80f6d9f004/Dl990SfA7yEe.jpg` aufrufen und den zurückgegebenen `curl`-Befehl mit diesem Ziel ausführen. Das Skript hängt sie selbst an.
3. Erzeugen (dauert einige Minuten, Timeout mindestens 15 Minuten oder im Hintergrund):

   ```bash
   python3 .claude/skills/concept-art/scripts/generate.py "<Beschreibung>" --reference <datei>
   ```

   `--reference` weglassen oder wiederholen. Unter Windows `python` statt `python3`. Die Ausgabe ist der Pfad des Bildes.
4. Das Bild dem Menschen zeigen und fragen: ändern, ins Wiki oder nur behalten.
   - Ändern: neu erzeugen, das letzte Bild als `--reference`, die Änderung in der Beschreibung.
   - Wiki: `docmost_upload_image` mit der Zielseite aufrufen und den zurückgegebenen `curl`-Befehl mit dem Bildpfad ausführen. Ohne Angabe landet das Bild unten. Sonst `position` `start`, `before` oder `after` setzen, bei den letzten beiden mit `anchor` (Text einer Überschrift oder eines Absatzes, vorher die Seite lesen).
   - Behalten: nichts weiter tun.

Schlägt das Skript fehl, die Meldung weitergeben. Kein anderes Bildwerkzeug als Ersatz nehmen.

## Voraussetzungen

Codex CLI, angemeldet (`codex login`) mit einem Abo, das Bildgenerierung enthält, und Python 3.
