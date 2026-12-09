# Contributor checks

The workstation installs through `.#niri` or `.#nixos`. Use this directory
to verify the configuration and to build disposable evaluation guests.

From the repository root, run the source tests and policy checks.

```sh
PYTHONWARNINGS=error::DeprecationWarning NODE_OPTIONS=--throw-deprecation \
  python3 -B -m unittest discover -s dev/tests
python3 -B tools/check_policy.py
python3 -B tools/check_size.py --mode head
```

The coordinator applies the same Python and Node deprecation checks to
every exact-candidate validation.

On x86-64 Linux, evaluate the flake and build the x86-64 guest when a
workstation change needs a disposable runtime test.

```sh
NIX_ABORT_ON_WARN=1 nix flake check --no-build --no-write-lock-file
nix build .#checks.x86_64-linux.vm-niri-x86_64
```

Check changed options and commands against current upstream documentation
and the versions pinned in `flake.lock` before integration. If an API or
option is deprecated, migrate it and rerun the affected feature from the
installed x86-64 configuration. Record the tested revision and component
version with the result. [Nix warning configuration](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-abort-on-warn)

See the [QEMU runbook](../docs/engineering/qemu-eval-report.md) for the
shared guest and cleanup policy.

## Niri workspace projection comparison

On x86-64 Linux, evaluate and build the developer package from the repository
root.

```sh
nix eval --raw .#packages.x86_64-linux.niri-projection.drvPath
nix build --no-link --print-out-paths .#packages.x86_64-linux.niri-projection
```

The package uses the locked Nixpkgs Niri v26.04 source and its vendored
Smithay. The [bundle manifest](../pkgs/niri-projection/inputs.json) records
both source commits and the SHA-256 hashes of the ordered patches and
Nix override. The source checks cover patch application, Rust parsing, GLSL
compilation, and 32 render-plane policy cases. The workstation targets use
the locked Nixpkgs Niri package.

Use the printed output's `bin/niri` with the stock Niri configuration for
both runs in the shared x86-64 test guest. Run `niri msg --json outputs`
with each instance's `NIRI_SOCKET`. Confirm the output you will capture
reports 2560 × 1440 and `logical.transform` equal to `"Normal"`.
Niri v26.04 uses `"Flipped180"` in its nested winit backend, so that backend
exercises the flat path.
[Niri v26.04 output configuration](https://github.com/niri-wm/niri/blob/v26.04/src/niri.rs)

Leave `NIRI_WORKSPACE_PROJECTION` unset for the flat run. Set it to `1`
in the projected compositor process for the second run. Compare captured
pixels against the projection before reporting its resource costs.

Validate DRM scanout, capture and masking, pointer and touch targeting,
input grabs, frame pacing, and idle resource use on the Intel ThinkPad
after owner authorization.
