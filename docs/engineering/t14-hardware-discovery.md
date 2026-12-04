# ThinkPad T14 Gen 2 Hardware & Storage Discovery Record

**Date Observed:** 2026-12-05
**Source:** Owner read-only inspection on the installed ThinkPad T14 NixOS minimal system (raw UUIDs/PARTUUIDs omitted per `docs/guides/installation-and-provisioning.md` §1)

> [!CAUTION]
> **Do not deploy `t14-niri` / `t14-mangowm`, touch `/boot`, or repartition `nvme0n1` without explicit owner authorization.** The current placeholder [hosts/t14/default.nix](../../hosts/t14/default.nix) assumes LUKS (`cryptroot`), `subvol=@`, `/dev/disk/by-label/ESP`, `limine`, and `stateVersion = "24.11"`, which do **not** match the live T14 installation.

## 1. Observed Live State (2026-12-05)

- **NixOS Release & Kernel Config:**
  - Generation 1: `NixOS Yarara 26.05.15439.9aa1957a9779`
  - `boot.kernelPackages = pkgs.linuxPackages_latest` (`Linux 7.3.6 x86_64 GNU/Linux`)
  - `system.stateVersion = "26.05"`
- **Firmware & Bootloader (`bootctl status`, `/etc/nixos/configuration.nix`):**
  - Firmware: `UEFI 2.70 (Lenovo 0.5904)`, `x64`, Secure Boot `disabled`, TPM2 `yes`, Measured UKI `no`
  - Bootloader: `systemd-boot 260.5` (`boot.loader.systemd-boot.enable = true`, `boot.loader.efi.canTouchEfiVariables = true`)
  - `/boot/EFI` directories: `BOOT`, `Linux`, `nixos`, `systemd`
  - **FreeBSD Clarification:** FreeBSD is **not** present on `/boot/EFI`; `FreeBSD` (`ID 0x0000`, `\efi\freebsd\loader.efi`) is only a **stale UEFI NVRAM boot entry** pointing to a different partition UUID than `/boot`.
- **Memory (`awk '/^MemTotal:/ {print}' /proc/meminfo`):** `MemTotal: 16092328 kB` (~`15.35 GiB` usable / `16 GB` RAM; supersedes the earlier `24 GB` assumption)
- **Sleep / Power (`cat /sys/power/state /sys/power/mem_sleep`):**
  - `/sys/power/state`: `freeze mem disk`
  - `/sys/power/mem_sleep`: `s2idle [deep]`
- **Storage, Btrfs Subvolumes & Initrd Modules (`lsblk`, `/etc/nixos/hardware-configuration.nix`):**
  - `boot.initrd.availableKernelModules = [ "xhci_pci" "thunderbolt" "nvme" "usb_storage" "sd_mod" "sdhci_pci" ]`
  - Encryption: LUKS is **not** activated (`nvme0n1p2` is unencrypted Btrfs `LABEL=root`)

| Device / Mount | Type / Size | FSType | Options / Subvolume |
| :--- | :--- | :--- | :--- |
| `nvme0n1` | `disk` (`1.8T`) | — | — |
| `nvme0n1p1` -> `/boot` | `part` (`1G`) | `vfat` (`FAT32`, no label) | `fmask=0077`, `dmask=0077` (mounted by UUID) |
| `nvme0n1p2` -> `/` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | Top-level subvolume (no `subvol=` option, mounted by UUID) |
| `nvme0n1p2` -> `/home` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | `subvol=home` |
| `nvme0n1p2` -> `/nix` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | `subvol=nix` |
| `nvme0n1p3` -> `[SWAP]` | `part` (`16.9G`) | `swap` (`v1`, `LABEL=swap`) | `swapDevices` by UUID |

- **PCI Hardware & Bound Drivers (`/sys/bus/pci/devices/*/uevent`, Intel Tiger Lake-LP):**

| Subsystem | PCI ID | Bound Driver |
| :--- | :--- | :--- |
| GPU (Intel Iris Xe GT2) | `8086:9A49` | `i915` |
| Wi-Fi (Intel AX201 CNVi) | `8086:A0F0` | `iwlwifi` |
| Ethernet (`enp0s31f6`) | `8086:15FC` | `e1000e` |
| Audio (Intel Tiger Lake SOF) | `8086:A0C8` | `sof-audio-pci-intel-tgl` |
| NVMe Storage | `15B7:5030` | `nvme` |
| SD Card Reader | `17A0:9750` | `sdhci-pci` |
| Thunderbolt / USB4 | `8086:9A1B`, `8086:9A1D` | `thunderbolt` |
| USB xHCI Controllers | `8086:9A13`, `8086:A0ED` | `xhci_hcd` |
| Thermal | `8086:9A03` | `proc_thermal` |

## 2. Mismatches vs. Placeholder `hosts/t14/default.nix`

| Setting | Observed on T14 | Current `hosts/t14/default.nix` Placeholder |
| :--- | :--- | :--- |
| Root encryption | Unencrypted Btrfs (`LABEL=root`, LUKS not activated) | `boot.initrd.luks.devices.cryptroot.device = "/dev/disk/by-label/cryptroot"` |
| Root & subvolumes | `/` (top-level), `/home` (`subvol=home`), `/nix` (`subvol=nix`) | `/dev/mapper/cryptroot` with `subvol=@` only |
| `/boot` device | `nvme0n1p1` (FAT32, no label, `fmask=0077`, `dmask=0077`) | `/dev/disk/by-label/ESP` |
| Swap partition | `nvme0n1p3` (`16.9G`, `LABEL=swap`) in `swapDevices` | Not yet declared (only `zramSwap` in `base.nix`) |
| Bootloader | `systemd-boot 260.5` | `boot.loader.limine` |
| Initrd modules | Includes `sdhci_pci` | Missing `sdhci_pci` |
| Kernel & State | `pkgs.linuxPackages_latest` (`7.3.6`), `stateVersion = "26.05"` | Default kernel, `stateVersion = "24.11"` |
| RAM | `16,092,328 kB` (`16 GB`) | Earlier docs assumed `24 GB` |

## 3. Owner Decisions Needed Before Reconciling `hosts/t14/default.nix`

1. **Storage & Encryption:** Keep the current unencrypted Btrfs layout (`/` + `subvol=home` + `subvol=nix` + `16.9G` swap) for non-destructive in-place deployment, or re-encrypt later with LUKS2?
2. **Bootloader:** Keep `systemd-boot` or switch to `Limine` (and optionally delete the stale FreeBSD UEFI NVRAM entry `0x0000` via `efibootmgr`)?
3. **Optional USB IDs:** `lsusb` (fingerprint/Bluetooth/webcam USB IDs) can be captured later via `nix-shell -p usbutils` after deployment or when convenient.
