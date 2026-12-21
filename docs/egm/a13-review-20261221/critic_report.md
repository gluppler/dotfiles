# A13 design critique

The reviewers read lines 1–164 of the [proposal](../../proposal/engineering-enforcement.md)
at `9d2c8ca57c18c5c6f8df28c052e09e438e5f1540` with its local context.
These findings concern the design. Existing implementation reviews stand.

## Design

| ID | Severity | Section and lines | Finding and check |
| --- | --- | --- | --- |
| D1 | Blocker | Shared dispatch guard and Herdr transport, 105–131 | The draft requires a session match, yet [peer wake](../../engineering/telemetry.md#peer-wake-submission) still addresses a pane. A replacement can receive the prompt. Define the owner-approved exception separately. Verify that an unsupported target receives no prompt and keeps its inbox item. |
| D2 | Blocker | Shared dispatch guard, 72–95 | Verifying the recipient alone leaves the source of quota readings uncertain. The [two-session fixture](../../engineering/telemetry.md) let an unrelated 80% observation hide a project reading of 4%. Require a proven session or shared allowance before using a reading for dispatch. |
| D3 | Major | Size validator, 14–53, and Alternatives for review, 149–156 | Compare the curated checks with the cost of checking the evaluated deployment graph. Require failure when a whole output, contributor or profile goes missing. |
| D4 | Major | Size validator, 23–60 | Apply the checkout-only eligibility test to the exact candidate. Repeat with a tracked Nix reference to the same oversized tool. Report its bytes in both cases. |
| D5 | Major | Shared dispatch guard, 86–103 | Define who can settle an uncertain submission and what evidence suffices. Test a crash before the send and a timeout after acceptance. Keep unaccounted quota charges and prevent replay. |

## Structure

| ID | Severity | Section and lines | Finding |
| --- | --- | --- | --- |
| S1 | Major | Introduction, 3–10, and Herdr transport, 126–130 | Name the existing tools, proposed changes, first milestone and excluded workflows together. |
| S2 | Major | Size validator, 22–23 and 54–60 | Make the [checkout-only rule](../../engineering/sizecoding.md#module-boundary) visible at the cap decision. |
| S3 | Major | Shared dispatch guard, 105–131 | Separate the ordinary prompt ban, manual native reviewer gate, peer wake and one-shot goal change. Give each its own acceptance condition. |
| S4 | Major | Shared dispatch guard, 72–103, and Alternatives for review, 149–163 | Identify trusted writers, the effect of local state corruption and how long an unresolved reservation blocks other work. |

## Wording that changes the expected behavior

| ID | Severity | Section and lines | Revision needed |
| --- | --- | --- | --- |
| W1 | Major | Size validator, 23–33 and 54–55 | Explain when a measured checkout tool is subject to the hard cap. |
| W2 | Major | Herdr transport, 126–131 | State whether the proposal changes the existing inbox notice exception and where the alias-reuse test applies. |
| W3 | Major | Shared dispatch guard, 97–98 | Settlement can release a reservation. It must never replay the original uncertain request. |
| W4 | Major | Shared dispatch guard, 105–115 | Distinguish cached reads and permitted refreshes from attempts to probe a blocked provider. |
| W5 | Major | Shared dispatch guard, 112–115 | Keep the latch while using the single authorized check. Consume the permission before attempting it. List direct reactivation and trusted independent recovery as separate routes. |
| W6 | Major | Introduction, 3–10, Size validator, 46–53, and Alternatives for review, 154–156 | Identify the current flake and the work beyond the [Phase 1 result](../phase-1-enforcement-review.md). |
| W7 | Nit | Herdr transport, 131 | Drop the repeated draft label. It adds no transport condition. |
