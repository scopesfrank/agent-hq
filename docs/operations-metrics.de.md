🌐 [English](operations-metrics.md) · [Deutsch](operations-metrics.de.md) · [Repo-Start](../README.de.md)

# Betriebskennzahlen (anonymisiert)

Jede Zahl in dieser Fallstudie ist ein **Aggregat aus der laufenden Runtime**, keine Behauptung.
Diese Seite dokumentiert die Werte, das Datum und die exakte Methode, damit die Zahlen auf jeder
Maschine, die die Flotte betreibt, neu hergeleitet werden können.

**Stichtag:** 12.12.2026 (Europe/Berlin).

## Die Zahlen

| Kennzahl | Wert |
|---|---|
| Agenten in der Flotte (mit Schreibtisch) | 7 |
| Agenten-Profile mit eigenem Runtime-Zustand | 10 |
| Aggregierte Aufgaben-Boards | 6 |
| Erfasste Aufgaben über alle Boards | 63 |
| Task-Runs | 138 |
| Task-Events | 18.141 |
| Task-Kommentare | 130 |
| Verschiedene Zuständige | 8 |
| Erfasste Agenten-Sessions | 1.339 |
| Ausgetauschte Nachrichten | 120.290 |
| Async-Delegationen | 66 |
| Geplante Jobs | 7 |
| Geplante Ausführungen | 395 |
| - abgeschlossen | 356 |
| - fehlgeschlagen | 28 |
| - verpasst | 5 |
| - unbekannt | 5 |
| - abgebrochen | 1 |
| Cron-Incidents | 13 |
| Eigenentwickelte Codezeilen | 3.694 |

## Verteilung der Aufgaben-Status

| Status | Anzahl |
|---|---|
| erledigt | 53 |
| archiviert | 6 |
| blockiert | 3 |
| triage | 1 |

## Codegröße

| Komponente | Zeilen |
|---|---|
| Bridge (`server.mjs`) | 605 |
| 3D-Szene (`public/hq2.js`) | 2.260 |
| Minigames (`public/games.js`) | 507 |
| Texturen (`public/textures.js`) | 178 |
| Shell (`public/index.html`) | 144 |
| **Eigenentwicklung gesamt** | **3.694** |

Eingebundener Fremdcode (Three.js und Addons) ist in der Zeilenzahl oben nicht enthalten.

## Methode

Alle Kennzahlen sind lesende Aggregate über lokale SQLite-Stores plus die Job-Datei. Die Stores
werden `{ readOnly: true }` geöffnet; nichts wird verändert.

Die Aggregation umfasst:

- das globale Aufgaben-Board plus jedes Projekt-Board unter dem Kanban-Boards-Verzeichnis,
- ein Runtime-`state.db` pro Profil (10 Profile),
- die Datei der geplanten Jobs und den Store der Ausführungshistorie.

Repräsentative Abfragen (Pfade sind als `$HERMES_HOME` dargestellt und werden nie wörtlich
veröffentlicht):

```sql
-- Aufgaben, aggregiert über das globale Board und jedes Projekt-Board
SELECT status, COUNT(*) FROM tasks GROUP BY status;
SELECT COUNT(*) FROM tasks;                 -- 63
SELECT COUNT(DISTINCT assignee) FROM tasks; -- 8

-- Aufgaben-Historie
SELECT COUNT(*) FROM task_runs;             -- 138
SELECT COUNT(*) FROM task_events;           -- 18.141
SELECT COUNT(*) FROM task_comments;         -- 130

-- pro Profil state.db, summiert über alle Profile
SELECT COUNT(*) FROM sessions;              -- 1.339
SELECT COUNT(*) FROM messages;              -- 120.290
SELECT COUNT(*) FROM async_delegations;     -- 66

-- geplante Automatisierung
SELECT COUNT(*) FROM executions;            -- 395
SELECT status, COUNT(*) FROM executions GROUP BY status;
SELECT COUNT(*) FROM cron_incidents;        -- 13
```

## Was bewusst *nicht* veröffentlicht wird

- Keine Aufgabentitel, keine Aufgabentexte, keine Kommentare.
- Keine Session-Inhalte, kein Nachrichtentext, keine Modell-Prompts oder -Ausgaben.
- Keine Dateipfade, keine inhaltlich verknüpften Profilnamen, keine Kanal- oder Session-IDs.
- Keine Rohdatensätze irgendeiner Art. Nur Zählungen und Statusverteilungen.

Die vollständige Redaktionsrichtlinie steht in [SECURITY.md](../SECURITY.de.md).

## Reproduktion

Auf einer Maschine, die die Flotte betreibt, lassen sich dieselben Aggregate neu herleiten, indem
man jeden Store lesend öffnet und die obigen Abfragen ausführt. Die Werte werden abweichen, weil das
System weiterläuft; garantiert ist die Methode dieser Seite, kein eingefrorener Snapshot.
