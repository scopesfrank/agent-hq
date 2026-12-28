🌐 [English](operations-metrics.md) · [Deutsch](operations-metrics.de.md) · [Repo home](../README.md)

# Operating metrics (anonymized)

Every number in this case study is an **aggregate read from the live runtime**, not a claim. This
page documents the values, the date, and the exact method; the underlying databases and run logs
are not part of this public snapshot, so the numbers can only be re-derived on a machine that runs
the fleet.

**Snapshot date:** 2026-12-13 (Europe/Berlin). The same numbers are published as
machine-readable aggregates in
[examples/operations-metrics.json](../examples/operations-metrics.json); `scripts/check_metrics.py`
keeps the tables below in sync with that file.

## The numbers

| Metric | Value |
|---|---|
| Agents in the fleet (with a desk) | 10 |
| Agent profiles with their own runtime state | 10 |
| Task boards aggregated | 1 |
| Tasks recorded | 64 |
| Task runs | 136 |
| Task events | 18,104 |
| Task comments | 131 |
| Distinct task assignees | 8 |
| Agent sessions recorded | 1,407 |
| Messages exchanged | 129,092 |
| Async delegations | 66 |
| Scheduled jobs | 12 |
| Scheduled executions | 402 |
| - completed | 363 |
| - failed | 28 |
| - missed | 5 |
| - unknown | 5 |
| - cancelled | 1 |
| Cron incidents | 13 |
| First-party lines of code | 5,993 |

## Task status distribution

The single global board currently holds only archived rows: completed tasks are auto-archived
after a retention window, so the live columns are empty between active runs.

| Status | Count |
|---|---|
| archived | 64 |

## Code size

| Component | Lines |
|---|---|
| Bridge (`server.mjs`) | 783 |
| 3D scene (`public/hq3.js`) | 3,382 |
| Camera paths (`public/camerapaths2.js`) | 369 |
| Textures (`public/textures2.js`) | 429 |
| Lighting (`public/lighting2.js`) | 189 |
| Atmosphere (`public/atmosphere2.js`) | 152 |
| Mini-games (`public/games.js`) | 507 |
| Shell (`public/index.html`) | 182 |
| **First-party total** | **5,993** |

Vendored third-party (Three.js and addons) is excluded from the line count above.

## Method

All metrics are read-only aggregates over local SQLite stores plus the job file. The stores are
opened `{ readOnly: true }`; nothing is modified.

The aggregation spans:

- the single global task board (`kanban.db`),
- one runtime `state.db` per profile (10 profiles),
- the scheduled-jobs file and the execution history store.

Representative queries (paths are shown as `$HERMES_HOME` and are never published literally):

```sql
-- tasks, aggregated over the global board
SELECT status, COUNT(*) FROM tasks GROUP BY status;
SELECT COUNT(*) FROM tasks;                 -- 64
SELECT COUNT(DISTINCT assignee) FROM tasks; -- 8

-- task history
SELECT COUNT(*) FROM task_runs;             -- 136
SELECT COUNT(*) FROM task_events;           -- 18,104
SELECT COUNT(*) FROM task_comments;         -- 131

-- per profile state.db, summed over all profiles
SELECT COUNT(*) FROM sessions;              -- 1,407
SELECT COUNT(*) FROM messages;              -- 129,092
SELECT COUNT(*) FROM async_delegations;     -- 66

-- scheduled automation
SELECT COUNT(*) FROM executions;            -- 402
SELECT status, COUNT(*) FROM executions GROUP BY status;
SELECT COUNT(*) FROM cron_incidents;        -- 13
```

## What is deliberately *not* published in the metrics

The metrics are aggregates only. Deliberately excluded from them:

- No task titles, no task bodies, no comments.
- No session content, no message text, no model prompts or outputs.
- No file paths, no profile names tied to content, no channel or session identifiers.
- No raw database rows of any kind. Only counts and status distributions.

This governs the **aggregates**. The published **demo recording and screenshots** are a separate,
individually reviewed category: approved content that may show the operator's own project task
titles. See [SECURITY.md](../SECURITY.md) for the redaction policy and the two categories.

## Reproducing

On a machine that runs the fleet, the same aggregates can be re-derived by opening each store
read-only and running the queries above. The values will differ because the system keeps running;
the method is what this page guarantees, not a frozen snapshot.
