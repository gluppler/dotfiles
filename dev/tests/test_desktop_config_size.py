import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class DesktopConfigSizeTests(unittest.TestCase):
    def test_counts_deployed_symlink_targets_and_rejects_incomplete_accounting(self):
        bash = shutil.which("bash")
        if not bash or subprocess.run([bash, "-c", "(( BASH_VERSINFO[0] >= 4 ))"]).returncode:
            self.skipTest("requires Bash 4+")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            deployed = root / "home-files" / ".config"
            payload = root / "payload"
            payload.write_bytes(b"x")
            files = [f"quickshell/{path.name}" for path in (ROOT / "config/quickshell").glob("*.qml")]
            files += [
                "quickshell/Adapter.qml",
                "quickshell/palette.json",
                "niri/config.kdl",
                "swaylock/config",
                "systemd/user/polkit-agent.service",
                "systemd/user/swayidle.service",
                "systemd/user/swaylock.service",
            ]
            for file in files:
                path = deployed / file
                path.parent.mkdir(parents=True, exist_ok=True)
                path.symlink_to(payload)
            larger_payload = root / "larger-payload"
            workspace = deployed / "quickshell/WorkspaceStatus.qml"
            workspace.unlink()
            workspace.symlink_to(larger_payload)
            command = [bash, str(ROOT / "dev/desktop-config-size.sh"), str(deployed)]

            larger_payload.write_bytes(b"x" * 65534)
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("quickshell-workspace-chrome\t65536\ttotal\n", result.stdout)
            self.assertIn("quickshell-pause\t1\ttotal\n", result.stdout)

            larger_payload.write_bytes(b"x" * 65535)
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("quickshell-workspace-chrome deployment uses 65537 bytes", result.stderr)

            unclassified = deployed / "quickshell/Unclassified.qml"
            unclassified.symlink_to(payload)
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Unclassified desktop configuration file: quickshell/Unclassified.qml", result.stderr)

            unclassified.unlink()
            (deployed / "swaylock/config").unlink()
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing or empty desktop configuration file: swaylock/config", result.stderr)
