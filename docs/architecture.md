🌐 [English](architecture.md) · [Deutsch](architecture.de.md) · [Repo home](../README.md)

# System architecture

Agent HQ is a three-layer system. The layers are deliberately thin and the boundaries are
deliberately strict: the presentation layer can read almost everything and write almost nothing.

![Architecture](diagrams/architecture.svg)

## Layer 1 - Runtime (owns the truth)

The runtime is the agent fleet itself. It is not part of this project; it is the system that
Agent HQ observes. Its state lives in local stores:

| Store | What it holds |
|---|---|
| `state.db` (one per profile) | sessions, messages, turn leases, async delegations |
| `kanban.db` (a single global board) | tasks, task runs, task events, comments |
| `cron/jobs.json` | scheduled jobs, their schedules and prompts |
| `cron/executions.db` | execution history and incidents |
| `processes.json` | background terminals |
| `data/office-memory.json` | the office chat's own short-term memory (written by the bridge) |

The runtime is the single source of truth. Agent HQ never invents a state; if a store says
nothing, the scene shows nothing.

## Layer 2 - Bridge (a thin, read-mostly API)

The bridge is a single Node process with **zero third-party dependencies** (`node:http`,
`node:fs`, `node:sqlite`). It serves the static front-end and exposes a small HTTP API:

| Endpoint | Method | Reads / writes |
|---|---|---|
| `/api/bots` | GET | the fleet, read live from the profile configuration (name, role, model, persona) |
| `/api/status` | GET | real agent activity derived from `state.db` turn leases |
| `/api/chat` | POST | proxies a chat turn to the agent's model (key stays server-side) |
| `/api/crons` | GET | scheduled jobs and their next run |
| `/api/kanban` | GET / POST | reads the aggregated board; creates a new task |
| `/api/kanban/move` | POST | changes a task's status (release / archive) |
| `/api/thoughts` | GET | per-agent thoughts and the last session lines (rendered on the Thought Board) |
| `/api/briefing` | GET | open/blocked tasks plus the next three cron runs |
| `/api/brainstorm` | POST | fans a topic to the fleet, writes the result to disk |
| `/api/office-memory` | GET | the office chat's persisted memory |
| `/api/health` | GET | liveness for the front-end boot sequence |

Two design rules hold the bridge together:

1. **Read-mostly by default.** Every runtime store is read through `{ readOnly: true }` connections; the few writes a human explicitly triggers go through a separate write path. The bridge's
   writes are a small set a human explicitly triggers: create a task (`POST /api/kanban`), move a
   task's status (`POST /api/kanban/move`), run a brainstorm (`POST /api/brainstorm`, result written
   to disk) and the office chat's own memory file.
2. **No secret crosses the boundary.** The model API key is resolved server-side (from the
   environment or a profile `.env`) and never leaves the process. The browser never sees it.

## Layer 3 - Presentation (Three.js in the browser)

The front-end is a Three.js scene (rendered with bloom and an environment light) plus the
game/board overlays. It polls the bridge on an interval and reconciles what it renders against
the API responses. Nothing in the presentation layer is a source of state; it is a projection.

Key properties (the product code and assets that implement them are not part of this snapshot):

- **Local assets only.** Three.js and its addons are vendored into the product; there is no
  CDN call at runtime. The furniture is loaded from 10 GLB models shipped with the product
  (authored in Blender); procedural geometry is only the fallback if a model is missing.
- **Deterministic boot with visible failure.** If the scene fails to build, the UI shows an
  error overlay instead of an endless "building" state.
- **Fluid but bounded.** Movement is WASD plus mouse-look with 21 collision boxes; an agent that
  cannot make progress for 2.5 s gives up its target instead of walking forever.

## Why three layers

The split exists so that the *observed* system and the *observing* system cannot corrupt each
other. The fleet can be restarted, reconfigured or broken without touching the console; the
console can be reloaded or replaced without touching the fleet. The only coupling is the read
contract of the bridge. This is what makes the metrics in
[operations-metrics.md](operations-metrics.md) trustworthy: they are read from the runtime, not
reported by the console.

## Data flow in one line

`state.db / kanban.db / jobs.json  ->  bridge (read-only SQL + JSON)  ->  HTTP API  ->  Three.js scene`

The reverse direction is a few explicit arrows: `human action -> POST /api/kanban (create) /
/api/kanban/move (status) / POST /api/brainstorm -> the runtime`.
