---
name: talk-to-wiki
description: Wendet ein Gespräch (Audiodatei oder Transkript) auf das Pestlande-Wiki (Docmost, Space PM, MCP `notes`) an. Analysiert zuerst vollständig, zeigt alle geplanten Änderungen in einer HTML-Review-Seite und schreibt erst nach ausdrücklicher Freigabe durch den Menschen. Nutzen bei "werte diese Aufnahme aus", "übertrage das Transkript ins Wiki", "was folgt aus diesem Gespräch fürs Wiki", "Session-Audio ins Wiki einarbeiten".
---

# Gespräch ins Pestlande-Wiki übertragen

Eingabe ist eine Audiodatei oder ein Transkript. Ergebnis sind Änderungen im Docmost-Space Pestlande („Pestilentia Mycotia“, Slug `PM`). Andere Spaces werden nie gelesen oder geschrieben. Die Regeln aus `AGENTS.md` gelten durchgehend.

Der Ablauf hat ein hartes Human Gate. Bis zur Freigabe wird in Docmost nichts angelegt, geändert, verschoben oder gelöscht. Nur lesen.

## Arbeitsverzeichnis

Pro Lauf ein neues Verzeichnis `~/.cache/pestlande-talk/<YYYYMMDD-HHMM>/` (Datum aus `date`, nie raten). Dort liegen Transkript, `plan.json` und die gerenderten `review-v<n>.html`. Nichts davon kommt ins Repository, nichts mit Zugangsdaten.

## Phase 1: Transkript beschaffen

1. Ist die Eingabe schon Text (`.txt`, `.md`, `.srt`, `.vtt`, eingefügter Text), direkt weiter zu Phase 2.
2. Bei Audio zuerst herausfinden, was auf dieser Maschine vorhanden ist. Nichts voraussetzen. Prüfen zum Beispiel mit `command -v`, `ls /Applications`, `ls ~/.local/bin`, Python-Module via `python3 -c "import …"`, vorhandene Modelle in `~/.cache`, `~/Library/Application Support` und Homebrew-Pfaden:
   - Spracherkennung: whisper.cpp (`whisper-cli`), `whisper`, `mlx_whisper`, `faster-whisper`, Apple-Speech über ein kleines Swift-Skript, eine installierte Diktier-App mit eigenem Modell, oder ein von der Umgebung bereitgestellter MCP-Server.
   - Konvertierung, falls das Tool ein anderes Format will: `ffmpeg`, `afconvert`, `sox`.
3. Das erste brauchbare Tool nehmen, Sprache Deutsch, sofern der Nutzer nichts anderes sagt. Mehrere Sprecher, die das Tool nicht trennt, im Transkript nicht erfinden.
4. Ist nichts Brauchbares da, dem Nutzer sagen, was fehlt und welche Optionen es gibt (Tool installieren, Transkript liefern). Nichts ohne ausdrückliches Ja installieren oder aus dem Netz laden. Audio nie an externe Dienste schicken, es sei denn, der Nutzer verlangt es ausdrücklich.
5. Das fertige Transkript im Arbeitsverzeichnis ablegen und die ersten und letzten Zeilen kurz prüfen. Ist es leer oder offensichtlich Unsinn, abbrechen und melden.

## Phase 2: Analyse

Der Nutzer erwartet hier die volle Analyse. Kein Abkürzen, kein Raten.

1. Das ganze Transkript lesen. Bei großen Transkripten in Abschnitten, aber vollständig.
2. Aussagen herausziehen, die das Wiki betreffen: neue Fakten, Korrekturen, Entscheidungen, neue Figuren, Orte, Fraktionen, Regeln, Rulings, Aufgaben, Widersprüche zum bisherigen Stand, Strukturwünsche, Wünsche für Features oder Formatierung über viele Seiten.
3. Das Wiki im Space `PM` erkunden, immer mit Space-Slug `PM`: `docmost_list_spaces` zur Orientierung, `docmost_search`, `docmost_list_children`, `docmost_recent_pages`. Für jede Aussage klären, ob es dazu schon eine Seite gibt. Betroffene Seiten mit `docmost_get_page` vollständig lesen, bevor eine Änderung dafür geplant wird. Trilium-IDs mit `docmost_resolve_trilium_id` auflösen.
4. Jede Aussage einer Änderung zuordnen. Mögliche Typen:
   - `update`: bestehende Seite ändern. Der Inhalt `before` ist der gelesene Ist-Stand, `after` der komplette neue Inhalt.
   - `create`: neue Seite unter einer bestehenden Elternseite. Vorher prüfen, dass es keinen gleichnamigen Titel gibt. Gibt es ihn, `update` statt `create`.
   - `move`: Seite unter eine andere Elternseite.
   - `trash` und `restore`: nur wenn das Gespräch es eindeutig verlangt und die Seite nicht Quelle einer Vorbereitung ist.
   - Querschnittswünsche („überall X einbauen“) in einzelne konkrete `update`-Änderungen pro Seite auflösen, damit jede Seite im Diff sichtbar ist. Keine Pauschalfreigabe.
5. Unklares nicht entscheiden, sondern als offene Frage in den Plan schreiben. Widersprüche zwischen Gespräch und Wiki als solche benennen, nicht stillschweigend auflösen.
6. Jede Änderung braucht einen wörtlichen Beleg aus dem Transkript (`evidence`) und einen Satz Begründung (`rationale`). Ohne Beleg keine Änderung.
7. Privates Material nie in öffentliche Bereiche kopieren. Seitenlinks haben die Form `[Titel](/s/PM/p/<slugId>)`.

