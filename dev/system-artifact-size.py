import re
import sys
from pathlib import Path

LIMIT = 65536
PLYMOUTH_ART = {
    *(f"{kind}-{index}.png" for kind in ("detail", "plate") for index in range(4)),
    "badge.png", "wordmark.png", "credits.png", "heart.png", "lettering.png",
    *(f"{kind}-{index}.png" for kind in ("pencil", "lower", "upper") for index in range(2)),
    "imprint.png", "credit.png",
    "emblem.png", "wayfinder.png", "fill.png", "rail.png",
}
SDDM_ART = {"title-heart.png", "title-plate.jpg"}

STORE_HASH = r"[0-9abcdfghijklmnpqrsvwxyz]{32}"
STORE = rf"/nix/store/{STORE_HASH}-"
PACKAGE_SUFFIX = r"[A-Za-z0-9+._=-]+"
RUNTIME_SHELL = rf"#!{STORE}bash-{PACKAGE_SUFFIX}/bin/bash\n"
LITERAL_ARTIFACT = rf"/(?:[A-Za-z0-9+._=-]+/)*{STORE_HASH}-"
USB_RUNTIME_PATH = ":".join(
    rf"{STORE}{package}-{PACKAGE_SUFFIX}/bin" for package in ("util-linux", "systemd", "mtools")
)

LIMINE_LAUNCHER = re.compile(
    rf'{RUNTIME_SHELL}set -euo pipefail\n'
    rf'{STORE}limine-install-{PACKAGE_SUFFIX}/bin/limine-install ({LITERAL_ARTIFACT}limine-install\.json) "\$@"\n\n'
)
USB_LAUNCHER = re.compile(
    rf'{RUNTIME_SHELL}set -o errexit\nset -o nounset\nset -o pipefail\n\n'
    rf'export PATH="{USB_RUNTIME_PATH}:\$PATH"\n\n'
    r'export KH_BOOT_USB_COMMAND="\$0"\n'
    rf'exec {STORE}python3-{PACKAGE_SUFFIX}/bin/python3 -IB ({LITERAL_ARTIFACT}removable-boot\.py) "\$@"\n\n'
)


def theme_files(directory, name, programs, artwork):
    known = set(programs) | artwork
    unknown = sorted(path.name for path in directory.iterdir() if path.name not in known or not path.is_file())
    if unknown:
        raise ValueError(f"Unclassified theme file: {name}/{unknown[0]}")
    return [(f"{name}/{file}", directory / file) for file in programs]


def installer_settings(installer):
    match = LIMINE_LAUNCHER.fullmatch(installer.read_bytes().decode("utf-8"))
    if match is None:
        raise ValueError("Expected the generated launcher for the packaged Limine settings")
    return Path(match[1])


def check_usb_payload(wrapper, payload):
    match = USB_LAUNCHER.fullmatch(wrapper.read_bytes().decode("utf-8"))
    if match is None or match[1] != str(payload):
        raise ValueError("Expected the generated kh-boot-usb launcher with the measured removable-boot.py")


def measure(plymouth, sddm, etc, vpn, wrapper, payload, installer):
    base = (
        "pam.d/swaylock",
        "dbus-broker/launch",
        "dbus-broker/session.conf",
        "systemd/user/dbus-broker.service.d/overrides.conf",
    )
    boot = theme_files(plymouth, "plymouth", ("kingdom-hearts.plymouth", "kingdom-hearts.script"), PLYMOUTH_ART)
    boot += theme_files(sddm, "sddm", ("Main.qml", "metadata.desktop", "theme.conf"), SDDM_ART)
    boot.extend((name, etc / name) for name in ("plymouth/plymouthd.conf", "sddm.conf.d/00-nixos.conf"))
    boot.append(("limine/limine-install.sh", installer))
    boot.append(("limine/limine-install.json", installer_settings(installer)))
    check_usb_payload(wrapper, payload)
    groups = {
        "system-base": [(name, etc / name) for name in base],
        "system-kh-boot": boot,
        "system-vpn": [("vpn-switch", vpn)],
        "system-removable-boot": [("kh-boot-usb", wrapper), ("removable-boot.py", payload)],
    }
    aggregate = 0
    status = 0
    for module, files in groups.items():
        total = 0
        for name, path in files:
            if not path.is_file() or not (size := path.stat().st_size):
                raise ValueError(f"Missing or empty system artifact: {name}")
            total += size
            print(f"{module}\t{size}\t{name}")
        print(f"{module}\t{total}\ttotal")
        aggregate += total
        if total > LIMIT:
            print(f"{module} deployment uses {total} bytes, above the {LIMIT}-byte limit", file=sys.stderr)
            status = 1
    print(f"system\t{aggregate}\taggregate")
    return status


if __name__ == "__main__":
    try:
        sys.exit(measure(*map(Path, sys.argv[1:])))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
