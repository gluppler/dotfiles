# Live QEMU NixOS Evaluation Report

- **Baseline commit:** `a3a11e11feed2a47eeec3f4013c09e1fe86bd708` (`main`)
- **Date:** 2026-12-04
- **Host:** Apple Silicon (`arm64`), `/opt/homebrew/bin/qemu-system-aarch64 -M virt -accel hvf -cpu host -m 4096 -smp 4`
- **Guest ISO:** `nixos-minimal-27.05pre1133805.c555305170f8-aarch64-linux.iso` (`Linux nixos 6.18.66 aarch64`, `nix (Nix) 2.35.6`)

## 1. Live Flake & Derivation Evaluation Results

All checks ran inside the live NixOS guest against the locked repository (`flake.lock` untouched, `--no-write-lock-file`):

| Check / Target | Exit Code | Verified Output |
| --- | --- | --- |
| `nix flake check --no-build --no-write-lock-file` | `0` | Passed all `aarch64-linux` checks |
| `nixosConfigurations.vm-niri` `.drvPath` | `0` | `/nix/store/y41gy0qaxkigk3nbyg4640i358f4w5yf-nixos-system-nixos-27.05.20261201.c555305.drv` |
| `nixosConfigurations.vm-mangowm` `.drvPath` | `0` | `/nix/store/vg7lw8mm5c7bv23cbf7ih5vv2fa5d166-nixos-system-nixos-27.05.20261201.c555305.drv` |
| `nixosConfigurations.vm-niri-x86_64` `.drvPath` | `0` | `/nix/store/0m26n5i3npr8kh1xz0gab3s4d211ial2-nixos-system-nixos-27.05.20261201.c555305.drv` |
| `nixosConfigurations.vm-mangowm-x86_64` `.drvPath` | `0` | `/nix/store/86v71wchzldvvizqsmyllkl0bcy1f839-nixos-system-nixos-27.05.20261201.c555305.drv` |
| `nixosConfigurations.t14-niri` `.drvPath` | `0` | `/nix/store/phvj7i27387c97s02hp6gc8x9w4nvblf-nixos-system-nixos-27.05.20261201.c555305.drv` |
| `nixosConfigurations.t14-mangowm` `.drvPath` | `0` | `/nix/store/hp853shnl1cadnq1nwawbvflzhlgb73j-nixos-system-nixos-27.05.20261201.c555305.drv` |

## 2. Dry-Run Closure Comparison (`vm-niri` vs `vm-mangowm`)

| Profile | Build Derivations | Store Paths to Fetch | Download Size | Unpacked Closure | Exit Code |
| --- | --- | --- | --- | --- | --- |
| `vm-niri` | 209 | 585 | `749.6 MiB` | `3.4 GiB` | `0` |
| `vm-mangowm` | 211 | 601 | `746.7 MiB` | `3.4 GiB` | `0` |

## 3. Guest Memory & Scope Limitations

- **Pre-eval live ISO shell (`/proc/meminfo`):** `MemTotal: 3979596 kB`, `MemAvailable: 3603580 kB` (`367.20 MiB` used).
- **Post-eval (with Nix eval cache in RAM):** `MemTotal: 3979596 kB`, `MemAvailable: 2858292 kB` (`1095.02 MiB` used).
- **Important scope note:** This run verifies full Nix evaluation and closure resolution, and measures the minimal live ISO shell only. It does **not** boot a disk-backed graphical Niri or MangoWM + Quickshell session; live compositor PSS, Quickshell RSS, and settled graphical idle MiB measurements remain pending for the disk-backed QEMU session benchmark before final `D18` selection.
- **Warnings resolved in Phase 8c:** Silenced Home Manager 26.05 deprecation warnings (`programs.neovim.withRuby = false`, `programs.neovim.withPython3 = false`, `programs.yazi.shellWrapperName = "y"`) in [modules/home/shell.nix](../../modules/home/shell.nix).

