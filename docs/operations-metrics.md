🌐 [English](operations-metrics.md) · [Deutsch](operations-metrics.de.md) · [Repo home](../README.md)

# Operating metrics (anonymized)

Every number in this case study is an **aggregate read from the live runtime**, not a claim. This
page documents the values, the date, and the exact method so the numbers can be re-derived on any
machine that runs the fleet.

**Snapshot date:** 2026-12-12 (Europe/Berlin).

## The numbers

| Metric | Value |
|---|---|
| Agents in the fleet (with a desk) | 7 |
| Agent profiles with their own runtime state | 10 |
| Task boards aggregated | 6 |
| Tasks recorded across all boards | 63 |
| Task runs | 138 |
| Task events | 18,141 |
| Task comments | 130 |
| Distinct task assignees | 8 |
| Agent sessions recorded | 1,339 |
| Messages exchanged | 120,290 |
| Async delegations | 66 |
| Scheduled jobs | 7 |
| Scheduled executions | 395 |
| - completed | 356 |
| - failed | 28 |
| - missed | 5 |
| - unknown | 5 |
| - cancelled | 1 |
| Cron incidents | 13 |
| First-party lines of code | 3,694 |

## Task status distribution

| Status | Count |
|---|---|
| done | 53 |
| archived | 6 |
| blocked | 3 |
| triage | 1 |

## Code size

| Component | Lines |
|---|---|
| Bridge (`server.mjs`) | 605 |
| 3D scene (`public/hq2.js`) | 2,260 |
| Mini-games (`public/games.js`) | 507 |
| Textures (`public/textures.js`) | 178 |
| Shell (`public/index.html`) | 144 |
| **First-party total** | **3,694** |

Vendored third-party (Three.js and addons) is excluded from the line count above.

## Method

All metrics are read-only aggregates over local SQLite stores plus the job file. The stores are
opened `{ readOnly: true }`; nothing is modified.

The aggregation spans:

- the global task board plus every per-project board under the kanban boards directory,
- one runtime `state.db` per profile (10 profiles),
- the scheduled-jobs file and the execution history store.

Representative queries (paths are shown as `$HERMES_HOME` and are never published literally):

```sql
-- tasks, aggregated over the global board and every project board
SELECT status, COUNT(*) FROM tasks GROUP BY status;
SELECT COUNT(*) FROM tasks;                 -- 63
SELECT COUNT(DISTINCT assignee) FROM tasks; -- 8

-- task history
SELECT COUNT(*) FROM task_runs;             -- 138
SELECT COUNT(*) FROM task_events;           -- 18,141
SELECT COUNT(*) FROM task_comments;         -- 130

-- per profile state.db, summed over all profiles
SELECT COUNT(*) FROM sessions;              -- 1,339
SELECT COUNT(*) FROM messages;              -- 120,290
SELECT COUNT(*) FROM async_delegations;     -- 66

-- scheduled automation
SELECT COUNT(*) FROM executions;            -- 395
SELECT status, COUNT(*) FROM executions GROUP BY status;
SELECT COUNT(*) FROM cron_incidents;        -- 13
```

## What is deliberately *not* published

- No task titles, no task bodies, no comments.
- No session content, no message text, no model prompts or outputs.
- No file paths, no profile names tied to content, no channel or session identifiers.
- No raw database rows of any kind. Only counts and status distributions.

See [SECURITY.md](../SECURITY.md) for the full redaction policy.

## Reproducing

On a machine that runs the fleet, the same aggregates can be re-derived by opening each store
read-only and running the queries above. The values will differ because the system keeps running;
the method is what this page guarantees, not a frozen snapshot.
