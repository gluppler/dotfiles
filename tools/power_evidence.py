#!/usr/bin/env python3
"""Read-only unprivileged Linux AC/battery power evidence capture and comparison."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import errno
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any, Callable

POWER_SERVICES = (
    "tlp.service",
    "thermald.service",
    "power-profiles-daemon.service",
    "upower.service",
    "tlp-pd.service",
    "tuned.service",
)

VALID_BATTERY_STATUSES = frozenset({"Discharging", "Charging", "Full", "Not charging"})


def _is_valid_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def _whole_system_result(
    status: str,
    *,
    available: bool = False,
    method: str | None = None,
    watts: float | None = None,
    inst_before: float | None = None,
    inst_after: float | None = None,
) -> dict[str, Any]:
    return {
        "scope": "whole_system",
        "available": available,
        "status": status,
        "method": method,
        "watts": watts,
        "instantaneous_watts_before": inst_before,
        "instantaneous_watts_after": inst_after,
    }


def _package_result(
    status: str,
    *,
    available: bool = False,
    watts: float | None = None,
    wrapped: bool = False,
    domains: dict[str, str] | None = None,
    observed_labels: list[str] | None = None,
    skipped_duplicate_transports: dict[str, str] | None = None,
) -> dict[str, Any]:
    return {
        "scope": "cpu_package",
        "available": available,
        "status": status,
        "watts": watts,
        "wrapped": wrapped,
        "domains": {} if domains is None else domains,
        "observed_labels": [] if observed_labels is None else observed_labels,
        "skipped_duplicate_transports": (
            {} if skipped_duplicate_transports is None else skipped_duplicate_transports
        ),
    }


def _backlight_reading_valid(info: Any) -> bool:
    if not isinstance(info, dict):
        return False
    values = [
        val
        for val in (info.get("actual_brightness"), info.get("brightness"))
        if _is_valid_int(val)
    ]
    if not values or any(val < 0 for val in values):
        return False
    max_b = info.get("max_brightness")
    if max_b is not None:
        if not _is_valid_int(max_b) or max_b <= 0:
            return False
        if any(val > max_b for val in values):
            return False
    return True


def _displays_readable(displays: dict[str, Any]) -> bool:
    return bool(displays) and all(
        isinstance(info, dict)
        and isinstance(info.get("status"), str)
        and bool(info["status"].strip())
        for info in displays.values()
    )


def _read_text_status(path: Path) -> tuple[str | None, str, int | None]:
    try:
        return path.read_text(encoding="utf-8", errors="replace"), "ok", None
    except FileNotFoundError:
        return None, "missing", errno.ENOENT
    except PermissionError as exc:
        return None, "unreadable_unprivileged", exc.errno or errno.EACCES
    except OSError as exc:
        return None, "read_error", exc.errno


def _read_scalar_str(path: Path) -> str | None:
    text, status, _ = _read_text_status(path)
    if status != "ok" or text is None:
        return None
    stripped = text.strip()
    return stripped if stripped else None


def _parse_int(raw: str | None) -> int | None:
    if raw is None:
        return None
    try:
        return int(raw.strip())
    except ValueError:
        return None


def _read_scalar_int(path: Path) -> int | None:
    return _parse_int(_read_scalar_str(path))


def parse_proc_stat_cpu(text: str) -> dict[str, int] | None:
    for line in text.splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[0] == "cpu":
            try:
                vals = [int(item) for item in parts[1:]]
            except ValueError:
                return None
            user = vals[0]
            nice = vals[1]
            system = vals[2]
            idle = vals[3]
            iowait = vals[4] if len(vals) > 4 else 0
            irq = vals[5] if len(vals) > 5 else 0
            softirq = vals[6] if len(vals) > 6 else 0
            steal = vals[7] if len(vals) > 7 else 0
            busy = user + nice + system + irq + softirq + steal
            idle_total = idle + iowait
            return {"busy": busy, "idle": idle_total, "total": busy + idle_total}
    return None


def parse_systemctl_show(text: str) -> dict[str, dict[str, str]]:
    services: dict[str, dict[str, str]] = {}
    blocks = [block.strip() for block in text.strip().split("\n\n") if block.strip()]
    for block in blocks:
        entry: dict[str, str] = {}
        for line in block.splitlines():
            if "=" not in line:
                continue
            key, val = line.split("=", 1)
            entry[key.strip()] = val.strip()
        unit_id = entry.get("Id")
        if unit_id:
            services[unit_id] = {
                "load_state": entry.get("LoadState", "unknown"),
                "active_state": entry.get("ActiveState", "unknown"),
            }
    return services


def _default_service_reader() -> dict[str, dict[str, str]] | None:
    try:
        proc = subprocess.run(
            [
                "systemctl",
                "show",
                "--property=Id,LoadState,ActiveState",
                *POWER_SERVICES,
            ],
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    parsed = parse_systemctl_show(proc.stdout)
    return parsed if parsed else None


def parse_niri_outputs(text: str) -> dict[str, dict[str, Any]] | None:
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    result: dict[str, dict[str, Any]] = {}
    for name in sorted(payload):
        info = payload[name]
        if not isinstance(info, dict):
            continue
        modes = info.get("modes") or []
        current_idx = info.get("current_mode")
        current_mode = None
        if isinstance(current_idx, int) and 0 <= current_idx < len(modes):
            m = modes[current_idx]
            if isinstance(m, dict):
                current_mode = {
                    "width": m.get("width"),
                    "height": m.get("height"),
                    "refresh_rate": m.get("refresh_rate"),
                }
        logical = info.get("logical") or {}
        result[name] = {
            "current_mode": current_mode,
            "logical_scale": logical.get("scale") if isinstance(logical, dict) else None,
            "logical_width": logical.get("width") if isinstance(logical, dict) else None,
            "logical_height": logical.get("height") if isinstance(logical, dict) else None,
            "is_active": current_idx is not None and bool(logical),
        }
    return result


def _default_niri_reader() -> dict[str, dict[str, Any]] | None:
    if not os.environ.get("NIRI_SOCKET"):
        return None
    try:
        proc = subprocess.run(
            ["niri", "msg", "--json", "outputs"],
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    return parse_niri_outputs(proc.stdout)


def _read_power_supplies(sys_root: Path) -> dict[str, Any]:
    ps_dir = sys_root / "class" / "power_supply"
    mains: dict[str, dict[str, Any]] = {}
    usb: dict[str, dict[str, Any]] = {}
    batteries: dict[str, dict[str, Any]] = {}
    if ps_dir.is_dir():
        for entry in sorted(ps_dir.iterdir(), key=lambda p: p.name):
            ps_type = _read_scalar_str(entry / "type")
            if ps_type == "Mains":
                mains[entry.name] = {"online": _read_scalar_int(entry / "online")}
            elif ps_type == "USB":
                usb[entry.name] = {
                    "online": _read_scalar_int(entry / "online"),
                    "status": _read_scalar_str(entry / "status"),
                    "usb_type": _read_scalar_str(entry / "usb_type"),
                }
            elif ps_type == "Battery":
                batteries[entry.name] = {
                    "status": _read_scalar_str(entry / "status"),
                    "capacity": _read_scalar_int(entry / "capacity"),
                    "energy_now_uwh": _read_scalar_int(entry / "energy_now"),
                    "energy_full_uwh": _read_scalar_int(entry / "energy_full"),
                    "energy_full_design_uwh": _read_scalar_int(entry / "energy_full_design"),
                    "charge_now_uah": _read_scalar_int(entry / "charge_now"),
                    "charge_full_uah": _read_scalar_int(entry / "charge_full"),
                    "power_now_uw": _read_scalar_int(entry / "power_now"),
                    "current_now_ua": _read_scalar_int(entry / "current_now"),
                    "voltage_now_uv": _read_scalar_int(entry / "voltage_now"),
                    "charge_control_start_threshold": _read_scalar_int(
                        entry / "charge_control_start_threshold"
                    ),
                    "charge_control_end_threshold": _read_scalar_int(
                        entry / "charge_control_end_threshold"
                    ),
                }
    if not mains:
        mains_online: bool | None = None
    else:
        online_vals = [item["online"] for item in mains.values()]
        if any(val == 1 for val in online_vals):
            mains_online = True
        elif all(val == 0 for val in online_vals):
            mains_online = False
        else:
            mains_online = None
    return {
        "mains": mains,
        "usb": usb,
        "batteries": batteries,
        "mains_online": mains_online,
    }


def _read_cpufreq(sys_root: Path) -> dict[str, Any]:
    cpu_root = sys_root / "devices" / "system" / "cpu"
    drivers: set[str] = set()
    governors: set[str] = set()
    epp: set[str] = set()
    cpu_dirs: list[tuple[int, Path]] = []
    if cpu_root.is_dir():
        for entry in cpu_root.iterdir():
            match = re.fullmatch(r"cpu(\d+)", entry.name)
            if match and (entry / "cpufreq").is_dir():
                cpu_dirs.append((int(match.group(1)), entry / "cpufreq"))
    for _, cf_dir in sorted(cpu_dirs, key=lambda item: item[0]):
        drv = _read_scalar_str(cf_dir / "scaling_driver")
        gov = _read_scalar_str(cf_dir / "scaling_governor")
        pref = _read_scalar_str(cf_dir / "energy_performance_preference")
        if drv:
            drivers.add(drv)
        if gov:
            governors.add(gov)
        if pref:
            epp.add(pref)
    return {
        "cpu_count": len(cpu_dirs),
        "drivers": sorted(drivers),
        "governors": sorted(governors),
        "epp": sorted(epp),
    }


def _read_mem_sleep(sys_root: Path) -> dict[str, Any]:
    raw = _read_scalar_str(sys_root / "power" / "mem_sleep")
    selected = None
    if raw:
        match = re.search(r"\[([^\]]+)\]", raw)
        if match:
            selected = match.group(1)
    return {"raw": raw, "selected": selected}


def _read_backlights(sys_root: Path) -> dict[str, dict[str, int | None]]:
    bl_dir = sys_root / "class" / "backlight"
    result: dict[str, dict[str, int | None]] = {}
    if bl_dir.is_dir():
        for entry in sorted(bl_dir.iterdir(), key=lambda p: p.name):
            result[entry.name] = {
                "brightness": _read_scalar_int(entry / "brightness"),
                "actual_brightness": _read_scalar_int(entry / "actual_brightness"),
                "max_brightness": _read_scalar_int(entry / "max_brightness"),
                "bl_power": _read_scalar_int(entry / "bl_power"),
            }
    return result


def _read_displays(sys_root: Path) -> dict[str, dict[str, Any]]:
    drm_dir = sys_root / "class" / "drm"
    result: dict[str, dict[str, Any]] = {}
    if drm_dir.is_dir():
        for entry in sorted(drm_dir.iterdir(), key=lambda p: p.name):
            if not re.match(r"card\d+-", entry.name):
                continue
            status_path = entry / "status"
            if not status_path.exists():
                continue
            modes_text = _read_scalar_str(entry / "modes")
            preferred_mode = modes_text.splitlines()[0].strip() if modes_text else None
            result[entry.name] = {
                "status": _read_scalar_str(status_path),
                "enabled": _read_scalar_str(entry / "enabled"),
                "dpms": _read_scalar_str(entry / "dpms"),
                "mode": _read_scalar_str(entry / "mode"),
                "preferred_mode": preferred_mode,
            }
    return result


def _read_powercap(sys_root: Path) -> dict[str, dict[str, Any]]:
    pc_dir = sys_root / "class" / "powercap"
    domains: dict[str, dict[str, Any]] = {}
    if pc_dir.is_dir():
        for entry in sorted(pc_dir.iterdir(), key=lambda p: p.name):
            if not entry.name.startswith("intel-rapl") or ":" not in entry.name:
                continue
            energy_raw, energy_status, energy_errno = _read_text_status(entry / "energy_uj")
            energy_val = _parse_int(energy_raw) if energy_status == "ok" else None
            if energy_status == "ok" and energy_val is not None:
                status = "readable"
            elif energy_status == "ok":
                status = "read_error"
            else:
                status = energy_status
            domains[entry.name] = {
                "name": _read_scalar_str(entry / "name"),
                "energy_uj": energy_val,
                "max_energy_range_uj": _read_scalar_int(entry / "max_energy_range_uj"),
                "status": status,
                "errno": energy_errno,
            }
    return domains


def _read_thermal(sys_root: Path) -> dict[str, dict[str, Any]]:
    th_dir = sys_root / "class" / "thermal"
    zones: dict[str, dict[str, Any]] = {}
    if th_dir.is_dir():
        for entry in sorted(th_dir.iterdir(), key=lambda p: p.name):
            if not entry.name.startswith("thermal_zone"):
                continue
            temp_raw, temp_status, temp_errno = _read_text_status(entry / "temp")
            temp_mc = _parse_int(temp_raw) if temp_status == "ok" else None
            temp_c = round(temp_mc / 1000.0, 2) if temp_mc is not None else None
            if temp_status == "ok" and temp_c is None:
                status = "read_error"
            else:
                status = temp_status
            zones[entry.name] = {
                "type": _read_scalar_str(entry / "type"),
                "temp_c": temp_c,
                "status": status,
                "errno": temp_errno,
            }
    return zones


def capture_snapshot(
    sys_root: Path = Path("/sys"),
    proc_root: Path = Path("/proc"),
    run_commands: bool = True,
    service_reader: Callable[[], dict[str, dict[str, str]] | None] | None = None,
    niri_reader: Callable[[], dict[str, dict[str, Any]] | None] | None = None,
) -> dict[str, Any]:
    stat_raw, stat_status, _ = _read_text_status(proc_root / "stat")
    cpu_stat = parse_proc_stat_cpu(stat_raw) if stat_status == "ok" and stat_raw else None
    if service_reader is not None:
        services = service_reader()
    elif run_commands:
        services = _default_service_reader()
    else:
        services = None
    if niri_reader is not None:
        niri_outputs = niri_reader()
    elif run_commands:
        niri_outputs = _default_niri_reader()
    else:
        niri_outputs = None
    return {
        "timestamp_ns": time.monotonic_ns(),
        "wall_time_utc": datetime.now(timezone.utc).isoformat(),
        "power_supply": _read_power_supplies(sys_root),
        "cpufreq": _read_cpufreq(sys_root),
        "mem_sleep": _read_mem_sleep(sys_root),
        "backlights": _read_backlights(sys_root),
        "displays": _read_displays(sys_root),
        "niri_outputs": niri_outputs,
        "powercap": _read_powercap(sys_root),
        "thermal": _read_thermal(sys_root),
        "cpu_stat": cpu_stat,
        "services": services,
    }


def capture_interval(
    seconds: float = 60.0,
    sys_root: Path = Path("/sys"),
    proc_root: Path = Path("/proc"),
    run_commands: bool = True,
    service_reader: Callable[[], dict[str, dict[str, str]] | None] | None = None,
    niri_reader: Callable[[], dict[str, dict[str, Any]] | None] | None = None,
) -> dict[str, Any]:
    before = capture_snapshot(
        sys_root=sys_root,
        proc_root=proc_root,
        run_commands=run_commands,
        service_reader=service_reader,
        niri_reader=niri_reader,
    )
    if seconds > 0:
        deadline = time.monotonic() + seconds
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            time.sleep(remaining)
    after = capture_snapshot(
        sys_root=sys_root,
        proc_root=proc_root,
        run_commands=run_commands,
        service_reader=service_reader,
        niri_reader=niri_reader,
    )
    elapsed = max(0, after["timestamp_ns"] - before["timestamp_ns"]) / 1_000_000_000
    return {"seconds": round(elapsed, 3), "before": before, "after": after}


def classify_power_stack(services: dict[str, dict[str, str]] | None) -> str:
    if services is None:
        return "unavailable"

    def _active(unit: str) -> bool:
        return services.get(unit, {}).get("active_state") == "active"

    tlp = _active("tlp.service") or _active("tlp-pd.service")
    ppd = _active("power-profiles-daemon.service")
    tuned = _active("tuned.service")
    upower = _active("upower.service")
    thermald = _active("thermald.service")

    managers = [name for name, on in (("tlp", tlp), ("ppd", ppd), ("tuned", tuned)) if on]
    if len(managers) > 1:
        return "mixed_power_daemons"
    if tlp:
        return "tlp_active"
    if ppd:
        return "ppd_active"
    if tuned:
        return "tuned_active"
    if upower and not thermald:
        return "portable_upower_only"
    if thermald:
        return "thermald_only"
    return "none_active"


def _battery_instantaneous_watts(info: dict[str, Any]) -> float | None:
    power_uw = info.get("power_now_uw")
    if isinstance(power_uw, int):
        return round(abs(power_uw) / 1_000_000.0, 3)
    current_ua = info.get("current_now_ua")
    voltage_uv = info.get("voltage_now_uv")
    if isinstance(current_ua, int) and isinstance(voltage_uv, int):
        return round(abs(current_ua) * abs(voltage_uv) / 1_000_000_000_000.0, 3)
    return None


def _analyze_whole_system_power(
    power_mode: str,
    b_bats: dict[str, dict[str, Any]],
    a_bats: dict[str, dict[str, Any]],
    elapsed: float,
) -> tuple[dict[str, Any], list[str]]:
    reasons: list[str] = []
    if power_mode != "battery_discharging":
        if power_mode == "ac_charging":
            status = "charging_not_whole_system_draw"
        elif power_mode == "ac_full_or_not_charging":
            status = "ac_bypass_not_whole_system_draw"
        else:
            status = "not_discharging_not_whole_system_draw"
        return _whole_system_result(status), reasons

    if elapsed <= 0 or not b_bats or set(b_bats) != set(a_bats):
        return _whole_system_result("invalid_interval_or_battery_set"), reasons

    total_uwh_delta = 0.0
    methods: set[str] = set()
    inst_before_list: list[float] = []
    inst_after_list: list[float] = []

    for name in sorted(b_bats):
        b_info = b_bats[name]
        a_info = a_bats[name]
        inst_b = _battery_instantaneous_watts(b_info)
        inst_a = _battery_instantaneous_watts(a_info)
        if inst_b is not None:
            inst_before_list.append(inst_b)
        if inst_a is not None:
            inst_after_list.append(inst_a)

        e_b = b_info.get("energy_now_uwh")
        e_a = a_info.get("energy_now_uwh")
        if _is_valid_int(e_b) and _is_valid_int(e_a):
            if e_b < 0 or e_a < 0:
                reasons.append("battery_counter_out_of_range")
                return _whole_system_result("battery_counter_out_of_range", method="energy_now"), reasons
            if e_a > e_b:
                reasons.append("battery_counter_regressed")
                return _whole_system_result("battery_counter_regressed", method="energy_now"), reasons
            total_uwh_delta += e_b - e_a
            methods.add("energy_now")
            continue

        c_b = b_info.get("charge_now_uah")
        c_a = a_info.get("charge_now_uah")
        v_b = b_info.get("voltage_now_uv")
        v_a = a_info.get("voltage_now_uv")
        if all(_is_valid_int(x) for x in (c_b, c_a, v_b, v_a)):
            if c_b < 0 or c_a < 0 or v_b <= 0 or v_a <= 0:
                reasons.append("battery_counter_out_of_range")
                return _whole_system_result(
                    "battery_counter_out_of_range", method="charge_now_voltage"
                ), reasons
            if c_a > c_b:
                reasons.append("battery_counter_regressed")
                return _whole_system_result(
                    "battery_counter_regressed", method="charge_now_voltage"
                ), reasons
            avg_v = (v_b + v_a) / 2.0
            total_uwh_delta += (c_b - c_a) * avg_v / 1_000_000.0
            methods.add("charge_now_voltage")
            continue

        reasons.append("battery_energy_counters_missing")
        return _whole_system_result("battery_energy_counters_missing"), reasons

    inst_before = round(sum(inst_before_list), 3) if len(inst_before_list) == len(b_bats) else None
    inst_after = round(sum(inst_after_list), 3) if len(inst_after_list) == len(a_bats) else None
    method_str = "+".join(sorted(methods))

    if total_uwh_delta <= 0.0:
        reasons.append("battery_energy_counter_stalled")
        return _whole_system_result(
            "battery_energy_counter_stalled",
            method=method_str,
            inst_before=inst_before,
            inst_after=inst_after,
        ), reasons

    watts = round((total_uwh_delta * 3600.0 / elapsed) / 1_000_000.0, 3)
    return _whole_system_result(
        "measured_discharge",
        available=True,
        method=method_str,
        watts=watts,
        inst_before=inst_before,
        inst_after=inst_after,
    ), reasons


def _is_package_domain(name: str | None) -> bool:
    return bool(name and (name == "package" or name.startswith("package-")))


def _select_package_transports(
    pkg_ids: list[str],
    b_pc: dict[str, dict[str, Any]],
    a_pc: dict[str, dict[str, Any]],
) -> tuple[list[str], dict[str, str], list[str]]:
    by_label: dict[str, list[str]] = {}
    for dom_id in pkg_ids:
        label = str(a_pc[dom_id].get("name"))
        by_label.setdefault(label, []).append(dom_id)

    selected: list[str] = []
    skipped: dict[str, str] = {}
    errors: list[str] = []

    for label in sorted(by_label):
        dom_ids = by_label[label]
        if len(dom_ids) == 1:
            selected.append(dom_ids[0])
            continue

        msr_ids = [d for d in dom_ids if re.fullmatch(r"intel-rapl:\d+", d)]
        mmio_ids = [d for d in dom_ids if re.fullmatch(r"intel-rapl-mmio:\d+", d)]
        all_unprivileged = all(
            b_pc[d].get("status") == "unreadable_unprivileged"
            and a_pc[d].get("status") == "unreadable_unprivileged"
            for d in dom_ids
        )
        if len(msr_ids) == 1 and set(dom_ids) == set(msr_ids) | set(mmio_ids):
            chosen = msr_ids[0]
            selected.append(chosen)
            for d in dom_ids:
                if d != chosen:
                    skipped[d] = label
        elif all_unprivileged:
            chosen = dom_ids[0]
            selected.append(chosen)
            for d in dom_ids:
                if d != chosen:
                    skipped[d] = label
        else:
            errors.append("ambiguous_duplicate_package_labels")
            selected.extend(dom_ids)

    return selected, skipped, errors


def _analyze_package_power(
    b_pc: dict[str, dict[str, Any]],
    a_pc: dict[str, dict[str, Any]],
    elapsed: float,
) -> tuple[dict[str, Any], list[str], dict[str, dict[str, Any]]]:
    reasons: list[str] = []
    if set(b_pc) != set(a_pc):
        reasons.append("package_source_changed")
    all_domains: dict[str, dict[str, Any]] = {}
    for dom_id in sorted(set(b_pc) | set(a_pc)):
        b_info = b_pc.get(dom_id, {})
        a_info = a_pc.get(dom_id, {})
        b_name = b_info.get("name")
        a_name = a_info.get("name")
        if dom_id in b_pc and dom_id in a_pc and b_name != a_name:
            reasons.append("mixed_package_labels")
        all_domains[dom_id] = {
            "name": a_name if a_name is not None else b_name,
            "status_before": b_info.get("status"),
            "status_after": a_info.get("status"),
        }

    if not b_pc and not a_pc:
        return _package_result("unavailable"), reasons, all_domains

    common_ids = sorted(set(b_pc) & set(a_pc))
    pkg_ids = [
        dom_id
        for dom_id in common_ids
        if _is_package_domain(b_pc[dom_id].get("name"))
        and _is_package_domain(a_pc[dom_id].get("name"))
    ]
    observed_labels = sorted(
        {str(info.get("name")) for info in all_domains.values() if info.get("name") is not None}
    )

    if not pkg_ids:
        return _package_result("no_package_domain", observed_labels=observed_labels), reasons, all_domains

    selected_ids, skipped_dups, dup_errors = _select_package_transports(pkg_ids, b_pc, a_pc)
    if dup_errors:
        reasons.extend(dup_errors)
        return _package_result(
            "ambiguous_duplicate_package_labels",
            domains={dom_id: str(a_pc[dom_id].get("name")) for dom_id in pkg_ids},
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    pkg_labels = {dom_id: str(a_pc[dom_id].get("name")) for dom_id in selected_ids}
    if any(b_pc[dom_id].get("status") != a_pc[dom_id].get("status") for dom_id in selected_ids):
        reasons.append("package_source_changed")
        return _package_result(
            "package_source_changed",
            domains=pkg_labels,
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    statuses = {a_pc[dom_id].get("status") for dom_id in selected_ids}
    if statuses == {"unreadable_unprivileged"}:
        return _package_result(
            "unreadable_unprivileged",
            domains=pkg_labels,
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    if statuses != {"readable"}:
        reasons.append("package_counter_unreadable")
        return _package_result(
            "package_counter_unreadable",
            domains=pkg_labels,
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    if elapsed <= 0:
        return _package_result(
            "unavailable",
            domains=pkg_labels,
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    total_delta_uj = 0
    wrapped = False
    for dom_id in selected_ids:
        e_b = b_pc[dom_id].get("energy_uj")
        e_a = a_pc[dom_id].get("energy_uj")
        max_b = b_pc[dom_id].get("max_energy_range_uj")
        max_a = a_pc[dom_id].get("max_energy_range_uj")
        if not _is_valid_int(e_b) or not _is_valid_int(e_a):
            reasons.append("package_counter_missing")
            return _package_result(
                "package_counter_missing",
                domains=pkg_labels,
                observed_labels=observed_labels,
                skipped_duplicate_transports=skipped_dups,
            ), reasons, all_domains
        if max_b != max_a:
            reasons.append("package_range_changed")
            return _package_result(
                "package_range_changed",
                domains=pkg_labels,
                observed_labels=observed_labels,
                skipped_duplicate_transports=skipped_dups,
            ), reasons, all_domains
        if max_b is not None and (not _is_valid_int(max_b) or max_b <= 0):
            reasons.append("package_range_invalid")
            return _package_result(
                "package_range_invalid",
                domains=pkg_labels,
                observed_labels=observed_labels,
                skipped_duplicate_transports=skipped_dups,
            ), reasons, all_domains
        if e_b < 0 or e_a < 0 or (max_b is not None and (e_b > max_b or e_a > max_b)):
            reasons.append("package_counter_out_of_range")
            return _package_result(
                "package_counter_out_of_range",
                domains=pkg_labels,
                observed_labels=observed_labels,
                skipped_duplicate_transports=skipped_dups,
            ), reasons, all_domains
        if e_a == e_b:
            reasons.append("package_counter_stalled")
            return _package_result(
                "package_counter_stalled",
                domains=pkg_labels,
                observed_labels=observed_labels,
                skipped_duplicate_transports=skipped_dups,
            ), reasons, all_domains
        if e_a < e_b:
            if max_b is not None and e_b <= max_b and e_a <= max_b:
                delta_uj = (max_b - e_b) + e_a
                if delta_uj <= 0:
                    reasons.append("package_counter_stalled")
                    return _package_result(
                        "package_counter_stalled",
                        domains=pkg_labels,
                        observed_labels=observed_labels,
                        skipped_duplicate_transports=skipped_dups,
                    ), reasons, all_domains
                total_delta_uj += delta_uj
                wrapped = True
            else:
                reasons.append("package_counter_regressed")
                return _package_result(
                    "package_counter_regressed",
                    domains=pkg_labels,
                    observed_labels=observed_labels,
                    skipped_duplicate_transports=skipped_dups,
                ), reasons, all_domains
        else:
            total_delta_uj += e_a - e_b

    if total_delta_uj <= 0:
        reasons.append("package_counter_stalled")
        return _package_result(
            "package_counter_stalled",
            domains=pkg_labels,
            observed_labels=observed_labels,
            skipped_duplicate_transports=skipped_dups,
        ), reasons, all_domains

    watts = round((total_delta_uj / elapsed) / 1_000_000.0, 3)
    return _package_result(
        "readable",
        available=True,
        watts=watts,
        wrapped=wrapped,
        domains=pkg_labels,
        observed_labels=observed_labels,
        skipped_duplicate_transports=skipped_dups,
    ), reasons, all_domains


def _summarize_thermal(b_th: dict[str, Any], a_th: dict[str, Any]) -> dict[str, Any]:
    zones: dict[str, dict[str, Any]] = {}
    unreadable_zones: list[str] = []
    for zone in sorted(set(b_th) | set(a_th)):
        info = a_th.get(zone) or b_th.get(zone) or {}
        zones[zone] = {
            "type": info.get("type"),
            "temp_c": info.get("temp_c"),
            "status": info.get("status"),
            "errno": info.get("errno"),
        }
        if info.get("status") != "ok":
            label = f"{zone}({info.get('type') or 'unknown'}:{info.get('status')})"
            unreadable_zones.append(label)
    return {"zones": zones, "unreadable_zones": unreadable_zones}


def analyze_interval(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    reasons: list[str] = []
    elapsed_ns = after.get("timestamp_ns", 0) - before.get("timestamp_ns", 0)
    elapsed = round(max(0, elapsed_ns) / 1_000_000_000, 3)
    if elapsed_ns <= 0:
        reasons.append("non_positive_interval")

    b_ps = before.get("power_supply", {})
    a_ps = after.get("power_supply", {})
    b_online = b_ps.get("mains_online")
    a_online = a_ps.get("mains_online")
    if b_online is None or a_online is None:
        reasons.append("mains_source_missing")
    elif b_online != a_online:
        reasons.append("power_source_transition")
    mains_online = a_online if b_online == a_online else None

    b_bats = b_ps.get("batteries", {})
    a_bats = a_ps.get("batteries", {})
    bat_statuses: list[str] = []
    if not b_bats or not a_bats:
        reasons.append("battery_missing")
    elif set(b_bats) != set(a_bats):
        reasons.append("battery_set_changed")
    else:
        for name in sorted(b_bats):
            b_st = b_bats[name].get("status")
            a_st = a_bats[name].get("status")
            if (
                not isinstance(b_st, str)
                or not b_st.strip()
                or not isinstance(a_st, str)
                or not a_st.strip()
            ):
                reasons.append("battery_status_missing")
            elif b_st != a_st:
                reasons.append("battery_status_transition")
            elif a_st not in VALID_BATTERY_STATUSES:
                reasons.append("battery_status_invalid")
            else:
                bat_statuses.append(a_st)
        if len(bat_statuses) != len(b_bats):
            bat_statuses = []

    if mains_online is False and bat_statuses and all(s == "Discharging" for s in bat_statuses):
        power_mode = "battery_discharging"
    elif (
        mains_online is True
        and bat_statuses
        and any(s == "Charging" for s in bat_statuses)
        and all(s != "Discharging" for s in bat_statuses)
    ):
        power_mode = "ac_charging"
    elif (
        mains_online is True
        and bat_statuses
        and all(s in {"Full", "Not charging"} for s in bat_statuses)
    ):
        power_mode = "ac_full_or_not_charging"
    elif mains_online is True and any(s == "Discharging" for s in bat_statuses):
        power_mode = "ac_discharging"
        reasons.append("discharging_while_on_ac")
    elif mains_online is False and bat_statuses and not all(s == "Discharging" for s in bat_statuses):
        power_mode = "battery_not_discharging"
        reasons.append("unexpected_battery_status_off_ac")
    else:
        power_mode = "unknown"
        reasons.append("power_mode_unknown")

    whole_system_power, ws_reasons = _analyze_whole_system_power(
        power_mode, b_bats, a_bats, elapsed
    )
    reasons.extend(ws_reasons)

    package_power, pkg_reasons, powercap_domains = _analyze_package_power(
        before.get("powercap", {}), after.get("powercap", {}), elapsed
    )
    reasons.extend(pkg_reasons)

    b_bl = before.get("backlights", {})
    a_bl = after.get("backlights", {})
    if not b_bl or not a_bl:
        reasons.append("backlight_missing")
    elif set(b_bl) != set(a_bl):
        reasons.append("backlight_devices_changed")
    else:
        if not (
            all(_backlight_reading_valid(val) for val in b_bl.values())
            and all(_backlight_reading_valid(val) for val in a_bl.values())
        ):
            reasons.append("backlight_unreadable")
        if b_bl != a_bl:
            reasons.append("brightness_drift_within_capture")

    b_disp = before.get("displays", {})
    a_disp = after.get("displays", {})
    if not b_disp or not a_disp:
        reasons.append("display_state_missing")
    else:
        if not (_displays_readable(b_disp) and _displays_readable(a_disp)):
            reasons.append("display_state_unreadable")
        if b_disp != a_disp:
            reasons.append("display_drift_within_capture")

    b_niri = before.get("niri_outputs")
    a_niri = after.get("niri_outputs")
    if (b_niri is None) != (a_niri is None) or (
        b_niri is not None and a_niri is not None and b_niri != a_niri
    ):
        reasons.append("niri_display_drift_within_capture")

    b_cpu = before.get("cpufreq", {})
    a_cpu = after.get("cpufreq", {})
    if b_cpu != a_cpu:
        reasons.append("cpu_policy_drift_within_capture")

    b_svc = before.get("services")
    a_svc = after.get("services")
    if b_svc != a_svc:
        reasons.append("power_services_changed_within_capture")

    b_stat = before.get("cpu_stat")
    a_stat = after.get("cpu_stat")
    cpu_busy_pct: float | None = None
    if isinstance(b_stat, dict) and isinstance(a_stat, dict):
        d_total = a_stat["total"] - b_stat["total"]
        d_busy = a_stat["busy"] - b_stat["busy"]
        if d_total < 0 or d_busy < 0:
            reasons.append("cpu_stat_regressed")
        elif d_total > 0:
            cpu_busy_pct = round(100.0 * d_busy / d_total, 2)

    charge_thresholds = {
        name: {
            "start": info.get("charge_control_start_threshold"),
            "end": info.get("charge_control_end_threshold"),
        }
        for name, info in sorted(a_bats.items())
    }
    batteries_summary = {
        name: {
            "status": info.get("status"),
            "capacity_before": b_bats.get(name, {}).get("capacity"),
            "capacity_after": info.get("capacity"),
            "energy_now_uwh_before": b_bats.get(name, {}).get("energy_now_uwh"),
            "energy_now_uwh_after": info.get("energy_now_uwh"),
        }
        for name, info in sorted(a_bats.items())
    }
    unique_reasons = sorted(set(reasons))
    return {
        "valid": not unique_reasons,
        "validity_reasons": unique_reasons,
        "elapsed_seconds": elapsed,
        "power_mode": power_mode,
        "mains_online": mains_online,
        "batteries": batteries_summary,
        "charge_thresholds": charge_thresholds,
        "cpu_policy": a_cpu,
        "mem_sleep": after.get("mem_sleep", {}),
        "host_power_stack": classify_power_stack(a_svc),
        "services": a_svc,
        "backlights": a_bl,
        "displays": a_disp,
        "niri_outputs": a_niri,
        "powercap_domains": powercap_domains,
        "whole_system_power": whole_system_power,
        "package_power": package_power,
        "thermal": _summarize_thermal(before.get("thermal", {}), after.get("thermal", {})),
        "cpu_busy_pct": cpu_busy_pct,
    }


def compare_captures(
    ac_interval: dict[str, Any], bat_interval: dict[str, Any]
) -> dict[str, Any]:
    ac = analyze_interval(ac_interval["before"], ac_interval["after"])
    bat = analyze_interval(bat_interval["before"], bat_interval["after"])

    rejections: list[str] = []
    rejections.extend(f"ac_capture_invalid:{item}" for item in ac["validity_reasons"])
    rejections.extend(f"bat_capture_invalid:{item}" for item in bat["validity_reasons"])

    if ac["mains_online"] is not True or ac["power_mode"] not in {
        "ac_charging",
        "ac_full_or_not_charging",
    }:
        rejections.append("ac_capture_not_on_ac")
    if bat["mains_online"] is not False or bat["power_mode"] != "battery_discharging":
        rejections.append("bat_capture_not_discharging")
    if bat["whole_system_power"]["watts"] is None:
        rejections.append("bat_whole_system_power_unavailable")

    if not ac["backlights"] or not bat["backlights"]:
        rejections.append("backlight_missing_for_pair")
    elif not (
        all(_backlight_reading_valid(val) for val in ac["backlights"].values())
        and all(_backlight_reading_valid(val) for val in bat["backlights"].values())
    ):
        rejections.append("backlight_unreadable_for_pair")
    elif ac["backlights"] != bat["backlights"]:
        rejections.append("brightness_drift_across_pair")

    if not ac["displays"] or not bat["displays"]:
        rejections.append("display_state_missing_for_pair")
    elif not (_displays_readable(ac["displays"]) and _displays_readable(bat["displays"])):
        rejections.append("display_state_unreadable_for_pair")
    elif ac["displays"] != bat["displays"]:
        rejections.append("display_drift_across_pair")

    if (ac["niri_outputs"] is None) != (bat["niri_outputs"] is None):
        rejections.append("niri_display_presence_mismatch")
    elif ac["niri_outputs"] is not None and ac["niri_outputs"] != bat["niri_outputs"]:
        rejections.append("niri_display_drift_across_pair")

    if sorted(ac["batteries"]) != sorted(bat["batteries"]):
        rejections.append("battery_identity_mismatch")

    if ac["services"] != bat["services"]:
        rejections.append("power_service_mismatch_across_pair")

    ac_pc_labels = {
        k: v.get("name") for k, v in ac["powercap_domains"].items() if v.get("name") is not None
    }
    bat_pc_labels = {
        k: v.get("name") for k, v in bat["powercap_domains"].items() if v.get("name") is not None
    }
    if (
        ac_pc_labels != bat_pc_labels
        or ac["package_power"]["domains"] != bat["package_power"]["domains"]
    ):
        rejections.append("mixed_package_labels")

    ac_pkg_status = ac["package_power"]["status"]
    bat_pkg_status = bat["package_power"]["status"]
    if ac_pkg_status != bat_pkg_status:
        rejections.append("mixed_package_availability")

    unique_rejections = sorted(set(rejections))
    ac_cpu = ac["cpu_policy"]
    bat_cpu = bat["cpu_policy"]

    if unique_rejections:
        pkg_domains = (
            ac["package_power"]["domains"]
            if ac["package_power"]["domains"] == bat["package_power"]["domains"]
            else {}
        )
        package_cmp = {
            "status": "rejected",
            "ac_watts": None,
            "bat_watts": None,
            "delta_watts_bat_minus_ac": None,
            "domains": pkg_domains,
        }
        whole_system_cmp = {
            "ac_watts": None,
            "ac_status": "rejected",
            "bat_watts": None,
            "bat_status": "rejected",
            "bat_method": None,
            "comparable_ac_vs_bat": False,
        }
        cpu_transition = {
            "ac": ac_cpu,
            "bat": bat_cpu,
            "driver_changed": None,
            "governor_changed": None,
            "epp_changed": None,
        }
    else:
        if ac_pkg_status == "readable":
            pkg_cmp_status = "comparable"
            ac_w = ac["package_power"]["watts"]
            bat_w = bat["package_power"]["watts"]
            pkg_delta_watts = (
                round(bat_w - ac_w, 3)
                if isinstance(ac_w, (int, float)) and isinstance(bat_w, (int, float))
                else None
            )
        elif ac_pkg_status == "unreadable_unprivileged":
            pkg_cmp_status = "unreadable_unprivileged_both"
            pkg_delta_watts = None
        elif ac_pkg_status == "unavailable":
            pkg_cmp_status = "unavailable_both"
            pkg_delta_watts = None
        else:
            pkg_cmp_status = "no_package_domain_both"
            pkg_delta_watts = None

        package_cmp = {
            "status": pkg_cmp_status,
            "ac_watts": ac["package_power"]["watts"],
            "bat_watts": bat["package_power"]["watts"],
            "delta_watts_bat_minus_ac": pkg_delta_watts,
            "domains": ac["package_power"]["domains"],
        }
        whole_system_cmp = {
            "ac_watts": None,
            "ac_status": ac["whole_system_power"]["status"],
            "bat_watts": bat["whole_system_power"]["watts"],
            "bat_status": bat["whole_system_power"]["status"],
            "bat_method": bat["whole_system_power"]["method"],
            "comparable_ac_vs_bat": False,
        }
        cpu_transition = {
            "ac": ac_cpu,
            "bat": bat_cpu,
            "driver_changed": ac_cpu.get("drivers") != bat_cpu.get("drivers"),
            "governor_changed": ac_cpu.get("governors") != bat_cpu.get("governors"),
            "epp_changed": ac_cpu.get("epp") != bat_cpu.get("epp"),
        }

    return {
        "valid": not unique_rejections,
        "rejection_reasons": unique_rejections,
        "host_power_stack": {
            "ac": ac["host_power_stack"],
            "bat": bat["host_power_stack"],
        },
        "charge_thresholds": {
            "ac": ac["charge_thresholds"],
            "bat": bat["charge_thresholds"],
        },
        "cpu_policy_transition": cpu_transition,
        "whole_system_power": whole_system_cmp,
        "package_power": package_cmp,
        "ac": ac,
        "bat": bat,
    }


def format_interval_report(report: dict[str, Any]) -> str:
    ws = report["whole_system_power"]
    pkg = report["package_power"]
    cpu = report["cpu_policy"]
    lines = [
        f"Power Evidence ({report['elapsed_seconds']}s) valid={report['valid']} mode={report['power_mode']}",
        f"  stack={report['host_power_stack']} drivers={cpu.get('drivers')} gov={cpu.get('governors')} epp={cpu.get('epp')}",
        f"  whole_system_power: watts={ws['watts']} status={ws['status']} method={ws['method']}",
        f"  package_power: watts={pkg['watts']} status={pkg['status']} domains={pkg['domains']}",
        f"  cpu_busy_pct={report['cpu_busy_pct']} mem_sleep={report['mem_sleep'].get('selected')}",
    ]
    if report["validity_reasons"]:
        lines.append(f"  validity_reasons: {', '.join(report['validity_reasons'])}")
    return "\n".join(lines)


def format_compare_report(report: dict[str, Any]) -> str:
    ws = report["whole_system_power"]
    pkg = report["package_power"]
    tr = report["cpu_policy_transition"]
    lines = [
        f"Paired AC vs Battery Power Evidence valid={report['valid']}",
        f"  stack: ac={report['host_power_stack']['ac']} bat={report['host_power_stack']['bat']}",
        f"  whole_system_power: ac={ws['ac_watts']} ({ws['ac_status']}) bat={ws['bat_watts']}W ({ws['bat_status']})",
        f"  package_power: status={pkg['status']} ac={pkg['ac_watts']} bat={pkg['bat_watts']} delta={pkg['delta_watts_bat_minus_ac']}",
        f"  cpu_policy: ac_epp={tr['ac'].get('epp')} bat_epp={tr['bat'].get('epp')} epp_changed={tr['epp_changed']}",
    ]
    if report["rejection_reasons"]:
        lines.append(f"  rejection_reasons: {', '.join(report['rejection_reasons'])}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only unprivileged Linux AC/battery power evidence tool."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--capture", action="store_true", help="Capture before/after snapshots.")
    mode.add_argument("--analyze", type=Path, help="Analyze a saved interval JSON file.")
    mode.add_argument(
        "--compare",
        nargs=2,
        metavar=("AC_JSON", "BAT_JSON"),
        type=Path,
        help="Compare saved AC and battery interval JSON files.",
    )
    parser.add_argument("--seconds", type=float, default=60.0, help="Capture interval in seconds.")
    parser.add_argument("--output", type=Path, help="Write raw interval JSON (with --capture).")
    parser.add_argument("--sys-root", type=Path, default=Path("/sys"), help="Sysfs root path.")
    parser.add_argument("--proc-root", type=Path, default=Path("/proc"), help="Procfs root path.")
    parser.add_argument(
        "--no-commands",
        action="store_true",
        help="Skip optional systemctl and niri read-only queries.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return exit code 1 when --capture or --analyze is invalid.",
    )
    parser.add_argument("--json", action="store_true", help="Print structured JSON report.")
    args = parser.parse_args(argv)

    if args.compare:
        ac_payload = json.loads(args.compare[0].read_text(encoding="utf-8"))
        bat_payload = json.loads(args.compare[1].read_text(encoding="utf-8"))
        report = compare_captures(ac_payload, bat_payload)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(format_compare_report(report))
        return 0 if report["valid"] else 1

    if args.capture:
        interval = capture_interval(
            seconds=args.seconds,
            sys_root=args.sys_root,
            proc_root=args.proc_root,
            run_commands=not args.no_commands,
        )
        if args.output is not None:
            args.output.write_text(json.dumps(interval, indent=2) + "\n", encoding="utf-8")
        report = analyze_interval(interval["before"], interval["after"])
    else:
        payload = json.loads(args.analyze.read_text(encoding="utf-8"))
        report = analyze_interval(payload["before"], payload["after"])

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_interval_report(report))
    if args.strict and not report["valid"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
