#!/usr/bin/env python3
"""Exercise the public checker with Git-tracked synthetic text artifacts."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


sys.dont_write_bytecode = True
CHECKER_PATH = Path(__file__).with_name("check-publication-boundary.py")
SPEC = importlib.util.spec_from_file_location("publication_boundary", CHECKER_PATH)
assert SPEC is not None and SPEC.loader is not None
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class PublicationBoundaryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.readme = self.root / "README.md"
        self.readme.write_text("Synthetic public workflow documentation.\n", encoding="utf-8")
        self.git("init", "--quiet")
        self.git("add", "README.md")

    def git(self, *arguments: str) -> None:
        subprocess.run(
            ["git", *arguments], cwd=self.root, check=True, capture_output=True, text=True
        )

    def run_checker(self, content: str) -> tuple[int, str]:
        self.readme.write_text(content + "\n", encoding="utf-8")
        output = io.StringIO()
        with patch.object(CHECKER, "ROOT", self.root), contextlib.redirect_stdout(output):
            result = CHECKER.main()
        return result, output.getvalue()

    def assert_rejected(self, content: str, label: str) -> None:
        result, output = self.run_checker(content)
        self.assertEqual(result, 1, output)
        self.assertIn(f"{label} found in README.md", output)

    def assert_accepted(self, content: str) -> None:
        result, output = self.run_checker(content)
        self.assertEqual(result, 0, output)
        self.assertIn("PASS:", output)

    def test_rejects_ordinary_and_mixed_windows_home_paths(self) -> None:
        backslash = chr(92)
        components = ("C:", "Users", "public-example", "file.txt")
        paths = (
            backslash.join(components),
            "/".join(components),
            "C:" + backslash + "Users/public-example" + backslash + "file.txt",
        )
        for path in paths:
            self.assert_rejected(path, "Windows home path")

    def test_rejects_escaped_windows_home_paths(self) -> None:
        path = (chr(92) * 2).join(("C:", "Users", "public-example", "file.txt"))
        self.assert_rejected(path, "Windows home path")

    def test_rejects_macos_home_paths(self) -> None:
        path = "/" + "/".join(("Users", "public-example", "file.txt"))
        self.assert_rejected(path, "macOS home path")

    def test_rejects_linux_home_paths(self) -> None:
        path = "/" + "/".join(("home", "public-example", "file.txt"))
        for content in (
            path,
            "Local file: `" + path + "`",
            'File: "' + path + '"',
            "SOURCE=" + path,
            "file:" + path,
        ):
            self.assert_rejected(content, "Linux home path")

    def test_accepts_home_placeholders(self) -> None:
        placeholders = (
            "${HOME}/file.txt",
            "%USERPROFILE%" + chr(92) + "file.txt",
            "/" + "/".join(("home", "<user>", "file.txt")),
            chr(92).join(("C:", "Users", "<user>", "file.txt")),
        )
        for placeholder in placeholders:
            self.assert_accepted(placeholder)

    def test_accepts_public_urls(self) -> None:
        for url in (
            "https://example.com/home/public-guide/intro",
            "https://example.com/docs/home/public-guide/intro",
            "[Public guide](https://example.com/home/public-guide/intro)",
        ):
            self.assert_accepted(url)

    def test_rejects_generated_bytecode_cache(self) -> None:
        cache = self.root / "scripts" / "__pycache__"
        cache.mkdir(parents=True)
        for name in ("synthetic.cpython-314.pyc", "synthetic.txt"):
            artifact = cache / name
            artifact.write_bytes(b"Synthetic generated-cache fixture.\n")
            relative = artifact.relative_to(self.root).as_posix()
            self.git("add", relative)
            result, output = self.run_checker("Synthetic public workflow documentation.")
            self.assertEqual(result, 1, output)
            self.assertIn(f"blocked path category in {relative}: __pycache__", output)

    def test_rejects_standalone_bytecode(self) -> None:
        scripts = self.root / "scripts"
        scripts.mkdir()
        for suffix in (".pyc", ".pyo"):
            artifact = scripts / ("standalone" + suffix)
            artifact.write_bytes(b"Synthetic bytecode fixture.\n")
            relative = artifact.relative_to(self.root).as_posix()
            self.git("add", relative)
            result, output = self.run_checker("Synthetic public workflow documentation.")
            self.assertEqual(result, 1, output)
            self.assertIn(f"blocked artifact type: {relative}", output)

    def test_checker_and_regression_sources_are_public_safe(self) -> None:
        scripts = self.root / "scripts"
        scripts.mkdir()
        for source in (CHECKER_PATH, Path(__file__)):
            (scripts / source.name).write_bytes(source.read_bytes())
        self.git("add", "scripts")
        self.assert_accepted("Synthetic public workflow documentation.")


if __name__ == "__main__":
    unittest.main()
