#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import platform
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

EDK2_FIRMWARE = {
    "aarch64": "/opt/homebrew/share/qemu/edk2-aarch64-code.fd",
    "x86_64": "/opt/homebrew/share/qemu/edk2-x86_64-code.fd",
}

MEMINFO_RE = re.compile(r"^([A-Za-z0-9_()]+):\s+(\d+)\s+kB$", re.MULTILINE)
PSS_RE = re.compile(r"^Pss:\s+(\d+)\s+kB$", re.MULTILINE)


def parse_meminfo_mib(text: str) -> dict[str, Any]:
    fields: dict[str, int] = {}
    for key, val in MEMINFO_RE.findall(text):
        fields[key] = int(val)
    if "MemTotal" not in fields or "MemAvailable" not in fields:
        raise ValueError("Missing MemTotal or MemAvailable in meminfo")
    total_kb = fields["MemTotal"]
    avail_kb = fields["MemAvailable"]
    used_kb = max(0, total_kb - avail_kb)
    total_mib = round(total_kb / 1024.0, 2)
    avail_mib = round(avail_kb / 1024.0, 2)
    used_mib = round(used_kb / 1024.0, 2)
    return {
        "mem_total_mib": total_mib,
        "mem_available_mib": avail_mib,
        "mem_used_mib": used_mib,
        "sub_gib_ok": used_mib < 1024.0,
    }


def parse_smaps_pss_mib(text: str) -> float:
    m = PSS_RE.search(text)
    if not m:
        raise ValueError("Missing Pss entry in smaps_rollup")
    return round(int(m.group(1)) / 1024.0, 2)


def build_qemu_cmd(
    arch: str,
    iso: Path,
    repo: Path,
    memory_mb: int = 2048,
    cpus: int = 4,
    ssh_port: int = 2222,
    graphical: bool = False,
    firmware: str | None = None,
) -> list[str]:
    if arch not in EDK2_FIRMWARE:
        raise ValueError(f"Unsupported arch: {arch}")
    fw = firmware or EDK2_FIRMWARE[arch]
    if arch == "aarch64":
        cmd = ["qemu-system-aarch64", "-M", "virt"]
        if platform.system() == "Darwin" and platform.machine() == "arm64":
            cmd.extend(["-accel", "hvf", "-cpu", "host"])
        else:
            cmd.extend(["-cpu", "cortex-a72"])
    else:
        cmd = ["qemu-system-x86_64", "-M", "q35", "-cpu", "qemu64"]

    cmd.extend(["-m", str(memory_mb), "-smp", str(cpus), "-bios", fw])
    cmd.extend(["-drive", f"file={iso},media=cdrom,readonly=on"])
    cmd.extend(
        [
            "-virtfs",
            f"local,path={repo},mount_tag=dotfiles,security_model=none,readonly=on",
        ]
    )
    cmd.extend(
        [
            "-netdev",
            f"user,id=net0,hostfwd=tcp:127.0.0.1:{ssh_port}-:22",
            "-device",
            "virtio-net-pci,netdev=net0",
        ]
    )
    if graphical:
        cmd.extend(["-device", "virtio-gpu-pci", "-display", "cocoa"])
    else:
        cmd.extend(["-nographic", "-serial", "mon:stdio"])
    return cmd


def guest_eval_script() -> str:
    return (
        "set -eu\n"
        "mkdir -p /mnt/dotfiles\n"
        "mount -t 9p -o trans=virtio,version=9p2000.L dotfiles /mnt/dotfiles\n"
        'nix --extra-experimental-features "nix-command flakes" flake metadata /mnt/dotfiles\n'
        "grep -E '^(MemTotal|MemAvailable):' /proc/meminfo\n"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QEMU NixOS evaluation and MiB memory parser.")
    parser.add_argument("--arch", choices=("aarch64", "x86_64"), default="x86_64")
    parser.add_argument("--iso", type=Path)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--memory-mb", type=int, default=2048)
    parser.add_argument("--cpus", type=int, default=4)
    parser.add_argument("--ssh-port", type=int, default=2222)
    parser.add_argument("--graphical", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--parse-meminfo", type=Path)
    parser.add_argument("--guest-script", action="store_true")
    args = parser.parse_args(argv)

    if args.parse_meminfo:
        res = parse_meminfo_mib(args.parse_meminfo.read_text(encoding="utf-8"))
        print(json.dumps(res, indent=2))
        return 0 if res["sub_gib_ok"] else 1

    if args.guest_script:
        print(guest_eval_script(), end="")
        return 0

    if not args.iso:
        parser.error("--iso is required when launching or dry-running QEMU")

    cmd = build_qemu_cmd(
        arch=args.arch,
        iso=args.iso,
        repo=args.repo.resolve(),
        memory_mb=args.memory_mb,
        cpus=args.cpus,
        ssh_port=args.ssh_port,
        graphical=args.graphical,
    )
    if args.dry_run:
        print(json.dumps({"cmd": cmd}, indent=2))
        return 0

    proc = subprocess.run(cmd, check=False)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
