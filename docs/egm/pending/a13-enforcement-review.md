# A13 EGM enforcement review work order

The [five-stage review](../a13-review-20261221/consolidated_review_report.md)
finished on 21 December 2026 at `9d2c8ca57`. The draft needs revision and
owner approval. The [Phase 1 approval](../phase-1-enforcement-review.md)
applies to its original implementation.

## Original work order

Review the exact amendment candidate from an isolated checkout. Use the
installed EGM review skill with the [enforcement proposal](../../proposal/engineering-enforcement.md)
as the target, its Detailed implementation plan as the semantic split,
and the [charter](../../CHARTER.md), [size policy](../../engineering/sizecoding.md),
[routing policy](../../engineering/model-routing.md) and
[acceptance cases](../../engineering/acceptance.md) as reading context.
Follow the fresh-context requirements. Run initial zoom-out, comprehension,
design critique, intermediate zoom-out and implementation readiness.

Inspect generated-logic omissions, dependency and asset misclassification,
dispatch after a concurrent trip, model and pool ambiguity, hook timing,
crash durability, reactivation and ownership. Record candidate SHA, evidence
by file and line, outstanding blockers and each stage's actual completion
state. Distinguish findings from owner design approval. Apply the same guard
to any follow-up review and never retry a latched route.
