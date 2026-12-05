import subprocess
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class LibraryPracticeSetsTests(unittest.TestCase):
    def test_rust_go_and_verilog_practice_sets_structure_and_offline_runner(self) -> None:
        rust_dir = ROOT / "library/practice/rust"
        rust_info = tomllib.loads((rust_dir / "info.toml").read_text("utf-8"))
        self.assertEqual(len(rust_info["exercises"]), 5)
        for ex in rust_info["exercises"]:
            self.assertTrue((rust_dir / "exercises" / f"{ex['name']}.rs").is_file())
            self.assertTrue((rust_dir / "solutions" / f"{ex['name']}.rs").is_file())

        go_dir = ROOT / "library/practice/go"
        go_info = tomllib.loads((go_dir / "info.toml").read_text("utf-8"))
        self.assertEqual(len(go_info["exercises"]), 5)
        for ex in go_info["exercises"]:
            name = ex["name"]
            self.assertTrue((go_dir / ex["path"]).is_file())
            ex_src = (go_dir / "exercises" / name / f"{name}.go").read_text("utf-8")
            self.assertIn("// I AM NOT DONE", ex_src)
            self.assertTrue((go_dir / "solutions" / name / f"{name}.go").is_file())

        v_dir = ROOT / "library/practice/verilog"
        v_info = tomllib.loads((v_dir / "info.toml").read_text("utf-8"))
        self.assertEqual(len(v_info["exercises"]), 5)
        for ex in v_info["exercises"]:
            self.assertTrue((v_dir / ex["exercise"]).is_file())
            self.assertTrue((v_dir / ex["solution"]).is_file())
            self.assertTrue((v_dir / ex["tb"]).is_file())

        listed = subprocess.run(
            [sys.executable, "-B", str(v_dir / "verify.py"), "--list"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(len(listed.stdout.strip().splitlines()), 5)


if __name__ == "__main__":
    unittest.main()
