#!/usr/bin/env python3
"""Read-only Linux RX drop counter audit distinguishing kernel, driver, protocol, and link loss."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

PROC_NET_DEV_FIELDS = (
    "rx_bytes",
    "rx_packets",
    "rx_errs",
    "rx_drop",
    "rx_fifo",
    "rx_frame",
    "rx_compressed",
    "rx_multicast",
    "tx_bytes",
    "tx_packets",
    "tx_errs",
    "tx_drop",
    "tx_fifo",
    "tx_colls",
    "tx_carrier",
    "tx_compressed",
)

SYSFS_HW_DROP_KEYS = (
    "rx_missed_errors",
    "rx_fifo_errors",
    "rx_over_errors",
    "rx_crc_errors",
    "rx_frame_errors",
    "rx_length_errors",
    "rx_errors",
)

ETHTOOL_HW_DROP_KEYS = (
    "rx_missed_errors",
    "rx_no_buffer_count",
    "rx_fifo_errors",
    "rx_crc_errors",
    "rx_align_errors",
    "rx_errors",
    "rx_long_length_errors",
    "rx_short_length_errors",
    "rx_csum_offload_errors",
    "rx_dma_error",
)

PROC_NET_DEV_HW_DROP_KEYS = ("rx_errs", "rx_fifo", "rx_frame")

SNMP_PROTOCOL_DROP_KEYS = {
    "Ip": ("InUnknownProtos", "InDiscards", "InAddrErrors", "InHdrErrors"),
    "Tcp": ("InErrs", "InCsumErrors"),
    "Udp": ("InErrors", "RcvbufErrors", "InCsumErrors", "MemErrors"),
}

NETSTAT_PROTOCOL_DROP_KEYS = {
    "TcpExt": (
        "IPReversePathFilter",
        "ArpFilter",
        "ListenDrops",
        "ListenOverflows",
        "PFMemallocDrop",
        "TCPRcvQDrop",
        "TCPBacklogDrop",
        "TCPOFODrop",
        "TCPReqQFullDrop",
        "TCPZeroWindowDrop",
    ),
    "IpExt": ("InNoRoutes", "InTruncatedPkts", "InCsumErrors"),
}

SNMP6_PROTOCOL_DROP_KEYS = (
    "Ip6InNoRoutes",
    "Ip6InDiscards",
    "Ip6InAddrErrors",
    "Ip6InUnknownProtos",
    "Ip6InHdrErrors",
    "Ip6InTruncatedPkts",
    "Udp6InErrors",
    "Udp6RcvbufErrors",
    "Udp6InCsumErrors",
    "Udp6MemErrors",
)


def parse_proc_net_dev(text: str) -> dict[str, dict[str, int]]:
    result: dict[str, dict[str, int]] = {}
    for line in text.splitlines()[2:]:
        if ":" not in line:
            continue
        iface, rest = line.split(":", 1)
        iface = iface.strip()
        fields = rest.split()
        if not iface or len(fields) < len(PROC_NET_DEV_FIELDS):
            continue
        try:
            values = [int(item) for item in fields[: len(PROC_NET_DEV_FIELDS)]]
        except ValueError:
            continue
        result[iface] = dict(zip(PROC_NET_DEV_FIELDS, values))
    return result


def parse_ethtool_stats(text: str) -> dict[str, int]:
    stats: dict[str, int] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        raw_val = raw_val.strip()
        if not key or not raw_val:
            continue
        try:
            stats[key] = int(raw_val)
        except ValueError:
            continue
    return stats


def parse_softnet_stat(text: str) -> dict[str, Any]:
    cpus: list[dict[str, int]] = []
    totals = {"processed": 0, "dropped": 0, "time_squeeze": 0}
    for line in text.splitlines():
        cols = line.split()
        if len(cols) < 3:
            continue
        try:
            processed = int(cols[0], 16)
            dropped = int(cols[1], 16)
            time_squeeze = int(cols[2], 16)
        except ValueError:
            continue
        cpus.append({
            "processed": processed,
            "dropped": dropped,
            "time_squeeze": time_squeeze,
        })
        totals["processed"] += processed
        totals["dropped"] += dropped
        totals["time_squeeze"] += time_squeeze
    if not cpus:
        return {"cpus": [], "totals": {}}
    return {"cpus": cpus, "totals": totals}


def parse_kv_table(text: str) -> dict[str, dict[str, int]]:
    tables: dict[str, dict[str, int]] = {}
    pending_headers: dict[str, list[str]] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        prefix, rest = line.split(":", 1)
        prefix = prefix.strip()
        tokens = rest.split()
        if not prefix or not tokens:
            continue
        if prefix not in pending_headers:
            pending_headers[prefix] = tokens
            continue
        headers = pending_headers.pop(prefix)
        row: dict[str, int] = {}
        for key, raw_val in zip(headers, tokens):
            try:
                row[key] = int(raw_val)
            except ValueError:
                continue
        tables[prefix] = row
    return tables


def parse_snmp6(text: str) -> dict[str, int]:
    stats: dict[str, int] = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) != 2:
            continue
        try:
            stats[parts[0]] = int(parts[1])
        except ValueError:
            continue
    return stats


def parse_proc_net_ptype(text: str) -> list[str]:
    ptypes: list[str] = []
    for line in text.splitlines()[1:]:
        parts = line.split()
        if parts:
            ptypes.append(parts[0])
    return ptypes


def diff_counter_map(
    before: dict[str, int], after: dict[str, int]
) -> tuple[dict[str, int], list[str]]:
    deltas: dict[str, int] = {}
    regressions: list[str] = []
    for key, after_val in after.items():
        if key not in before:
            continue
        before_val = before[key]
        if after_val < before_val:
            regressions.append(key)
            deltas[key] = 0
        else:
            deltas[key] = after_val - before_val
    return deltas, regressions


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _read_sysfs_scalar(path: Path) -> int | str | None:
    raw = _read_text(path).strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        return raw


def _discover_interfaces(sys_net: Path) -> list[str]:
    if not sys_net.is_dir():
        return []
    found = []
    for entry in sorted(sys_net.iterdir(), key=lambda p: p.name):
        if entry.name == "lo":
            continue
        if (entry / "device").exists():
            found.append(entry.name)
    return found


def _read_sysfs_interface(iface_dir: Path) -> dict[str, Any]:
    meta: dict[str, Any] = {}
    for attr in ("operstate", "carrier", "carrier_changes", "mtu", "speed", "duplex"):
        meta[attr] = _read_sysfs_scalar(iface_dir / attr)
    stats: dict[str, int] = {}
    stats_dir = iface_dir / "statistics"
    if stats_dir.is_dir():
        for entry in sorted(stats_dir.iterdir(), key=lambda p: p.name):
            val = _read_sysfs_scalar(entry)
            if isinstance(val, int):
                stats[entry.name] = val
    meta["statistics"] = stats
    return meta


def _read_ethtool(iface: str) -> tuple[dict[str, int], str | None]:
    try:
        proc = subprocess.run(
            ["ethtool", "-S", iface],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return {}, str(exc)
    if proc.returncode != 0:
        err = proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}"
        return {}, err
    return parse_ethtool_stats(proc.stdout), None


def capture_snapshot(
    interfaces: list[str] | None = None,
    proc: Path = Path("/proc"),
    sys_net: Path = Path("/sys/class/net"),
    run_ethtool: bool = True,
) -> dict[str, Any]:
    target_ifaces = (
        list(interfaces) if interfaces is not None else _discover_interfaces(sys_net)
    )
    proc_net = proc / "net"
    iface_data: dict[str, Any] = {}
    for iface in target_ifaces:
        entry = _read_sysfs_interface(sys_net / iface)
        if run_ethtool:
            et_stats, et_err = _read_ethtool(iface)
        else:
            et_stats, et_err = {}, None
        entry["ethtool_stats"] = et_stats
        entry["ethtool_error"] = et_err
        iface_data[iface] = entry

    return {
        "timestamp_ns": time.monotonic_ns(),
        "proc_net_dev": parse_proc_net_dev(_read_text(proc_net / "dev")),
        "softnet_stat": parse_softnet_stat(_read_text(proc_net / "softnet_stat")),
        "snmp": parse_kv_table(_read_text(proc_net / "snmp")),
        "snmp6": parse_snmp6(_read_text(proc_net / "snmp6")),
        "netstat": parse_kv_table(_read_text(proc_net / "netstat")),
        "ptype": parse_proc_net_ptype(_read_text(proc_net / "ptype")),
        "interfaces": iface_data,
    }


def capture_interval(
    seconds: float = 60.0,
    interfaces: list[str] | None = None,
    run_ethtool: bool = True,
) -> dict[str, Any]:
    before = capture_snapshot(interfaces=interfaces, run_ethtool=run_ethtool)
    if seconds > 0:
        deadline = time.monotonic() + seconds
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            time.sleep(remaining)
    after = capture_snapshot(interfaces=interfaces, run_ethtool=run_ethtool)
    elapsed = (after["timestamp_ns"] - before["timestamp_ns"]) / 1_000_000_000
    return {"seconds": round(elapsed, 3), "before": before, "after": after}


def _collect_protocol_drops(
    before: dict[str, Any], after: dict[str, Any]
) -> tuple[dict[str, int], list[str]]:
    drops: dict[str, int] = {}
    regressions: list[str] = []

    for section, spec in (("snmp", SNMP_PROTOCOL_DROP_KEYS), ("netstat", NETSTAT_PROTOCOL_DROP_KEYS)):
        b_tbl = before.get(section, {})
        a_tbl = after.get(section, {})
        for prefix, keys in spec.items():
            d_map, regs = diff_counter_map(b_tbl.get(prefix, {}), a_tbl.get(prefix, {}))
            regressions.extend(f"{prefix}.{k}" for k in regs)
            for key in keys:
                val = d_map.get(key, 0)
                if val > 0:
                    drops[f"{prefix}.{key}"] = val

    s6_delta, s6_regs = diff_counter_map(before.get("snmp6", {}), after.get("snmp6", {}))
    regressions.extend(s6_regs)
    for key in SNMP6_PROTOCOL_DROP_KEYS:
        val = s6_delta.get(key, 0)
        if val > 0:
            drops[key] = val

    return drops, regressions


def _classify_interface(
    iface: str,
    before: dict[str, Any],
    after: dict[str, Any],
    host_softnet_dropped: int,
    host_counters_missing: bool,
    host_counter_reset: bool,
    protocol_drops: dict[str, int],
) -> dict[str, Any]:
    b_dev = before.get("proc_net_dev", {}).get(iface, {})
    a_dev = after.get("proc_net_dev", {}).get(iface, {})
    dev_delta, dev_regs = diff_counter_map(b_dev, a_dev)

    b_if = before.get("interfaces", {}).get(iface, {})
    a_if = after.get("interfaces", {}).get(iface, {})
    sys_delta, sys_regs = diff_counter_map(
        b_if.get("statistics", {}), a_if.get("statistics", {})
    )
    et_delta, et_regs = diff_counter_map(
        b_if.get("ethtool_stats", {}), a_if.get("ethtool_stats", {})
    )

    cc_before = b_if.get("carrier_changes")
    cc_after = a_if.get("carrier_changes")
    carrier_changes_regressed = (
        isinstance(cc_before, int) and isinstance(cc_after, int) and cc_after < cc_before
    )
    if isinstance(cc_before, int) and isinstance(cc_after, int):
        carrier_changes_delta: int | None = 0 if carrier_changes_regressed else cc_after - cc_before
    else:
        carrier_changes_delta = None

    carrier_before = b_if.get("carrier")
    carrier_after = a_if.get("carrier")
    operstate_before = b_if.get("operstate")
    operstate_after = a_if.get("operstate")

    missing_counters: list[str] = []
    if "rx_dropped" not in sys_delta and "rx_drop" not in dev_delta:
        missing_counters.append("rx_dropped")
    if "rx_errors" not in sys_delta and "rx_errs" not in dev_delta:
        missing_counters.append("rx_errors")
    if (carrier_before is None or carrier_after is None) and (
        operstate_before is None or operstate_after is None
    ):
        missing_counters.append("carrier_or_operstate")

    link_loss = bool(
        (carrier_changes_delta or 0) > 0
        or (carrier_before == 1 and carrier_after == 0)
        or (operstate_before == "up" and operstate_after not in (None, "up"))
        or sys_delta.get("tx_carrier_errors", 0) > 0
        or dev_delta.get("tx_carrier", 0) > 0
    )

    hw_errors: dict[str, int] = {}
    for key in SYSFS_HW_DROP_KEYS:
        if sys_delta.get(key, 0) > 0:
            hw_errors[f"sysfs.{key}"] = sys_delta[key]
    for key in ETHTOOL_HW_DROP_KEYS:
        if et_delta.get(key, 0) > 0:
            hw_errors[f"ethtool.{key}"] = et_delta[key]
    for key in PROC_NET_DEV_HW_DROP_KEYS:
        if dev_delta.get(key, 0) > 0:
            hw_errors[f"proc_net_dev.{key}"] = dev_delta[key]
    driver_or_nic_hardware = bool(hw_errors)

    rx_dropped_delta: int | None = (
        sys_delta["rx_dropped"] if "rx_dropped" in sys_delta else dev_delta.get("rx_drop")
    )
    rx_errors_delta: int | None = (
        sys_delta["rx_errors"] if "rx_errors" in sys_delta else dev_delta.get("rx_errs")
    )
    any_iface_reset = bool(dev_regs or sys_regs or et_regs or carrier_changes_regressed)
    host_drops_observed = host_softnet_dropped > 0 or bool(protocol_drops)

    if any_iface_reset:
        verdict = "counter_reset"
    elif rx_dropped_delta is None:
        verdict = "unknown"
    elif link_loss:
        verdict = "link_loss"
    elif driver_or_nic_hardware:
        verdict = "driver_or_nic_hardware"
    elif rx_dropped_delta == 0:
        verdict = "unknown" if missing_counters else "clean"
    elif host_counters_missing or host_counter_reset:
        verdict = "unknown"
    elif host_drops_observed:
        verdict = "netdev_rx_dropped_with_host_drops"
    else:
        verdict = "netdev_rx_dropped_only"

    return {
        "verdict": verdict,
        "rx_packets_delta": sys_delta.get("rx_packets", dev_delta.get("rx_packets", 0)),
        "rx_bytes_delta": sys_delta.get("rx_bytes", dev_delta.get("rx_bytes", 0)),
        "rx_dropped_delta": rx_dropped_delta,
        "rx_errors_delta": rx_errors_delta,
        "tx_packets_delta": sys_delta.get("tx_packets", dev_delta.get("tx_packets", 0)),
        "tx_dropped_delta": sys_delta.get("tx_dropped", dev_delta.get("tx_drop", 0)),
        "multicast_delta": sys_delta.get("multicast", dev_delta.get("rx_multicast", 0)),
        "ethtool_multicast_delta": et_delta.get("multicast", et_delta.get("rx_multicast", 0)),
        "ethtool_broadcast_delta": et_delta.get("broadcast", et_delta.get("rx_broadcast", 0)),
        "carrier_changes_delta": carrier_changes_delta,
        "carrier": {"before": carrier_before, "after": carrier_after},
        "operstate": {"before": operstate_before, "after": operstate_after},
        "buckets": {
            "link_loss": link_loss,
            "driver_or_nic_hardware": driver_or_nic_hardware,
            "counter_reset": any_iface_reset,
            "missing_counters": bool(missing_counters),
            "host_drops_observed": host_drops_observed,
        },
        "missing_counters": missing_counters,
        "hardware_error_counters": hw_errors,
        "ethtool_available": a_if.get("ethtool_error") is None and bool(a_if.get("ethtool_stats")),
        "counter_regressions": {
            "proc_net_dev": dev_regs,
            "sysfs_statistics": sys_regs,
            "ethtool": et_regs,
            "carrier_changes": carrier_changes_regressed,
        },
    }


def analyze_interval(
    before: dict[str, Any],
    after: dict[str, Any],
    interfaces: list[str] | None = None,
) -> dict[str, Any]:
    b_sn_entry = before.get("softnet_stat", {})
    a_sn_entry = after.get("softnet_stat", {})
    b_sn = b_sn_entry.get("totals", {})
    a_sn = a_sn_entry.get("totals", {})
    sn_delta, sn_regs = diff_counter_map(b_sn, a_sn)
    softnet_missing = (
        "dropped" not in sn_delta
        or b_sn_entry.get("cpus") == []
        or a_sn_entry.get("cpus") == []
    )
    protocol_missing = not (
        before.get("snmp")
        and after.get("snmp")
        and before.get("netstat")
        and after.get("netstat")
    )
    protocol_drops, proto_regs = _collect_protocol_drops(before, after)
    host_counter_reset = bool(sn_regs or proto_regs)
    host_counters_missing = softnet_missing or protocol_missing

    if interfaces is not None:
        target_ifaces = list(interfaces)
    else:
        names = set(before.get("interfaces", {})) | set(after.get("interfaces", {}))
        if not names:
            names = (set(before.get("proc_net_dev", {})) | set(after.get("proc_net_dev", {}))) - {"lo"}
        target_ifaces = sorted(names)

    per_iface: dict[str, Any] = {}
    for iface in target_ifaces:
        per_iface[iface] = _classify_interface(
            iface,
            before,
            after,
            sn_delta.get("dropped", 0),
            host_counters_missing,
            host_counter_reset,
            protocol_drops,
        )

    elapsed_ns = after.get("timestamp_ns", 0) - before.get("timestamp_ns", 0)
    return {
        "seconds": round(max(0, elapsed_ns) / 1_000_000_000, 3),
        "softnet_delta": sn_delta,
        "softnet_missing": softnet_missing,
        "softnet_regressions": sn_regs,
        "protocol_drops": protocol_drops,
        "protocol_missing": protocol_missing,
        "protocol_regressions": proto_regs,
        "registered_ptypes": after.get("ptype", before.get("ptype", [])),
        "interfaces": per_iface,
    }


def format_human_report(report: dict[str, Any]) -> str:
    lines = [f"RX Drop Audit ({report['seconds']}s)"]
    if report.get("softnet_missing"):
        lines.append("  softnet: missing")
    else:
        sn = report.get("softnet_delta", {})
        lines.append(
            f"  softnet: processed={sn.get('processed', 0)} dropped={sn.get('dropped', 0)} time_squeeze={sn.get('time_squeeze', 0)}"
        )
    if report.get("protocol_missing"):
        lines.append("  protocol_drops: missing")
    else:
        proto = report.get("protocol_drops", {})
        lines.append(
            "  protocol_drops: "
            + (", ".join(f"{k}={v}" for k, v in sorted(proto.items())) if proto else "none")
        )
    for iface, info in report.get("interfaces", {}).items():
        lines.append(
            f"  {iface}: verdict={info['verdict']} rx_packets={info['rx_packets_delta']} "
            f"rx_dropped={info['rx_dropped_delta']} rx_errors={info['rx_errors_delta']} "
            f"carrier_changes={info['carrier_changes_delta']}"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Linux RX drop counter audit.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--capture", action="store_true", help="Capture before/after counter snapshots.")
    mode.add_argument("--analyze", type=Path, help="Analyze a saved interval JSON file.")
    parser.add_argument("--seconds", type=float, default=60.0, help="Capture interval in seconds.")
    parser.add_argument("--interfaces", help="Comma-separated interface list.")
    parser.add_argument("--no-ethtool", action="store_true", help="Skip ethtool -S calls.")
    parser.add_argument("--output", type=Path, help="Write raw interval JSON (with --capture).")
    parser.add_argument("--json", action="store_true", help="Print structured JSON report.")
    args = parser.parse_args(argv)

    ifaces = (
        [item.strip() for item in args.interfaces.split(",") if item.strip()]
        if args.interfaces
        else None
    )

    if args.capture:
        interval = capture_interval(
            seconds=args.seconds, interfaces=ifaces, run_ethtool=not args.no_ethtool
        )
        if args.output is not None:
            args.output.write_text(json.dumps(interval, indent=2) + "\n", encoding="utf-8")
        report = analyze_interval(interval["before"], interval["after"], interfaces=ifaces)
    else:
        payload = json.loads(args.analyze.read_text(encoding="utf-8"))
        report = analyze_interval(payload["before"], payload["after"], interfaces=ifaces)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_human_report(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
