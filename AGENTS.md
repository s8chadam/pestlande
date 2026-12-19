# Zugriff auf Docmost

Das Campaign-Wiki läuft auf Docmost unter `https://notes.chadam.saarland`. Agents greifen nicht direkt darauf zu, sondern über den MCP-Server `notes`.

## Fokus: nur der Space Pestlande

Dieses Repository dreht sich ausschließlich um den Docmost-Space „Pestilentia Mycotia“ (Slug `PM`, kurz Pestlande). Alle Lese- und Schreibzugriffe, Suchen und Übersichten beziehen sich nur auf diesen Space. Die anderen Spaces (`dnd`, `DDN`, `general`) werden nicht betrachtet, auch wenn der MCP-Server `notes` sie technisch erreichen kann. Tools immer mit dem Space-Slug `PM` aufrufen, wo sie einen Space annehmen.

## Adressen

| Dienst | Adresse | Anmeldung |
| --- | --- | --- |
| Docmost (Weboberfläche) | `https://notes.chadam.saarland` | eigene Docmost-Konten, kein Pangolin-SSO |
| MCP-Server | `https://mcp-notes.chadam.saarland/mcp` | Docmost-Konto über OAuth 2.1, kein Pangolin-SSO |

Beide Adressen sind aus dem Internet erreichbar. Ohne gültige Anmeldung liefern sie keine Inhalte.

## Anmeldung

- Der MCP-Server ist ein eigener OAuth-2.1-Server. Seine Anmeldeseite fragt E-Mail und Passwort des Docmost-Kontos ab und prüft sie bei Docmost.
- Verbinden darf jeder mit einem Docmost-Konto. Es gibt keine eigenen MCP-Passwörter und keine Pangolin-Rolle.
- Alle Aufrufe laufen mit den Rechten dieses Users. Über den MCP ist nie mehr sichtbar oder änderbar als in Docmost selbst, private Spaces nur für Mitglieder.
- Wird das Konto in Docmost deaktiviert oder gelöscht, endet der Zugriff sofort.
- Konten mit Zwei-Faktor-Anmeldung werden nicht unterstützt.
- Nach fünf falschen Anmeldungen für eine E-Mail ist die Anmeldung 15 Minuten gesperrt.
- Eine Anmeldung gilt höchstens 7 Tage, danach ist ein neuer Login nötig.
- Die Weboberfläche ist ebenfalls nur durch Docmost-Konten geschützt.
- Es gibt keine Passwörter, Tokens oder API-Schlüssel in diesem Repository und es dürfen keine hineingelegt werden.

## Verbinden

Claude Code:

```bash
claude mcp add --transport http notes https://mcp-notes.chadam.saarland/mcp
```

Danach in einer interaktiven Sitzung `/mcp` öffnen, `notes` wählen und im Browser mit dem Docmost-Konto anmelden. Andere MCP-Clients tragen dieselbe Adresse als Streamable-HTTP-Server ein und folgen dem OAuth-Ablauf.

Ist der Login nicht möglich, beschafft sich der Agent keinen anderen Zugang, sondern meldet, dass `notes` nicht autorisiert ist.

## Tools

| Tool | Zweck |
| --- | --- |
| `docmost_list_spaces` | Spaces auflisten |
| `docmost_get_page` | Seite lesen |
| `docmost_list_children` | Unterseiten einer Seite auflisten |
| `docmost_search` | Suche |
| `docmost_recent_pages` | Zuletzt geänderte Seiten |
| `docmost_resolve_trilium_id` | Alte Trilium-Notiz-ID in eine Docmost-Seite auflösen |
| `docmost_create_page` | Seite anlegen |
| `docmost_update_page` | Seite ändern |
| `docmost_move_page` | Seite verschieben |
| `docmost_trash_page` | Seite in den Papierkorb legen |
| `docmost_restore_page` | Seite aus dem Papierkorb holen |

## Regeln

- Eine Seite erst lesen, dann ändern.
- Entwürfe zuerst im Chat zeigen und nur auf Aufforderung ins Wiki schreiben.
- Eine Seite nie leeren oder in den Papierkorb legen, wenn sie die Quelle einer Vorbereitung ist. Vorbereitung gehört in Unterseiten.
- Privates Material nie in einen öffentlichen Space kopieren.
- Links zwischen Seiten haben die Form `[Titel](/s/<space-slug>/p/<slugId>)`.
- Einen vorhandenen Titel aktualisieren statt eine Dublette anzulegen.

# Fertigkeitenbaum

Der gemeinsame Skillgraph liegt nicht im Wiki, sondern in der App `pestlande-skills` (Browser: `https://pestlande-skills.chadam.saarland`, MCP `pestlande-skills`). Bedienung steht im Skill `skilltree`. Der Quellcode liegt im Repository `chadam.saarland/pestlande-skills`.

# Concept Art

Bilder und Concept Art entstehen über den Skill in `.claude/skills/concept-art/SKILL.md`. Er gibt den festen Artstyle vor. Agents ohne Skill-Unterstützung lesen die Datei und folgen ihr.
