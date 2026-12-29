# Zugriff auf Docmost

Das Campaign-Wiki läuft auf Docmost unter `https://notes.chadam.saarland`. Agents greifen nicht direkt darauf zu, sondern über den MCP-Server `notes`.

## Fokus: nur der Space Pestlande

Dieses Repository dreht sich ausschließlich um den Docmost-Space „Pestilentia Mycotia“ (Slug `PM`, kurz Pestlande). Alle Lese- und Schreibzugriffe, Suchen und Übersichten beziehen sich nur auf diesen Space. Die anderen Spaces (`dnd`, `DDN`, `general`) werden nicht betrachtet, auch wenn der MCP-Server `notes` sie technisch erreichen kann. Tools immer mit dem Space-Slug `PM` aufrufen, wo sie einen Space annehmen.

## Zugang

- MCP-Server `notes`, Tools `docmost_*`. Adressen, Verbinden, Anmeldung und Tool-Liste: `docs/docmost-zugang.md`.
- Ist der Login nicht möglich, beschafft sich der Agent keinen anderen Zugang, sondern meldet, dass `notes` nicht autorisiert ist.
- Alle Aufrufe laufen mit den Rechten des angemeldeten Users.
- Es gibt keine Passwörter, Tokens oder API-Schlüssel in diesem Repository und es dürfen keine hineingelegt werden.

## Regeln

- Eine Seite erst lesen, dann ändern.
- Entwürfe zuerst im Chat zeigen und nur auf Aufforderung ins Wiki schreiben.
- Eine Seite nie leeren oder in den Papierkorb legen, wenn sie die Quelle einer Vorbereitung ist. Vorbereitung gehört in Unterseiten.
- Privates Material nie in einen öffentlichen Space kopieren.
- Links zwischen Seiten haben die Form `[Titel](/s/<space-slug>/p/<slugId>)`.
- Einen vorhandenen Titel aktualisieren statt eine Dublette anzulegen.

# Status der Seiten

Die Seiten im Wiki tragen eine Statuszeile. Sie sagt, wie verbindlich ein Inhalt ist. Agents beachten sie beim Lesen und pflegen sie beim Schreiben. Maßgeblich im Wiki ist [Arbeitsweise und Status](/s/PM/p/L2ZUawNHwN).

## Inventar

| Status | Frage, die er beantwortet | Bedeutung |
| --- | --- | --- |
| Kanon | Gilt das? Ja, fest. | Gehört garantiert zur Welt. Nur der Product Owner setzt oder bestätigt das. |
| Entwurf | Gilt das? Vorerst ja. | Aktuelle Fassung des Erstellers, damit wird gearbeitet, kann sich noch ändern. |
| Idee | Gilt das? Noch nicht. | Vorschlag oder Brainfart, über den noch niemand entschieden hat. |
| Offen | Was gilt? Unbekannt. | Frage oder Lücke ohne Antwort, auch bewusst offen gelassen, zum Beispiel eine noch leere Themenseite. |
| Data | Sagt das etwas über die Welt aus? Nicht verbindlich. | Nur hineinkopiertes Rohmaterial, unsortiert oder irrelevant, zum Beispiel Protokolle und Rohnotizen. Nie für leere Seiten oder Übersichten. |
| Struktur | Gliedert das nur das Wiki? Ja. | Ordner- und Übersichtsseiten, die für den Aufbau da sein müssen, zum Beispiel Lore, Rulings oder Wesen und Monster. |

Struktur gilt nur für ganze Seiten, alle anderen Status für eine Seite oder einen Abschnitt. Hat eine Seite gemischte Abschnitte, nennt die Kopfzeile den Status des Hauptinhalts, die abweichenden Abschnitte sind einzeln markiert.

Das Wiki erwähnt außerdem einen Review-Status, legt dafür aber keine Werte fest. Keine eigenen Werte erfinden, weder dafür noch für die Statuszeile.

## Pflicht: jede Seite hat einen gepflegten Status

Keine Ausnahme, auch nicht für Übersichtsseiten, Bildseiten und leere Seiten.

