import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "modules/system/prune-generations.sh"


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

    def test_one_setting_drives_the_boot_menu_and_the_pruning(self) -> None:
        module = (ROOT / "modules/system/generations.nix").read_text("utf-8")
        for token in ("default = 1;", "boot.loader.limine.maxGenerations = keep;",
                      "boot.loader.systemd-boot.configurationLimit = keep;", "./prune-generations.sh"):
            self.assertIn(token, module)
        self.assertIn("./generations.nix", (ROOT / "modules/system/base.nix").read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
