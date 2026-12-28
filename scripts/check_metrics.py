#!/usr/bin/env python3
"""Keep the operating metrics in the docs in sync with examples/operations-metrics.json.

Reads every metric from examples/operations-metrics.json and compares it against the
matching table row in docs/operations-metrics.md, docs/operations-metrics.de.md,
README.md and README.de.md. Any missing row or differing value exits 1.
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METRICS_JSON = "examples/operations-metrics.json"

# (label in table, dotted key in operations-metrics.json)
EN_MAIN = [
    ("Agents in the fleet (with a desk)", "fleet.agents_with_desk"),
    ("Agent profiles with their own runtime state", "fleet.profiles_with_state"),
    ("Task boards aggregated", "fleet.boards_aggregated"),
    ("Tasks recorded", "tasks.total"),
    ("Task runs", "tasks.runs"),
    ("Task events", "tasks.events"),
    ("Task comments", "tasks.comments"),
    ("Distinct task assignees", "tasks.distinct_assignees"),
    ("Agent sessions recorded", "runtime.sessions"),
    ("Messages exchanged", "runtime.messages"),
    ("Async delegations", "runtime.async_delegations"),
    ("Scheduled jobs", "scheduled.jobs"),
    ("Scheduled executions", "scheduled.executions"),
    ("completed", "scheduled.by_status.completed"),
    ("failed", "scheduled.by_status.failed"),
    ("missed", "scheduled.by_status.missed"),
    ("unknown", "scheduled.by_status.unknown"),
    ("cancelled", "scheduled.by_status.cancelled"),
    ("Cron incidents", "scheduled.incidents"),
    ("First-party lines of code", "code.first_party_total"),
    ("archived", "tasks.by_status.archived"),
    ("First-party total", "code.first_party_total"),
    ("Bridge (`server.mjs`)", "code.server_mjs"),
    ("3D scene (`public/hq3.js`)", "code.scene_hq3_js"),
    ("Camera paths (`public/camerapaths2.js`)", "code.camerapaths2_js"),
    ("Textures (`public/textures2.js`)", "code.textures2_js"),
    ("Lighting (`public/lighting2.js`)", "code.lighting2_js"),
    ("Atmosphere (`public/atmosphere2.js`)", "code.atmosphere2_js"),
    ("Mini-games (`public/games.js`)", "code.games_js"),
    ("Shell (`public/index.html`)", "code.index_html"),
]

DE_MAIN = [
    ("Agenten in der Flotte (mit Schreibtisch)", "fleet.agents_with_desk"),
    ("Agenten-Profile mit eigenem Runtime-Zustand", "fleet.profiles_with_state"),
    ("Aggregierte Aufgaben-Boards", "fleet.boards_aggregated"),
    ("Erfasste Aufgaben", "tasks.total"),
    ("Task-Runs", "tasks.runs"),
    ("Task-Events", "tasks.events"),
    ("Task-Kommentare", "tasks.comments"),
    ("Verschiedene Zuständige", "tasks.distinct_assignees"),
    ("Erfasste Agenten-Sessions", "runtime.sessions"),
    ("Ausgetauschte Nachrichten", "runtime.messages"),
    ("Async-Delegationen", "runtime.async_delegations"),
    ("Geplante Jobs", "scheduled.jobs"),
    ("Geplante Ausführungen", "scheduled.executions"),
    ("abgeschlossen", "scheduled.by_status.completed"),
    ("fehlgeschlagen", "scheduled.by_status.failed"),
    ("verpasst", "scheduled.by_status.missed"),
    ("unbekannt", "scheduled.by_status.unknown"),
    ("abgebrochen", "scheduled.by_status.cancelled"),
    ("Cron-Incidents", "scheduled.incidents"),
    ("Eigenentwickelte Codezeilen", "code.first_party_total"),
    ("archiviert", "tasks.by_status.archived"),
    ("Eigenentwicklung gesamt", "code.first_party_total"),
    ("Bridge (`server.mjs`)", "code.server_mjs"),
    ("3D-Szene (`public/hq3.js`)", "code.scene_hq3_js"),
    ("Kamerapfade (`public/camerapaths2.js`)", "code.camerapaths2_js"),
    ("Texturen (`public/textures2.js`)", "code.textures2_js"),
    ("Licht (`public/lighting2.js`)", "code.lighting2_js"),
    ("Atmosphäre (`public/atmosphere2.js`)", "code.atmosphere2_js"),
    ("Minigames (`public/games.js`)", "code.games_js"),
    ("Shell (`public/index.html`)", "code.index_html"),
]

# README tables carry the headline numbers only.
README_EN = [
    ("Agents in the fleet (with a desk)", "fleet.agents_with_desk"),
    ("Agent profiles with their own runtime state", "fleet.profiles_with_state"),
    ("Task boards aggregated", "fleet.boards_aggregated"),
    ("Tasks recorded", "tasks.total"),
    ("Task runs", "tasks.runs"),
    ("Task events", "tasks.events"),
    ("Agent sessions recorded", "runtime.sessions"),
    ("Messages exchanged", "runtime.messages"),
    ("Scheduled jobs", "scheduled.jobs"),
    ("Scheduled executions", "scheduled.executions"),
    ("First-party lines of code", "code.first_party_total"),
]
README_DE = [
    ("Agenten in der Flotte (mit Schreibtisch)", "fleet.agents_with_desk"),
    ("Agenten-Profile mit eigenem Runtime-Zustand", "fleet.profiles_with_state"),
    ("Aggregierte Aufgaben-Boards", "fleet.boards_aggregated"),
    ("Erfasste Aufgaben", "tasks.total"),
    ("Aufgaben-Läufe", "tasks.runs"),
    ("Aufgaben-Ereignisse", "tasks.events"),
    ("Erfasste Agenten-Sessions", "runtime.sessions"),
    ("Ausgetauschte Nachrichten", "runtime.messages"),
    ("Geplante Jobs", "scheduled.jobs"),
    ("Geplante Ausführungen", "scheduled.executions"),
    ("Eigenentwickelte Codezeilen", "code.first_party_total"),
]

CHECKS = {
    "docs/operations-metrics.md": EN_MAIN,
    "docs/operations-metrics.de.md": DE_MAIN,
    "README.md": README_EN,
    "README.de.md": README_DE,
}

ROW_RE = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")
SEPARATOR_RE = re.compile(r"^:?-{2,}:?$")


def normalize_label(label: str) -> str:
    label = label.replace("**", "").strip()
    label = re.sub(r"^-\s*", "", label)
    return " ".join(label.split()).casefold()


def numeric(value: str) -> str:
    return value.replace("**", "").replace(",", "").replace(".", "").strip()


def parse_table_rows(path: str) -> dict[str, str]:
    rows: dict[str, str] = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            match = ROW_RE.match(line)
            if not match:
                continue
            label, value = match.group(1), match.group(2)
            if SEPARATOR_RE.match(label.strip()) or SEPARATOR_RE.match(value.strip()):
                continue
            rows[normalize_label(label)] = value.strip()
    return rows


def lookup(data: dict, dotted: str):
    cur = data
    for part in dotted.split("."):
        cur = cur[part]
    return cur


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cross-check metrics docs against the JSON source")
    parser.add_argument("--root", default=ROOT, help="repository root (default: this repo)")
    args = parser.parse_args(argv)
    root = os.path.abspath(args.root)

    with open(os.path.join(root, METRICS_JSON), encoding="utf-8") as fh:
        metrics = json.load(fh)

    errors: list[str] = []
    checked_rows = 0
    for rel_path, checks in CHECKS.items():
        path = os.path.join(root, rel_path)
        if not os.path.exists(path):
            errors.append(f"{rel_path}: file not found")
            continue
        rows = parse_table_rows(path)
        for label, key in checks:
            expected = str(lookup(metrics, key))
            actual = rows.get(normalize_label(label))
            if actual is None:
                errors.append(f"{rel_path}: row missing: {label!r}")
            elif numeric(actual) != expected:
                errors.append(
                    f"{rel_path}: {label!r} is {actual!r}, "
                    f"but {METRICS_JSON} says {expected}"
                )
            checked_rows += 1

    if errors:
        print("Metrics check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {checked_rows} metric rows in {len(CHECKS)} files match {METRICS_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
