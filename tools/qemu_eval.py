#!/usr/bin/env python3
from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import json
import os
import platform
import re
import signal
import subprocess
from pathlib import Path
from typing import Any, Iterator

DEFAULT_VM_DIR = Path("/tmp/dotfiles-nixos-vm")
LOCK_FILENAME = "nixos-vm.lock"
DISK_FILENAME = "nixos-vm.qcow2"
EFIVARS_FILENAME = "nixos-efivars.fd"

EDK2_CANDIDATES = {
    "aarch64": (
        "/opt/homebrew/share/qemu/edk2-aarch64-code.fd",
        "/usr/local/share/qemu/edk2-aarch64-code.fd",
        "/usr/share/AAVMF/AAVMF_CODE.fd",
    ),
    "x86_64": (
        "/opt/homebrew/share/qemu/edk2-x86_64-code.fd",
        "/usr/local/share/qemu/edk2-x86_64-code.fd",
        "/usr/share/OVMF/OVMF_CODE.fd",
    ),
}

MEMINFO_RE = re.compile(r"^([A-Za-z0-9_()]+):\s+(\d+)\s+kB\r?$", re.MULTILINE)
SMAPS_RE = re.compile(r"^(Pss|Rss):\s+(\d+)\s+kB\r?$", re.MULTILINE)
MEMORY_BUDGETS = {"idle": (384, 512), "active": (640, 900)}
COMPONENT_PSS_BUDGETS = {"compositor": (96, 128), "quickshell": (128, 160), "services": (128, 160)}


def resolve_firmware(arch: str, firmware: str | None = None) -> str:
    if firmware:
        return firmware
    candidates = EDK2_CANDIDATES[arch]
    for cand in candidates:
        if Path(cand).is_file():
            return cand
    return candidates[0]


def parse_meminfo_mib(
    text: str, target_mib: float | None = None, *, phase: str = "idle"
) -> dict[str, Any]:
    default_target, ceiling = MEMORY_BUDGETS[phase]
    target = default_target if target_mib is None else target_mib
    fields: dict[str, int] = {}
    for key, val in MEMINFO_RE.findall(text):
        fields[key] = int(val)
    if "MemTotal" not in fields or "MemAvailable" not in fields:
        raise ValueError("Missing MemTotal or MemAvailable in meminfo")
    total_kb = fields["MemTotal"]
    avail_kb = fields["MemAvailable"]
    if avail_kb > total_kb:
        raise ValueError("MemAvailable cannot exceed MemTotal")
    used_kb = total_kb - avail_kb
    total_mib = round(total_kb / 1024.0, 2)
    avail_mib = round(avail_kb / 1024.0, 2)
    used_mib = round(used_kb / 1024.0, 2)
    return {
        "phase": phase,
        "mem_total_mib": total_mib,
        "mem_available_mib": avail_mib,
        "mem_used_kib": used_kb,
        "mem_used_mib": used_mib,
        "sub_gib_ok": used_kb < 1024 * 1024,
        "target_mib": target,
        "target_mib_ok": used_kb <= target * 1024,
        "hard_ceiling_mib": ceiling,
        "hard_ceiling_ok": used_kb < ceiling * 1024,
    }


def parse_smaps_pss_mib(text: str) -> float:
    pss = [int(value) for key, value in SMAPS_RE.findall(text) if key == "Pss"]
    if not pss:
        raise ValueError("Missing Pss entry in smaps_rollup")
    return round(sum(pss) / 1024.0, 2)


def parse_component_mib(paths: list[Path], component: str) -> dict[str, Any]:
    if not paths or len({path.resolve() for path in paths}) != len(paths):
        raise ValueError("Supply one distinct smaps_rollup capture per process")
    processes = []
    pss_kib = 0
    for path in paths:
        matches = SMAPS_RE.findall(path.read_text(encoding="utf-8"))
        totals = {key: int(value) for key, value in matches}
        if len(matches) != 2 or totals.keys() != {"Pss", "Rss"} or totals["Pss"] > totals["Rss"]:
            raise ValueError(f"Expected one valid Pss and Rss pair in {path}")
        pss_kib += totals["Pss"]
        processes.append({
            "capture": str(path),
            "pss_mib": round(totals["Pss"] / 1024.0, 2),
            "rss_mib": round(totals["Rss"] / 1024.0, 2),
        })
    target, ceiling = COMPONENT_PSS_BUDGETS[component]
    return {
        "component": component,
        "pss_kib": pss_kib,
        "pss_mib": round(pss_kib / 1024.0, 2),
        "target_pss_mib": target,
        "target_pss_ok": pss_kib <= target * 1024,
        "hard_pss_ceiling_mib": ceiling,
        "hard_ceiling_ok": pss_kib <= ceiling * 1024,
        "processes": processes,
    }


