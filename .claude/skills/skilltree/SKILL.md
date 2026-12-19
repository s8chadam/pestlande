---
name: skilltree
description: Erweitert und pflegt den gemeinsamen Pestlande-Fertigkeitenbaum (Path-of-Exile-artiger Skillgraph, MCP `pestlande-skills`). Nutzen bei "neue Fertigkeit", "Skill einbauen", "Skillbaum erweitern", "Fertigkeitenbaum prüfen", "wer hat im Skillbaum was geändert", "Änderung am Skillbaum rückgängig machen".
---

# Pestlande-Fertigkeitenbaum

Der Baum ist ein Graph: Knoten sind Fertigkeiten, Kanten verbinden sie. Charaktere starten an einem Einstiegspunkt und lernen sich Punkt für Punkt durch den Baum, in jede Richtung, wie im Passivbaum von Path of Exile. Vier Leute bearbeiten ihn gleichzeitig. Jede Änderung ist eine Revision mit Autor und Begründung und lässt sich zurückdrehen.

Ansicht im Browser: `https://pestlande-skills.chadam.saarland` (nur lesen, Zeitleiste für die Historie). Geschrieben wird ausschließlich über den MCP `pestlande-skills`.

## MCP einrichten

Voraussetzung: ein Pangolin-Konto mit der Rolle `pestlande-skills-mcp` (Schreiben und Lesen über den MCP) und `pestlande-skills` (Ansicht im Browser). Die Rollen vergibt der Admin.

1. Server eintragen:

   ```bash
   claude mcp add --transport http pestlande-skills https://mcp-pestlande-skills.chadam.saarland/mcp
   ```

   Andere MCP-Clients tragen dieselbe Adresse als Streamable-HTTP-Server ein und folgen dem OAuth-Ablauf.
2. In einer interaktiven Sitzung `/mcp` öffnen, `pestlande-skills` wählen und anmelden. Der Browser öffnet den Pangolin-Login, danach eine Seite „Zugriff erlauben“. Bestätigen.
3. Prüfen: `skills_overview` aufrufen. Kommt eine Zusammenfassung des Baums, steht die Verbindung.

Die Anmeldung gilt höchstens 7 Tage, danach neu anmelden. Meldet die Anmeldeseite „darf diesen MCP nicht verbinden“, fehlt die Rolle `pestlande-skills-mcp`. Dann beschafft sich der Agent keinen anderen Zugang, sondern meldet, dass der MCP nicht autorisiert ist.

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

## Tools

Alle Tools wirken im Namen des angemeldeten Users. Lesen ändert nichts.

| Tool | Eingabe | Liefert und wann nutzen |
| --- | --- | --- |
| `skills_overview` | – | Einstieg: Zahl der Fertigkeiten und Verbindungen, Zahl je Art und Gruppe, Einstiegspunkte, die letzten 5 Revisionen, offene Prüfhinweise. Immer zuerst. |
| `skills_get_graph` | `at?` Revisionsnummer, `group?`, `fullText?` | Alle Fertigkeiten und Verbindungen. Mit `group` nur ein Bereich, mit `at` ein früherer Stand. Beschreibungen sind auf 160 Zeichen gekürzt, außer `fullText: true`. |
| `skills_get_node` | `id` | Eine Fertigkeit komplett mit `version`, ihre Nachbarn samt Bedingungen und die Revisionen, die sie berührt haben. Vor jeder Änderung nutzen. |
| `skills_search` | `query` | Treffer in Kennung, Name, Beschreibung, Schlagwörtern und Gruppe, höchstens 25. Vor dem Anlegen, um Dubletten zu vermeiden. |
| `skills_history` | `limit?`, `before?`, `actor?` | Revisionen, neueste zuerst. `before` blättert zurück, `actor` filtert nach Autor. |
| `skills_get_revision` | `id` | Vorher und Nachher jeder Fertigkeit und Verbindung einer Revision. Vor einem Revert lesen. |
| `skills_validate` | – | Prüfhinweise: kein Einstiegspunkt, unerreichbare, isolierte, unbeschriebene, doppelt benannte Fertigkeiten. |
| `skills_commit` | `message`, `operations` (1 bis 200) | Schreibt alle Operationen atomar als eine Revision. Schlägt eine fehl, wird nichts gespeichert. |
| `skills_revert` | `revision`, `message?` | Macht eine Revision durch eine neue Revision rückgängig. |