## 4. Phase 10a Live HVF Re-Evaluation (Post-Design-Gate Implementation)

- **Packages resolved from locked `nixpkgs` (`c555305170f8`):**
  - `pkgs.nerd-fonts.symbols-only` -> `/nix/store/h8ll0b7g1v7kbxf1hvsvfc70dkap0hfi-nerd-fonts-symbols-only-3.5.0.drv`
  - `pkgs.quickshell` -> `/nix/store/szlfc6cpcqxyvz9p0ijxcqg28787kcqd-quickshell-0.3.2.drv`
- **Evaluated Niri profiles & flake check (ISO-only HVF session, zero disk retained):**
  - `nixosConfigurations.vm-niri` -> `/nix/store/byg9yqp8ffrq1m7192djx34r52nmmfxh-nixos-system-nixos-27.05.20261201.c555305.drv` (`RC=0`)
  - `nixosConfigurations.vm-niri-x86_64` -> `/nix/store/qqjgjaj60j34bici3s47vxnzjqn56i1i-nixos-system-nixos-27.05.20261201.c555305.drv` (`RC=0`)
  - `nixosConfigurations.t14-niri` -> `/nix/store/lksad2pc9gj9f6r6q21nzh4sn31igvar-nixos-system-nixos-27.05.20261201.c555305.drv` (`RC=0`)
  - `nix flake check --no-build --no-write-lock-file path:/mnt/dotfiles` -> `FLAKE_CHECK_RC=0` (zero warnings across all 6 profiles).

## 5. Phase 10b Live `vm-niri` Disk-Backed Benchmark

See [docs/engineering/qemu-benchmark-report.md](qemu-benchmark-report.md) for the Phase 10b disk-backed UEFI/Limine `vm-niri` live Niri + Quickshell 4-pillar benchmark, KiB/MiB `/proc/meminfo`, per-component `smaps_rollup` PSS, `/proc/stat` CPU efficiency, and single-VM purge verification.

## 6. Phase 10f Live HVF Re-Evaluation (Niri-Only Default Flake & Reconciled `hosts/nixos/default.nix`)

- **Niri-only flake outputs (`flake.nix`, `flake.lock` pruned of `mangowm`):** `niri`, `nixos`, `vm-niri`, and `vm-niri-x86_64`.
- **Evaluated in live ISO-only HVF QEMU (`aarch64-linux`, zero disk retained):**
  - `nixosConfigurations.niri` -> `/nix/store/mph4rfrzm98al5j75548rhrcalgvk1h7-nixos-system-nixos-27.05.20261201.c555305.drv` (`RC=0`)
  - `nixosConfigurations.nixos` -> `/nix/store/mph4rfrzm98al5j75548rhrcalgvk1h7-nixos-system-nixos-27.05.20261201.c555305.drv` (`RC=0`)
  - `nix flake check --no-build --no-write-lock-file path:/mnt/dotfiles` -> `FLAKE_CHECK_RC=0` (checked `nixosConfigurations.vm-niri`, `nixosConfigurations.vm-niri-x86_64`, `nixosConfigurations.niri`, and `checks.aarch64-linux.vm-niri`).

## 7. Phase 11 installed desktop checks

The Phase 11 candidate built and booted in the shared AArch64 VM. The installed
session passed lock, clipboard, screenshot, and XWayland checks. Headless idle
memory exceeded the Phase 11 target. See the
[Phase 11 session validation report](phase-11-session-validation.md) for the
rendered results and the outstanding acceptance checks.

## Current x86-64 validation

The public flake supplies the stock workstation. The engineering checkout
keeps the disposable disk, firmware variables and serial console setup
outside the flake. Resolve the private validation directory from the shared
repository.

```sh
common=$(git rev-parse --path-format=absolute --git-common-dir)
validation="$common/daily-driver-state/validation/stock-x86-native-release"
```

