# Progress

## Current state (2026-12-01)

Stopped at the **EGM design checkpoint**. Nothing has been implemented. No Nix
code exists yet.

| Step | State | Evidence |
| --- | --- | --- |
| Read-only discovery of repo, older projects, Herdr, EGM, tools | Done | This file, [audit](audit/historical-audit.md) |
| Charter persisted with owner amendments A1 to A9 | Done | [CHARTER.md](CHARTER.md) |
| Offline library imported | Done | [library/](../library/README.md); `python3 -B build.py --check` exit 0 at `library/electronics-src`; tampered copy exit 1 |
| Historical audit | Done, first pass | [audit/historical-audit.md](audit/historical-audit.md) |
| Architecture proposal and OS comparison | Draft | [proposal/architecture-proposal.md](proposal/architecture-proposal.md) |
| Codex independent analysis | **Blocked: Codex usage limit** | Codex pane reported "You've hit your usage limit ... try again at Dec 4th, 2026 3:47 AM". Task saved in [egm/pending/](egm/pending/) |
| EGM brainstorm Goldfish review | Done, iteration 1: 7 of 7 lenses completed (8 Blockers, 72 Majors, 41 Nits raw; 7, 24, 16 after merging) | [egm/concepts_brief.md](egm/concepts_brief.md); raw reports in [egm/brainstorm-2026-12-01/](egm/brainstorm-2026-12-01/). Owner asked "run the goldfish review" on 2026-12-01 |
| Proposal revised for Goldfish findings | Not started | Waits for the owner's answer on how to address the brief |
| Offline library requirements recovered from the owner's November requests | Done | [library/REQUIREMENTS.md](../library/REQUIREMENTS.md); replaces the guesswork in [proposal/library-coverage.md](proposal/library-coverage.md) |
| Offline library sources pinned and mirrored locally | Done: 269 records, all matching the local mirror; five ETH readings need a browser download | [library/INVENTORY.md](../library/INVENTORY.md); files in the ignored `library/mirror/` |
| Offline library design | Draft for the owner; nine decisions L1 to L9 | [proposal/library-design.md](proposal/library-design.md) |
| Offline library content (quizzes, multi-language code, RF and high-speed chapters, hardware topics) | Not started; waits for design approval | Gap table in [library/INVENTORY.md](../library/INVENTORY.md) |
| Arm reference pages (charter A10) | Done: 4,285 pages, no links off the machine | `python3 -I build.py --check` exit 0 at `library/arm-src` on 2026-12-01; all pages parse as XML, 65,925 links resolve |
| Owner's commercial textbooks | Open: the owner wants them in the library. Claude keeps them cite-only and will not commit or publish them; offered a local-only copy in the ignored mirror with page-level links from the chapters | Owner's messages of 2026-12-01 |
| Owner decisions D1 to D17 | Open | Proposal section 14 |

## Environment facts

* Development host: MacBook M2, macOS 27.0.1, 16 GB. QEMU present. **Nix not installed** (decision D5).
* Herdr 0.9.5, running inside Herdr. Claude: workspace `wB`. Codex: agent `dotfiles-codex`, pane `wD:p1`, worktree `/Users/gluppler/.herdr/worktrees/dotfiles/codex` on branch `codex`.
* EGM: installed for Codex only (`egm@egm`, revision `4693375`, files at `~/.codex/.tmp/marketplaces/egm`). Not installed as a Claude Code plugin, so Claude's Goldfish reviewers run as general-purpose subagents told to read the persona file. A marker probe on 2026-12-01 showed these subagents receive no conversation, no `CLAUDE.md` and no memory. They do receive the git status snapshot (branch and commit titles) and the commit-attribution reminder.
* Branch `design/initial-architecture`. Nothing pushed.

## Resume Codex when usage returns

1. `herdr agent get dotfiles-codex` and `herdr agent read dotfiles-codex --source recent-unwrapped --lines 40`: confirm it is idle and not showing the limit.
2. Make sure the Codex worktree is clean, then fast-forward branch `codex` to the latest candidate commit on `design/initial-architecture`.
3. Send [egm/pending/codex-task-1.md](egm/pending/codex-task-1.md) first (independent analysis, without reading the proposal), then [codex-task-2.md](egm/pending/codex-task-2.md) (review of proposal and audit).
4. Read the reports from the Codex worktree, record conflicts and resolutions in [decisions.md](decisions.md).

## Next step

The offline library is the main priority (charter A9). The owner reviews
[proposal/library-design.md](proposal/library-design.md) and answers decisions
L1 to L9. Its main points: the page format with working quizzes (the current page security
policy blocks the practice script), the chapter list, and the code languages
per page. After that, revise the architecture proposal for the Goldfish brief
(owner decisions are listed at its end), and have Codex review the revised
commit when its usage returns.
