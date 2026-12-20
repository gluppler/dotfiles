"""Unit tests for tools/power_evidence.py."""

from __future__ import annotations

from copy import deepcopy
import errno
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))

import power_evidence


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _build_synthetic_host(
    root: Path,
    *,
    mains_online: int = 1,
    bat_status: str = "Not charging",
    energy_now: int = 40_000_000,
    power_now: int = 0,
    charge_now: int | None = None,
    voltage_now: int = 11_500_000,
    start_thresh: int = 0,
    end_thresh: int = 100,
    brightness: int = 150,
    drm_mode: str = "1920x1080",
    drm_dpms: str = "On",
    epp: str = "balance_performance",
    governor: str = "powersave",
    rapl_domains: dict[str, tuple[str, int, int, bool]] | None = None,
    cpu_busy: int = 1000,
    cpu_idle: int = 9000,
    include_mains: bool = True,
    include_battery: bool = True,
    include_backlight: bool = True,
    include_drm: bool = True,
) -> tuple[Path, Path]:
    sys_root = root / "sys"
    proc_root = root / "proc"

    if include_mains:
        _write(sys_root / "class/power_supply/AC/type", "Mains\n")
        _write(sys_root / "class/power_supply/AC/online", f"{mains_online}\n")

    _write(sys_root / "class/power_supply/ucsi-source-psy-USBC000:001/type", "USB\n")
    _write(sys_root / "class/power_supply/ucsi-source-psy-USBC000:001/online", "0\n")
    _write(sys_root / "class/power_supply/ucsi-source-psy-USBC000:001/status", "Not charging\n")

    if include_battery:
        bat = sys_root / "class/power_supply/BAT0"
        _write(bat / "type", "Battery\n")
        _write(bat / "status", f"{bat_status}\n")
        _write(bat / "capacity", "80\n")
        if charge_now is not None:
            _write(bat / "charge_now", f"{charge_now}\n")
            _write(bat / "charge_full", "4500000\n")
        else:
            _write(bat / "energy_now", f"{energy_now}\n")
            _write(bat / "energy_full", "50000000\n")
            _write(bat / "energy_full_design", "50500000\n")
        _write(bat / "power_now", f"{power_now}\n")
        _write(bat / "voltage_now", f"{voltage_now}\n")
        _write(bat / "charge_control_start_threshold", f"{start_thresh}\n")
        _write(bat / "charge_control_end_threshold", f"{end_thresh}\n")

    for cpu_idx in (0, 1):
        cf = sys_root / f"devices/system/cpu/cpu{cpu_idx}/cpufreq"
        _write(cf / "scaling_driver", "intel_pstate\n")
        _write(cf / "scaling_governor", f"{governor}\n")
        _write(cf / "energy_performance_preference", f"{epp}\n")

    _write(sys_root / "power/mem_sleep", "[s2idle] deep\n")

    if include_backlight:
        bl = sys_root / "class/backlight/intel_backlight"
        _write(bl / "brightness", f"{brightness}\n")
        _write(bl / "actual_brightness", f"{brightness}\n")
        _write(bl / "max_brightness", "400\n")
        _write(bl / "bl_power", "0\n")

    if include_drm:
        edp = sys_root / "class/drm/card1-eDP-1"
        _write(edp / "status", "connected\n")
        _write(edp / "enabled", "enabled\n")
        _write(edp / "dpms", f"{drm_dpms}\n")
        _write(edp / "modes", f"{drm_mode}\n1280x720\n")

    if rapl_domains:
        for dom_id, (label, energy_uj, max_range_uj, readable) in rapl_domains.items():
            dom_dir = sys_root / "class/powercap" / dom_id
            _write(dom_dir / "name", f"{label}\n")
            _write(dom_dir / "max_energy_range_uj", f"{max_range_uj}\n")
            energy_file = _write(dom_dir / "energy_uj", f"{energy_uj}\n")
            if not readable:
                os.chmod(energy_file, 0o000)

    _write(sys_root / "class/thermal/thermal_zone0/type", "x86_pkg_temp\n")
    _write(sys_root / "class/thermal/thermal_zone0/temp", "41000\n")
    _write(sys_root / "class/thermal/thermal_zone4/type", "SEN4\n")
    _write(sys_root / "class/thermal/thermal_zone4/temp", "35000\n")

    _write(proc_root / "stat", f"cpu  {cpu_busy} 0 0 {cpu_idle} 0 0 0 0 0 0\n")
    return sys_root, proc_root


