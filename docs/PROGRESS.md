# Progress

## Current state (2026-12-01)

Stopped at the **EGM design checkpoint**. Nothing has been implemented. No Nix
code exists yet.

| Step | State | Evidence |
| --- | --- | --- |
| Read-only discovery of repo, older projects, Herdr, EGM, tools | Done | This file, [audit](audit/historical-audit.md) |
| Charter persisted with owner amendments A1 to A7 | Done | [CHARTER.md](CHARTER.md) |
| Offline library imported | Done | [library/](../library/README.md); `python3 -B build.py --check` exit 0 at `library/electronics-src`; tampered copy exit 1 |
| Historical audit | Done, first pass | [audit/historical-audit.md](audit/historical-audit.md) |
| Architecture proposal and OS comparison | Draft | [proposal/architecture-proposal.md](proposal/architecture-proposal.md) |
| Codex independent analysis | **Blocked: Codex usage limit** | Codex pane reported "You've hit your usage limit ... try again at Dec 4th, 2026 3:47 AM". Task saved in [egm/pending/](egm/pending/) |
| EGM brainstorm Goldfish review | Not started | EGM requires the owner's readiness confirmation before spawning reviewers |
| Guide coverage analysis (Smith chart, RF, signal integrity, hardware hacking missing) | Draft | [proposal/library-coverage.md](proposal/library-coverage.md) |
| Owner decisions D1 to D17 | Open | Proposal section 14 |

## Environment facts

* Development host: MacBook M2, macOS 27.0.1, 16 GB. QEMU present. **Nix not installed** (decision D5).
* Herdr 0.9.5, running inside Herdr. Claude: workspace `wB`. Codex: agent `dotfiles-codex`, pane `wD:p1`, worktree `/Users/gluppler/.herdr/worktrees/dotfiles/codex` on branch `codex`.
* EGM: installed for Codex only (`egm@egm`, revision `4693375`, files at `~/.codex/.tmp/marketplaces/egm`). Not installed as a Claude Code plugin, so Claude's Goldfish reviewers run as general-purpose subagents told to read the persona file. Those subagents do not receive the conversation, but do receive `CLAUDE.md`; the plugin adapters avoid that with `omitClaudeMd`. Isolation must be checked with a marker probe before the first review.
* Branch `design/initial-architecture`. Nothing pushed.

## Resume Codex when usage returns

1. `herdr agent get dotfiles-codex` and `herdr agent read dotfiles-codex --source recent-unwrapped --lines 40`: confirm it is idle and not showing the limit.
2. Make sure the Codex worktree is clean, then fast-forward branch `codex` to the latest candidate commit on `design/initial-architecture`.
3. Send [egm/pending/codex-task-1.md](egm/pending/codex-task-1.md) first (independent analysis, without reading the proposal), then [codex-task-2.md](egm/pending/codex-task-2.md) (review of proposal and audit).
4. Read the reports from the Codex worktree, record conflicts and resolutions in [decisions.md](decisions.md).

## Next step

The owner reviews the proposal and either confirms readiness for the EGM
Goldfish review or adds constraints. Then the decisions in proposal section 14.
