#!/usr/bin/env python3
"""Tests for scripts/validate.py (standard library only).

Every test builds a small throwaway tree and runs validate.main() against it, so the
checks are exercised end to end (exit code plus reported errors).
"""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate  # noqa: E402

# Assembled at runtime: this file is itself a tracked .py file and must stay clean
# under the validator's own absolute-path rule.
DRIVE_PATH = "C" + ":" + "/" + "Users" + "/" + "operator" + "/" + "notes.txt"
EM_DASH = "\u2014"


class ValidateTestCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name

    def write(self, rel_path: str, content: str) -> str:
        path = os.path.join(self.root, *rel_path.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        return path

    def track_all(self) -> None:
        """Make the tree a git repo so check_publication sees a fixed file list.

        Without git the validator falls back to a directory walk, which is fine too;
        a freshly initialised repo simply removes any dependency on the host layout.
        """
        try:
            subprocess.run(
                ["git", "init", "-q"], cwd=self.root, check=True, capture_output=True
            )
            subprocess.run(
                ["git", "add", "-A"], cwd=self.root, check=True, capture_output=True
            )
        except (OSError, subprocess.CalledProcessError):
            pass

    def run_validate(self) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = validate.main(["--root", self.root])
        return code, out.getvalue()

    def test_clean_tree_passes(self):
        self.write("README.md", "# Demo\n\nA clean line - with a hyphen.\n")
        self.write("docs/guide.md", "[home](../README.md)\n")
        self.write("assets/icon.svg", '<svg xmlns="http://www.w3.org/2000/svg"></svg>\n')
        self.write("examples/metrics.json", '{"a": 1}\n')
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 0, out)
        self.assertIn("OK:", out)

    def test_broken_local_link_fails(self):
        self.write("README.md", "See [the guide](docs/missing.md).\n")
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("broken local link", out)
        self.assertIn("docs/missing.md", out)

    def test_invalid_json_fails(self):
        self.write("examples/metrics.json", '{"a": 1,}\n')
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("JSON invalid", out)

    def test_malformed_svg_fails(self):
        self.write("docs/diagrams/architecture.svg", "<svg><rect></svg>\n")
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("SVG not well-formed", out)

    def test_absolute_path_fails(self):
        self.write("docs/notes.md", f"Local file: {DRIVE_PATH}\n")
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("absolute path", out)

    def test_em_dash_fails(self):
        self.write("docs/notes.md", f"House style {EM_DASH} no em dashes.\n")
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("em dash", out)

    def test_forbidden_file_type_fails(self):
        self.write("data/secret.db", "binary-ish\n")
        self.track_all()

        code, out = self.run_validate()

        self.assertEqual(code, 1)
        self.assertIn("forbidden file type", out)


if __name__ == "__main__":
    unittest.main()
