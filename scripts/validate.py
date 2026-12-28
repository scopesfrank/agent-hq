#!/usr/bin/env python3
"""Repo self-check for CI (standard library only).

Checks, on every push/PR:
  1. every *.svg is well-formed XML
  2. every *.json parses
  3. every local link / <img src> in markdown resolves to a file that exists
  4. publication rules from SECURITY.md:
     - no absolute user-home or drive-letter paths
     - no forbidden file types (only the reviewed demo video may be *.mp4)
     - no em dashes in markdown docs (house style uses "-")

Exit 0 = clean. No third-party dependencies.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

# NOTE: only files that live INSIDE this repository are parsed (never untrusted uploads),
# and the parser is used for well-formedness only -- XXE / billion-laughs are not part of
# this repo's threat model. Standard library only, by design (no CI dependencies).
import xml.etree.ElementTree as ET  # noqa: S405

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "__pycache__", "_dispatch", "node_modules"}

# Publication rules (see SECURITY.md). Only the reviewed demo recording may be an *.mp4.
ALLOWED_MEDIA = {"assets/agent-hq-demo.mp4"}
FORBIDDEN_EXTENSIONS = (".db", ".sqlite", ".wav", ".glb", ".safetensors")
TEXT_EXTENSIONS = (
    ".md", ".json", ".py", ".yml", ".yaml", ".svg", ".txt", ".cfg", ".toml", ".ini", ".sh",
)
EM_DASH = "\u2014"
ABS_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_])[A-Za-z]:[\\/]|(?<![A-Za-z0-9_./:])/(?:home|Users|root)/"
)

md_link_re = re.compile(r"\]\(([^)]+)\)")
img_src_re = re.compile(r'<img[^>]*?\bsrc="([^"]+)"')


def walk(root: str):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            yield os.path.join(dp, fn)


def rel(p: str, root: str) -> str:
    return os.path.relpath(p, root).replace("\\", "/")


def is_external(target: str) -> bool:
    return target.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:"))


def check_structure(root: str) -> list[str]:
    """SVG well-formedness, JSON validity and local markdown links."""
    errors: list[str] = []
    for path in walk(root):
        if path.endswith(".svg"):
            try:
                ET.parse(path)
            except Exception as e:  # noqa: BLE001
                errors.append(f"SVG not well-formed: {rel(path, root)}: {e}")
        elif path.endswith(".json"):
            try:
                with open(path, encoding="utf-8") as fh:
                    json.load(fh)
            except Exception as e:  # noqa: BLE001
                errors.append(f"JSON invalid: {rel(path, root)}: {e}")
        elif path.endswith(".md"):
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            targets = md_link_re.findall(text) + img_src_re.findall(text)
            for raw in targets:
                target = raw.split("#", 1)[0].strip().strip("<>").strip()
                if not target or is_external(target):
                    continue
                resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
                if not os.path.exists(resolved):
                    errors.append(f"broken local link in {rel(path, root)}: {raw}")
    return errors


def tracked_files(root: str) -> list[str]:
    """Files under version control; falls back to a directory walk outside git."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=root,
            capture_output=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return [rel(p, root) for p in walk(root)]
    return [p for p in out.decode("utf-8", errors="replace").split("\0") if p]


def check_publication(root: str) -> list[str]:
    """Automated part of the pre-publish checklist in SECURITY.md."""
    errors: list[str] = []
    for name in tracked_files(root):
        path = os.path.join(root, name)
        if not os.path.isfile(path):
            continue
        if name.endswith(".mp4") and name not in ALLOWED_MEDIA:
            errors.append(f"forbidden file type (unreviewed video): {name}")
        if name.endswith(FORBIDDEN_EXTENSIONS):
            errors.append(f"forbidden file type: {name}")
        if not name.endswith(TEXT_EXTENSIONS):
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            content = fh.read()
        for lineno, line in enumerate(content.splitlines(), 1):
            if ABS_PATH_RE.search(line):
                errors.append(f"absolute path in {name}:{lineno}")
            if name.endswith(".md") and EM_DASH in line:
                errors.append(f"em dash in {name}:{lineno}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Repo self-check (structure + publication rules)")
    parser.add_argument("--root", default=ROOT, help="repository root to check (default: this repo)")
    args = parser.parse_args(argv)
    root = os.path.abspath(args.root)

    errors = check_structure(root) + check_publication(root)
    if errors:
        print("Repo self-check FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        "OK: all SVGs well-formed, all JSON valid, all local links resolve, "
        "no absolute paths, no forbidden file types, no em dashes in docs"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
