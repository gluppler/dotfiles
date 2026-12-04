import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SystemVpnTests(unittest.TestCase):
    def test_vpn_module_alternatives_and_no_secrets(self) -> None:
        src = (ROOT / "modules/system/vpn.nix").read_text("utf-8")
        for token in (
            "networking.vpnAlternatives",
            "wireguard",
            "tailscale",
            "openvpn",
            "autostart = false",
            "script-security 2",
            "update-systemd-resolved",
            "vpn-switch",
            "list-units",
        ):
            self.assertIn(token, src)
        self.assertNotIn("kh-vpn", src)
        self.assertNotIn("BEGIN PRIVATE KEY", src)


if __name__ == "__main__":
    unittest.main()
