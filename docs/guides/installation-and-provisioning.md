# Install and activate the NixOS workstation

The `niri` and `nixos` flake outputs use the same x86-64 ThinkPad T14
Gen 2 profile. Review the [host configuration](../../hosts/nixos/default.nix)
and [hardware settings](../../hosts/nixos/hardware.nix) against the recorded
[hardware inventory](../engineering/t14-hardware-discovery.md) before applying it.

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

## Choose your login

Set `desktopUser` near the start of `outputs` in [flake.nix](../../flake.nix)
before building either workstation profile. For example, set
`desktopUser = "alex";` to use `alex` for both the NixOS account and its
Home Manager configuration. The checkout defaults to `gluppler`.

On an existing installation, use your current login to keep its account and
home directory. A different login declares a separate account. Move any data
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

4. After authorization, test the running system. Verify login, networking,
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

For a saved per-user display layout, create `~/.config/niri/outputs.kdl`.
Use the connector names from `niri msg outputs`. The stock Niri file includes
this path and reloads a valid edit. Without it, Niri chooses the output modes,
scales, and positions automatically. For example, with the internal panel at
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

Niri handles the internal panel's lid events. The ThinkPad profile keeps
the system awake while docked and suspends while undocked. Check close and reopen
while docked, display removal while closed, and lock and resume
undocked. Verify the keyboard menus on both outputs and test fractional
scaling with the internal 1920 × 1080 panel and an external display.
[Niri outputs](https://niri-wm.github.io/niri/Configuration:-Outputs.html) ·
[Niri optional includes](https://niri-wm.github.io/niri/Configuration:-Include.html#optional-includes) ·
[Niri lid events](https://github.com/niri-wm/niri/wiki/Configuration:-Switch-Events) ·
[logind lid policy](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html)

Test a dock's keyboard, pointer, storage, Ethernet, audio, and camera
as separate hotplug cases. If a live USB appears in Linux but is missing
from the **F12** boot menu through a hub, connect it directly and retry
with the built-in keyboard.
[Lenovo boot menu](https://download.lenovo.com/pccbbs/pubs/t14_p14s_t15_p15s_gen2/ug/html_en/en/Change_the_startup_sequence.html) ·
[Lenovo dock guidance](https://pcsupport.lenovo.com/au/en/products/laptops-and-netbooks/thinkpad-t-series-laptops/thinkpad-t14-gen-2-type-20w0-20w1/solutions/ht505794-thinkpad-usb-c-dock-troubleshooting-guide)

## Boot an attached live USB from the desktop

Open **電源** in the Pause Menu and highlight **USB 起動** to identify the
detected live media. Press Enter to open its boot confirmation. You can
also open the picker with `Super+Alt+U`. On the ThinkPad, the picker displays the attached live image when exactly one
USB storage device with a FAT boot partition is recognized. Confirm to
restart immediately into the USB's bootloader. The action uses normal
administrator authentication to check the USB's EFI startup file and
reboot through firmware. It keeps the usual NixOS boot order for
later starts. A pre-existing one-time boot is preserved.

If the firmware entry or the media layout is ambiguous, use the
ThinkPad's temporary **F12** boot menu. Retry with the USB connected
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
