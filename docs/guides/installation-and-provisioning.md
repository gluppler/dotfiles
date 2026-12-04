# Installation, Provisioning and Hardware Onboarding Guide

- **Status:** Phase 10b HVF QEMU `vm-niri` benchmarks passed; ThinkPad T14 Gen 2 installed NixOS minimal (`26.05`) hardware, filesystem, and bootloader inventory is recorded in [t14-hardware-discovery.md](../engineering/t14-hardware-discovery.md) (`16 GB` RAM, unencrypted `1.8T` Btrfs `/`+`home`+`nix`, `16.9G` `swap`, `/boot/EFI` and UEFI NVRAM clean of FreeBSD after stale `Boot0000` removal on `2026-12-05`). [hosts/nixos/default.nix](../../hosts/nixos/default.nix) (`niri` / `nixos` targets, Limine, LUKS2 deferred) is reconciled; physical deployment remains pending owner authorization.
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 2, 35, 36.

> [!CAUTION]
> Never partition, format, encrypt, change boot entries, or activate NixOS configurations on physical machines without explicit human authorization.

---

## 1. Inspect the T14 (Installed NixOS Minimal or Live USB)

Because NixOS minimal is already installed on the ThinkPad T14, you can inspect
it directly from the installed system without booting a live USB. Run these
read-only checks on the T14 and compare against `hosts/t14/default.nix`
(omitting serial numbers, MAC addresses, and raw disk UUIDs when recording
project evidence):

```sh
uname -srmo
lsblk -o NAME,TYPE,SIZE,FSTYPE,FSVER,LABEL,MOUNTPOINTS
findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS / /boot
lspci -nnk | grep -EA3 'VGA|3D|Display|Network|Ethernet|NVMe|Audio'
lsusb
awk '/^MemTotal:/ {print}' /proc/meminfo
cat /sys/power/state /sys/power/mem_sleep
sudo bootctl --no-pager status 2>/dev/null || ls -la /boot
cat /etc/nixos/hardware-configuration.nix
grep -E 'stateVersion|boot\.loader|luks' /etc/nixos/configuration.nix 2>/dev/null
```

Note: `lspci` and `lsusb` are not installed by default on minimal NixOS (use `nix-shell -p pciutils usbutils --run "..."` or `grep -H . /sys/bus/pci/devices/*/uevent`), and on a TTY pipe long output such as `bootctl status` to `less` or a file. See [t14-hardware-discovery.md](../engineering/t14-hardware-discovery.md) for the 2026-12-05 recorded T14 baseline and remaining checks.

