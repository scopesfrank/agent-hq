🌐 [English](operations-metrics.md) · [Deutsch](operations-metrics.de.md) · [Repo-Start](../README.de.md)

# Betriebskennzahlen (anonymisiert)

Jede Zahl in dieser Fallstudie ist ein **Aggregat aus der laufenden Runtime**, keine Behauptung.
Diese Seite dokumentiert die Werte, das Datum und die exakte Methode; die zugrunde liegenden
Datenbanken und Laufprotokolle sind nicht Teil dieses öffentlichen Snapshots, daher lassen sich
die Zahlen nur auf einer Maschine neu herleiten, die die Flotte betreibt.

**Stichtag:** 13.12.2026 (Europe/Berlin). Dieselben Zahlen stehen als maschinenlesbare Aggregate in
[examples/operations-metrics.json](../examples/operations-metrics.json); `scripts/check_metrics.py`
hält die Tabellen unten mit dieser Datei synchron.

## Die Zahlen

| Kennzahl | Wert |
|---|---|
| Agenten in der Flotte (mit Schreibtisch) | 10 |
| Agenten-Profile mit eigenem Runtime-Zustand | 10 |
| Aggregierte Aufgaben-Boards | 1 |
| Erfasste Aufgaben | 64 |
| Task-Runs | 136 |
| Task-Events | 18.104 |
| Task-Kommentare | 131 |
| Verschiedene Zuständige | 8 |
| Erfasste Agenten-Sessions | 1.407 |
| Ausgetauschte Nachrichten | 129.092 |
| Async-Delegationen | 66 |
| Geplante Jobs | 12 |
| Geplante Ausführungen | 402 |
| - abgeschlossen | 363 |
| - fehlgeschlagen | 28 |
| - verpasst | 5 |
| - unbekannt | 5 |
| - abgebrochen | 1 |
| Cron-Incidents | 13 |
| Eigenentwickelte Codezeilen | 5.993 |

## Verteilung der Aufgaben-Status

Das eine globale Board enthält aktuell nur archivierte Zeilen: erledigte Aufgaben werden nach
einem Aufbewahrungsfenster automatisch archiviert, deshalb sind die Live-Spalten zwischen
aktiven Läufen leer.

| Status | Anzahl |
|---|---|
| archiviert | 64 |

## Codegröße

| Komponente | Zeilen |
|---|---|
| Bridge (`server.mjs`) | 783 |
| 3D-Szene (`public/hq3.js`) | 3.382 |
| Kamerapfade (`public/camerapaths2.js`) | 369 |
| Texturen (`public/textures2.js`) | 429 |
| Licht (`public/lighting2.js`) | 189 |
| Atmosphäre (`public/atmosphere2.js`) | 152 |
| Minigames (`public/games.js`) | 507 |
| Shell (`public/index.html`) | 182 |
| **Eigenentwicklung gesamt** | **5.993** |

Eingebundener Fremdcode (Three.js und Addons) ist in der Zeilenzahl oben nicht enthalten.

## Methode

Alle Kennzahlen sind lesende Aggregate über lokale SQLite-Stores plus die Job-Datei. Die Stores
werden `{ readOnly: true }` geöffnet; nichts wird verändert.

Die Aggregation umfasst:

- das eine globale Aufgaben-Board (`kanban.db`),
- ein Runtime-`state.db` pro Profil (10 Profile),
- die Datei der geplanten Jobs und den Store der Ausführungshistorie.

Repräsentative Abfragen (Pfade sind als `$HERMES_HOME` dargestellt und werden nie wörtlich
veröffentlicht):

```sql
-- Aufgaben, aggregiert über das globale Board
SELECT status, COUNT(*) FROM tasks GROUP BY status;
SELECT COUNT(*) FROM tasks;                 -- 64
SELECT COUNT(DISTINCT assignee) FROM tasks; -- 8

-- Aufgaben-Historie
SELECT COUNT(*) FROM task_runs;             -- 136
SELECT COUNT(*) FROM task_events;           -- 18.104
SELECT COUNT(*) FROM task_comments;         -- 131

-- pro Profil state.db, summiert über alle Profile
SELECT COUNT(*) FROM sessions;              -- 1.407
SELECT COUNT(*) FROM messages;              -- 129.092
SELECT COUNT(*) FROM async_delegations;     -- 66

-- geplante Automatisierung
SELECT COUNT(*) FROM executions;            -- 402
SELECT status, COUNT(*) FROM executions GROUP BY status;
SELECT COUNT(*) FROM cron_incidents;        -- 13
```

## Was bewusst *nicht* in den Kennzahlen veröffentlicht wird

Die Kennzahlen sind reine Aggregate. Davon bewusst ausgeschlossen:

- Keine Aufgabentitel, keine Aufgabentexte, keine Kommentare.
- Keine Session-Inhalte, kein Nachrichtentext, keine Modell-Prompts oder -Ausgaben.
- Keine Dateipfade, keine inhaltlich verknüpften Profilnamen, keine Kanal- oder Session-IDs.
- Keine Rohdatensätze irgendeiner Art. Nur Zählungen und Statusverteilungen.

Das gilt für die **Aggregate**. Die veröffentlichte **Demo-Aufnahme und die Screenshots** sind eine
eigene, einzeln geprüfte Kategorie: freigegebene Inhalte, die eigene Aufgabentitel des Betreibers
zeigen dürfen. Richtlinie und beide Kategorien stehen in [SECURITY.md](../SECURITY.de.md).

## Reproduktion

Auf einer Maschine, die die Flotte betreibt, lassen sich dieselben Aggregate neu herleiten, indem
man jeden Store lesend öffnet und die obigen Abfragen ausführt. Die Werte werden abweichen, weil das
System weiterläuft; garantiert ist die Methode dieser Seite, kein eingefrorener Snapshot.
