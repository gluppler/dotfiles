# Agent instructions

Codex is the independent engineering reviewer and, when assigned, implements
isolated tasks. Claude leads and sends work through Herdr. Neither agent
approves its own work.

Canonical documents:

- [docs/CHARTER.md](docs/CHARTER.md): requirements and owner amendments.
- [docs/PROGRESS.md](docs/PROGRESS.md): current state and open decisions.
- [docs/proposal/architecture-proposal.md](docs/proposal/architecture-proposal.md): working architecture, not approved.
- [docs/audit/historical-audit.md](docs/audit/historical-audit.md): audit of the older projects.

EGM artifact directory: docs/egm

Review rules:

- Review the exact commit you are given, in your own worktree. Do not edit another agent's checkout.
- Lead with defects, risks and unnecessary complexity. Give file and line evidence.
- Do not activate, install, partition or deploy anything. Do not push.
- A persistent session that took part in design discussion is not a fresh EGM Goldfish.
