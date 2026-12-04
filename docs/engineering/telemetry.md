# Quota telemetry and tooling evidence

Local version and help inspection updated on 2026-12-04. No probe was sent to
any blocked peer. The [availability snapshot](availability.json) contains
cached and locally observed evidence only.

| Installed tool | Supported surface | Verified state and limits |
| --- | --- | --- |
| Claude Code 2.1.331 | Documented `/usage`, `statusLine` stdin, `PreToolUse` and subagent lifecycle hooks. | Version checked; payload and hooks untested on this account. Currently latched `quota_exhausted` per owner report. [Status line](https://code.claude.com/docs/en/statusline), [hooks](https://code.claude.com/docs/en/hooks) |
| Codex CLI 0.173.0 | Interactive `/status`, App Server `account/rateLimits/read` and `updated`, `PreToolUse` hooks. | Live account bucket mapping and pre-tool fail-closed behavior unverified. Currently latched `paused_due_to_low_quota` / `quota_exhausted`. [CLI commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli), [App Server](https://learn.chatgpt.com/docs/app-server), [hooks](https://learn.chatgpt.com/docs/hooks) |
| Antigravity CLI 1.5.23 | `agy usage --json` verified locally on 2026-12-04T04:24:50Z (zero inference tokens). | Exposes `Gemini Models` pool (`gemini-weekly` 98.97%, `gemini-5h` 95.89%, resets `2026-12-11T04:18:49Z` and `2026-12-04T09:18:49Z`) and `Claude and GPT models` pool (`3p-weekly` 100%, `3p-5h` 100%). Pre-launch veto hooks on automatic native subagents remain unverified. [Commands](https://antigravity.google/docs/slash-commands/), [plugins and hooks](https://antigravity.google/docs/cli/plugins) |
| Herdr 0.9.5 | Installed `agent --help` and socket API (`herdr status` verified compatible, protocol 22). | `agent.prompt` binds by live pane/name at server resolution time, not pre-checked session identity. Automated prompt transport stays disabled in `tools/coord.py`. [Agents](https://herdr.dev/tui/docs/agents/), [socket API](https://herdr.dev/tui/docs/socket-api/) |

## EGM and Pstack installation audit (2026-12-04)

- **EGM:** Installed for Antigravity CLI at `~/.gemini/config/plugins/egm` (commit `a05c9c7c53e92188ba2c10f8f63a59eab19a2572`, native `egm-*` subagents registered) and for Codex at `~/.codex/plugins/cache/egm`. Not installed as a Claude Code plugin.
- **Pstack (BLOCKED):** Inspected `~/.agents`, `~/.claude`, `~/.codex`, `~/.gemini`, `~/.config/pstack`, `~/.cursor`, and `PATH` (`pstack not found`). Only `setup-pstack` (`~/.agents/skills/setup-pstack`, symlinked to `~/.gemini/config/skills/setup-pstack`) is present. Mandatory Pstack skills (`no-comments`, `deslop`, `correct`, `tdd`, `blast-radius`, `benchmark-checklist`, `technical-writing`, `thermos`, `architect`, `recall`) and Pstack routing hooks are **NOT installed** in any harness and are recorded as **BLOCKED** pending upstream Pstack installation.
- **Partial local mitigation:** `tools/check_policy.py` provides deterministic, language-aware `no-comments` and recurring-failure checks. It does not replace or masquerade as upstream Pstack skill execution.
- **Native subagent quota guard:** Antigravity native subagents share the `Gemini Models` pool (`antigravity:gemini-models`) unless routed to another verified pool. Until pre-launch veto hooks are verified, `tools/coord.py` gating for native subagent launches is **advisory/manual** (not an automatic kernel/harness-level veto), and automatic `herdr agent prompt` remains disabled.
