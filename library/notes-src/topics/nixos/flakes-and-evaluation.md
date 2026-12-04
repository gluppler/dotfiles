# Flakes & Offline Evaluation

For a repository that already has a pinned NixOS flake, keep the Git commit, lockfile, and target architecture with your results. Start in the flake root. For Git-backed flakes, new files must be visible to Git (`git add`) before the flake can see them. Check `git status --short` when a newly added module seems missing.

## Check Before Building

```sh
nix flake check --no-build
nix flake check
```

The first command evaluates outputs without building checks. The second evaluates and builds checks declared for the selected system. An offline run needs pinned inputs and required build inputs already in the store or a local cache.

## References

- Nix reference manual, flake check: <https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake-check>
- Nix reference manual, flake references and Git inputs: <https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake>
