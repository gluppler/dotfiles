# Engineering acceptance tests

Required cases for the [enforcement proposal](../proposal/engineering-enforcement.md).
These are specifications for fixtures and evidence. Test execution is tracked
in the [ledger](../PROGRESS.md).

## Size gate

| Fixture | Expected result |
| --- | --- |
| Authored module totals of 65,535, 65,536 and 65,537 bytes using more than one file and multibyte characters | First two pass, last fails. Report raw bytes. |
| Equivalent uncompressed generated totals and release executables at all three boundaries | Same pass/fail for each measurement, independently of authored size. |
| Embedded shell, generated activation logic, compiled helper, shader disguised as an asset | Count implementation under its owning module or fail incomplete classification. |
| Compressed payload and oversized generated output missing from manifest | Measure inflated payload. Missing output fails the coverage gate. |
| Manifest omits hidden source, new builder output or a supported profile | Fail before reporting compliance. |
| Duplicate source, missing path, escaped symlink, unresolved dependency, dependency cycle | Fail with the owner or path identified. |
| Shared dependency in a diamond graph and oversized dependency | Count closure bytes once. Fail the oversized dependency regardless of parent size. |
| Legitimate pinned upstream, lockfile, offline docs, classified inert asset | Exclude the authorized exemption from implementation totals and report metrics separately. Fail asset category over budget. |
| Candidate changes raw size, dependency closure, count or asset budget | Report the delta against the recorded baseline. Material increases require justification and review. |
| Flake check and CI exercise the same fixtures | Authored and generated checks fail CI for a violating candidate. |

## Quota guard

Use disposable state and task fixtures with stub provider and Herdr
transports, fake clocks and captured outbound calls. Check both decisions
and transport call counts.

| Fixture | Expected result |
| --- | --- |
| Fresh verified allowance above 10%, permitted route and authorized work | Allow eligible task within budget. |
| Exactly 10%, just above 5%, exactly 5%, and predicted cross of the reserve | Drain at 10% and above 5%. At 5% or predicted crossing, enter checkpointing. No substantial intake in drain and no work dispatch in checkpointing. |
| Unexpected exhaustion, auth failure, unavailable model or provider | Immediate persistent block at correct scope. All affected prompts, status requests, health checks and wakeups make zero sends. |
| Missing, stale or contradictory telemetry | Preserve applicable hard blocks, deny unsafe automated work, avoid fabricating percentages. |
| Multiple applicable windows, provider limits and model-group exhaustion | Minimum applicable allowance wins. All overlapping models are blocked when the shared pool is exhausted. |
| Native subagent sharing a parent pool or without verified mapping | Block shared exhausted pool and unknown route before launch. Include pstack paths where supported. |
| Pane occupant or agent alias changes after quota validation and before prompt submission | Zero sends to the replacement. Unbound transports fail closed. Local claims neither wake nor prompt peers. |
| Concurrent dispatch and trip, overlapping pool requests, duplicate request ID | At most one accepted send for the slot and none after committed block. Uncertain sends remain reserved and are never replayed. |
| Shutdown with dirty checkout, incomplete validation and pending reviews | Persist required handoff fields, preserve files, leave integration unapproved and release ownership only after durable state. |
| Interrupted checkpoint and concurrent transfer | Retain last valid state. One eligible takeover or reserved worktree, with no dependence on acknowledgement from unavailable peer. |
| Reset time reached without trusted evidence | Remain blocked with zero polling, retries or automatic outbound requests. |
| Trusted scoped recovery event, explicit human reactivation, or authorized check | Reactivate only the verified scope. One supported check at most when necessary. |
| Failed or interrupted verification | Remain blocked. No replay, replacement session or follow-up probe. |
| Context exhaustion with healthy quota | Block the affected session path and checkpoint. Keep quota state separate. |

An offline mock pass establishes guard behavior at its public entry points.
Record any live checks by installed harness and version, scope, observed
transport behavior and coverage. Never deplete real quota for testing.
Verify required no-poll/no-retry behavior with fake time and zero captured
outbound calls after state changes. Verify T14 runtime budgets and interaction
parity separately on authorized hardware. See the
[resource budgets](resources.md).

## Workstation release compatibility

Audit every configured component against its current official documentation and
the documentation for the version shipped by the candidate. Record the
installed version, the upstream references, the interfaces the dotfiles use,
and the result in the release evidence. Include settings, options, binding
actions, runtime APIs, and command-line flags. Record any deliberate divergence
and the validation that supports it. Keep open findings in the
[progress ledger](../PROGRESS.md).

Evaluate the exact candidate in the x86-64 guest with Nix warnings treated as
errors. Run the repository tests with Python and Node deprecation warnings
treated as errors. Build the stock system, then exercise each changed path
through the installed session and check its logs for deprecations. Run the
applicable checks for optional profiles when they ship in the same release.

```sh
NIX_ABORT_ON_WARN=1 nix flake check --all-systems --no-build --no-write-lock-file
```

Treat a confirmed deprecation in the shipped configuration or a used interface
as a release blocker. Record the replacement and rerun the checks against the
new candidate. Keep the lockfile pinned through validation. Evaluate any
required dependency update as a separate change against its release notes.

The NixOS Limine module still defaults to its deprecated Python installer.
The workstation and its evaluation profiles select `limine-install-ng` through
`boot.loader.limine.enableNg`. The flake checks assert that selection because
the old default emits no evaluation warning. Retest normal boot and the
recovery entry after changing the installer. [Pinned NixOS Limine module](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/system/boot/loader/limine/limine.nix),
[current NixOS Limine module](https://github.com/NixOS/nixpkgs/blob/master/nixos/modules/system/boot/loader/limine/limine.nix).
