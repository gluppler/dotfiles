# Install and activate the NixOS workstation

For **any x86-64 NixOS laptop or desktop**, start with the
[workstation template](../../templates/workstation/) and the
[Adopt the desktop on minimal NixOS](#adopt-the-desktop-on-minimal-nixos)
procedure below. It uses your machine's own `hardware-configuration.nix`,
`login`, `hostName`, `systemStateVersion`, and optional `extraModules`
(Intel/AMD/NVIDIA drivers, `systemd-boot`/GRUB, or NetworkManager).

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

## 2. Storage, Encryption, Bootloader and Swap Evaluation

| Area | Options Under Evaluation | Notes & Criteria |
| --- | --- | --- |
| **Filesystem (D4)** | **Btrfs** (subvolumes, compression, `btrfs scrub`) vs **ext4** | Constitution §2 requires evaluating Btrfs; keep layout simple without unnecessary impermanence complexity. |
| **Encryption (D4)** | **LUKS2** full-disk encryption | Verify existing disk encryption state before provisioning; never store passphrases or keys in Git or `/nix/store`. |
| **Bootloader (D2)** | **Limine** vs **GRUB** (KH theme) vs **systemd-boot + lanzaboote** | Constitution §2 requires evaluating Limine compatibility with NixOS generations and theme assets. |
| **Swap & Hibernation (D4)** | `zramSwap` + optional swap file/partition | `16 GB` RAM (`MemTotal 16,092,328 kB` observed 2026-12-05) with `16.9G` persistent swap partition (`nvme0n1p3`, `LABEL=swap`) already present. |

---

## Adopt the desktop on minimal NixOS

The [README installer](../../README.md#install) runs this procedure with one
command: `sudo nix --extra-experimental-features 'nix-command flakes' run github:gluppler/dotfiles#install`.
Follow the steps below when you need LVM, LUKS or another setting the
installer does not detect.

Use this procedure on an installed x86-64 UEFI system with a working
administrator login, Nix 2.18 or newer, network access, and a mounted FAT
EFI system partition. The desktop uses Limine. Confirm the EFI mount (normally
`/boot`) and the partition's free space before changing the boot default.
A BIOS-only installation or one that needs signed Secure Boot binaries
requires its own boot configuration.

1. From a local root shell (`sudo -i` for a wheel user), enter a temporary
   shell with Git and flakes. This also works on a minimal system without a
   configured Nix channel. Keep this shell open through the test.

   ```sh
   export NIX_CONFIG='extra-experimental-features = nix-command flakes'
   packages=github:NixOS/nixpkgs/c555305170f8bdcc9d420912c04cdf3d6d61d08c
   nix shell "$packages#git" "$packages#efibootmgr" --command bash
   ```

2. Create a separate machine flake and copy the hardware file from the
   installed system. Start with a new directory. The original configuration
   under `/etc/nixos` remains available for recovery.

   ```sh
   nix flake new /etc/nixos-workstation --template github:gluppler/dotfiles#workstation
   cd /etc/nixos-workstation
   cp /etc/nixos/hardware-configuration.nix .
   grep 'system.stateVersion' /etc/nixos/configuration.nix
   lsblk --output NAME,TYPE,FSTYPE,MOUNTPOINTS
   efibootmgr -v
   nano flake.nix
   ```

   Replace both `throw "..."` expressions with quoted values. Set
   `systemStateVersion` to the installed `system.stateVersion`. Follow
   any imports in your existing configuration to find it. Set `login` to
   your normal account name, such as `"alex"`. A different name creates a
   separate account. If the account already uses Home Manager, set
   `homeStateVersion` to its existing `home.stateVersion`. A new home uses
   the workstation default of `24.11`. Keep both state versions on upgrades.

   Review the existing host configuration for settings stored outside
   the hardware file. For example, preserve additional initrd modules,
   LUKS or LVM options, other account declarations and
   an EFI mount other than `/boot`. To include those settings, set
   `hardwareModule = ./machine.nix;` and put them in a `machine.nix`
   module that imports `./hardware-configuration.nix`. Copy its
   non-secret imports into this directory. Keep passwords and key files
   outside the flake and Nix store. The desktop uses systemd-networkd and
   iwd. If your previous Wi-Fi manager holds the connection details, use
   Ethernet during the test or connect the wireless network with `iwctl`.

   For an existing account, run `getent passwd alex` and `id alex` with your login.
   Compare its UID, home and groups with the machine configuration.
   Preserve custom values such as `users.users.alex.home = "/srv/home/alex";`
   in `machine.nix`. The template keeps the NixOS LVM defaults. If a required
   volume uses LVM, verify both `services.lvm.enable` and
   `boot.initrd.services.lvm.enable` before rebooting. A successful
   temporary activation can reuse mappings opened by the previous boot.

   Check the firmware list and the EFI partition for another installation's
   `Limine` entry, `EFI/limine` or `limine/limine.conf`. The
   [pinned installer](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/li/limine-install-ng/src/efi.rs)
   can replace a matching entry even on another disk. If another system owns
   it, keep your existing bootloader configuration in `machine.nix` and
   set `boot.loader.limine.enable = false;` before building.

3. Pin the source, build the whole system and inspect its filesystem
   devices before activation. Keep this directory, including
   `flake.lock`, for later rebuilds. The desktop source, Nixpkgs,
   Quickshell and Home Manager are all pinned by the lock.

   ```sh
   nix flake lock
   nix eval --json .#nixosConfigurations.workstation.config.fileSystems --apply 'fs: builtins.mapAttrs (_: v: v.device) fs'
   nix eval --json .#nixosConfigurations.workstation.config.home-manager.users --apply 'users: builtins.mapAttrs (_: u: u.home.homeDirectory) users'
   nix eval --json .#nixosConfigurations.workstation.config --apply 'c: [ c.services.lvm.enable c.boot.initrd.services.lvm.enable ]'
   findmnt --real --output TARGET,SOURCE,FSTYPE
   nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel
   ```

4. Back up your home before the first activation. Use a separate test
   account to leave existing dotfiles in place. Even `test` starts
   [Home Manager](https://github.com/nix-community/home-manager/blob/782454e2b534532bf0dfbd23227cd9c98a7a7f28/nixos/default.nix#L66-L81).
   It can rename existing files with a `.hm-bak` suffix and install
   managed links. Check for older backups with that suffix first.

   When ready, activate temporarily. This can restart services. Keep the
   local root shell open and verify that a second text console accepts
   the desktop login. A newly declared account starts locked. After
   `test` creates it, run `passwd alex` in the root shell, substituting
   your chosen login. An existing account with a working password keeps it.
   Select Niri in the greeter and check the applications and networking.

   ```sh
   nixos-rebuild test --no-update-lock-file --flake .#workstation
   ```

5. After testing, set the system as the boot default. Future rebuilds use
   the same machine flake. To leave a temporary test, reboot into the
   previous boot default. Rebooting does not undo changes to the home
   directory. If you decline adoption, save any newer edits and restore
   the pre-test home from your backup. Compare it with the saved inventory
   to identify any links created during the test. A new file has no
   `.hm-bak` copy. Verify the restored home before collecting old Nix
   generations.

   ```sh
   nixos-rebuild switch --no-update-lock-file --flake /etc/nixos-workstation#workstation
   ```

[Nix flake references and locks](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html)
· [NixOS configuration and user accounts](https://nixos.org/manual/nixos/stable/)
· [Home Manager on NixOS](https://nix-community.github.io/home-manager/installation/nixos.html)
· [Home Manager state versions](https://nix-community.github.io/home-manager/usage/upgrading.html)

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
   menus and the scales on the internal 1080p panel and the external display.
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

Select Niri in the greeter. From a text login, run `niri-session`.
Open the Command Menu with `Super+Space` and the Pause Menu with
`Super+Escape`.

After a temporary `nixos-rebuild test`, reboot to return to the previous
boot default. If a deployed generation fails, select a known-good generation
in Limine or use the recovery specialisation for a text login. On a running
system, `sudo nixos-rebuild switch --rollback` returns to the prior system
generation. Restore personal files separately from a
[verified backup](maintenance-and-recovery.md#4-personal-data-backup--restore-restic).

## Stage local theme assets

The flake fetches Televo's approved Re:Collection workspace wallpaper,
glove pointer artwork, Fastfetch emblem, and Yazi icons at pinned
revisions. A locally staged wallpaper takes precedence over the default.
The Fastfetch emblem uses sixel in Foot.
[Kingdom Hearts Re:Collection](https://github.com/Televo/kingdom-hearts-recollection)
Use this optional step to add artwork and sounds from your own copy.
Place Televo's extracted `Kingdom Hearts ReCollection` directory inside
`kingdom-hearts/`. Run this command from your checkout as your desktop user.

```sh
kh-stage-assets "$PWD/kingdom-hearts"
```

Pass a wallpaper filename as the second argument to select it from
`Wallpapers/`. The helper copies available fonts, wallpaper, icons, and
menu sounds to your XDG data directory. Keep the local asset directory
outside Git and public binary caches.
