# Size and quota enforcement review · 21 December 2026

**Hold the draft for revision.** Keep the [Phase 1 implementation](../phase-1-enforcement-review.md)
and its recorded approval. The old plan would create a second coordinator
and a test directory that blocks validation. The most urgent gaps in the
running workflow concern the identity of the quota source and the recipient
of a wake.

Codex ran EGM 0.2.0 against the [proposal](../../proposal/engineering-enforcement.md)
at `9d2c8ca57c18c5c6f8df28c052e09e438e5f1540`. The [prior ledger](../../PROGRESS.md#prior-ledger-2026-12-03)
named `ae284d2a8d6783f4115e0a5aa6a304bea141e52c`. The only subsequent
change to the target before review added the rule against reopening
integrated tasks. The current review includes that rule. It does not grant
retrospective approval to the earlier commit or authorize a new design.

## Evidence

The ten reviewers used separate fresh contexts and clean checkouts of the
same revision. Each ran `gpt-6.2-sol` at medium effort behind the manual
Codex admission check. No reviewer failed. The review did not verify
exclusion of host instructions, native hook enforcement or the two external
Herdr source links. Ranges below refer to the reviewed file before its
review notice. The design occupies lines 1–164 and the plan 165–185.

| Stage and report | Reviewers | Findings |
| --- | --- | ---: |
| [5 · Initial review](zoom_out_report.md) | Zoom Out and Inventive Catalyst | 7 |
| [6 · Comprehension](comprehension_report.md) | Comprehension, target alone | 12 |
| [7 · Critique](critic_report.md) | Design, structure and style | 16 |
| [8 · Intermediate review](intermediate_zoom_out_report.md) | Zoom Out with earlier reports | 7 |
| [9 · Readiness](implementation_readiness_report.md) | Implementation, codebase and style | 17 |

Codex then ran three local reproductions with disposable state. No test
contacted a provider, sent a prompt or used the live registry as a fixture.

- With only the project record, 4% triggered checkpoint mode. A newer
  unrelated record at 80% allowed work. A different quota bucket or
  event type supplied no allowance. A missing session header and a
  different issuer each allowed the 80% reading in separate tests.
  See [the selector](../../../tools/peer_telemetry.py) lines 53–98 and 142–178.
- Ordinary initialization preserved the registry byte for byte. Forced
  initialization reset the synthetic task, reservation, checkpoint index
  and consumed-permission counts from one each to zero. It also cleared
  the synthetic quota block. This test covered the index only.
  See [the coordinator](../../../tools/coord.py) lines 158–215.
- A fixture with one Python test, six stand-in checks and an independent
  approval naming the exact SHA integrated without a Pstack run record.
  The approval digest protects the submitted record. It cannot establish
  that a required reviewer ran. See coordinator lines 871–893 and 1196–1240.

## Traceability and next work

The 59 findings overlap. Each row gives the highest severity among its
sources. C numbers refer to the numbered comprehension findings. Headings
and line ranges identify the [reviewed proposal](../../proposal/engineering-enforcement.md).

| Priority | Review findings | Proposal section | Required outcome |
| --- | --- | --- | --- |
| 🔴 Blocker | Z2, C10, D1, S3, W2, M1, R2, K6, V3 | Herdr transport, 117–131, and Detailed implementation plan, 176–181 | List the ordinary transport ban, inbox exception, one-shot goal change and manual native gate separately. Verify the checked identity at submission and leave uncertain recipients queued. |
| 🔴 Blocker | I2, C7, D2, M2 | Shared dispatch guard, 72–103 | Bind each reading to the intended session or a verified shared pool. Keep unresolved charges per window. The mixed-session fixture must never raise eligibility from unrelated evidence. |
| 🔴 Blocker | Z1, C1, S1, W6, M3, K1, K2, V1 | Introduction, 3–10, and Detailed implementation plan, 167–181 | Extend the existing coordinator and checker. Retain one registry and `dev/tests/`. The candidate runner rejects two test roots at coordinator lines 1115–1117. |
| 🔴 Blocker | C6, S4, M4, R1 | Shared dispatch guard, 64–84, and Checkpoint and ownership, 135–147 | Preserve live tasks, reservations, permission history and hard blocks across initialization. Restrict trusted writes. Test recovery without touching shared state. |
| 🔴 Blocker | Z5, M5, K3 | Herdr transport, 126–130, and Detailed implementation plan, 176–181 | Define which action admits work and bind its quota decision to that transaction. Checkpointing and reading local messages must remain possible during a pause. |
| 🔴 Blocker | Z4, I1, C3, D3, M6, R3, R5, K4, K5, K7, V2 | Size validator, 14–53, and Detailed implementation plan, 167–185 | Specify evaluated Nix roots and supported variants. Reconcile them with declared ownership, including shared outputs. Reject a missing root and keep the existing candidate checks working during the change. |
| 🟡 Major | Z3, C2, D4, S2, W1, R4, V4 | Size validator, 22–60 | Show independent source, generated and executable limits. Retain the checkout-only qualification test and report every measured module. |
| 🟡 Major | C4, C5, M7, K8 | Size validator, 54–60 | Record revision, variant, bytes, assets and serialized Nix closure size separately. Define the comparison rule and what happens when the baseline is absent. |
| 🟡 Major | C8, C9, D5, W3, W4, W5 | Shared dispatch guard, 86–115 | Define acceptance and trusted evidence for settlement. Never repeat an uncertain send. A blocked provider must receive no automatic checks. |
| 🟡 Major | C11, C12 | Checkpoint and ownership, 135–147, and Detailed implementation plan, 182–185 | Name the active task, checkout and temporary integration owner. Identify the exact candidate, applicable Pstack evidence, approved SHA and landing commit. |
| 🟢 Nit | W7 | Herdr transport, 131 | Remove the duplicate draft label in the next revision. |

The local [acceptance cases](../../engineering/acceptance.md) distinguish
offline checks from live evidence. The existing flake measures selected
deployed outputs, although all 76 module output lists were empty in
the [manifest](../../engineering/functional-modules.json) at this revision.
Neither observation establishes full artifact coverage.
The two pending designs for session binding and Pstack evidence remain
separate [work items](../../PROGRESS.md#active-work-handoff).
