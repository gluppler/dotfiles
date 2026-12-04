import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_MODULES = {
    "flake-entrypoint",
    "theme-kingdom-hearts",
    "system-base",
    "system-vpn",
    "host-vm",
    "home-shell",
    "home-quickshell",
    "compositor-niri",
}

CANONICAL_HEX = (
    "#10182b",
    "#18233c",
    "#202d4a",
    "#263553",
    "#334b78",
    "#f3f1e8",
    "#fff5cd",
    "#f4cf70",
    "#c5a659",
    "#76b5ed",
)

ADAPTER_PROPERTIES = (
    "compositorName",
    "activeWorkspace",
    "workspaces",
    "focusedWindowTitle",
    "windows",
    "driveGauge",
    "commandMenuOpen",
    "lockOnTargetId",
)

ADAPTER_METHODS = (
    "focusWorkspace",
    "focusWindow",
    "spawnCommand",
    "toggleCommandMenu",
    "cycleTarget",
)


class PrototypeModulesTests(unittest.TestCase):
    def test_manifest_registers_all_phase5_modules_under_cap(self) -> None:
        manifest = json.loads((ROOT / "docs/engineering/functional-modules.json").read_text("utf-8"))
        by_id = {m["id"]: m for m in manifest["modules"]}
        for mod_id in REQUIRED_MODULES:
            self.assertIn(mod_id, by_id)
            total_bytes = 0
            for rel in by_id[mod_id]["source"]:
                path = ROOT / rel
                self.assertTrue(path.is_file(), f"missing source file: {rel}")
                total_bytes += path.stat().st_size
            self.assertLessEqual(total_bytes, 65536, f"{mod_id} exceeds 65,536 B")

    def test_palette_and_no_hardcoded_qml_hex(self) -> None:
        palette_src = (ROOT / "theme/kingdom-hearts/palette.nix").read_text("utf-8")
        for color in CANONICAL_HEX:
            self.assertIn(color, palette_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in list((ROOT / "modules/home/quickshell").glob("*.qml")) + list(
            (ROOT / "modules/home/compositor").rglob("*.qml")
        ):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")

    def test_compositor_adapters_match_contract(self) -> None:
        for comp in ("niri",):
            src = (ROOT / f"modules/home/compositor/{comp}/Adapter.qml").read_text("utf-8")
            self.assertIn(f'compositorName: "{comp}"', src)
            for prop in ADAPTER_PROPERTIES:
                self.assertRegex(src, rf"\bproperty\s+\S+\s+{prop}:")
            for method in ADAPTER_METHODS:
                self.assertRegex(src, rf"\bfunction\s+{method}\s*\(")

    def test_quickshell_ipc_and_flake_configurations(self) -> None:
        shell_src = (ROOT / "modules/home/quickshell/shell.qml").read_text("utf-8")
        self.assertIn("IpcHandler", shell_src)
        self.assertIn('target: "commandMenu"', shell_src)
        self.assertIn("function toggle", shell_src)

        flake_src = (ROOT / "flake.nix").read_text("utf-8")
        self.assertIn("vm-niri", flake_src)
        self.assertIn("niri", flake_src)
        self.assertIn("nixos", flake_src)
        self.assertNotIn("mangowm", flake_src.lower())
        self.assertNotIn("hypr", flake_src.lower())

    def test_prototype_inputs_follow_the_same_locked_nixpkgs(self) -> None:
        lock = json.loads((ROOT / "flake.lock").read_text("utf-8"))
        root_inputs = lock["nodes"][lock["root"]]["inputs"]
        self.assertIn("rev", lock["nodes"][root_inputs["nixpkgs"]]["locked"])
        for name in ("home-manager", "quickshell"):
            node = lock["nodes"][root_inputs[name]]
            self.assertEqual(node["inputs"]["nixpkgs"], ["nixpkgs"])

    def test_vpn_module_alternatives_and_base_import(self) -> None:
        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        self.assertIn("./vpn.nix", base_src)

        vpn_src = (ROOT / "modules/system/vpn.nix").read_text("utf-8")
        for token in (
            "networking.vpnAlternatives",
            "wireguard",
            "tailscale",
            "openvpn",
            "autostart = false",
            "update-systemd-resolved",
            "vpn-switch",
        ):
            self.assertIn(token, vpn_src)
        self.assertNotIn("kh-vpn", vpn_src)
        self.assertNotIn("BEGIN PRIVATE KEY", vpn_src)


if __name__ == "__main__":
    unittest.main()
