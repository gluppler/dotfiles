# Kingdom Hearts · NixOS dotfiles

A keyboard-driven x86-64 desktop with [Niri](config/niri/),
[Quickshell](config/quickshell/) and Home Manager. Press `Super+Space` to
search installed apps, switch windows or [manage Nix packages](docs/guides/keyboard.md#packages).
The Pause Menu controls the system and the Journal opens in LibreWolf.

[Install](#install) · [Keyboard shortcuts](docs/guides/keyboard.md) ·
[Configuration](#configuration) · [Recovery](docs/guides/maintenance-and-recovery.md)

[![Yazi and Neovim tiled beside the system dashboard](docs/images/workspace-x86.png)](docs/images/workspace-x86.png)

Open an image to see the 3840 × 2160 splash or 2560 × 1440 desktop.
The desktop images show build `3b52d9d8d` in private sessions on a
ThinkPad T14 Gen 2 Intel. The same laptop rendered the Plymouth title.
The system defaults to English. Run `workstation-language ja` for the
Japanese desktop shown here. [Capture details](dev/README.md#desktop-captures)

<details>
<summary>Fastfetch</summary>

Run `fastfetch` in Foot or tmux. The memory reading includes the host
session and the capture tools.

[![Fastfetch in Foot with the Re:Collection emblem](docs/images/fastfetch-x86.png)](docs/images/fastfetch-x86.png)

</details>

<details>
<summary>Sign-in, boot splash, idle desktop and lock wallpaper</summary>

**Sign-in** · SDDM theme preview in English

[![SDDM sign-in screen with the user field selected](docs/images/sign-in-x86.png)](docs/images/sign-in-x86.png)

**Boot menu** · [Limine](docs/engineering/acceptance.md#limine-menu) uses a
3840×2160 backdrop. Firmware selects the display mode. Use the arrow keys
to select a boot entry and `Enter` to start it.

**Boot splash** · NixOS and Re:Collection cards fade into credits, two
pencil passes and this title. [Plymouth](docs/engineering/acceptance.md#plymouth-launch)
rendered the frame below. The boot menu, splash and sign-in screen also
passed a [visual check on the ThinkPad](docs/engineering/acceptance.md#limine-menu).

[![Plymouth title with a silver heart and crown on the left and a painted illustration on the right](docs/images/splash-x86.png)](docs/images/splash-x86.png)

For a still title set `workstation.khBoot.enableIllustrationReveal = false;`.
For the rotating gallery and progress marker set `workstation.khBoot.splashStyle = "gallery";`.

**Idle desktop**

[![Desktop with floating workspace, clock and status islands beside the system dashboard](docs/images/idle-x86.png)](docs/images/idle-x86.png)

**Lock screen** · `Super+Alt+L`

[![Lock screen with a gold heart crest, clock ring and lock badge over the Title wallpaper](docs/images/lock-x86.png)](docs/images/lock-x86.png)

**Lock wallpaper** · Pause → Display → Wallpaper

Press `T` or click **Lock screen**, browse the 18 stock images and press
`Enter`. Your choice appears the next time you lock. The desktop keeps
its own wallpaper. Press `Home` then `Enter` to restore the Title image.

[![Lock wallpaper picker previewing the second image, KH2FM Box Art](docs/images/wallpaper-x86.png)](docs/images/wallpaper-x86.png)

</details>

<details>
<summary>Yazi, Command Menu and Nixpkgs</summary>

**Yazi · `Super+Alt+2`**

[![Yazi showing Re:Collection icons and a source preview](docs/images/yazi-x86.png)](docs/images/yazi-x86.png)

**Command Menu · `Super+Space`**

[![Command Menu open over the tiled workspace](docs/images/command-menu-x86.png)](docs/images/command-menu-x86.png)

**Nixpkgs** · Type `nix` in the Command Menu and press `Enter`.

Choose **Search** or **Install** and type a name. Press `Tab` to preview
the highlighted package. Use `↑` and `↓` to compare results, or hold
`Shift` with either arrow to scroll the description. **Search** leaves
your profile unchanged. **Install** asks for `y` before adding anything.
[Package shortcuts](docs/guides/keyboard.md#packages)

[![Nixpkgs search with GNU Hello selected and its version, command, license, homepage and description on the right](docs/images/packages-x86.png)](docs/images/packages-x86.png)

</details>

<details>
<summary>Pause Menu, dashboard and media player</summary>

**Pause Menu · `Super+Escape` → `8`**

Press `Super+Shift+I` to choose which cards to keep. They stack from the
top in their usual order. `Super+I` hides and restores the panel without
losing the selection.

[![Pause Menu showing the dashboard visibility controls](docs/images/pause-x86.png)](docs/images/pause-x86.png)

**Media only** · Start a track to see its cover and the live spectrum at
the top right. The test track “島の音楽 · Islands” has an embedded Destiny
Islands cover. A music note appears when no local cover is available.
Reduced motion keeps the cover and hides the bars. Choose **Show all**
to return to compact controls beside the gauges.

[![Media only with the Destiny Islands cover, spectrum and playback controls at the top of the dashboard](docs/images/media-x86.png)](docs/images/media-x86.png)

</details>

<details>
<summary>LibreWolf, Journal and web search</summary>

**Journal · `Super+J`**

[![The offline Journal open in LibreWolf](docs/images/librewolf-x86.png)](docs/images/librewolf-x86.png)

**Web search · `Ctrl+L` in LibreWolf**

[![LibreWolf offering a DuckDuckGo No-AI search from the address bar](docs/images/web-search-x86.png)](docs/images/web-search-x86.png)

</details>

<details>
<summary>Floating islands, calendar and Destiny Islands artwork</summary>

Click the clock or press `Super+Shift+C` to open the calendar. Use the
arrow keys to move between dates and `Home` to return to today.
The two `imv` windows show optional [Re:Collection](https://github.com/Televo/kingdom-hearts-recollection)
artwork by Televo. This view uses `Super+Home` to refocus the first
window and `c` to center the image. [Use your own copy](docs/guides/installation-and-provisioning.md#stage-local-theme-assets)
to open the same illustrations.

[![Calendar below the clock island over Destiny Islands and Paopu Fruit in two tiled imv windows](docs/images/islands-x86.png)](docs/images/islands-x86.png)

</details>

<details>
<summary>World switcher and arrival banner</summary>

Press `Super+Shift+W` or click `世界` on the top-left island to open the interactive world switcher (`世界選択`), showing each active workspace, its world label and open windows.
Switching workspaces also displays a brief non-blocking arrival banner below the floating islands.

[![Interactive world switcher popup below the floating islands showing active worlds and open windows](docs/images/world-travel-x86.png)](docs/images/world-travel-x86.png)

</details>

<details>
<summary>Notifications and inbox</summary>

An example notification appears below the status island. The bar shows
how much time remains. Critical notices stay visible until dismissed.
Press `Super+N` to open the notification inbox and `Super+Shift+N` to toggle Do Not Disturb.

[![Live Kingdom Hearts notification banner below the top-right status island](docs/images/notifications-x86.png)](docs/images/notifications-x86.png)

</details>

## Install

Start from a minimal x86-64 UEFI NixOS install: no Git, no flakes and no
desktop. You need a `wheel` account, and an Ethernet cable or a Wi-Fi
connection your installed NixOS already uses. Back up your home directory.
The installer leaves your files in `/etc/nixos` in place. By default,
switching keeps one system generation. If you want older versions in the
boot menu, set [`workstation.keepGenerations`](#hardware-options-extramodules)
before switching.

Log in to your own account on the text console and run the installer:

```sh
sudo nix --extra-experimental-features 'nix-command flakes' run github:gluppler/dotfiles#install
```

Press `Enter` to accept a displayed default. Closing input at a
confirmation declines that step. Starting the desktop and changing the
boot default are [separate steps](https://nixos.org/manual/nixos/stable/#sec-changing-config).

1. It checks that the machine runs x86-64 NixOS in UEFI mode.
2. It sets up the desktop for the account that ran `sudo`, and keeps that
   account's home directory and password. It never creates an account. From
   a root shell, it uses the only regular account and stops if there are
   several. Other accounts that `/etc/nixos` declares are kept, with their
   home directories and `wheel` membership. Without this, NixOS would remove
   them when the new configuration starts. It asks for the host name, with
   the current one as the default, and for the desktop language, English
   (`en`, the default) or Japanese (`ja`). It reads the NixOS state version
   and `time.timeZone` from `/etc/nixos/configuration.nix`. If no time zone
   is set there, it keeps the system's current zone unless that zone is UTC.
3. It detects your hardware. Intel and AMD CPUs get microcode updates. If
   NetworkManager runs now, the desktop keeps it, so your connection stays
   up. An NVIDIA GPU gets a warning instead of drivers, because NVIDIA is
   untested. It asks whether to allow SSH logins on this network, and the
   default is no. If `sshd` runs now, it warns that the desktop turns SSH off
   unless you answer yes.
4. It shows a summary. Press `Enter` to create `/etc/nixos-workstation`
   from the [workstation template](templates/workstation/) with your
   `hardware-configuration.nix` and a `machine.nix` for the detected
   settings. Type `n` to stop before creating the directory. The installer
   leaves the partition layout alone.
5. It records the desktop revision and its inputs in `flake.lock`, builds
   the system and starts it with `nixos-rebuild test`. The first build
   downloads several gigabytes. Home Manager renames clashing files in your
   home with a `.hm-bak` suffix.
6. It asks for a password only if your account has none the greeter can
   check, such as an account that only signs in with an SSH key.
7. It asks whether to make the desktop the boot default. Before you answer,
   check that a second console (`Ctrl+Alt+F2`) accepts your login, then sign
   in at the greeter and choose Niri. Type `y` or `yes` and press `Enter` to
   run `nixos-rebuild switch`, which sets up Limine on a fresh installation.
   Press `Enter` alone to keep the current boot default. Rebooting restores
   that system. Changes to home files and passwords persist.

If the desktop does not keep NetworkManager, it uses `iwd`. Reconnect Wi-Fi
with `Super+Alt+W`. Run the same command again to resume after an
interrupted build. It asks before building and testing the saved
configuration in `/etc/nixos-workstation` and reuses its existing lock file.
You still decide separately whether to change the boot default.

The desktop builds from the GitHub revision pinned in
`/etc/nixos-workstation/flake.lock`. To update, press `Super+Space`, type
`nix`, press `Enter`, then choose **Update** and **Confirm update**.
Authenticate in the system dialog. The desktop builds, tests and switches
to the new system. Press `Super+N` to see progress. You decide when to reboot.
If activation stops midway, use **Packages → Restore** to return to the
saved system.
The terminal command `kh-packages update` runs the same update.
For older installs or an interrupted update, follow the
[maintenance guide](docs/guides/maintenance-and-recovery.md).

The [offline library](library/README.md) is not part of the system. Its pages
are prebuilt and committed, so `git pull` in a clone updates it without a
rebuild.

The x86-64 desktop builds and runs on an Intel ThinkPad T14 Gen 2.
Nix checks evaluate an AMD profile with `systemd-boot` and NetworkManager.
NVIDIA configurations remain untested.

<details>
<summary>Install by hand</summary>

These steps build the same desktop without the installer. They do not
detect hardware, keep other accounts or offer SSH. Add those yourself with
the **Hardware options** below.

1. **Open a root shell with flakes.** Log in on the text console and run
   `sudo -i`. The command below enables flakes for this shell only. Keep
   this shell open until step 6.

   ```sh
   export NIX_CONFIG='extra-experimental-features = nix-command flakes'
   ```

2. **Create your machine configuration.** This downloads the
   [workstation template](templates/workstation/) into a new directory and
   copies your hardware settings. You can use the original files in
   `/etc/nixos` to rebuild your previous configuration.

   ```sh
   nix flake new /etc/nixos-workstation --template github:gluppler/dotfiles#workstation || exit 1
   cd /etc/nixos-workstation || exit 1
   exec 9< .
   flock -n 9 || exit 1
   test ! -e .update.pending && test ! -L .update.pending || exit 1
   cp /etc/nixos/hardware-configuration.nix .
   grep stateVersion /etc/nixos/configuration.nix
   ```

   This shell holds the installer lock until you close it. If it exits,
   check for an installer or a [pending update](docs/guides/maintenance-and-recovery.md#interrupted-launcher-update)
   before continuing.

3. **Fill in the two required values.** Run `nano flake.nix` and replace
   both `throw "..."` lines with quoted values:
   - `systemStateVersion`: the version the `grep` printed, such as `"24.11"`.
   - `login`: your existing username, such as `"alex"`.

   Optionally adjust:
   - `hostName`: defaults to `"workstation"`.
   - `extraModules`: add hardware drivers, keep `systemd-boot` or GRUB, or
     keep NetworkManager (see **Hardware options** below).

   If `/etc/nixos/configuration.nix` holds disk encryption, extra boot
   modules or other accounts, carry them over with a `machine.nix` file as the
   [installation guide](docs/guides/installation-and-provisioning.md#adopt-the-desktop-on-minimal-nixos)
   describes.

4. **Build without changing anything.** This pins every input in
   `flake.lock` and builds the whole system. Keep the directory and its lock
   file for later rebuilds.

   ```sh
   nix flake lock
   nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel
   ```

5. **Try it.** `test` activates the desktop until the next reboot and does not
   change the boot default. Home Manager renames clashing files in your home
   with a `.hm-bak` suffix.

   ```sh
   nixos-rebuild test --no-update-lock-file --flake .#workstation
   ```

   If your account has no password, such as one that only signs in with an
   SSH key, set one with `passwd alex` using your login. Keep the root shell
   open, check that a second console (`Ctrl+Alt+F2`) accepts your login, then
   sign in at the graphical greeter and choose Niri. By default the desktop uses
   `iwd` instead of NetworkManager, so Wi-Fi drops until you reconnect it with
   `Super+Alt+W` (`iwctl`). If you keep NetworkManager in `extraModules`,
   `Super+Alt+W` opens `nmtui` instead.

6. **Keep it.** Make the desktop the boot default. To back out instead,
   reboot without running this.

   ```sh
   nixos-rebuild switch --no-update-lock-file --flake /etc/nixos-workstation#workstation
   exit
   ```

</details>

### Edit an installed workstation

Keep a single root shell open while editing and rebuilding. The installer
and the launcher use the same directory lock. If it is busy, let the other
operation finish. If an update is pending, follow the
[recovery guide](docs/guides/maintenance-and-recovery.md#interrupted-launcher-update).

```sh
sudo -i
cd /etc/nixos-workstation || exit 1
exec 9< .
flock -n 9 || exit 1
test ! -e .update.pending && test ! -L .update.pending || exit 1
nano machine.nix
```

Manual installations can edit `flake.nix` in this shell if they have no
`machine.nix`. Keep the lock through the [rebuild](#rebuild-after-editing).
Close the shell to release it if you decide to cancel.

### Hardware options (`extraModules`)

Use the [locked editing session](#edit-an-installed-workstation) to add
machine-specific NixOS settings to `/etc/nixos-workstation/machine.nix`. The
installer already sets CPU microcode and keeps a running NetworkManager. If
you installed by hand, add them to `extraModules` in
`/etc/nixos-workstation/flake.nix`, for example as an inline module
`{ pkgs, ... }: { ... }`.

In a generated `machine.nix`, change the first line to `{ pkgs, ... }:`
before using a package such as `pkgs.vpl-gpu-rt`. The
[T14 Gen 2 Intel example](docs/guides/installation-and-provisioning.md#thinkpad-t14-gen-2-intel-on-a-portable-install)
shows how to use the reference media and power settings while keeping your
own disk layout.

- **Intel video** — The ThinkPad profile includes the [Intel VA-API driver](https://wiki.nixos.org/wiki/Accelerated_Video_Playback)
  and oneVPL runtime. On other machines the driver defaults to the Intel
  microcode setting. Use `workstation.intelMedia.enable = true;` or `false`
  to select it independently. If you used the previous example, remove
  `intel-media-driver` from `hardware.graphics.extraPackages` when the option
  is enabled. For a portable installation on the same Intel hardware, add
  `hardware.graphics.extraPackages = [ pkgs.vpl-gpu-rt ];` for oneVPL.
- **Intel CPU** — For manual installs, set
  `hardware.cpu.intel.updateMicrocode = true;`. To enable thermal management,
  use `services.thermald.enable = true;`.
- **AMD CPU / GPU (eval-checked):** `hardware.cpu.amd.updateMicrocode = true;`
  (`amdgpu` VA-API is included by `hardware.graphics.enable = true`)
- **NVIDIA GPU (untested):** `nixpkgs.config.allowUnfree = true;` (or
  `nixpkgs.config.allowUnfreePredicate`),
  `services.xserver.videoDrivers = [ "nvidia" ];`,
  `hardware.nvidia = { modesetting.enable = true; open = true; };`
  (`open = true` requires Turing / RTX 20 / GTX 16 or newer; use `open = false` on older GPUs)
- **Keep `systemd-boot` (or GRUB):** `boot.loader.limine.enable = false; boot.loader.systemd-boot.enable = true;`
- **Keep NetworkManager:** `networking.networkmanager.enable = true; networking.wireless.iwd.enable = false;`
- **Allow SSH logins:** `services.openssh.enable = true;` (the desktop keeps SSH off otherwise)
- **Keep older generations.** To keep up to three, decline the final switch,
  add `workstation.keepGenerations = 3;` in the [locked editing session](#edit-an-installed-workstation)
  and [rebuild](#rebuild-after-editing). The stock recovery entry starts a
  console on the same generation. [Rollback](docs/guides/maintenance-and-recovery.md#2-rollback--generation-management)
  requires a retained older generation.
- **Splash without boot text:** load the GPU driver in the initrd, for example `boot.initrd.kernelModules = [ "i915" ];` (Intel; `"xe"` on newer Intel, `"amdgpu"` on AMD). `lspci -k` names the driver in use. The installer adds this line when it finds one of these drivers. Without it, the splash starts on the firmware framebuffer and boot text can show when the real driver takes over the screen.

### Install more packages

Press `Super+Space`, type `nix` and press `Enter`. Choose **Install**, type
`ripgrep` and press `Tab` to read its description, command, license and
homepage. Move through the results to compare packages. Press `Enter` to
review your choice, then `y` to add it to your account. Press `Esc` in the
list to cancel. [Search](docs/guides/keyboard.md#packages) lets you browse
without an install prompt.

Find a package's attribute name with `nix search nixpkgs <name>` or on
[search.nixos.org](https://search.nixos.org/packages). The name you need is
the part after `legacyPackages.x86_64-linux.`, such as `ripgrep`.

To try a program once without installing it, run it from a temporary shell.
It disappears when you close the shell:

```sh
nix shell nixpkgs#ripgrep
nix run nixpkgs#cowsay -- hello
```

To install a program for every account, [take the editing lock](#edit-an-installed-workstation) and list it in
`/etc/nixos-workstation/machine.nix`. Change the first line to `{ pkgs, ... }:`
so the file can name packages:

```nix
{ pkgs, ... }:
{
  # ...the settings the installer wrote...
  environment.systemPackages = with pkgs; [ ripgrep gimp ];
}
```

To install it for one account only, use Home Manager in the same file and
replace `gluppler` with your login:

```nix
  home-manager.users.gluppler.home.packages = with pkgs; [ ripgrep gimp ];
```

Remove a package by deleting it from the list and rebuilding.

### Rebuild after editing

In the same locked root shell, rebuild with the Nixpkgs revision in
`flake.lock`. Exit the shell after the rebuild succeeds.

```sh
nixos-rebuild switch --no-update-lock-file --flake .#workstation && exit
```

For compilers
and libraries that belong to one project, prefer a
[development shell](docs/guides/development.md) over a global install.
Unfree packages such as Steam or Discord also need
`nixpkgs.config.allowUnfree = true;` in `machine.nix`.

### Time zone and language

The desktop reads `/etc/nixos-workstation`, not `/etc/nixos/configuration.nix`,
so set both in `machine.nix` and rebuild. Without `time.timeZone` the clock
shows UTC:

```nix
  time.timeZone = "Asia/Kuala_Lumpur";
  workstation.language = "en";   # or "ja"
```

`workstation.language` sets the system locale, the sign-in screen and each
account's default. Each account can switch the desktop between English and
Japanese at any time from **Pause → Display → Language** or with
`workstation-language toggle`. The shell, lock screen and Journal switch at
once. Other apps pick up the new language at the next sign-in.

The [installation guide](docs/guides/installation-and-provisioning.md#adopt-the-desktop-on-minimal-nixos)
covers LVM, LUKS, existing Home Manager setups, dual-boot Limine entries and
restoring a backup. For a blank disk, start with the
[live USB guide](docs/guides/installation-and-provisioning.md#install-from-a-live-usb).
The flake's own `niri` and `nixos` aliases target the maintainer's
[ThinkPad T14 Gen 2 reference profile](hosts/nixos/hardware.nix); use them
only on [that machine](docs/guides/installation-and-provisioning.md#apply-to-an-existing-nixos-installation).

For a fingerprint reader or KeePassXC, see
[fingerprint unlock and passkeys](docs/guides/installation-and-provisioning.md#fingerprint-unlock-and-passkeys).
Enrollment stays local to each machine. Signing in still uses your password.

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Super+Space` | Type an app name or `nix` in the Command Menu. Choose with `↑` or `↓`, press `Enter` to open or `Esc` to cancel. |
| `Super+Esc` / `Super+F1` | Open Pause / show the Key Map. |
| `Super+Esc` → `5` → Wallpaper | `T` switches between Desktop and Lock screen. Browse with arrows or the wheel. `Enter` applies and `Esc` cancels. |
| `Super+I` / `Super+Shift+I` | Hide or restore the dashboard / choose which sections appear. |
| `Super+Shift+C` / `Super+Shift+W` | Open the calendar / switch worlds. |
| `Super+Enter` | Start foot with Zsh. |
| `Super+Alt+2` / `Super+Alt+3` | Open Yazi / LibreWolf. |
| `Super+Alt+E` / `Super+Alt+T` | Open Neovim / attach to tmux. |
| `Super+J` | Search the offline Journal. |
| `Super+←` / `Super+→` | Move through tiled columns. |
| `Super+F` / `Super+Ctrl+F` | Fill the work area / enter fullscreen. |
| `Super+Alt+L` | Lock the local screen. |

The [keyboard guide](docs/guides/keyboard.md) covers window targeting,
Drive Forms, notifications, application shortcuts, sound, networking,
Bluetooth, Tailscale, screen sharing and session controls.

## Configuration

| Area | Files |
| --- | --- |
| Machine and system | [Host](hosts/nixos/) · [System modules](modules/system/) · [Flake](flake.nix) |
| Windows and displays | [Niri](config/niri/) · [Display scaling and docks](docs/guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals) |
| Menus and dashboard | [Quickshell](config/quickshell/) · [Theme](theme/kingdom-hearts/) |
| Shell and terminal | [Zsh](config/zsh/) · [foot](config/foot/) · [tmux](config/tmux/) · [Fastfetch](config/fastfetch/) |
| Files and development | [Yazi](config/yazi/) · [Neovim](config/neovim/) · [Git](config/git/) · [SSH](config/ssh/) |
| Web and media | [LibreWolf](config/librewolf/) · [Journal](config/librewolf/journal/) · [mpv, imv and Zathura](config/media/) |

The default build fetches pinned [Re:Collection](https://github.com/Televo/kingdom-hearts-recollection)
artwork, fonts, icons and menu sounds. [Local customization](docs/guides/installation-and-provisioning.md#stage-local-theme-assets)
adds personal artwork and the sign-in sound.

[Development environments](docs/guides/development.md) · [Packages](pkgs/) ·
[Contributor checks](dev/) · [Offline library](library/index.html)
