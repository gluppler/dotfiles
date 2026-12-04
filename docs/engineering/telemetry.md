# Quota telemetry and tooling evidence

Local version and help inspection updated on 2026-12-04. No probe was sent to
any blocked peer. The [availability snapshot](availability.json) contains
cached and locally observed evidence only.

| Installed tool | Supported surface | Verified state and limits |
| --- | --- | --- |
| Claude Code 2.1.331 | Documented `/usage`, `statusLine` stdin, `PreToolUse` and subagent lifecycle hooks. | Version checked; payload and hooks untested on this account. Currently latched `quota_exhausted` per owner report. [Status line](https://code.claude.com/docs/en/statusline), [hooks](https://code.claude.com/docs/en/hooks) |
| Codex CLI 0.173.0, App Server 0.174.0 | Interactive `/status`, App Server `account/rateLimits/read`, `hooks/list`, and `PreToolUse` hooks. | An owner-authorized read verified the `codex` allowance bucket for the active interactive route. The separate Herdr route has its own latch. Use the live local registry for current eligibility. [App Server](https://learn.chatgpt.com/docs/app-server), [hooks](https://learn.chatgpt.com/docs/hooks) |
| Antigravity CLI 1.5.23 | `agy usage --json` verified locally on 2026-12-04T04:24:50Z (zero inference tokens). | Exposes `Gemini Models` pool (`gemini-weekly` 98.97%, `gemini-5h` 95.89%, resets `2026-12-11T04:18:49Z` and `2026-12-04T09:18:49Z`) and `Claude and GPT models` pool (`3p-weekly` 100%, `3p-5h` 100%). Pre-launch veto hooks on automatic native subagents remain unverified. [Commands](https://antigravity.google/docs/slash-commands/), [plugins and hooks](https://antigravity.google/docs/cli/plugins) |
| Herdr 0.9.5 | Installed `agent --help` and socket API (`herdr status` verified compatible, protocol 22). | `agent.prompt` binds by live pane/name at server resolution time, not pre-checked session identity. Automated prompt transport stays disabled in `tools/coord.py`. [Agents](https://herdr.dev/tui/docs/agents/), [socket API](https://herdr.dev/tui/docs/socket-api/) |

## EGM and Pstack installation audit (2026-12-04)

- **EGM:** Installed for Antigravity CLI at `~/.gemini/config/plugins/egm` (commit `a05c9c7c53e92188ba2c10f8f63a59eab19a2572`, native `egm-*` subagents registered) and for Codex at `~/.codex/plugins/cache/egm`. Not installed as a Claude Code plugin.
- **Pstack on Codex:** Port `v0.9.176` at `73c70134789c5a8825e85b7f7ac27728ab8d13a7` is installed. The owner trusted the `SessionStart` hook. `hooks/list` for the active thread reported the matching hash as enabled and trusted. A direct run of the installed script emitted its routing guidance. Native reviewer and worker dispatch still require a quota gate. Claude Code and Antigravity plugin operation remains unverified. [Pinned Pstack port](https://github.com/michael-denyer/pstack-claude/tree/v0.9.176)
- **Partial local mitigation:** `tools/check_policy.py` provides deterministic, language-aware `no-comments` and recurring-failure checks. It does not replace or masquerade as upstream Pstack skill execution.
- **Native subagent quota guard:** Antigravity native subagents share the `Gemini Models` pool (`antigravity:gemini-models`) unless routed to another verified pool. Until pre-launch veto hooks are verified, `tools/coord.py` gating for native subagent launches is **advisory/manual** (not an automatic kernel/harness-level veto), and automatic `herdr agent prompt` remains disabled.

## Codex native reviewer gate

Pstack's `SessionStart` loads instructions. Pstack's reviewer and worker skills
request native agent tools. Codex handles ordinary `spawn_agent` and its `Agent`
alias through `PreToolUse`. In the inspected App Server source, the V2 default
`collaboration` namespace produces the flattened hook name
`collaborationspawn_agent`. A matcher for the ordinary name alone misses that
path. Hook errors, timeouts, or malformed output can also let a call continue.
[Codex hooks](https://learn.chatgpt.com/docs/hooks#pretooluse) · [Tagged hook name mapping](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/core/src/tools/registry.rs#L1286)

The App Server checks `features.multi_agent_v2` before `agents.enabled`.
The tagged source selects the disabled runtime when both values are `false`.
An offline Rust fixture ran the tagged selector body against both cases.
With V2 enabled, `agents.enabled = false` still selected V2. With both
settings disabled, the selector returned `Disabled`.
The local `codex features list` check confirmed the feature flag can be set
to `false` while hooks stay enabled. The owner chose to keep the current
configuration. Project reviewers and workers still use the existing manual
eligibility gate. No provider request formed part of this check.
[Tagged runtime selection](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/core/src/config/mod.rs#L1860)
