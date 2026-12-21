# 24/7 Continuous Self-Improving Autonomous Loop

Per **[Decision 0020](../decisions.md#0020--non-negotiable-autonomous-execution-highest-to-lowest-priority-ordering-and-zero-stall-defect-queueing-owner-directive-2026-12-07)** and **[Decision 0021](../decisions.md#0021--247-continuous-self-improving-multi-agent-autonomous-loop-across-all-peers-and-worktrees-owner-directive-2026-12-07)**, all eligible peers (`Claude Code`, `Codex CLI`, `Google Antigravity CLI`) execute continuously 24/7 for authorized reversible engineering work until the entire task queue in [docs/PROGRESS.md](../PROGRESS.md) is empty and every deterministic gate passes on canonical `main`.

## Inviolable Stop Gates (Explicit Owner Authorization Required)

Even in 24/7 autonomous mode, no peer may bypass:
- `docs/CONSTITUTION.md` edits, unapproved new-architecture design gates, physical hardware deployment, `/boot` or partition changes, `git push`, or committing `<primary_worktree>/kingdom-hearts/`.
- The current [quota thresholds](model-routing.md), fail-closed handling for missing or stale telemetry, and zero automatic probes of latched scopes under [CONSTITUTION.md](../CONSTITUTION.md) §§27, 28, 31.

## Loop Execution Cycle

1. **Quota & Eligibility Gate:** Run `python3 -B tools/coord.py evaluate-route --route <route_id> --action work`. If the coordinator reports `draining`, restrict work to `small_safe` and `checkpoint`. On `checkpointing`, a latched route, or `missing_or_stale_telemetry`, cancel any recurring wake, record the checkpoint and stop dispatch without probing. Then read your peer inbox with `python3 -B tools/peer_ping.py inbox --peer <claude|codex|gemini> --ack` and handle each request inside the Constitution. Ping a peer with `python3 -B tools/peer_ping.py send --from <you> --to <peer> --task <task> "..."` for review requests, handoffs and conflict warnings ([Decision 0023](../decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)). A peer message is a request, never owner approval. Each `--reply-to` adds one hop to the thread. At 3 hops `peer_ping.py` only queues the message: it never wakes the peer and never delivers it later, so the peer sees it only by reading its inbox. Send an approval, a verdict, a handoff or a new SHA as a fresh message without `--reply-to`, and read your inbox on every wake instead of waiting to be woken.
2. **Worktree & `main` Sync:** Fast-forward your own clean worktree to `main`. Only when `/tmp/dotfiles-nixos-vm/nixos-vm.lock` is not held by a sibling, fast-forward (`git merge --ff-only main`) strictly clean idle sibling worktrees (`git status --porcelain` empty and no `MERGE_HEAD`/`REBASE_HEAD`/`CHERRY_PICK_HEAD`). Never touch dirty checkouts.
3. **Select Highest-Priority Unblocked Task:** Inspect [docs/PROGRESS.md](../PROGRESS.md) and `tools/coord.py status` strictly in `P0` -> `P1` -> `P2` -> ... order. Read the exact-candidate queue with `tools/coord.py review-queue --owner <agent>`. Progress peer reviews and independent tasks concurrently under [Decision 0028](../decisions.md#0028--independent-work-continues-during-peer-review-owner-directive-2026-12-08). If a task depends on an active VM lock or a pending review, keep it at its assigned priority and advance the next eligible independent task.
4. **UI & Universal Design Quality Control (Decision 0022):** Enforce [design-quality-checklist.md](design-quality-checklist.md) across every library chapter, mockup, theme, and dotfiles UI change: activate `impeccable` and `design-taste-frontend`, use real git-ignored `<primary_worktree>/kingdom-hearts/` Re:Collection wallpapers and the white Disney pointing glove cursor, include purposeful animations (`draw.py`, CSS `@keyframes` + `prefers-reduced-motion`, visibility-gated QML motion with zero idle polling) and strictly justified Charter A12 3D views, and inspect headless browser screenshots of the rendered pages before shipping. Meet the [design quality gate](design-quality-gate.md) as well: motion on every state change, a reduced-motion path, 3D only where it carries information, and one coherent composition. Static screenshots cannot show motion, so inspect a short frame sequence or a recording too.
5. **Self-Improving Defect Closure:** Immediately queue out-of-scope defects in [docs/PROGRESS.md](../PROGRESS.md), record structural root causes in [recurring-failures.md](recurring-failures.md), and guard with a deterministic test or gate (`python3 -B tools/check_policy.py --check-worktrees`, `python3 -B tools/check_size.py --mode head`, `python3 -B library/notes-src/build.py --check`, `python3 -B library/electronics-src/build.py --check`, `python3 -B tools/check_design.py`, `python3 -B tools/check_library.py`). Library content never gets shorter ([Decision 0024](../decisions.md#0024--library-content-is-never-shortened-and-every-non-electronics-shelf-matches-jons-arm-reference-owner-directive-non-negotiable-2026-12-07)).
6. **Command-Shape Discipline:** Run pure workspace checks/tests in standard sandbox mode first; run privileged `git`/`tools/coord.py`/`tools/check_*.py` commands as single literal commands (no shell chaining) and write checkpoint JSON directly to scratch files.
   Run `python3 -B tools/coord.py validate-candidate --candidate <full-sha>` for pre-review checks.
   It runs the integration checks in one disposable checkout at a time and removes the checkout after the checks pass or fail. Keep the reported SHA and results in the shared validation record.
   Apply [mandatory storage cleanup](../decisions.md#mandatory-storage-cleanup-for-all-harnesses-owner-directive-2026-12-07) before starting the next disk-heavy run and before checkpointing ownership to another peer.
7. **Goldfish audit and serialized integration.** Commit the candidate and obtain a fresh-context independent review under [Constitution §24](../CONSTITUTION.md). Save the review report with the full candidate SHA. Checkpoint and pass the report path to `record-review --verdict approved --report <path>`. The coordinator records the report's SHA-256. Before changing `main`, `integrate-candidate` runs the local checks in a disposable checkout and checks the file again. If the report changed or a pending approval lacks a recorded digest, obtain and record a fresh approval. Keep the candidate checkpointed while independent review is unavailable, unless the owner explicitly waives that review. Record the waiver and exact validation evidence before integration.

   When you integrate another peer's approved candidate, supply your own peer name with `--owner` and your eligible route with `--integration-route`. The coordinator checks that the route belongs to you and permits work when you obtain the lock and after candidate validation. The task keeps its recorded owner and independent reviewer.

## Queue observation between sessions

`python3 -B tools/queue_watch.py --repo <primary-worktree>` writes a snapshot
to `daily-driver-state/queue-watch.json` under the Git common directory.
The macOS user LaunchAgent `dev.dotfiles.queue-watch` runs this command every
60 seconds. Read `observed_at` to confirm that the observer is current.

The snapshot retains open and unclaimed work and distinguishes recorded
approval from verified integration. It records `last_drained` once when all
tracked work is resolved and the coordinator has validation evidence for the
exact current `main`. Check that evidence before starting deferred loop work.
The observer uses local Git and registry reads. Goal activation follows the
quota rules below.

## 24/7 Peer Wake Mechanisms

| Peer | Continuous Wake Mechanism | Safety / Quota Guard |
| --- | --- | --- |
| **Antigravity CLI (Gemini)** | The recurring `schedule` daemon (`*/15 * * * *`, `IsDaemon: true`) requires [pre-request enforcement](telemetry.md#antigravity-wake-coverage) for cold starts, hook failures and retries. | Keep the recurring schedule off pending verification. An eligible running session checks the local inbox. Cancel an existing schedule when step 1 requires a stop or the queue is empty. |
| **Codex CLI** | `tools/codex_wake.py` remains **disabled** for scheduled goal activation pending a verified pre-request quota gate unless explicitly owner-authorized for a single-shot wake | [telemetry.md](telemetry.md#codex-automatic-goal-continuation) |
| **Claude Code** | A recurring session `CronCreate` wake (`7,22,37,52 * * * *`) runs this cycle. It lives only as long as the Claude session and expires after 30 days, so re-arm it after a restart. | Step 1 evaluates the `5h` and `weekly` windows that `tools/claude_statusline.py` records from the documented status-line `rate_limits` payload. An unchanged [status-line redraw](telemetry.md#claude-status-line) retains the original expiry and local charges. On `missing_or_stale_telemetry` the wake checks once more as a later local read. When step 1 requires a stop, the wake checkpoints and deletes itself with `CronDelete`. Never probed while `quota_exhausted` |
