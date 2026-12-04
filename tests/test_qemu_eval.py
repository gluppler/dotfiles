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
