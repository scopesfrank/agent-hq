🌐 [English](event-status-sync.md) · [Deutsch](event-status-sync.de.md) · [Repo home](../README.md)

# Event and status synchronization

How the state of a running fleet reaches a browser scene that has no push channel, and how it
stays honest.

![Data flow](diagrams/data-flow.svg)

## The problem

A multi-agent fleet is a distributed system with a very awkward property: the most important
signal is *absence of activity*. An agent that is stuck looks exactly like an agent that is
thinking, unless you look at the right place. A naive dashboard lets agents report their own
status; that is exactly the signal you cannot trust, because a stuck agent reports nothing, or
worse, reports "fine".

Agent HQ solves this by refusing to ask the agent. It derives every state from an external,
hard-to-fake record: the runtime's own bookkeeping.

## State is derived, not reported

| Office state | Derived from | Honest because |
|---|---|---|
| **works** (sits, types, monitor glows) | an active turn lease for the profile | a lease exists only while a turn is really running |
| **thinks** (dots over head) | a turn in progress without a lease yet | reflects the model call window |
| **speaks** (green) | an active chat turn from the office | tied to a real request |
| **free** (gray) | no lease, no pending turn | the default when nothing is true |
| **plays / browsing** | an office-side activity for a free agent | a free agent's own choice, clearly non-work |
| **background tasks** | async delegations, cron runs, background terminals, running board tasks | four independent runtime records |

The key property: an agent cannot set its own badge. The badge is computed by the bridge from
records the agent does not control, so it reflects *detected activity*. The honest limit: a valid
lease means a turn is running, not that it is making progress - a turn can hold a lease while
producing little. If an agent stalls and its lease expires, the office shows it as free, not as
working.

## The synchronization loop

There is no WebSocket and no server push. The scene polls the bridge on an interval and
reconciles:

1. The front-end asks `/api/status`, `/api/thoughts`, `/api/kanban` and `/api/crons` on a timer.
2. The bridge opens each store read-only, runs a small query and returns a compact JSON payload.
3. The scene diffs the payload against what it currently renders and animates only the changes
   (a badge swap, a desk walk, a new card).

This is a deliberate simplicity choice. See [ADR-4](adr/decisions.md) for why polling won here
and what would trigger a move to an event bus.

## Freshness and failure

The cadences and retention window below describe the running system; the runtime code that
implements them is not part of this snapshot.

- **Freshness is visible.** The whiteboard (crons + fleet) refreshes on a 30 s cadence; status
  and thoughts poll faster. Stale data is never shown as live: the scene only shows what the
  last poll returned.
- **A dead store is a visible gap, not a crash.** Every read is guarded; a missing or locked
  database yields "no data" for that surface rather than a broken scene. The bridge opens every
  store with a timeout so a locked writer cannot hang the API.
- **Finished work lingers briefly.** Completed background tasks stay visible for about three
  minutes, so a human watching the console sees work *finish* rather than blink out.

## Why the last lines of a session matter

When an agent works, its monitor shows the **last ~20 lines of its real session**. This display
limit describes the running system; the runtime code is not part of this snapshot. This is the
single most convincing surface in the office: it is not a status word, it is the agent's actual
output, read from the same session record the runtime uses. It is also the surface most carefully
redacted before publication (see [SECURITY.md](../SECURITY.md)) because it can contain
task-specific text.
