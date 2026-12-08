import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import mem_kib_audit


MEMINFO_SAMPLE = """MemTotal:        2048000 kB
MemFree:          900000 kB
MemAvailable:    1600000 kB
Buffers:           20000 kB
Cached:           500000 kB
Slab:              64000 kB
SReclaimable:      40000 kB
SUnreclaim:        24000 kB
KernelStack:        4096 kB
PageTables:         8192 kB
Shmem:             12000 kB
SwapTotal:        524288 kB
SwapFree:         524288 kB
"""

SMAPS_NIRI = """Rss:               60000 kB
Pss:               45000 kB
Pss_Anon:          30000 kB
Pss_File:          12000 kB
Pss_Shmem:          3000 kB
Private_Clean:     10000 kB
Private_Dirty:     28000 kB
Swap:                  0 kB
SwapPss:               0 kB
"""

SMAPS_SHELL = """Rss:               24000 kB
Pss:               15000 kB
Pss_Anon:          10000 kB
Pss_File:           5000 kB
Pss_Shmem:             0 kB
Private_Clean:      4000 kB
Private_Dirty:     10000 kB
Swap:                  0 kB
SwapPss:               0 kB
"""


class MemKibAuditTests(unittest.TestCase):
    def test_build_report_computes_kib_totals_and_ranking(self) -> None:
        report = mem_kib_audit.build_report(
            MEMINFO_SAMPLE,
            [("shell", SMAPS_SHELL), ("niri", SMAPS_NIRI)],
        )
        sys_mem = report["system"]
        self.assertEqual(sys_mem["mem_used_kib"], 448000)
        self.assertEqual(sys_mem["slab_kib"], 64000)
        self.assertEqual(sys_mem["sunreclaim_kib"], 24000)
        self.assertEqual(sys_mem["kernel_reported_kib"], 76288)
        self.assertEqual(report["userspace_pss_total_kib"], 60000)
        self.assertEqual(report["userspace_pss_anon_total_kib"], 40000)
        self.assertEqual(report["sampled_processes"], 2)
        self.assertEqual(report["processes"][0]["name"], "niri")

    def test_cache_and_sampled_processes_are_independent_totals(self) -> None:
        report = mem_kib_audit.build_report(
            MEMINFO_SAMPLE.replace("1600000 kB", "2010000 kB"),
            [("niri", SMAPS_NIRI)],
        )
        self.assertGreater(report["userspace_pss_total_kib"], report["system"]["mem_used_kib"])
        self.assertNotIn("kernel_and_unaccounted_kib", report)
        self.assertEqual(report["system"]["cached_kib"], 500000)
        self.assertEqual(report["system"]["buffers_kib"], 20000)
        self.assertEqual(report["sampled_processes"], 1)

    def test_cli_json_output(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            mem_p = td_path / "meminfo"
            smaps_p = td_path / "niri.smaps"
            mem_p.write_text(MEMINFO_SAMPLE, encoding="utf-8")
            smaps_p.write_text(SMAPS_NIRI, encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(ROOT / "tools/mem_kib_audit.py"),
                    "--meminfo",
                    str(mem_p),
                    "--smaps",
                    f"niri={smaps_p}",
                    "--json",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            parsed = json.loads(proc.stdout)
            self.assertEqual(parsed["system"]["mem_used_kib"], 448000)
            self.assertEqual(parsed["processes"][0]["pss_kib"], 45000)


if __name__ == "__main__":
    unittest.main()
