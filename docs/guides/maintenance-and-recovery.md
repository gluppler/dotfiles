# Maintenance, Rollback and Recovery Guide

- **Status:** Draft operational runbook. Physical recovery and activation require owner authorization.
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 35, 36, 42 (Milestone 15).

---

## 1. Routine Flake Update & Verification Workflow

Perform updates on an isolated branch, never directly on `main` without validation:

1. Update lockfile inputs:
   ```sh
   nix flake update
   ```
2. Run deterministic project gates and flake evaluation:
   ```sh
   python3 tools/check_size.py --root . --mode working
   python3 tools/check_policy.py --root .
   python3 -m unittest discover -s dev/tests -p "test_*.py"
   nix flake check
   ```
3. Build target configuration without activating and inspect closure differences:
   ```sh
   candidate_system=$(nix build --no-link --print-out-paths .#nixosConfigurations.niri.config.system.build.toplevel)
   nix store diff-closures /run/current-system "$candidate_system"
   ```
4. Test temporarily before committing to boot entries (with owner authorization):
   ```sh
   sudo nixos-rebuild test --flake .#niri
   ```
5. Commit to boot/switch only after verifying desktop, networking, audio, and size/policy gates:
   ```sh
   sudo nixos-rebuild switch --flake .#niri
   ```

**Invariance rule:** Never raise `system.stateVersion` or `home.stateVersion` automatically during Nixpkgs release upgrades.

---

## 2. Rollback & Generation Management

- **Immediate runtime rollback:**
  ```sh
  sudo nixos-rebuild switch --rollback --flake .#niri
  ```
- **Rollback for the next boot:** From the matching flake checkout, run
  `sudo nixos-rebuild boot --rollback --flake .#niri` when authorized.
  Reboot to load the previous generation.
- **Boot-menu rollback:** Open **NixOS generations** in Limine and select
  a known-good generation. Choose **Default** for normal startup or
  **recovery** for a console session.
- **Generation retention:** The T14 configuration lists up to ten generations in Limine. Verify that the known-good generation is available before deleting generations or collecting garbage.
- **Manual store optimization & GC (when authorized):**
  ```sh
  sudo nix-collect-garbage --delete-older-than 30d
  nix store optimise
  ```

---

## 3. Broken-Boot Live-USB Recovery

1. Open **NixOS generations** in Limine and select the last known-good
   generation. Choose **recovery** if you need a console.
2. If the installed system is unreachable, boot a NixOS live USB. Use
   `lsblk -o PATH,TYPE,FSTYPE,LABEL,SIZE,MOUNTPOINTS` to identify the
   installed system's partitions. Compare against the recorded
   [T14 storage inventory](../engineering/t14-hardware-discovery.md).
3. After authorization, mount the installed system. The commands below
   apply to the documented unencrypted T14 layout. Verify both device
   paths on the live system before running them.

   ```sh
   root_device=/dev/disk/by-label/root
   esp_device=/dev/nvme0n1p1
   sudo mount -o compress=zstd,noatime "$root_device" /mnt
   sudo mount -o subvol=nix,compress=zstd,noatime "$root_device" /mnt/nix
   sudo mount -o subvol=home,compress=zstd,noatime "$root_device" /mnt/home
   sudo mount -o fmask=0077,dmask=0077 "$esp_device" /mnt/boot
   sudo nixos-enter --root /mnt
   ```

4. Inside `nixos-enter`, enter the matching flake checkout. Run
   `nixos-rebuild boot --rollback --flake .#niri` if the previous generation
   is the known-good one. To rebuild a known-good revision, enter the
   checkout for that revision and run `nixos-rebuild boot --flake .#niri`.
5. Exit `nixos-enter`, unmount the installed system with
   `sudo umount -R /mnt`, and reboot.

For encrypted or differently partitioned storage, use the matching host
configuration and recovery procedure. [T14 NixOS host configuration](../../hosts/nixos/default.nix)

---

## 4. Personal Data Backup & Restore (`restic`)

NixOS generations do **not** back up mutable personal data (`Documents/`, SSH/GPG keys, browser profiles, KeePassXC databases, local project work).

- Exclude `/nix/store`, browser/build caches, and regenerable `library/mirror/` downloads.
- Verify a backup by restoring a known file to a fresh temporary directory
  and comparing its checksum. Restic is installed in the Home Manager
  profile. On a live USB without Restic, run `nix-shell -p restic` first.

Use the repository location and the exact file path shown by
`restic -r "$repository" ls latest`. Replace both example values.

```sh
repository=/path/to/restic-repository
sample=/home/your-login/Documents/known-file
restore_target=$(mktemp -d "${TMPDIR:-/tmp}/restic-restore-XXXXXX")
restic -r "$repository" restore latest --target "$restore_target" --include "$sample"
sha256sum "$restore_target$sample"
```

Compare the output with the expected checksum for that snapshot.
[Restic restore reference](https://restic.readthedocs.io/en/stable/050_restore.html#restoring-from-a-snapshot)

---

## 5. Recovery verification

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
