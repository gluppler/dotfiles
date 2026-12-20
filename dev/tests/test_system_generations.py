import os
import re
import shlex
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "modules/system/prune-generations.sh"
GUIDE = (ROOT / "docs/guides/maintenance-and-recovery.md").read_text("utf-8")


class SystemGenerationsTests(unittest.TestCase):
    def prune(self, activated: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("new", "old"):
                (root / name).mkdir()
            (root / "profile").symlink_to(root / "new")
            log = root / "log"
            fake = root / "nix-env"
            fake.write_text(f'#!/bin/sh\nprintf "%s\\n" "$*" >> "{log}"\n')
            fake.chmod(0o755)
            subprocess.run(["bash", "-c", f'source "{SCRIPT}"'], check=True, env={
                "systemProfile": str(root / "profile"), "systemConfig": str(root / activated),
                "keep": "1", "nixEnv": str(fake), "PATH": os.environ["PATH"]})
            lines = log.read_text().splitlines() if log.exists() else []
            return [line.replace(str(root), "<root>") for line in lines]

    def test_switching_keeps_only_the_newest_generation(self) -> None:
        self.assertEqual(self.prune("new"), ["--profile <root>/profile --delete-generations +1"])

    def test_testing_a_system_that_is_not_the_profile_deletes_nothing(self) -> None:
        self.assertEqual(self.prune("old"), [])

    def test_documented_rollback_uses_the_installed_tool_and_workstation_flake(self) -> None:
        commands = re.findall(r"^\s*(?:sudo )?(nixos-rebuild .+--rollback\b.*)$", GUIDE, re.MULTILINE)
        actions = set()
        for command in commands:
            args = shlex.split(command)
            self.assertIn("--no-reexec", args)
            self.assertIn("--flake", args)
            self.assertEqual(args[args.index("--flake") + 1], ".#workstation")
            actions.add(args[1])
        self.assertEqual(actions, {"boot", "switch"})

    def test_live_usb_can_boot_the_saved_profile_without_switching_the_session(self) -> None:
        recovery = GUIDE.split("## 3. ", 1)[1].split("## 4. ", 1)[0]
        lines = re.findall(r"^\s*(?:sudo )?(nixos-rebuild .+)$", recovery, re.MULTILINE)
        commands = [shlex.split(line) for line in lines]
        self.assertIn(["nixos-rebuild", "boot", "--store-path", ".update.pending/profile.before"], commands)
        self.assertTrue(all(args[1] == "boot" for args in commands))
        backup, = (args for args in commands if "--flake" in args)
        self.assertIn("--no-update-lock-file", backup)
        path, target = backup[backup.index("--flake") + 1].split("#")
        self.assertEqual(target, "workstation")
        self.assertTrue(Path(path).is_absolute(), path)
        self.assertFalse(Path(path).is_relative_to("/etc/nixos-workstation"), path)

    def test_one_setting_drives_the_boot_menu_and_the_pruning(self) -> None:
        module = (ROOT / "modules/system/generations.nix").read_text("utf-8")
        for token in ("default = 1;", "boot.loader.limine.maxGenerations = keep;",
                      "boot.loader.systemd-boot.configurationLimit = keep;", "./prune-generations.sh"):
            self.assertIn(token, module)
        self.assertIn("./generations.nix", (ROOT / "modules/system/base.nix").read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
