# A13 EGM enforcement review work order

State pending eligible independent dispatch. No fresh Goldfish run was
recorded for this amendment. EGM requires an isolated reviewer, and the
quota circuit breaker gates the required native or external dispatch.
The current local evidence verifies neither an independently available route
nor a quota pool for native reviewers. The amendment author cannot act as
its own Goldfish.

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
