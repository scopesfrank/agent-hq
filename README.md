🌐 [English](README.md) · [Deutsch](README.de.md)

# Agent HQ - Interactive 3D Operations Center for Autonomous AI Agents

A spatial interface for monitoring, coordinating and managing a multi-agent AI ecosystem,
combining real-time agent states, task orchestration, scheduled automation and human oversight.

[![agent-hq docs](https://github.com/scopesfrank/agent-hq/actions/workflows/docs-ci.yml/badge.svg)](https://github.com/scopesfrank/agent-hq/actions/workflows/docs-ci.yml)

> **This is a technical case study, not the product source.** The productive code
> (the Node server, the Three.js scene, the agent configuration) stays private. This
> repository documents the architecture, the data flow and the operating model, and backs
> every number with a real source. See [SECURITY.md](SECURITY.md) for what is deliberately
> excluded.

## Highlights

- **A live view in production, not a mock.** The scene renders the state of a real, running
  multi-agent fleet - sessions, task board, scheduled jobs - read from the runtime, read-only.
- **Spatial oversight.** A browser 3D office: walk the room, each agent at its desk, its monitor
  showing the last lines of its real session.
- **Honest state, within limits.** Every agent state is derived from bookkeeping the agents cannot
  write, so the office shows *detected activity* (a live lease), not a self-report. A valid lease is
  evidence of activity, not proof of useful progress ([ADR-2](docs/adr/decisions.md)).
- **Read-mostly by design.** The bridge reads every store through `{ readOnly: true }` connections;
  the few writes a human explicitly triggers go through a separate write path
  ([ADR-5](docs/adr/decisions.md)).

## Demo

The recording below shows an interactive walkthrough through Agent HQ in its built-in
**simulation mode**. In production, the same surfaces are synchronized with the actual states of
the Hermes agent fleet.

![Agent HQ demo](assets/agent-hq-demo.gif)

▶ **[Full recording - MP4, ~57 s, ~6 MB](assets/agent-hq-demo.mp4)**. The GIF above is a short
inline preview; the MP4 is the full screen capture. Boards that would show personal notes, local
file paths or internal process commands are reviewed before publication.

## The idea in one minute

Agent HQ turns a fleet of autonomous AI agents into something you can *see* and *walk
through*. Each agent is a character in a browser-based 3D office. You move through the room
with WASD, walk up to a desk and talk to an agent; the agent answers with its real model.
The scene is not an animation on top of a mock: every state you see is read from the running
agent runtime.

- An agent who **works** sits at its desk and types; its monitor shows the last lines of its
  real session.
- An agent who **thinks** has a row of dots over its head.
- The **Kanban board** on the wall is the live task board; new cards you type in land in the
  real dispatcher queue.
- The **Thought Board** shows what the fleet is doing right now and in the background
  (sub-agents, cron runs, background terminals, running tasks).
- A **server rack** blinks faster when an agent is actually working.

The point of the project is the same as the point of an operations center: make a distributed,
mostly autonomous system legible to the human responsible for it, so that oversight is a
glance, not an investigation.

## What this case study covers

| Section | What it shows |
|---|---|
| [Architecture](docs/architecture.md) | Zero-dependency Node backend, browser front-end, the data sources it reads |
| [Agent integration](docs/agent-integration.md) | How the fleet is wired: profiles, models, personas, routing |
| [Event & status sync](docs/event-status-sync.md) | How agent state reaches the scene without a push channel |
| [Orchestration](docs/orchestration.md) | Task intake, dispatch, review and the human release gate |
| [Governance & human control](docs/governance.md) | Fail-closed gates, the release gate, EU AI Act and privacy |
| [Challenges & decisions](docs/adr/decisions.md) | The hard parts and the architecture decisions behind them |
| [Operating metrics](docs/operations-metrics.md) | Anonymized, aggregated numbers from the author's live operation |

## Architecture at a glance

![Architecture](docs/diagrams/architecture.svg)

The system has three layers. A **runtime** layer (the agent fleet: profiles, sessions,
scheduled jobs, task boards) owns the truth. A **bridge** layer (a single zero-dependency
Node process) reads that truth read-only and exposes it over a small HTTP API. A **presentation**
layer (Three.js in the browser) polls the API and renders it. There is no write path from the
scene into the runtime except through the same gates a human would use: create a task, assign
or delegate it, move its status, or run a brainstorm.

## Measured scope

All numbers below are aggregates from the live operation of the author's fleet on the case-study
date, anonymized. The underlying databases and run logs are not part of this snapshot, so the
aggregates cannot be re-derived here. See
[Operating metrics](docs/operations-metrics.md) for the method; the full set of numbers is also
published as machine-readable aggregates in
[examples/operations-metrics.json](examples/operations-metrics.json).

| Metric | Value |
|---|---|
| Agents in the fleet (with a desk) | 10 |
| Agent profiles with their own runtime state | 10 |
| Task boards aggregated | 1 |
| Tasks recorded | 64 |
| Task runs | 136 |
| Task events | 18,104 |
| Agent sessions recorded | 1,407 |
| Messages exchanged | 129,092 |
| Scheduled jobs | 12 |
| Scheduled executions | 402 |
| First-party lines of code | 5,993 |

## Limits and open work

- **Single-operator by design.** The current build is a one-person console: no multi-user
  accounts, no WebSocket fan-out. It is a working operations center for one operator, not a
  multi-tenant product.
- **Polling, not streaming.** State is pulled on an interval; there is no event bus. This is
  a deliberate trade-off (see [ADR-4](docs/adr/decisions.md)), not a finished decision.
- **Per-agent voice is deferred.** Text-to-speech per agent needs the matching local audio
  hardware and voices; it is stubbed, not shipped.
- **A bounded control surface, not a full control plane.** The scene performs only a small set of
  actions, each explicitly triggered by a human: create a task, assign or delegate it, open a
  follow-up ticket, move a task's status (release / archive), send a chat turn to an agent, or run a
  brainstorm. It never changes an agent's model, provider or permissions, and it never marks work
  done on its own.

## Reproducing the numbers

The metrics are read-only aggregates over local SQLite stores and the job file. The method
and the exact queries are documented in [docs/operations-metrics.md](docs/operations-metrics.md)
so the numbers can be re-derived on any machine that runs the fleet.

## License

MIT - see [LICENSE](LICENSE).
