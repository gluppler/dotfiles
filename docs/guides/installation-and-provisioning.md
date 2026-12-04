# Installation, Provisioning and Hardware Onboarding Guide

- **Status:** Draft technical guide (awaiting owner approval M0, D2, D4, D5, D14, and physical hardware discovery).
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 2, 35, 36.

> [!CAUTION]
> Never partition, format, encrypt, change boot entries, or activate NixOS configurations on physical machines without explicit human authorization.

---

## 1. Read-Only Live-USB Hardware Discovery

Before creating or deploying `hosts/t14` or `hosts/omen15`, boot a NixOS live USB and run read-only discovery:

```sh
nixos-generate-config --show-hardware-config
lspci -nnk
lsusb
dmidecode -t memory
fwupdmgr get-devices
lsblk -f
ip link
cat /sys/power/mem_sleep
```

Record exact findings for:
- **ThinkPad T14 Gen 2 Intel:** installed RAM (24 GB target), Wi-Fi chip (`iwd` compatibility), fingerprint reader ID, `/sys/power/mem_sleep` (`s2idle` vs `deep`), NVMe disk layout, and panel resolution/refresh rate.
- **HP Omen 15:** CPU/iGPU vendor, NVIDIA GTX 1650 PCI bus IDs for PRIME offload, Wi-Fi chip, and panel.

---

## 2. Storage, Encryption, Bootloader and Swap Evaluation

| Area | Options Under Evaluation | Notes & Criteria |
| --- | --- | --- |
| **Filesystem (D4)** | **Btrfs** (subvolumes, compression, `btrfs scrub`) vs **ext4** | Constitution §2 requires evaluating Btrfs; keep layout simple without unnecessary impermanence complexity. |
| **Encryption (D4)** | **LUKS2** full-disk encryption | Verify existing disk encryption state before provisioning; never store passphrases or keys in Git or `/nix/store`. |
| **Bootloader (D2)** | **Limine** vs **GRUB** (KH theme) vs **systemd-boot + lanzaboote** | Constitution §2 requires evaluating Limine compatibility with NixOS generations and theme assets. |
| **Swap & Hibernation (D4)** | `zramSwap` + optional swap file/partition | Measure T14 24 GB RAM workload and hibernation resume reliability on LUKS2 before deciding. |

---

## 3. Local macOS QEMU NixOS Evaluation Route (No Host Nix Install)

On the MacBook M2 development host, Nix does not need to be installed on macOS to evaluate or test NixOS configurations. Verified local QEMU tooling:
- `qemu-system-aarch64` (`-accel hvf`) with `/opt/homebrew/share/qemu/edk2-aarch64-code.fd` for native-speed AArch64 NixOS evaluation/session VMs.
- `qemu-system-x86_64` with `/opt/homebrew/share/qemu/edk2-x86_64-code.fd` for x86_64 emulation when needed.
- `qemu-img` for a single shared disposable qcow2 VM disk under `/tmp/dotfiles-nixos-vm/`.

Per Decision `0016`, all agents share that single NixOS VM directory (`/tmp/dotfiles-nixos-vm/nixos-vm.qcow2`, guarded by `nixos-vm.lock` in `tools/qemu_eval.py`) and must clean up after every session (`python3 tools/qemu_eval.py --cleanup` after each run, or `--cleanup --purge-disk` at the end of a test campaign) so no orphaned VMs or stray `qemu-system-*` processes remain.

Inside the AArch64 Linux evaluation guest, run
`nix flake check --no-build --no-write-lock-file` from the project
checkout. The flake checks force evaluation of both `aarch64-linux` VM
derivations (`vm-niri` and `vm-mangowm`) using the same lockfile (and
`checks.x86_64-linux` covers `vm-niri-x86_64`, `vm-mangowm-x86_64`,
`t14-niri`, and `t14-mangowm`). Use `nix flake check --no-write-lock-file`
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
   - *(or `.#t14-mangowm`, depending on D18 selection)*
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
