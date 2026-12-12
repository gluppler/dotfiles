import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemVpnTests(unittest.TestCase):
    def run_switch(self, *args, active_target=False, load="loaded", listing=0,
                   lock=0, start=0, connect=0, stop_target=0, signal=""):
        source = (ROOT / "modules/system/vpn.nix").read_text("utf-8")
        script = source.split('writeShellScriptBin "vpn-switch" \'\'', 1)[1].split("\n  '';", 1)[0]
        script = (
            script.replace("''${", "${")
            .replace("${cfg.wireguard.interface}", "wg0")
            .replace("${cfg.openvpn.profileName}", "fallback")
            .replace("${pkgs.util-linux}/bin/flock", "flock")
        )
        listed_units = "wg-quick-wg0.service openvpn-fallback.service"
        if active_target:
            listed_units += " tailscaled.service"
        mocks = f"""
id() {{ printf '0\n'; }}
flock() {{ return {lock}; }}
tailscale() {{
  printf 'tailscale %s\n' "$*"
  if [ -n "{signal}" ]; then kill -s "{signal}" "$BASHPID"; fi
  return {connect}
}}
systemctl() {{
  case "$1" in
    show) printf '%s\n' {load}; return 0 ;;
    list-units)
      [[ " $* " == *" --legend=no "* && " $* " == *" --plain "* ]] || return 64
      printf '%s\n' {listed_units}
      return {listing} ;;
  esac
  printf '%s\n' "$*"
  case "$*" in
    'start tailscaled.service') return {start} ;;
    'stop tailscaled.service') return {stop_target} ;;
  esac
}}
"""
        with tempfile.TemporaryDirectory() as scratch:
            test_script = script.replace("/run/vpn-switch.lock", str(Path(scratch) / "vpn-switch.lock"))
            return subprocess.run(["bash", "-s", "--", *args], input=mocks + test_script,
                                  text=True, capture_output=True, timeout=10)

    def test_default_vpn_connects_after_checking_competing_services(self) -> None:
        connect_actions = ["stop wg-quick-wg0.service", "stop openvpn-fallback.service",
                           "start tailscaled.service", "tailscale up"]
        for label, options, actions in (
            ("success", {}, connect_actions),
            ("list failed", {"listing": 1}, []),
            ("missing target", {"load": "not-found"}, []),
            ("switch in progress", {"lock": 1}, []),
        ):
            with self.subTest(label=label):
                result = self.run_switch("on", **options)
                self.assertEqual(result.stdout.splitlines(), actions)
                self.assertEqual(result.returncode, int(bool(options)), result.stderr)

    def test_failed_vpn_switch_restores_previously_running_tunnels(self) -> None:
        connect_actions = ["stop wg-quick-wg0.service", "stop openvpn-fallback.service",
                           "start tailscaled.service", "tailscale up"]
        stop = ["stop tailscaled.service"]
        restore = ["start wg-quick-wg0.service openvpn-fallback.service"]
        for label, options, actions, code in (
            ("connect failure", {"connect": 3}, connect_actions + stop + restore, 3),
            ("existing target", {"connect": 3, "active_target": True}, connect_actions + restore, 3),
            ("start failure", {"start": 4}, connect_actions[:-1] + stop + restore, 4),
            ("termination", {"signal": "TERM"}, connect_actions + stop + restore, 143),
            ("closed terminal", {"signal": "HUP"}, connect_actions + stop + restore, 129),
            ("unsafe to restore", {"connect": 3, "stop_target": 7}, connect_actions + stop, 3),
        ):
            with self.subTest(label=label):
                result = self.run_switch("on", **options)
                self.assertEqual(result.stdout.splitlines(), actions)
                self.assertEqual(result.returncode, code, result.stderr)
                if label == "unsafe to restore":
                    self.assertIn("Cannot restore the previous VPN", result.stderr)

    def test_explicit_alternatives_and_status_preserve_the_cli(self) -> None:
        for args, actions in (
            (("wireguard",), ["stop openvpn-fallback.service", "start wg-quick-wg0.service"]),
            (("openvpn",), ["stop wg-quick-wg0.service", "start openvpn-fallback.service"]),
            (("off",), ["stop wg-quick-wg0.service", "stop openvpn-fallback.service"]),
            ((), ["wg-quick-wg0.service", "openvpn-fallback.service"]),
        ):
            with self.subTest(args=args):
                result = self.run_switch(*args)
                self.assertEqual(result.stdout.splitlines(), actions)
                self.assertEqual(result.returncode, 0, result.stderr)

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
