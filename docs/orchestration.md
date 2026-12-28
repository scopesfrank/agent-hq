🌐 [English](orchestration.md) · [Deutsch](orchestration.de.md) · [Repo home](../README.md)

# Task distribution and orchestration

How a task becomes work, and how a human stays in the loop. The office is the intake surface; the
runtime does the dispatching.

![Orchestration](diagrams/orchestration.svg)

## The task lifecycle

Tasks live on a single global board. A task has a title, an assignee, a status and an event
history. The statuses the office renders are the real dispatcher statuses:

`triage -> to do -> ready -> running -> blocked / review -> done -> archived`

Across the live system on the case-study date: **64 tasks, 136 task runs, 18,104 task events, 131
comments**, on **1 board**, with **8 distinct assignees**.

## The six-step workflow the office models

This is the operating model the office is built around. (The published recording shows the office
in its built-in simulation mode, so it illustrates the surfaces rather than a live run.)

1. **A human gives a task.** Frank types it into the office, or clicks a desk and uses "order to
   &lt;agent&gt;". Either way it becomes a real task.
2. **The Orchestrator routes it.** The task is written with an `assignee` (the agent's profile). The
   dispatcher picks it up for that profile.
3. **The agents change state.** The assigned agent's lease goes active; in the office it sits down
   and its badge flips to *works*; its monitor shows its session. Other agents stay free or pick up
   their own background work.
4. **An agent reviews the result.** A review step (a reviewer profile, or a dedicated review
   status) checks the output against the task.
5. **A human releases.** The task passes a human release gate before the result counts as done.
6. **The finished result is presented.** The task lands in *done*; the office reflects it.

In production, steps 2 to 4 are not narrated over a mock: they are visible as real status changes
driven by the runtime, and step 5 is a real gate.

## How a task is created from the office

Three entry points, all writing real tasks:

- **Direct task.** The board's input field creates a task on the global board, optionally with an
  assignee, via `POST /api/kanban`.
- **Order to an agent.** Clicking an agent (or its chair) opens an "order to &lt;agent&gt;" overlay;
  confirming it creates a task with `assignee = agent.profile` and status `ready`.
- **Ticket from a card.** Clicking an existing card opens a detail view whose "ticket to assignee"
  button creates a follow-up task for the same assignee.

A click triggers the action; a drag rotates the camera. The two do not interfere.

## Dispatch, review and the human gate

- **Dispatch** is the runtime's job. The office only writes the task; it does not run agents.
- **Review** is a first-class step: work can move into a review status or be handed to a reviewer
  profile, so a result is checked before it is accepted.
- **The human release gate** is the last step. Nothing in the office marks work done by itself; a
  human decision closes the loop. This is the same fail-closed philosophy documented in
  [governance.md](governance.md).

## Scheduled automation

Not all work is triggered by a human. **12 scheduled jobs** run on their own schedules
(**402 executions** recorded, of which **363 completed**). The office surfaces them on the
whiteboard and in the daily briefing (open/blocked tasks plus the next three runs), so scheduled
work is visible alongside human-triggered work rather than hidden in a log.

## What the office deliberately does *not* do

- It does not start agents, kill agents, or change their models or permissions.
- It does not mark tasks done on its own; only a human decision does.
- It does not invent tasks to look busy; the board shows the real queue, empty or not.
