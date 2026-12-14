import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NATIVE_SHELL_DIR = ROOT / "dev/experiments/kh-native-shell"


class KhNativeShellTests(unittest.TestCase):
    def test_c_core_and_software_renderer_compile_and_pass(self) -> None:
        cc = shutil.which("cc")
        if not cc:
            self.skipTest("C compiler not installed")
        palette = dict(
            re.findall(r'^\s*(\w+)\s*=\s*"([^"]+)";', (ROOT / "theme/kingdom-hearts/palette.nix").read_text("utf-8"), re.M)
        )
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
                    f"-I{NATIVE_SHELL_DIR}",
                    str(NATIVE_SHELL_DIR / "kh_core.c"),
                    str(NATIVE_SHELL_DIR / "kh_render.c"),
                    str(NATIVE_SHELL_DIR / "test_kh_native.c"),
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
                [cc, "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", str(NATIVE_SHELL_DIR / "kh_ctl.c"), "-o", str(ctl_bin)],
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

    def test_native_shell_has_no_hardcoded_hex_or_comments(self) -> None:
        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for src in list(NATIVE_SHELL_DIR.glob("*.c")) + list(NATIVE_SHELL_DIR.glob("*.h")):
            txt = src.read_text("utf-8")
            self.assertIsNone(hex_re.search(txt), f"hardcoded hex in {src}")
            self.assertNotIn("//", txt, f"line comment in {src}")
            self.assertNotIn("/*", txt, f"block comment in {src}")


if __name__ == "__main__":
    unittest.main()