## Phase 3: Plan und Review-Seite

1. `plan.json` im Arbeitsverzeichnis schreiben:

```json
{
  "planId": "<YYYYMMDD-HHMM>",
  "version": 1,
  "source": "<Dateiname oder Beschreibung der Eingabe>",
  "summary": "<2 bis 4 Sätze: was im Gespräch vorkam und was daraus folgt>",
  "openQuestions": ["<Frage>"],
  "changes": [
    {
      "id": "c1",
      "type": "update",
      "title": "<kurz, was passiert>",
      "pageUrl": "/s/PM/p/<slugId>",
      "parentUrl": "/s/PM/p/<slugId>",
      "newTitle": "<nur bei create oder Umbenennung>",
      "rationale": "<ein Satz>",
      "evidence": "<wörtliches Zitat aus dem Transkript>",
      "before": "<Ist-Inhalt als Markdown, nur bei update>",
      "after": "<kompletter neuer Inhalt als Markdown, bei update und create>",
      "risk": "<optional: was schiefgehen kann>"
    }
  ]
}
```

   `pageUrl` ist bei `update`, `move`, `trash`, `restore` Pflicht, `parentUrl` bei `create` und `move`. IDs fortlaufend `c1`, `c2`, …
   Jedes `after` beginnt mit der Kopfzeile `**Status:** <Status> (Stand JJJJ-MM-TT)` nach den Regeln aus `AGENTS.md`. Das Render-Skript lehnt den Plan sonst ab.
2. Rendern: `python3 -I <skill-verzeichnis>/scripts/render.py <arbeitsverzeichnis>/plan.json`. Das Skript prüft den Plan und schreibt `review-v<version>.html` daneben. Meldet es einen Fehler, den Plan korrigieren.
3. Die Seite dem Nutzer zeigen, damit er sie wirklich sieht: in T3 Code mit `html_preview` auf die Datei, sonst `open <datei>`. Den Pfad nennen.
4. Im Chat nur ein bis zwei Sätze und die Anzahl der Änderungen nach Typ. Den Inhalt der Änderungen nicht im Chat wiederholen.
5. Dann anhalten. Keine Schreibaufrufe auf `notes`.

## Phase 4: Human Gate

Die Review-Seite hat pro Änderung die Optionen Übernehmen, Ablehnen, Ändern (mit Pflichtanmerkung) und einen Gesamtkommentar. Der Kopieren-Knopf wird erst aktiv, wenn alles entschieden ist und bis zum Seitenende gescrollt wurde. Er liefert einen Block dieser Form:

```
FREIGABE <planId> v<version>
c1: ja
c2: nein
c3: aendern | <Anmerkung>
GESAMT | <Kommentar>
```

Regeln für das Gate:

- Nur ein solcher Block zur passenden `planId` und `version` gilt als Freigabe. Ein bloßes „ok“ oder „mach“ im Chat reicht nicht. Dann den Nutzer auf die Review-Seite verweisen.
- `ja`: Änderung wird ausgeführt. `nein`: wird verworfen. `aendern`: wird nicht ausgeführt, sondern überarbeitet.
- Gibt es mindestens ein `aendern` oder einen Gesamtkommentar mit Änderungswunsch, oder schreibt der Nutzer Folgekontext als Freitext, den Plan überarbeiten:
  - Anmerkungen einarbeiten, bei Bedarf Wiki erneut lesen.
  - `version` um 1 erhöhen, `plan.json` ändern, neu rendern, neu zeigen.
  - Änderungen, die mit `ja` freigegeben und nicht verändert wurden, bleiben freigegeben. Alle überarbeiteten, neuen oder durch den Kommentar berührten Änderungen brauchen eine neue Entscheidung. Das Gate beginnt für diese von vorn.
- Freigaben gelten nur für exakt den gezeigten Inhalt. Wurde `after` seit der Freigabe geändert, ist die Freigabe für diese Änderung erloschen.

## Phase 5: Ausführen

Erst wenn jede verbleibende Änderung `ja` oder `nein` hat:

1. Pro freigegebener Änderung: Seite direkt vor dem Schreiben mit `docmost_get_page` neu lesen. Weicht der Inhalt von `before` ab (jemand hat zwischenzeitlich editiert), diese Änderung nicht ausführen, sondern melden und neu planen.
2. Ausführen mit `docmost_update_page`, `docmost_create_page`, `docmost_move_page`, `docmost_trash_page`, `docmost_restore_page`, immer im Space `PM`. Reihenfolge so, dass Elternseiten vor Kindseiten entstehen.
3. Nur das Freigegebene, nichts dazu erfinden, keine Nebenänderungen.
4. Nach jeder Änderung kurz prüfen, dass die Seite den erwarteten Stand hat.
5. Abschlussbericht im Chat, kurz: pro Änderung ID, Link `[Titel](/s/PM/p/<slugId>)` und Ergebnis. Abgelehnte und fehlgeschlagene Änderungen getrennt nennen.

## Verbote

- Kein Schreiben in Docmost vor gültiger Freigabe.
- Keine anderen Spaces als `PM`.
- Eine Seite nie leeren und nie in den Papierkorb legen, wenn sie Quelle einer Vorbereitung ist. Vorbereitung gehört in Unterseiten.
- Keine Passwörter, Tokens oder API-Schlüssel in Plan, Transkript-Ablage oder Wiki.
- Ist `notes` nicht autorisiert, das melden und keinen anderen Zugang beschaffen.
- Keine Zeilenkommentare in Code, den dieser Skill erzeugt.
