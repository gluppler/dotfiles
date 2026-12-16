import hashlib
import json
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[2] / "pkgs" / "niri-projection"


class NiriProjectionPackageTest(unittest.TestCase):
    def test_pinned_bundle_bytes(self) -> None:
        inputs = json.loads((PACKAGE / "inputs.json").read_text("utf-8"))
        files = [PACKAGE / "override.nix", *PACKAGE.glob("*.patch")]
        hashes = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in files}
        self.assertEqual(hashes, inputs["sha256"])
        self.assertEqual(sum(path.stat().st_size for path in files), inputs["source_bytes"])

    def test_local_config_watcher_is_in_the_installed_patch_list(self) -> None:
        source = PACKAGE.parent / "niri-v26.04-local-config-watch.patch"
        override = (PACKAGE / "override.nix").read_text()
        self.assertEqual(override.split().count(f"../{source.name}"), 1)
        watch = json.loads((PACKAGE / "inputs.json").read_text())["config_watcher"]
        self.assertEqual(watch, {
            "name": source.name,
            "source_bytes": source.stat().st_size,
            "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        })

    def test_calendar_dismissal_preserves_focus_on_other_outputs(self) -> None:
        name = "niri-v26.04-calendar-backdrop.patch"
        self.assertIn(f"./{name}", (PACKAGE / "override.nix").read_text().split())
        patch = (PACKAGE / name).read_text()
        shell = (PACKAGE.parents[1] / "config/quickshell/shell.qml").read_text()
        namespace = '"workstation-calendar-backdrop"'
        self.assertIn('ownsCalendar ? "workstation-calendar" : ' + namespace, shell)
        self.assertIn(f"layer.namespace() == {namespace}", patch)
        self.assertEqual(patch.count("self.focus_output_on_press(&output, under.layer.as_ref())"), 3)