- Der Inhalt jeder neuen Seite und jedes Ersetzens beginnt mit der Kopfzeile. Das gilt für `docmost_create_page` und `docmost_update_page`.
- `prepend` nur, um eine fehlende Kopfzeile einzufügen, damit nie etwas über ihr steht.
- Nach jedem Schreiben oder Wiederherstellen die Seite erneut lesen und prüfen, dass die erste Zeile Status und aktuellen `Stand` nennt. Fehlt das, sofort korrigieren.
- Fällt beim Arbeiten eine Seite ohne Kopfzeile auf, etwa in der Weboberfläche angelegt, das melden, den Status erfragen und die Zeile ergänzen.
- Passt der Status nicht mehr zum Inhalt, etwa weil eine leere oder reine Strukturseite Inhalt bekommt, den neuen Status erfragen.

## Schreibweise

- Kopfzeile ganz oben auf der Seite: `**Status:** Entwurf (Stand JJJJ-MM-TT)`
- Abschnitt mit abweichendem oder eigenem Status, direkt unter der Überschrift oder vor dem Block: `**Status: Idee**`
- Eine Abschnittsmarke gilt vor der Kopfzeile. Vorhandene Schreibweisen wie `_Status: Idee_` bleiben gültig.
- `Stand` ist das Datum der letzten Änderung an Inhalt oder Status, ermittelt mit `date`.

## Status beim Anlegen und Ändern erfragen

- Vor jedem Anlegen einer Seite und vor jeder inhaltlichen Änderung fragen: „In welchem Status soll ich das hinzufügen bzw. bearbeiten?“
- Als Optionen immer alle sechs anbieten: Kanon, Entwurf, Idee, Offen, Data und Struktur. Fasst der Auswahldialog des Clients nicht alle, als Liste im Chat fragen.
- Beim Ändern den bisherigen Status nennen.
- Hat der Nutzer den Status im Auftrag schon genannt, nicht noch einmal fragen.
- Ohne Antwort nichts schreiben und keinen Status raten.
- Sammelläufe wie `talk-to-wiki` schlagen den Status pro Änderung im Plan vor. Die Freigabe des Plans beantwortet die Frage.
- Reine Verschiebungen, Tippfehler und Link-Korrekturen lassen den Status unverändert, ohne Nachfrage.

## Hochstufen, zum Beispiel „mach diese Idee kanon“

1. Seite lesen und klären, welche Seite, welcher Abschnitt oder welche Punkte gemeint sind. Ist das nicht eindeutig, nachfragen.
2. Kanon setzt nur der Product Owner, also der Weltersteller. Ist unklar, ob der Nutzer das ist, vorher fragen.
3. Nur das Gemeinte hochstufen. Sind einzelne Punkte eines Blocks gemeint, bekommen sie einen eigenen Block mit `**Status: Kanon**`, der Rest behält seinen Status.
4. Soll eine ganze Seite Kanon werden und sie enthält noch Ideen oder offene Punkte, fragen, ob diese mit hochgestuft werden.
5. Die Kopfzeile nennt Kanon nur, wenn die ganze Seite Kanon ist. Sonst behält sie den Status des übrigen Hauptinhalts.
6. `Stand` aktualisieren, speichern und die Seite zur Kontrolle erneut lesen.

Für jeden anderen Statuswechsel gilt derselbe Ablauf.

## Status beim Lesen beachten

- Nur ausdrücklich als Kanon markierte Inhalte sind Kanon. Seiten und Abschnitte ohne Statuszeile gelten als nicht Kanon.
- In Antworten, Zusammenfassungen und abgeleiteten Texten den Status nennen und Ideen, offene Punkte oder Data nicht als Fakten darstellen.
- Bei „nur Kanon“ nur Markiertes liefern, notfalls eine leere Antwort.

# Fertigkeitenbaum

Der gemeinsame Skillgraph liegt nicht im Wiki, sondern in der App `pestlande-skills` (Browser: `https://pestlande-skills.chadam.saarland`, MCP `pestlande-skills`). Bedienung steht im Skill `skilltree`. Der Quellcode liegt im Repository `chadam.saarland/pestlande-skills`.

# Concept Art

Bilder und Concept Art entstehen über den Skill in `.claude/skills/concept-art/SKILL.md`. Er gibt den festen Artstyle vor. Agents ohne Skill-Unterstützung lesen die Datei und folgen ihr.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): `<type>(<optional scope>): <description>`, breaking changes with `!` or a `BREAKING CHANGE:` footer.
