# Maintenance, Rollback and Recovery Guide

- **Status:** Draft operational runbook (awaiting Nix/Linux builder D5 and owner approval).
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
   nix build --no-link --print-out-paths .#nixosConfigurations.niri.config.system.build.toplevel
   nix store diff-closures /run/current-system <new-system-path>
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
  sudo nixos-rebuild switch --rollback
  ```
- **Boot-menu rollback:** Select a previous known-good NixOS generation in the bootloader (Limine, GRUB, or systemd-boot + lanzaboote per D2).
- **Generation retention:** Keep at least `10` bootable generations. Do not enable unattended automatic upgrades or aggressive garbage collection (`--delete-older-than`) without explicit approval.
- **Manual store optimization & GC (when authorized):**
  ```sh
  sudo nix-collect-garbage --delete-older-than 30d
  nix store optimise
  ```

---

## 3. Broken-Boot Live-USB Recovery

If a configuration fails to boot:

1. Select the last known-good generation in the bootloader first.
2. If the bootloader or initrd is broken, boot a NixOS live USB:
   ```sh
   sudo cryptsetup open /dev/<luks-part> cryptroot
   sudo mount /dev/mapper/cryptroot /mnt   # or mount Btrfs @root / @nix / @home subvolumes
   sudo mount /dev/<efi-part> /mnt/boot
   sudo nixos-enter --root /mnt
   ```
3. Inside `nixos-enter`, roll back or rebuild a known-good Git commit from the local clone (`nixos-rebuild boot --flake .#niri`), then exit, unmount, and reboot.

---

## 4. Personal Data Backup & Restore (`restic`)

NixOS generations do **not** back up mutable personal data (`Documents/`, SSH/GPG keys, browser profiles, KeePassXC databases, local project work).

- Exclude `/nix/store`, browser/build caches, and regenerable `library/mirror/` downloads.
- Verify backups periodically by restoring a sample directory to a temporary path (`restic restore latest --target /tmp/restore-check`) and checking file hashes.
