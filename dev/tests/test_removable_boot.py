import contextlib
import io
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
    "name": "/dev/sda", "type": "disk", "tran": "usb", "model": "SanDisk",
    "fstype": "iso9660", "label": "Kali Live",
    "children": [{"name": "/dev/sda2", "type": "part", "fstype": "vfat"}, {"fstype": "ext4", "label": "persistence"}],
}

class RemovableBootTests(unittest.TestCase):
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

    def test_only_select_active_known_usb_hdd_device_path(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(BOOT, "EFIVARS", Path(tmp)):
            title = "USB HDD".encode("utf-16-le") + b"\0\0"
            boot_id = BOOT.boot_variable("Boot001D")
            boot_id.write_bytes(struct.pack("<IIH", 7, 1, len(BOOT.USB_HDD_PATH)) + title + BOOT.USB_HDD_PATH)
            self.assertEqual(BOOT.usb_boot_entry(), "001D")
            BOOT.boot_variable("Boot0020").write_bytes(boot_id.read_bytes())
            with self.assertRaises(ValueError):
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
        for fail in (False, True):
            with self.subTest(fail=fail):
                initial = None
                calls = []
                def command(*args, env=None):
                    nonlocal initial
                    calls.append(args)
                    if args[:2] == ("efibootmgr", "--bootnext"):
                        initial = args[2]
                    elif args == ("systemctl", "reboot"):
                        self.assertEqual(env["SYSTEMCTL_SKIP_AUTO_KEXEC"], "1")
                        self.assertEqual(env["SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT"], "1")
                        if fail:
                            raise ValueError("simulated reboot rejection")
                    elif args == ("efibootmgr", "--delete-bootnext"):
                        initial = None
                with patch.object(BOOT, "read_boot_next", side_effect=lambda: initial), patch.object(BOOT, "command", side_effect=command), patch.object(BOOT.signal, "signal"):
                    expected = self.assertRaises(ValueError) if fail else contextlib.nullcontext()
                    with expected:
                        BOOT.set_one_time_boot_and_reboot("001D")
                    self.assertEqual(calls[:2], [("efibootmgr", "--bootnext", "001D"), ("systemctl", "reboot")])
                    self.assertEqual(initial, None if fail else "001D")

    def test_reboot_submission_ignores_terminal_signals(self):
        expected = ("Kali Live SanDisk", "fingerprint", "/dev/sda2")
        with (
            patch.object(BOOT.os, "geteuid", return_value=0),
            patch.object(BOOT.os, "open", return_value=5),
            patch.object(BOOT.os, "close"),
            patch.object(BOOT.fcntl, "flock"),
            patch.object(BOOT, "read_media", return_value=expected),
            patch.object(BOOT, "verify_efi_loader"),
            patch.object(BOOT, "usb_boot_entry", return_value="001D"),
            patch.object(BOOT.signal, "signal") as handler,
            patch.object(BOOT, "set_one_time_boot_and_reboot") as reboot,
        ):
            BOOT.reboot_confirmed("fingerprint")
            handler.assert_has_calls([call(s, signal.SIG_IGN) for s in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM)])
            reboot.assert_called_once_with("001D")

    def test_existing_next_boot_is_preserved(self):
        with patch.object(BOOT, "read_boot_next", return_value="0001"), patch.object(BOOT, "command") as call:
            with self.assertRaises(ValueError):
                BOOT.set_one_time_boot_and_reboot("001D")
            call.assert_not_called()
