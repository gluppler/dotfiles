# 24/7 Continuous Self-Improving Autonomous Loop

Per **[Decision 0020](../decisions.md#0020--non-negotiable-autonomous-execution-highest-to-lowest-priority-ordering-and-zero-stall-defect-queueing-owner-directive-2026-12-07)** and **[Decision 0021](../decisions.md#0021--247-continuous-self-improving-multi-agent-autonomous-loop-across-all-peers-and-worktrees-owner-directive-2026-12-07)**, all peers (`Claude Code`, `Codex CLI`, `Google Antigravity CLI`) execute continuously 24/7 without human intervention until the entire task queue in [docs/PROGRESS.md](../PROGRESS.md) is empty and every deterministic gate passes on canonical `main`.

## Loop Execution Cycle

1. **Quota & Eligibility Gate:** Run `python3 -B tools/coord.py evaluate-route --route <route_id> --action work`. Respect the 5% shutdown reserve ([handoff.md](handoff.md)) and never probe or retry blocked/latched scopes.
2. **Worktree & `main` Sync:** Pull/fast-forward your own clean worktree (`agy`, `claude`, or `codex`) to canonical `main`. Fast-forward any *clean* sibling worktrees whose branches are direct ancestors of `main`; never reset or touch a sibling worktree with uncommitted edits or active VM lock (`/tmp/dotfiles-nixos-vm/nixos-vm.lock`).
3. **Select Highest-Priority Unblocked Task:** Inspect [docs/PROGRESS.md](../PROGRESS.md) and `tools/coord.py status` strictly in `P0` -> `P1` -> `P2` -> ... order:
   - Claim the highest-priority unblocked unclaimed task via `tools/coord.py claim-task`, **or**
   - Perform cross-provider verification and integration of any `checkpointed` candidate commit from a peer.
   - If the top-priority task is temporarily blocked (e.g. active peer VM lock), keep it queued at top priority and immediately claim the next highest unblocked task.
4. **Self-Improving Defect Closure:** Any failure, Goldfish finding, or missing check discovered during execution is:
   - Immediately queued in [docs/PROGRESS.md](../PROGRESS.md) if out of scope for the current unit, or fixed in-place if within scope.
   - Logged in [recurring-failures.md](recurring-failures.md) if structural, and permanently guarded with a unit test or deterministic gate (`tools/check_policy.py`, `tools/check_size.py`, or builder `--check`).
5. **Command-Shape Discipline (Zero Prompt Friction):**
   - Run pure workspace tests and builders (`unittest`, `notes-src --check`, `electronics-src --check`, `build_kh_mockups.py --check`) sandboxed (`BypassSandbox: false`) first.
   - Run each `git`, `tools/coord.py`, `tools/check_size.py`, `tools/check_policy.py` command as a single literal command without shell chaining (`&&`, `;`) or inline `python3 -c` substitutions.
   - Write checkpoint JSON payloads to scratch/temp files directly rather than shelling out.
6. **Goldfish Audit & Serialized Integration:** Run all deterministic gates, commit on the peer branch, obtain fresh-context Goldfish sign-off, checkpoint + `record-review` + `integrate-candidate` into `main`, fast-forward clean worktrees, and loop back to Step 1.

## 24/7 Peer Wake Mechanisms

| Peer | Continuous Wake Mechanism | Safety / Quota Guard |
| --- | --- | --- |
| **Antigravity CLI (Gemini)** | Recurring `schedule` daemon (`*/15 * * * *`, `IsDaemon: true`) checking `evaluate-route`, VM lock, and `docs/PROGRESS.md` | Enforces 5% reserve; skips if quota low; cancels only when queue is empty |
| **Codex CLI** | `python3 -B tools/codex_wake.py arm` ([handoff.md](handoff.md#one-shot-codex-wake-on-macos)) + checkpointed App Server thread | Single-shot launchd timer, 10% drain & correlated-latch check |
| **Claude Code** | Post-reactivation resume on `claude` worktree once owner-verified quota reset clears latch | Never probed while `quota_exhausted` |
