import fcntl
import io
import json
import signal
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import qemu_eval


class QemuEvalTests(unittest.TestCase):
    def test_build_qemu_cmd_for_both_architectures(self) -> None:
        iso = Path("/tmp/nixos.iso")
        repo = Path("/tmp/repo")
        arm_cmd = qemu_eval.build_qemu_cmd("aarch64", iso, repo, memory_mb=2048, cpus=4)
        arm_str = " ".join(arm_cmd)
        self.assertEqual(arm_cmd[0], "qemu-system-aarch64")
        self.assertIn("if=pflash,format=raw,readonly=on", arm_str)
        self.assertIn("virtio-scsi-pci", arm_str)
        self.assertIn("scsi-cd,drive=cd0", arm_str)
        self.assertIn("mount_tag=dotfiles", arm_str)
        self.assertNotIn("-bios", arm_cmd)

        x86_cmd = qemu_eval.build_qemu_cmd(
            "x86_64", iso, repo, memory_mb=2048, cpus=2, graphical=True, firmware="/tmp/ovmf.fd"
        )
        x86_str = " ".join(x86_cmd)
        self.assertEqual(x86_cmd[0], "qemu-system-x86_64")
        self.assertIn("q35", x86_cmd)
        self.assertIn("if=pflash,format=raw,readonly=on,file=/tmp/ovmf.fd", x86_str)
        self.assertIn("cocoa", x86_cmd)

        disk_cmd = qemu_eval.build_qemu_cmd(
            "aarch64",
            None,
            repo,
            memory_mb=2048,
            cpus=4,
            headless_gpu=True,
            disk=Path("/tmp/vm.qcow2"),
            efivars=Path("/tmp/efivars.fd"),
        )
        disk_str = " ".join(disk_cmd)
        self.assertIn("virtio-blk-pci,drive=hd0", disk_str)
        self.assertIn("virtio-gpu-pci", disk_cmd)
        self.assertIn("-display none", disk_str)
        self.assertIn("-serial stdio", disk_str)
        self.assertNotIn("-nographic", disk_cmd)

    def test_single_vm_lock_and_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vm_dir = Path(tmp) / "vm"
            vm_dir.mkdir()
            (vm_dir / qemu_eval.EFIVARS_FILENAME).write_bytes(b"efi")
            (vm_dir / qemu_eval.DISK_FILENAME).write_bytes(b"disk")
            (vm_dir / "vm.pid").write_text("123", encoding="utf-8")
            lock = vm_dir / qemu_eval.LOCK_FILENAME

            with qemu_eval.vm_session_lock(vm_dir, owner="Gemini"):
                holder = json.loads(lock.read_text(encoding="utf-8"))
                with self.assertRaises(RuntimeError):
                    with qemu_eval.vm_session_lock(vm_dir, owner="Codex"):
                        pass
                self.assertEqual(json.loads(lock.read_text(encoding="utf-8")), holder)
                with self.assertRaises(RuntimeError):
                    qemu_eval.cleanup_vm_session(vm_dir, purge_disk=False)

            with lock.open("r+") as previous_descriptor:
                inode = lock.stat().st_ino
                res = qemu_eval.cleanup_vm_session(vm_dir, purge_disk=False)
                self.assertEqual(lock.stat().st_ino, inode)
                with qemu_eval.vm_session_lock(vm_dir):
                    with self.assertRaises(BlockingIOError):
                        fcntl.flock(previous_descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)

            self.assertIn(qemu_eval.EFIVARS_FILENAME, res["removed"])
            self.assertIn("vm.pid", res["removed"])
            self.assertTrue((vm_dir / qemu_eval.DISK_FILENAME).exists())

            res_purge = qemu_eval.cleanup_vm_session(vm_dir, purge_disk=True)
            self.assertIn(qemu_eval.DISK_FILENAME, res_purge["removed"])
            self.assertFalse((vm_dir / qemu_eval.DISK_FILENAME).exists())

    def test_launch_keeps_the_lock_through_process_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vm_dir = Path(tmp) / "canonical"
            cleanup = qemu_eval._cleanup_vm_files

            def require_lock(path, purge_disk):
                with self.assertRaises(RuntimeError):
                    with qemu_eval.vm_session_lock(path, owner="contender"):
                        pass
                return cleanup(path, purge_disk)

            with (
                patch.object(qemu_eval, "DEFAULT_VM_DIR", vm_dir),
                patch.object(qemu_eval.subprocess, "Popen") as popen,
                patch.object(qemu_eval, "_cleanup_vm_files", side_effect=require_lock) as cleanup_call,
            ):
                process = popen.return_value
                process.wait.return_value = 0
                process.poll.return_value = 0
                self.assertEqual(qemu_eval.main(["--iso", "/tmp/nixos.iso"]), 0)
                process.wait.assert_called_once()
                cleanup_call.assert_called_once_with(vm_dir, purge_disk=False)

                disk = vm_dir / qemu_eval.DISK_FILENAME
                disk.write_bytes(b"disposable disk")
                process.wait.return_value = 1
                process.poll.return_value = 1
                self.assertEqual(qemu_eval.main(["--disk", str(disk), "--purge-disk"]), 1)
                self.assertFalse(disk.exists())
                cleanup_call.assert_called_with(vm_dir, purge_disk=True)

    def test_shared_vm_session_removes_new_artifacts_on_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vm_dir = Path(tmp)
            disk = vm_dir / qemu_eval.DISK_FILENAME
            firmware = vm_dir / qemu_eval.EFIVARS_FILENAME
            socket = vm_dir / "qemu.sock"
            preexisting = vm_dir / "retained.pid"
            installer = vm_dir / "shared.iso"
            preexisting.write_bytes(b"pre-existing file")
            installer.write_bytes(b"installer")

            with self.assertRaisesRegex(RuntimeError, "test aborted"):
                with qemu_eval.vm_session_lock(vm_dir):
                    for path in (disk, firmware, socket):
                        path.write_bytes(b"disposable")
                    raise RuntimeError("test aborted")

            self.assertFalse(disk.exists())
            self.assertFalse(firmware.exists())
            self.assertFalse(socket.exists())
            self.assertEqual(preexisting.read_bytes(), b"pre-existing file")
            self.assertEqual(installer.read_bytes(), b"installer")
            with qemu_eval.vm_session_lock(vm_dir):
                pass

    def test_sigterm_reaps_qemu_before_purging_disposable_disk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vm_dir = Path(tmp)
            disk = vm_dir / qemu_eval.DISK_FILENAME
            disk.write_bytes(b"disposable")
            previous_handler = signal.getsignal(signal.SIGTERM)
            with (
                patch.object(qemu_eval, "DEFAULT_VM_DIR", vm_dir),
                patch.object(qemu_eval.subprocess, "Popen") as popen,
            ):
                process = popen.return_value
                process.poll.return_value = None

                def wait(timeout=None):
                    if timeout is None:
                        self.assertTrue(callable(signal.getsignal(signal.SIGTERM)))
                        signal.raise_signal(signal.SIGTERM)
                    self.assertTrue(disk.exists())
                    process.terminate.assert_called_once_with()
                    return 143

                process.wait.side_effect = wait
                with self.assertRaises(SystemExit) as stopped:
                    qemu_eval.main(["--disk", str(disk), "--purge-disk"])
                self.assertEqual(stopped.exception.code, 143)
            self.assertFalse(disk.exists())
            self.assertEqual(signal.getsignal(signal.SIGTERM), previous_handler)
            with qemu_eval.vm_session_lock(vm_dir):
                pass

    def test_cli_refuses_alternate_vm_paths_without_running_qemu(self) -> None:
        cases = (
            ["--iso", "/tmp/nixos.iso", "--vm-dir", "/tmp/another-vm"],
            ["--disk", "/tmp/another-vm.qcow2"],
            ["--iso", "/tmp/nixos.iso", "--efivars", "/tmp/another-vars.fd"],
            ["--cleanup", "--purge-disk", "--vm-dir", "/tmp/another-vm"],
        )
        with patch.object(qemu_eval.subprocess, "Popen") as popen, redirect_stderr(io.StringIO()):
            for args in cases:
                with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                    qemu_eval.main(args)
                self.assertEqual(error.exception.code, 2)
            popen.assert_not_called()

    def test_parse_meminfo_mib_and_smaps_pss_boundaries(self) -> None:
        sample_ok = "MemTotal:       2048000 kB\r\nMemFree:         512000 kB\r\nMemAvailable:   1638400 kB\r\n"
        res_ok = qemu_eval.parse_meminfo_mib(sample_ok, target_mib=512.0)
        self.assertEqual(res_ok["mem_used_mib"], 400.0)
        self.assertTrue(res_ok["sub_gib_ok"])
        self.assertTrue(res_ok["target_mib_ok"])

        sample_high = "MemTotal:       2048000 kB\nMemAvailable:    512000 kB\n"
        res_high = qemu_eval.parse_meminfo_mib(sample_high)
        self.assertEqual(res_high["mem_used_mib"], 1500.0)
        self.assertFalse(res_high["sub_gib_ok"])

        with self.assertRaises(ValueError):
            qemu_eval.parse_meminfo_mib("MemTotal: 100 kB\nMemAvailable: 200 kB\n")

        smaps = "Pss:               24576 kB\r\nPss:               24576 kB\r\n"
        self.assertEqual(qemu_eval.parse_smaps_pss_mib(smaps), 48.0)

    def test_idle_and_active_hard_ceilings_use_unrounded_measurements(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "meminfo"
            for phase, target, ceiling in (("idle", 384, 512), ("active", 640, 900)):
                for used_kib, exit_code in ((target * 1024, 0), (ceiling * 1024 - 1, 0), (ceiling * 1024, 1)):
                    with self.subTest(phase=phase, used_kib=used_kib):
                        sample.write_text(f"MemTotal: 2048000 kB\nMemAvailable: {2048000 - used_kib} kB\n")
                        output = io.StringIO()
                        with redirect_stdout(output):
                            status = qemu_eval.main(["--parse-meminfo", str(sample), "--memory-phase", phase])
                        reported = json.loads(output.getvalue())
                        self.assertEqual(status, exit_code)
                        self.assertEqual(reported["mem_used_kib"], used_kib)
                        self.assertEqual(reported["target_mib_ok"], used_kib <= target * 1024)
                        self.assertEqual(reported["hard_ceiling_ok"], exit_code == 0)

    def test_component_pss_is_inclusive_and_rss_stays_per_process(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            first, second = (Path(tmp) / f"{pid}.smaps" for pid in (1, 2))
            first.write_text("Rss: 131072 kB\r\nPss: 65536 kB\r\n")
            second.write_text("Rss: 98304 kB\nPss: 65536 kB\n")
            result = qemu_eval.parse_component_mib([first, second], "services")
            self.assertTrue(result["hard_ceiling_ok"])
            self.assertEqual(result["pss_mib"], 128)
            self.assertEqual([p["rss_mib"] for p in result["processes"]], [128, 96])
            self.assertNotIn("rss_mib", result)

            second.write_text("Rss: 131072 kB\nPss: 98305 kB\n")
            output = io.StringIO()
            with redirect_stdout(output):
                status = qemu_eval.main([
                    "--component", "services", "--parse-smaps-rollup", str(first),
                    "--parse-smaps-rollup", str(second),
                ])
            self.assertEqual(status, 1)
            self.assertEqual(json.loads(output.getvalue())["pss_kib"], 163841)

            with self.assertRaises(ValueError):
                qemu_eval.parse_component_mib([first, first], "services")
            second.write_text("Pss: 64 kB\n")
            with self.assertRaises(ValueError):
                qemu_eval.parse_component_mib([first, second], "services")

    def test_component_budgets_keep_targets_distinct_from_hard_ceilings(self) -> None:
        budgets = (("compositor", 96, 128), ("quickshell", 128, 160), ("services", 128, 160))
        with tempfile.TemporaryDirectory() as tmp:
            capture = Path(tmp) / "process.smaps"
            for component, target, ceiling in budgets:
                for pss in (target * 1024, target * 1024 + 1, ceiling * 1024, ceiling * 1024 + 1):
                    with self.subTest(component=component, pss=pss):
                        capture.write_text(f"Rss: 204800 kB\nPss: {pss} kB\n")
                        report = qemu_eval.parse_component_mib([capture], component)
                        self.assertEqual(report["hard_pss_ceiling_mib"], ceiling)
                        self.assertEqual(report["hard_ceiling_ok"], pss <= ceiling * 1024)
                        self.assertEqual(report["target_pss_mib"], target)
                        self.assertEqual(report["target_pss_ok"], pss <= target * 1024)

    def test_cli_entrypoints_and_guest_script(self) -> None:
        self.assertIn("9p2000.L,ro", qemu_eval.guest_eval_script())

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = qemu_eval.main(["--arch", "x86_64", "--iso", "/tmp/nixos.iso", "--dry-run"])
        self.assertEqual(rc, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["cmd"][0], "qemu-system-x86_64")

        with tempfile.TemporaryDirectory() as tmp:
            mpath = Path(tmp) / "meminfo"
            mpath.write_text("MemTotal: 2048000 kB\nMemAvailable: 1536000 kB\n", encoding="utf-8")
            mbuf = io.StringIO()
            with redirect_stdout(mbuf):
                rc2 = qemu_eval.main(["--parse-meminfo", str(mpath)])
            self.assertEqual(rc2, 0)
            self.assertEqual(json.loads(mbuf.getvalue())["mem_used_mib"], 500.0)


if __name__ == "__main__":
    unittest.main()
