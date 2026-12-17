# Model routing and quota circuit breaker

Claude, Codex and Gemini are equal peers. Choose an eligible peer or native
subagent by task fit, independent-review requirements and verified quota.
Use the lowest suitable reasoning effort and avoid tasks likely to consume
the shutdown reserve. A model, effort, session, harness or worktree change
supplies no evidence of an independent allowance. Alternatives require
verified independent quota and authorized access. Disable paid continuation
where supported. No additional expenditure, OMP or replacement provider is
authorized.

## Shared availability

Use the [cached registry](availability.json) as the initial evidence for the
shared local registry specified in the [enforcement design](../proposal/engineering-enforcement.md).
Track harness, provider, account scope, model, shared quota pool, session and
native subagent separately. Herdr lifecycle is separate from quota. An idle
pane or a completed task establishes neither availability nor reactivation.

Record short-window, weekly, daily, model, model-group, provider and authorized
budget limits where supported. Record observation time, provenance, reliability,
scope, applicability and expiry for each. Normalize fresh, applicable figures
to remaining percentages. Use their minimum, without rounding across a
threshold. Missing data stays unknown. If an applicable binding dimension
cannot be established, automated scheduling fails closed. An owner-supplied
scoped, expiring verification may support bounded manual work if exact
telemetry is unavailable. It carries no invented percentage and cannot
override a known restriction. Track context exhaustion separately from quota.

| Effective allowance | State | Actions |
| --- | --- | --- |
| Above 10% | Available or working | Eligible tasks and bounded delegation, passive telemetry, regular checkpoints |
| Above 5% and at or below 10% | Draining | Stop substantial intake, costly research, long reviews and unnecessary delegation. Finish only small safe edits, quiesce shared-pool work and prepare handoff. Record state locally. |
| At or below 5%, or earlier if the next request risks crossing the reserve | Checkpointing, then paused due to low quota | Stop intake, implementation, research, reviews and new design. Use only the inference required for safe shutdown, then cease requests. |

On 2026-12-09 the owner authorized work, reviews and delegation on every
eligible route while its verified included allowance is positive. The exception
expires at 23:18:55 MYT on 2026-12-13, when the normal thresholds return.
Dispatch requires fresh trusted telemetry, an available route, verified
shared-pool eligibility and an estimated cost within the remaining allowance.
Zero allowance and existing circuit breakers block dispatch. Keep checkpointing
throughout the week so a final reply is optional when the provider quota ends.

The owner renewed the exception for `codex:current-codex-session` on
17 December 2026, from 16:13:20 MYT until 00:00 MYT on 18 December.
Work, reviews and native delegation can use the remaining included
allowance during this window. Estimates must fit, the route must be
available and fresh observations must show a positive balance.
The exception leaves the other peers, automatic wake checks, provider
limits and the ban on paid continuation unchanged.

## Trip and reactivation

Immediately latch quota exhaustion, model unavailability, authentication failure
or provider failure at the affected scope, and propagate to all dependent
models and native subagents. Apply the broadest plausible matching scope
when the report is ambiguous. Stop prompts, tasks, review requests, pings,
status checks for recovery, retries, replacement sessions and native
delegation. A local cached read is allowed. No polling, timed retry or
backoff is permitted. Record reset times as informational evidence.

Only an explicit human reactivation, a trusted independent recovery event
for the affected scope, or a human-authorized availability check can unlock
recovery. Record the authorization or event. If verification is necessary,
make at most one supported check for that authorization. Keep other actions
blocked while checking. Failed or interrupted verification leaves the block
in place. Clear only the verified scope and keep all other applicable blocks.
Fresh telemetry from a successful, authorized check can establish eligibility
for its own route after an older quota block on a possibly related route.
A passive reading can move a reported reset back by one second while usage
continues. Verified local Codex readings from the same source allow up to two
seconds. The guard retains the later reset and rejects any increase in reported
allowance before it. Each quota window keeps every unresolved charge. A settled
or reconciled charge stays in effect until a newer sample arrives for that window.
The related route stays blocked. A confirmed shared account, shared quota pool,
or newer block still blocks dispatch. When the verified recovery sample expires,
the recovered route can write a checkpoint while it waits for fresh trusted
telemetry. The refresher skips provider queries during this wait. A passive
reading can restore work eligibility from the previous recovery.
Evaluate dispatch eligibility after each reactivation.
Recover canonical state, inspect the worktree, read the latest handoff, find
open tasks and coordinate with eligible peers before claiming work. Recovery
prompts need ordinary dispatch eligibility.

## Ownership

Persist checkpoints throughout work. Use explicit transfer based on the last
durable checkpoint, without requiring an unavailable peer to acknowledge it.
If safe takeover cannot be established, reserve the checkout for recovery.
Mark candidates awaiting independent review when no eligible reviewer is
available. Never promote an available peer to global lead. If all peers are
unavailable, preserve state and cease inference. See the
[shutdown protocol](handoff.md) and [telemetry record](telemetry.md).
