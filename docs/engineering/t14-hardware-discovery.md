# ThinkPad T14 Gen 2 Hardware & Storage Discovery Record

**Date Observed:** 2026-12-05
**Source:** Owner read-only inspection on the installed ThinkPad T14 NixOS minimal system (raw UUIDs/PARTUUIDs omitted per `docs/guides/installation-and-provisioning.md` §1)

> [!CAUTION]
> **Do not deploy, touch `/boot`, or repartition `nvme0n1` without explicit owner authorization.** [hosts/nixos/default.nix](../../hosts/nixos/default.nix) has now been reconciled with the live hardware/storage layout (`phase-10f-t14-host-reconciliation`) per the owner's 2026-12-05 decisions (unencrypted Btrfs for now, re-encrypt with LUKS2 later, switch bootloader to Limine; Niri-only default flake targets `niri` / `nixos`).

## 1. Observed Live State (2026-12-05)

- **NixOS Release & Kernel Config:**
  - Generation 1: `NixOS Yarara 26.05.15439.9aa1957a9779`
  - `boot.kernelPackages = pkgs.linuxPackages_latest` (`Linux 7.3.6 x86_64 GNU/Linux`)
  - `system.stateVersion = "26.05"`
- **Firmware & Bootloader (`bootctl status`, `/etc/nixos/configuration.nix`):**
  - Firmware: `UEFI 2.70 (Lenovo 0.5904)`, `x64`, Secure Boot `disabled`, TPM2 `yes`, Measured UKI `no`
  - Bootloader: `systemd-boot 260.5` (`boot.loader.systemd-boot.enable = true`, `boot.loader.efi.canTouchEfiVariables = true`)
  - `/boot/EFI` directories: `BOOT`, `Linux`, `nixos`, `systemd`
  - **FreeBSD Clarification (Removed 2026-12-05):** `/boot/EFI` already had no FreeBSD files (`BOOT`, `Linux`, `nixos`, `systemd` only); the stale `FreeBSD` UEFI NVRAM boot entry (`Boot0000`) was removed by the owner via `efibootmgr` on `2026-12-05`, leaving both `/boot/EFI` and UEFI NVRAM clean of FreeBSD.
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

## 2. Host Profile Reconciliation (`hosts/nixos/default.nix`)

| Setting | Observed on T14 | Reconciled `hosts/nixos/default.nix` (2026-12-05) |
| :--- | :--- | :--- |
| Root encryption | Unencrypted Btrfs (`LABEL=root`, LUKS not activated) | Unencrypted Btrfs now (LUKS2 deferred per owner) |
| Root & subvolumes | `/` (top-level), `/home` (`subvol=home`), `/nix` (`subvol=nix`) | `/dev/disk/by-label/root` with `/`, `subvol=home`, `subvol=nix` (`compress=zstd`, `noatime`) |
| `/boot` device | `nvme0n1p1` (FAT32, no label, `fmask=0077`, `dmask=0077`) | `/dev/nvme0n1p1` (`vfat`, `fmask=0077`, `dmask=0077`) |
| Swap partition | `nvme0n1p3` (`16.9G`, `LABEL=swap`) in `swapDevices` | `swapDevices = lib.mkDefault [ { device = "/dev/disk/by-label/swap"; } ]` |
| Bootloader | `systemd-boot 260.5` | `boot.loader.systemd-boot.enable = lib.mkDefault false` + `boot.loader.limine` (`efiSupport`, `maxGenerations = 10`) |
| Initrd modules | Includes `sdhci_pci` | `[ "xhci_pci" "thunderbolt" "nvme" "usb_storage" "sd_mod" "sdhci_pci" ]` |
| Kernel & State | `pkgs.linuxPackages_latest` (`7.3.6`), `stateVersion = "26.05"` | `boot.kernelPackages = lib.mkDefault pkgs.linuxPackages_latest`, `system.stateVersion = "26.05"`, plus `specialisation.recovery` |
| Flake outputs | Default dotfiles naming (no `t14` prefix; Niri-only) | `nixosConfigurations.niri` & `nixosConfigurations.nixos` (Niri), `vm-niri`, `vm-niri-x86_64` |

## 3. Stale FreeBSD UEFI NVRAM Entry Cleanup (`Boot0000` — Completed 2026-12-05)

`/boot/EFI` already had no FreeBSD files (`BOOT`, `Linux`, `nixos`, `systemd` only), and on `2026-12-05` the owner removed the stale `FreeBSD` (`Boot0000`) UEFI NVRAM entry using `sudo` outside `nix-shell`:

```sh
sudo nix-shell -p efibootmgr --run "efibootmgr -v"
sudo nix-shell -p efibootmgr --run "efibootmgr -b 0000 -B"
```
