#!/usr/bin/env python3
"""KiB-level memory and per-process smaps_rollup audit tool."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from statistics import median
from typing import Any

MEMORY_CEILING_KIB = 512 * 1024
MEMORY_SAMPLE_COUNT = 5
MEMORY_INTERVAL_NS = 5_000_000_000
GRAPHICAL_TARGET = "graphical-session.target"
LOCK_UNIT = "swaylock.service"
LOCK_MARKER = "workstation-screen-locked"
BROWSER_TASKS = {
    "librewolf", "librewolf-bin", ".librewolf-wrap", ".librewolf-wrapped",
    "firefox", "firefox-bin", ".firefox-wrappe", ".firefox-wrapped",
    "chrome", "chromium", "chromium-browse", "chromium-browser",
}
LOCK_TASKS = {
    "kh-swaylock", "swaylock", "swaylock-effect", "swaylock-effects",
    ".swaylock-wrap", ".swaylock-wrapp", ".swaylock-wrapped", ".swaylock-effec",
}
REQUIRED_MEMORY_PHASES = {
    "idle": "idle-memory.json",
    "active-core": "active-core-memory.json",
}

MEMINFO_KEYS = (
    "MemTotal",
    "MemFree",
    "MemAvailable",
    "Buffers",
    "Cached",
    "Slab",
    "SReclaimable",
    "SUnreclaim",
    "KernelStack",
    "PageTables",
    "Shmem",
    "Active",
    "Inactive",
    "SwapTotal",
    "SwapFree",
)

SMAPS_KEYS = (
    "Rss",
    "Pss",
    "Pss_Anon",
    "Pss_File",
    "Pss_Shmem",
    "Shared_Clean",
    "Shared_Dirty",
    "Private_Clean",
    "Private_Dirty",
    "Swap",
    "SwapPss",
)


def parse_kib_table(
    text: str, keys: tuple[str, ...], *, include_missing: bool = True
) -> dict[str, int]:
    values = dict.fromkeys(keys, 0) if include_missing else {}
    key_set = set(keys)
    for line in text.splitlines():
        if ":" not in line:
            continue
        name, rest = line.split(":", 1)
        name = name.strip()
        if name not in key_set:
            continue
        parts = rest.strip().split()
        if not parts:
            continue
        try:
            values[name] = int(parts[0])
        except ValueError:
            continue
    return values


def audit_meminfo(text: str) -> dict[str, Any]:
    raw = parse_kib_table(text, MEMINFO_KEYS)
    mem_used_kib = max(0, raw["MemTotal"] - raw["MemAvailable"])
    swap_used_kib = max(0, raw["SwapTotal"] - raw["SwapFree"])
    kernel_reported_kib = raw["Slab"] + raw["KernelStack"] + raw["PageTables"]
    return {
        "mem_total_kib": raw["MemTotal"],
        "mem_available_kib": raw["MemAvailable"],
        "mem_used_kib": mem_used_kib,
        "mem_used_mib": round(mem_used_kib / 1024.0, 2),
        "buffers_kib": raw["Buffers"],
        "cached_kib": raw["Cached"],
        "slab_kib": raw["Slab"],
        "sreclaimable_kib": raw["SReclaimable"],
        "sunreclaim_kib": raw["SUnreclaim"],
        "kernel_stack_kib": raw["KernelStack"],
        "page_tables_kib": raw["PageTables"],
        "shmem_kib": raw["Shmem"],
        "kernel_reported_kib": kernel_reported_kib,
        "swap_used_kib": swap_used_kib,
    }


def audit_smaps(name: str, text: str) -> dict[str, Any]:
    raw = parse_kib_table(text, SMAPS_KEYS)
    private_kib = raw["Private_Clean"] + raw["Private_Dirty"]
    return {
        "name": name,
        "pss_kib": raw["Pss"],
        "pss_anon_kib": raw["Pss_Anon"],
        "pss_file_kib": raw["Pss_File"],
        "pss_shmem_kib": raw["Pss_Shmem"],
        "rss_kib": raw["Rss"],
        "private_kib": private_kib,
        "swap_pss_kib": raw["SwapPss"],
    }


def build_report(
    meminfo_text: str,
    smaps_entries: list[tuple[str, str]],
    top: int = 20,
) -> dict[str, Any]:
    sys_mem = audit_meminfo(meminfo_text)
    procs = [audit_smaps(name, txt) for name, txt in smaps_entries]
    procs.sort(key=lambda item: (-item["pss_kib"], item["name"]))
    sum_pss_kib = sum(item["pss_kib"] for item in procs)
    sum_anon_kib = sum(item["pss_anon_kib"] for item in procs)
    return {
        "system": sys_mem,
        "userspace_pss_total_kib": sum_pss_kib,
        "userspace_pss_anon_total_kib": sum_anon_kib,
        "sampled_processes": len(procs),
        "processes": procs[: max(1, top)] if top > 0 else procs,
    }


def lock_marker_present(runtime: Path) -> bool | None:
    try:
        directory = os.open(runtime, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.stat(LOCK_MARKER, dir_fd=directory, follow_symlinks=False)
        except FileNotFoundError:
            return False
        finally:
            os.close(directory)
    except OSError:
        return None
    return True


def session_states(runtime: Path) -> dict[str, str | None]:
    states = {}
    try:
        result = subprocess.run(
            ["systemctl", "--user", "show", "--property=Id,LoadState,ActiveState",
             GRAPHICAL_TARGET, LOCK_UNIT],
            env={**os.environ, "XDG_RUNTIME_DIR": str(runtime),
                 "DBUS_SESSION_BUS_ADDRESS": f"unix:path={runtime / 'bus'}"},
            capture_output=True, text=True, check=True, timeout=3,
        )
    except (OSError, subprocess.SubprocessError, UnicodeError):
        pass
    else:
        for unit in result.stdout.strip().split("\n\n"):
            fields = dict(line.split("=", 1) for line in unit.splitlines() if "=" in line)
            if fields.get("LoadState") == "loaded":
                states[fields.get("Id")] = fields.get("ActiveState")
    return {
        "graphical_state": states.get(GRAPHICAL_TARGET),
        "swaylock_state": states.get(LOCK_UNIT),
    }


def capture_memory_sample(proc: Path, runtime: Path) -> dict[str, Any]:
    before = {
        "mono_ns": time.monotonic_ns(),
        **session_states(runtime),
        "marker_present": lock_marker_present(runtime),
    }
    started = time.monotonic_ns()
    counters = parse_kib_table((proc / "meminfo").read_text(), MEMINFO_KEYS, include_missing=False)
    tasks = []
    for process in proc.iterdir():
        if not process.name.isdecimal():
            continue
        try:
            name = (process / "comm").read_text(errors="replace").rstrip("\n")
        except (FileNotFoundError, ProcessLookupError):
            continue
        except OSError:
            name = None
        tasks.append({"comm": name})
    elapsed = time.monotonic_ns() - started
    after = {
        "marker_present": lock_marker_present(runtime),
        **session_states(runtime),
        "mono_ns": time.monotonic_ns(),
    }
    return {
        "mono_start_ns": started,
        "sweep_ns": elapsed,
        "system_kib": counters,
        "tasks": tasks,
        "session_lock": {"before": before, "after": after},
    }


def capture_memory() -> dict[str, Any]:
    proc = Path("/proc")
    runtime = Path(f"/run/user/{os.geteuid()}")
    samples = []
    for _ in range(MEMORY_SAMPLE_COUNT):
        if samples:
            next_start = samples[-1]["mono_start_ns"] + MEMORY_INTERVAL_NS
            time.sleep(max(0, next_start - time.monotonic_ns()) / 1_000_000_000)
        samples.append(capture_memory_sample(proc, runtime))
    return {"mode": "memory", "samples": samples}


def counter_difference(
    counters: dict[str, Any], total_key: str, available_key: str, errors: list[str]
) -> int | None:
    for key in (total_key, available_key):
        value = counters.get(key)
        if type(value) is not int or value < 0:
            errors.append(f"{key} must be a nonnegative integer in KiB")
            return None
    total = counters[total_key]
    available = counters[available_key]
    if total_key == "MemTotal" and total == 0:
        errors.append("MemTotal must be positive")
        return None
    if available > total:
        errors.append(f"{available_key} exceeds {total_key}")
        return None
    return total - available


def read_memory_samples(path: Path, errors: list[str]) -> list[Any]:
    try:
        capture = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append("missing capture")
    except OSError as error:
        errors.append(f"could not read capture: {error}")
    except (ValueError, RecursionError) as error:
        errors.append(f"invalid JSON: {error}")
    else:
        samples = capture.get("samples") if isinstance(capture, dict) else None
        if isinstance(samples, list) and capture.get("mode") == "memory":
            if len(samples) != MEMORY_SAMPLE_COUNT:
                errors.append(f"expected {MEMORY_SAMPLE_COUNT} samples, found {len(samples)}")
            return samples
        errors.append("expected a memory capture with a samples array")
    return []


def check_desktop_tasks(tasks: Any, errors: list[str]) -> None:
    if not isinstance(tasks, list) or not tasks:
        errors.append("missing or empty tasks inventory")
        return
    for task in tasks:
        name = task.get("comm") if isinstance(task, dict) else None
        if not isinstance(name, str) or not name.strip():
            errors.append("tasks must contain a nonempty comm for every process")
            return
        name = name.strip().casefold()
        if name in LOCK_TASKS:
            errors.append("swaylock was running during an unlocked desktop measurement")
            return
        if name in BROWSER_TASKS:
            browser = "LibreWolf" if "librewolf" in name else name
            errors.append(f"{browser} was running during a browser-free measurement")
            return


def check_session_lock(
    evidence: Any,
    start: int | None,
    end: int | None,
    previous_check: int,
    errors: list[str],
) -> int:
    if not isinstance(evidence, dict):
        errors.append("missing session lock marker checks")
        return previous_check
    for side, boundary in (("before", start), ("after", end)):
        state = evidence.get(side)
        if not isinstance(state, dict):
            errors.append(f"missing {side} session lock marker check")
            continue
        if state.get("marker_present") is not False:
            errors.append(f"{side} session lock marker must be confirmed absent")
        if state.get("graphical_state") != "active" or state.get("swaylock_state") != "inactive":
            errors.append(f"{side} sweep must have an active graphical session and inactive swaylock")
        timestamp = state.get("mono_ns")
        if type(timestamp) is not int or timestamp <= previous_check:
            errors.append(f"{side} session lock check must have a fresh monotonic timestamp")
            continue
        previous_check = timestamp
        if boundary is None:
            continue
        gap = boundary - timestamp if side == "before" else timestamp - boundary
        if gap < 0:
            errors.append(f"{side} session lock check falls inside or on the wrong side of the sweep")
        elif gap >= MEMORY_INTERVAL_NS:
            errors.append(f"stale {side} session lock check")
    return previous_check


def audit_memory_phase(
    path: Path, ceiling_kib: int | None, *, previous_lock_check: int = 0
) -> dict[str, Any]:
    phase_errors: list[str] = []
    samples = []
    previous_timestamp = 0
    previous_end = 0
    for index, raw in enumerate(read_memory_samples(path, phase_errors), start=1):
        errors: list[str] = []
        sample = raw if isinstance(raw, dict) else {}
        if ceiling_kib is not None:
            check_desktop_tasks(sample.get("tasks"), errors)
        timestamp = sample.get("mono_start_ns")
        duration = sample.get("sweep_ns")
        end = None
        if type(duration) is not int or duration <= 0:
            errors.append("sweep_ns must be a positive integer")
            duration = None
        if type(timestamp) is not int or timestamp <= previous_timestamp:
            errors.append("mono_start_ns must be positive and strictly increasing")
            timestamp = None
        else:
            if previous_timestamp and timestamp - previous_timestamp < MEMORY_INTERVAL_NS:
                errors.append("memory samples must be at least 5 seconds apart")
            if timestamp < previous_end:
                errors.append("memory sample sweeps overlap")
            previous_timestamp = timestamp
            if duration is not None:
                end = timestamp + duration
                previous_end = end

        if ceiling_kib is not None:
            previous_lock_check = check_session_lock(
                sample.get("session_lock"), timestamp, end, previous_lock_check, errors
            )
        used = swap_used = None
        counters = sample.get("system_kib")
        if isinstance(counters, dict):
            used = counter_difference(counters, "MemTotal", "MemAvailable", errors)
            swap_used = counter_difference(counters, "SwapTotal", "SwapFree", errors)
        else:
            errors.append("missing or invalid system_kib")
        samples.append({
            "index": index,
            "mono_start_ns": timestamp,
            "mono_end_ns": end,
            "mem_total_kib": counters["MemTotal"] if used is not None else None,
            "used_kib": used,
            "swap_used_kib": swap_used,
            "errors": errors,
        })

    totals = {row["mem_total_kib"] for row in samples if row["mem_total_kib"] is not None}
    if len(totals) > 1:
        phase_errors.append("MemTotal changed during sampling")
    report = {
        "file": str(path), "errors": phase_errors, "samples": samples, "ceiling_kib": ceiling_kib,
        "mem_total_kib": totals.pop() if len(totals) == 1 else None,
    }
    for key in ("used_kib", "swap_used_kib"):
        values = [sample[key] for sample in samples if sample[key] is not None]
        report[key] = {
            "median": median(values) if values else None,
            "worst": max(values, default=None),
        }

    report["valid"] = not phase_errors and not any(sample["errors"] for sample in samples)
    report["passed"] = None
    if ceiling_kib is not None:
        report["last_lock_check_ns"] = previous_lock_check
        report["passed"] = report["valid"] and report["used_kib"]["worst"] <= ceiling_kib
    return report


def memory_run_errors(phases: dict[str, dict[str, Any]]) -> list[str]:
    errors = []
    totals = set()
    previous_end = 0
    for name, phase in phases.items():
        samples = phase["samples"]
        if phase["mem_total_kib"] is not None:
            totals.add(phase["mem_total_kib"])
        if not samples:
            continue
        first_start = samples[0]["mono_start_ns"]
        if first_start is not None and first_start < previous_end:
            errors.append(f"{name} must start after the previous workload")
        previous_end = samples[-1]["mono_end_ns"] or 0
    if len(totals) > 1:
        errors.append("MemTotal must match across all workloads and samples")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit system and per-process memory in KiB.")
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--meminfo", type=Path, help="Path to /proc/meminfo snapshot")
    inputs.add_argument(
        "--memory-ceiling", type=Path, metavar="RUN_DIR",
        help="Check idle and active-core memory with the browser closed. Report optional browser use separately.",
    )
    inputs.add_argument(
        "--capture-memory", action="store_true",
        help="Capture five memory sweeps from the current Linux desktop user.",
    )
    parser.add_argument("--smaps", action="append", default=[], metavar="NAME=PATH", help="Process smaps_rollup snapshot")
    parser.add_argument("--top", type=int, help="Maximum processes to include (default: 20)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    if args.meminfo is None and (args.smaps or args.top is not None):
        parser.error("--smaps and --top require --meminfo")
    if args.capture_memory:
        if sys.platform != "linux" or os.geteuid() == 0:
            parser.error("--capture-memory requires the unprivileged Linux desktop user")
        print(json.dumps(capture_memory(), indent=2))
        return 0
    if args.memory_ceiling is not None:
        phases = {}
        previous_lock_check = 0
        for phase, filename in REQUIRED_MEMORY_PHASES.items():
            phases[phase] = audit_memory_phase(
                args.memory_ceiling / filename, MEMORY_CEILING_KIB,
                previous_lock_check=previous_lock_check,
            )
            previous_lock_check = phases[phase]["last_lock_check_ns"]
        errors = memory_run_errors(phases)
        passed = not errors and all(phase["passed"] for phase in phases.values())
        browser = args.memory_ceiling / "browser-memory.json"
        if browser.exists():
            phases["active-browser"] = audit_memory_phase(browser, None)
        report = {
            "ceiling_kib": MEMORY_CEILING_KIB,
            "required_samples_per_phase": MEMORY_SAMPLE_COUNT,
            "phases": phases,
            "errors": errors,
            "passed": passed,
        }
        print(json.dumps(report, indent=2))
        return 0 if passed else 1

    meminfo_text = args.meminfo.read_text(encoding="utf-8")
    entries: list[tuple[str, str]] = []
    for spec in args.smaps:
        if "=" in spec:
            name, path_str = spec.split("=", 1)
            path = Path(path_str)
        else:
            path = Path(spec)
            name = path.stem
        entries.append((name, path.read_text(encoding="utf-8")))

    report = build_report(meminfo_text, entries, top=20 if args.top is None else args.top)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        s = report["system"]
        print(
            f"used={s['mem_used_kib']} KiB ({s['mem_used_mib']} MiB) "
            f"slab={s['slab_kib']} KiB (sunreclaim={s['sunreclaim_kib']} KiB) "
            f"pt={s['page_tables_kib']} KiB kstack={s['kernel_stack_kib']} KiB "
            f"shmem={s['shmem_kib']} KiB userspace_pss={report['userspace_pss_total_kib']} KiB"
        )
        for proc in report["processes"]:
            print(
                f"  {proc['name']}: pss={proc['pss_kib']} KiB "
                f"(anon={proc['pss_anon_kib']} file={proc['pss_file_kib']} "
                f"shmem={proc['pss_shmem_kib']}) rss={proc['rss_kib']} KiB"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