def _vm_artifacts(vm_dir: Path) -> set[Path]:
    return {
        path for path in (
            vm_dir / DISK_FILENAME, vm_dir / EFIVARS_FILENAME, *vm_dir.glob("*.pid"), *vm_dir.glob("*.sock"),
        ) if path.is_file() or path.is_socket() or path.is_symlink()
    }


@contextmanager
def vm_session_lock(vm_dir: Path = DEFAULT_VM_DIR, owner: str = "unknown") -> Iterator[Path]:
    vm_dir.mkdir(parents=True, exist_ok=True)
    lock_path = vm_dir / LOCK_FILENAME
    fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError("Another NixOS VM session is already active") from exc
        existing = _vm_artifacts(vm_dir)
        try:
            os.ftruncate(fd, 0)
            payload = json.dumps({"pid": os.getpid(), "owner": owner})
            os.write(fd, payload.encode("utf-8"))
            yield lock_path
        finally:
            try:
                for artifact in _vm_artifacts(vm_dir) - existing:
                    artifact.unlink(missing_ok=True)
            finally:
                os.ftruncate(fd, 0)
    finally:
        os.close(fd)


def _cleanup_vm_files(vm_dir: Path, purge_disk: bool) -> dict[str, Any]:
    removed: list[str] = []
    targets = _vm_artifacts(vm_dir)
    if not purge_disk:
        targets.discard(vm_dir / DISK_FILENAME)
    for target in targets:
        target.unlink(missing_ok=True)
        removed.append(target.name)
    return {
        "vm_dir": str(vm_dir), "removed": sorted(removed), "purged_disk": DISK_FILENAME in removed,
    }


def cleanup_vm_session(vm_dir: Path = DEFAULT_VM_DIR, purge_disk: bool = False) -> dict[str, Any]:
    if not vm_dir.exists():
        return {"vm_dir": str(vm_dir), "removed": [], "purged_disk": False}
    with vm_session_lock(vm_dir, owner="cleanup"):
        return _cleanup_vm_files(vm_dir, purge_disk)


def build_qemu_cmd(
    arch: str,
    iso: Path | None,
    repo: Path,
    memory_mb: int = 2048,
    cpus: int = 4,
    ssh_port: int = 2222,
    graphical: bool = False,
    headless_gpu: bool = False,
    disk: Path | None = None,
    efivars: Path | None = None,
    firmware: str | None = None,
) -> list[str]:
    if arch not in EDK2_CANDIDATES:
        raise ValueError(f"Unsupported arch: {arch}")
    if iso is None and disk is None:
        raise ValueError("Either iso or disk must be provided")
    fw = resolve_firmware(arch, firmware)
    if arch == "aarch64":
        cmd = ["qemu-system-aarch64", "-M", "virt"]
        if platform.system() == "Darwin" and platform.machine() == "arm64":
            cmd.extend(["-accel", "hvf", "-cpu", "host"])
        else:
            cmd.extend(["-cpu", "cortex-a72"])
    else:
        cmd = ["qemu-system-x86_64", "-M", "q35", "-cpu", "qemu64"]

    cmd.extend(["-m", str(memory_mb), "-smp", str(cpus)])
    cmd.extend(["-drive", f"if=pflash,format=raw,readonly=on,file={fw}"])
    if efivars is not None:
        cmd.extend(["-drive", f"if=pflash,format=raw,file={efivars}"])
    if disk is not None:
        cmd.extend(
            [
                "-drive",
                f"id=hd0,if=none,format=qcow2,file={disk}",
                "-device",
                "virtio-blk-pci,drive=hd0",
            ]
        )
    if iso is not None:
        cmd.extend(
            [
                "-device",
                "virtio-scsi-pci,id=scsi0",
                "-drive",
                f"id=cd0,if=none,format=raw,media=cdrom,readonly=on,file={iso}",
                "-device",
                "scsi-cd,drive=cd0,bus=scsi0.0",
            ]
        )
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
    elif headless_gpu:
        cmd.extend(["-device", "virtio-gpu-pci", "-display", "none", "-serial", "stdio"])
    else:
        cmd.extend(["-nographic", "-serial", "mon:stdio"])
    return cmd


