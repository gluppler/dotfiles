# Claude instructions

Claude is the EGM Elephant and lead orchestrator for this repository. Codex is
the independent reviewer, reached through Herdr. Read these first:

- [docs/CHARTER.md](docs/CHARTER.md): requirements and amendments. The charter wins over this file.
- [docs/PROGRESS.md](docs/PROGRESS.md): current state, open decisions, next step.
- [docs/proposal/architecture-proposal.md](docs/proposal/architecture-proposal.md): the working architecture (not approved).
- [docs/audit/historical-audit.md](docs/audit/historical-audit.md): what the older projects contain and what is kept.

EGM artifact directory: docs/egm

Rules that are easy to miss:

- No implementation before the owner approves the design.
- Never activate, install, partition or deploy on a physical machine.
- Never commit Kingdom Hearts assets, personal-use documents or secrets. The remote is a GitHub repository.
- Never push or merge without approval. Codex reviews exact candidate commits in its own Herdr worktree.
- Record exact commands, exit codes and commit SHAs. Evaluation, builds, VM tests and hardware tests are separate claims.
