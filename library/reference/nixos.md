# NixOS configuration and closure checks

For a repository that already has a pinned NixOS flake, keep the Git commit,
lockfile and target architecture with your results. Start in the flake root.
For Git-backed flakes, new files must be visible to Git before the flake can
see them. Check `git status --short` when a newly added module seems missing.

## Check before building

```sh
nix flake check --no-build
nix flake check
```

The first command evaluates outputs without building the checks. The second
evaluates and builds the checks declared for the selected system. A flake
check can verify a VM test or size gate only if the repository exposes it as a
check. Record which checks actually ran. An offline run needs the pinned
inputs and any required build inputs already in the store or a local cache.

## Measure a built system

Use your host's declared output name in place of `my-host`. This builds the
system store path without activating it.

```sh
nix build --no-link --print-out-paths .#nixosConfigurations.my-host.config.system.build.toplevel
```

Use the single output path printed by the build as `system_path`.

```sh
nix path-info --size --closure-size "$system_path"
nix path-info --recursive --json "$system_path"
```

The NAR size measures the serialized store object. Closure size covers store
paths reachable through references. Neither is a process memory reading.
System and home outputs may share paths. Deduplicate paths before summing
reports across them, and record whether Home Manager was built into the
system or measured from a standalone activation package.

## Measure authored configuration

Use `wc -c < path/to/module.nix` for the raw byte length of one file.
Include every owned file for a functional module and report generated
deployment outputs and executables separately. Take those measurements from
uncompressed build products. Compare the same host, profile and feature set
when checking baseline deltas.

## References

- Nix reference manual, [flake check](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake-check).
- Nix reference manual, [path-info](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-path-info).
- Nix reference manual, [flake references and Git inputs](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake).
