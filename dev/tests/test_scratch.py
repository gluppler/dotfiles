from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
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
        for path in (folder / "repo", folder / scratch.LEASE, folder):
            os.utime(path, (OLD, OLD))
        return folder

    def fake_clone(self, rel: str) -> Path:
        path = self.scan / rel
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(scratch.ROOT), str(path)], check=True)
        (path / "library").mkdir()
        for name in (path, path / ".git" / "HEAD", path / ".git" / "logs" / "HEAD", path / ".git" / "packed-refs",
                     path / ".git" / "refs" / "heads"):
            if name.exists():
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

    def test_clean_keeps_recent_edits_and_deletes_nothing_without_process_data(self) -> None:
        edited = self.lease("edited")
        (edited / "repo" / "work.txt").write_text("unsaved")
        os.utime(edited, (OLD, OLD))
        idle = self.lease("idle")
        damaged = self.base / "damaged"
        damaged.mkdir()
        os.utime(damaged, (OLD, OLD))
        original = scratch.users
        scratch.users = lambda: ([], False)
        try:
            self.assertEqual(scratch.main(["clean", "--quiet"]), 1)
        finally:
            scratch.users = original
        self.assertTrue(idle.exists())
        self.assertEqual(scratch.main(["clean", "--quiet"]), 0)
        self.assertTrue(edited.exists() and damaged.exists())
        self.assertFalse(idle.exists())
        self.assertIn(str(damaged / "repo"), [r["path"] for r in scratch.leftovers()])

    def test_names_hours_and_busy_matching_are_strict(self) -> None:
        for owner, purpose in (("../esc", "x"), ("a", "b/c"), ("", "x")):
            with self.assertRaises(SystemExit):
                scratch.clone(owner, purpose, 1, None)
        for hours in (0, -1, float("inf"), float("nan"), 25):
            with self.assertRaises(SystemExit):
                scratch.hours_ok(hours)
        forever = self.lease("forever", expires=time.time() + 10 ** 9)
        self.assertTrue(scratch.judge(forever, [], True, time.time())["leftover"])
        path = Path("/private/tmp/x/repo4")
        self.assertFalse(scratch.busy(path, ["/private/tmp/x/repo4-other"]))
        self.assertTrue(scratch.busy(path, ["python3 /tmp/x/repo4/tools/coord.py"]))
        self.assertTrue(scratch.busy(path, ["/private/tmp/x/repo4"]))

    def test_failed_clone_releases_its_lease(self) -> None:
        with self.assertRaises(subprocess.CalledProcessError):
            scratch.clone("coord", "candidate-validation", 1, None, repo=self.root / "missing")
        self.assertEqual(list(self.base.iterdir()), [])

    def test_failed_lease_write_removes_the_empty_checkout_folder(self) -> None:
        with patch.object(Path, "write_text", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(OSError, "disk full"):
                scratch.clone("coord", "candidate-validation", 1, None)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_validation_fails_on_deprecations_despite_caller_settings(self) -> None:
        with patch.dict(os.environ, {"PYTHONWARNINGS": "ignore", "NODE_OPTIONS": "--no-deprecation"}):
            with scratch.validation_runner() as run:
                python = run([sys.executable, "-c", "import warnings; warnings.warn('deprecated', DeprecationWarning)"],
                             capture=True)
                options = run([sys.executable, "-c", "import os; print(os.environ['NODE_OPTIONS'])"], capture=True)
        self.assertNotEqual(python.returncode, 0)
        self.assertIn("DeprecationWarning: deprecated", python.stderr)
        self.assertEqual(options.stdout.strip(), "--throw-deprecation")

    def test_cancellation_during_registration_or_cleanup_does_not_strand_the_checkout(self) -> None:
        source = """
import os
import signal
import subprocess
import sys
from unittest.mock import patch
from tools import scratch

allocate = scratch.tempfile.mkdtemp
def create_then_cancel(*args, **kwargs):
    folder = allocate(*args, **kwargs)
    os.kill(os.getpid(), signal.SIGTERM)
    return folder

remove = scratch.shutil.rmtree
def cancel_then_remove(*args, **kwargs):
    os.kill(os.getpid(), signal.SIGTERM)
    return remove(*args, **kwargs)

interruption = (patch.object(scratch.tempfile, 'mkdtemp', create_then_cancel) if sys.argv[1] == 'register'
                else patch.object(scratch.shutil, 'rmtree', cancel_then_remove))
with interruption, scratch.validation_runner():
    scratch.clone('coord', 'candidate-validation', 1, None,
                  run_git=lambda args: subprocess.CompletedProcess(args, 0), use=lambda tree: None)
"""
        for phase in ("register", "remove"):
            with self.subTest(phase=phase):
                run = subprocess.run([sys.executable, "-B", "-c", source, phase], cwd=scratch.ROOT, capture_output=True)
                self.assertEqual(run.returncode, 143, run.stderr)
                self.assertEqual(list(self.base.iterdir()), [])

    def test_vanished_folders_renewed_leases_and_peer_bases(self) -> None:
        gone = self.base / "gone"
        self.assertIsNone(scratch.judge(gone, [], True, time.time()))
        renewed = self.lease("renewed")
        original = scratch.newest_change

        def renew_during_walk(folder: Path) -> float:
            value = original(folder)
            (renewed / scratch.LEASE).write_text(json.dumps({"owner": "claude", "expires": time.time() + 3600}))
            os.utime(renewed / scratch.LEASE, (OLD, OLD))
            return value

        scratch.newest_change = renew_during_walk
        try:
            scratch.main(["clean", "--quiet"])
        finally:
            scratch.newest_change = original
        self.assertTrue(renewed.exists())
        peer = self.scan / "other" / "dotfiles-scratch" / "codex-live-x" / "repo"
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(scratch.ROOT), str(peer)], check=True)
        (peer / "library").mkdir()
        for path in (peer, peer / ".git" / "HEAD", peer / ".git" / "logs" / "HEAD"):
            os.utime(path, (OLD, OLD))
        (peer.parent / scratch.LEASE).write_text(json.dumps({"owner": "codex", "expires": time.time() + 3600}))
        self.assertEqual(scratch.unleased(), [])
        named = self.fake_clone("dotfiles-scratch")
        self.assertEqual([r["path"] for r in scratch.unleased()], [str(named)])
        subprocess.run(["rm", "-rf", str(named)], check=True)
        (self.base / "huge").mkdir()
        (self.base / "huge" / scratch.LEASE).write_text('{"expires": 1' + "0" * 400 + "}")
        self.assertEqual(scratch.lease_of(self.base / "huge"), {})
        self.assertTrue(scratch.busy(Path("/private/tmp/x/repo"), ["sh -c cd /tmp/x/repo;make"]))
        self.assertTrue(scratch.busy(Path("/private/tmp/x/repo"), ["rsync a /private/tmp/x/repo:"]))

    def test_nested_changes_count_and_only_real_removals_are_reported(self) -> None:
        objects = self.lease("objects")
        (objects / "repo" / "objects").mkdir()
        (objects / "repo" / "objects" / "work.txt").write_text("fresh")
        os.utime(objects / "repo" / "objects", (OLD, OLD))
        refs = self.lease("refs")
        nested = refs / "repo" / ".git" / "refs" / "heads" / "feature"
        nested.mkdir(parents=True)
        (nested / "x").write_text("0" * 40)
        for path in (refs / "repo" / ".git" / "refs" / "heads", refs / "repo" / ".git" / "refs", refs / "repo" / ".git",
                     refs / "repo", refs):
            os.utime(path, (OLD, OLD))
        scratch.main(["clean", "--quiet"])
        self.assertTrue(objects.exists() and refs.exists())
        taken = self.lease("taken")
        (taken / scratch.LEASE).unlink()
        self.assertIsNone(scratch.delete(taken))
        self.assertTrue(taken.exists())
        renewed = self.lease("renew", expires=time.time() + 600)
        (renewed / scratch.LEASE).unlink()
        with self.assertRaises(SystemExit):
            scratch.main(["renew", str(renewed / "repo"), "--owner", "claude"])
        self.assertFalse((renewed / scratch.LEASE).exists())

    def test_concurrent_cleans_report_each_removal_once_and_claims_exclude_renewal(self) -> None:
        for i in range(12):
            self.lease(f"c{i}")
        procs = [subprocess.Popen([sys.executable, "-B", str(scratch.ROOT / "tools" / "scratch.py"), "clean"],
                                  stdout=subprocess.PIPE, text=True, env=os.environ.copy()) for _ in range(4)]
        lines = sum(p.communicate()[0].count("removed expired clone") for p in procs)
        self.assertEqual(lines, 12)
        self.assertEqual(list(self.base.iterdir()), [])
        live = self.lease("live", expires=time.time() + 600)
        held = scratch.claim(live)
        try:
            with self.assertRaises(SystemExit):
                scratch.main(["renew", str(live / "repo"), "--owner", "claude"])
            self.assertIsNone(scratch.delete(live))
        finally:
            os.rename(held, live / scratch.LEASE)
        before = scratch.lease_of(live)["expires"]
        scratch.main(["renew", str(live / "repo"), "--owner", "claude", "--hours", "3"])
        self.assertGreater(scratch.lease_of(live)["expires"], before)
        self.assertIsNone(scratch.delete(live, expires=before))
        self.assertTrue((live / scratch.LEASE).exists())
        peer = self.scan / "p" / "dotfiles-scratch" / "old" / "repo"
        subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(scratch.ROOT), str(peer)], check=True)
        (peer / "library").mkdir()
        (peer.parent / scratch.LEASE).write_text(json.dumps({"owner": "codex", "expires": OLD}))
        for path in (peer, peer / ".git" / "HEAD", peer / ".git" / "logs" / "HEAD", peer / ".git" / "packed-refs",
                     peer / ".git" / "refs" / "heads"):
            if path.exists():
                os.utime(path, (OLD, OLD))
        self.assertEqual([r["path"] for r in scratch.unleased()], [str(peer)])

    def test_review_checkout_loads_the_candidates_agent_instructions(self) -> None:
        source = self.root / "source"
        names = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")

        def git(*args: str) -> str:
            return subprocess.check_output(["git", "-C", str(source), *args], text=True).strip()

        (source / "dev/agents").mkdir(parents=True)
        git("init", "-q", "-b", "main")
        (source / ".gitignore").write_text("".join(f"/{name}\n" for name in names))
        for name in names:
            (source / "dev/agents" / name).write_text(f"{name} instructions")
        git("add", ".gitignore", "dev/agents")
        git("-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", "commit", "-qm", "entrypoints")

        def verify(checkout: Path) -> None:
            for name in names:
                entry = checkout / name
                self.assertTrue(entry.is_symlink(), name)
                self.assertEqual(entry.read_text(), f"{name} instructions")
            self.assertEqual(git("-C", str(checkout), "status", "--porcelain"), "")

        scratch.clone("codex", "instructions", 1, git("rev-parse", "HEAD"), repo=source, use=verify)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_a_clone_has_the_canonical_main_whatever_the_callers_branch(self) -> None:
        repo = scratch.clone("Claude", "main-ref", 1, None)
        try:
            def head(where: Path, ref: str) -> str:
                return subprocess.run(["git", "-C", str(where), "rev-parse", ref], capture_output=True, text=True, check=True).stdout.strip()
            self.assertEqual(head(repo, "refs/heads/main"), head(scratch.ROOT, "refs/heads/main"))
        finally:
            self.assertFalse(scratch.delete(repo.parent))

    def test_a_lease_outside_a_scratch_folder_does_not_hide_a_clone(self) -> None:
        clone = self.fake_clone("x/repo")
        (clone.parent / scratch.LEASE).write_text(json.dumps({"owner": "claude", "expires": time.time() + 3600}))
        self.assertEqual([r["path"] for r in scratch.unleased()], [str(clone)])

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
        bare = self.scan / "bare.git"
        subprocess.run(["git", "clone", "-q", "--bare", "--shared", str(clone), str(bare)], check=True)
        for path in (bare, bare / "HEAD"):
            os.utime(path, (OLD, OLD))
        rows = scratch.leftovers()
        self.assertEqual([r["path"] for r in rows], sorted([str(clone), str(bare), str(worktree)]))
        self.assertEqual(scratch.main(["check", "--quiet"]), 1)
        scratch.main(["clean", "--quiet"])
        self.assertTrue(clone.exists() and worktree.exists() and (self.scan / "plain").exists())

    def test_paths_match_through_tmp_aliases_and_overrides_stay_in_temp(self) -> None:
        self.assertIn("/tmp/x/repo", scratch.aliases("/private/tmp/x/repo"))
        self.assertIn("/private/var/folders/q/repo", scratch.aliases("/var/folders/q/repo"))
        os.environ["DOTFILES_SCRATCH_BASE"] = str(Path.home())
        with self.assertRaises(SystemExit):
            scratch.base()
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
