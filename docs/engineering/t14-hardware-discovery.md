# ThinkPad T14 Gen 2 Hardware & Storage Discovery Record

**Date Observed:** 2026-12-05
**Source:** Owner read-only inspection on the installed ThinkPad T14 NixOS minimal system (raw UUIDs/PARTUUIDs omitted per `docs/guides/installation-and-provisioning.md` §1)

> [!CAUTION]
> **Do not deploy, touch `/boot`, or repartition `nvme0n1` without explicit owner authorization.** [hosts/nixos/default.nix](../../hosts/nixos/default.nix) has now been reconciled with the live hardware/storage layout (`phase-10f-t14-host-reconciliation`) per the owner's 2026-12-05 decisions (unencrypted Btrfs for now, re-encrypt with LUKS2 later, switch bootloader to Limine; Niri-only default flake targets `niri` / `nixos`).

## 1. Observed Live State (2026-12-05)

- **NixOS Release & Kernel Config:**
  - Generation 1: `NixOS Yarara 26.05.15439.9aa1957a9779`
  - `boot.kernelPackages = pkgs.linuxPackages_latest` (`Linux 7.3.6 x86_64 GNU/Linux`)
  - `system.stateVersion = "26.05"`
- **Firmware & Bootloader (`bootctl status`, `/etc/nixos/configuration.nix`):**
  - Firmware: `UEFI 2.70 (Lenovo 0.5904)`, `x64`, Secure Boot `disabled`, TPM2 `yes`, Measured UKI `no`
  - Bootloader: `systemd-boot 260.5` (`boot.loader.systemd-boot.enable = true`, `boot.loader.efi.canTouchEfiVariables = true`)
  - `/boot/EFI` directories: `BOOT`, `Linux`, `nixos`, `systemd`
  - **FreeBSD Clarification (Removed 2026-12-05):** `/boot/EFI` already had no FreeBSD files (`BOOT`, `Linux`, `nixos`, `systemd` only); the stale `FreeBSD` UEFI NVRAM boot entry (`Boot0000`) was removed by the owner via `efibootmgr` on `2026-12-05`, leaving both `/boot/EFI` and UEFI NVRAM clean of FreeBSD.
- **Memory (`awk '/^MemTotal:/ {print}' /proc/meminfo`):** `MemTotal: 16092328 kB` (~`15.35 GiB` usable / `16 GB` RAM; supersedes the earlier `24 GB` assumption)
- **Sleep / Power (`cat /sys/power/state /sys/power/mem_sleep`):**
  - `/sys/power/state`: `freeze mem disk`
  - `/sys/power/mem_sleep`: `s2idle [deep]`
- **Storage, Btrfs Subvolumes & Initrd Modules (`lsblk`, `/etc/nixos/hardware-configuration.nix`):**
  - `boot.initrd.availableKernelModules = [ "xhci_pci" "thunderbolt" "nvme" "usb_storage" "sd_mod" "sdhci_pci" ]`
  - Encryption: LUKS is **not** activated (`nvme0n1p2` is unencrypted Btrfs `LABEL=root`)

| Device / Mount | Type / Size | FSType | Options / Subvolume |
| :--- | :--- | :--- | :--- |
| `nvme0n1` | `disk` (`1.8T`) | — | — |
| `nvme0n1p1` -> `/boot` | `part` (`1G`) | `vfat` (`FAT32`, no label) | `fmask=0077`, `dmask=0077` (mounted by UUID) |
| `nvme0n1p2` -> `/` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | Top-level subvolume (no `subvol=` option, mounted by UUID) |
| `nvme0n1p2` -> `/home` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | `subvol=home` |
| `nvme0n1p2` -> `/nix` | `part` (`1.8T`) | `btrfs` (`LABEL=root`) | `subvol=nix` |
| `nvme0n1p3` -> `[SWAP]` | `part` (`16.9G`) | `swap` (`v1`, `LABEL=swap`) | `swapDevices` by UUID |

