# Contributor checks

The workstation installs through `.#niri` or `.#nixos`. Use this directory
to verify the x86-64 configuration.

Run the source tests and policy checks from the repository root.
On macOS put Bash 5 first on `PATH`. The VPN fixture relies on
`BASHPID`, which the system Bash 3.2 lacks.
Use Python 3.13–3.15 with fontTools and Brotli for the Japanese glyph
check. It opens the same WOFF2 file as the
[stock typography build](../pkgs/recollection-stock-typography/default.nix).
Without fontTools the test skips. With fontTools alone the font cannot
be decoded.

```sh
python3 -B -c 'import brotli, fontTools'
PYTHONWARNINGS=error::DeprecationWarning NODE_OPTIONS=--throw-deprecation \
  python3 -B -m unittest discover -s dev/tests
python3 -B tools/check_policy.py
python3 -B tools/check_size.py --mode head
```

The coordinator applies the same Python and Node deprecation checks to
every exact-candidate validation.

## Desktop experiments

The workstation uses [Quickshell](../config/quickshell/) and SDDM.
The [C shell and greeter](experiments/kh-native-shell/) are retained for
comparison. The size gate still limits their source and reports test bytes
separately.
The policy gate rejects references to them in deployment Nix files,
including the workstation template and package definitions.

## Local agent instructions

The [three entrypoints](agents/) share the [constitution](../docs/CONSTITUTION.md).
The [scratch checkout tool](../tools/scratch.py) links them automatically
when the selected revision provides them. To enable the same instructions
in a long-lived development checkout, run this from its root. Existing
files stay in place.

```sh
for name in AGENTS.md CLAUDE.md GEMINI.md; do
  test -e "$name" || test -L "$name" || ln -s "dev/agents/$name" "$name"
done
```

## Workstation builds

On x86-64 Linux, evaluate the flake and build the workstation without
activating it.

```sh
NIX_ABORT_ON_WARN=1 nix flake check --no-build --no-write-lock-file
nix build --no-link .#checks.x86_64-linux.niri .#checks.x86_64-linux.consumer-install
nix build --no-link -L .#checks.x86_64-linux.quickshell-qml .#checks.x86_64-linux.desktop-config-size
nix build --no-link -L .#checks.x86_64-linux.system-artifact-size .#checks.x86_64-linux.removable-boot-lsblk
nix build --no-link -L .#checks.x86_64-linux.editor-workflows .#checks.x86_64-linux.fastfetch-terminal
nix build --no-link -L .#checks.x86_64-linux.desktop-authentication .#checks.x86_64-linux.consumer-install
nix build --no-link -L .#checks.x86_64-linux.media-playback
```

