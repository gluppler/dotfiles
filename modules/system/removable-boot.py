import fcntl
import hashlib
import json
import os
import re
import selectors
import signal
import stat
import struct
import subprocess
import sys
import time
from pathlib import Path

SYS_BLOCK = Path("/sys/class/block")
EFIVARS = Path("/sys/firmware/efi/efivars")
GLOBAL_GUID = "8be4df61-93ca-11d2-aa0d-00e098032b8c"
USB_HDD_PATH = bytes.fromhex(
    "030a2400d23878bc820f604d8316c068ee79d25b33e821aaaf33bc4789bd419f88c508037fff0400"
)
LSBLK_FIELDS = "NAME,TYPE,TRAN,MODEL,SIZE,SERIAL,PTUUID,FSTYPE,LABEL,PARTUUID"

def command(*args, env=None):
    return subprocess.check_output(args, text=True, timeout=15, env=env)

def choose_media(devices):
    drives = [d for d in devices if d.get("type") == "disk" and d.get("tran") == "usb"]
    if len(drives) != 1:
        raise ValueError("Connect exactly one USB storage device to use the firmware USB boot entry.")
    disk = drives[0]
    volumes = [disk, *disk.get("children", [])]
    image = next((v for v in volumes if v.get("fstype") in {"iso9660", "udf"}), None)
    fat = [v for v in disk.get("children", []) if v.get("type") == "part" and v.get("fstype") == "vfat"]
    if image is None or len(fat) != 1:
        raise ValueError("USB detected, but a unique FAT boot partition could not be identified. Use F12.")
    title = " ".join(filter(None, [image.get("label"), disk.get("model")])) or "USB live image"
    safe_title = "".join(c for c in title if c.isprintable())
    identity = json.dumps(disk, sort_keys=True).encode()
    return safe_title, hashlib.sha256(identity).hexdigest(), fat[0]["name"]

def read_media():
    devices = json.loads(command("lsblk", "--json", "--bytes", "--paths", "--output", LSBLK_FIELDS))["blockdevices"]
    for drive in devices:
        if drive.get("type") == "disk" and drive.get("tran") == "usb":
            drive["diskseq"] = (SYS_BLOCK / Path(drive["name"]).name / "diskseq").read_text().strip()
    return choose_media(devices)

def read_efi_header(partition):
    deadline = time.monotonic() + 4
    header = bytearray()
    args = ["mtype", "-i", str(partition), "::/EFI/BOOT/BOOTX64.EFI"]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               env=dict(os.environ, MTOOLSRC="/dev/null"))
    try:
        with selectors.DefaultSelector() as selector:
            selector.register(process.stdout, selectors.EVENT_READ)
            while len(header) < 4096:
                if not selector.select(max(0.0, deadline - time.monotonic())):
                    raise ValueError("Timed out reading the USB's EFI startup file.")
                chunk = os.read(process.stdout.fileno(), 4096 - len(header))
                if not chunk:
                    if process.wait(timeout=1) != 0:
                        raise ValueError("The USB's EFI startup file could not be read.")
                    break
                header.extend(chunk)
        return header
    finally:
        process.stdout.close()
        if process.poll() is None:
            process.kill()
            try:
                process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                pass

def has_x86_efi_header(header):
    if len(header) < 64 or header[:2] != b"MZ":
        return False
    offset = struct.unpack_from("<I", header, 60)[0]
    if offset < 64 or len(header) < offset + 94:
        return False
    if header[offset:offset+6] != b"PE\0\0\x64\x86":
        return False
    sections = struct.unpack_from("<H", header, offset + 6)[0]
    optional_size = struct.unpack_from("<H", header, offset + 20)[0]
    section_end = offset + 24 + optional_size + sections * 40
    if not 1 <= sections <= 96 or optional_size < 70 or section_end > len(header):
        return False
    magic = struct.unpack_from("<H", header, offset + 24)[0]
    subsystem = struct.unpack_from("<H", header, offset + 92)[0]
    return magic == 0x20b and subsystem == 10

