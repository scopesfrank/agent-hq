# Changelog

All notable changes to this case study are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed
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
