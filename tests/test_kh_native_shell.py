import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_kh_mockups


class KhNativeShellTests(unittest.TestCase):
    def test_c_core_and_software_renderer_compile_and_pass(self) -> None:
        cc = shutil.which("cc")
        if not cc:
            self.skipTest("C compiler not installed")
        pkg_dir = ROOT / "pkgs/kh-native-shell"
        palette = build_kh_mockups.parse_palette(ROOT / "theme/kingdom-hearts/palette.nix")
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            pal_json = td_path / "palette.json"
            pal_json.write_text(json.dumps(palette), encoding="utf-8")
            bin_path = td_path / "test_kh_native"
            compile_proc = subprocess.run(
                [
                    cc,
                    "-std=c11",
                    "-O2",
                    "-Wall",
                    "-Wextra",
                    "-Werror",
                    f"-I{pkg_dir}",
                    str(pkg_dir / "kh_core.c"),
                    str(pkg_dir / "kh_render.c"),
                    str(pkg_dir / "test_kh_native.c"),
                    "-lm",
                    "-o",
                    str(bin_path),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(compile_proc.returncode, 0, compile_proc.stderr)
            ctl_bin = td_path / "kh-shell-ctl"
            ctl_proc = subprocess.run(
                [cc, "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", str(pkg_dir / "kh_ctl.c"), "-o", str(ctl_bin)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(ctl_proc.returncode, 0, ctl_proc.stderr)
            run_proc = subprocess.run(
                [str(bin_path), str(pal_json), str(td_path)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(run_proc.returncode, 0, run_proc.stdout + run_proc.stderr)
            self.assertIn("kh_native_core_and_render_tests: PASS", run_proc.stdout)
            for name, header in (
                ("native_hud.ppm", b"P6\n360 160\n255\n"),
                ("native_cmd.ppm", b"P6\n268 226\n255\n"),
                ("native_pause.ppm", b"P6\n280 292\n255\n"),
                ("native_greeter.ppm", b"P6\n640 420\n255\n"),
            ):
                data = (td_path / name).read_bytes()
                self.assertTrue(data.startswith(header), name)

    def test_native_shell_wiring_no_hex_and_ssh_deprecation_fixed(self) -> None:
        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        pkg_dir = ROOT / "pkgs/kh-native-shell"
        for src in list(pkg_dir.glob("*.c")) + list(pkg_dir.glob("*.h")):
            txt = src.read_text("utf-8")
            self.assertIsNone(hex_re.search(txt), f"hardcoded hex in {src}")
            self.assertNotIn("//", txt, f"line comment in {src}")
            self.assertNotIn("/*", txt, f"block comment in {src}")

        hm_mod = (ROOT / "modules/home/kh-native-shell/default.nix").read_text("utf-8")
        self.assertIn("disableResidentQtShell", hm_mod)
        self.assertIn("kh-shell/palette.json", hm_mod)

        boot_nix = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        self.assertIn("services.greetd", boot_nix)
        self.assertIn("kh-greeter", boot_nix)
        self.assertIn("disableResidentQtShell", boot_nix)

        niri_nix = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        self.assertIn("kh-shell-ctl", niri_nix)
        self.assertIn('spawn-at-startup "kh-shell"', niri_nix)

        shell_nix = (ROOT / "modules/home/apps/ssh.nix").read_text("utf-8")
        self.assertIn("enableDefaultConfig = false;", shell_nix)


if __name__ == "__main__":
    unittest.main()