Read `$validation/installed-x86-result.md` for the original install and
`$validation/install-profile.nix` for the test hardware additions. The
current runner is `$validation/full-nested-runtime/build-and-replay-exact-x86.py`.
It uses `tools/qemu_eval.py` for the single shared session. It needs both
files in `/tmp/dotfiles-nixos-vm/resume-installed-x86/`, an exact Git
revision, and the matching private fixtures. Check the shared lock before
using the retained disk.

If the retained pair is missing, treat the replay as unavailable. The
original `run-installed-x86.py` and `install-vm.sh` record the installer and
disk checks for reprovisioning the disposable environment. Those scripts
refer to older revisions. Verify the pinned installer, isolated target,
serial number, disk size and configuration paths before any new install.
Never run the guest installer on a workstation.

## 8. Historical evaluation procedure on macOS

The commands below describe the previous setup at `86807f46c3b8`.
The workstation flake no longer exports guest checks. For current x86-64
builds, see [contributor checks](../../dev/README.md).

Use the Linux guest to evaluate the flake from an Apple Silicon Mac.
QEMU uses `qemu-system-aarch64` with HVF and the AArch64 EDK2 firmware for
native execution. It uses `qemu-system-x86_64` with x86-64 EDK2 firmware for
x86-64 emulation. The default Homebrew firmware directory is
`/opt/homebrew/share/qemu/`.

Use the shared `/tmp/dotfiles-nixos-vm/` directory and its
`nixos-vm.lock` through `tools/qemu_eval.py`. The disposable disk is
`nixos-vm.qcow2`. Clean up after each session with
`python3 -B tools/qemu_eval.py --cleanup`. Add `--purge-disk` when the shared
disk is no longer needed for the run. [Single-VM decision](../decisions.md#0016--single-shared-nixos-vm-and-mandatory-session-cleanup-accepted-by-owner-2026-12-04)

In the Linux guest, run `nix flake check --no-build --no-write-lock-file`
from the checkout to evaluate the checks for that architecture. Drop
`--no-build` to build those checks in the guest.

To install the evaluation system, boot the NixOS installer inside the
shared VM. Mount its disposable Btrfs volume labeled `nixos` at `/mnt`
and its FAT EFI partition labeled `ESP` at `/mnt/boot`. From the checkout
in the installer, build the system closure in the guest disk's Nix store,
then install that closure.

```sh
vm_system=$(sudo nix --extra-experimental-features 'nix-command flakes' build \
  --store /mnt --no-link --print-out-paths --no-write-lock-file \
  .#checks.aarch64-linux.vm-niri) &&
  sudo nixos-install --root /mnt --system "$vm_system"
```

In the x86-64 guest, use `.#checks.x86_64-linux.vm-niri-x86_64` in the
same command. Boot the installed system and exercise the session to
verify runtime behavior.

## 9. Recovery verification at `a25c86e0`

An AArch64 UEFI VM installed and booted the locked `vm-niri` configuration at
`a25c86e0a8abee9a6f38e06282fb6cf55ac2d2a0`. The fixture staged a second
generation, then used the generated Limine recovery entry for that
generation. The recovery session reached a console and preserved a
test file under the user's home directory.

In the flake-only guest, rollback without an explicit flake failed because
Nix could not find the legacy `nixos-config`. The guest ran
`nixos-rebuild boot --rollback --flake .#vm-niri` and rebooted into the original
generation. The test file's checksum still matched. Restic restored an
identical copy from a temporary encrypted repository.

The T14 configuration was evaluated separately. Its recovery settings
select `multi-user.target` and disable Plymouth and SDDM.
That historical VM recovery profile uses its serial console
without a `systemd.unit=multi-user.target` override.
The physical live-USB and firmware recovery paths remain to be verified.
Scripts and markers are under
`daily-driver-state/validation/limine-recovery-rollback-a25c86e0/` in the
Git common directory.
