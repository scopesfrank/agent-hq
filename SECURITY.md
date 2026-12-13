🌐 [English](SECURITY.md) · [Deutsch](SECURITY.de.md)

# Security and redaction policy

Agent HQ is published as a **sanitized technical case study**. The productive source stays
private. This page states exactly what is excluded and how the published artefacts are checked.

## Two categories of published content

This repository publishes two clearly separate kinds of content:

1. **Aggregates** (the operating metrics): counts and status distributions only - no task titles,
   bodies, session text, paths or identifiers. See [operations-metrics.md](docs/operations-metrics.md).
2. **Approved demo content** (the demo recording and screenshots): reviewed individually against the
   redaction policy below. It may show agent identity and state and the operator's own, reviewed
   project task titles.

## What is deliberately not in this repository

- **Product source code.** The Node bridge, the Three.js scene, the mini-games and the agent
  configuration are not published. This repository contains documentation, diagrams and sanitized
  assets only.
- **Secrets.** No API keys, tokens, `.env` files or credentials of any kind. The model key is
  resolved server-side in the product and never crosses to the browser.
- **Operator and absolute paths.** No local filesystem paths, no user-home paths, no machine
  names.
- **Session and channel identifiers.** No session ids, no channel ids, no message content, no model
  prompts or outputs.
- **Personal data.** No personal notes, no contact data, no names of third parties.
- **Raw data.** No database dumps, no task bodies, no logs. Metrics are aggregate counts only (see
  [operations-metrics.md](docs/operations-metrics.md)).

## Redaction of the demo recording

The screen recording and screenshots would, unedited, show surfaces that can carry task-specific
text: the session monitor (last lines of a real session), the Thought Board, the Kanban cards and
the chat. Before any recording is published:

1. Any board, monitor or overlay that shows **personal notes, third-party data, local file paths,
   credentials, session content or channel/session identifiers** is redacted (covered or blurred);
   these categories are never published.
2. Surfaces showing **agent identity and state** (name, role, badge, position) are shown
   unredacted; the operator's own project task titles may be shown only after review.
3. The recording is reviewed frame by frame against this policy before publication.

The current recording and screenshots were reviewed against this policy and explicitly approved
by the operator (2026-12-13). They show the operator's own system only - no personal notes,
third-party data, file paths, credentials or session content are visible.

The screenshots in `assets/` are checked against the same rules.

## Pre-publish scan

Before any public push, the working tree is scanned (read-only) for:

- secret patterns (API keys, tokens, private keys),
- absolute paths (user-home and drive-letter paths),
- channel and session identifier patterns,
- forbidden file types (`*.mp4` other than the reviewed demo, `*.db`, `*.wav`, `*.safetensors`,
  `*.glb`),
- em dashes in docs (house style uses "-").

`git ls-files` is checked to contain only expected types. Only if the scan is clean does the
repository go public.

## Reporting

This is a documentation repository with no running code. If you find something that looks like it
should not be public, open an issue or contact the maintainer.
