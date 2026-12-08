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
