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


class MemoryCeilingTests(unittest.TestCase):
    PHASES = {
        "idle": "idle-memory.json",
        "active-core": "active-core-memory.json",
        "active-browser": "browser-memory.json",
    }

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.capture_dir = Path(directory.name)
        self.captures = {
            phase: {
                "mode": "memory",
                "samples": [
                    {
                        "mono_start_ns": 10_000_000_000 + run * 150_000_000_000 + index * 5_000_000_000,
                        "sweep_ns": 200_000_000,
                        "system_kib": {
                            "MemTotal": 2_000_000,
                            "MemAvailable": 1_475_712,
                            "SwapTotal": 2048,
                            "SwapFree": 2048 - index,
                            "Cached": 900_000,
                            "SReclaimable": 200_000,
                            "UsedEstimate": 9000,
                            "SwapUsed": 9000,
                        },
                        "tasks": [{"comm": "niri", "kib": {"Pss": 700_000}}],
                    }
                    for index in range(5)
                ],
                "system_summary_kib": {"UsedEstimate": {"median": 9000, "max": 9000}},
            }
            for run, phase in enumerate(self.PHASES)
        }

    def write_captures(self) -> None:
        for phase, filename in self.PHASES.items():
            path = self.capture_dir / filename
            if phase in self.captures:
                path.write_text(json.dumps(self.captures[phase]), encoding="utf-8")
            else:
                path.unlink(missing_ok=True)

    def run_ceiling(self) -> tuple[int, dict]:
        proc = subprocess.run(
            [
                sys.executable,
                "-B",
                str(ROOT / "tools/mem_kib_audit.py"),
                "--memory-ceiling",
                str(self.capture_dir),
            ],
            capture_output=True,
            text=True,
        )
        self.assertTrue(proc.stdout, proc.stderr)
        return proc.returncode, json.loads(proc.stdout)

    def test_exact_ceiling_passes_with_cache_pss_and_swap_reported_separately(self) -> None:
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        self.assertEqual(report["ceiling_kib"], 524288)
        self.assertEqual(set(report["phases"]), set(self.PHASES))
        for key, phase in report["phases"].items():
            self.assertTrue(phase["valid"])
            self.assertEqual(phase["ceiling_kib"], None if key == "active-browser" else 524288)
            self.assertEqual(len(phase["samples"]), 5)
            self.assertEqual(phase["used_kib"], {"median": 524288, "worst": 524288})
            self.assertEqual(phase["swap_used_kib"], {"median": 2, "worst": 4})
            self.assertEqual([row["swap_used_kib"] for row in phase["samples"]], [0, 1, 2, 3, 4])

    def test_idle_and_core_pass_without_a_browser_capture(self) -> None:
        del self.captures["active-browser"]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        self.assertEqual(set(report["phases"]), {"idle", "active-core"})

    def test_browser_peak_is_visible_without_a_limit(self) -> None:
        sample = self.captures["active-browser"]["samples"][-1]
        sample["system_kib"]["MemAvailable"] = 500_000
        sample["tasks"] = [{"comm": ".librewolf-wrap"}]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        browser = report["phases"]["active-browser"]
        self.assertTrue(browser["valid"])
        self.assertIsNone(browser["passed"])
        self.assertEqual(browser["used_kib"], {"median": 524288, "worst": 1500000})

    def test_browser_capture_still_needs_consistent_counters(self) -> None:
        self.captures["active-browser"]["samples"][2]["system_kib"]["MemTotal"] -= 1
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertEqual(report["errors"], [])
        browser = report["phases"]["active-browser"]
        self.assertFalse(browser["valid"])
        self.assertIn("MemTotal", " ".join(browser["errors"]))

    def test_browser_in_a_required_workload_invalidates_the_measurement(self) -> None:
        for name, command in (
            ("idle", "librewolf"), ("active-core", ".librewolf-wrap"),
            ("idle", "LibreWolf"), ("active-core", ".librewolf-wrapped"),
        ):
            with self.subTest(name=name):
                sample = self.captures[name]["samples"][2]
                sample["tasks"].append({"comm": command})
                self.write_captures()
                code, report = self.run_ceiling()
                self.assertEqual(code, 1)
                phase = report["phases"][name]
                self.assertFalse(phase["valid"])
                self.assertIn("LibreWolf", " ".join(phase["samples"][2]["errors"]))
                sample["tasks"].pop()

    def test_reusing_idle_capture_for_active_core_fails(self) -> None:
        self.captures["active-core"] = self.captures["idle"]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("active-core", " ".join(report["errors"]))

    def test_browser_free_samples_require_process_names(self) -> None:
        idle = self.captures["idle"]["samples"]
        del idle[0]["tasks"]
        for row, tasks in zip(idle[1:], (None, {}, [], [{"comm": "niri"}, {"comm": None}])):
            row["tasks"] = tasks
        core = self.captures["active-core"]["samples"]
        for row, task in zip(core, (None, {}, {"comm": 4}, {"comm": ""}, {"comm": "  "})):
            row["tasks"] = [task]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        for phase in ("idle", "active-core"):
            for sample in report["phases"][phase]["samples"]:
                self.assertIn("tasks", " ".join(sample["errors"]))
                self.assertEqual(sample["used_kib"], 524288)

    def test_core_must_wait_for_the_last_idle_sweep_to_finish(self) -> None:
        last = self.captures["idle"]["samples"][-1]
        first = self.captures["active-core"]["samples"][0]
        end = last["mono_start_ns"] + last["sweep_ns"]
        first["mono_start_ns"] = end - 1
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("active-core", " ".join(report["errors"]))
        first["mono_start_ns"] = end
        self.write_captures()
        self.assertEqual(self.run_ceiling()[0], 0)

    def test_missing_or_impossible_sweep_durations_fail(self) -> None:
        rows = self.captures["active-core"]["samples"]
        del rows[0]["sweep_ns"]
        for row, duration in zip(rows[1:], (None, True, -1, 0)):
            row["sweep_ns"] = duration
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        for sample in report["phases"]["active-core"]["samples"]:
            self.assertIn("sweep_ns", " ".join(sample["errors"]))

    def test_overlapping_sweeps_fail_even_when_starts_are_spaced(self) -> None:
        self.captures["idle"]["samples"][0]["sweep_ns"] = 5_000_000_001
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("overlap", " ".join(report["phases"]["idle"]["samples"][1]["errors"]))

    def test_invalid_optional_sweep_cannot_change_the_desktop_verdict(self) -> None:
        self.captures["active-browser"]["samples"][3]["sweep_ns"] = "unknown"
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        self.assertFalse(report["phases"]["active-browser"]["valid"])

    def test_required_workloads_in_reverse_order_fail(self) -> None:
        captures = self.captures
        captures["idle"], captures["active-core"] = captures["active-core"], captures["idle"]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("active-core", " ".join(report["errors"]))

    def test_memory_observations_must_span_full_intervals(self) -> None:
        self.captures["idle"]["samples"][2]["mono_start_ns"] -= 1
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("5 seconds", " ".join(report["phases"]["idle"]["samples"][2]["errors"]))

    def test_total_ram_must_match_between_required_workloads(self) -> None:
        for sample in self.captures["active-core"]["samples"]:
            sample["system_kib"]["MemTotal"] -= 1
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        self.assertIn("MemTotal", " ".join(report["errors"]))

    def test_spike_fails_each_required_phase_even_when_median_and_input_summary_pass(self) -> None:
        for phase in ("idle", "active-core"):
            with self.subTest(phase=phase):
                fields = self.captures[phase]["samples"][4]["system_kib"]
                fields["MemAvailable"] -= 1
                self.write_captures()
                code, report = self.run_ceiling()
                self.assertEqual(code, 1)
                self.assertFalse(report["passed"])
                self.assertEqual(report["phases"][phase]["used_kib"], {"median": 524288, "worst": 524289})
                self.assertEqual(report["phases"][phase]["samples"][4]["used_kib"], 524289)
                self.assertFalse(report["phases"][phase]["passed"])
                self.assertTrue(report["phases"][phase]["valid"])
                fields["MemAvailable"] += 1

    def test_missing_short_and_empty_captures_fail_with_phase_errors(self) -> None:
        del self.captures["idle"]
        self.captures["active-core"]["samples"].pop()
        self.captures["active-browser"]["samples"].clear()
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        phases = report["phases"]
        self.assertIn("missing", " ".join(phases["idle"]["errors"]))
        self.assertIn("expected 5", " ".join(phases["active-core"]["errors"]))
        self.assertIn("expected 5", " ".join(phases["active-browser"]["errors"]))
        self.assertIsNone(phases["idle"]["used_kib"]["worst"])
        self.assertEqual(len(phases["active-core"]["samples"]), 4)

    def test_extra_sample_is_reported_and_cannot_hide_a_spike(self) -> None:
        capture = self.captures["active-core"]
        extra = dict(capture["samples"][-1])
        extra["mono_start_ns"] += 5_000_000_000
        extra["system_kib"] = {**extra["system_kib"], "MemAvailable": 1_475_711}
        capture["samples"].append(extra)
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        core = report["phases"]["active-core"]
        self.assertIn("expected 5", " ".join(core["errors"]))
        self.assertEqual(core["used_kib"]["worst"], 524289)
        self.assertEqual(len(core["samples"]), 6)

    def test_invalid_samples_do_not_discard_independent_values(self) -> None:
        samples = self.captures["idle"]["samples"]
        del samples[0]["system_kib"]["MemAvailable"]
        samples[1]["system_kib"]["MemTotal"] = True
        samples[2]["system_kib"]["MemAvailable"] = 2_000_001
        samples[3]["system_kib"]["SwapFree"] = -1
        samples[3]["system_kib"]["MemAvailable"] = 1_475_711
        samples[4]["system_kib"]["SwapFree"] = 2049
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        idle = report["phases"]["idle"]
        self.assertEqual(idle["used_kib"]["worst"], 524289)
        self.assertEqual(idle["swap_used_kib"]["worst"], 2)
        self.assertTrue(all(row["errors"] for row in idle["samples"]))
        self.assertIsNone(idle["samples"][0]["used_kib"])
        self.assertEqual(idle["samples"][0]["swap_used_kib"], 0)
        self.assertIsNone(idle["samples"][3]["swap_used_kib"])

    def test_wrong_mode_bad_shape_and_repeated_sample_fail(self) -> None:
        self.captures["idle"]["mode"] = "cpu"
        self.captures["active-core"]["samples"] = {}
        samples = self.captures["active-browser"]["samples"]
        samples[4] = samples[3]
        self.write_captures()
        code, report = self.run_ceiling()
        self.assertEqual(code, 1)
        phases = report["phases"]
        self.assertTrue(phases["idle"]["errors"])
        self.assertTrue(phases["active-core"]["errors"])
        self.assertTrue(phases["active-browser"]["samples"][4]["errors"])

    def test_unreadable_browser_report_is_invalid_but_does_not_set_the_verdict(self) -> None:
        self.write_captures()
        (self.capture_dir / self.PHASES["active-browser"]).write_text(
            '{"mode": "memory", "samples": [', encoding="utf-8"
        )
        code, report = self.run_ceiling()
        self.assertEqual(code, 0)
        self.assertTrue(report["passed"])
        browser = report["phases"]["active-browser"]
        self.assertFalse(browser["valid"])
        self.assertIsNone(browser["passed"])
        self.assertIn("invalid JSON", " ".join(browser["errors"]))


if __name__ == "__main__":
    unittest.main()
