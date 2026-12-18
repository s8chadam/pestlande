# Zugriff auf Docmost

Das Campaign-Wiki läuft auf Docmost unter `https://notes.chadam.saarland`. Agents greifen nicht direkt darauf zu, sondern über den MCP-Server `notes`.

## Adressen

| Dienst | Adresse | Anmeldung |
| --- | --- | --- |
| Docmost (Weboberfläche) | `https://notes.chadam.saarland` | eigene Docmost-Konten, kein Pangolin-SSO |
| MCP-Server | `https://mcp-notes.chadam.saarland/mcp` | Pangolin-Login über OAuth 2.1 |

Beide Adressen sind aus dem Internet erreichbar. Ohne gültige Anmeldung liefern sie keine Inhalte.

## Anmeldung

- Die Weboberfläche ist nur durch Docmost-Konten geschützt, weil Docmost die Pangolin-Identität nicht übernehmen kann.
- Der MCP-Server ist ein eigener OAuth-2.1-Server. Die Anmeldung läuft über den Pangolin-Login.
- Verbinden darf nur, wer in Pangolin die Rolle `notes-mcp` hat.
- Eine Anmeldung gilt höchstens 7 Tage, danach ist ein neuer Login nötig.
- Der MCP handelt als Docmost-Owner und sieht deshalb auch private Spaces.
- Es gibt keine Passwörter, Tokens oder API-Schlüssel in diesem Repository und es dürfen keine hineingelegt werden.

## Verbinden

Claude Code:

```bash
claude mcp add --transport http notes https://mcp-notes.chadam.saarland/mcp
```

Danach in einer interaktiven Sitzung `/mcp` öffnen, `notes` wählen und den Pangolin-Login im Browser abschließen. Andere MCP-Clients tragen dieselbe Adresse als Streamable-HTTP-Server ein und folgen dem OAuth-Ablauf.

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
