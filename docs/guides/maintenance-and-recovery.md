# Maintenance, Rollback and Recovery Guide

Physical recovery and configuration switches require explicit owner authorization.

---

## 1. Routine Flake Update & Verification Workflow

On systems installed with the [workstation template](../../templates/workstation/)
or [one-command installer](../../README.md#install), open **Packages → Update**
from the Command Menu, select **Confirm update** and authenticate. You can also
run `kh-packages update` in a terminal. Both paths test the new system before
changing the boot default and keep the last distinct lock.
The stock generation policy can prune older generations during activation.
The lock backup preserves input versions only.

For manual changes, [lock the workstation directory](../../README.md#edit-an-installed-workstation)
before editing any file and keep it locked through the rebuild. The lock is
advisory. Independent editors and raw rebuild commands can ignore it.
The updater checks both locks and the installed configuration tree,
including nested modules. Keep symlinks and special files outside this
directory. They prevent automatic updates. Reconcile any manual edits
before publishing staged inputs.

For older releases without that command, take the same directory lock
before changing `/etc/nixos-workstation`. Check for a pending update first.

```sh
sudo flock -n /etc/nixos-workstation bash -eu -c '
  cd /etc/nixos-workstation
  test ! -e .update.pending
  test ! -L .update.pending
  nix flake update
  nixos-rebuild test --no-update-lock-file --flake .#workstation
  nixos-rebuild switch --no-update-lock-file --flake .#workstation
'
```

This updates the desktop and built-in Journal (`Super+J`) using the revision
in `/etc/nixos-workstation/flake.lock`.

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

### Interrupted launcher update

The updater builds in `/etc/nixos-workstation/.update.work`. It creates
the `.update.pending` link only after saving the recovery files and before
testing the built system. A failed test or switch leaves the link in place.
After a successful test the running system can differ from the boot profile.
The updater removes it after verifying the switch and publishing any changed
locks. An unchanged lock leaves `flake.lock.previous` intact.
If only `.update.work` remains after interruption, rerun `kh-packages update`.
It clears its own inactive files under the directory lock.

If `.update.pending` exists, choose **Packages → Restore → Confirm restore**.
Authenticate to restore the previous boot profile, running system and locks.
Restore checks the saved files and installed configuration before switching,
then rechecks them before publishing the locks. It requires a lock and backup
pair that the updater could have written. It only accepts the saved or
proposed system paths. It leaves a failed recovery pending.

Use the manual steps below if the saved state predates the widget, an edit
prevents restoration or you want to finish the interrupted switch instead.
Leave `.update.pending` in place while investigating.
These steps require the running installed system. If it cannot boot,
use the [live USB procedure](#3-broken-boot-live-usb-recovery) first.
The three [garbage collector roots](https://nix.dev/manual/nix/2.35/command-ref/nix-store/realise.html)
keep the proposed system, previous running system and previous boot profile
available even if activation prunes a generation.
Use an authorized root Bash shell. Hold the directory lock for the entire
recovery. Stop if `flock` fails.

```bash
set -eu
cd /etc/nixos-workstation
exec 9< .
flock -n 9
stage=$PWD/.update.pending
readlink -e "$stage/active.before" "$stage/profile.before"
readlink -e /run/current-system /nix/var/nix/profiles/system "$stage/system"
sha256sum flake.lock "$stage/original" "$stage/flake.lock"
```

The saved paths identify the previous running system and boot profile.
Compare them with the next three paths, in order, for the running system,
the profile and the proposed system. If files are missing, keep the
incomplete stage for inspection. Save any independent edits to either lock
before replacing anything. The `previous` snapshot holds the earlier backup.
An empty `no-previous` marker means there was no backup before the update.

If test activation failed, investigate the failure before attempting a
switch. To finish a switch, confirm the services are healthy and both system paths
resolve to the proposed system. If the switch was interrupted, first
repeat the authorized `nixos-rebuild switch --store-path "$stage/system"`
and verify the services again. In the same shell, publish the saved files.

```bash
candidate=$(readlink -e "$stage/system")
test "$(readlink -e /run/current-system)" = "$candidate"
test "$(readlink -e /nix/var/nix/profiles/system)" = "$candidate"
cp -p "$stage/original" "$stage/publish-lock"
cat "$stage/flake.lock" > "$stage/publish-lock"
sync "$stage/publish-lock"
mv -fT "$stage/publish-lock" flake.lock
sync .
comparison=0
cmp -s "$stage/original" flake.lock || comparison=$?
test "$comparison" -le 1
if test "$comparison" -eq 1; then
  cp -p "$stage/original" "$stage/publish-backup"
  sync "$stage/publish-backup"
  mv -fT "$stage/publish-backup" flake.lock.previous
  sync .
fi
```

To abandon the switch instead, restore the saved boot profile first.
If a different test system was running, restore that session too. Run
these commands only after confirming both saved paths are the ones you want.

```bash
nixos-rebuild switch --store-path "$stage/profile.before"
if [[ $(readlink -e "$stage/active.before") != $(readlink -e "$stage/profile.before") ]]; then
  nixos-rebuild test --store-path "$stage/active.before"
fi
test "$(readlink -e /run/current-system)" = "$(readlink -e "$stage/active.before")"
test "$(readlink -e /nix/var/nix/profiles/system)" = "$(readlink -e "$stage/profile.before")"
if test -f "$stage/previous"; then
  cp -p "$stage/previous" "$stage/publish-backup"
  sync "$stage/publish-backup"
  mv -fT "$stage/publish-backup" flake.lock.previous
else
  test -f "$stage/no-previous"
  if test -e flake.lock.previous; then
    cmp -s flake.lock.previous "$stage/original"
    unlink flake.lock.previous
  fi
fi
cp -p "$stage/original" "$stage/publish-lock"
sync "$stage/publish-lock"
mv -fT "$stage/publish-lock" flake.lock
sync .
```

After either recovery, verify the services, both system paths and the
installed lock. Archive any evidence you need privately outside the flake.
Under the same directory lock run `unlink .update.pending && sync .` and
exit the shell. The next update clears the inactive work directory and
releases its roots. Leave the marker in place if any check fails.

---

## 2. Rollback & Generation Management

The [stock policy](../../modules/system/generations.nix) keeps one
system generation. In Limine, open **NixOS generations** and choose
**Default** for normal startup or **recovery** for a console on the
same generation. To keep up to three versions, set
`workstation.keepGenerations = 3;` [before switching](../../README.md#edit-an-installed-workstation).
Increasing the count cannot restore a deleted generation.

For a template install, run `sudo -i` to open a root shell. Hold the
directory lock through recovery. If the lock fails, stop. If the
pending check fails, use [interrupted launcher update](#interrupted-launcher-update).

```sh
cd /etc/nixos-workstation || exit 1
exec 9< . || exit 1
flock -n 9 || exit 1
test ! -e .update.pending && test ! -L .update.pending || exit 1
```

For a direct repository install, use a root shell in that checkout and
replace `.#workstation` with `.#niri` in the commands below.

```sh
nixos-rebuild list-generations
```

**If only one generation exists, skip rollback.** From the console,
use the rebuild command in [step 6](#3-broken-boot-live-usb-recovery)
with a known-good copy of the complete flake. If the console is
unreachable, use the live USB procedure. Postpone garbage collection
until you have verified recovery.

If the generation immediately before the current one is known to work,
choose **one** command.

**Switch now and change the boot default**

```sh
nixos-rebuild switch --rollback --no-reexec --flake .#workstation
```

**Change the boot default and leave this session running**

```sh
nixos-rebuild boot --rollback --no-reexec --flake .#workstation
```

Both commands [use the previous system profile](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/ni/nixos-rebuild-ng/src/nixos_rebuild/services.py#L298-L318).
[`--no-reexec` and `--flake`](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/ni/nixos-rebuild-ng/src/nixos_rebuild/__init__.py#L348-L369)
keep the installed tool and avoid a legacy channel lookup.
Run `nixos-rebuild list-generations` again to check the selected
profile, then exit the root shell. After boot, verify the desktop and
services. Reconcile your flake with the working version before updating.

---

## 3. Broken-Boot Live-USB Recovery

1. Try **recovery** in Limine first. If another working generation is
   available, you can select it under **NixOS generations**.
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
   sudo mount -o compress=zstd,noatime "$root_device" /mnt &&
   sudo mount -o subvol=nix,compress=zstd,noatime "$root_device" /mnt/nix &&
   sudo mount -o subvol=home,compress=zstd,noatime "$root_device" /mnt/home &&
   sudo mount -o fmask=0077,dmask=0077 "$esp_device" /mnt/boot &&
   sudo nixos-enter --root /mnt
   ```

4. Inside `nixos-enter` you are already root. For a direct repository
   install, enter the checkout and go to step 6. For a template install,
   lock the directory and look for a pending update. Stop on any error.

   ```sh
   cd /etc/nixos-workstation || exit 1
   exec 9< . || exit 1
   flock -n 9 || exit 1
   if test -e .update.pending || test -L .update.pending; then
     echo 'Pending update. Follow step 5.'
   else
     echo 'No pending update. Go to step 6.'
   fi
   ```

5. **Pending update.** If `.update.pending` exists, even as a broken link,
   preserve it and `.update.work`. Verify the updater's link and saved
   boot profile under the lock.

   ```sh
   if test "$(readlink .update.pending)" = .update.work &&
      test ! -L .update.work && test -f .update.work/.kh-updater &&
      test -L .update.pending/profile.before &&
      readlink -e .update.pending/profile.before; then
     echo 'Verify the saved boot profile above.'
   else
     echo 'Saved profile unavailable. Use the backup in step 6.'
   fi
   ```

   If the path is missing or untrusted, skip to the **separate backup**
   in step 6. Only if you confirm that the printed path is a working
   system you trust in `/nix/store`, select it for the next boot.

   ```sh
   nixos-rebuild boot --store-path .update.pending/profile.before
   ```

   On success go directly to step 7.

6. **Choose a boot source.** Skip rollback if an update is pending.
   Otherwise check `nixos-rebuild list-generations`. If the previous
   generation is known to work, use the
   [boot rollback command](#2-rollback--generation-management) and
   go to step 7 on success.

   **Separate backup.** If no saved system is usable, get the
   owner's authorization to rebuild a
   trusted backup. It must include the matching machine settings,
   hardware module and lock file. Keep the original directory locked.
   Leave the installed files, pending marker and staged roots in place.
   Use a separate directory visible inside `nixos-enter`. Replace the
   example path below with that directory. For a direct repository
   backup use `#niri` instead of `#workstation`. Stop if you cannot
   verify the backup or obtain the pinned inputs.

   ```sh
   nixos-rebuild boot --no-update-lock-file --flake /root/known-good-workstation#workstation
   ```

7. Stop if a command failed. After a successful boot selection, exit
   `nixos-enter` and run `sudo umount -R /mnt`. Reboot only after the
   unmount succeeds. Verify the running system and services. Reconcile
   an intact [pending update](#interrupted-launcher-update) on the
   installed system. For a damaged stage, keep the marker and evidence
   for manual recovery. Leave updates and cleanup paused until the
   installed flake, active system and boot profile agree.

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
