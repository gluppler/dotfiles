# Checkpoint, graceful shutdown and handoff

Persist a local checkpoint after changes to specifications, verified references,
decisions, implementation, candidate commits, test runs, review findings,
remediation and integration. Write facts already available with local,
deterministic tooling where practical. Keep the checkpoint recoverable if quota
is lost mid-turn or a process crashes.

When entering shutdown, enter checkpointing state and stop ordinary dispatch.
Finish only small safe edits feasible within the reserve. Save unfinished
work in its own checkout, or make a local candidate commit when authorized
using explicit task-owned paths. Exclude secrets and unrelated edits.
Record dirty and untracked work explicitly and keep the checkout reserved if
its state cannot be safely transferred. Keep incomplete validation and all
mandatory independent reviews visible. Never discard work, claim unrun tests,
skip review, merge unverified candidates or deploy unfinished changes.

## Required checkpoint fields

| Record | Fields |
| --- | --- |
| Identity | Agent identity, harness, actual model, reasoning effort, task ID |
| Quota | Affected scope, last observed remaining allowance, telemetry timestamp, shutdown reason, known reset information, reactivation requirement |
| Git | Exact baseline commit, candidate commit if available, worktree path, modified files including relevant untracked paths |
| Work | Completed and incomplete requirements, architectural decisions, known defects, blocking dependencies |
| Validation | Commands, exit codes, verified results, unverified results, pending tests and independent reviews |
| Transfer | Next executable actions, work owner, integration owner, reservation or transfer state |

When a task is transferred or claimed again, keep the returned `claim_id`.
An integrated task cannot be claimed or transferred again. File follow-up
work under a new task ID.
Include it in subsequent checkpoint JSON alongside `agent_identity` and
`baseline_sha`. A checkpoint outside the current claim stays on disk for
recovery and cannot replace the task candidate or the peer's current checkpoint.

Use `tools/coord.py status` to find a task's `checkpoint_path`. The task
retains its own path when the same peer checkpoints another task. Read
the packet's `pending_reviews` for the exact candidate. After an ownership
transfer, use `transferred_from_checkpoint` until the new owner writes a
checkpoint. Older records acquire the task path on the next checkpoint
from the current claim.

Use explicit unknown values when information is unavailable. Publish the
checkpoint before releasing task or integration ownership. Update the ledger
and mark the affected agent paused due to low quota. Deliver the concise
report if possible within the reserve and stop further inference. On abrupt
exhaustion, preserve the last durable checkpoint and keep unresolved ownership
reserved. See [model routing](model-routing.md) for reactivation.

## One-shot Codex wake on macOS

For a one-shot wake that the owner has explicitly authorized, run this
command from the worktree of the reactivated Codex thread with an active
goal. Use the integrated code. Recurring scheduled activation remains
disabled on App Server 0.174.0. [Verified quota limits](telemetry.md#codex-automatic-goal-continuation)

```sh
primary=$(git worktree list --porcelain | sed -n '1s/^worktree //p')
python3 -B "$primary/tools/codex_wake.py" arm
```

The wake runs the integrated code from the primary worktree. The existing
App Server must see the exact thread and its worktree. Python needs the
installed `websockets` package. The command records the account
fingerprint and the next reported quota reset in the Git common directory,
then uses the current macOS login session's launchd to schedule one wake.
The returned time is rounded up to the next minute. Re-arm when a later
reset needs coverage. The login-session job does not survive a restart.

At the deadline the job requires a new project quota checkpoint and a
loaded, idle goal in Codex's `usageLimited` state. Write the checkpoint
through `tools/coord.py checkpoint` with `quota_scope` set to
`codex:current-codex-session`. The checkpoint writer binds the current
thread and quota block generation. The local circuit
breaker, saved goal identity and canonical specification must still
match. The wake reads ordinary included quota once, requires the same
account and a rolled window, and applies the coordinator's wake threshold
to every reported window. Run `coord.py evaluate-route --action wake`
with the recipient's route to check that threshold. The temporary allowance
for active work does not apply. A weekly-only allowance can resume a timer
armed for that weekly window. The guard keeps known windows that the reply omits and
preserves trusted readings that arrive during the quota request. A known
window with expired telemetry prevents activation. The guard checks
shared-pool eligibility before activation and again before it saves the
unblocked route after the activation response. A blocked correlated scope
prevents the wake.
No reset credit is consumed.

The timer is consumed before verification and displays an outcome via a
local macOS notification. A finished timer unloads its own launchd job,
including when notification delivery fails. The record stays available.
A failed or interrupted attempt does not retry.
The wake leaves manually paused goals and unloaded threads for the owner.
App Server 0.174.0 has no conditional goal update, so the wake checks the
goal again immediately before activation. A simultaneous external edit
between that check and the goal update remains possible.

Check the timer record in `daily-driver-state/codex-wakes/` for the
result. To cancel before the deadline, remove the login-session job with
`launchctl bootout gui/$(id -u)/<job-label>`. The job label is the timer
filename without `.json`. The saved timer is kept for recovery evidence.

[Codex App Server](https://learn.chatgpt.com/docs/app-server)
