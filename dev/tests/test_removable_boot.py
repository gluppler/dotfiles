import contextlib
import io
import json
import signal
import stat
import importlib.util
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("usb_boot", ROOT / "modules/system/removable-boot.py")
BOOT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOOT)

KALI = {
    "name": "/dev/sda", "type": "disk", "tran": "usb", "model": "SanDisk", "disk-seq": 27,
    "fstype": "iso9660", "label": "Kali Live",
    "children": [{"name": "/dev/sda2", "type": "part", "fstype": "vfat"}, {"fstype": "ext4", "label": "persistence"}],
}

class RemovableBootTests(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(BOOT, "EFIVARS", Path(folder)))
        self.enterContext(patch.object(BOOT, "command", side_effect=AssertionError("unexpected external command")))
        self.entry = BOOT.boot_variable("Boot001D")
        self.pending = BOOT.boot_variable("BootNext")
        self.order = BOOT.boot_variable("BootOrder")
        self.order.write_bytes(struct.pack("<IHH", 7, 4, 29))
        self.request = struct.pack("<IH", 7, 29)
        self.target = struct.pack("<IIH", 7, 1, len(BOOT.USB_HDD_PATH)) + "USB HDD\0".encode("utf-16-le") + BOOT.USB_HDD_PATH
        self.entry.write_bytes(self.target)

    def tearDown(self):
        self.assertEqual(self.order.read_bytes(), struct.pack("<IHH", 7, 4, 29))

    def test_detect_actual_hybrid_layout_and_exclude_ambiguous_devices(self):
        title, fingerprint, partition = BOOT.choose_media([KALI, {"type": "disk", "tran": "nvme"}])
        self.assertEqual(title, "Kali Live SanDisk")
        self.assertEqual(len(fingerprint), 64)
        self.assertEqual(partition, "/dev/sda2")
        self.assertNotEqual(BOOT.choose_media([KALI | {"name": "/dev/sdb"}])[1], fingerprint)
        for devices in ([], [KALI, KALI], [KALI | {"children": []}], [KALI | {"children": [{"type": "disk", "fstype": "vfat"}]}]):
            with self.subTest(devices=devices), self.assertRaises(ValueError):
                BOOT.choose_media(devices)

    def test_pause_preview_reads_only_the_public_device_name(self):
        output = io.StringIO()
        with (
            patch.object(BOOT.sys, "argv", ["kh-boot-usb", "--device-name"]),
            patch.object(BOOT, "read_media", return_value=("Kali Live SanDisk", "private-id", "/dev/sda2")),
            patch.object(BOOT, "usb_boot_entry") as firmware,
            patch.object(BOOT, "reboot_confirmed") as reboot,
            contextlib.redirect_stdout(output),
        ):
            BOOT.main()
        firmware.assert_not_called()
        reboot.assert_not_called()
        self.assertEqual(output.getvalue(), "Kali Live SanDisk\n")

    def test_pause_preview_reports_the_exact_selection_without_firmware_access(self):
        output = io.StringIO()
        fingerprint = "a" * 64
        with (
            patch.object(BOOT.sys, "argv", ["kh-boot-usb", "--device-info"]),
            patch.object(BOOT, "read_media", return_value=("Kali Live SanDisk", fingerprint, "/dev/sda2")),
            patch.object(BOOT, "usb_boot_entry") as firmware,
            patch.object(BOOT, "reboot_confirmed") as reboot,
            contextlib.redirect_stdout(output),
        ):
            BOOT.main()
        firmware.assert_not_called()
        reboot.assert_not_called()
        self.assertEqual(json.loads(output.getvalue()), {"name": "Kali Live SanDisk", "fingerprint": fingerprint})

    def test_attachment_sequence_distinguishes_a_reused_device_path(self):
        responses = [json.dumps({"blockdevices": [KALI | {"disk-seq": n}]}) for n in (27, 29)]
        with patch.object(BOOT, "command", side_effect=responses) as lsblk:
            self.assertNotEqual(BOOT.read_media()[1], BOOT.read_media()[1])
        self.assertIn("DISK-SEQ", lsblk.call_args.args[-1].split(","))
        for invalid in (None, 0, -1, "unknown", False):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "USB attachment"):
                BOOT.choose_media([KALI | {"disk-seq": invalid}])

    def test_pause_selection_rejects_a_replacement_before_the_confirmation_prompt(self):
        with (
            patch.object(BOOT.sys, "argv", ["kh-boot-usb", "--select", "a" * 64]),
            patch.object(BOOT, "read_media", return_value=("Kali Live SanDisk", "b" * 64, "/dev/sda2")),
            patch("builtins.input") as confirm,
            patch.object(BOOT, "usb_boot_entry") as firmware,
            patch.object(BOOT.os, "execv") as authenticate,
        ):
            with self.assertRaisesRegex(ValueError, "USB device changed"):
                BOOT.main()
        confirm.assert_not_called()
        firmware.assert_not_called()
        authenticate.assert_not_called()

    def test_matching_pause_selection_and_direct_shortcut_require_an_explicit_yes(self):
        fingerprint = "a" * 64
        program = "/nix/store/kali-picker/bin/kh-boot-usb"
        for args in ([], ["--select", fingerprint]):
            for answer in ("", "n", "y", EOFError, KeyboardInterrupt):
                options = {"side_effect": answer} if isinstance(answer, type) else {"return_value": answer}
                with (
                    self.subTest(args=args, answer=answer),
                    patch.object(BOOT.sys, "argv", ["kh-boot-usb", *args]),
                    patch.object(BOOT, "read_media", return_value=("Kali Live SanDisk", fingerprint, "/dev/sda2")),
                    patch.object(BOOT, "read_boot_next", return_value=None),
                    patch.dict(BOOT.os.environ, KH_BOOT_USB_COMMAND=program),
                    patch.object(Path, "resolve", return_value=Path(program)),
                    patch("builtins.input", **options),
                    patch.object(BOOT.os, "execv") as authenticate,
                    contextlib.redirect_stdout(io.StringIO()) as output,
                ):
                    BOOT.main()
                self.assertIn("Kali Live SanDisk", output.getvalue())
                if answer == "y":
                    authenticate.assert_called_once_with(
                        "/run/wrappers/bin/sudo",
                        ["sudo", "--", program, "--reboot", fingerprint, BOOT.entry_fingerprint(("001D", self.target))]
                    )
                else:
                    authenticate.assert_not_called()

    def test_only_select_active_known_usb_hdd_device_path(self):
        self.assertEqual(BOOT.usb_boot_entry(), ("001D", self.target))
        BOOT.boot_variable("Boot0020").write_bytes(self.target)
        with self.assertRaisesRegex(ValueError, "unique"):
            BOOT.usb_boot_entry()

    def test_ignore_inactive_app_reserved_truncated_or_noncanonical_entries(self):
        for flags in (0, 0x101, 0x201, 0x1F01):
            with self.subTest(flags=flags), self.assertRaisesRegex(ValueError, "unique"):
                self.entry.write_bytes(struct.pack("<II", 7, flags) + self.target[8:])
                BOOT.usb_boot_entry()
        self.entry.write_bytes(self.target[:8] + struct.pack("<H", len(BOOT.USB_HDD_PATH) + 4) + self.target[10:])
        with self.assertRaisesRegex(ValueError, "unique"):
            BOOT.usb_boot_entry()
        self.entry.unlink()
        BOOT.boot_variable("Boot001d").write_bytes(self.target)
        with self.assertRaisesRegex(ValueError, "unique"):
            BOOT.usb_boot_entry()

    def test_loader_is_required_on_the_selected_fat_partition(self):
        with patch.object(Path, "stat", return_value=type("Stat", (), {"st_mode": stat.S_IFBLK})()):
            with patch.object(BOOT, "read_efi_header", return_value=b"") as read:
                with self.assertRaisesRegex(ValueError, "EFI startup file"):
                    BOOT.verify_efi_loader("/dev/sda2")
                read.assert_called_once_with(Path("/dev/sda2"))

    def test_distinguishes_efi_application_header_from_other_content(self):
        image = bytearray(256)
        image[:2] = b"MZ"
        image[64:70] = b"PE\0\0\x64\x86"
        struct.pack_into("<I", image, 60, 64)
        struct.pack_into("<H", image, 70, 1)
        struct.pack_into("<H", image, 84, 112)
        struct.pack_into("<H", image, 88, 0x20b)
        struct.pack_into("<H", image, 156, 10)
        self.assertTrue(BOOT.has_x86_efi_header(image))
        for length in (100, 158, 239):
            with self.subTest(length=length):
                self.assertFalse(BOOT.has_x86_efi_header(image[:length]))
        image[70] = 0
        self.assertFalse(BOOT.has_x86_efi_header(image))
        image[70] = 1
        image[156] = 3
        self.assertFalse(BOOT.has_x86_efi_header(image))

    def test_immediate_reboot_and_only_owned_rollback(self):
        selected = BOOT.choose_media([KALI])
        for fail in (True, False):
            with self.subTest(fail=fail):
                def submit(*args, env):
                    self.assertEqual(args, ("systemctl", "reboot"))
                    self.assertEqual(env["SYSTEMCTL_SKIP_AUTO_KEXEC"], "1")
                    self.assertEqual(env["SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT"], "1")
                    self.assertEqual(self.pending.read_bytes(), self.request)
                    if fail:
                        raise ValueError("simulated reboot rejection")
                with (
                    patch.object(BOOT, "command", side_effect=submit) as run,
                    patch.object(BOOT, "read_media", return_value=selected),
                ):
                    expected = self.assertRaisesRegex(ValueError, "rejection") if fail else contextlib.nullcontext()
                    with expected:
                        BOOT.set_one_time_boot_and_reboot(BOOT.usb_boot_entry(), selected[1])
                    self.assertEqual(run.call_count, 1)
                self.assertEqual(self.pending.exists(), not fail)

    def test_picker_rechecks_the_attachment_and_boot_record_after_selection(self):
        for interrupted in ("unplug", "replacement", "changed target", "disabled"):
            with self.subTest(interrupted=interrupted):
                self.entry.write_bytes(self.target)
                def scan():
                    self.assertEqual(self.pending.read_bytes(), self.request)
                    if interrupted == "unplug":
                        raise ValueError("unplugged")
                    if interrupted == "replacement":
                        return BOOT.choose_media([KALI | {"disk-seq": 28}])
                    self.entry.write_bytes(self.target + b"changed" if interrupted == "changed target" else b"")
                    return BOOT.choose_media([KALI])
                with patch.object(BOOT, "read_media", side_effect=scan), self.assertRaises(ValueError):
                    BOOT.set_one_time_boot_and_reboot(BOOT.usb_boot_entry(), BOOT.choose_media([KALI])[1])
                self.assertFalse(self.pending.exists())
                BOOT.command.assert_not_called()

    def test_competing_selection_cannot_be_overwritten_or_rolled_back(self):
        for payload in (self.request, struct.pack("<IH", 7, 4), struct.pack("<IH", 6, 29), b""):
            with self.subTest(payload=payload):
                self.pending.write_bytes(payload)
                with patch.object(BOOT, "read_boot_next", return_value=None), self.assertRaises(ValueError):
                    BOOT.set_one_time_boot_and_reboot(BOOT.usb_boot_entry(), "selected")
                self.assertEqual(self.pending.read_bytes(), payload)
        BOOT.command.assert_not_called()

    def test_rollback_leaves_foreign_values_attributes_and_inodes(self):
        for change in ("same number", "new number", "attributes"):
            with self.subTest(change=change):
                replacement = self.request
                if change == "new number":
                    replacement = struct.pack("<IH", 7, 3)
                if change == "attributes":
                    replacement = struct.pack("<IH", 6, 29)
                def replace():
                    if change == "same number":
                        self.pending.unlink()
                    self.pending.write_bytes(replacement)
                    return BOOT.choose_media([KALI])
                with patch.object(BOOT, "read_media", side_effect=replace), self.assertRaises(ValueError):
                    BOOT.set_one_time_boot_and_reboot(BOOT.usb_boot_entry(), BOOT.choose_media([KALI])[1])
                self.assertEqual(self.pending.read_bytes(), replacement)
                self.pending.unlink()
        BOOT.command.assert_not_called()

    def test_changed_attachment_during_authentication_never_selects_firmware(self):
        with (
            patch.object(BOOT.os, "geteuid", return_value=0),
            patch.object(BOOT.os, "open", return_value=5),
            patch.object(BOOT.os, "close"),
            patch.object(BOOT.fcntl, "flock"),
            patch.object(BOOT, "read_media", return_value=BOOT.choose_media([KALI])),
            patch.object(BOOT, "verify_efi_loader") as check,
            patch.object(BOOT, "set_one_time_boot_and_reboot") as reboot,
            self.assertRaisesRegex(ValueError, "USB device changed"),
        ):
            BOOT.reboot_confirmed("other", BOOT.entry_fingerprint(BOOT.usb_boot_entry()))
        check.assert_not_called()
        reboot.assert_not_called()

    def test_firmware_change_during_authentication_never_creates_boot_next(self):
        for change in ("renumber", "optional data"):
            with self.subTest(change=change):
                BOOT.boot_variable("Boot002A").unlink(missing_ok=True)
                self.entry.write_bytes(self.target)

                def authenticate(program, arguments):
                    self.assertEqual(program, "/run/wrappers/bin/sudo")
                    if change == "renumber":
                        self.entry.rename(BOOT.boot_variable("Boot002A"))
                    else:
                        self.entry.write_bytes(self.target + b"changed")
                    with patch.object(BOOT.sys, "argv", arguments[2:]):
                        BOOT.main()

                with (
                    patch.object(BOOT.sys, "argv", ["kh-boot-usb"]),
                    patch.dict(BOOT.os.environ, KH_BOOT_USB_COMMAND=__file__),
                    patch.object(BOOT.os, "execv", side_effect=authenticate),
                    patch.object(BOOT.os, "geteuid", return_value=0),
                    patch.object(BOOT.os, "open", return_value=5),
                    patch.object(BOOT.os, "close"),
                    patch.object(BOOT.fcntl, "flock"),
                    patch.object(BOOT.signal, "signal"),
                    patch.object(BOOT, "read_media", return_value=BOOT.choose_media([KALI])),
                    patch.object(BOOT, "verify_efi_loader"),
                    patch.object(BOOT, "set_one_time_boot_and_reboot") as submit,
                    patch("builtins.input", return_value="y"),
                    contextlib.redirect_stdout(io.StringIO()),
                    self.assertRaisesRegex(ValueError, "firmware USB entry changed"),
                ):
                    BOOT.main()
                submit.assert_not_called()
                self.assertFalse(self.pending.exists())

    def test_reboot_submission_ignores_terminal_signals(self):
        expected = ("Kali Live SanDisk", "fingerprint", "/dev/sda2")
        with (
            patch.object(BOOT.os, "geteuid", return_value=0),
            patch.object(BOOT.os, "open", return_value=5),
            patch.object(BOOT.os, "close"),
            patch.object(BOOT.fcntl, "flock"),
            patch.object(BOOT, "read_media", return_value=expected),
            patch.object(BOOT, "verify_efi_loader"),
            patch.object(BOOT.signal, "signal") as handler,
            patch.object(BOOT, "set_one_time_boot_and_reboot") as reboot,
        ):
            BOOT.reboot_confirmed("fingerprint", BOOT.entry_fingerprint(BOOT.usb_boot_entry()))
            handler.assert_has_calls([call(s, signal.SIG_IGN) for s in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM)])
            reboot.assert_called_once_with(("001D", self.target), "fingerprint")

    def test_existing_next_boot_is_preserved(self):
        for payload in (self.request, struct.pack("<IH", 7, 1), b"invalid"):
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                self.pending.write_bytes(payload)
                BOOT.set_one_time_boot_and_reboot(BOOT.usb_boot_entry(), "fingerprint")
            self.assertEqual(self.pending.read_bytes(), payload)
        BOOT.command.assert_not_called()
