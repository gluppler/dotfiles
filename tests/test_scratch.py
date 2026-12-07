from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import scratch

OLD = time.time() - 3600


class ScratchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.env = os.environ.get("DOTFILES_SCRATCH_ROOTS")
        os.environ["DOTFILES_SCRATCH_ROOTS"] = str(self.root)

    def tearDown(self) -> None:
        if self.env is None:
            os.environ.pop("DOTFILES_SCRATCH_ROOTS", None)
        else:
            os.environ["DOTFILES_SCRATCH_ROOTS"] = self.env
        self.tmp.cleanup()

    def fake(self, rel: str, *, age: float = OLD, lease: dict | None = None) -> Path:
        path = self.root / rel
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(scratch.ROOT), str(path)], check=True)
        (path / "tools").mkdir()
        (path / "tools" / "coord.py").write_text("")
        (path / "library").mkdir()
        if lease is not None:
            (path / scratch.LEASE).write_text(json.dumps(lease))
        for name in (path, path / ".git", path / ".git" / "HEAD", path / ".git" / "index", path / ".git" / "logs" / "HEAD",
                     path / scratch.LEASE):
            if name.exists():
                os.utime(name, (age, age))
        return path

    def test_an_idle_clone_is_a_leftover_and_clean_removes_it(self) -> None:
        path = self.fake("review-a/repo")
        self.assertEqual([r["path"] for r in scratch.leftovers()], [str(path)])
        self.assertEqual(scratch.main(["check", "--quiet"]), 1)
        self.assertEqual(scratch.main(["clean", "--quiet"]), 0)
        self.assertFalse(path.exists())
        self.assertEqual(scratch.main(["check"]), 0)

    def test_recent_busy_and_leased_clones_are_kept(self) -> None:
        recent = self.fake("recent/repo", age=time.time())
        leased = self.fake("leased/repo", lease={"owner": "claude", "pid": os.getpid()})
        busy = self.fake("busy/repo")
        proc = subprocess.Popen(["sleep", "30"], cwd=busy)
        try:
            self.assertEqual(scratch.leftovers(), [])
            scratch.main(["clean", "--quiet"])
            self.assertTrue(recent.exists() and leased.exists() and busy.exists())
        finally:
            proc.kill()
            proc.wait()
        dead = self.fake("dead/repo", lease={"owner": "codex", "pid": 2 ** 22 + 7})
        self.assertIn(str(dead), [r["path"] for r in scratch.leftovers()])

    def test_other_repositories_and_paths_outside_roots_are_left_alone(self) -> None:
        other = self.root / "other"
        subprocess.run(["git", "init", "-q", str(other)], check=True)
        subprocess.run(["git", "-C", str(other), "-c", "user.email=t@e", "-c", "user.name=t", "commit", "-q",
                        "--allow-empty", "-m", "x"], check=True)
        (other / "tools").mkdir()
        (other / "tools" / "coord.py").write_text("")
        (other / "library").mkdir()
        os.utime(other, (OLD, OLD))
        self.assertEqual(scratch.leftovers(), [])
        with self.assertRaises(SystemExit):
            scratch.remove(Path(tempfile.gettempdir()).resolve().parent)

    def test_the_coordinator_refuses_claims_while_leftovers_exist(self) -> None:
        self.fake("left/repo")
        out = subprocess.run([sys.executable, "-B", str(scratch.ROOT / "tools" / "coord.py"), "--state-dir",
                              str(self.root / "state"), "claim-task", "--task", "t", "--owner", "Claude", "--spec-sha256", "0" * 64,
                              "--baseline", "0" * 40, "--description", "d"],
                             capture_output=True, text=True, env=os.environ.copy())
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn("Decision 0025", out.stderr)


if __name__ == "__main__":
    unittest.main()
