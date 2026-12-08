# Contributor checks

The workstation installs through `.#niri` or `.#nixos`. Use this directory
to verify the configuration and to build disposable evaluation guests.

From the repository root, run the source tests and policy checks.

```sh
python3 -B -m unittest discover -s dev/tests
python3 -B tools/check_policy.py
python3 -B tools/check_size.py --mode head
```

On x86-64 Linux, evaluate the flake and build the x86-64 guest when a
workstation change needs a disposable runtime test.

```sh
nix flake check --no-build
nix build .#checks.x86_64-linux.vm-niri-x86_64
```

See the [QEMU runbook](../docs/engineering/qemu-eval-report.md) for the
shared guest and cleanup policy.
