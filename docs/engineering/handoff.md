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
Include it in subsequent checkpoint JSON alongside `agent_identity` and
`baseline_sha`. A checkpoint outside the current claim stays on disk for
recovery and cannot replace the task candidate or the peer's current checkpoint.

Use explicit unknown values when information is unavailable. Publish the
checkpoint before releasing task or integration ownership. Update the ledger
and mark the affected agent paused due to low quota. Deliver the concise
report if possible within the reserve and stop further inference. On abrupt
exhaustion, preserve the last durable checkpoint and keep unresolved ownership
reserved. See [model routing](model-routing.md) for reactivation.
