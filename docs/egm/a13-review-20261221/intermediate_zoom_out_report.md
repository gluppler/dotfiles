# A13 intermediate review

An independent reviewer read the [proposal](../../proposal/engineering-enforcement.md)
at `9d2c8ca57c18c5c6f8df28c052e09e438e5f1540` with the first three reports.
Both design blockers stand. The review identified an additional risk to
existing ownership records during registry initialization.

| ID | Severity | Proposal section and lines | Evidence and effect on the earlier reports |
| --- | --- | --- | --- |
| M1 | Blocker | Shared dispatch guard, 72–95, Herdr transport, 126–131, and plan, 176–181 | D1 also affects the boundary between the [peer wake](../../engineering/telemetry.md#peer-wake-submission), [one-shot goal change](../../engineering/handoff.md) and manual native dispatch. Each needs its own permission and failure test. Retain the inbox when identity is uncertain. |
| M2 | Blocker | Shared dispatch guard, 72–103 | D2 and I2 apply together. Bind the observation to a verified scope and retain charges per window. Neither an unrelated session nor an unchanged redraw accounts for a charge. See `tools/coord.py` lines 442–586 and 622–722. |
| M3 | Major | Introduction, 3–10, and plan, 167–181 | [Phase 1](../phase-1-enforcement-review.md) and `flake.nix` lines 64–93 confirm Z1. Extend the existing tools and keep one registry. |
| M4 | Major | Shared dispatch guard, 64–84, and Checkpoint and ownership, 135–147 | Comprehension finding 6 has a concrete consequence. Forced initialization rebuilds the registry from its seed, losing live indexes, reservations, consumed permissions and newer blocks. See `tools/coord.py` lines 158–215. Separate first use from restart and migration. Never exercise this on live state. |
| M5 | Major | Shared dispatch guard, 86–115, and plan, 176–181 | Z5 requires a decision about when work begins. A local claim can change ownership without evaluating a route. Keep checkpoint and inbox access available under their own rules. Reuse the settlement behavior in `tools/coord.py` lines 589–619. |
| M6 | Major | Size validator, 14–60, and plan, 170–182 | The [size policy](../../engineering/sizecoding.md) answers comprehension finding 2. Source, generated totals per variant and individual executables have separate limits. Preserve checkout qualification. The stock installer has an executable check despite an empty manifest output list. Test missing roots, variants and contributors to shared outputs. |
| M7 | Major | Size validator, 54–60, and plan, 170–175 | The [historical baseline](../../engineering/baseline.md) predates the flake. Measure comparable stock outputs before changing them and define which growth requires approval. The optional source comparison in `tools/check_size.py` lines 623–644 cannot supply a deployed baseline. |
