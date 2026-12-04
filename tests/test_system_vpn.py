import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SystemVpnTests(unittest.TestCase):
    def test_vpn_module_alternatives_and_no_secrets(self) -> None:
        src = (ROOT / "modules/system/vpn.nix").read_text("utf-8")
        for token in (
            "wireguard",
            "tailscale",
            "openvpn",
            "autostart = false",
            "update-systemd-resolved",
            "kh-vpn",
        ):
            self.assertIn(token, src)
        self.assertNotIn("BEGIN PRIVATE KEY", src)


if __name__ == "__main__":
    unittest.main()