def verify_efi_loader(partition):
    name = Path(partition)
    if name.parent != Path("/dev") or not stat.S_ISBLK(name.stat().st_mode):
        raise ValueError("The selected EFI partition is no longer a block device.")
    if not has_x86_efi_header(read_efi_header(name)):
        raise ValueError("The expected x86-64 EFI startup file was not found. Use F12.")

def boot_variable(name):
    return EFIVARS / f"{name}-{GLOBAL_GUID}"

def usb_boot_entry():
    entries = []
    for file in EFIVARS.glob(f"Boot????-{GLOBAL_GUID}"):
        entry = file.name.split("-", 1)[0][4:]
        if re.fullmatch(r"[0-9a-fA-F]{4}", entry) is None:
            continue
        data = file.read_bytes()
        if len(data) < 12:
            continue
        attrs, path_size = struct.unpack_from("<IH", data, 4)
        end = next((i for i in range(10, len(data) - 1, 2) if data[i:i+2] == b"\0\0"), None)
        if end is None:
            continue
        title = data[10:end].decode("utf-16-le", errors="replace")
        path = data[end+2:end+2+path_size]
        if attrs & 1 and title == "USB HDD" and path == USB_HDD_PATH:
            entries.append(entry.upper())
    if len(entries) != 1:
        raise ValueError("A unique ThinkPad USB HDD firmware entry was not found. Use F12.")
    return entries[0]

def read_boot_next():
    try:
        data = boot_variable("BootNext").read_bytes()
    except FileNotFoundError:
        return None
    if len(data) != 6:
        raise ValueError("Unexpected BootNext state. Use F12.")
    return f"{struct.unpack_from('<H', data, 4)[0]:04X}"

def set_one_time_boot_and_reboot(entry):
    if read_boot_next() is not None:
        raise ValueError("Another one-time boot is already scheduled.")
    try:
        command("efibootmgr", "--bootnext", entry)
        if read_boot_next() != entry:
            raise ValueError("Firmware did not confirm the requested boot entry.")
        command("systemctl", "reboot", env=dict(
            os.environ,
            SYSTEMCTL_SKIP_AUTO_KEXEC="1",
            SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT="1",
        ))
    except BaseException:
        try:
            if read_boot_next() == entry:
                command("efibootmgr", "--delete-bootnext")
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            print(f"Could not clear the requested one-time boot: {exc}", file=sys.stderr)
        raise

def reboot_confirmed(fingerprint):
    if os.geteuid() != 0:
        raise ValueError("The one-time boot action requires administrator authentication.")
    lock = os.open("/run/kh-boot-usb.lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        _, current, partition = read_media()
        if current != fingerprint:
            raise ValueError("The USB device changed. Open the picker again.")
        verify_efi_loader(partition)
        if read_media()[1] != fingerprint:
            raise ValueError("The USB device changed during verification. Open the picker again.")
        entry = usb_boot_entry()
        for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
            signal.signal(signum, signal.SIG_IGN)
        set_one_time_boot_and_reboot(entry)
    finally:
        os.close(lock)

def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--reboot" and re.fullmatch(r"[0-9a-f]{64}", args[1]):
        reboot_confirmed(args[1])
        return
    if args == ["--device-name"]:
        print(read_media()[0])
        return
    if args:
        raise ValueError("Run kh-boot-usb to open the USB boot picker.")
    title, fingerprint, _ = read_media()
    usb_boot_entry()
    if read_boot_next() is not None:
        raise ValueError("Another one-time boot is already scheduled.")
    print(f"USB live system: {title}")
    if input("Restart now and boot this USB once? [y/N] ").strip().lower() != "y":
        return
    program = str(Path(os.environ["KH_BOOT_USB_COMMAND"]).resolve(strict=True))
    os.execv("/run/wrappers/bin/sudo", ["sudo", "--", program, "--reboot", fingerprint])

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
