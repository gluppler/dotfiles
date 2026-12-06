# 24/7 Continuous Self-Improving Autonomous Loop

Per **[Decision 0020](../decisions.md#0020--non-negotiable-autonomous-execution-highest-to-lowest-priority-ordering-and-zero-stall-defect-queueing-owner-directive-2026-12-07)** and **[Decision 0021](../decisions.md#0021--247-continuous-self-improving-multi-agent-autonomous-loop-across-all-peers-and-worktrees-owner-directive-2026-12-07)**, all eligible peers (`Claude Code`, `Codex CLI`, `Google Antigravity CLI`) execute continuously 24/7 for authorized reversible engineering work until the entire task queue in [docs/PROGRESS.md](../PROGRESS.md) is empty and every deterministic gate passes on canonical `main`.

## Inviolable Stop Gates (Explicit Owner Authorization Required)

Even in 24/7 autonomous mode, no peer may bypass:
- `docs/CONSTITUTION.md` edits, unapproved new-architecture design gates, physical hardware deployment, `/boot` or partition changes, `git push`, or committing `<primary_worktree>/kingdom-hearts/`.
- Quota limits and latches (`<= 5%` shutdown reserve, `<= 10%` drain mode permitting only `small_safe`/`checkpoint`, `missing_or_stale_telemetry` fail-closed handling, zero automatic probes of latched scopes per [CONSTITUTION.md](../CONSTITUTION.md) §§27, 28, 31).

## Loop Execution Cycle

1. **Quota & Eligibility Gate:** Run `python3 -B tools/coord.py evaluate-route --route <route_id> --action work`. If `<= 10%` drain mode is reported, restrict to `small_safe`/`checkpoint`. If `<= 5%` or latched (`quota_exhausted`/`paused_due_to_low_quota`) or `missing_or_stale_telemetry`, immediately self-cancel any recurring wake daemon and checkpoint/stop without probing.
2. **Worktree & `main` Sync:** Fast-forward your own clean worktree to `main`. Only when `/tmp/dotfiles-nixos-vm/nixos-vm.lock` is not held by a sibling, fast-forward (`git merge --ff-only main`) strictly clean idle sibling worktrees (`git status --porcelain` empty and no `MERGE_HEAD`/`REBASE_HEAD`/`CHERRY_PICK_HEAD`). Never touch dirty checkouts.
3. **Select Highest-Priority Unblocked Task:** Inspect [docs/PROGRESS.md](../PROGRESS.md) and `tools/coord.py status` strictly in `P0` -> `P1` -> `P2` -> ... order. If the top task is blocked by an active VM lock, keep it queued at top priority and execute the next highest unblocked task.
4. **UI & Universal Design Quality Control (Decision 0022):** Enforce [design-quality-checklist.md](design-quality-checklist.md) across every library chapter, mockup, theme, and dotfiles UI change: activate `impeccable` and `design-taste-frontend`, use real git-ignored `<primary_worktree>/kingdom-hearts/` Re:Collection wallpapers and the white Disney pointing glove cursor, include purposeful animations (`draw.py`, CSS `@keyframes` + `prefers-reduced-motion`, visibility-gated QML motion with zero idle polling) and strictly justified Charter A12 3D views, and inspect rendered PNG screenshots (`rsvg-convert`) before shipping.
5. **Self-Improving Defect Closure:** Immediately queue out-of-scope defects in [docs/PROGRESS.md](../PROGRESS.md), record structural root causes in [recurring-failures.md](recurring-failures.md), and guard with a deterministic test or gate (`python3 -B tools/check_policy.py --check-worktrees`, `python3 -B tools/check_size.py --mode head`, `python3 -B library/notes-src/build.py --check`, `python3 -B library/electronics-src/build.py --check`, `python3 -B tools/build_kh_mockups.py --check`).
6. **Command-Shape Discipline:** Run pure workspace checks/tests in standard sandbox mode first; run privileged `git`/`tools/coord.py`/`tools/check_*.py` commands as single literal commands (no shell chaining) and write checkpoint JSON directly to scratch files.
7. **Goldfish Audit & Serialized Integration:** Commit on the peer branch, obtain fresh-context independent review (`reviewer != owner`, following [CONSTITUTION.md](../CONSTITUTION.md) §24 if no independent reviewer is eligible), checkpoint + `record-review` + `integrate-candidate` into `main`, sync clean worktrees, and loop.

## 24/7 Peer Wake Mechanisms

| Peer | Continuous Wake Mechanism | Safety / Quota Guard |
| --- | --- | --- |
| **Antigravity CLI (Gemini)** | Recurring `schedule` daemon (`*/15 * * * *`, `IsDaemon: true`) checking `evaluate-route`, VM lock, and `docs/PROGRESS.md` | Must self-cancel (`manage_task` `kill`) immediately at `<= 5%` reserve, latch, or empty queue |
| **Codex CLI** | `tools/codex_wake.py` remains **disabled** for scheduled goal activation pending a verified pre-request quota gate unless explicitly owner-authorized for a single-shot wake | [telemetry.md](telemetry.md#codex-automatic-goal-continuation) |
| **Claude Code** | A recurring session `CronCreate` wake (`7,22,37,52 * * * *`) runs this cycle. It lives only as long as the Claude session and expires after 30 days, so re-arm it after a restart. | Step 1 evaluates the `5h` and `weekly` windows that `tools/claude_statusline.py` records from the documented status-line `rate_limits` payload. The wake's own reply refreshes that payload. On `missing_or_stale_telemetry` the wake checks once more as a later local read. If the state is still stale, or it reaches `<= 5%` or a latch, the wake checkpoints and deletes itself with `CronDelete`. Never probed while `quota_exhausted` |
