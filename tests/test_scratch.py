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
        self.base = self.root / "scratch-base"
        self.scan = self.root / "scan"
        self.outside = self.root / "outside"
        for path in (self.base, self.scan, self.outside):
            path.mkdir()
        (self.outside / "precious.txt").write_text("keep")
        self.saved = {k: os.environ.get(k) for k in ("DOTFILES_SCRATCH_BASE", "DOTFILES_SCRATCH_ROOTS")}
        os.environ["DOTFILES_SCRATCH_BASE"] = str(self.base)
        os.environ["DOTFILES_SCRATCH_ROOTS"] = str(self.scan)

    def tearDown(self) -> None:
        for key, value in self.saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        self.tmp.cleanup()

    def lease(self, name: str, *, owner: str = "claude", expires: float = OLD) -> Path:
        folder = self.base / name
        (folder / "repo").mkdir(parents=True)
        (folder / scratch.LEASE).write_text(json.dumps({"owner": owner, "expires": expires}))
        return folder

    def fake_clone(self, rel: str) -> Path:
        path = self.scan / rel
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(scratch.ROOT), str(path)], check=True)
        (path / "library").mkdir()
        for name in (path, path / ".git" / "HEAD", path / ".git" / "logs" / "HEAD"):
            os.utime(name, (OLD, OLD))
        return path

    def test_clean_removes_only_expired_idle_leases(self) -> None:
        expired = self.lease("a")
        live = self.lease("b", expires=time.time() + 3600)
        held = self.lease("c")
        proc = subprocess.Popen(["sleep", "30"], cwd=held / "repo")
        try:
            self.assertEqual(scratch.main(["clean", "--quiet"]), 0)
        finally:
            proc.kill()
            proc.wait()
        self.assertFalse(expired.exists())
        self.assertTrue(live.exists() and held.exists())

    def test_release_refuses_anything_but_the_owners_lease_folder(self) -> None:
        folder = self.lease("mine", expires=time.time() + 3600)
        for path, owner in (("", "claude"), (str(self.outside), "claude"), (str(self.base), "claude"),
                            (str(folder / "repo"), "codex"), (str(self.root), "claude")):
            with self.assertRaises(SystemExit):
                scratch.main(["release", path, "--owner", owner])
        (self.outside / scratch.LEASE).write_text(json.dumps({"owner": "claude", "expires": OLD}))
        (self.outside / "repo").mkdir()
        os.symlink(self.outside, self.base / "evil")
        with self.assertRaises(SystemExit):
            scratch.main(["release", str(self.base / "evil" / "repo"), "--owner", "claude"])
        scratch.main(["clean", "--quiet"])
        self.assertTrue((self.outside / "precious.txt").exists())
        scratch.main(["release", str(folder / "repo"), "--owner", "claude"])
        self.assertFalse(folder.exists())

    def test_unleased_clones_are_reported_but_never_deleted(self) -> None:
        clone = self.fake_clone("deep/a/b/c/d/repo")
        worktree = self.scan / "wt"
        subprocess.run(["git", "-C", str(clone), "worktree", "add", "-q", "--no-checkout", "--detach", str(worktree)],
                       check=True)
        (worktree / "library").mkdir()
        os.utime(worktree, (OLD, OLD))
        (self.scan / "plain").mkdir()
        (self.scan / "plain" / scratch.LEASE).write_text("{}")
        rows = scratch.leftovers()
        self.assertEqual([r["path"] for r in rows], [str(clone)])
        self.assertEqual(scratch.main(["check", "--quiet"]), 1)
        scratch.main(["clean", "--quiet"])
        self.assertTrue(clone.exists() and worktree.exists() and (self.scan / "plain").exists())

    def test_paths_match_through_tmp_aliases_and_overrides_stay_in_temp(self) -> None:
        self.assertIn("/tmp/x/repo", scratch.aliases("/private/tmp/x/repo"))
        self.assertIn("/private/var/folders/q/repo", scratch.aliases("/var/folders/q/repo"))
        os.environ["DOTFILES_SCRATCH_BASE"] = str(Path.home())
        self.assertNotEqual(scratch.base(), Path.home())
        os.environ["DOTFILES_SCRATCH_BASE"] = ""
        self.assertEqual(scratch.base(), scratch.temp_home() / "dotfiles-scratch")

    def test_the_coordinator_refuses_claims_while_leftovers_exist(self) -> None:
        self.lease("left")
        out = subprocess.run([sys.executable, "-B", str(scratch.ROOT / "tools" / "coord.py"), "--state-dir",
                              str(self.root / "state"), "claim-task", "--task", "t", "--owner", "Claude",
                              "--spec-sha256", "0" * 64, "--baseline", "0" * 40, "--description", "d"],
                             capture_output=True, text=True, env=os.environ.copy())
        self.assertEqual(out.returncode, 2, out.stderr)
        self.assertIn("Decision 0025", out.stderr)


if __name__ == "__main__":
    unittest.main()
