# Comparative Agent Evaluation Ledger (Constitution §40)

This ledger records verifiable, comparable execution metrics for **Claude Code**, **OpenAI Codex**, and **Google Antigravity (Gemini)**. Per §40, no permanent provider rankings are established from incomparable tasks; Claude Code and Codex CLI columns await reactivation.

## Observed Task Evaluations

| Metric | Phase 1 (Gemini / Antigravity) | Phase 2 (Gemini / Antigravity) | Claude Code | Codex CLI |
| --- | --- | --- | --- | --- |
| **Harness & Model** | Antigravity CLI 1.5.23, Gemini 4 Neon (High) | Antigravity CLI 1.5.23, Gemini 4 Neon (High) | Claude Code 2.1.331 *(latched blocked)* | Codex CLI 0.173.0 *(latched blocked)* |
| **Task** | `phase-1-constitution-and-enforcement` | `phase-2-specs-and-library` | Pending reactivation | Pending reactivation |
| **Evaluated Roles** | Orchestration, Planning, Implementation, Review, Testing, Integration, Documentation | Orchestration, Planning, Research, Architecture, Review, Integration, Documentation | — | — |
| **Execution Time** | Not measured | Not measured | — | — |
| **Complexity** | High (constitution, 3 enforcement modules, 18 tests) | Medium-High (KH 12-mechanic spec, MangoWM/Niri spec, library notes) | — | — |
| **Baseline SHA** | `4a89b47ecc179eac98aeb667b27dd333895e524a` | `e84ac8fc5192b0200b49f504e97b7c21ffc1c3d8` | — | — |
| **Candidate -> Integrated SHA** | `e84ac8fc5192b0200b49f504e97b7c21ffc1c3d8` (integrated) | `851e0233433fe8f46e48e87686e9a305d520e523` (integrated) | — | — |
| **First-Pass Success** | No (Goldfish caught blockers in rounds 1–2) | No (Goldfish caught 3 blockers in round 1) | — | — |
| **Defects / Remediation Rounds** | 2 remediation rounds (`a122b2b` -> `e8992c4` -> `e84ac8f`) | 1 remediation round (`2772f76` -> `851e023`) | — | — |
| **Spec & Size Compliance** | Passed (`84,684 B` total; max `44,856 B` < `65,536 B`) | Passed (`check_size --mode head` & `check_policy --check-worktrees` exit 0) | — | — |
| **Pstack Status** | Upstream Pstack **BLOCKED**; local `no-comments` passed | Upstream Pstack **BLOCKED**; local `no-comments` passed | — | — |
| **Validation Quality** | 18/18 unit tests + post-integration `main` checks | 18/18 unit tests + `notes-src`/`arm-src` + `--check-worktrees` | — | — |
| **Human Intervention** | `/goal` prompt only; zero manual edits | Zero during execution | — | — |
| **Observable Quota** | `95.89%` -> `62.66%` (5h); `98.97%` -> `90.66%` (weekly) | `62.66%` -> `45.48%` (5h); `90.66%` -> `86.37%` (weekly) | Blocked | Blocked |
| **Maintainability** | Stdlib-only Python modules, clean boundaries, zero comments | Modular specs, conflict-free keymap, offline HTML built | — | — |
