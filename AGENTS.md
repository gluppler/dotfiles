# Agent instructions

[docs/CONSTITUTION.md](docs/CONSTITUTION.md) is the sole authoritative engineering constitution for this repository.

Claude Code, OpenAI Codex and Google Antigravity CLI are equal EGM Elephant peers in Herdr. No permanent or acting global lead is permitted. Integration ownership is temporary and specific to one candidate, serialized through [tools/coord.py](tools/coord.py) into the canonical `main` branch and worktree. No agent approves its own work. Reviewers work in their own isolated checkout at the exact candidate commit and lead reviews with defects, risks and avoidable complexity, with file and line evidence.

Before claiming or implementing work:

- Read [docs/CONSTITUTION.md](docs/CONSTITUTION.md), [docs/PROGRESS.md](docs/PROGRESS.md) and applicable specifications.
- Check the shared local availability state via `tools/coord.py` and [docs/engineering/availability.json](docs/engineering/availability.json) before any dispatch or native delegation. Unknown capacity cannot authorize a dispatch. Reserve the final 5% for [checkpoint and shutdown](docs/engineering/handoff.md) and never probe or retry blocked scopes.
- Enforce [size and resource standards](docs/engineering/sizecoding.md) (65,536-byte cap per functional module) and project-local deterministic gates (`tools/check_policy.py` and `tools/check_size.py`). Upstream Pstack skills and hooks (`no-comments`, `deslop`, `correct`, etc.) are currently **BLOCKED** (not installed; see [docs/engineering/telemetry.md](docs/engineering/telemetry.md)); local deterministic checks do not replace upstream Pstack execution.
- Confirm compositor compliance: MangoWM and Niri are the only approved candidates; Hyprland is superseded.
- Locate the owner-supplied `kingdom-hearts/` directory dynamically from the primary worktree (`git worktree list --porcelain` line 1) and keep its assets, secrets and personal-use documents out of Git.
- Enforce the single shared NixOS VM rule ([Decision 0016](docs/decisions.md#0016--single-shared-nixos-vm-and-mandatory-session-cleanup-accepted-by-owner-2026-12-04)): use only `/tmp/dotfiles-nixos-vm/` via `tools/qemu_eval.py`, never create multiple NixOS VMs, and clean up ephemeral state and stray QEMU processes after every session.
- Enforce MiB-range RAM, exact Kingdom Hearts fidelity, and the Design-Before-Build Gate ([Decision 0017](docs/decisions.md#0017--mib-range-idle--active-ram-budgets-exact-kingdom-hearts-visual-fidelity-openmono-nerd-font-terminal-typography-and-design-before-build-gate-accepted-by-owner-2026-12-04)): optimize both idle (`<= 384 MiB` target, `< 512 MiB` ceiling) and active core desktop (`<= 640 MiB` target, `< 900 MiB` ceiling) RAM in MiB, match `<primary_worktree>/kingdom-hearts/` references per [docs/proposal/kingdom-hearts-visual-design.md](docs/proposal/kingdom-hearts-visual-design.md) using OpenMono Nerd Font/Symbols for terminal typography, and do not proceed with further OS/UI/VM builds until the architecture and design specifications are approved.

EGM artifact directory: `docs/egm`. Obtain owner design approval before implementation. Do not overwrite another checkout, activate, install, partition, deploy, push or merge without authorization.
