#!/usr/bin/env python3
"""Unit tests for tools/rx_drop_audit.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import rx_drop_audit as audit  # noqa: E402


PROC_NET_DEV_SAMPLE = """\
Inter-|   Receive                                                |  Transmit
 face |bytes    packets errs drop fifo frame compressed multicast|bytes    packets errs drop fifo colls carrier compressed
    lo:    1200      10    0    0    0     0          0         0     1200      10    0    0    0     0       0          0
enp0s31f6:   52201     275    0   44    0     0          0        12     2258      26    0    0    0     0       0          0
wlp0s20f3:   37539     195    0    0    0     0          0         0       62       1    0    0    0     0       0          0
"""

ETHTOOL_SAMPLE = """\
NIC statistics:
     rx_packets: 275
     tx_packets: 26
     rx_bytes: 52201
     rx_errors: 0
     rx_missed_errors: 0
     rx_no_buffer_count: 0
     rx_broadcast: 10
     rx_multicast: 34
"""

SOFTNET_SAMPLE = """\
00001000 00000000 00000001 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
00000a00 00000002 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
"""

SNMP_SAMPLE = """\
Ip: Forwarding DefaultTTL InReceives InHdrErrors InAddrErrors ForwDatagrams InUnknownProtos InDiscards InDelivers
Ip: 2 64 500 0 0 0 12 0 488
Udp: InDatagrams NoPorts InErrors OutDatagrams RcvbufErrors SndbufErrors
Udp: 100 1 0 50 3 0
"""

SNMP6_SAMPLE = """\
Ip6InReceives                           200
Ip6InNoRoutes                           4
Ip6InDiscards                           0
"""

NETSTAT_SAMPLE = """\
TcpExt: SyncookiesSent ListenDrops TCPRcvQDrop TCPBacklogDrop
TcpExt: 0 1 0 0
IpExt: InNoRoutes InTruncatedPkts InCsumErrors InOctets
IpExt: 0 0 0 90000
"""


def _make_snapshot(
    *,
    ts_ns: int,
    rx_packets: int = 100,
    rx_bytes: int = 10000,
    rx_dropped: int = 0,
    rx_errors: int = 0,
    carrier: int = 1,
    carrier_changes: int = 2,
    operstate: str = "up",
    sysfs_extra: dict[str, int] | None = None,
    ethtool_stats: dict[str, int] | None = None,
    softnet_dropped: int = 0,
    softnet_squeeze: int = 0,
    ip_unknown_protos: int = 0,
    ip6_no_routes: int = 0,
) -> dict:
    sys_stats = {
        "rx_packets": rx_packets,
        "rx_bytes": rx_bytes,
        "rx_dropped": rx_dropped,
        "rx_errors": rx_errors,
        "rx_missed_errors": 0,
        "rx_fifo_errors": 0,
        "rx_over_errors": 0,
        "rx_crc_errors": 0,
        "rx_frame_errors": 0,
        "rx_length_errors": 0,
        "tx_packets": 20,
        "tx_dropped": 0,
        "tx_carrier_errors": 0,
        "multicast": 10,
    }
    if sysfs_extra:
        sys_stats.update(sysfs_extra)
    return {
        "timestamp_ns": ts_ns,
        "proc_net_dev": {
            "enp0s31f6": {
                "rx_bytes": rx_bytes,
                "rx_packets": rx_packets,
                "rx_errs": rx_errors,
                "rx_drop": rx_dropped,
                "tx_packets": 20,
                "tx_drop": 0,
                "tx_carrier": sys_stats["tx_carrier_errors"],
            }
        },
        "softnet_stat": {
            "totals": {
                "processed": 1000,
                "dropped": softnet_dropped,
                "time_squeeze": softnet_squeeze,
            }
        },
        "snmp": {"Ip": {"InUnknownProtos": ip_unknown_protos}},
        "snmp6": {"Ip6InNoRoutes": ip6_no_routes},
        "netstat": {"TcpExt": {"TCPRcvQDrop": 0, "IPReversePathFilter": 0}, "IpExt": {"InNoRoutes": 0}},
        "interfaces": {
            "enp0s31f6": {
                "operstate": operstate,
                "carrier": carrier,
                "carrier_changes": carrier_changes,
                "statistics": sys_stats,
                "ethtool_stats": ethtool_stats or {"rx_missed_errors": 0, "rx_no_buffer_count": 0},
                "ethtool_error": None,
            }
        },
    }


class RxDropAuditTests(unittest.TestCase):
    def test_parsers(self) -> None:
        dev = audit.parse_proc_net_dev(PROC_NET_DEV_SAMPLE)
        self.assertEqual(dev["enp0s31f6"]["rx_packets"], 275)
        self.assertEqual(dev["enp0s31f6"]["rx_drop"], 44)
        self.assertEqual(dev["wlp0s20f3"]["rx_drop"], 0)

        et = audit.parse_ethtool_stats(ETHTOOL_SAMPLE)
        self.assertEqual(et["rx_missed_errors"], 0)
        self.assertEqual(et["rx_multicast"], 34)

        sn = audit.parse_softnet_stat(SOFTNET_SAMPLE)
        self.assertEqual(len(sn["cpus"]), 2)
        self.assertEqual(sn["totals"]["processed"], 0x1000 + 0xA00)
        self.assertEqual(sn["totals"]["dropped"], 2)
        self.assertEqual(sn["totals"]["time_squeeze"], 1)

        snmp = audit.parse_kv_table(SNMP_SAMPLE)
        self.assertEqual(snmp["Ip"]["InUnknownProtos"], 12)
        self.assertEqual(snmp["Udp"]["RcvbufErrors"], 3)

        snmp6 = audit.parse_snmp6(SNMP6_SAMPLE)
        self.assertEqual(snmp6["Ip6InNoRoutes"], 4)

        netstat = audit.parse_kv_table(NETSTAT_SAMPLE)
        self.assertEqual(netstat["TcpExt"]["ListenDrops"], 1)

    def test_diff_counter_map_detects_regression(self) -> None:
        deltas, regs = audit.diff_counter_map({"a": 10, "b": 5}, {"a": 15, "b": 2})
        self.assertEqual(deltas, {"a": 5, "b": 0})
        self.assertEqual(regs, ["b"])

    def test_classify_clean(self) -> None:
        before = _make_snapshot(ts_ns=1_000_000_000)
        after = _make_snapshot(ts_ns=61_000_000_000, rx_packets=200, rx_bytes=20000)
        report = audit.analyze_interval(before, after)
        iface = report["interfaces"]["enp0s31f6"]
        self.assertEqual(iface["verdict"], "clean")
        self.assertEqual(iface["rx_dropped_delta"], 0)

    def test_classify_link_loss(self) -> None:
        before = _make_snapshot(ts_ns=0, carrier=1, carrier_changes=2)
        after = _make_snapshot(
            ts_ns=60_000_000_000,
            carrier=0,
            carrier_changes=3,
            operstate="down",
            sysfs_extra={"tx_carrier_errors": 1},
        )
        report = audit.analyze_interval(before, after)
        iface = report["interfaces"]["enp0s31f6"]
        self.assertEqual(iface["verdict"], "link_loss")
        self.assertTrue(iface["buckets"]["link_loss"])
        self.assertEqual(iface["carrier_changes_delta"], 1)

    def test_classify_driver_hardware_drop(self) -> None:
        before = _make_snapshot(ts_ns=0)
        after = _make_snapshot(
            ts_ns=60_000_000_000,
            rx_dropped=5,
            sysfs_extra={"rx_missed_errors": 5},
            ethtool_stats={"rx_missed_errors": 5, "rx_no_buffer_count": 2},
        )
        report = audit.analyze_interval(before, after)
        iface = report["interfaces"]["enp0s31f6"]
        self.assertEqual(iface["verdict"], "driver_or_nic_hardware")
        self.assertTrue(iface["buckets"]["driver_or_nic_hardware"])
        self.assertEqual(iface["rx_dropped_delta"], 5)
        self.assertEqual(iface["hardware_error_counters"]["sysfs.rx_missed_errors"], 5)
        self.assertEqual(iface["hardware_error_counters"]["ethtool.rx_no_buffer_count"], 2)

    def test_multi_nic_global_softnet_and_protocol_drops_are_host_scoped(self) -> None:
        def two_nic(ts_ns: int, eth_drop: int, wlan_drop: int, softnet_drop: int, proto: int = 0, rpf: int = 0) -> dict:
            snap = _make_snapshot(
                ts_ns=ts_ns,
                rx_dropped=eth_drop,
                softnet_dropped=softnet_drop,
                ip_unknown_protos=proto,
            )
            snap["netstat"]["TcpExt"]["IPReversePathFilter"] = rpf
            snap["interfaces"]["wlan0"] = {
                "operstate": "up",
                "carrier": 1,
                "carrier_changes": 2,
                "statistics": {
                    "rx_packets": 100,
                    "rx_bytes": 10000,
                    "rx_dropped": wlan_drop,
                    "rx_errors": 0,
                    "tx_packets": 10,
                    "tx_dropped": 0,
                    "tx_carrier_errors": 0,
                    "multicast": 0,
                },
                "ethtool_stats": {},
                "ethtool_error": None,
            }
            return snap

        before = two_nic(0, eth_drop=0, wlan_drop=0, softnet_drop=0)
        after_sn = two_nic(60_000_000_000, eth_drop=7, wlan_drop=0, softnet_drop=5)
        sn_report = audit.analyze_interval(before, after_sn)
        self.assertEqual(sn_report["softnet_delta"]["dropped"], 5)
        self.assertEqual(sn_report["interfaces"]["wlan0"]["verdict"], "clean")
        self.assertEqual(sn_report["interfaces"]["enp0s31f6"]["verdict"], "netdev_rx_dropped_with_host_drops")
        self.assertEqual(sn_report["interfaces"]["enp0s31f6"]["rx_dropped_delta"], 7)

        after_proto = two_nic(60_000_000_000, eth_drop=4, wlan_drop=0, softnet_drop=0, proto=2, rpf=3)
        proto_report = audit.analyze_interval(before, after_proto)
        self.assertEqual(proto_report["protocol_drops"]["Ip.InUnknownProtos"], 2)
        self.assertEqual(proto_report["protocol_drops"]["TcpExt.IPReversePathFilter"], 3)
        self.assertEqual(proto_report["interfaces"]["wlan0"]["verdict"], "clean")
        self.assertEqual(proto_report["interfaces"]["enp0s31f6"]["verdict"], "netdev_rx_dropped_with_host_drops")
        self.assertEqual(proto_report["interfaces"]["enp0s31f6"]["rx_dropped_delta"], 4)

    def test_missing_counters_return_unknown_never_clean(self) -> None:
        before = _make_snapshot(ts_ns=0)
        after_no_drop = _make_snapshot(ts_ns=60_000_000_000)
        del after_no_drop["interfaces"]["enp0s31f6"]["statistics"]["rx_dropped"]
        del after_no_drop["proc_net_dev"]["enp0s31f6"]["rx_drop"]
        r1 = audit.analyze_interval(before, after_no_drop)
        self.assertEqual(r1["interfaces"]["enp0s31f6"]["verdict"], "unknown")
        self.assertIn("rx_dropped", r1["interfaces"]["enp0s31f6"]["missing_counters"])

        after_no_carrier = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=0)
        after_no_carrier["interfaces"]["enp0s31f6"]["carrier"] = None
        after_no_carrier["interfaces"]["enp0s31f6"]["operstate"] = None
        r2 = audit.analyze_interval(before, after_no_carrier)
        self.assertEqual(r2["interfaces"]["enp0s31f6"]["verdict"], "unknown")
        self.assertIn("carrier_or_operstate", r2["interfaces"]["enp0s31f6"]["missing_counters"])

        after_no_softnet = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=5)
        after_no_softnet["softnet_stat"] = audit.parse_softnet_stat("")
        self.assertEqual(after_no_softnet["softnet_stat"], {"cpus": [], "totals": {}})
        r3 = audit.analyze_interval(before, after_no_softnet)
        self.assertTrue(r3["softnet_missing"])
        self.assertEqual(r3["interfaces"]["enp0s31f6"]["verdict"], "unknown")
        self.assertIn("softnet: missing", audit.format_human_report(r3))

        after_no_proto = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=5)
        after_no_proto["netstat"] = {}
        r4 = audit.analyze_interval(before, after_no_proto)
        self.assertTrue(r4["protocol_missing"])
        self.assertEqual(r4["interfaces"]["enp0s31f6"]["verdict"], "unknown")
        self.assertIn("protocol_drops: missing", audit.format_human_report(r4))

    def test_proc_net_dev_rx_errs_without_sysfs_is_not_clean(self) -> None:
        b = _make_snapshot(ts_ns=0)
        a = _make_snapshot(ts_ns=60_000_000_000)
        b["interfaces"]["enp0s31f6"]["statistics"] = {}
        a["interfaces"]["enp0s31f6"]["statistics"] = {}
        a["proc_net_dev"]["enp0s31f6"]["rx_errs"] = 8
        report = audit.analyze_interval(b, a)
        iface = report["interfaces"]["enp0s31f6"]
        self.assertEqual(iface["rx_errors_delta"], 8)
        self.assertEqual(iface["verdict"], "driver_or_nic_hardware")
        self.assertEqual(iface["hardware_error_counters"]["proc_net_dev.rx_errs"], 8)

    def test_counter_reset_returns_counter_reset_or_unknown_never_clean(self) -> None:
        before = _make_snapshot(ts_ns=0, rx_dropped=10, carrier_changes=4, softnet_dropped=5)
        after_drop_reset = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=2, carrier_changes=4, softnet_dropped=5)
        r1 = audit.analyze_interval(before, after_drop_reset)
        self.assertEqual(r1["interfaces"]["enp0s31f6"]["verdict"], "counter_reset")

        after_cc_reset = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=10, carrier_changes=1, softnet_dropped=5)
        r2 = audit.analyze_interval(before, after_cc_reset)
        self.assertEqual(r2["interfaces"]["enp0s31f6"]["verdict"], "counter_reset")
        self.assertTrue(r2["interfaces"]["enp0s31f6"]["counter_regressions"]["carrier_changes"])

        after_sn_reset = _make_snapshot(ts_ns=60_000_000_000, rx_dropped=15, carrier_changes=4, softnet_dropped=1)
        r3 = audit.analyze_interval(before, after_sn_reset)
        self.assertEqual(r3["softnet_regressions"], ["dropped"])
        self.assertEqual(r3["interfaces"]["enp0s31f6"]["verdict"], "unknown")

    def test_capture_snapshot_fake_proc_sys_and_cli_analyze(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proc = root / "proc"
            proc_net = proc / "net"
            proc_net.mkdir(parents=True)
            (proc_net / "dev").write_text(PROC_NET_DEV_SAMPLE, encoding="utf-8")
            (proc_net / "softnet_stat").write_text(SOFTNET_SAMPLE, encoding="utf-8")
            (proc_net / "snmp").write_text(SNMP_SAMPLE, encoding="utf-8")
            (proc_net / "snmp6").write_text(SNMP6_SAMPLE, encoding="utf-8")
            (proc_net / "netstat").write_text(NETSTAT_SAMPLE, encoding="utf-8")
            (proc_net / "ptype").write_text(
                "Type Device      Function\n888e          packet_rcv [af_packet]\n0800          ip_rcv\n0806          arp_rcv\n86dd          ipv6_rcv\n",
                encoding="utf-8",
            )

            sys_net = root / "sys_net"
            eth_stats = sys_net / "enp0s31f6" / "statistics"
            eth_stats.mkdir(parents=True)
            (sys_net / "enp0s31f6" / "device").mkdir()
            (sys_net / "enp0s31f6" / "operstate").write_text("up\n", encoding="utf-8")
            (sys_net / "enp0s31f6" / "carrier").write_text("1\n", encoding="utf-8")
            (sys_net / "enp0s31f6" / "carrier_changes").write_text("2\n", encoding="utf-8")
            (eth_stats / "rx_packets").write_text("275\n", encoding="utf-8")
            (eth_stats / "rx_dropped").write_text("44\n", encoding="utf-8")
            (sys_net / "lo").mkdir()

            snap = audit.capture_snapshot(proc=proc, sys_net=sys_net, run_ethtool=False)
            self.assertEqual(list(snap["interfaces"].keys()), ["enp0s31f6"])
            self.assertEqual(snap["interfaces"]["enp0s31f6"]["statistics"]["rx_dropped"], 44)
            self.assertEqual(snap["ptype"], ["888e", "0800", "0806", "86dd"])

            interval_path = root / "interval.json"
            interval_path.write_text(
                json.dumps({
                    "before": _make_snapshot(ts_ns=0),
                    "after": _make_snapshot(ts_ns=60_000_000_000, rx_dropped=44),
                }),
                encoding="utf-8",
            )
            res = subprocess.run(
                [sys.executable, "-B", str(ROOT / "tools" / "rx_drop_audit.py"), "--analyze", str(interval_path), "--json"],
                capture_output=True,
                text=True,
                check=True,
            )
            parsed = json.loads(res.stdout)
            self.assertEqual(parsed["interfaces"]["enp0s31f6"]["verdict"], "netdev_rx_dropped_only")

    def test_thinkpad_signature_with_no_ethtool(self) -> None:
        ptypes = ["888e", "0800", "0806", "86dd"]
        tp_before = _make_snapshot(ts_ns=0, ethtool_stats={})
        tp_before["ptype"] = ptypes
        tp_before["interfaces"]["enp0s31f6"]["ethtool_error"] = "[Errno 2] No such file or directory: 'ethtool'"
        tp_before["interfaces"]["wlp0s20f3"] = {
            "operstate": "up",
            "carrier": 1,
            "carrier_changes": 2,
            "statistics": {"rx_packets": 100, "rx_bytes": 10000, "rx_dropped": 0, "rx_errors": 0, "tx_packets": 10, "tx_dropped": 0, "tx_carrier_errors": 0, "multicast": 0},
            "ethtool_stats": {},
            "ethtool_error": "[Errno 2] No such file or directory: 'ethtool'",
        }

        tp_after = _make_snapshot(
            ts_ns=60_005_000_000,
            rx_packets=21892,
            rx_bytes=31436772,
            rx_dropped=44,
            ethtool_stats={},
        )
        tp_after["ptype"] = ptypes
        tp_after["softnet_stat"]["totals"]["processed"] = 8086
        tp_after["interfaces"]["enp0s31f6"]["ethtool_error"] = "[Errno 2] No such file or directory: 'ethtool'"
        tp_after["interfaces"]["wlp0s20f3"] = {
            "operstate": "up",
            "carrier": 1,
            "carrier_changes": 2,
            "statistics": {"rx_packets": 133, "rx_bytes": 13975, "rx_dropped": 2, "rx_errors": 0, "tx_packets": 19, "tx_dropped": 0, "tx_carrier_errors": 0, "multicast": 0},
            "ethtool_stats": {},
            "ethtool_error": "[Errno 2] No such file or directory: 'ethtool'",
        }

        tp_report = audit.analyze_interval(tp_before, tp_after)
        self.assertEqual(tp_report["registered_ptypes"], ptypes)
        for iface in ("enp0s31f6", "wlp0s20f3"):
            self.assertEqual(tp_report["interfaces"][iface]["verdict"], "netdev_rx_dropped_only")
            self.assertFalse(tp_report["interfaces"][iface]["ethtool_available"])
            self.assertFalse(tp_report["interfaces"][iface]["buckets"]["host_drops_observed"])


if __name__ == "__main__":
    unittest.main()