For an unprovisioned machine (or if booting an x86_64 NixOS live USB via the
firmware's temporary boot menu), keep internal disks unmounted, leave encrypted
volumes locked, and run:

```sh
uname -srmo
findmnt --noheadings --output SOURCE,FSTYPE --target /
lsblk --output NAME,TYPE,SIZE,RM,TRAN,PTTYPE,PARTTYPE,FSTYPE,FSVER
lspci -nnk
lsusb
awk '/^MemTotal:/ {print}' /proc/meminfo
cat /sys/power/state /sys/power/mem_sleep
sudo bootctl --no-pager status
sudo nixos-generate-config --show-hardware-config --no-filesystems
```

`--show-hardware-config` prints an inventory to standard output. With
`--no-filesystems`, the output omits the live USB's filesystem and swap
configuration. Use its device and kernel module findings to compare against
`hosts/nixos/default.nix`. [Pinned NixOS configuration generator](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/installer/tools/nixos-generate-config.pl#L648)

| Area | Evidence to record |
| --- | --- |
| Memory and graphics | Installed RAM from firmware or DMI, live kernel `MemTotal`, Intel GPU PCI ID and driver. Verify panel mode and refresh during the authorized graphical test. |
| Devices | Wi-Fi PCI or USB ID and bound driver, Bluetooth and fingerprint USB IDs. Verify `iwd`, BlueZ, and fingerprint behavior under the target configuration after discovery. |
| Boot | Whether the live session booted in UEFI mode, the reported Secure Boot state, and the EFI system partition's capacity. Compare the partition with Decision 0017's 1 GiB minimum. |
| Storage | Internal disk and partition capacities, partition types, and visible filesystem signatures. Identify the target disk by more than its device name. Preserve any ambiguous disk for inspection by the owner. |
| Power and swap | Enabled and offered sleep modes and visible swap signatures. A live session reports its own active swap. Hibernation on the target requires a configured persistent resume device and an authorized suspend and resume test. |

For a partition reported as `crypto_LUKS`, you can confirm a LUKS2 header
without unlocking it. Substitute the internal partition you identified in
`lsblk` for `PARTITION`.

```sh
sudo cryptsetup isLuks --type luks2 PARTITION
```

Exit status `0` confirms the LUKS2 header. Treat a failed probe or an
unrecognized signature as unresolved encryption. File systems inside a
locked container require separate evidence. Keep raw results local. Record
model identifiers, capacities, format types, and unresolved checks in the
project evidence. Omit serial numbers, MAC addresses, disk UUIDs, and EFI
entry details. [lsblk](https://man7.org/linux/man-pages/man8/lsblk.8.html) · [cryptsetup isLuks](https://man7.org/linux/man-pages/man8/cryptsetup-isLuks.8.html)

Apply the same inventory to the HP Omen 15 when authorized. Record both GPU
PCI IDs and both drivers for the PRIME offload evaluation.

---

## 2. Storage, Encryption, Bootloader and Swap Evaluation

| Area | Options Under Evaluation | Notes & Criteria |
| --- | --- | --- |
| **Filesystem (D4)** | **Btrfs** (subvolumes, compression, `btrfs scrub`) vs **ext4** | Constitution §2 requires evaluating Btrfs; keep layout simple without unnecessary impermanence complexity. |
| **Encryption (D4)** | **LUKS2** full-disk encryption | Verify existing disk encryption state before provisioning; never store passphrases or keys in Git or `/nix/store`. |
| **Bootloader (D2)** | **Limine** vs **GRUB** (KH theme) vs **systemd-boot + lanzaboote** | Constitution §2 requires evaluating Limine compatibility with NixOS generations and theme assets. |
| **Swap & Hibernation (D4)** | `zramSwap` + optional swap file/partition | `16 GB` RAM (`MemTotal 16,092,328 kB` observed 2026-12-05) with `16.9G` persistent swap partition (`nvme0n1p3`, `LABEL=swap`) already present. |

---

## 3. Local macOS QEMU NixOS Evaluation Route (No Host Nix Install)

On the MacBook M2 development host, Nix does not need to be installed on macOS to evaluate or test NixOS configurations. Verified local QEMU tooling:
- `qemu-system-aarch64` (`-accel hvf`) with `/opt/homebrew/share/qemu/edk2-aarch64-code.fd` for native-speed AArch64 NixOS evaluation/session VMs.
- `qemu-system-x86_64` with `/opt/homebrew/share/qemu/edk2-x86_64-code.fd` for x86_64 emulation when needed.
- `qemu-img` for a single shared disposable qcow2 VM disk under `/tmp/dotfiles-nixos-vm/`.

Per Decision `0016`, all agents share that single NixOS VM directory (`/tmp/dotfiles-nixos-vm/nixos-vm.qcow2`, guarded by `nixos-vm.lock` in `tools/qemu_eval.py`) and must clean up after every session (`python3 tools/qemu_eval.py --cleanup` after each run, or `--cleanup --purge-disk` at the end of a test campaign) so no orphaned VMs or stray `qemu-system-*` processes remain.

Inside the AArch64 Linux evaluation guest, run
`nix flake check --no-build --no-write-lock-file` from the project
checkout. The flake checks force evaluation of `aarch64-linux` (`vm-niri`)
and `x86_64-linux` (`vm-niri-x86_64`, `nixos`, `niri`) derivations using the
same lockfile. Use `nix flake check --no-write-lock-file`
when the guest has a store with space to build the outputs. A successful
evaluation alone does not verify the compositor session or its resource use.

---

## 4. Declarative Installation & Activation Workflow

1. **VM validation first:** Evaluate and boot the `vm` host in QEMU before touching any physical disk.
2. **Fresh installation (after explicit owner authorization):**
   - Partition and initialize LUKS2 + chosen filesystem (manual documented steps or `disko` if D4 selects it).
   - Mount root/boot at `/mnt`, generate `hardware.nix` (`nixos-generate-config --no-filesystems --root /mnt`), and install from the pinned flake:
     ```sh
     nixos-install --flake .#t14-niri
     ```
   - Set user password interactively with `passwd` (never in Nix files).
3. **Existing-system configuration activation (authorized only):**
   ```sh
   nixos-rebuild test --flake .#t14-niri
   nixos-rebuild switch --flake .#t14-niri
   ```
4. **Kingdom Hearts local asset staging (D14):**
   - Add owner-supplied `Kingdom-Hearts-ReCollection.zip` and artwork to the local Nix store by SHA-256 checksum (`nix-store --add-fixed sha256 <file>`).
   - Keep `kingdom-hearts/` out of Git and out of public binary caches; use the asset-free fallback profile in automated CI/VM tests.
5. **New-machine onboarding:**
   - Copy `hosts/<template>/` to `hosts/<new-host>/`, set `system.stateVersion` and `home.stateVersion` once at install time, import only required `modules/hardware/*` and `profiles/*`, and register any new first-party modules in `docs/engineering/functional-modules.json` (`<= 65,536 B`).
6. **Personal data restoration:**
   - Restore SSH/GPG keys, browser profiles, local databases, and documents from encrypted `restic` backups (see [maintenance-and-recovery.md](maintenance-and-recovery.md)).
