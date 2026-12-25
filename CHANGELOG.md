# Changelog

All notable changes to this case study are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Fixed
- **Demo description corrected.** The recording shows an interactive walkthrough through Agent HQ in its built-in **simulation mode**, not a live end-to-end workflow; the same surfaces are synchronized with the real fleet in production. Updated README and orchestration (EN/DE).
- **Status-reliability claim softened.** The office shows *detected activity* (a live turn lease), not proof of useful progress: a valid lease can persist without meaningful progress. Updated README, ADR-2, agent-integration and event-status-sync (EN/DE).
- **Two published categories made explicit.** SECURITY and operations-metrics now separate *aggregates* (counts only, no titles/session text/paths/ids) from *approved demo content* (the recording and screenshots, individually reviewed, may show the operator's own project task titles).
- Corrected the "control plane" framing: the scene is a **bounded control surface** (create / assign / delegate tasks, follow-up tickets, status moves, chat turns, brainstorm), not a pure mirror. The bridge's write set is now described as a small explicit set (create task, status move, brainstorm result, office memory) instead of "two writes". Applied in README, governance, architecture and ADR-5 (EN/DE).

### Changed
- Measured scope refreshed to the **2026-12-13** snapshot: 10 agents with a desk, 64 tasks, 136 task runs, 18,104 task events, 1,407 sessions, 129,092 messages, 12 scheduled jobs, 402 executions, 5,993 first-party lines of code.
- Consolidated the task-board model to a **single global board** (was: a global board plus per-project boards); `docs/adr/decisions.md` ADR-7 updated, and the code-size / status-distribution tables follow the one-board read.
- Fleet table (`docs/agent-integration.md` + DE) now lists all ten agents with their operator display names.
- Fleet description corrected (`docs/agent-integration.md` + DE): the fleet is no longer described as declared in one file but as read from the runtime profiles (display name from `profile.yaml`, model from `model.default` in the profile `config.yaml` taking precedence over the overlay, `bots.json` only as an overlay, two legacy profiles skipped, reload every 60 s). The fleet table now lists nine agents (the profile for WhatsApp calls removed); the dated 2026-12-13 metrics snapshot stays as a count of ten profiles.
- Fleet table extended with the **Previewer** agent (`previewer`, model family DeepSeek Flash, role pre-review of all content): ten agents stand in the office as of 2026-12-25. The dated 2026-12-13 metrics snapshot stays a count of ten profiles and covered the profile for WhatsApp calls, which was removed earlier; `previewer` joined on 2026-12-25. Updated `docs/agent-integration.md` and `docs/agent-integration.de.md`.
- Replaced the demo recording with a new, web-optimized capture (`assets/agent-hq-demo.mp4`, ~6 MB); the README now embeds a short inline preview.
- Renamed the project from "Hermes HQ" to "Agent HQ" (repository `hermes-hq` -> `agent-hq`, demo asset `hermes-hq-demo.mp4` -> `agent-hq-demo.mp4`, all references updated).
- Renamed the in-office panel "thought console" / "Gedanken-Console" to **Thought Board** (docs, diagrams, security policy).
- Architecture docs: the presentation layer now documents the local GLB furniture (10 models, created in Blender, procedural geometry only as fallback) and the measured 21 collision boxes (was 15).
- Refreshed the office screenshots (`hq-office`, `hq-agents`, `hq-desks`) to the current scene: GLB furniture, south desk row, sofa at the west wall.

## [1.0.0] - 2026-12-12

### Added
- English and German README with a demo section and measured scope.
- `docs/architecture.md` (+ DE): three-layer system, the bridge API, data flow.
- `docs/agent-integration.md` (+ DE): the fleet, profile binding, chat and task wiring.
- `docs/event-status-sync.md` (+ DE): derived state, the polling loop, freshness and failure.
- `docs/orchestration.md` (+ DE): task lifecycle, the six-step workflow, the human release gate.
- `docs/governance.md` (+ DE): control points, fail-closed gates, EU AI Act alignment, privacy.
- `docs/adr/decisions.md` (+ DE): seven architecture decisions.
- `docs/operations-metrics.md` (+ DE): anonymized aggregates and the exact method.
- Architecture, data-flow, orchestration and governance diagrams (SVG).
- `SECURITY.md` (+ DE): what is excluded and the redaction policy.
- docs-CI (structure validation + secret scan) with a repo-specific workflow name.
