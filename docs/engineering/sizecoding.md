# Sizecoding engineering policy

The daily driver follows the independent ARM 64kb project's philosophy of
delivering maximum functionality with minimal code, runtime cost, dependencies
and maintenance. Keep the full daily driver usable, reproducible and
extensively customizable. Prefer native NixOS and Home Manager options and
straightforward, readable configuration. Treat 65,536 bytes as a ceiling.

## Module boundary

Each module needs a meaningful responsibility, documented interfaces, explicit
dependencies and suitable tests. The limit applies to code that the flake
installs or builds into a deployed system: NixOS and Home Manager modules, QML
and Quickshell components and services, Kingdom Hearts mechanics, compositor
IPC, command registries, scripts and utilities, compiled helpers, provisioning,
maintenance and recovery, and theme configuration and shaders. Include
associated source files, embedded scripts, build logic and required generated
implementation.

Repository tooling under `tools/` runs only from the checkout and is exempt
([Decision 0030](../decisions.md#0030--the-64-kib-module-cap-binds-only-code-that-nix-installs-owner-directive-2026-12-14)).
`tools/check_size.py` reports such a module as `checkout_only` only when it has a
source file under `tools/` and every other source file is under `docs/`. No
tracked `.nix` file may name one of those files, refer to `tools` at all, or name
a `docs` path such as `./docs`, `../docs` or `"${self}/docs"`. Any such reference
puts the module back under the cap. A quoted glob such as `"docs/*"` in an
upstream patch filter is not a `docs` path.

Sum raw authored source bytes by module. Independently sum uncompressed
first-party output by module for each supported deployment variant, including
generated configuration and implementation, and measure each final release
executable. Apply the inclusive cap to every applicable measurement. Gather
every first-party dependency under its own boundary and gate it independently.
Report the unique transitive dependency closure and aggregate authored and
deployed size. The repository and installed OS have no combined 64 KiB cap.

For oversize modules, simplify the design or separate responsibilities with
real interfaces and independent tests. Record any remaining blocker and seek
owner approval. Arbitrary splitting, binary fragmentation, compressed size
accounting, duplicate implementations, logic hidden in assets or generated
outputs, inline-script accounting gaps, disguised helpers and trivial
wrappers around unnecessary frameworks are prohibited. Preserve useful
comments and readable names. Avoid obfuscation, minification, unnecessary
metaprogramming or language changes, fragile micro-optimizations and
line-count abstractions.

## Workstation installer

On x86-64 Linux, run
`nix build -L --no-link .#checks.x86_64-linux.consumer-install`.
The check builds the [install app](../../flake.nix), verifies that its
program is executable and counts its bytes without running it. The
65,536-byte limit includes the shell wrapper, runtime paths and any
[flake revision](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html#flake-inputs)
embedded by [the package](../../pkgs/workstation-install/default.nix).
Run the check from a clean Git checkout to include the revision.
`tools/check_size.py` measures the installer sources separately.

## Stock desktop deployment check

On x86-64 Linux, run `nix build .#checks.x86_64-linux.desktop-config-size`.
The check reads the stock Home Manager `home-files` output shared by the
`niri` and `nixos` targets and follows its symlinks to measure file contents.
The report lists each file in bytes and gives totals for
`home-quickshell`, `kh-launcher`, `workspace-calendar`, `wallpaper-gallery`, `quickshell-pause`, `quickshell-shotlock`,
`quickshell-notifications`, `desktop-language`,
`quickshell-workspace-chrome`, `quickshell-workspace-metrics`,
`compositor-niri`, `home-shell`, `home-neovim`,
`home-kh-theme`, `home-kh-assets`, and `librewolf-journal`. The launcher total
counts the Command Menu and both generated executables, `kh-packages` and
`kh-workstation-update`. The workspace chrome total counts the
gauges, cover and controls. The metrics total includes the capture logic,
CAVA configuration and final `workstation-network-status` executable.
That executable also has its own build-time size check. The language
total counts the Fcitx activation file when installed (fallback or
non-broker builds); stock broker builds link the upstream Fcitx service
into `system.path`. The assets module measures the deployed
`kh-stage-assets` helper. The shell total covers the
deployed environment file, Zsh, SSH, btop, direnv, Fastfetch, Fontconfig, foot, Git, imv,
Lazygit, mpv, tmux, Yazi, and Zathura configuration. It also counts
the Fastfetch launcher. The editor total covers the generated Neovim
`init.lua`, the start screen and the debugger together.
The generated SIXEL emblem has a separate 16 KiB
asset limit. The theme total includes GTK settings, the dconf input used at activation, the Qt
stylesheet, the cursor configuration and the LibreWolf stylesheets. Both
cursor paths must resolve to the same file, which counts once. The LibreWolf
total covers the remaining profile settings, the full generated browser
policy (including upstream defaults), and the packaged Journal HTML, CSS
and JavaScript. The package check walks nested directories. The complete
deployment check also rejects unknown files there, allowing the four
budgeted display assets and their three notices. In the home tree the
check skips empty placeholders, upstream Neovim plugins and the cursor
art directories. It counts the two enabled service links once each with
their target and counts Fontconfig rendering rules when installed.
A missing required file or an unclassified file under a measured
configuration directory fails the check. Each module has its own
65,536-byte ceiling. The aggregate covers all modules listed in the report.

Run `nix build .#checks.x86_64-linux.system-artifact-size` to check the stock
system packages. The `system-kh-boot` total includes the SDDM and Plymouth
themes and daemon configuration, the generated Limine installer script and
its full JSON input. The check reads the installer without executing it.
It expects the [pinned Limine wrapper](https://github.com/NixOS/nixpkgs/blob/c555305170f8/nixos/modules/system/boot/loader/limine/limine.nix#L509-L530)
to set the shell options and call the installer once with literal absolute
paths. The USB check matches the [generated shell application](https://github.com/NixOS/nixpkgs/blob/c555305170f8/pkgs/build-support/trivial-builders/default.nix#L269-L311)
and its [three runtime packages](../../modules/system/removable-boot.nix).
Both launchers must preserve the exact `"$@"` argument list. Extra shell
commands or substitutions fail the check. When updating Nixpkgs, compare
the generated files with both templates before adjusting the checks.
The final list of boot entries depends on generations retained at activation.
The report measures the generated
`vpn-switch` in `system-vpn` and counts both the deployed USB wrapper and its
Python program in `system-removable-boot`. The generated Swaylock PAM service,
the [D-Bus session policy](phase-11-session-validation.md#user-bus-policy),
its launcher and its systemd user override count together in `system-base`.
Each module has the same 65,536-byte
ceiling. Theme artwork has its separate budgets.

The Limine menu uses one 3840×2160 baseline JPEG up to 384 KiB and one
4,096-byte bitmap font. The generator counts toward `system-kh-boot`.
Only the artwork and font belong on the EFI partition. The build machine
rasterizes KHMenu with the pinned Python and FreeType packages. When
updating those inputs, check the new glyphs and BLAKE2b-512 digest before
changing `menuFontHash`. Keep the font checksum in the boot configuration.

The Journal counts HTML, CSS and JavaScript recursively and has a separate
163,840-byte allowance for its three fonts and emblem. The terminal font
package has a 13 MiB limit. The Re:Collection font tree has a 512 KiB limit
including the targets of its symbolic links. A failed read or directory
walk fails the build even when the partial count falls below its limit.

Use `tools/check_size.py --mode head` for the separate authored-source check.

## Wallpaper budget

The [stock catalogue](../../theme/kingdom-hearts/wallpapers.nix) shares
the boot theme's Boxart source and caps the 16 patterned JPEGs at 2 MiB
each. Including Boxart, the x86-64 build uses 22,977,861 bytes of the
22 MiB limit. Title is a separate source. All 18 wallpapers retain
Televo’s original 4000 × 2400 dimensions. The 16 patterns use 4:4:4 JPEG.
The detailed Elaborate patterns need more compression to fit the budget.
Classic, Melody and Tres Style benefit from less compression on their
fine outlines. The pinned Qt build could not decode WebP.

The session lock shares these originals. It uses a transparent layer for
each language with a 256 KiB limit per layer. The English layer measures
169,568 bytes and the Japanese layer 172,709. A shared preview layer
under the same cap omits the lock badge and password prompts. Title stays
precomposed. One solid 2560 × 1536 canvas has a 16 KiB limit. The desktop
size gate counts the session launcher and its configuration under
`compositor-niri`.

For custom locks, scale the selected original and compose the localized
overlay once at 2560 × 1536. This keeps the 5:3 crop at 1440p without
holding a 4000 × 2400 background on smaller screens. A larger active
output uses the full image. The lock service queries Niri only at startup
and falls back to the smaller canvas if the 150 ms query fails.

The lock process uses two OpenMP threads with [passive waits](https://gcc.gnu.org/onlinedocs/libgomp/OMP_005fWAIT_005fPOLICY.html).
Fixing its [glibc allocation threshold](https://sourceware.org/glibc/manual/latest/html_node/Memory-Allocation-Tunables.html)
at 128 KiB releases large temporary image buffers after composition.
Neither setting affects other applications.

The picker loads a single preview on demand. The desktop shares equal-size
stock images across screens and bypasses the cache for personal images.
The [Qt Image sizing rules](https://doc.qt.io/qt-6/qml-qtquick-image.html#sourceSize-prop)
let the renderer request enough source pixels for the physical display
and its aspect crop. The compressed file budget measures disk usage.

## Boot artwork

The 4K opening uses 2,060,910 bytes of its 3,072 KiB artwork budget.
Each of two compositions allows 640 KiB for colour, 256 KiB for the
pencil drawing and 160 KiB for each of two close-ups. The lettering
allows 256 KiB and the six remaining PNGs allow 64 KiB each. The two
optional local compositions raise the ceiling to 5,504 KiB.

The optional gallery permits four colour illustrations at 256 KiB each,
four pencil details and a crest at 64 KiB each, a 24 KiB Wayfinder and
two 1 KiB strips. The ceiling is 1,370 KiB, or 2,010 KiB with both local
illustrations and their details. These budgets cover encoded artwork.
The [launch check](acceptance.md#plymouth-launch) measures renderer memory separately.

## Exemptions and growth

Upstream packages such as the kernel, Nix, systemd, Mesa, Qt, Quickshell,
compositors, Home Manager, editors, browsers and development toolchains are
outside the first-party cap. Measure and justify installed size, runtime and
transitive closures, RAM, CPU, startup, background processes and maintenance
cost. Keep upstream code upstream.

The offline reference library and technical documentation are exempt. Any
runtime or project infrastructure placed there still counts. Generated
lockfiles and reference metadata are exempt and tracked for growth. Fonts,
icons, images, audio, wallpapers and other inert assets require an explicit
resource budget. Shaders, embedded scripts and other executable content count
as implementation wherever stored.

The desktop and offline preview share a 72 KiB budget for
`theme/kingdom-hearts/fonts/datascape-jp.woff2` and its license. The font
uses 67,796 bytes and the OFL notice uses 4,322, leaving 1,610 bytes.
The 431 mappings cover stock labels, basic kana, the Japanese typing
sample and ordinary, nonbreaking and full-width spaces. To add characters after
changing a label, run `python3 -B pkgs/recollection-stock-typography/extend.py`
with fontTools and Brotli. It verifies the same source pinned for LibreWolf,
retains all existing characters and writes the `KHData`-proportioned `Datascape JP`
subset only if it fits. Keep the accompanying OFL notice.

The [x86-64 workstation gallery](../images/captures.json) has a 30 MiB
budget. The sixteen 2560 × 1440 captures and one 3840 × 2160 Plymouth
title from `3b52d9d8d` total 19,057,841 bytes.
The [capture notes](../../dev/README.md#desktop-captures) distinguish
desktop views from previews. These files stay outside the runtime theme.

The workspace uses eleven Re:Collection icons. Each generated image is
at most 96 × 96 and 32 KiB, for a combined maximum of 352 KiB.
The art build reads the pinned sources in [the shell module](../../config/quickshell/default.nix).
The network listener builds with a separate 65,536-byte executable check.
Its C source and build logic count toward the workspace metrics module. The build
uses the Nixpkgs LLVM linker wrapper. The listener runs without LLVM.

The stock Re:Collection display fonts and Japanese subset share a 512 KiB
installed font budget.

The Re:Collection color glyph font for Yazi has a 32 KiB installed font budget.

The SDDM title illustration and heart each have a 64 KiB installed budget.
The greeter loads one of each and reuses the heart for the corner watermark.

Record the pre-optimization baseline. Report authored configuration and
implementation bytes, module and configuration file counts, largest modules,
duplication, generated configuration and first-party deployment bytes,
system and Home Manager closures, runtime dependencies, assets and Nix store
growth. Require justification for material increases. The size check fails on
oversize or incomplete accounting. See the [manifest schema](functional-modules.schema.json),
[baseline](baseline.md) and [enforcement proposal](../proposal/engineering-enforcement.md).
