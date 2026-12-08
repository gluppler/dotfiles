# Sizecoding engineering policy

The daily driver follows the independent ARM 64kb project's philosophy of
delivering maximum functionality with minimal code, runtime cost, dependencies
and maintenance. Keep the full daily driver usable, reproducible and
extensively customizable. Prefer native NixOS and Home Manager options and
straightforward, readable configuration. Treat 65,536 bytes as a ceiling.

## Module boundary

Each module needs a meaningful responsibility, documented interfaces, explicit
dependencies and suitable tests. The limit applies to NixOS and Home Manager
modules, QML and Quickshell components and services, Kingdom Hearts mechanics,
compositor IPC, command registries, scripts and utilities, compiled helpers,
provisioning, maintenance and recovery, theme configuration and shaders, and
engineering coordination code. Include associated source files, embedded scripts,
build logic and required generated implementation.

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

## Stock desktop deployment check

On x86-64 Linux, run `nix build .#checks.x86_64-linux.desktop-config-size`.
The check reads the stock Home Manager `home-files` output shared by the
`niri` and `nixos` targets and follows its symlinks to measure file contents.
The report lists each file in bytes and gives totals for `home-quickshell`
(including its generated palette), `quickshell-pause`,
`quickshell-workspace-chrome`, and `compositor-niri` (the Quickshell adapter,
Niri KDL, swaylock settings, and the polkit, swayidle, and swaylock user units).
A missing required file or an unclassified file under the Quickshell, Niri,
or swaylock configuration directories fails the check. Each module has its
own 65,536-byte ceiling. The aggregate covers these four modules.

Use `tools/check_size.py --mode head` for the separate authored-source check.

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

The licensed Japanese font subset for the offline desktop preview has a
48 KiB budget and stays in `docs/mockups/assets/`.

The README design images share a 5 MiB storage budget.

The stock Re:Collection display fonts and Japanese subset share a 512 KiB
installed font budget.

The Re:Collection color glyph font for Yazi has a 32 KiB installed font budget.

Record the pre-optimization baseline. Report authored configuration and
implementation bytes, module and configuration file counts, largest modules,
duplication, generated configuration and first-party deployment bytes,
system and Home Manager closures, runtime dependencies, assets and Nix store
growth. Require justification for material increases. The size check fails on
oversize or incomplete accounting. See the [manifest schema](functional-modules.schema.json),
[baseline](baseline.md) and [enforcement proposal](../proposal/engineering-enforcement.md).
