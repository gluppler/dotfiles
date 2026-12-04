#!/usr/bin/env python3
"""Unit tests for policy gate: no-comments, compositor, spec, and KH discovery."""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_policy


class PolicyGateTests(unittest.TestCase):
    def test_python_and_nix_no_comments_preserves_urls_and_directives(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "tools").mkdir()
            (root / "modules").mkdir()
            (root / "tools" / "ok.py").write_text(
                '#!/usr/bin/env python3\n'
                'URL = "https://example.com/#fragment"\n'
                'def f() -> int:\n'
                '    return 1\n',
                encoding="utf-8",
            )
            (root / "modules" / "ok.nix").write_text(
                '{ pkgs, ... }:\n'
                '{\n'
                '  description = "https://nixos.org/#test";\n'
                '  script = \'\'\n'
                '    echo "# not a nix comment"\n'
                '  \'\';\n'
                '}\n',
                encoding="utf-8",
            )
            self.assertEqual(check_policy.check_no_comments(root), [])

            (root / "tools" / "bad.py").write_text(
                "x = 1  # narration comment\n",
                encoding="utf-8",
            )
            violations = check_policy.check_no_comments(root)
            self.assertEqual(len(violations), 1)
            self.assertIn("tools/bad.py:1", violations[0])

    def test_compositor_gate_rejects_active_hyprland_allows_historical_docs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "modules").mkdir()
            (root / "modules" / "wm.nix").write_text(
                "{ services.niri.enable = true; }\n",
                encoding="utf-8",
            )
            (root / "docs" / "proposal").mkdir(parents=True)
            (root / "docs" / "proposal" / "architecture-proposal.md").write_text(
                "| Compositor | MangoWM or Niri (Hyprland superseded) | D18 |\n",
                encoding="utf-8",
            )
            self.assertEqual(check_policy.check_compositor_compliance(root), [])

            (root / "modules" / "bad.nix").write_text(
                "{ wayland.windowManager.hyprland.enable = true; }\n",
                encoding="utf-8",
            )
            errs = check_policy.check_compositor_compliance(root)
            self.assertEqual(len(errs), 1)
            self.assertIn("modules/bad.nix:1", errs[0])

    def test_spec_drift_and_kingdom_hearts_discovery(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "docs").mkdir()
            (root / "docs" / "CONSTITUTION.md").write_text("# Constitution\n", encoding="utf-8")
            good_sha = hashlib.sha256((root / "docs" / "CONSTITUTION.md").read_bytes()).hexdigest()
            for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
                (root / name).write_text("Follow docs/CONSTITUTION.md.\n", encoding="utf-8")
            (root / ".gitignore").write_text("/kingdom-hearts/\n", encoding="utf-8")
            (root / "kingdom-hearts").mkdir()

            sha, errs = check_policy.check_spec(root, expect_sha256=good_sha)
            self.assertEqual(sha, good_sha)
            self.assertEqual(errs, [])

            _, drift_errs = check_policy.check_spec(root, expect_sha256="0" * 64)
            self.assertEqual(len(drift_errs), 1)
            self.assertIn("Specification drift", drift_errs[0])

            kh_path, kh_errs = check_policy.check_kingdom_hearts(root, allow_missing=False)
            self.assertEqual(kh_errs, [])
            self.assertTrue(kh_path.endswith("kingdom-hearts"))

    def test_tracked_kingdom_hearts_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "init", str(root)], capture_output=True, check=True)
            (root / ".gitignore").write_text("/kingdom-hearts/\n", encoding="utf-8")
            (root / "kingdom-hearts").mkdir()
            (root / "kingdom-hearts" / "asset.png").write_bytes(b"png")
            subprocess.run(["git", "-C", str(root), "add", "-f", "kingdom-hearts/asset.png"], capture_output=True, check=True)
            _, errs = check_policy.check_kingdom_hearts(root, allow_missing=False)
            self.assertTrue(any("must not be tracked" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