### Operationen in `skills_commit`

Sie laufen der Reihe nach. Jede hat ein Feld `op`:

| `op` | Felder | Wirkung |
| --- | --- | --- |
| `upsert_node` | `id`, dazu `name`, `kind`, `group`, `description`, `tags`, `cost`, `direction`, `x`, `y`, `expectedVersion` | Legt an oder ändert. Beim Anlegen sind `name` und `kind` Pflicht. Beim Ändern bleibt unverändert, was fehlt. `group: null` leert die Gruppe. `cost` 0 bis 99, Standard 1. |
| `delete_node` | `id`, `expectedVersion?` | Löscht die Fertigkeit und alle ihre Verbindungen. |
| `upsert_edge` | `source`, `target`, `directed?`, `condition?` | Verbindet zwei vorhandene Fertigkeiten. Standard ungerichtet. `condition: null` leert die Bedingung. |
| `delete_edge` | `source`, `target` | Entfernt die Verbindung zwischen den beiden. |

Beispiel: neuer Ast mit einer Bedingung, danach eine Anpassung mit Versionsprüfung.

```json
{
  "message": "Neuer Ast Moorjagd an Wildnis, damit Jäger eine Spezialisierung haben",
  "operations": [
    { "op": "upsert_node", "id": "moorjagd", "name": "Moorjagd", "kind": "notable", "group": "Wilde Wesen", "cost": 2,
      "description": "+2 auf Spurenlesen im Moor. Einmal pro Rast darfst du eine verpatzte Probe wiederholen.", "tags": ["jagd"] },
    { "op": "upsert_edge", "source": "wild-spuren", "target": "moorjagd" },
    { "op": "upsert_edge", "source": "wild-veelen-schatten", "target": "moorjagd", "condition": "Nur mit Zustimmung der Spielleitung" },
    { "op": "upsert_node", "id": "wild-spuren", "description": "+2 auf das Verfolgen von Wesen.", "expectedVersion": 3 }
  ]
}
```

### Richtung eines Asts (`direction`)

`direction` sagt, wohin eine Fertigkeit von ihrer verbundenen Nachbarin aus im Bild wachsen soll: `oben`, `oben-rechts`, `rechts`, `unten-rechts`, `unten`, `unten-links`, `links`, `oben-links` oder Grad im Uhrzeigersinn ab oben (0 bis 360).

- **Neuer Ast:** Die Richtung nur an der ersten Fertigkeit angeben. Weitere neue Fertigkeiten, die im selben Commit dahinter hängen, laufen in dieselbe Richtung weiter. Eigene `direction` an einer späteren lässt den Ast abknicken.
- **Verschieben:** An einer vorhandenen Fertigkeit `direction` angeben, sie rückt von ihrer zur Mitte hin liegenden Nachbarin aus dorthin. Für einen ganzen Ast alle Fertigkeiten von innen nach außen in einem Commit angeben.
- Ist der Platz belegt, weicht der Server seitlich oder weiter nach außen aus.
- `skills_overview` zeigt unter `groupDirections`, in welcher Richtung jede Gruppe liegt. Sagt der Mensch „Richtung Myzel“, diesen Wert nehmen.
- `direction` und `x`/`y` nie zusammen.

```json
{
  "message": "Moorjagd als Ast nach oben rechts",
  "operations": [
    { "op": "upsert_node", "id": "moorjagd-1", "name": "Moorpfade", "kind": "small", "direction": "oben-rechts" },
    { "op": "upsert_node", "id": "moorjagd-2", "name": "Moorjagd", "kind": "notable" },
    { "op": "upsert_edge", "source": "wild-spuren", "target": "moorjagd-1" },
    { "op": "upsert_edge", "source": "moorjagd-1", "target": "moorjagd-2" }
  ]
}
```

