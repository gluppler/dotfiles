# Maintenance, Rollback and Recovery Guide

Physical recovery and configuration switches require explicit owner authorization.

---

## 1. Routine Flake Update & Verification Workflow

For systems installed via the [workstation template](../../templates/workstation/) or [one-command installer](../../README.md#install), update `/etc/nixos-workstation`:

```sh
cd /etc/nixos-workstation
sudo nix flake update
sudo nixos-rebuild test --no-update-lock-file --flake .#workstation
sudo nixos-rebuild switch --no-update-lock-file --flake .#workstation
```

This updates the desktop configuration and the built-in Journal (`Super+J`),
both of which are built from the revision pinned in `/etc/nixos-workstation/flake.lock`
rather than from a local clone.

The [offline reference library](../../library/README.md) (`library/`) is not
installed by Nix; its prebuilt HTML pages are committed in the repository. To
update the offline library, run `git pull` in your local checkout and reload the
page in LibreWolf—no `nixos-rebuild` is required.

For repository-checkout updates (`.#niri`), work on an isolated branch, never directly on `main` without validation:

1. Update lockfile inputs:
   ```sh
   nix flake update
   ```
2. Run deterministic project gates and flake evaluation:
   ```sh
   python3 -B tools/check_size.py --root . --mode working
   python3 -B tools/check_policy.py --root . --allow-missing-local-assets
   python3 -B -m unittest discover -s dev/tests -p "test_*.py"
   nix flake check --all-systems --no-build --no-write-lock-file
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
  sudo nixos-rebuild switch --rollback
  ```
- **Rollback for the next boot:** Run `sudo nixos-rebuild boot --rollback` when authorized, then reboot to load the previous generation.
- **Boot-menu rollback:** Open **NixOS generations** in Limine and select
  a known-good generation. Choose **Default** for normal startup or
  **recovery** for a console session.
- **Generation retention:** Limine lists up to ten generations (`maxGenerations = 10`). Verify that the known-good generation is available before deleting generations or collecting garbage.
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

4. Inside `nixos-enter`, enter your flake directory (`/etc/nixos-workstation` or the repository checkout). Run
   `nixos-rebuild boot --rollback` if the previous generation is the known-good one, or rebuild a known-good revision with `nixos-rebuild boot --no-update-lock-file --flake .#workstation` (or `.#niri`).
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

The ThinkPad recovery entry selects `multi-user.target` and disables
Plymouth and SDDM. Physical live-USB and firmware recovery still need
verification.