def guest_eval_script() -> str:
    return (
        "set -eu\n"
        "mkdir -p /mnt/dotfiles\n"
        "mount -t 9p -o trans=virtio,version=9p2000.L,ro dotfiles /mnt/dotfiles\n"
        'nix --extra-experimental-features "nix-command flakes" flake metadata /mnt/dotfiles\n'
        "grep -E '^(MemTotal|MemAvailable):' /proc/meminfo\n"
    )


def _terminate_session(signum: int, _frame: Any) -> None:
    signal.signal(signum, signal.SIG_IGN)
    raise SystemExit(128 + signum)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QEMU NixOS evaluation and MiB memory parser.")
    parser.add_argument("--arch", choices=("aarch64", "x86_64"), default="x86_64")
    parser.add_argument("--iso", type=Path)
    parser.add_argument("--disk", type=Path)
    parser.add_argument("--efivars", type=Path)
    parser.add_argument("--vm-dir", type=Path, default=DEFAULT_VM_DIR)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--memory-mb", type=int, default=2048)
    parser.add_argument("--cpus", type=int, default=4)
    parser.add_argument("--ssh-port", type=int, default=2222)
    parser.add_argument("--firmware", type=str, default=None)
    parser.add_argument("--target-mib", type=float)
    parser.add_argument("--memory-phase", choices=tuple(MEMORY_BUDGETS), default="idle")
    parser.add_argument("--graphical", action="store_true")
    parser.add_argument("--headless-gpu", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--cleanup", action="store_true")
    parser.add_argument(
        "--purge-disk", action="store_true",
        help="Remove the disposable VM disk during cleanup or when QEMU exits",
    )
    parser.add_argument("--parse-meminfo", type=Path)
    parser.add_argument("--parse-smaps-rollup", type=Path, action="append")
    parser.add_argument("--component", choices=tuple(COMPONENT_PSS_BUDGETS))
    parser.add_argument("--guest-script", action="store_true")
    args = parser.parse_args(argv)

    if args.cleanup or not (args.parse_meminfo or args.parse_smaps_rollup or args.guest_script or args.dry_run):
        canonical = DEFAULT_VM_DIR.resolve()
        for actual, expected in (
            (args.vm_dir, canonical),
            (args.disk, canonical / DISK_FILENAME),
            (args.efivars, canonical / EFIVARS_FILENAME),
        ):
            if actual is not None and actual.resolve() != expected:
                parser.error(f"Use the shared NixOS VM path {expected}")

    if args.cleanup:
        res = cleanup_vm_session(args.vm_dir, purge_disk=args.purge_disk)
        print(json.dumps(res, indent=2))
        return 0

    if args.parse_meminfo:
        res = parse_meminfo_mib(
            args.parse_meminfo.read_text(encoding="utf-8"), args.target_mib, phase=args.memory_phase
        )
        print(json.dumps(res, indent=2))
        return 0 if res["hard_ceiling_ok"] else 1

    if args.parse_smaps_rollup:
        if args.component is None:
            parser.error("--parse-smaps-rollup requires --component")
        res = parse_component_mib(args.parse_smaps_rollup, args.component)
        print(json.dumps(res, indent=2))
        return 0 if res["hard_ceiling_ok"] else 1

    if args.guest_script:
        print(guest_eval_script(), end="")
        return 0

    if not args.iso and not args.disk:
        parser.error("--iso or --disk is required when launching or dry-running QEMU")

    cmd = build_qemu_cmd(
        arch=args.arch,
        iso=args.iso,
        repo=args.repo.resolve(),
        memory_mb=args.memory_mb,
        cpus=args.cpus,
        ssh_port=args.ssh_port,
        graphical=args.graphical,
        headless_gpu=args.headless_gpu,
        disk=args.disk,
        efivars=args.efivars,
        firmware=args.firmware,
    )
    if args.dry_run:
        print(json.dumps({"cmd": cmd}, indent=2))
        return 0

    with vm_session_lock(args.vm_dir):
        previous_handler = signal.signal(signal.SIGTERM, _terminate_session)
        try:
            proc = subprocess.Popen(cmd)
            try:
                return proc.wait()
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.wait()
        finally:
            try:
                _cleanup_vm_files(args.vm_dir, purge_disk=args.purge_disk)
            finally:
                signal.signal(signal.SIGTERM, previous_handler)


if __name__ == "__main__":
    raise SystemExit(main())