def _restore_tree_perms(root: Path) -> None:
    for path in root.rglob("*"):
        if path.is_file():
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass


def _portable_services() -> dict[str, dict[str, str]]:
    return {
        "tlp.service": {"load_state": "not-found", "active_state": "inactive"},
        "thermald.service": {"load_state": "not-found", "active_state": "inactive"},
        "power-profiles-daemon.service": {"load_state": "not-found", "active_state": "inactive"},
        "upower.service": {"load_state": "loaded", "active_state": "active"},
        "tlp-pd.service": {"load_state": "not-found", "active_state": "inactive"},
        "tuned.service": {"load_state": "not-found", "active_state": "inactive"},
    }


def _tlp_services() -> dict[str, dict[str, str]]:
    return {
        "tlp.service": {"load_state": "loaded", "active_state": "active"},
        "thermald.service": {"load_state": "loaded", "active_state": "active"},
        "power-profiles-daemon.service": {"load_state": "masked", "active_state": "inactive"},
        "upower.service": {"load_state": "loaded", "active_state": "active"},
        "tlp-pd.service": {"load_state": "not-found", "active_state": "inactive"},
        "tuned.service": {"load_state": "not-found", "active_state": "inactive"},
    }


def _make_interval(
    before: dict[str, object],
    after: dict[str, object],
    seconds: float = 60.0,
) -> dict[str, object]:
    b = dict(before)
    a = dict(after)
    b["timestamp_ns"] = 1_000_000_000_000
    a["timestamp_ns"] = 1_000_000_000_000 + int(seconds * 1_000_000_000)
    return {"seconds": seconds, "before": b, "after": a}


def _capture_interval(
    root: Path,
    tag: str,
    before_kw: dict[str, object],
    after_kw: dict[str, object],
    *,
    seconds: float = 60.0,
    service_reader: object = None,
    niri_reader: object = None,
) -> dict[str, object]:
    sys_b, proc_b = _build_synthetic_host(root / f"{tag}_b", **before_kw)
    sys_a, proc_a = _build_synthetic_host(root / f"{tag}_a", **after_kw)
    snap_b = power_evidence.capture_snapshot(
        sys_b, proc_b, run_commands=False, service_reader=service_reader, niri_reader=niri_reader
    )
    snap_a = power_evidence.capture_snapshot(
        sys_a, proc_a, run_commands=False, service_reader=service_reader, niri_reader=niri_reader
    )
    return _make_interval(snap_b, snap_a, seconds=seconds)


def _reference_pair(root: Path, *, readable_rapl: bool = True) -> tuple[dict[str, object], dict[str, object]]:
    ac_rapl = {"intel-rapl:0": ("package-0", 1_000_000, 1_000_000_000, readable_rapl)}
    ac_rapl_after = {"intel-rapl:0": ("package-0", 121_000_000, 1_000_000_000, readable_rapl)}
    bat_rapl = {"intel-rapl:0": ("package-0", 1_000_000, 1_000_000_000, readable_rapl)}
    bat_rapl_after = {"intel-rapl:0": ("package-0", 61_000_000, 1_000_000_000, readable_rapl)}
    ac_iv = _capture_interval(
        root,
        "ref_ac",
        dict(mains_online=1, bat_status="Full", epp="balance_performance", rapl_domains=ac_rapl),
        dict(
            mains_online=1,
            bat_status="Full",
            epp="balance_performance",
            rapl_domains=ac_rapl_after,
            cpu_busy=1020,
            cpu_idle=9980,
        ),
        service_reader=_tlp_services,
    )
    bat_iv = _capture_interval(
        root,
        "ref_bat",
        dict(
            mains_online=0,
            bat_status="Discharging",
            energy_now=40_000_000,
            power_now=6_000_000,
            epp="balance_power",
            rapl_domains=bat_rapl,
        ),
        dict(
            mains_online=0,
            bat_status="Discharging",
            energy_now=39_900_000,
            power_now=6_000_000,
            epp="balance_power",
            rapl_domains=bat_rapl_after,
            cpu_busy=1030,
            cpu_idle=9970,
        ),
        service_reader=_tlp_services,
    )
    return ac_iv, bat_iv


