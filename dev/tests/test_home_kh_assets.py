import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeKhAssetsTests(unittest.TestCase):
    def test_kh_assets_stages_without_hardcoded_host_paths(self) -> None:
        src = (ROOT / "theme/kingdom-hearts/assets.nix").read_text("utf-8")
        for token in (
            "workstation.khAssets",
            "default = null;",
            "kh-stage-assets",
            "Kingdom Hearts ReCollection",
            "service-login.wav",
            "dialog-information.wav",
            "button-pressed.wav",
            "active.jpg",
            "openMonoDir",
        ):
            self.assertIn(token, src)
        self.assertNotIn("/Users/", src)


if __name__ == "__main__":
    unittest.main()
