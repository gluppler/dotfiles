import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import qemu_eval


class QemuEvalTests(unittest.TestCase):
    def test_build_qemu_cmd_for_both_architectures(self) -> None:
        iso = Path("/tmp/nixos.iso")
        repo = Path("/tmp/repo")
        arm_cmd = qemu_eval.build_qemu_cmd("aarch64", iso, repo, memory_mb=2048, cpus=4)
        self.assertEqual(arm_cmd[0], "qemu-system-aarch64")
        self.assertIn("edk2-aarch64-code.fd", " ".join(arm_cmd))
        self.assertIn("mount_tag=dotfiles", " ".join(arm_cmd))

        x86_cmd = qemu_eval.build_qemu_cmd("x86_64", iso, repo, memory_mb=2048, cpus=2, graphical=True)
        self.assertEqual(x86_cmd[0], "qemu-system-x86_64")
        self.assertIn("q35", x86_cmd)
        self.assertIn("cocoa", x86_cmd)

    def test_parse_meminfo_mib_and_smaps_pss_boundaries(self) -> None:
        sample_ok = "MemTotal:       2048000 kB\nMemFree:         512000 kB\nMemAvailable:   1536000 kB\n"
        res_ok = qemu_eval.parse_meminfo_mib(sample_ok)
        self.assertEqual(res_ok["mem_used_mib"], 500.0)
        self.assertTrue(res_ok["sub_gib_ok"])

        sample_high = "MemTotal:       2048000 kB\nMemAvailable:    512000 kB\n"
        res_high = qemu_eval.parse_meminfo_mib(sample_high)
        self.assertEqual(res_high["mem_used_mib"], 1500.0)
        self.assertFalse(res_high["sub_gib_ok"])

        smaps = "Rss:               65536 kB\nPss:               49152 kB\n"
        self.assertEqual(qemu_eval.parse_smaps_pss_mib(smaps), 48.0)


if __name__ == "__main__":
    unittest.main()