class TestPowerEvidence(unittest.TestCase):
    def test_valid_paired_t14_portable_profile_unreadable_rapl_and_sen4_eio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            try:
                orig_reader = power_evidence._read_text_status

                def fake_read(path: Path) -> tuple[str | None, str, int | None]:
                    if path.parent.name == "thermal_zone4" and path.name == "temp":
                        return None, "read_error", errno.EIO
                    return orig_reader(path)

                rapl = {"intel-rapl:0": ("package-0", 100, 1000, False)}
                with mock.patch.object(power_evidence, "_read_text_status", side_effect=fake_read):
                    ac_iv = _capture_interval(
                        root,
                        "ac",
                        dict(mains_online=1, bat_status="Not charging", rapl_domains=rapl),
                        dict(
                            mains_online=1,
                            bat_status="Not charging",
                            rapl_domains=rapl,
                            cpu_busy=1020,
                            cpu_idle=9980,
                        ),
                        service_reader=_portable_services,
                    )
                    bat_iv = _capture_interval(
                        root,
                        "bat",
                        dict(
                            mains_online=0,
                            bat_status="Discharging",
                            energy_now=40_000_000,
                            power_now=6_000_000,
                            epp="balance_power",
                            rapl_domains=rapl,
                        ),
                        dict(
                            mains_online=0,
                            bat_status="Discharging",
                            energy_now=39_900_000,
                            power_now=6_000_000,
                            epp="balance_power",
                            rapl_domains=rapl,
                            cpu_busy=2030,
                            cpu_idle=18970,
                        ),
                        service_reader=_portable_services,
                    )
            finally:
                _restore_tree_perms(root)

        report = power_evidence.compare_captures(ac_iv, bat_iv)
        self.assertTrue(report["valid"], report["rejection_reasons"])
        self.assertEqual(report["host_power_stack"]["ac"], "portable_upower_only")
        self.assertIsNone(report["whole_system_power"]["ac_watts"])
        self.assertEqual(report["whole_system_power"]["ac_status"], "ac_bypass_not_whole_system_draw")
        self.assertEqual(report["whole_system_power"]["bat_watts"], 6.0)
        self.assertFalse(report["whole_system_power"]["comparable_ac_vs_bat"])
        self.assertEqual(report["package_power"]["status"], "unreadable_unprivileged_both")
        self.assertIsNone(report["package_power"]["ac_watts"])
        self.assertTrue(report["cpu_policy_transition"]["epp_changed"])
        self.assertIn("thermal_zone4(SEN4:read_error)", report["ac"]["thermal"]["unreadable_zones"])
        self.assertEqual(report["charge_thresholds"]["ac"]["BAT0"], {"start": 0, "end": 100})

    def test_valid_paired_tlp_profile_with_rapl_wrap(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ac_iv = _capture_interval(
                root,
                "ac",
                dict(
                    mains_online=1,
                    bat_status="Full",
                    start_thresh=75,
                    end_thresh=80,
                    rapl_domains={"intel-rapl:0": ("package-0", 900_000_000, 1_000_000_000, True)},
                ),
                dict(
                    mains_online=1,
                    bat_status="Full",
                    start_thresh=75,
                    end_thresh=80,
                    rapl_domains={"intel-rapl:0": ("package-0", 20_000_000, 1_000_000_000, True)},
                ),
                service_reader=_tlp_services,
            )
            bat_iv = _capture_interval(
                root,
                "bat",
                dict(
                    mains_online=0,
                    bat_status="Discharging",
                    energy_now=40_000_000,
                    power_now=5_400_000,
                    start_thresh=75,
                    end_thresh=80,
                    epp="balance_power",
                    rapl_domains={"intel-rapl:0": ("package-0", 10_000_000, 1_000_000_000, True)},
                ),
                dict(
                    mains_online=0,
                    bat_status="Discharging",
                    energy_now=39_910_000,
                    power_now=5_400_000,
                    start_thresh=75,
                    end_thresh=80,
                    epp="balance_power",
                    rapl_domains={"intel-rapl:0": ("package-0", 70_000_000, 1_000_000_000, True)},
                ),
                service_reader=_tlp_services,
            )

        report = power_evidence.compare_captures(ac_iv, bat_iv)
        self.assertTrue(report["valid"], report["rejection_reasons"])
        self.assertEqual(report["host_power_stack"]["ac"], "tlp_active")
        self.assertEqual(report["whole_system_power"]["bat_watts"], 5.4)
        self.assertIsNone(report["whole_system_power"]["ac_watts"])
        self.assertEqual(report["package_power"]["status"], "comparable")
        self.assertTrue(report["ac"]["package_power"]["wrapped"])
        self.assertEqual(report["package_power"]["ac_watts"], 2.0)
        self.assertEqual(report["package_power"]["bat_watts"], 1.0)
        self.assertEqual(report["package_power"]["delta_watts_bat_minus_ac"], -1.0)

    def test_ac_charging_never_reports_whole_system_watts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            iv = _capture_interval(
                Path(tmp),
                "chg",
                dict(mains_online=1, bat_status="Charging", energy_now=20_000_000, power_now=35_000_000),
                dict(mains_online=1, bat_status="Charging", energy_now=20_500_000, power_now=35_000_000),
            )
        report = power_evidence.analyze_interval(iv["before"], iv["after"])
        self.assertTrue(report["valid"])
        self.assertEqual(report["power_mode"], "ac_charging")
        self.assertFalse(report["whole_system_power"]["available"])
        self.assertIsNone(report["whole_system_power"]["watts"])
        self.assertEqual(report["whole_system_power"]["status"], "charging_not_whole_system_draw")

    def test_absent_and_invalid_battery_status_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ac_iv, bat_iv = _reference_pair(Path(tmp))

        bad_ac = deepcopy(ac_iv)
        for snap in bad_ac.values():
            if isinstance(snap, dict):
                snap["power_supply"]["batteries"]["BAT0"]["status"] = None
        rep = power_evidence.compare_captures(bad_ac, bat_iv)
        self.assertFalse(rep["valid"])
        self.assertIn("ac_capture_invalid:battery_status_missing", rep["rejection_reasons"])
        self.assertIn("ac_capture_invalid:power_mode_unknown", rep["rejection_reasons"])
        self.assertIn("ac_capture_not_on_ac", rep["rejection_reasons"])
        self.assertEqual(rep["package_power"]["status"], "rejected")
        self.assertIsNone(rep["package_power"]["delta_watts_bat_minus_ac"])

        unk_ac = deepcopy(ac_iv)
        for snap in unk_ac.values():
            if isinstance(snap, dict):
                snap["power_supply"]["batteries"]["BAT0"]["status"] = "Unknown"
        rep2 = power_evidence.compare_captures(unk_ac, bat_iv)
        self.assertFalse(rep2["valid"])
        self.assertIn("ac_capture_invalid:battery_status_invalid", rep2["rejection_reasons"])
        self.assertIn("ac_capture_invalid:power_mode_unknown", rep2["rejection_reasons"])

    def test_unreadable_and_out_of_range_backlight_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ac_iv, bat_iv = _reference_pair(Path(tmp))

        empty_bl = {"intel_backlight": {"actual_brightness": None, "brightness": None, "max_brightness": None, "bl_power": None}}
        bad_ac = deepcopy(ac_iv)
        bad_bat = deepcopy(bat_iv)
        for snap in (bad_ac["before"], bad_ac["after"], bad_bat["before"], bad_bat["after"]):
            snap["backlights"] = deepcopy(empty_bl)
        rep = power_evidence.compare_captures(bad_ac, bad_bat)
        self.assertFalse(rep["valid"])
        self.assertIn("ac_capture_invalid:backlight_unreadable", rep["rejection_reasons"])
        self.assertIn("backlight_unreadable_for_pair", rep["rejection_reasons"])
        self.assertEqual(rep["package_power"]["status"], "rejected")
        self.assertIsNone(rep["package_power"]["delta_watts_bat_minus_ac"])

        oor_ac = deepcopy(ac_iv)
        for snap in (oor_ac["before"], oor_ac["after"]):
            snap["backlights"]["intel_backlight"]["brightness"] = 500
        rep_oor = power_evidence.analyze_interval(oor_ac["before"], oor_ac["after"])
        self.assertFalse(rep_oor["valid"])
        self.assertIn("backlight_unreadable", rep_oor["validity_reasons"])

    def test_stalled_negative_out_of_range_and_changed_rapl_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ac_iv, bat_iv = _reference_pair(Path(tmp))

        stalled_bat = deepcopy(bat_iv)
        stalled_bat["after"]["powercap"]["intel-rapl:0"]["energy_uj"] = stalled_bat["before"]["powercap"]["intel-rapl:0"]["energy_uj"]
        rep_stalled = power_evidence.compare_captures(ac_iv, stalled_bat)
        self.assertFalse(rep_stalled["valid"])
        self.assertIn("bat_capture_invalid:package_counter_stalled", rep_stalled["rejection_reasons"])
        self.assertEqual(rep_stalled["package_power"]["status"], "rejected")
        self.assertIsNone(rep_stalled["package_power"]["delta_watts_bat_minus_ac"])

        neg_bat = deepcopy(bat_iv)
        neg_bat["before"]["powercap"]["intel-rapl:0"]["energy_uj"] = -5
        rep_neg = power_evidence.analyze_interval(neg_bat["before"], neg_bat["after"])
        self.assertFalse(rep_neg["valid"])
        self.assertIn("package_counter_out_of_range", rep_neg["validity_reasons"])

        oor_bat = deepcopy(bat_iv)
        oor_bat["after"]["powercap"]["intel-rapl:0"]["energy_uj"] = 2_000_000_000
        rep_oor = power_evidence.analyze_interval(oor_bat["before"], oor_bat["after"])
        self.assertFalse(rep_oor["valid"])
        self.assertIn("package_counter_out_of_range", rep_oor["validity_reasons"])

        chg_bat = deepcopy(bat_iv)
        chg_bat["after"]["powercap"]["intel-rapl:0"]["max_energy_range_uj"] = 500_000_000
        rep_chg = power_evidence.analyze_interval(chg_bat["before"], chg_bat["after"])
        self.assertFalse(rep_chg["valid"])
        self.assertIn("package_range_changed", rep_chg["validity_reasons"])

    def test_mixed_package_labels_and_availability_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            try:
                ac_iv = _capture_interval(
                    root,
                    "ac",
                    dict(mains_online=1, bat_status="Not charging", rapl_domains={"intel-rapl:0": ("package-0", 100, 1000, True)}),
                    dict(mains_online=1, bat_status="Not charging", rapl_domains={"intel-rapl:0": ("package-0", 200, 1000, True)}),
                )
                bat_iv = _capture_interval(
                    root,
                    "bat",
                    dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, rapl_domains={"intel-rapl:0": ("psys", 100, 1000, True)}),
                    dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, rapl_domains={"intel-rapl:0": ("psys", 200, 1000, True)}),
                )
                rep = power_evidence.compare_captures(ac_iv, bat_iv)
                self.assertFalse(rep["valid"])
                self.assertIn("mixed_package_labels", rep["rejection_reasons"])
                self.assertIn("mixed_package_availability", rep["rejection_reasons"])
                self.assertEqual(rep["package_power"]["status"], "rejected")

                bat2_iv = _capture_interval(
                    root,
                    "bat2",
                    dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, rapl_domains={"intel-rapl:0": ("package-0", 100, 1000, False)}),
                    dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, rapl_domains={"intel-rapl:0": ("package-0", 100, 1000, False)}),
                )
                rep2 = power_evidence.compare_captures(ac_iv, bat2_iv)
                self.assertFalse(rep2["valid"])
                self.assertIn("mixed_package_availability", rep2["rejection_reasons"])
            finally:
                _restore_tree_perms(root)

    def test_mid_capture_power_transition_and_role_mismatch_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sys_ac, proc_ac = _build_synthetic_host(root / "ac", mains_online=1, bat_status="Not charging", energy_now=40_000_000)
            sys_bat, proc_bat = _build_synthetic_host(root / "bat", mains_online=0, bat_status="Discharging", energy_now=39_900_000)
            snap_ac = power_evidence.capture_snapshot(sys_ac, proc_ac, run_commands=False)
            snap_bat = power_evidence.capture_snapshot(sys_bat, proc_bat, run_commands=False)

        transition_iv = _make_interval(snap_ac, snap_bat)
        single = power_evidence.analyze_interval(transition_iv["before"], transition_iv["after"])
        self.assertFalse(single["valid"])
        self.assertIn("power_source_transition", single["validity_reasons"])
        self.assertIn("battery_status_transition", single["validity_reasons"])

        both_ac = power_evidence.compare_captures(_make_interval(snap_ac, snap_ac), _make_interval(snap_ac, snap_ac))
        self.assertFalse(both_ac["valid"])
        self.assertIn("bat_capture_not_discharging", both_ac["rejection_reasons"])

        both_bat = power_evidence.compare_captures(_make_interval(snap_bat, snap_bat), _make_interval(snap_bat, snap_bat))
        self.assertFalse(both_bat["valid"])
        self.assertIn("ac_capture_not_on_ac", both_bat["rejection_reasons"])

    def test_display_and_brightness_drift_suppresses_cross_sample_deltas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ac_iv, bat_iv = _reference_pair(root)
            drift_bat = deepcopy(bat_iv)
            drift_bat["after"]["backlights"]["intel_backlight"]["brightness"] += 10
            rep_drift = power_evidence.compare_captures(ac_iv, drift_bat)
            self.assertFalse(rep_drift["valid"])
            self.assertIn("bat_capture_invalid:brightness_drift_within_capture", rep_drift["rejection_reasons"])
            self.assertIn("brightness_drift_across_pair", rep_drift["rejection_reasons"])
            self.assertEqual(rep_drift["package_power"]["status"], "rejected")
            self.assertIsNone(rep_drift["package_power"]["delta_watts_bat_minus_ac"])
            self.assertIsNone(rep_drift["whole_system_power"]["bat_watts"])
            self.assertEqual(rep_drift["ac"]["package_power"]["watts"], 2.0)
            self.assertEqual(rep_drift["bat"]["package_power"]["watts"], 1.0)

            niri_ac = lambda: {"eDP-1": {"logical_scale": 1.25, "is_active": True}}
            niri_bat = lambda: {"eDP-1": {"logical_scale": 1.0, "is_active": True}}
            ac_niri = _capture_interval(
                root,
                "n_ac",
                dict(mains_online=1, bat_status="Not charging"),
                dict(mains_online=1, bat_status="Not charging"),
                niri_reader=niri_ac,
            )
            bat_niri = _capture_interval(
                root,
                "n_bat",
                dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, drm_mode="1280x720"),
                dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, drm_mode="1280x720"),
                niri_reader=niri_bat,
            )
            rep_niri = power_evidence.compare_captures(ac_niri, bat_niri)
            self.assertFalse(rep_niri["valid"])
            self.assertIn("display_drift_across_pair", rep_niri["rejection_reasons"])
            self.assertIn("niri_display_drift_across_pair", rep_niri["rejection_reasons"])

    def test_counter_regression_stalled_charge_fallback_and_service_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            charge_iv = _capture_interval(
                root,
                "chg",
                dict(mains_online=0, bat_status="Discharging", charge_now=3_000_000, voltage_now=12_000_000),
                dict(mains_online=0, bat_status="Discharging", charge_now=2_990_000, voltage_now=12_000_000),
                service_reader=_portable_services,
            )
            charge_rep = power_evidence.analyze_interval(charge_iv["before"], charge_iv["after"])
            self.assertTrue(charge_rep["valid"], charge_rep["validity_reasons"])
            self.assertEqual(charge_rep["whole_system_power"]["method"], "charge_now_voltage")
            self.assertEqual(charge_rep["whole_system_power"]["watts"], 7.2)

            stalled_iv = _make_interval(charge_iv["before"], charge_iv["before"])
            stalled_rep = power_evidence.analyze_interval(stalled_iv["before"], stalled_iv["after"])
            self.assertIn("battery_energy_counter_stalled", stalled_rep["validity_reasons"])

            reg_iv = _make_interval(charge_iv["after"], charge_iv["before"])
            reg_rep = power_evidence.analyze_interval(reg_iv["before"], reg_iv["after"])
            self.assertIn("battery_counter_regressed", reg_rep["validity_reasons"])

            ac_tlp_iv = _capture_interval(
                root,
                "ac_tlp",
                dict(mains_online=1, bat_status="Not charging"),
                dict(mains_online=1, bat_status="Not charging"),
                service_reader=_tlp_services,
            )
            svc_mismatch = power_evidence.compare_captures(ac_tlp_iv, charge_iv)
            self.assertFalse(svc_mismatch["valid"])
            self.assertIn("power_service_mismatch_across_pair", svc_mismatch["rejection_reasons"])

    def test_cli_capture_analyze_and_compare_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sys_ac, proc_ac = _build_synthetic_host(root / "ac", mains_online=1, bat_status="Not charging")
            ac_json = root / "ac.json"
            bat_json = root / "bat.json"

            buf = io.StringIO()
            with mock.patch("sys.stdout", buf):
                rc_cap = power_evidence.main(
                    [
                        "--capture",
                        "--seconds",
                        "0",
                        "--sys-root",
                        str(sys_ac),
                        "--proc-root",
                        str(proc_ac),
                        "--no-commands",
                        "--output",
                        str(ac_json),
                        "--json",
                    ]
                )
            self.assertEqual(rc_cap, 0)
            self.assertEqual(json.loads(buf.getvalue())["power_mode"], "ac_full_or_not_charging")

            bat_iv = _capture_interval(
                root,
                "bat",
                dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, power_now=6_000_000),
                dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, power_now=6_000_000),
            )
            bat_json.write_text(json.dumps(bat_iv), encoding="utf-8")

            cmp_buf = io.StringIO()
            with mock.patch("sys.stdout", cmp_buf):
                rc_cmp = power_evidence.main(["--compare", str(ac_json), str(bat_json), "--json"])
            self.assertEqual(rc_cmp, 0)
            cmp_payload = json.loads(cmp_buf.getvalue())
            self.assertTrue(cmp_payload["valid"])
            self.assertEqual(cmp_payload["whole_system_power"]["bat_watts"], 6.0)

            bad_buf = io.StringIO()
            with mock.patch("sys.stdout", bad_buf):
                rc_bad = power_evidence.main(["--compare", str(ac_json), str(ac_json)])
            self.assertEqual(rc_bad, 1)
            self.assertIn("bat_capture_not_discharging", bad_buf.getvalue())

            with mock.patch("sys.stdout", io.StringIO()):
                rc_strict = power_evidence.main(["--analyze", str(ac_json), "--strict"])
            self.assertEqual(rc_strict, 0)

    def test_duplicate_rapl_transports_never_double_count_and_reject_ambiguous(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            try:
                t14_rapl = {
                    "intel-rapl:0": ("package-0", 100, 1000, False),
                    "intel-rapl-mmio:0": ("package-0", 100, 1000, False),
                    "intel-rapl:0:0": ("core", 100, 1000, False),
                    "intel-rapl:1": ("psys", 100, 1000, False),
                }
                unpriv_iv = _capture_interval(
                    root,
                    "unpriv",
                    dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, rapl_domains=t14_rapl),
                    dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, rapl_domains=t14_rapl),
                    service_reader=_portable_services,
                )
                unpriv_rep = power_evidence.analyze_interval(unpriv_iv["before"], unpriv_iv["after"])
                self.assertTrue(unpriv_rep["valid"], unpriv_rep["validity_reasons"])
                self.assertEqual(unpriv_rep["package_power"]["status"], "unreadable_unprivileged")
                self.assertIsNone(unpriv_rep["package_power"]["watts"])
                self.assertEqual(unpriv_rep["package_power"]["domains"], {"intel-rapl:0": "package-0"})
                self.assertEqual(
                    unpriv_rep["package_power"]["skipped_duplicate_transports"],
                    {"intel-rapl-mmio:0": "package-0"},
                )

                msr_mmio_b = {
                    "intel-rapl:0": ("package-0", 10_000_000, 1_000_000_000, True),
                    "intel-rapl-mmio:0": ("package-0", 10_000_000, 1_000_000_000, True),
                    "intel-rapl:1": ("psys", 10_000_000, 1_000_000_000, True),
                }
                msr_mmio_a = {
                    "intel-rapl:0": ("package-0", 100_000_000, 1_000_000_000, True),
                    "intel-rapl-mmio:0": ("package-0", 100_000_000, 1_000_000_000, True),
                    "intel-rapl:1": ("psys", 200_000_000, 1_000_000_000, True),
                }
                dedup_iv = _capture_interval(
                    root,
                    "dedup",
                    dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, rapl_domains=msr_mmio_b),
                    dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, rapl_domains=msr_mmio_a),
                    service_reader=_tlp_services,
                )
                dedup_rep = power_evidence.analyze_interval(dedup_iv["before"], dedup_iv["after"])
                self.assertTrue(dedup_rep["valid"], dedup_rep["validity_reasons"])
                self.assertEqual(dedup_rep["package_power"]["status"], "readable")
                self.assertEqual(dedup_rep["package_power"]["watts"], 1.5)
                self.assertEqual(dedup_rep["package_power"]["domains"], {"intel-rapl:0": "package-0"})
                self.assertEqual(
                    dedup_rep["package_power"]["skipped_duplicate_transports"],
                    {"intel-rapl-mmio:0": "package-0"},
                )

                ambig_b = {
                    "intel-rapl:0": ("package-0", 10_000_000, 1_000_000_000, True),
                    "intel-rapl:2": ("package-0", 10_000_000, 1_000_000_000, True),
                }
                ambig_a = {
                    "intel-rapl:0": ("package-0", 100_000_000, 1_000_000_000, True),
                    "intel-rapl:2": ("package-0", 100_000_000, 1_000_000_000, True),
                }
                ambig_iv = _capture_interval(
                    root,
                    "ambig",
                    dict(mains_online=0, bat_status="Discharging", energy_now=40_000_000, rapl_domains=ambig_b),
                    dict(mains_online=0, bat_status="Discharging", energy_now=39_900_000, rapl_domains=ambig_a),
                )
                ambig_rep = power_evidence.analyze_interval(ambig_iv["before"], ambig_iv["after"])
                self.assertFalse(ambig_rep["valid"])
                self.assertIn("ambiguous_duplicate_package_labels", ambig_rep["validity_reasons"])
                self.assertIsNone(ambig_rep["package_power"]["watts"])
            finally:
                _restore_tree_perms(root)

    def test_negative_battery_energy_nonpositive_voltage_rejected_and_zero_end_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ac_iv, bat_iv = _reference_pair(Path(tmp))

        neg_bat = deepcopy(bat_iv)
        neg_bat["after"]["power_supply"]["batteries"]["BAT0"]["energy_now_uwh"] = -1
        rep_neg = power_evidence.compare_captures(ac_iv, neg_bat)
        self.assertFalse(rep_neg["valid"])
        self.assertIn("bat_capture_invalid:battery_counter_out_of_range", rep_neg["rejection_reasons"])
        self.assertIsNone(rep_neg["whole_system_power"]["bat_watts"])
        self.assertEqual(rep_neg["package_power"]["status"], "rejected")
        self.assertIsNone(rep_neg["package_power"]["delta_watts_bat_minus_ac"])

        zero_v_bat = deepcopy(bat_iv)
        zero_v_bat["before"]["power_supply"]["batteries"]["BAT0"].update(
            energy_now_uwh=None, charge_now_uah=1_010_000, voltage_now_uv=11_500_000
        )
        zero_v_bat["after"]["power_supply"]["batteries"]["BAT0"].update(
            energy_now_uwh=None, charge_now_uah=1_000_000, voltage_now_uv=0
        )
        rep_zv = power_evidence.compare_captures(ac_iv, zero_v_bat)
        self.assertFalse(rep_zv["valid"])
        self.assertIn("bat_capture_invalid:battery_counter_out_of_range", rep_zv["rejection_reasons"])
        self.assertIsNone(rep_zv["whole_system_power"]["bat_watts"])
        self.assertEqual(rep_zv["package_power"]["status"], "rejected")
        self.assertIsNone(rep_zv["package_power"]["delta_watts_bat_minus_ac"])

        neg_c_bat = deepcopy(zero_v_bat)
        neg_c_bat["after"]["power_supply"]["batteries"]["BAT0"].update(
            charge_now_uah=-1, voltage_now_uv=11_500_000
        )
        rep_nc = power_evidence.analyze_interval(neg_c_bat["before"], neg_c_bat["after"])
        self.assertFalse(rep_nc["valid"])
        self.assertIn("battery_counter_out_of_range", rep_nc["validity_reasons"])

        zero_end_bat = deepcopy(bat_iv)
        zero_end_bat["before"]["power_supply"]["batteries"]["BAT0"]["energy_now_uwh"] = 100_000
        zero_end_bat["after"]["power_supply"]["batteries"]["BAT0"]["energy_now_uwh"] = 0
        rep_zero = power_evidence.compare_captures(ac_iv, zero_end_bat)
        self.assertTrue(rep_zero["valid"], rep_zero["rejection_reasons"])
        self.assertEqual(rep_zero["whole_system_power"]["bat_watts"], 6.0)


if __name__ == "__main__":
    unittest.main()
