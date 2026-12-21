# A13 initial design review

Two independent reviewers read the [proposal](../../proposal/engineering-enforcement.md)
at `9d2c8ca57c18c5c6f8df28c052e09e438e5f1540`. The design ends at line 164.
The implementation plan starts at line 165. The two external Herdr source
links were outside this unattended review. Paths below start at the repository root.

## Zoom Out

| ID | Severity | Proposal section and lines | Finding |
| --- | --- | --- | --- |
| Z1 | Major | Detailed implementation plan, 167–181 | The plan creates competing checkers. [Phase 1](../phase-1-enforcement-review.md) already delivered the coordinator and size checker. Start from `tools/coord.py`, `tools/check_size.py` and `dev/tests/`. |
| Z2 | Major | Shared dispatch guard, 105–130, and plan, 176–181 | A blanket ban on prompt transport misses the approved peer wake by pane ID and the separate one-shot Codex goal change. List the paths, permission and remaining identity races from Decisions 0021 and 0023. Preserve inbox delivery without waking a peer. |
| Z3 | Major | Size validator, 22–33 and 54–60, and plan, 182 | The draft applies the cap to every tool. The recorded constitution and Decision 0030 distinguish checkout-only tools. Test eligibility against tracked Nix references before applying any exemption. Keep ownership and growth reports. |
| Z4 | Major | Size validator, 14–23 and 46–53, and plan, 170–175 | The flake already measures selected outputs in `dev/nixos-checks.nix`. The source manifest can have empty outputs even for the flake entry point. Identify the evaluated roots and variants and require the relevant deployment measurements for the exact candidate. |
| Z5 | Major | Herdr transport, 126–130, and plan, 176–181 | The public claim path checks ownership and revision without a route argument. Decide whether the claim reserves ownership or admits work. If it admits work, test that a newly latched route cannot change ownership. |

## Inventive Catalyst

**I1 · Major · Size validator, lines 14–23 and 34–53.**
The workstation installer has a deployed executable check and an empty
manifest output list. Maintaining two lists of deployed files can hide
omissions. Let the build producers report module IDs, variants and paths.
Keep authored ownership in Git. Compare the output against independent
delivery roots, including a measurement point for transient inputs.
Explicitly identify source-only modules. This adds metadata to producers
and still requires a way to detect a missing producer.

**I2 · Major · Shared dispatch guard, lines 72–103.**
Two jobs can use the same observation after the first releases its slot.
Retain each estimated charge for every affected window after releasing
the transport slot. Reconcile it once newer evidence accounts for it.
Reuse the [existing rule](../../engineering/model-routing.md) and the
Claude redraw test. Conservative estimates can delay work. Test ambiguous
sends and guard against deducting a settled charge twice.
