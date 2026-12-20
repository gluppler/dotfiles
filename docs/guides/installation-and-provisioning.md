# Install and activate the NixOS workstation

For **any x86-64 UEFI NixOS laptop or desktop**, start with the
[one-command installer](../../README.md#install) (`sudo nix --extra-experimental-features 'nix-command flakes' run github:gluppler/dotfiles#install`) or the [workstation template](../../templates/workstation/).
See [Adopt the desktop on minimal NixOS](#adopt-the-desktop-on-minimal-nixos)
below when you need LVM, LUKS, dual-boot Limine checks, an existing Home Manager
setup, or custom hardware modules.

The repository's `niri` and `nixos` flake aliases are only a reference
profile for one ThinkPad T14 Gen 2 ([host configuration](../../hosts/nixos/default.nix),
[ThinkPad hardware settings](../../hosts/nixos/hardware.nix), and
[hardware inventory](../engineering/t14-hardware-discovery.md)).

> [!CAUTION]
> Never partition, format, encrypt, change boot entries, or activate NixOS configurations on physical machines without explicit human authorization.

---

## 1. Inspect the T14 (Installed NixOS Minimal or Live USB)

Because NixOS minimal is already installed on the ThinkPad T14, you can inspect
it directly from the installed system without booting a live USB. Run these
read-only checks on the T14 and compare them with the [ThinkPad hardware settings](../../hosts/nixos/hardware.nix)
(omitting serial numbers, MAC addresses, and raw disk UUIDs when recording
project evidence):

```sh
uname -srmo
lsblk -o NAME,TYPE,SIZE,FSTYPE,FSVER,LABEL,MOUNTPOINTS
for mountpoint in / /home /nix /boot; do
  findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS --mountpoint "$mountpoint"
done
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
`hosts/nixos/hardware.nix`. [Pinned NixOS configuration generator](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/installer/tools/nixos-generate-config.pl#L648)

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

## Adopt the desktop on minimal NixOS

For a standard minimal x86-64 UEFI NixOS install, run the
[README installer](../../README.md#install) (`sudo nix --extra-experimental-features 'nix-command flakes' run github:gluppler/dotfiles#install`) or follow **Install by hand** there.
Use the notes below when you need LVM, LUKS, existing Home Manager settings,
a non-`/boot` EFI mount, or dual-boot Limine checks. A BIOS-only installation
or one that needs signed Secure Boot binaries requires its own boot
configuration.

1. **Prerequisites and EFI inspection.** You need an installed x86-64 UEFI
   system with Nix 2.18 or newer, network access, and a mounted FAT EFI
   system partition (normally `/boot`). To inspect EFI entries manually with
   `efibootmgr` before switching (the Limine installer itself resolves
   `efibootmgr` from the Nix store), open a temporary shell:

   ```sh
   export NIX_CONFIG='extra-experimental-features = nix-command flakes'
   packages=github:NixOS/nixpkgs/c555305170f8bdcc9d420912c04cdf3d6d61d08c
   nix shell "$packages#efibootmgr" --command bash
   efibootmgr -v
   ```

2. **Dual-boot Limine check.** Inspect `efibootmgr -v` and the EFI partition
   for another installation's `Limine` entry, `EFI/limine` or
   `limine/limine.conf`. The
   [pinned installer](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/li/limine-install-ng/src/efi.rs)
   can replace a matching entry even on another disk. If another system owns
   it, keep your existing bootloader configuration in `machine.nix` and set
   `boot.loader.limine.enable = false;` before building.

3. **Carry over `/etc/nixos` settings (`machine.nix`).** Keep the
   [workstation directory lock](../../README.md#edit-an-installed-workstation)
   from before editing through the final rebuild. The manual installation
   steps already hold this lock. The installer and
   the [workstation template](../../templates/workstation/) keep
   `hardwareModule = ./hardware-configuration.nix;`. Add extra host settings
   in `/etc/nixos-workstation/machine.nix` and include it via
   `extraModules = [ ./machine.nix ];` in `flake.nix`:
   - **LUKS, LVM, initrd and EFI mount:** Preserve extra `boot.initrd`
     modules, LUKS options, or an EFI mount other than `/boot`. If a required
     volume uses LVM, verify both `services.lvm.enable` and
     `boot.initrd.services.lvm.enable` before rebooting (a temporary
     `nixos-rebuild test` can reuse mappings opened by the previous boot).
   - **Accounts and Home Manager:** Run `getent passwd alex` and `id alex` with your login to
     verify UID, home directory and groups. Preserve custom homes such as
     `users.users.alex.home = "/srv/home/alex";` and any other declared
     accounts in `machine.nix`, and keep passwords and key files outside Git
     and `/nix/store`. If the account already uses Home Manager, set
     `homeStateVersion` in `flake.nix` to its existing `home.stateVersion`
     (a new home uses `24.11`).
   - **Networking:** The desktop uses `systemd-networkd` and `iwd` unless you
     keep NetworkManager (`networking.networkmanager.enable = true;` and
     `networking.wireless.iwd.enable = false;`).

4. **Verify filesystems and home paths before activation.** Inside
   `/etc/nixos-workstation` after locking (`nix flake lock`), compare the
   evaluated targets against `findmnt --real`:

   ```sh
   nix eval --json .#nixosConfigurations.workstation.config.fileSystems --apply 'fs: builtins.mapAttrs (_: v: v.device) fs'
   nix eval --json .#nixosConfigurations.workstation.config.home-manager.users --apply 'users: builtins.mapAttrs (_: u: u.home.homeDirectory) users'
   nix eval --json .#nixosConfigurations.workstation.config --apply 'c: [ c.services.lvm.enable c.boot.initrd.services.lvm.enable ]'
   findmnt --real --output TARGET,SOURCE,FSTYPE
   ```

5. **Back up your home and know how to back out.** Even `nixos-rebuild test`
   starts [Home Manager](https://github.com/nix-community/home-manager/blob/782454e2b534532bf0dfbd23227cd9c98a7a7f28/nixos/default.nix#L66-L81),
   renaming clashing files with a `.hm-bak` suffix (check for older backups
   with that suffix first). Rebooting leaves a temporary `test` activation
   and returns to the previous boot default, but it does **not** undo home
   directory changes: if you decline adoption, restore your pre-test home
   from backup and remove any newly created links before collecting old Nix
   generations.

[Nix flake references and locks](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html)
· [NixOS configuration and user accounts](https://nixos.org/manual/nixos/stable/)
· [Home Manager on NixOS](https://nix-community.github.io/home-manager/installation/nixos.html)
· [Home Manager state versions](https://nix-community.github.io/home-manager/usage/upgrading.html)

## ThinkPad T14 Gen 2 Intel on a portable install

The installer carries over your disks and detects Intel microcode.
The [reference host](../../hosts/nixos/hardware.nix) also specifies
a kernel, disk paths, graphics and power settings. Keep your own
hardware configuration. To opt into just the media and power settings
on a matching T14, use the [locked editing session](../../README.md#edit-an-installed-workstation).

Use the two `CHARGE_THRESH` lines only for a main battery that supports
[charge thresholds](https://linrunner.de/tlp/settings/battery.html).
With both lines, charging starts below 75% when you plug in and stops at
80%. This reduces the charge available away from an outlet. Omit both
lines to leave charging policy alone. Check for
[conflicting power services](https://linrunner.de/tlp/faq/ppd.html)
and merge any settings that are already present.

In `machine.nix`, add `pkgs` to the argument list so it reads
`{ pkgs, ... }:`. Merge these settings inside the existing braces.
Keep the rest of the file, including the network and graphics settings
the installer detected.

```nix
  hardware.graphics.extraPackages = [ pkgs.vpl-gpu-rt ];
  services.thermald.enable = true;
  services.power-profiles-daemon.enable = false;
  services.tlp = {
    enable = true;
    settings = {
      CPU_SCALING_GOVERNOR_ON_AC = "powersave";
      CPU_SCALING_GOVERNOR_ON_BAT = "powersave";
      START_CHARGE_THRESH_BAT0 = 75;
      STOP_CHARGE_THRESH_BAT0 = 80;
    };
  };
```

After your [rebuild](../../README.md#rebuild-after-editing), verify
`systemctl status tlp thermald` and compare
[`tlp-stat -p` on AC and battery](../engineering/resources.md#thinkpad-power-policy).
Check the charge thresholds with `sudo tlp-stat -b`. These settings
do not repair the [SEN4 firmware error](../engineering/t14-hardware-discovery.md#acpi-thermal-zone-error).

## Choose your login

For the checked-in ThinkPad profile, set `desktopUser` near the start of `outputs` in [flake.nix](../../flake.nix)
before building either workstation profile. For example, set
`desktopUser = "alex";` to use `alex` for both the NixOS account and its
Home Manager configuration. The checkout defaults to `gluppler`.

On an existing installation, keep your login and preserve any custom home
directory in the host configuration. A different login declares a separate account. Move any data
you want to retain before changing an existing account name.

## Apply to an existing NixOS installation

1. Open a local checkout on x86-64 Linux with flakes enabled. Use the pinned
   `flake.lock`.
2. Compare the host settings with the read-only inventory above. Check the
   account, root device, Btrfs subvolumes, EFI mount, and swap device.
3. Build the host configuration without activating it.

   ```sh
   nix build --no-link --no-write-lock-file .#nixosConfigurations.niri.config.system.build.toplevel
   ```

4. After authorization, test the running system. For a new account, use
   a local root console to run `passwd LOGIN` after test activation.
   Verify login, networking,
   audio, and the desktop before making it the boot default.

   ```sh
   sudo nixos-rebuild test --flake .#niri
   ```

5. Once the authorized test passes, activate the configuration and update
   the boot default.

   ```sh
   sudo nixos-rebuild switch --flake .#niri
   ```

## Check displays, clamshell mode, and peripherals

Attach the external display and input devices before closing the lid.
Run `niri msg outputs` in the graphical session to see modes, scales,
and logical positions. Use logical widths when arranging displays. For
example, a 2560 × 1440 display at 125% has a logical width of 2048.

Home Manager creates `~/.config/niri/outputs.kdl` if it is missing and
preserves your edits on subsequent activations. Leave it empty for automatic
display modes, scales and positions. For a fixed layout, edit the file using
the connector names from `niri msg outputs`. Run `niri validate` to check
your settings. Niri reloads valid edits. With the internal panel at
1920 × 1080 and scale 1, this places a 125% external monitor to its right.

```kdl
output "eDP-1" {
    scale 1.0
    position x=0 y=0
}

output "DP-1" {
    scale 1.25
    position x=1920 y=0
}
```

Leave the internal panel enabled in `outputs.kdl`. Niri temporarily turns it
off when you close the lid with an external display attached. A saved
`off` setting can keep it dark even after you unplug the display.
If a dock changes connector names, use the monitor's unique make, model,
and serial string from `niri msg outputs` as its output name.

1. Focus each monitor with `Super+Alt` and an arrow key. Check the keyboard
   menus and scales on each panel. Each tap moves one display. If the laptop
   is at the far left of three displays, hold `Super+Alt` and tap `←` twice
   from the far right. Use `niri msg focused-output` to check the result.
   With a window focused, open the calendar with `Super+Shift+C`. Click a
   blank area on another display. The calendar should close and the
   original window should still have keyboard focus.
2. Close the lid. Confirm the external keyboard and pointer still work.
   Reopen the lid and check the panel's scale and position.
3. Save your work and unmount any dock storage before unplugging the dock.
   Close the lid again and disconnect the dock and all external displays.
   Expect suspend and a locked session on resume. Removing only the monitor
   can leave the laptop awake if the hardware still reports a dock.
4. Open the lid. Confirm the panel, keyboard, touchpad, and TrackPoint work.
   Reconnect the dock and check the saved layout and audio output again.

If a Thunderbolt dock provides a display but a PCIe device is missing,
read `/sys/bus/thunderbolt/devices/domain*/security`. For `user` or `secure`,
the device needs authorization. The optional
[NixOS Bolt module](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/services/hardware/bolt.nix)
provides `boltctl` when you set `services.hardware.bolt.enable = true;` in
your host configuration. With Bolt enabled, inspect `boltctl list` and
authorize only a device you recognize.
[Linux Thunderbolt security levels](https://docs.kernel.org/admin-guide/thunderbolt.html#security-levels-and-how-to-use-them) ·
[boltctl commands](https://gitlab.freedesktop.org/bolt/bolt/-/blob/0.9.8/docs/boltctl.1.txt) ·
[Niri outputs](https://niri-wm.github.io/niri/Configuration:-Outputs.html) ·
[Niri optional includes](https://niri-wm.github.io/niri/Configuration:-Include.html#optional-includes) ·
[Niri lid events](https://niri-wm.github.io/niri/Configuration:-Switch-Events.html) ·
[logind lid policy](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html)

Test a dock's keyboard, pointer, storage, Ethernet, audio, and camera
as separate hotplug cases. If a live USB appears in Linux but is missing
from the **F12** boot menu through a hub, connect it directly and retry
with the built-in keyboard.
[Lenovo boot menu](https://download.lenovo.com/pccbbs/pubs/t14_p14s_t15_p15s_gen2/ug/html_en/en/Change_the_startup_sequence.html) ·
[Lenovo dock guidance](https://pcsupport.lenovo.com/au/en/products/laptops-and-netbooks/thinkpad-t-series-laptops/thinkpad-t14-gen-2-type-20w0-20w1/solutions/ht505794-thinkpad-usb-c-dock-troubleshooting-guide)

## Open a data drive in Yazi

For an ordinary USB data drive, run
`lsblk -o NAME,PATH,TRAN,SIZE,FSTYPE,LABEL,MOUNTPOINTS` before and after
plugging it in. Match the new disk and its filesystem by size, type and
label. If it already has a mount point, open that directory in Yazi.
Leave system, swap, encrypted and RAID volumes alone.

For a trusted, unmounted data filesystem, replace `VOLUME` with its exact
device path. This requests a temporary mount and prints the directory.
`--fsck=no` keeps the mount command from starting a filesystem check.

```sh
sudo systemd-mount --automount=no --fsck=no --options=nosuid,nodev,noexec VOLUME
```

On FAT, add `--owner="$USER"` before `VOLUME` to write files as your login.
Linux filesystems retain their own permissions. Stop if the mount fails.

1. Open Yazi with `Super+Alt+2`. Press `g`, then `Space`, enter the
   directory and press `Enter`.
2. Press `w` to check pending copies. Once they finish, close documents
   on the drive and use `g`, then `h`, to leave the drive in every Yazi tab.
   Also leave it in any terminals.
3. Run `sudo systemd-mount --umount "MOUNTPOINT"` with the directory you
   opened. If it is busy, close any applications or shells still using
   the drive and retry. Run `lsblk` again. Confirm that every volume on
   the disk has an empty `MOUNTPOINTS` column before disconnecting it.

[Yazi keys](https://github.com/sxyazi/yazi/blob/v26.9.1/yazi-config/preset/keymap-default.toml) ·
[Block device columns](https://man7.org/linux/man-pages/man8/lsblk.8.html) ·
[Transient mounts](https://www.freedesktop.org/software/systemd/man/latest/systemd-mount.html)

## Boot an attached live USB from the desktop

Save your work and plug in one USB storage device. Open **電源** in Pause
and highlight **USB 起動**. If discovery fails, press Enter to scan again.
Check the live image label and drive model.
Press Enter to open the confirmation, or use `Super+Alt+U` to open the
picker directly. At the terminal prompt, Enter cancels. Type `y` and
authenticate to request an immediate firmware reboot. The USB image
supplies its own bootloader and menu.

The picker expects a hybrid ISO or UDF image with one FAT boot partition
and the recorded ThinkPad USB HDD entry. It checks the x86-64 EFI loader
header. Verify the image with its publisher before use. A changed attachment
or firmware record cancels the request. The picker creates a single
[`BootNext` selection](https://uefi.org/specs/UEFI/2.11/03_Boot_Manager.html#globally-defined-variables)
through [efivarfs](https://docs.kernel.org/filesystems/efivarfs.html).
It leaves an existing selection and the ordinary boot order alone.
Leave the drive connected until firmware takes over.

If the firmware entry or the media layout is ambiguous, use your machine's
temporary firmware boot menu (for example **F12** on ThinkPad). Because
`kh-boot-usb` (`Super+Alt+U`) matches a firmware entry titled `USB HDD` with the
ThinkPad USB device path, other machines stop safely and prompt you to use
their firmware boot menu. Retry with the USB connected
directly if the hub's preboot path is unavailable.
[Lenovo one-time boot menu](https://download.lenovo.com/pccbbs/pubs/t14_p14s_t15_p15s_gen2/ug/html_en/en/Change_the_startup_sequence.html)

## Install from a live USB

Use a UEFI-booted x86-64 NixOS installer with flakes enabled and a local
checkout. Confirm the mount points and devices against the actual host
profile before installing. The recorded ThinkPad layout is unencrypted Btrfs
with a FAT EFI partition. LUKS2 provisioning is deferred.

1. With owner authorization, mount the prepared target layout. The profile
   expects Btrfs root at `/mnt`, the `home` and `nix` subvolumes at
   `/mnt/home` and `/mnt/nix`, and the EFI partition at `/mnt/boot`.
   Verify the persistent swap device as well.
2. Inspect any hardware differences with
   `nixos-generate-config --show-hardware-config --no-filesystems --root /mnt`.
   For a different machine or disk layout, configure a matching host before
   using the installer. [Choose your login](#choose-your-login) before
   building the profile.
3. From the checkout, install the matching profile. Set the configured
   user's password interactively before rebooting. Replace `alex` below
   with the value of `desktopUser`.

   ```sh
   sudo nixos-install --flake .#niri
   sudo nixos-enter --root /mnt -c 'passwd alex'
   ```

See the [NixOS installation manual](https://nixos.org/manual/nixos/stable/#sec-installation)
for the generic live media procedure.

## First login and recovery

Select Niri in the greeter, or run `niri-session` from a text login. Open the
Command Menu with `Super+Space` and the Pause Menu with `Super+Escape`.

For updates, generation rollbacks, Limine recovery, and restoring personal files
with `restic`, see the
[Maintenance, Rollback and Recovery Guide](maintenance-and-recovery.md)
(and [Personal Data Backup & Restore](maintenance-and-recovery.md#4-personal-data-backup--restore-restic)).

## Fingerprint unlock and passkeys

The stock desktop uses the reader only at the lock screen. Swaylock checks
your password first. If that check fails, PAM allows one
fingerprint attempt for up to five seconds, then denies the request. A reader
that has no enrolled finger cannot unlock the session. Login, SSH, Polkit
and `sudo` keep their existing authentication methods.

After a rebuild, run these commands from a local terminal as your own user.
The first lists your enrolled fingers. Run the second only if you want to
enroll your right index finger. Follow the reader prompts, then verify it.

```sh
fprintd-list "$USER"
fprintd-enroll -f right-index-finger
fprintd-verify -f right-index-finger
```

Keep your password available. Lock the screen, check password unlock first,
then lock again. With the password field empty, press `Enter` and touch the
reader. If verification fails, use the password. The
[fprintd manual](https://man.archlinux.org/man/fprintd.1.en) lists other
fingers. If the service reports no device, check the USB ID against
[libfprint's list](https://fprint.freedesktop.org/supported-devices.html)
and check `journalctl -b -u fprintd`. The service starts on demand.

Use the [machine settings](../../README.md#edit-an-installed-workstation)
to change the default. Set `services.fprintd.enable = false;` to disable
the reader. On a machine where you deliberately want fingerprint
authorization for `sudo`, the individual opt-in is
`security.pam.services.sudo.fprintAuth = true;`. This lets a fingerprint
authorize privileged commands. Verify which request is waiting before
touching the sensor. Leave the global `services.fprintd.enablePam` off.
It also affects background requests, as explained in the
[NixOS module](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/services/security/fprintd.nix#L24-L37).

**KeePassXC Quick Unlock.** Press `Super+Alt+K` and unlock your database
with its full credentials first. [KeePassXC 2.8](https://github.com/keepassxreboot/keepassxc/releases/tag/2.8.0)
supports Quick Unlock through Polkit on Linux. Enable it in KeePassXC if
desired. Check for the registered action with
`pkaction --action-id org.keepassxc.KeePassXC.unlockDatabase --verbose`.
With the stock policy the active user's OS password can authorize a later
unlock. A fingerprint enrolled for Swaylock cannot approve Polkit requests.
Keep the full database credentials available for a fresh start.

**Passkeys in LibreWolf.** Enable Browser Integration in KeePassXC, pair
the official KeePassXC-Browser extension with the database, and turn on
**Enable Passkeys** in the extension. Follow the
[browser passkey guide](https://keepassxc.org/docs/KeePassXC_UserGuide#_browser_passkey_support)
and confirm requests inside KeePassXC. The browser and database handle
these requests separately from the lock screen. Enrolling a finger does
not turn this USB reader into a WebAuthn authenticator.

## Stage local theme assets

The flake fetches Televo's 18 Re:Collection workspace wallpapers,
glove pointer artwork, Fastfetch emblem, Yazi icons, and menu sounds at
pinned revisions. Open **Pause → Display → Wallpaper** to change the
desktop immediately. The lock screen, greeter and boot gallery keep their
own art. The picker writes an image name to
`${XDG_STATE_HOME:-$HOME/.local/state}/workstation/wallpaper`.
If the state file cannot be saved, the picker stays open for a retry.

Without a saved choice, the desktop uses your staged `active.jpg` if
present and the KH2FM title otherwise. To add a personal image while
signed in, put a JPEG at
`${XDG_DATA_HOME:-$HOME/.local/share}/backgrounds/kingdom-hearts/active.jpg`.
The picker also accepts a symlink at that path.

Reopen **Pause → Display → Wallpaper** and press `End` to preview
**Personal image**. Check the label before pressing `Enter`. If the file
is missing, `End` selects the last stock wallpaper instead. `Esc` leaves
the desktop unchanged. To replace or repair an image, reopen the picker
and apply it again. The picker leaves the original file untouched.
A missing or unreadable image at startup falls back to the title.

Run `fastfetch` in Foot or in an attached tmux session to see the same
SIXEL emblem. When terminals share a session, Foot shows the emblem
and a text-only terminal shows a placeholder. With the default tmux
window sizing, the most recent terminal sets the rows and columns.
A text-only terminal with a different font leaves the image spacing
to a graphics terminal. If several graphics terminals use different
font sizes, they share one cell grid. Smaller cells can shrink the
image. Fastfetch uses a character version when no attached graphics
client reports its cell dimensions.

After upgrading tmux, start a new server once
you have finished your existing sessions.
Running servers keep their previous image handling.
Use this optional step to add artwork and sounds from your own copy of
[Kingdom Hearts Re:Collection](https://github.com/Televo/kingdom-hearts-recollection).
Place Televo's extracted `Kingdom Hearts ReCollection` directory inside
`kingdom-hearts/`. Run this command from your checkout as your desktop user.

```sh
kh-stage-assets "$PWD/kingdom-hearts"
```

Pass a wallpaper filename as the second argument to select it from
`Wallpapers/`. The helper copies available fonts, wallpaper, icons, and
menu sounds to your XDG data directory. Keep the local asset directory
outside Git and public binary caches.
