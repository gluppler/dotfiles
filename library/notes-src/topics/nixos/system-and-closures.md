# System Builds & Closure Measurement

Use your host's declared output name in place of `my-host`. This builds the system store path without activating it.

```sh
nix build --no-link --print-out-paths .#nixosConfigurations.my-host.config.system.build.toplevel
```

Use the single output path printed by the build as `system_path`:

```sh
nix path-info --size --closure-size "$system_path"
nix path-info --recursive --json "$system_path"
```

The NAR size measures the serialized store object. Closure size covers store paths reachable through references. Neither is a process memory reading. System and home outputs may share paths; deduplicate paths before summing reports across them.

## Measure Authored Configuration

Use `wc -c < path/to/module.nix` (or `python3 tools/check_size.py --root . --mode working`) to verify every first-party functional module stays within the 65,536-byte limit.

- Nix reference manual, path-info: <https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-path-info>
