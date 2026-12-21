# Deterministic size and quota enforcement

The [21 December review](../egm/a13-review-20261221/consolidated_review_report.md)
found blockers in this historical draft. A13 remains mandatory. Follow the
[constitution](../CONSTITUTION.md), [size policy](../engineering/sizecoding.md)
and [routing policy](../engineering/model-routing.md) for current work.
The original plan below needs revision and owner approval.

A check of each source file misses oversized features spread across files.
A dispatch decision made before a quota update can race with a second peer
or a child agent. Build two small project-local checks. Reuse the native
Nix build graph and Herdr transport. Keep all engineering tooling out of the
installed desktop.

## Size validator

Use the [manifest schema](../engineering/functional-modules.schema.json) and
[manifest](../engineering/functional-modules.json). A module declares its ID,
responsibility, interfaces, test paths, exact repository-relative owned source
paths, first-party and upstream edges, and output declarations per build
variant. Each output identifies a flake build output and relative paths
for generated configuration, generated logic, executables and other files
delivered for that module. Host and feature variants are measured independently
against the cap. Multiple build outputs contributing to one variant are
summed. A source-only module has an empty output list with its rationale in
the interface declaration. Authored build and test code also needs ownership.

1. Reconcile the manifest with all candidate files in Git, including hidden
   files, and classify governance data, docs, inert assets and reference
   material explicitly. Reject missing files, unclassified or multiply
   owned implementation, duplicate module IDs or output declarations,
   invalid dependency references and cycles. Resolve symlinks against
   declared ownership and count their payload, rejecting unknown targets
   and source paths escaping the checkout. Exemptions are limited to their
   documented purposes. CI flags new or modified executable content and
   generation entry points under exempt paths for accounting review.
2. Sum authored content with byte counts from the exact candidate sources.
   Measure every declared output in its uncompressed form. Group files even
   when several derivations or activation outputs provide the implementation.
   Count generated source and scripts at the point they are produced or
   consumed, including Nix-generated activation commands and transient
   implementation used to compile a release helper. Independently count
   release executable bytes. A compressed bundle must expose its uncompressed
   payload or the size gate fails. Count each logical deployed file once per
   variant and account for all contributors to shared generated files.
   Prefer measurable per-module outputs for new code. Where a shared output
   cannot be partitioned reliably, measure the complete output at the
   boundary that owns it and make its inputs explicit.
3. Compare the declared outputs against the build and delivery graph. The
   check must consume real first-party deployment and generation outputs,
   because a second hand-written list could omit the same output. Bind the
   initial flake's activation, package and configuration assembly to that
   inventory. Test undeclared files inside an output and outputs omitted from
   the manifest. Dynamic code built outside that graph is an accounting
   failure. Treat semantic classification of docs, assets and module
   boundaries as an independent review responsibility.
4. Fail for missing required measurements and every per-module or per-release
   result above 65,536 bytes. Report exact bytes, delta from the reviewed
   baseline and first-party dependency closure totals with shared paths
   deduplicated. Report Nix closure NAR sizes, asset totals and store growth
   separately from raw implementation bytes. CI requires a reviewed baseline
   update with justification for material growth. Use comparable profile and
   host scopes between baseline and candidate.

## Shared dispatch guard

Use one explicitly initialized, private local state location within the Git
common directory shared across all Herdr worktrees. Seed it from the checked-in
[cached availability snapshot](../engineering/availability.json), preserving
hard blocks. Separate repositories or remote hosts without access to the same
lock and registry are ineligible for dispatch until a shared mechanism is
approved. There is no daemon. Uninitialized, corrupt or incompatible state denies
dispatch.

Store one versioned registry snapshot behind an OS file lock. The snapshot
contains routes linking stable opaque harness, provider, account, model,
session and pool IDs, including the native-subagent mapping. Maintain
separate fields for activity (available, working, draining, checkpointing),
latched state (paused due to low quota, quota exhausted, model unavailable,
authentication failed, provider unavailable, unknown, explicitly reactivated),
and context state. Store quota observations with scope, window, percentage
or unknown, source, observed time, expiry, reliability and optional reset.
Record paid continuation status, recovery evidence and single-use authorization,
task and integration ownership, and dispatch reservations in the same state.
Use temporary-file write, flush, atomic replacement and parent-directory sync
before returning a durable update. Use a dedicated lock file that stays in
place across snapshot replacement.

A dispatch operation resolves the exact target and acquires the lock. It
validates action type, scope membership, test/review independence, quota and
context state, verifies the specific session binding and reserves the applicable
pools. Keep one ordinary external delegation in flight per overlapping pool
in the first implementation. Check dependency scopes and blocks again at the
transport boundary. Serialize acceptance by the transport with lock-protected
state updates, using a bounded, immediate transport submission with no wait
for model completion. If native delegation requires a separate hook step,
prove that the hook can veto before inference and that a concurrent trip
invalidates unused authorization. Otherwise leave that route disabled.