### Barrieren (`requires`)

Eine Barriere ist eine Liste von Eigenschaften an einer Verbindung. Ein Charakter darf nur entlang, wenn er **alle** hat. Ungerichtete Verbindungen sind in beide Richtungen gesperrt.

- Setzen oder ändern mit `upsert_edge`: `{ "op": "upsert_edge", "source": "pilger", "target": "templer-pilgerschutz", "requires": ["Getauft"] }`. `[]` entfernt die Barriere, ohne Angabe bleibt sie.
- Vorhandene Namen stehen in `skills_overview` unter `barrierTraits`. Schreibweise genau übernehmen.
- Eine Barriere um eine Gruppe gehört an **jede** Verbindung, die von außen in die Gruppe führt, sonst führt ein Weg herum.
- `condition` ist freier Text für den Spielleiter und sperrt in der App nichts.

### Erreichbarkeit

Jede Fertigkeit muss von **jedem** Einstiegspunkt aus erreichbar sein. Wege führen nicht durch andere Einstiegspunkte, Barrieren gelten als überwindbar. `skills_validate` meldet Verstöße als `unreachable_from_<start>`; nach jeder Änderung prüfen.

Typische Fehler und was sie bedeuten: `409` bei `expectedVersion` heißt, jemand hat die Fertigkeit inzwischen geändert (neu lesen). `409 Nothing changed` heißt, der Baum sieht schon so aus. `404 ... does not exist` heißt, eine Fertigkeit fehlt noch (erst anlegen, dann verbinden). `400` nennt das fehlerhafte Feld.

## Regeln

- Kennungen (`id`) sind Kleinbuchstaben-Slugs wie `eisenhaut`, ohne Umlaute, ohne Leerzeichen. Sie ändern sich nie. Umbenennen heißt `name` ändern, nicht `id`.
- Beim Anlegen sind `name` und `kind` Pflicht. Beim Ändern gilt nur, was angegeben wird, alles andere bleibt.
- Beim Ändern bestehender Fertigkeiten `expectedVersion` aus `skills_get_node` mitgeben. Meldet der Server einen Versionskonflikt, hat jemand gleichzeitig geändert: neu lesen, Änderung prüfen, erneut versuchen. Nie blind überschreiben.
- Jede Fertigkeit braucht einen Weg von einem Einstiegspunkt. Ein neuer Ast hängt immer an etwas Bestehendem.
- Koordinaten (`x`, `y`) weglassen. Ohne Angabe platziert der Server neue Fertigkeiten selbst in der Nähe ihrer Nachbarn. Soll ein Ast in eine bestimmte Richtung wachsen, `direction` nutzen (siehe unten). `x` und `y` nur setzen, wenn ein Mensch es ausdrücklich will.
- Texte deutsch, Wirkung als regeltauglicher Satz („+1 auf Proben mit Jagd“). Keine Werte erfinden, die nicht aus dem Gespräch oder dem Wiki kommen. Im Zweifel fragen.
- Löschen entfernt auch alle Kanten der Fertigkeit. Vorher `skills_get_node` lesen und dem Menschen sagen, was wegfällt.
- Fehler zurücknehmen mit `skills_revert` auf die Revisionsnummer. Das legt eine neue Revision an, die Historie bleibt vollständig. Vorher `skills_get_revision` lesen, denn spätere Änderungen an denselben Fertigkeiten werden überschrieben.
- Regelhintergrund steht im Wiki (Docmost-Space `PM`, MCP `notes`). Was dort gilt, geht vor. Das Wiki wird dabei nicht verändert.

## Verlauf lesen

- `skills_history` zeigt, wer wann was geändert hat (Filter `actor`).
- `skills_get_revision` zeigt Vorher und Nachher jeder Änderung.
- `skills_get_graph` mit `at` liefert den Baum zu einem früheren Stand.