- **PCI Hardware & Bound Drivers (`/sys/bus/pci/devices/*/uevent`, Intel Tiger Lake-LP):**

| Subsystem | PCI ID | Bound Driver |
| :--- | :--- | :--- |
| GPU (Intel Iris Xe GT2) | `8086:9A49` | `i915` |
| Wi-Fi (Intel AX201 CNVi) | `8086:A0F0` | `iwlwifi` |
| Ethernet (`enp0s31f6`) | `8086:15FC` | `e1000e` |
| Audio (Intel Tiger Lake SOF) | `8086:A0C8` | `sof-audio-pci-intel-tgl` |
| NVMe Storage | `15B7:5030` | `nvme` |
| SD Card Reader | `17A0:9750` | `sdhci-pci` |
| Thunderbolt / USB4 | `8086:9A1B`, `8086:9A1D` | `thunderbolt` |
| USB xHCI Controllers | `8086:9A13`, `8086:A0ED` | `xhci_hcd` |
| Thermal | `8086:9A03` | `proc_thermal` |

## 2. Host Profile Reconciliation (`hosts/nixos/default.nix`)

| Setting | Observed on T14 | Reconciled `hosts/nixos/default.nix` (2026-12-05) |
| :--- | :--- | :--- |
| Root encryption | Unencrypted Btrfs (`LABEL=root`, LUKS not activated) | Unencrypted Btrfs now (LUKS2 deferred per owner) |
| Root & subvolumes | `/` (top-level), `/home` (`subvol=home`), `/nix` (`subvol=nix`) | `/dev/disk/by-label/root` with `/`, `subvol=home`, `subvol=nix` (`compress=zstd`, `noatime`) |
| `/boot` device | `nvme0n1p1` (FAT32, no label, `fmask=0077`, `dmask=0077`) | `/dev/nvme0n1p1` (`vfat`, `fmask=0077`, `dmask=0077`) |
| Swap partition | `nvme0n1p3` (`16.9G`, `LABEL=swap`) in `swapDevices` | `swapDevices = lib.mkDefault [ { device = "/dev/disk/by-label/swap"; } ]` |
| Bootloader | `systemd-boot 260.5` | `boot.loader.systemd-boot.enable = lib.mkDefault false` + `boot.loader.limine` (`efiSupport`, `maxGenerations = 10`) |
| Initrd modules | Includes `sdhci_pci` | `[ "xhci_pci" "thunderbolt" "nvme" "usb_storage" "sd_mod" "sdhci_pci" ]` |
| Kernel & State | `pkgs.linuxPackages_latest` (`7.3.6`), `stateVersion = "26.05"` | `boot.kernelPackages = lib.mkDefault pkgs.linuxPackages_latest`, `system.stateVersion = "26.05"`, plus `specialisation.recovery` |
| Flake outputs | Default dotfiles naming (no `t14` prefix; Niri-only) | `nixosConfigurations.niri` and `nixosConfigurations.nixos` |

## 3. Stale FreeBSD UEFI NVRAM Entry Cleanup (`Boot0000` — Completed 2026-12-05)

`/boot/EFI` already had no FreeBSD files (`BOOT`, `Linux`, `nixos`, `systemd` only), and on `2026-12-05` the owner removed the stale `FreeBSD` (`Boot0000`) UEFI NVRAM entry using `sudo` outside `nix-shell`:

```sh
sudo nix-shell -p efibootmgr --run "efibootmgr -v"
sudo nix-shell -p efibootmgr --run "efibootmgr -b 0000 -B"
```

## 4. Read-only SSH snapshot (2026-12-08)

The Intel ThinkPad T14 Gen 2 ran standalone NixOS minimal
`26.05.15439.9aa1957a9779` on Linux `7.3.6` for x86-64. The running
generation differed from the persistent boot default. The graphical
target was inactive. The dotfiles were still awaiting installation.