Persist a unique dispatch intent before sending. A send with ambiguous outcome
keeps the reservation unresolved and disables replay until locally reconciled.
Record an exhaustion, unavailable model, provider failure or auth failure
from trusted local evidence as a scoped latch as soon as observed. An already
accepted request cannot be retroactively prevented. Quiesce or cancel in-flight
work only through verified local controls that require no additional inference.
Tests must cover event ordering on both sides of transport acceptance.

Apply the same gate to assignments, review requests, status requests,
health checks, wakeups, automated retries and native subagent invocations,
including pstack paths. Use an allowlisted transport with explicit arguments
and target binding. Direct pane input, raw Herdr RPC and unguarded provider
requests are outside the supported project path. Project-local tooling cannot
intercept unrelated chats, direct human input, or arbitrary harness-internal
calls. Block project dispatch for any route whose preflight or hook coverage
cannot be demonstrated. Polling and retries are disallowed. Recovery uses a
latched block, trusted evidence or a single-use human authorization. Persist
consumption before any recovery check and keep the route blocked after a failure
or ambiguous outcome. Follow the [model-routing policy](../engineering/model-routing.md).

### Herdr transport on version 0.9.5

The installed prompt schema accepts a target string, text and optional
wait parameters. The released resolver interprets targets as pane addresses
or live names. The server checks the occupant it currently resolves. The
request cannot assert that this occupant and its session generation are
the specific ones the quota guard checked earlier. A registry lock does not
control replacement of the pane occupant or reuse of an agent name.

Keep automated prompt transport disabled for this version. The initial
guard can protect local claims from a shared queue. Already active eligible
peers can claim work without waking another agent. Add prompt transport only
when the exact checked identity can be bound across validation and
submission and that property passes replacement and alias-reuse tests.
This is a proposed implementation constraint pending EGM review.
[Installed-version resolver](https://github.com/herdrdev/herdr/blob/2ecf19a92fc3a7fff75b6ce3655ef04f4625ec01/src/app/terminal_targets.rs#L74),
[installed-version prompt validation](https://github.com/herdrdev/herdr/blob/2ecf19a92fc3a7fff75b6ce3655ef04f4625ec01/src/app/api/agents.rs#L141).

## Checkpoint and ownership

Persist checkpoint records under the same private state location. Complete a
checkpoint file durably before referencing it from the registry, then update
ownership in one locked transaction. Interrupted writes leave either the old
valid checkpoint and ownership or a completed new record. Unreferenced
checkpoints are reconciled locally. An unresolved checkout remains reserved.
Use the [handoff protocol](../engineering/handoff.md) for the exact fields
and safety rules. The Git ledger summarizes tasks and decisions. Dynamic
ownership uses the shared registry so worktree copies of the ledger cannot
race each other. An integrated task ID is closed to new claims. File a follow-up
under a new ID so the original candidate, review and integration record stay
intact for later peers.

## Alternatives for review

- Per-file source caps miss functional module totals and generated logic.
  A functional manifest couples ownership to build outputs and can drift
  if CI checks only the manifest itself.
- Pure Nix checks cover build outputs but do not cover early repository-wide
  source inventory or coordination code before a flake exists. A small
  local tool accepts the same inputs from Nix and CI.
- One local snapshot and OS lock fit the existing shared-worktree topology.
  SQLite is a reasonable alternative if documented crash and locking tests
  show the file approach is too fragile. A daemon or a distributed service
  adds state and resource costs without current evidence of need.
- Harness-only policies cannot guarantee a pre-send veto. A project
  dispatcher covers cooperating call sites. Supported hooks can extend
  coverage only after local version and mocked veto verification.

## Detailed implementation plan

1. Review and approve the module inventory, output coverage and shared registry
   transaction model. Confirm the list of authorized dispatch entry points,
   evidence freshness per source, and whether each native hook is enforceable.
2. Add `tools/check-size.py` and `tests/test_size.py` using existing Python
   standard-library tooling for byte accounting and fixtures. Update the
   module manifest to own and gate the checker and test code. Prefer built-in
   Nix outputs for generated paths. Register the check in the first
   `flake.nix` and the CI workflow for that candidate. Update the baseline at the
   first measured deployment and record each output variant.
3. Add `tools/quota-guard.py` and `tests/test_quota_guard.py` using standard
   library file locking and atomic writes on supported POSIX hosts. Start with
   guarded local task claims and leave prompt and native dispatch disabled
   until their identity binding and veto paths are verified. Add only adapters
   justified by that evidence. Run offline fixtures before
   considering authorized live verification.
4. Keep both gates under the same size policy. Measure and record each phase
   of validation in the ledger. Require independent exact-candidate review
   before integration and owner approval before deployment. See the
   [acceptance cases](../engineering/acceptance.md).
