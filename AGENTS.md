# Agent instructions

Claude, Codex and Gemini are equal EGM Elephant peers in Herdr. Claim bounded
tasks in the shared ledger. Integration ownership is temporary and specific to
one candidate. No permanent or acting global lead is permitted. Reviewers work
in their own checkout at the exact candidate commit. No agent approves its own
work. Lead reviews with defects, risks and avoidable complexity, with file
and line evidence.

Read the [charter](docs/CHARTER.md), [task ledger](docs/PROGRESS.md),
[architecture proposal](docs/proposal/architecture-proposal.md) and relevant
[historical audit](docs/audit/historical-audit.md) before claiming work.
Follow the [size and resource standards](docs/engineering/sizecoding.md) and
[model-routing policy](docs/engineering/model-routing.md). Check the shared
local availability state before dispatch or native delegation. Unknown
capacity cannot authorize a dispatch. Reserve the final 5% for
[checkpoint and shutdown](docs/engineering/handoff.md). Use cached evidence,
with no probes or retries for blocked scopes. Pstack workflow and model
preferences are subject to the same gate. Use its `no_comments` hook where
supported to avoid unnecessary code comments. Retain useful explanations
needed for maintenance.

For desktop design, use the owner-supplied local `kingdom-hearts/` directory
in the primary dotfiles worktree. See the [reference inventory and lookup](docs/proposal/compositor-prototype.md#owner-provided-design-references).

EGM artifact directory: docs/egm

Use fresh isolated contexts for Goldfish reviews. Keep authoring, approval
and validation claims distinct. Record exact candidate and baseline commits,
commands and exit codes. Obtain owner design approval before implementation.
Do not overwrite another checkout, activate, install, partition, deploy,
push or merge. Keep secrets, personal-use documents and Kingdom Hearts
assets out of Git.