| Area | Observed |
| :--- | :--- |
| Compute | Core i5-1135G7, 4 cores and 8 threads, 15.35 GiB usable RAM. Intel Iris Xe bound to `i915`. |
| Display | The internal eDP panel advertises 1920 × 1080. External displays were disconnected. |
| Storage | 2 TB WD Black SN850X, unencrypted Btrfs with top-level root and separate home and Nix subvolumes, a 1 GiB FAT EFI partition, and 16.9 GiB of active swap. |
| Boot | UEFI, systemd-boot 260.5, Secure Boot disabled, TPM 2.0 present. |
| Network | Ethernet and SSH were active. Wi-Fi was disconnected. The running generation allowed password authentication. |
| Peripherals | Intel Bluetooth, SOF audio, the integrated camera, and a Goodix USB device enumerated. Fingerprint enrollment remains unverified. |
| Power | AC attached, `deep` sleep selected. The battery reported 43.27 Wh at full charge against a 50.50 Wh design capacity. |
| Thermal | The CPU package was about 36 °C. The `SEN4._TMP` ACPI method reported errors and its sensor read returned an I/O error. |
| System closure | 2,119,741,000 bytes in Nix archive size across 656 store paths. |

The earlier [one-minute AC baseline](resources.md#thinkpad-minimal-nixos-baseline)
records memory, CPU, and swap. A 1440p test requires an external display or
a VM. The internal panel needs a separate 1080p scaling check.

### ACPI thermal-zone error

The follow-up ran on BIOS N34ET71W (1.71) and Linux 7.3.6. The kernel
reported `AE_NOT_FOUND` while looking up the firmware ACPI symbol `DDNT`
from `SEN4._TMP`. It retried and disabled `thermal_zone6` about 235 seconds
into boot. That zone returned an I/O error. The CPU package sensor still
reported 36 °C, and the other sampled zones returned values. The error was
present on the minimal NixOS installation before these dotfiles were installed.

On 20 December, Linux 6.18.66 on the same firmware logged the same
missing symbol and disabled `SEN4`. It was `thermal_zone5` before
the reboot and `thermal_zone6` afterwards.
The journal identified a critical trip point on the disabled zone.
The CPU package sensor still returned a temperature. That reading
cannot establish whether the missing zone is safe to ignore.

Use the current boot journal to identify the disabled zone and check its
sensor name. On this boot the type was `SEN4`. An empty match on another
boot is inconclusive.

```sh
sudo journalctl --boot --dmesg --grep='DDNT|SEN4|thermal_zone[0-9]+' --no-pager
grep -H '^SEN4$' /sys/class/thermal/thermal_zone*/type
cat /sys/class/dmi/id/bios_version
```

The available evidence leaves the firmware repair unverified. This follow-up
made no firmware or kernel changes.

The full report and raw SSH results remain local in
`daily-driver-state/validation/thinkpad-system-snapshot-20261208T141813Z/`
under the shared Git directory.

## 5. Read-only live USB verification

The saved ThinkPad inspection identified an attached Kali Live USB with
an ISO filesystem and one FAT EFI partition. It found one matching Lenovo
USB firmware entry and no pending one-time boot. The released USB helper
identified the same media and partition in the saved block layout. The
saved live picker output confirms discovery of the firmware entry. On
14 December the owner booted the USB and returned to NixOS. The journal
recorded the request at 17:18:24 UTC and the NixOS start at 17:21:19.
`BootNext` was clear, `BootCurrent` pointed to Limine and `BootOrder`
was unchanged. [UEFI boot manager specification](https://uefi.org/specs/UEFI/2.11/03_Boot_Manager.html)

The original block layout and firmware entries stay local under
`daily-driver-state/validation/thinkpad-removable-boot/`. See the
[desktop live USB procedure](../guides/installation-and-provisioning.md#boot-an-attached-live-usb-from-the-desktop).

## 6. Installed workstation on 16 December 2026

A read-only SSH inspection found NixOS `27.05.20261201.c555305`, kernel
`6.18.66` on x86-64, Nix `2.35.6` and Niri `26.04`. The root-owned
`/etc/nixos-workstation/flake.lock` pinned the dotfiles at
`5a3a0dcf4d5cb6a9efcc3d2d145a09f37f1f0ab5`. The installed Command Menu
matched the file on `59ba9bab3` before the search and package changes.

NetworkManager, Bluetooth and the display manager were active.
`systemd-networkd` and `tailscaled` were inactive. The internal panel was
connected and the external connectors were disconnected. The USB inventory
included `27c6:6584`. Detection alone does not establish driver or passkey
support. No activation, boot change or interactive test took place.

## 7. Fingerprint reader and KeePassXC on 17 December 2026

The live ThinkPad reported Goodix USB ID `27c6:6584` on kernel `6.18.66`.
The [upstream list](https://fprint.freedesktop.org/supported-devices.html)
identifies the Goodix MOC reader. The pinned libfprint 1.94.100 hardware
database includes `usb:v27C6p6584*`. A direct enumeration as the desktop
user encountered USB access denied. This confirms a device match but leaves
operation through the privileged service unverified. USB permissions stayed
unchanged.

The running system had no fprintd unit or PAM fingerprint entries. Swaylock
linked against PAM. Polkit was active, yet `pkaction` did not list
`org.keepassxc.KeePassXC.unlockDatabase`. KeePassXC 2.8.0 had installed its
policy in the user's profile only. Its Firefox native messaging manifest
pointed to an existing proxy. This does not establish browser pairing.

The x86-64 system build links the original Quick Unlock policy into the
system profile and keeps the application in Home Manager. The policy
requires the active user's authentication. Decision 0017 D8 keeps
fingerprints out of Polkit. The desktop uses the password first for
Swaylock, then one bounded attempt with fprintd 1.94.5. The built PAM files
contain no other fingerprint entries. The consumer check also evaluates a
reader-disabled configuration and an explicit `sudo` opt-in.

Compared with the stock build at `abe508438`, `nix path-info -S` increased
from 13,926,004,168 to 13,959,262,664 bytes on this test build. The
libfprint output accounts for 30,109,104 bytes, including the upstream
installed tests. The system links only the KeePassXC policy. Moving the
whole application to the system profile cost a further 8,856,384
bytes. These figures measure archive size. Runtime memory remains unmeasured.

No activation, enrollment, verification scan, database unlock or passkey
operation was performed. The [local procedure](../guides/installation-and-provisioning.md#fingerprint-unlock-and-passkeys)
separates those checks from the Nix build.

## 8. Three displays and peripherals on 17 December 2026

With the lid open, the installed Niri 26.04 session reported three active
1920 × 1080 outputs at about 60 Hz. These are the observed connector names
and [logical positions](https://niri-wm.github.io/niri/Configuration%3A-Outputs.html)
on this ThinkPad. The installer leaves other machines free to choose their own.

| Connector | Scale | Logical size | Top left | Modes |
| --- | ---: | ---: | ---: | ---: |
| eDP-1 | 125% | 1536 × 864 | 0, 0 | 1 |
| DP-3 | 100% | 1920 × 1080 | 1536, 0 | 29 |
| HDMI-A-1 | 100% | 1920 × 1080 | 3456, 0 | 45 |

The 2,394-character output report included all three scales. In a private
directory, Niri accepted the generated configuration with an empty
`outputs.kdl` and again with this layout. Repeating the Home Manager
file creation step preserved the saved layout byte for byte.

The kernel exposed an external keyboard and mouse, a touchpad and a
pointing stick. ALSA listed three HDMI or DisplayPort audio devices.
The running logind configuration selects suspend on lid close and
ignore while docked. [Niri handles the internal screen](https://niri-wm.github.io/niri/Configuration%3A-Switch-Events.html#lid-close-lid-open).
[logind treats multiple connected displays as docked](https://github.com/systemd/systemd/blob/v262.2/man/logind.conf.xml#L226).
The [hands-on checks](../guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals)
still cover lid close, unplugging the dock, input, sound routing and resume.

### Hotplug, mixed-scale, last-output, and clamshell audit

Fixture and configuration checks against `config/niri/Adapter.qml`,
`config/niri/default.nix`, `modules/system/base.nix`, and
`dev/tests/test_compositor_niri.py` verified:

- **Hotplug and clamshell workspace migration:** when `eDP-1` disconnects or
  turns off and Niri migrates workspaces to an external monitor, queued
  `focusWorkspaceOn("eDP-1", ...)` actions drop before dispatch and
  `focusedOutput` / `activeWorkspaceOn` track the surviving output.
- **Last-output removal (`output: null`):** `config/niri/Adapter.qml` now
  guards `activeWorkspaceOn`, `workspaceOn`, `focusWorkspaceNamed`, and
  `gatherReady` against orphaned workspaces whose `output` is `null` or empty,
  preventing `activeWorkspaceOn(null)` collisions, stale queued workspace
  switches, and `gatherReady` reporting ready without an attached output, while
  `_activateWorkspace` preserves Niri `v26.04` `WorkspaceActivated` `Option`
  output equality.
- **Mixed 125%/100% scaling and clamshell fallback:** `config.kdl` keeps
  `outputs.kdl` optional with no hardcoded `output "eDP-1"` or `off` directives
  and no `switch-events` override suppressing Niri's automatic internal-panel
  lid handling; `logind` sets `HandleLidSwitch = "suspend"` and
  `HandleLidSwitchDocked = "ignore"`; `swayidle` keeps `before-sleep` lock
  unconditional; and `lockScreen` / `screenRecord` `jq` queries guard
  `current_mode != null` and empty/null outputs.
- At `59c22d36d`, removing the last screen could leave the launcher
  active and take focus again on reconnect. Shotlock's width expression
  could return −32 for a null screen at scale 1. The
  [shell now handles both cases](acceptance.md#losing-the-last-display).

### Docked lid and locked resume on 21 December 2026

The owner ran the [display checks](../guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals)
on the ThinkPad at `59c22d36d`. Niri 26.04 kept the same process
through both lid cycles. All active panels ran at 1920 × 1080 near
60 Hz. The table gives horizontal positions in logical pixels.
All top edges stayed at zero.

| State | Laptop at 125% | DisplayPort at 100% | HDMI at 100% |
| --- | ---: | ---: | ---: |
| Open, docked | 0 | 1536 | 3456 |
| Closed, docked | Off | 0 | 1920 |
| Reopened | 0 | 1536 | 3456 |
| Resumed, undocked | 0 | Disconnected | Disconnected |
| Dock reconnected | 0 | 1536 | 3456 |

With the lid closed, both external displays kept their own bar, dashboard
and wallpaper. The owner could use external input. On reopening, the
laptop had a new workspace. A single `Super+Alt+Left` from HDMI selected
DisplayPort. The next press selected the laptop. Niri's workspace events
confirmed both steps. The calendar opened on the laptop and, in a
separate check, on HDMI. Only the calendar requested exclusive keyboard
focus. Dismissing it removed both backdrops.

On the second lid close the owner disconnected the dock and both external
displays. At 01:56:43 Malaysia time the journal recorded the lock service
starting and the system suspending. At 01:57:19 the system resumed. The
kernel's successful suspend count rose from zero to one. The owner
confirmed the lock screen required unlocking.

The USB keyboard and mouse returned on reconnect. The speaker remained
the default at 56% and neither systemd manager reported a failed unit.
Switching playback to a monitor and removing just a monitor while
keeping the dock connected remain separate checks. The private records
are under `daily-driver-state/validation/codex-resume-20261220/dock-live`
in the Git common directory.

### Dock audio and network links on 21 December 2026

With both monitors attached, PipeWire listed four playback nodes. The
installed Pause menu offered all four. The card reported HDMI1 and HDMI2
available, HDMI3 disconnected and the built-in speaker's availability
unknown. Both displays advertised stereo LPCM. The speaker was the default.

The revised [output picker](../../config/quickshell/PauseMenu.qml) reads
[port availability](https://man.archlinux.org/man/pactl.1.en) only while
the output row is open. The picker waits for the first event from
`pactl subscribe` before asking for the list. In four private sessions
the ThinkPad's PipeWire Pulse server sent a client event on startup.
With an explicit server address and a separate runtime directory it
stayed silent. The picker runs `pactl info` once after 150 ms of silence
to generate a client event. Both [one-shot timers](https://doc.qt.io/qt-6/qml-qtqml-timer.html#repeat-prop)
stop on the first event. If none arrives in three seconds, press
`Enter` to retry.

The picker hides an output when all its ports report a
disconnect or a later report omits it while PipeWire still lists it.
An output that only PipeWire knows about stays available. A card change
or a new or removed output clears any pending choice before the next
report arrives. If a query times out, gives an invalid report or
loses the event listener, the picker clears the selection and asks for
a retry. A late reply from the old query cannot populate the new list.
Against the live graph, the built menu showed the two display outputs
and the speaker before and after reopening the row. The default stayed
unchanged.

In a separate private PipeWire session, removing and reconnecting a
test output required a fresh selection. Stopping the menu's event
listener and pressing `Enter` restored it without switching outputs.
The [handler tests](../../dev/tests/test_home_pause_menu.py) also cover
delayed PipeWire removals, a reconnect faster than the port query and
pressing `Enter` before the report arrives. Physical monitor playback
still needs a listening check.

This host kept NetworkManager. Both Ethernet and Wi-Fi were connected.
IPv4 and IPv6 default routes had metrics of 100 for Ethernet and 600
for Wi-Fi. Both route lookups selected Ethernet. The installed menu used
[`networkctl`](https://www.freedesktop.org/software/systemd/man/latest/networkctl.html)
and showed both interfaces as unmanaged. The new NetworkManager build
uses [`nmcli device status`](https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html)
and showed both links connected. The networkd profile keeps `networkctl`.
Bluetooth was powered with no paired device. Tailscale was inactive.
No test changed a connection or sent audio to the monitors.

The private records are under `daily-driver-state/validation/codex-resume-20261220/mon`
in the Git common directory.

### Intel graphics and shared defaults

At `ed6b011e7` the shared module and ThinkPad profile both requested
`intel-media-driver`. Nix listed that package twice and `vpl-gpu-rt`
once. The revised profile requests each package once. Both builds
resolved to the same two media packages and matched on all 103 file
and symlink entries in the graphics driver directory. Each system
closure contained 1,669 paths and measured 13,959,263,088 bytes with
`nix path-info -S`. The duplicate affected configuration, with no
measured storage saving from its removal.

## 9. Installed portable configuration on 20 December 2026

The inspected workstation lock moved from `d577ba172` to `4662da5f3`.
After the [normal boot](acceptance.md#limine-menu), NetworkManager
and systemd-resolved were active. Both Ethernet and Wi-Fi were up.
BlueZ, PipeWire, WirePlumber and the wlr portal were running. Tailscale
was installed and inactive. The Swaylock PAM file placed password
authentication before fingerprint authentication, with one fingerprint
attempt and a five-second timeout. Pairing, traffic over the VPN,
PAM unlock and passkeys still need interactive checks.

The installed system had the Intel iHD driver. The check found no
`libmfx-gen.so*` in `/run/opengl-driver/lib`. The unit manager had
no TLP, thermald or power-profiles-daemon units. The CPU reported
`intel_pstate`, `powersave` and `balance_performance`. The charge
thresholds read 0 and 100. These readings describe the portable
configuration. The [reference settings](../guides/installation-and-provisioning.md#thinkpad-t14-gen-2-intel-on-a-portable-install)
are optional.

The x86-64 Nix evaluation combined those settings with an Intel portable
configuration, NetworkManager, the sample login `alex` and a three-generation
boot menu. It resolved both media packages once each, enabled TLP and
thermald, and retained the selected network manager and login. This
was an evaluation only. The hardware observations are in
`readiness/read-only.log`, `readiness/power.log` and `audit1/boot-verified.log` under
`daily-driver-state/validation/codex-resume-20261220/` in the Git common directory.
