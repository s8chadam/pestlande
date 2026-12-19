---
name: skilltree
description: Erweitert und pflegt den gemeinsamen Pestlande-Fertigkeitenbaum (Path-of-Exile-artiger Skillgraph, MCP `pestlande-skills`). Nutzen bei "neue Fertigkeit", "Skill einbauen", "Skillbaum erweitern", "Fertigkeitenbaum prüfen", "wer hat im Skillbaum was geändert", "Änderung am Skillbaum rückgängig machen".
---

# Pestlande-Fertigkeitenbaum

Der Baum ist ein Graph: Knoten sind Fertigkeiten, Kanten verbinden sie. Charaktere starten an einem Einstiegspunkt und lernen sich Punkt für Punkt durch den Baum, in jede Richtung, wie im Passivbaum von Path of Exile. Vier Leute bearbeiten ihn gleichzeitig. Jede Änderung ist eine Revision mit Autor und Begründung und lässt sich zurückdrehen.

Ansicht im Browser: `https://pestlande-skills.chadam.saarland` (nur lesen, Zeitleiste für die Historie). Geschrieben wird ausschließlich über den MCP `pestlande-skills`.

## Verbinden

```bash
claude mcp add --transport http pestlande-skills https://mcp-pestlande-skills.chadam.saarland/mcp
```

Danach in einer interaktiven Sitzung `/mcp` öffnen, `pestlande-skills` wählen und im Browser mit dem Pangolin-Login anmelden. Dafür braucht das Konto die Rolle `pestlande-skills-mcp`, fürs Ansehen im Browser die Rolle `pestlande-skills`. Fehlt die Rolle oder klappt der Login nicht, meldet der Agent das und sucht keinen anderen Zugang.

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| `start` | Einstiegspunkt, kostet nichts. Von hier beginnt jeder Weg. |
| `small` | Kleiner Punkt: eine kleine Verbesserung, meist +1 oder +2. |
| `notable` | Bedeutender Punkt: eigener Name, deutlich stärkere oder besondere Wirkung. |
| `keystone` | Schlüsselfertigkeit: verändert Regeln, hat einen Preis, gibt es selten. |
| `group` | Thematischer Bereich, etwa „Kampf“ oder „Magie“. Bestimmt die Farbe im Baum. |
| Kante | Verbindung. Standardmäßig in beide Richtungen, mit `directed: true` nur von `source` nach `target`. |
| `condition` | Freitext an einer Kante, wenn der Übergang eine Bedingung hat. |

## Vorgehen

1. `skills_overview` aufrufen: Zahlen, Einstiegspunkte, letzte Revisionen, offene Prüfhinweise.
2. Bestehendes lesen, bevor etwas angelegt wird: `skills_search` nach ähnlichen Fertigkeiten, `skills_get_node` für Nachbarn und Version, `skills_get_graph` (gern mit `group`) für den Ausschnitt.
3. Eine Idee als Entwurf im Chat zeigen: Namen, Art, Wirkung, Kosten und wohin sie führt. Erst auf Aufforderung schreiben.
4. Mit `skills_commit` in einem Stapel schreiben. Die Reihenfolge zählt: erst Knoten, dann Kanten. Die Begründung (`message`) sagt in einem Satz, warum, damit das Team sie im Verlauf versteht.
5. `skills_validate` aufrufen und Hinweise beheben.

## Regeln

- Kennungen (`id`) sind Kleinbuchstaben-Slugs wie `eisenhaut`, ohne Umlaute, ohne Leerzeichen. Sie ändern sich nie. Umbenennen heißt `name` ändern, nicht `id`.
- Beim Anlegen sind `name` und `kind` Pflicht. Beim Ändern gilt nur, was angegeben wird, alles andere bleibt.
- Beim Ändern bestehender Fertigkeiten `expectedVersion` aus `skills_get_node` mitgeben. Meldet der Server einen Versionskonflikt, hat jemand gleichzeitig geändert: neu lesen, Änderung prüfen, erneut versuchen. Nie blind überschreiben.
- Jede Fertigkeit braucht einen Weg von einem Einstiegspunkt. Ein neuer Ast hängt immer an etwas Bestehendem.
- Koordinaten (`x`, `y`) weglassen. Der Server platziert neue Fertigkeiten selbst in der Nähe ihrer Nachbarn. Nur setzen, wenn ein Mensch es ausdrücklich will.
- Texte deutsch, Wirkung als regeltauglicher Satz („+1 auf Proben mit Jagd“). Keine Werte erfinden, die nicht aus dem Gespräch oder dem Wiki kommen. Im Zweifel fragen.
- Löschen entfernt auch alle Kanten der Fertigkeit. Vorher `skills_get_node` lesen und dem Menschen sagen, was wegfällt.
- Fehler zurücknehmen mit `skills_revert` auf die Revisionsnummer. Das legt eine neue Revision an, die Historie bleibt vollständig. Vorher `skills_get_revision` lesen, denn spätere Änderungen an denselben Fertigkeiten werden überschrieben.
- Regelhintergrund steht im Wiki (Docmost-Space `PM`, MCP `notes`). Was dort gilt, geht vor. Das Wiki wird dabei nicht verändert.

## Verlauf lesen

- `skills_history` zeigt, wer wann was geändert hat (Filter `actor`).
- `skills_get_revision` zeigt Vorher und Nachher jeder Änderung.
- `skills_get_graph` mit `at` liefert den Baum zu einem früheren Stand.
