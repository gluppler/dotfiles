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

EFIVARS = Path("/sys/firmware/efi/efivars")
GLOBAL_GUID = "8be4df61-93ca-11d2-aa0d-00e098032b8c"
LOAD_OPTION_ACTIVE = 0x01
LOAD_OPTION_CATEGORY = 0x1F00
BOOT_NEXT_ATTRIBUTES = 0x07
USB_HDD_PATH = bytes.fromhex(
    "030a2400d23878bc820f604d8316c068ee79d25b33e821aaaf33bc4789bd419f88c508037fff0400"
)
LSBLK_FIELDS = "NAME,TYPE,TRAN,MODEL,SIZE,SERIAL,PTUUID,DISK-SEQ,FSTYPE,LABEL,PARTUUID"

def command(*args, env=None):
    return subprocess.check_output(args, text=True, timeout=15, env=env)

def choose_media(devices):
    drives = [d for d in devices if d.get("type") == "disk" and d.get("tran") == "usb"]
    if len(drives) != 1:
        raise ValueError("Connect exactly one USB storage device to use the firmware USB boot entry.")
    disk = drives[0]
    sequence = disk.get("disk-seq")
    if type(sequence) is not int or sequence <= 0:
        raise ValueError("The USB attachment could not be identified. Open the picker again.")
    volumes = [disk, *disk.get("children", [])]
    image = next((v for v in volumes if v.get("fstype") in {"iso9660", "udf"}), None)
    fat = [v for v in disk.get("children", []) if v.get("type") == "part" and v.get("fstype") == "vfat"]
    if image is None or len(fat) != 1:
        raise ValueError("USB detected, but a unique FAT boot partition could not be identified. Use your firmware boot menu.")
    title = " ".join(filter(None, [image.get("label"), disk.get("model")]))
    safe_title = "".join(c for c in title if c.isprintable()).strip() or "USB live image"
    identity = json.dumps(disk, sort_keys=True).encode()
    return safe_title, hashlib.sha256(identity).hexdigest(), fat[0]["name"]

def read_media():
    devices = json.loads(command("lsblk", "--json", "--bytes", "--paths", "--output", LSBLK_FIELDS))["blockdevices"]
    return choose_media(devices)

def read_selected_media(fingerprint):
    media = read_media()
    if media[1] != fingerprint:
        raise ValueError("The USB device changed. Open the picker again.")
    return media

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
        raise ValueError("The expected x86-64 EFI startup file was not found. Use your firmware boot menu.")

def boot_variable(name):
    return EFIVARS / f"{name}-{GLOBAL_GUID}"

def usb_boot_entry():
    entries = []
    for file in EFIVARS.glob(f"Boot????-{GLOBAL_GUID}"):
        entry = file.name.split("-", 1)[0][4:]
        if re.fullmatch(r"[0-9A-F]{4}", entry) is None:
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
        if not (attrs & LOAD_OPTION_ACTIVE) or attrs & LOAD_OPTION_CATEGORY:
            continue
        if title == "USB HDD" and path_size == len(USB_HDD_PATH) and path == USB_HDD_PATH:
            entries.append((entry, data))
    if len(entries) != 1:
        raise ValueError("A unique removable USB firmware entry was not found. Use your firmware boot menu.")
    return entries[0]

def read_boot_next():
    try:
        data = boot_variable("BootNext").read_bytes()
    except FileNotFoundError:
        return None
    if len(data) != 6:
        raise ValueError("Unexpected BootNext state. Use your firmware boot menu.")
    return f"{struct.unpack_from('<H', data, 4)[0]:04X}"

def entry_fingerprint(entry):
    number, data = entry
    return hashlib.sha256(number.encode("ascii") + data).hexdigest()

def owns_selection(path, selection, record):
    try:
        with path.open("rb") as current:
            same = os.path.samestat(os.fstat(selection.fileno()), os.fstat(current.fileno()))
            return same and current.read() == record
    except FileNotFoundError:
        return False

def set_one_time_boot_and_reboot(entry, fingerprint):
    number, _ = entry
    record = struct.pack("<IH", BOOT_NEXT_ATTRIBUTES, int(number, 16))
    path = boot_variable("BootNext")
    try:
        selection = path.open("xb", buffering=0)
    except FileExistsError as exc:
        raise ValueError("Another one-time boot is already scheduled.") from exc
    with selection:
        try:
            if selection.write(record) != len(record):
                raise ValueError("Firmware did not accept the complete one-time boot request.")
            read_selected_media(fingerprint)
            if usb_boot_entry() != entry:
                raise ValueError("The firmware USB entry changed. Open the picker again.")
            if not owns_selection(path, selection, record):
                raise ValueError("Firmware did not confirm the requested boot entry.")
            command("systemctl", "reboot", env=dict(
                os.environ,
                SYSTEMCTL_SKIP_AUTO_KEXEC="1",
                SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT="1",
            ))
        except BaseException:
            try:
                if owns_selection(path, selection, record):
                    path.unlink()
            except OSError as exc:
                print(f"Could not clear the requested one-time boot: {exc}", file=sys.stderr)
            raise

def reboot_confirmed(fingerprint, confirmed_entry):
    if os.geteuid() != 0:
        raise ValueError("The one-time boot action requires administrator authentication.")
    lock = os.open("/run/kh-boot-usb.lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        _, _, partition = read_selected_media(fingerprint)
        verify_efi_loader(partition)
        entry = usb_boot_entry()
        if entry_fingerprint(entry) != confirmed_entry:
            raise ValueError("The firmware USB entry changed. Open the picker again.")
        read_selected_media(fingerprint)
        for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
            signal.signal(signum, signal.SIG_IGN)
        set_one_time_boot_and_reboot(entry, fingerprint)
    finally:
        os.close(lock)

def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--reboot" and all(re.fullmatch(r"[0-9a-f]{64}", value) for value in args[1:]):
        reboot_confirmed(args[1], args[2])
        return
    if args == ["--device-name"]:
        print(read_media()[0])
        return
    if args == ["--device-info"]:
        name, fingerprint, _ = read_media()
        print(json.dumps({"name": name, "fingerprint": fingerprint}))
        return
    if args and not (len(args) == 2 and args[0] == "--select" and re.fullmatch(r"[0-9a-f]{64}", args[1])):
        raise ValueError("Run kh-boot-usb to open the USB boot picker.")
    title, fingerprint, _ = read_selected_media(args[1]) if args else read_media()
    confirmed_entry = entry_fingerprint(usb_boot_entry())
    if read_boot_next() is not None:
        raise ValueError("Another one-time boot is already scheduled.")
    print(f"USB live system: {title}")
    try:
        answer = input("Restart now and boot this USB once? [y/N] ")
    except (EOFError, KeyboardInterrupt):
        return
    if answer.strip().lower() != "y":
        return
    program = str(Path(os.environ["KH_BOOT_USB_COMMAND"]).resolve(strict=True))
    os.execv("/run/wrappers/bin/sudo", ["sudo", "--", program, "--reboot", fingerprint, confirmed_entry])

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