The authentication check inspects the generated Swaylock PAM stack,
the pinned reader ID, the D-Bus service and the stock KeePassXC policy.
The consumer check covers a reader-disabled computer and an opt-in for
`sudo`. Neither test submits credentials or enrolls a fingerprint. See the
[local checks](../docs/guides/installation-and-provisioning.md#fingerprint-unlock-and-passkeys).

The editor check runs the configured Neovim with the installed palette
and parsers. It waits for gopls to diagnose an invalid Go declaration,
fixes the declaration, and verifies that the error clears. It sets source
breakpoints with the editor keys, stops C, C++ and Rust programs in GDB and
a Go program in Delve, then checks the frame, exit status and panel cleanup
for each session. The check verifies Arm support in GDB and inspects the
OpenOCD attachment request without opening a connection. A real board needs
a separate [hardware check](../docs/guides/development.md#attach-to-an-arm-board).

The QML check runs the target model and dashboard calculations in Qt.
It rejects window scans without a lock and cancels a pending move if
a selected window closes. An offscreen fixture runs the notification
countdowns to expiry and checks that expired actions cannot run.
The playback check drives mpv through MPRIS.

The desktop size check also reads the packaged LibreWolf search policy
and compares the installed Yazi file styles with the pinned dark preset.
Only the regular folder rule gains bold text. Yazi replaces the entire
list and uses the [first matching rule](https://github.com/sxyazi/yazi/blob/8dd895c695a5950330c2623eb43debf323b60654/yazi-config/src/theme/filetype.rs).

Check changed options and commands against current upstream documentation
and the versions pinned in `flake.lock` before integration. If an API or
option is deprecated, migrate it and rerun the affected feature from the
installed x86-64 configuration. Record the tested revision and component
version with the result. [Nix warning configuration](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-abort-on-warn)

## Niri workspace projection comparison

Use the [private x86-64 test session](../docs/engineering/qemu-eval-report.md#current-x86-64-validation)
for installed comparisons.

On x86-64 Linux, evaluate and build the projection comparison package from
the repository root.

```sh
nix eval --raw .#packages.x86_64-linux.niri-projection.drvPath
nix build --no-link --print-out-paths .#packages.x86_64-linux.niri-projection
```

The package uses the locked Nixpkgs Niri v26.04 source and its vendored
Smithay. The [bundle manifest](../pkgs/niri-projection/inputs.json) records
both source commits and the SHA-256 hashes of the ordered patches and
Nix override. The source checks cover patch application, Rust parsing, GLSL
compilation, and 32 render-plane policy cases. Both workstation targets use
the same pinned projection package and enable it in the normal Niri user
service.

Use the printed output's `bin/niri` with the stock Niri configuration for
both runs on x86-64 Linux. Run `niri msg --json outputs`
with each instance's `NIRI_SOCKET`. Record the 2560 × 1440 output name
and `logical.transform`. Use `Normal` for physical outputs. The nested
`winit` output can report `Flipped180`. The workstation's
[scene transform](../pkgs/niri-projection/niri-v26.04-image-copy.patch)
treats this specific combination as upright for projection. Check the
orientation in the saved frame and in a receiving application.

Leave `NIRI_WORKSPACE_PROJECTION` unset for the flat run. Set it to `1`
in the projected compositor process for the second run. Compare captured
pixels against the projection before reporting its resource costs.

Record the source commit, package derivation, scaling, inputs, frames,
and resource costs for both runs. Verify capture and input against the
composited scene. Use the Intel ThinkPad for hardware DRM scanout, dock,
power and input-latency measurements after owner authorization.

## Niri configuration reload

[Niri 26.04](https://github.com/niri-wm/niri/blob/v26.04/src/utils/watcher.rs)
checks file properties every half second. The
[local watcher](../pkgs/niri-v26.04-local-config-watch.patch) uses
[inotify](https://man7.org/linux/man-pages/man7/inotify.7.html) for Btrfs
files, parent directories and symlink targets. A rename can replace an
inode without changing its timestamp. Closing a modified file triggers
an immediate reload. When an editor keeps a file open, the watcher waits
one second after the last write to an existing file or two seconds for
a newly created file. This also catches truncation without a close event.
An optional include can appear after login.
The existing timed check stays available if a path crosses another
filesystem or registration fails. IPC reload requests wake the same worker.

Run this as an unprivileged user with Python 3.11 or newer and Weston
on x86-64 Linux. The resolved home directory and every ancestor through
`/` must be on Btrfs. The check opens a private headless Wayland display
and removes the test configuration on exit.

```sh
package=$(nix build --no-link --print-out-paths .#niri-projection)
python3 -IB dev/check-niri-config-watch.py "$package/bin/niri" "$(command -v weston)"
```

Check the running executable digest against the built package. Require
zero voluntary context switches by the watcher in the quiet interval.
The test verifies both the reload event and the resulting workspaces
after a same-timestamp save, a slow first write, permission changes,
truncation, a flushed update before close and a manual reload.
Measure the installed session separately.

## Desktop captures

The [README](../README.md) shows 14 x86-64 desktop captures: 12 refreshed
captures from
[`83b75ccb7`](https://github.com/gluppler/dotfiles/commit/83b75ccb79c8000e8824d370647ee68c42668caf)
(including `islands-x86.png` and `world-travel-x86.png`), the unchanged
Plymouth `splash-x86.png` from
[`a4dc5085a`](https://github.com/gluppler/dotfiles/commit/a4dc5085aaf90b17f58b62e935e5321f7ae6971b)
and `notifications-x86.png` from
[`c72707070`](https://github.com/gluppler/dotfiles/commit/c72707070a3f0e4f0d31a49cda59674105348843).
The 13 PNGs from `83b75ccb7` and `a4dc5085a` were losslessly re-encoded with
ZopfliPNG at verified identical 2560 × 1440 RGB pixels. The
[capture record](../docs/images/captures.json) pins each source revision,
the flake lock digest and the SHA-256 of each PNG.

For the 12 refreshed captures from `83b75ccb7`, two offline boots ran from
`/nix/store/d5bxnz1idg2yp7k0sx1sb405chd7gaw4-nixos-system-nixos-27.05.20261201.c555305`.
`splash-x86.png` was captured from
`/nix/store/azrj3iwipk7gbm3ybkqifyqnpa2swasl-nixos-system-nixos-27.05.20261201.c555305`
at `a4dc5085a` (Plymouth uses `KHTitle` and `KHData` only and was unchanged).
Each guest ran Niri on a single 2560 × 1440 VirGL display at 100% scale.
The pictures show the display output, including the curved edges and grain.
Fastfetch shows the virtual machine model and memory use. The dashboard
shows CPU load.

- **Fastfetch.** Run `fastfetch` in Foot and in a tmux pane at the same
  font size. The command must sit above the title. Compare lossless captures
  relative to the title. At the stock 9 × 20 cell size the same 96 × 96
  SIXEL covers five rows with two spare rows on each side. Repeat in
  fullscreen, after restoring the window and after reattaching.
  At 125% scale on the ThinkPad the cells measure 11 × 24. The
  alternate SIXEL keeps the same emblem and adds nine transparent
  pixels above it. Check the center of its visible pixels against
  the midpoint of the title and memory rows, within one pixel.
  The two canvases share a 16 KiB budget. Attach a text-only client
  with 7 × 18 cells to a session open in Foot at 11 × 24. Run Fastfetch
  while the text client is most recent. Foot should keep its original
  96 × 108 canvas with 13 spaces before the title. The text client
  should receive only a placeholder within the nine emblem columns.
  Reverse the cell sizes and use a 96 × 28 text terminal. Expect an
  unchanged 96 × 96 raster in Foot and a shared pane of 96 × 27 cells
  plus one status line. Attach a second graphics client and verify
  that its cell dimensions take effect. Disconnect both extra clients
  and confirm that Foot regains its original grid.
  Stock tmux [chooses a client for both the grid and cell size](https://github.com/tmux/tmux/blob/3.8/resize.c).
  The patch keeps the latest client’s grid and uses the same SIXEL
  eligibility check for pixel dimensions and drawing.
  The [tmux patch](../pkgs/tmux-3.8-sixel-resize.patch) preserves the
  image while its rows remain intact and it is still in tmux's
  [server-wide image cache](https://github.com/tmux/tmux/blob/3.8/image.c#L145-L148).
  Images printed in other panes can evict it. Reduce the height until the title
  moves into scrollback, then expand the pane. Do this again with more
  lines of output. Each redraw must show the visible rows of the image,
  and the full image must return with the title.
  Enter copy mode in the same pane. Repeat after scrolling the emblem
  into history and jumping to the top. Check the emblem next to the
  same text. Change the client width while all rows still fit. Shrink
  the client height until the title leaves the screen. Jump to the top
  again. The emblem and title should return together. In a frozen copy,
  have another process lengthen the line above the title. Narrow the
  pane until only the live line wraps. The frozen emblem must stay
  beside its original text. Copy mode shares the cached image but
  keeps its own position. Repeat with the edit beside the live emblem.
  If that line wraps or scrolls out of history, the frozen emblem
  stays until copy mode ends. Check both the main and alternate screens.
  With the emblem already in history, clear from the start of the
  screen and jump to the top in copy mode. Its position must still
  match the text. Check this again after pulling history back with
  `resize-pane -T`. Clearing history with `clear-history` or `CSI 3 J`
  must remove both the hidden text and its image.
  An explicit erase of the shared image or cache eviction releases it.
  After leaving copy mode, clear the lines below the prompt. The
  emblem above it must stay visible without a manual refresh.
  A separate Foot process started from tmux must use its own terminal
  size, even after detach.
  If a scroll region separates the hidden rows from the visible rows,
  only the visible part survives. A larger font must not stretch it.
  In a narrow split the initial image must stop at the divider. Shrinking
  an existing pane past the image edge or rewrapping its rows discards
  that image. Clearing scrollback keeps the visible rows. Clearing the pane
  itself must keep the image gone.
  Zoom a narrow split to fill the window. Run Fastfetch, reattach with
  a larger font and resize the window. The raster should keep its pixel size
  when it still fits. Switch to a smaller font. If the old image no
  longer fits, it must shrink in proportion. Rerun Fastfetch to lay
  it out for the new font.
  While still attached, scroll a line at a time. With 30-pixel rows a
  96-pixel image at the top should show 66, 36 and 6 pixels before it
  disappears on the fourth line. Scrolling a separate region below
  it must leave the visible crop unchanged.
  Resize a zoomed pane and immediately return to the previous grid
  with a different font. Each size reported
  by the pane terminal must pair a requested grid with its own font.
  Check the attachment, window and client with
  `tmux display-message -p '#{session_attached} #{sixel_support} #{window_cell_width} #{window_cell_height} #{client_cell_width} #{client_cell_height} #{client_termfeatures}'`.
  The six numbers must be positive and the features must include `sixel`.
  New invocations in detached or unsupported sessions use character art.
  An unsupported client viewing an earlier image gets a short placeholder
  confined to the image columns, including after the top row scrolls away.
  Redirected output
  must contain no terminal escapes.
- **Workspace.** Yazi previews `~/.config/quickshell/WorkspaceReadings.js`.
  Neovim opens `~/.config/nvim/init.lua` read-only inside tmux. The two Foot
  windows share a workspace. A single window fills the area beside the dashboard.
- **Boot and sign-in.** Plymouth cycles the packaged illustrations as boot
  progresses. The guest used `plymouth.ignore-serial-consoles` so its serial
  test console would leave the graphical splash visible. The sign-in image
  shows SDDM before password entry.
- **Lock.** The pre-rendered backdrop carries the Re:coded heart crest and
  the Keyblade `画面施錠 | LOCKED` badge. `swaylock-effects` draws the live
  `KHData` clock ring over it. The installed swaylock service stayed active
  with its marker present. After authentication, the service stopped and the
  marker disappeared.
- **Browser.** `Super+J` opens the local Journal. The search capture shows
  the address bar before submission. The query never left the guest.
- **Floating islands and optional artwork.** `islands-x86.png` captures the
  live floating workspace, clock and status islands at `83b75ccb7`.
  Below them, two 1033 × 1350 `imv` windows show Detailed Destiny Islands
  artwork and Minimal Paopu Fruit. That optional Re:Collection source
  artwork is credited to Televo and is not stored in this repository.
- **World switcher.** `world-travel-x86.png` captures the interactive
  world switcher (`Super+Shift+W` or clicking `世界`) at `83b75ccb7` above a
  tiled `foot` window. Switching worlds also shows a brief arrival banner.
- **Notifications and inbox.** `notifications-x86.png` captures a live
  `org.freedesktop.Notifications` Kingdom Hearts banner below the status island
  at `c72707070a3f0e4f0d31a49cda59674105348843` from booted generation
  `/nix/store/7kmzhqmgqjh2hkr90wjrxrsv86k0mpvg-nixos-system-nixos-27.05.20261201.c555305`.

In a checkout with the capture commit, verify the lock file from that
revision. A later dependency update can change the working copy.

```sh
record=docs/images/captures.json
revision=$(jq -r .revision "$record")
git show "${revision}:flake.lock" | sha256sum | cut -d ' ' -f 1 |
  grep -Fx "$(jq -r .flake_lock_sha256 "$record")"
(
  jq -r '(.supplemental_captures // {}) | to_entries[] | "\(.value.revision) \(.value.flake_lock_sha256)"' "$record" |
    while read -r rev digest; do
      git show "${rev}:flake.lock" | sha256sum | cut -d ' ' -f 1 | grep -Fx "$digest" || exit 1
    done
)
```

When refreshing the gallery, capture the installed release at native
resolution. Keep the captured pixels unchanged (lossless re-encoding is
allowed only with verified identical RGB pixels), update the record and run
`python3 -B -m unittest dev.tests.test_dotfiles_readme`.
