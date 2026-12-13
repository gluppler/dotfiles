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
nix build --no-link -L .#checks.x86_64-linux.editor-workflows
nix build --no-link -L .#checks.x86_64-linux.media-playback
```

The editor check runs the configured Neovim with the installed palette
and parsers. It waits for gopls to diagnose an invalid Go declaration,
fixes the declaration, and verifies that the error clears.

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

The README workspace and Yazi PNGs come from the installed x86-64
guest at `894dfe4c0d03`. The capture fixture ran its Niri v26.04
projection code with a software output set to `Normal` and captured the
compositor's output with `grim` at 2560 × 1440. The Pause Menu capture
comes from the earlier installed build at `95b327a3aba0`, which uses the
same Pause Menu implementation. Its Audio tab was selected with `Tab`.
