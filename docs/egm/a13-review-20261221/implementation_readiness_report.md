# A13 implementation readiness

Three fresh reviewers assessed the [Detailed implementation plan](../../proposal/engineering-enforcement.md#detailed-implementation-plan)
at `9d2c8ca57c18c5c6f8df28c052e09e438e5f1540`. Lines below refer to
that plan. The plan cannot be implemented as written.

## Implementation review

| ID | Severity | Lines | Required change |
| --- | --- | --- | --- |
| R1 | Blocker | 167–169, 176–181 | Keep `tools/coord.py` as the sole registry owner. Specify each state and interface change and preserve existing blocks, charges, claims, checkpoints and reservations. |
| R2 | Blocker | 167–169, 176–181 | Give each authorized path, manually gated path and disabled path its own entry point, denial point and test. Include the peer, native reviewer and one-shot goal paths. |
| R3 | Major | 170–175 | Replace pre-flake instructions with a list of actual files and existing checks to change. Name any proposed new CI workflow and the baseline update rule. |
| R4 | Major | 170–175, 182–183 | Keep Git-aware checks separate from deployed-output checks. A Nix reference can change the tool's exemption. |
| R5 | Major | 172–185 | Specify which evaluated roots produce the inventory, how it reaches the checker and what ends each phase. Separate local required tests from optional authorized live checks. |

## Codebase verification

| ID | Severity | Lines | Evidence at the reviewed revision |
| --- | --- | --- | --- |
| K1 | Blocker | 170–173 | The checker is `tools/check_size.py`. Adding `tests/test_size.py` beside `dev/tests/` would fail the [single test root rule](../../../tools/coord.py) at lines 1115–1131. Extend `dev/tests/test_size_gate.py`. |
| K2 | Blocker | 176–180 | Coordinator lines 82–215 and 622–726 already implement storage, admission and reservations. Another guard with another lock would leave existing callers outside its transaction. |
| K3 | Blocker | 176–181 | Coordinator lines 820–868 and 1488–1513 check the owner and revision. A peer name cannot identify an eligible route by itself. Define the route, action and cost at admission, including stale, ambiguous, blocked, draining and context-exhausted cases. Test ownership remains unchanged on denial. |
| K4 | Blocker | 173–175, 182–185 | [The flake](../../../flake.nix) already imports [Nix checks](../../../dev/nixos-checks.nix) for system and Home Manager outputs. The named CI workflow has no tracked counterpart. The coordinator runs the local checks. |
| K5 | Major | 167–175 | All 76 module output lists are empty. Populating one without supplying the checker with output data would fail candidate validation. Change the producer and consumer together. Compare the actual assembly against the declarations and test omissions. See `tools/check_size.py` lines 370–435 and 613–621. |
| K6 | Blocker | 167–169, 176–181 | Generic dispatch accepts local callbacks only. The [peer sender](../../../tools/peer_ping.py) can issue a prompt. Specify the one-shot and manual paths separately, including the source-specific expiry checks. |
| K7 | Major | 167–185 | For each phase list the allowed changes, commands, failure conditions and evidence. Distinguish source validation from native builds. |
| K8 | Major | 174–175, 182–185 | The historical baseline is prose. The checker's optional JSON comparison covers source bytes and count. Define the comparison revision, profiles, variants, closure and asset keys and missing-baseline outcome. |

## Reading the plan

| ID | Severity | Lines | Change the reviewer requested |
| --- | --- | --- | --- |
| V1 | Major | 170–176 | Replace the two obsolete creation instructions with the current tool and test paths, or label the original instructions as historical. |
| V2 | Major | 173–175 | Identify the current stock flake checks and define when to record and update each baseline. |
| V3 | Major | 176–181 | Specify the identity check for each prompt and the pre-launch decision for native work. Identify each approved exception. |
| V4 | Major | 172 and 182 | Distinguish test paths from source paths and ownership from cap eligibility in the manifest. |
