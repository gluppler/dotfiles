# ThinkPad T14 Gen 2 Hardware & Storage Discovery Record

**Date Observed:** 2026-12-05
**Source:** Owner read-only inspection on the installed ThinkPad T14 NixOS minimal system

> [!CAUTION]
> **Do not deploy `t14-niri` / `t14-mangowm`, touch `/boot`, or repartition `nvme0n1` without explicit owner authorization.** The current placeholder [hosts/t14/default.nix](../../hosts/t14/default.nix) assumes LUKS (`cryptroot`), `subvol=@`, `/dev/disk/by-label/ESP`, and `limine`, which do **not** match the live T14 disk layout, and **FreeBSD is still present on the drive/ESP**.

## 1. Observed Live State (2026-12-05)

- **Kernel (`uname -srmo`):** `Linux 7.3.6 x86_64 GNU/Linux`
- **Memory (`awk '/^MemTotal:/ {print}' /proc/meminfo`):** `MemTotal: 16092328 kB` (~`15.35 GiB` usable / 16 GB RAM; supersedes the earlier 24 GB assumption)
- **Sleep / Power (`cat /sys/power/state /sys/power/mem_sleep`):**
  - `/sys/power/state`: `freeze mem disk`
  - `/sys/power/mem_sleep`: `s2idle [deep]`
- **Block Devices (`lsblk -o NAME,TYPE,SIZE,FSTYPE,FSVER,LABEL,MOUNTPOINTS`):**

| Name | Type | Size | FSType | FSVER | Label | Mountpoints |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| `nvme0n1` | `disk` | `1.8T` | — | — | — | — |
| `nvme0n1p1` | `part` | `1G` | `vfat` | `FAT32` | — | `/boot` |
| `nvme0n1p2` | `part` | `1.8T` | `btrfs` | — | `root` | `/home`, `/nix/store`, `/nix`, `/` |
| `nvme0n1p3` | `part` | `16.9G` | `swap` | `1` | `swap` | `[SWAP]` |

- **Mount Options (`findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS / /boot`):**
  - `/boot`: `/dev/nvme0n1p1` (`vfat`, `rw,relatime,fmask=0077,dmask=0077,codepage=437,iocharset=iso8859-1,shortname=mixed,errors=remount-ro`)
  - `/`: output truncated on TTY; full Btrfs subvolume mount options remain to be captured.
- **Encryption State:** LUKS is **not** activated on `nvme0n1p2` (unencrypted Btrfs labeled `root`).
- **Bootloader & Dual-Boot State (`sudo bootctl --no-pager status`):**
  - `bootctl` responds (UEFI), full output truncated on TTY.
  - **FreeBSD is still present on the drive/ESP.**
- **Omitted / Unavailable Commands on Minimal NixOS:**
  - `lspci` and `lsusb` returned `Command not found`.
  - `/etc/nixos/hardware-configuration.nix` and `grep -E 'stateVersion|boot\.loader|luks' /etc/nixos/configuration.nix` were skipped by the owner since LUKS is not activated.

## 2. Mismatches vs. Placeholder `hosts/t14/default.nix`

| Setting | Observed on T14 | Current `hosts/t14/default.nix` Placeholder |
| :--- | :--- | :--- |
| Root encryption | Unencrypted Btrfs (`LABEL=root`, LUKS not activated) | `boot.initrd.luks.devices.cryptroot.device = "/dev/disk/by-label/cryptroot"` |
| Root device & subvols | `/dev/nvme0n1p2` (`LABEL=root`), subvols unconfirmed | `/dev/mapper/cryptroot`, `options = [ "subvol=@" "compress=zstd" "noatime" ]` |
| `/boot` device | `/dev/nvme0n1p1` (FAT32, no label reported; FreeBSD present) | `/dev/disk/by-label/ESP` |
| Swap partition | `/dev/nvme0n1p3` (`16.9G`, `LABEL=swap`) | Not yet declared (only `zramSwap` in `base.nix`) |
| Bootloader | UEFI (`bootctl` present; FreeBSD on ESP) | `boot.loader.limine` |
| RAM | `16,092,328 kB` (`16 GB`) | Earlier docs assumed `24 GB` |

## 3. Remaining Non-LUKS Read-Only Checks Needed Before Reconciling `hosts/t14/default.nix`

Run on the T14 TTY (piped to `less` or redirected to a file so nothing scrolls off screen):

```sh
findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS / /nix /home /boot
cat /etc/nixos/hardware-configuration.nix
grep -E 'stateVersion|boot\.loader|kernelPackages' /etc/nixos/configuration.nix
sudo bootctl --no-pager status | less
sudo ls -la /boot/EFI
nix-shell -p pciutils usbutils --run "lspci -nnk | grep -EA3 'VGA|3D|Display|Network|Ethernet|NVMe|Audio'; lsusb"
```

If offline without `pciutils`/`usbutils` cached, fallback for PCI IDs/drivers: `grep -H . /sys/bus/pci/devices/*/uevent`.
Also confirm with the owner whether to preserve the current unencrypted Btrfs + FreeBSD dual-boot setup or migrate later.
