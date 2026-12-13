🌐 [English](governance.md) · [Deutsch](governance.de.md) · [Repo home](../README.md)

# Governance and human control

An operations center for autonomous agents is only useful if the human can actually intervene and
if the system cannot quietly do the wrong thing. Agent HQ is built around that constraint.

![Governance](diagrams/governance-gate.svg)

## The four control points

1. **Read-mostly by default.** The bridge opens every runtime store read-only. Its writes are a
   small, explicit set a human triggers: create a task, change a task's status (release / archive),
   write a brainstorm result, and the office chat's own memory. A compromised or buggy front-end
   cannot rewrite agent state.
2. **Human release gate.** Work is not "done" until a human says so. The office can *show* done; it
   cannot *declare* done. This mirrors the fail-closed release gate used across the wider system: if
   the gate is not satisfied, the release does not happen.
3. **No model or provider changes from the console.** There is no code path in Agent HQ that
   changes an agent's model, provider or permissions. Those are operator-only changes, made outside
   the console. The console observes and requests; it does not reconfigure.
4. **Explicit, single-purpose actions.** Every mutation is a single, named, human-triggered action:
   create a task, assign or delegate it, open a follow-up ticket, move a task's status, send a chat
   turn, or run a brainstorm. There is no "run anything" button.

## Fail-closed, not fail-open

The governing principle is the same one used in the wider agent stack: **on doubt, stop.** If a
store cannot be read, the office shows no data rather than stale data. If a gate is not satisfied,
work does not advance. If the scene cannot build, it shows an error instead of a blank lie. The
system prefers to look broken over looking fine when it is not.

## Transparency obligations (EU AI Act)

The system is designed with the EU AI Act transparency obligations in mind:

- **Art. 50 (transparency):** AI-generated or AI-produced output is disclosed as such at the point
  of use. The demo recording and any published artefact state that the agents are AI systems.
- **Art. 12 (record-keeping):** the runtime keeps an event history (task events, execution records)
  that the console reads rather than replaces. The console does not become the record of truth.
- **Art. 14 (human oversight):** the human release gate is a real, enforced step, not a label.

These are design alignments, not a claim of certification. See the wider governance reference for
the policy-as-code side.

## Privacy and data minimisation

- **Local-first.** The runtime, the stores and the office all run on one machine. Nothing is sent
  to a third party except the model calls an agent itself makes.
- **The key never leaves the server.** The model API key is resolved server-side and is never sent
  to the browser.
- **Minimisation on publication.** The office can display session text, chat memory and paths. None
  of that is published: see [SECURITY.md](../SECURITY.md) for the redaction rules and the
  pre-publish scan.

## What oversight looks like in practice

Oversight in Agent HQ is a glance, not an investigation:

- Walk the room and see who is working, thinking, free or blocked.
- Read the board for what is open, blocked or waiting on a human.
- Read the Thought Board for background work (sub-agents, cron runs, running tasks).
- Open a session monitor to see exactly what an agent is producing right now.

The design goal is that the human responsible for the fleet can answer "is anything wrong?" in
seconds, from the same room the work is happening in.
