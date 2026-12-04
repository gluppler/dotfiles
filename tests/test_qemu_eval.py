import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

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

            with qemu_eval.vm_session_lock(vm_dir, owner="Gemini"):
                with self.assertRaises(RuntimeError):
                    with qemu_eval.vm_session_lock(vm_dir, owner="Codex"):
                        pass
                with self.assertRaises(RuntimeError):
                    qemu_eval.cleanup_vm_session(vm_dir, purge_disk=False)

            res = qemu_eval.cleanup_vm_session(vm_dir, purge_disk=False)
            self.assertIn(qemu_eval.EFIVARS_FILENAME, res["removed"])
            self.assertIn("vm.pid", res["removed"])
            self.assertTrue((vm_dir / qemu_eval.DISK_FILENAME).exists())

            res_purge = qemu_eval.cleanup_vm_session(vm_dir, purge_disk=True)
            self.assertIn(qemu_eval.DISK_FILENAME, res_purge["removed"])
            self.assertFalse((vm_dir / qemu_eval.DISK_FILENAME).exists())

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
