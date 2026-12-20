#!/usr/bin/env python3
"""Unit tests for policy gate: no-comments, compositor, spec, KH, and worktrees."""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_policy


class PolicyGateTests(unittest.TestCase):
    def test_python_nix_shell_rust_comments_and_allowlist(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "tools").mkdir()
            (root / "modules").mkdir()
            (root / "scripts").mkdir()
            (root / "pkgs").mkdir()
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
                '    echo \'\'${escaped}\n'
                '  \'\';\n'
                '}\n',
                encoding="utf-8",
            )
            (root / "scripts" / "ok.sh").write_text(
                "#!/usr/bin/env sh\n"
                "echo $# ${#arr[@]} foo#bar 'literal\\'\n"
                "echo \\#escaped\n",
                encoding="utf-8",
            )
            (root / "pkgs" / "ok.rs").write_text(
                "fn borrow<'a>(x: &'a str) -> &'a str { x }\n",
                encoding="utf-8",
            )
            self.assertEqual(check_policy.check_no_comments(root), [])

            qml = root / "config/quickshell/Shell.qml"
            qml.parent.mkdir(parents=True)
            qml.write_text("Item { /* redundant comment */ }\n", encoding="utf-8")

            (root / "modules" / "bad.nix").write_text("{ /* block comment */ }\n", encoding="utf-8")
            (root / "tools" / "bypass.py").write_text("x = 1  # do not use type: here\n", encoding="utf-8")
            violations = check_policy.check_no_comments(root)
            self.assertEqual(len(violations), 3)
            joined = "\n".join(violations)
            self.assertIn("modules/bad.nix:1", joined)
            self.assertIn("tools/bypass.py:1", joined)
            self.assertIn("config/quickshell/Shell.qml:1", joined)

    def test_quickshell_render_defaults_only_in_the_shell_header(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            shell = root / "config/quickshell/shell.qml"
            shell.parent.mkdir(parents=True)
            header = ("//@ pragma DefaultEnv QSG_ATLAS_WIDTH = 512\n"
                      "//@ pragma DefaultEnv QSG_ATLAS_HEIGHT = 512\n"
                      "//@ pragma DefaultEnv QSG_NO_DEPTH_BUFFER = 1\n"
                      "//@ pragma DefaultEnv QSG_NO_STENCIL_BUFFER = 1\n")
            shell.write_text(header + "import Quickshell\n// redundant\n")
            self.assertEqual(check_policy.check_no_comments(root), [
                "config/quickshell/shell.qml:6: prohibited comment: // redundant",
            ])
            for altered in ("import Quickshell\n" + header, header.replace("HEIGHT", "OTHER"),
                            header.replace("DEPTH", "OTHER"), header.replace("STENCIL", "DEPTH"),
                            header.replace("BUFFER = 1", "BUFFER = 1 // redundant"),
                            header.replace("512", "512 // redundant"), header.replace("DefaultEnv", "Env")):
                shell.write_text(altered)
                self.assertTrue(check_policy.check_no_comments(root))
            shell.write_text("import Quickshell\n")
            shell.with_name("Other.qml").write_text(header)
            self.assertEqual(len(check_policy.check_no_comments(root)), 4)

    def test_lua_comments_skip_strings_and_keep_line_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "config" / "sample.lua"
            source.parent.mkdir()
            source.write_text(
                r"local single = 'it\'s -- quoted'" "\n"
                r'local double = "a \"quote\" -- quoted"' "\n"
                "local short = [[-- quoted]]\n"
                "local long = [==[-- quoted\n"
                "]=] still quoted -- including ' and \"\n"
                "]==] -- trailing comment\n"
                "--[=[\n"
                "]] is not the closer\n"
                "]=]\n"
                "local value = 1 -- another comment\n"
                "-- comment at end of file",
                encoding="utf-8",
            )
            self.assertEqual(check_policy.check_no_comments(root), [
                "config/sample.lua:6: prohibited comment: -- trailing comment",
                "config/sample.lua:7: prohibited block comment",
                "config/sample.lua:10: prohibited comment: -- another comment",
                "config/sample.lua:11: prohibited comment: -- comment at end of file",
            ])

    def test_lua_comment_exceptions_apply_to_each_comment(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "script.lua"
            source.write_text(
                "#!/usr/bin/env -S lua --\n"
                "-- SPDX-License-Identifier: MIT\n"
                "--[[\n"
                "Copyright 2026 Example\n"
                "]] -- after license\n"
                "local value = 1 -- luacheck: ignore 211\n"
                "-- stylua: ignore\n"
                "local other = 2\n"
                "-- prose that mentions SPDX-License-Identifier: MIT\n"
                "-- noqa\n"
                "-- shellcheck disable=SC2000\n"
                "---@diagnostic disable-next-line: undefined-global\n"
                "local path = vim.env.PATH\n"
                "-- stylua: ordinary prose\n"
                "-- stylua: ignore start\n"
                "local vector = { 1, 2 }\n"
                "-- stylua: ignore end\n"
                "--[[selene: disable]]\n",
                encoding="utf-8",
            )
            vendor = root / "library" / "vendor.lua"
            vendor.parent.mkdir()
            vendor.write_text("-- upstream comment\n", encoding="utf-8")
            self.assertEqual(check_policy.check_no_comments(root), [
                "script.lua:5: prohibited comment: -- after license",
                "script.lua:6: prohibited comment: -- luacheck: ignore 211",
                "script.lua:9: prohibited comment: -- prose that mentions SPDX-License-Identifier: MIT",
                "script.lua:10: prohibited comment: -- noqa",
                "script.lua:11: prohibited comment: -- shellcheck disable=SC2000",
                "script.lua:12: prohibited comment: ---@diagnostic disable-next-line: undefined-global",
                "script.lua:14: prohibited comment: -- stylua: ordinary prose",
                "script.lua:18: prohibited block comment",
            ])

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
                "| Compositor | Niri (Hyprland superseded) | D18 |\n",
                encoding="utf-8",
            )
            self.assertEqual(check_policy.check_compositor_compliance(root), [])

            (root / "modules" / "bad.nix").write_text(
                "{ wayland.windowManager.hyprland.enable = true; }\n",
                encoding="utf-8",
            )
            fixture = root / "dev/tests/fixtures/nixos/default.nix"
            fixture.parent.mkdir(parents=True)
            fixture.write_text('{ environment.systemPackages = [ pkgs.hyprland ]; }\n', encoding="utf-8")
            (root / "dev/nixos-checks.nix").write_text("{ pkgs, ... }: pkgs.hyprland\n", encoding="utf-8")
            qml = root / "config/quickshell/Shell.qml"
            qml.parent.mkdir(parents=True)
            qml.write_text('Item { property string compositorName: "hyprland" }\n', encoding="utf-8")
            errs = check_policy.check_compositor_compliance(root)
            self.assertCountEqual([error.split(":")[0] for error in errs], [
                "modules/bad.nix", "dev/tests/fixtures/nixos/default.nix", "dev/nixos-checks.nix",
                "config/quickshell/Shell.qml",
            ])

    def test_compositor_gate_rejects_retired_mangowm_fallback_and_active_files(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            proposal = root / "docs/proposal"
            proposal.mkdir(parents=True)
            (proposal / "compositor-prototype.md").write_text(
                "# Historical MangoWC and Niri prototype evidence\n", encoding="utf-8"
            )
            self.assertEqual(check_policy.check_compositor_compliance(root), [])

            (root / "flake.nix").write_text(
                '{ inputs.mangowm.url = "github:mangowm/mango"; }\n', encoding="utf-8"
            )
            (proposal / "architecture-proposal.md").write_text(
                "| Compositor | Niri, MangoWM emergency fallback | Decision 0018 |\n",
                encoding="utf-8",
            )
            errors = check_policy.check_compositor_compliance(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("flake.nix:1" in error for error in errors))
            self.assertTrue(any("architecture-proposal.md:1" in error for error in errors))

    def test_native_shell_prototype_stays_outside_desktop_deployment(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            prototype = root / "dev/experiments/kh-native-shell"
            prototype.mkdir(parents=True)
            (prototype / "default.nix").write_text('{ pname = "kh-native-shell"; }\n')
            (root / "dev/shells.nix").write_text("pkgs: pkgs.callPackage ./experiments/kh-native-shell { }\n")
            self.assertEqual(check_policy.check_compositor_compliance(root), [])

            (root / "flake.nix").write_text('import ./dev/experiments/kh-native-shell\n')
            (root / "pkgs").mkdir()
            (root / "pkgs/default.nix").write_text('import ../dev/experiments/kh-native-shell\n')
            error = "use Quickshell and the SDDM greeter in desktop deployment"
            self.assertCountEqual(
                check_policy.check_compositor_compliance(root),
                [f"flake.nix:1: {error}", f"pkgs/default.nix:1: {error}"],
            )

    def test_consumer_and_development_flake_inputs_are_checked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            template = root / "templates/workstation/flake.nix"
            template.parent.mkdir(parents=True)
            template.write_text("{ services.hypridle.enable = true; } # activate\n")
            (root / "dev").mkdir()
            (root / "dev/shells.nix").write_text("{ pkgs }: [ pkgs.mangowc ]\n")
            self.assertCountEqual(check_policy.check_compositor_compliance(root), [
                "templates/workstation/flake.nix:1: obsolete Hyprland reference in active code",
                "dev/shells.nix:1: retired MangoWM reference in active code",
            ])
            self.assertEqual(check_policy.check_no_comments(root), [
                "templates/workstation/flake.nix:1: prohibited comment: # activate",
            ])

    def test_spec_drift_unknown_only_and_kingdom_hearts_discovery(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "docs").mkdir()
            (root / "docs" / "CONSTITUTION.md").write_text("# Constitution\n", encoding="utf-8")
            good_sha = hashlib.sha256((root / "docs" / "CONSTITUTION.md").read_bytes()).hexdigest()
            templates = root / "dev/agents"
            templates.mkdir(parents=True)
            for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
                (templates / name).write_text("Follow docs/CONSTITUTION.md.\n", encoding="utf-8")
            (root / ".gitignore").write_text("/kingdom-hearts/\n", encoding="utf-8")
            (root / "kingdom-hearts").mkdir()

            sha, errs = check_policy.check_spec(root, expect_sha256=good_sha)
            self.assertEqual(sha, good_sha)
            self.assertEqual(errs, [])

            local = root / "AGENTS.md"
            local.symlink_to("dev/agents/AGENTS.md")
            self.assertEqual(check_policy.check_spec(root, expect_sha256=good_sha)[1], [])
            local.unlink()
            local.write_text("Stale instructions", encoding="utf-8")
            self.assertIn("AGENTS.md", check_policy.check_spec(root, expect_sha256=good_sha)[1][0])
            local.unlink()
            _, drift_errs = check_policy.check_spec(root, expect_sha256="0" * 64)
            self.assertEqual(len(drift_errs), 1)
            self.assertIn("Specification drift", drift_errs[0])

            self.assertIn("canonical main", check_policy.check_spec(root)[1][0])
            subprocess.run(["git", "init", "-b", "main", str(root)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(root), "add", "docs/CONSTITUTION.md"], check=True)
            subprocess.run(
                ["git", "-C", str(root), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-m", "Constitution"], capture_output=True, check=True,
            )
            self.assertEqual(check_policy.check_spec(root)[1], [])
            (root / "docs" / "CONSTITUTION.md").write_text("stale\n", encoding="utf-8")
            self.assertIn("Specification drift", check_policy.check_spec(root)[1][0])

            bad_only = check_policy.run_policy_checks(root, only={"typo"})
            self.assertFalse(bad_only["ok"])

            kh_path, kh_errs = check_policy.check_kingdom_hearts(root, allow_missing=False)
            self.assertEqual(kh_errs, [])
            self.assertTrue(kh_path.endswith("kingdom-hearts"))

    def test_linked_worktree_kh_discovery_and_worktree_ancestry(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            main_repo = base / "main-repo"
            main_repo.mkdir()
            subprocess.run(["git", "init", "-b", "main", str(main_repo)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(main_repo), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(main_repo), "config", "user.name", "Test"], check=True)
            (main_repo / ".gitignore").write_text("/kingdom-hearts/\n", encoding="utf-8")
            (main_repo / "kingdom-hearts").mkdir()
            subprocess.run(["git", "-C", str(main_repo), "add", ".gitignore"], check=True)
            subprocess.run(["git", "-C", str(main_repo), "commit", "-m", "base"], capture_output=True, check=True)

            wt = base / "wt-agy"
            subprocess.run(["git", "-C", str(main_repo), "worktree", "add", "-b", "agy", str(wt)], capture_output=True, check=True)

            kh_path, kh_errs = check_policy.check_kingdom_hearts(wt, allow_missing=False)
            self.assertEqual(kh_errs, [])
            self.assertEqual(Path(kh_path).resolve(), (main_repo / "kingdom-hearts").resolve())

            _, wt_errs_ok = check_policy.check_worktrees(wt)
            self.assertEqual(wt_errs_ok, [])

            (wt / "new.txt").write_text("unintegrated\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(wt), "add", "new.txt"], check=True)
            subprocess.run(["git", "-C", str(wt), "commit", "-m", "ahead"], capture_output=True, check=True)
            _, wt_errs_bad = check_policy.check_worktrees(wt)
            self.assertEqual(len(wt_errs_bad), 1)
            self.assertIn("unintegrated commit", wt_errs_bad[0])

    def test_tracked_kingdom_hearts_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "init", str(root)], capture_output=True, check=True)
            (root / ".gitignore").write_text("# /kingdom-hearts/\n", encoding="utf-8")
            (root / "kingdom-hearts").mkdir()
            (root / "kingdom-hearts" / "asset.png").write_bytes(b"png")
            subprocess.run(["git", "-C", str(root), "add", "-f", "kingdom-hearts/asset.png"], capture_output=True, check=True)
            _, errs = check_policy.check_kingdom_hearts(root, allow_missing=False)
            self.assertTrue(any(".gitignore must exclude" in e for e in errs))
            self.assertTrue(any("must not be tracked" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
