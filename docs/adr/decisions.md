🌐 [English](decisions.md) · [Deutsch](decisions.de.md) · [Repo home](../../README.md)

# Technical challenges and architecture decisions

The interesting engineering in Agent HQ is not the 3D. It is making a living multi-agent system
observable without lying about it. These are the decisions that carried the weight.

## ADR-1 - Bind to real runtime profiles, not a mock

**Context.** A pretty demo is easy if the agents are puppets. But a puppet cannot answer with its
real model, and a puppet's "working" state means nothing.

**Decision.** Every agent in the office binds to a real runtime profile. Chat goes to the agent's
real model; tasks carry the real assignee field the dispatcher uses.

**Consequence.** The office is only as correct as the fleet. That is the point. An order given in
the room is a real dispatch.

## ADR-2 - Derive state from bookkeeping, never from self-report

**Context.** The most important signal in a fleet is the *absence* of activity. A stuck agent that
reports its own status is useless, because a stuck agent reports nothing.

**Decision.** Every office state is computed by the bridge from external runtime records (turn
leases, delegations, task events), never set by the agent.

**Consequence.** An agent cannot fake "working": the state reflects *detected activity* (a real
lease), not a self-report, and a stalled agent whose lease expires shows as free. The limit is
stated honestly too - a still-valid lease is evidence of activity, not proof of useful progress;
the office shows that a turn is running, not that it is producing value.

## ADR-3 - A single zero-dependency Node bridge

**Context.** A monitoring layer that adds its own runtime risk (a dependency tree, a build step, a
version drift) is a liability.

**Decision.** The bridge is one Node process using only `node:http`, `node:fs`, `node:sqlite`. No
third-party dependencies, no build step.

**Consequence.** Nothing to install, nothing to drift, nothing to CVE. It runs as long as Node runs.
The cost is a little more hand-written code (783 lines) instead of a framework.

## ADR-4 - Polling instead of an event bus

**Context.** A push channel (WebSocket) is the "correct" answer for real-time state, but it adds a
second stateful service and a reconnection problem to a system that must survive agent restarts.

**Decision.** Poll on an interval and reconcile in the scene.

**Consequence.** Simpler, restart-tolerant, no second service. The cost is latency (a state change
is visible after one poll) and redundant reads. This is revisited if the fleet grows or the poll
interval becomes a visible problem. It is a trade-off, not a permanent verdict.

## ADR-5 - Read-only bridge, a few explicit writes

**Context.** A console that can write to agent state can corrupt agent state.

**Decision.** The bridge opens every runtime store read-only. Its writes are a small, explicit set a
human triggers: a new task, a task status change, a brainstorm result file, and the office chat's own
memory.

**Consequence.** A bug in the front-end cannot damage the fleet's agent state. The blast radius of the
observing system is a handful of well-understood operations.

## ADR-6 - Vendored front-end assets, no CDN

**Context.** A CDN call at runtime is a dependency on a third party, an availability risk and a
privacy leak.

**Decision.** Three.js and its addons are vendored into the product and served locally.

**Consequence.** The office runs offline and leaks nothing to a CDN. The cost is a larger product
repository and manual updates of the vendored library.

## ADR-7 - One global board, read as a single view

**Context.** Work once spanned a global board plus per-project boards. A view that showed only one
of them hid real work; a view that merged them all was the first answer.

**Decision.** The system was consolidated onto a **single global board** (2026-12-13): the
per-project boards were removed and every task now lives in one `kanban.db`. The board view still
merges any board files it finds, tagging each card with its board name and sorting newest-first per
column, so the same code scales to more boards if they ever return.

**Consequence.** The human sees all pending work in one place, with a simpler and cheaper read (one
SQLite file at the current scale). The merge path stays as a capability, not a dependency.

## The hard part, named

If one thing here is worth taking away, it is ADR-2. The rest is engineering taste. ADR-2 is the
insight that **an operations center must observe the system the way an auditor would, not the way
the system would like to be seen** - from records the observed system cannot write.
