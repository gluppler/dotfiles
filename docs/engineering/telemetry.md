# Quota telemetry and tooling evidence

Local installation and goal dispatch checks updated on 2026-12-06.
The checks sent no provider requests. The [availability snapshot](availability.json) contains
cached and locally observed evidence only.

| Installed tool | Supported surface | Verified state and limits |
| --- | --- | --- |
| Claude Code 2.1.331 | Documented `/usage`, `statusLine` stdin (`rate_limits.five_hour` and `rate_limits.seven_day`, each `used_percentage` and `resets_at`), `PreToolUse` and subagent lifecycle hooks. | The owner reactivated the route at `2026-12-06T18:02:15Z` (`reactivated_at` in the registry). The [local Claude settings](#local-claude-settings) run `tools/claude_statusline.py` on every status-line redraw. The script records `5h` and `weekly` remaining as `verified_local` observations on `claude:claude-code` only when both windows are present, finite, in range and unexpired. Each observation stays fresh for at most 30 minutes. Within one reset window `tools/coord.py` rejects a higher remaining value, so a cached reading from an idle session cannot raise the allowance. No provider request is made. The live registry holds the latest value, which changes on every redraw. A project `statusLine` replaces any personal status line. This session started before Pstack and EGM were registered. See [recurring failure 8](recurring-failures.md). [Status line](https://code.claude.com/docs/en/statusline), [hooks](https://code.claude.com/docs/en/hooks) |
| Codex CLI 0.173.0, App Server 0.174.0 | Interactive `/status`, App Server `account/rateLimits/read`, `hooks/list`, and `PreToolUse` hooks. | An owner-authorized read verified the `codex` allowance bucket for the active interactive route. The separate Herdr route has its own latch. Use the live local registry for current eligibility. [App Server](https://learn.chatgpt.com/docs/app-server), [hooks](https://learn.chatgpt.com/docs/hooks) |
| Antigravity CLI 1.5.25 (updated from 1.5.23) | `agy usage --json` verified locally on 2026-12-06T16:02:30Z (zero inference tokens). | Exposes `Gemini Models` pool (`gemini-weekly` 97.49%, `gemini-5h` 89.95%, resets `2026-12-13T15:56:59Z` and `2026-12-06T20:56:59Z`) and `Claude and GPT models` pool (`3p-weekly` 100%, `3p-5h` 100%). Pre-launch veto hooks on automatic native subagents remain unverified. [Commands](https://antigravity.google/docs/slash-commands/), [plugins and hooks](https://antigravity.google/docs/cli/plugins) |
| Herdr 0.9.5 | Installed `agent --help` and socket API (`herdr status` verified compatible, protocol 22). | `agent.prompt` binds by live pane/name at server resolution time, not pre-checked session identity. Automated prompt transport stays disabled in `tools/coord.py`; the one exception is the gated peer wake in `tools/peer_ping.py` ([Decision 0023](../decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)). [Agents](https://herdr.dev/tui/docs/agents/), [socket API](https://herdr.dev/tui/docs/socket-api/) |

## Continuous refresh (2026-12-07)

Readings used to change only when someone recorded one, so routes went stale between turns and expired latches blocked live sessions. `tools/peer_telemetry.py` now runs every 5 minutes from the user LaunchAgent `dev.dotfiles.peer-telemetry`:

- **Codex:** reads the newest `~/.codex/sessions/**/rollout-*.jsonl` `token_count` `rate_limits`. This is a local file read with no provider request. The observation keeps the log's own timestamp, so an idle Codex goes stale instead of looking fresh.
- **Antigravity:** runs `agy usage --json` for the Gemini pool only while `gemini:antigravity-cli:…` and its quota pool are not blocked, and rejects any response that reports inference tokens. Results are recorded under both window spellings (`5h`/`gemini-5h`, `weekly`/`gemini-weekly`), because older readings under either name otherwise keep the route stale.
- **Claude:** unchanged. The status line records on every redraw. With no Claude turn for 30 minutes, the Claude reading goes stale, because Claude has no local quota cache to read.

Codex is skipped only when its own route is latched, because its source is a local file. Antigravity is skipped whenever coord.py reports its route blocked, including through a shared pool, because `agy usage` is a provider query. Latches are never cleared by the refresher. Only a human reactivation or a trusted recovery event clears one, per [model routing](model-routing.md#trip-and-reactivation). Fresh Codex telemetry can still make `codex:current-codex-session` eligible past the stale Herdr latch through coord.py's existing recovery rule. The Herdr route itself stays latched.

## Local Claude settings

The [example settings](claude-settings.example.json) define the status line
and scratch cleanup hooks. Install them as `.claude/settings.local.json`
in the canonical Git checkout when setting up Claude for this project.
Claude Code uses this project-local file for its linked worktrees. Merge
the hooks into any existing local settings and preserve personal settings.
The active file stays on this machine.
[Claude Code settings scopes](https://code.claude.com/docs/en/settings#where-claude-code-keeps-the-local-file-in-a-git-repository)

## EGM, Pstack, and Herdr installation audit (2026-12-06)

- Claude Code, Codex, and Antigravity have EGM 0.2.0 and Pstack 0.9.176
  enabled. Claude Code lists EGM's reviewer agents and Pstack's review
  skills. Antigravity's Pstack install uses the upstream bundle without
  custom agents. [Pstack release](https://github.com/michael-denyer/pstack-claude/tree/v0.9.176)
- Codex App Server lists 68 Pstack skills and eight EGM skills.
  `hooks/list` reports Pstack's `SessionStart` hook enabled and trusted.
  Local runs of the Claude Code and Antigravity Pstack hook scripts emitted
  the routing instructions. The checks did not run a reviewer in a live session.
- `herdr integration status` reports current integrations for Claude Code,
  Codex, and Antigravity CLI. The project quota gate still applies to
  reviewer and worker dispatch.
- **Partial local mitigation:** `tools/check_policy.py` provides deterministic, language-aware `no-comments` and recurring-failure checks. It does not replace or masquerade as upstream Pstack skill execution.
- **Native subagent quota guard:** Antigravity native subagents share the `Gemini Models` pool (`antigravity:gemini-models`) unless routed to another verified pool. Until pre-launch veto hooks are verified, `tools/coord.py` gating for native subagent launches is **advisory/manual** (not an automatic kernel/harness-level veto), and automatic `herdr agent prompt` remains disabled outside `tools/peer_ping.py` ([Decision 0023](../decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)).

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

## Codex automatic goal continuation

App Server 0.174.0 starts an idle goal turn when
`thread/goal/set` changes the status to `active`. Subsequent idle turns
can continue the goal internally. The continuation submits a context item,
which bypasses `UserPromptSubmit`. The server's admission check covers
server drain and workspace changes. The shared project quota registry is
outside that check.

A loopback test of the installed binary received a request after
`thread/goal/set` with `origin: "automatic"`. The fixture sent no
`turn/start` request. A separate loopback test received one request after
each of two `PreModelRequest` hook outcomes. One hook returned a JSON
denial. The other exited with status 2. The hook reports observations and
cannot veto a request. Both tests used a temporary Codex home, a loopback
mock provider, and an OS network restriction. Neither test touched the live
goal or sent an inference request to a provider.

Keep recurring scheduled goal activation disabled on this release. A check
before the first activation leaves subsequent requests and retries outside
the project quota gate. Decision 0021 permits a specific one-shot wake
only with explicit owner authorization. Owner-triggered recovery follows the
[model routing policy](model-routing.md#trip-and-reactivation).

[Codex model request hook](https://learn.chatgpt.com/docs/hooks#premodelrequest-and-postmodelrequest)
· [Goal continuation runtime](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/ext/goal/src/runtime.rs#L516)
· [Request dispatch after hooks](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/core/src/hook_runtime/sampling.rs#L94)
