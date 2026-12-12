import json
import runpy
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def make_fixture(root):
    disk = root / "sys/devices/usb1/1:0:0:0/block/sda"
    part = disk / "sda1"
    for path in (disk, part):
        for name in ("holders", "slaves"):
            (path / name).mkdir(parents=True)
    (disk / "device").symlink_to("../../../1:0:0:0")

    links = {
        "sys/block/sda": "../devices/usb1/1:0:0:0/block/sda",
        "sys/dev/block/8:0": "../../devices/usb1/1:0:0:0/block/sda",
        "sys/dev/block/8:1": "../../devices/usb1/1:0:0:0/block/sda/sda1",
        "sys/bus/scsi/devices/1:0:0:0": "../../../devices/usb1/1:0:0:0",
    }
    for name, target in links.items():
        link = root / name
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(target)
        assert link.resolve(strict=True).is_relative_to(root)
    assert (disk / "device").resolve(strict=True).is_relative_to(root)

    for path, value in {
        disk / "dev": "8:0",
        disk / "size": "65536",
        part / "dev": "8:1",
        part / "size": "4096",
        part / "partition": "1",
    }.items():
        path.write_text(value + "\n", encoding="ascii")

    devices = root / "dev"
    devices.mkdir()
    (devices / "sda").write_text(
        "ID_MODEL=Fixture USB\n"
        "ID_SERIAL_SHORT=synth-42\n"
        "ID_PART_TABLE_UUID=11111111-2222-3333-4444-555555555555\n"
        "ID_FS_TYPE=iso9660\n"
        "ID_FS_LABEL_ENC=Synthetic\\x20Live\n",
        encoding="ascii",
    )
    (devices / "sda1").write_text(
        "ID_FS_TYPE=vfat\n"
        "ID_FS_LABEL_ENC=EFI\n"
        "ID_PART_ENTRY_UUID=aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee\n",
        encoding="ascii",
    )
    return disk / "diskseq"


def main(lsblk, helper_path, mode="--discovery"):
    helper = runpy.run_path(helper_path)
    fields = helper["LSBLK_FIELDS"]
    columns = json.loads(subprocess.check_output([lsblk, "--json", "--list-columns"], timeout=15))
    supported = {column["holder"]: column["type"] for column in columns["lsblk-columns"]}
    requested = set(fields.split(","))
    required = {"NAME", "TYPE", "TRAN", "MODEL", "SIZE", "SERIAL", "PTUUID", "DISK-SEQ", "FSTYPE", "LABEL", "PARTUUID"}
    assert required <= requested, f"lsblk discovery omits {sorted(required - requested)}"
    assert requested <= supported.keys(), f"stock lsblk lacks {sorted(requested - supported.keys())}"
    assert supported["DISK-SEQ"] == "<integer>", supported["DISK-SEQ"]
    print("stock lsblk supports all USB discovery columns")
    if mode == "--columns-only":
        return
    if mode != "--discovery":
        raise ValueError(mode)
    with TemporaryDirectory(prefix="kh-lsblk-") as directory:
        root = Path(directory).resolve()
        diskseq = make_fixture(root)
        command = [
            lsblk, "--json", "--bytes", "--paths", "--output", fields,
            "--sysroot", str(root), "--properties-by", "file",
        ]

        def read(sequence):
            diskseq.write_text(f"{sequence}\n", encoding="ascii")
            return json.loads(subprocess.check_output(command, timeout=15))["blockdevices"]

        devices = read(41)
        disk, = devices
        part, = disk["children"]
        disk_properties = {key: value for key, value in disk.items() if key != "children"}
        assert disk_properties == {
            "name": "/dev/sda", "type": "disk", "tran": "usb", "model": "Fixture USB",
            "size": 33554432, "serial": "synth-42",
            "ptuuid": "11111111-2222-3333-4444-555555555555", "disk-seq": 41,
            "fstype": "iso9660", "label": "Synthetic Live", "partuuid": None,
        }, disk_properties
        assert {key: part[key] for key in ("name", "type", "size", "fstype", "label", "partuuid")} == {
            "name": "/dev/sda1", "type": "part", "size": 2097152,
            "fstype": "vfat", "label": "EFI", "partuuid": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
        }, part
        choose_media = helper["choose_media"]
        title, fingerprint, partition = choose_media(devices)
        assert (title, partition) == ("Synthetic Live Fixture USB", "/dev/sda1")
        next_title, next_fingerprint, next_partition = choose_media(read(42))
        assert (next_title, next_partition) == (title, partition)
        assert next_fingerprint != fingerprint
    print("stock lsblk discovers the synthetic USB and distinguishes its second attachment")


if __name__ == "__main__":
    main(*sys.argv[1:])
