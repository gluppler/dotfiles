#!/usr/bin/env python3
"""KiB-level memory and per-process smaps_rollup audit tool."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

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


def parse_kib_table(text: str, keys: tuple[str, ...]) -> dict[str, int]:
    values = {k: 0 for k in keys}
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit system and per-process memory in KiB.")
    parser.add_argument("--meminfo", type=Path, required=True, help="Path to /proc/meminfo snapshot")
    parser.add_argument("--smaps", action="append", default=[], metavar="NAME=PATH", help="Process smaps_rollup snapshot")
    parser.add_argument("--top", type=int, default=20, help="Maximum processes to include")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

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

    report = build_report(meminfo_text, entries, top=args.top)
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
