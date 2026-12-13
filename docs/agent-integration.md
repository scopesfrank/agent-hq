🌐 [English](agent-integration.md) · [Deutsch](agent-integration.de.md) · [Repo home](../README.md)

# Agent integration

How a fleet of independent agents becomes a single scene. Each agent is a real, separately
configured runtime profile; the office is a view over that fleet, not a wrapper around a single
model.

## The fleet

The fleet is declared in one file (kept private in the product repo). Each entry defines a name,
a role, a model, a color, a desk position, a persona and - crucially - the **profile** it maps
to. The office reads this file at startup.

| Agent | Role | Model family | Profile |
|---|---|---|---|
| Oktopus | Routing & coordination | DeepSeek Flash | default |
| Ask GPT | Text & second opinion | GPT-class | gpt |
| Socialmedia | Video & audio | DeepSeek Flash | frankscopes |
| Compliance | Review & rules | DeepSeek Flash | compliance-nerd |
| Blender Pro | 3D & Blender | DeepSeek Flash | blender-nerd |
| WhatsApp Anrufe | WhatsApp calls | DeepSeek Flash | wacall |
| Debuggy (GLM) | Debug & analysis | GLM Flash | debuggy |
| Senior Fullstack | Development | DeepSeek Flash | seniorfullstack |
| Ui/Ux Pro | Design & UX | DeepSeek Flash | ui-ux-genius |
| Reviewer | Editing & review | DeepSeek Flash | reviewer |

Ten agents appear in the office, each with a physical desk. The runtime carries ten profiles with
their own state, so the metrics count ten as well. The names above are the operator-assigned
display titles; the office maps each one to a real runtime profile.

![Agents at their desks](../assets/hq-agents.png)

## What "integration" means here

An agent is not re-implemented inside the console. The console binds to the agent's existing
runtime in three ways:

1. **Identity.** The `profile` field points at a real runtime profile. Everything the console
   reads about that agent (sessions, leases, delegations) comes from that profile's `state.db`.
2. **Voice (chat).** `POST /api/chat` forwards a turn to the agent's configured model. The agent
   answers as itself - its persona and its model - through the same key resolution the runtime
   uses. The key never crosses to the browser.
3. **Work (tasks).** A task created from the office is written with `assignee = agent.profile`
   into the task board, which is exactly the field the real dispatcher uses to route work. So an
   "order" given in the 3D room is a genuine dispatch, not a simulation.

## Why this matters

The hard part of a multi-agent system is not making one agent smart; it is keeping many agents
accountable. Binding the console to real profiles means the console shows *detected activity* - a
real turn lease - rather than an agent's self-report. An agent cannot *claim* to be working; the
lease either exists or it does not. The honest limit: a still-valid lease proves a turn is running,
not that it is making useful progress, so the office is a truthful activity view, not a progress
guarantee.

## Personas and routing

Each profile carries its own persona (a system prompt) and its own model. The office does not
override either. This is a governance property as much as a technical one: the console has no
code path that can change an agent's model or provider. Those are operator-only changes, made
outside the console (see [governance.md](governance.md)).

## Model notes

Models are named at the family level here on purpose. The exact model ids are configuration, not
architecture, and they change over time. What is architectural is the shape: a **cheap fast model
for the bulk of the fleet** and a **stronger model for the editing role**, resolved per profile
from configuration rather than hard-coded.
