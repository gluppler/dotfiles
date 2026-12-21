# Quota telemetry and tooling evidence

Local installation and goal dispatch checks updated on 2026-12-06.
The checks sent no provider requests. The [availability snapshot](availability.json) contains
cached and locally observed evidence only.

| Installed tool | Supported surface | Verified state and limits |
| --- | --- | --- |
| Claude Code 2.1.331 | [Status line](https://code.claude.com/docs/en/statusline), `/usage`, `PreToolUse` and [subagent hooks](https://code.claude.com/docs/en/hooks). | The owner reactivated the route at `2026-12-06T18:02:15Z`. Check the shared registry for current eligibility. The [local settings](#local-claude-settings) replace a personal status line with [the quota display](#claude-status-line). This session started before Pstack and EGM registration. See [recurring failure 8](recurring-failures.md). |
| Codex CLI 0.173.0, App Server 0.174.0 | Interactive `/status`, App Server `account/rateLimits/read`, `hooks/list`, and `PreToolUse` hooks. | An owner-authorized read verified the `codex` allowance bucket for the active interactive route. The separate Herdr route has its own latch. Use the live local registry for current eligibility. [App Server](https://learn.chatgpt.com/docs/app-server), [hooks](https://learn.chatgpt.com/docs/hooks) |
| Antigravity CLI 1.5.25 (updated from 1.5.23) | `agy usage --json` verified locally on 2026-12-06T16:02:30Z (zero inference tokens). | Exposes `Gemini Models` pool (`gemini-weekly` 97.49%, `gemini-5h` 89.95%, resets `2026-12-13T15:56:59Z` and `2026-12-06T20:56:59Z`) and `Claude and GPT models` pool (`3p-weekly` 100%, `3p-5h` 100%). Pre-launch veto hooks on automatic native subagents remain unverified. [Commands](https://antigravity.google/docs/slash-commands/), [plugins and hooks](https://antigravity.google/docs/cli/plugins) |
| Herdr 0.9.5 | Installed `agent --help` and socket API (`herdr status` verified compatible, protocol 22). | `agent.prompt` binds by live pane/name at server resolution time, not pre-checked session identity. Automated prompt transport stays disabled in `tools/coord.py`; the one exception is the gated peer wake in `tools/peer_ping.py` ([Decision 0023](../decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)). [Agents](https://herdr.dev/tui/docs/agents/), [socket API](https://herdr.dev/tui/docs/socket-api/) |

## Continuous refresh (2026-12-07)

Readings used to change only when someone recorded one, so routes went stale between turns and expired latches blocked live sessions. `tools/peer_telemetry.py` now runs every 5 minutes from the user LaunchAgent `dev.dotfiles.peer-telemetry`:

- **Codex:** reads the newest `~/.codex/sessions/**/rollout-*.jsonl` `token_count` `rate_limits`. This is a local file read with no provider request. The observation keeps the log's own timestamp, so an idle Codex goes stale instead of looking fresh.
- **Antigravity:** runs `agy usage --json` for the Gemini pool only while `gemini:antigravity-cli:…` and its quota pool are not blocked, and rejects any response that reports inference tokens. Results are recorded under both window spellings (`5h`/`gemini-5h`, `weekly`/`gemini-weekly`), because older readings under either name otherwise keep the route stale.
- **Claude** runs the [status line](#claude-status-line) on redraw. Each unchanged reading expires within 30 minutes.

Codex is skipped only when its own route is latched, because its source is a local file. Antigravity is skipped whenever coord.py reports its route blocked, including through a shared pool, because `agy usage` is a provider query. Latches are never cleared by the refresher. Only a human reactivation or a trusted recovery event clears one, per [model routing](model-routing.md#trip-and-reactivation). Fresh Codex telemetry can still make `codex:current-codex-session` eligible past the stale Herdr latch through coord.py's existing recovery rule. The Herdr route itself stays latched.

## Claude status line

Claude Code supplies [usage and reset times](https://code.claude.com/docs/en/statusline)
in `rate_limits.five_hour` and `rate_limits.seven_day`. Neither window
has a measurement timestamp. [The adapter](../../tools/claude_statusline.py)
reads both from standard input. It requires a finite `used_percentage`
between 0 and 100 and a future `resets_at` within each window's time
limit, allowing five minutes of clock skew. It makes no provider request.

The coordinator checks each window under the same lock and publishes
accepted changes in one write. During an active window, a redraw with
the same allowance leaves the original time, expiry and outstanding
charges intact. If the reset moves later, the guard remembers that
boundary. Replaying the same input at the old boundary cannot renew
the allowance. If usage rises and the reset moves back by more than a
second, the reading expires immediately. A zero balance still blocks
the route. After a reset, a reading for a new window can raise the
reported allowance. If the previous reading has no reset
time, a redraw cannot establish a new window. An explicit measurement
can supply the missing reset. A reset never clears a block.

The status line shows the last unexpired, undisputed provider reading
for each accepted window. The dispatch guard also subtracts local
charges. If one window expires, a change to the other cannot restore
eligibility. Even a new response can show the same rounded percentage.
Without a measurement time the adapter treats that case as a redraw.

In the [offline test](../../dev/tests/test_claude_statusline.py), a
4.5-point reservation reduced 11% to 6.5%. At minute 29 an unchanged
redraw kept the route in drain mode. At minute 30 the reading expired.
The mock work transport received zero calls. The test uses a temporary
registry and does not establish the current state of any account.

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

## Peer wake submission

[Decision 0023](../decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)
permits an inbox notice for an idle peer. `tools/peer_ping.py` stores the
message first. It checks eligibility before asking Herdr for the pane list.
Discovery can take up to 20 seconds and leaves the registry unlocked.

After discovery the sender locks the registry and checks the pane against
the current route, every message ID against the pending inbox and the pool
against quota and outstanding requests. If an item changed, the next
delivery rebuilds the batch. A wake can depend on the recipient's own
recovery evidence when a related route has an older quota block. A newer
reading from the shared pool cannot extend that evidence. The earliest
applicable expiry limits the wake, including the end of any temporary
allowance it needs.

The sender reserves a 120-second cooldown after the quota calculation.
It checks wall time and elapsed time against the deadline immediately
before calling `herdr agent prompt`. A backward clock step during the
check or reaching the deadline keeps the message queued.
Local submission has a one-second timeout. The sender holds the lock
until it records the end of the attempt, when the full cooldown starts.
It never waits for a reply. A timeout leaves delivery uncertain and the
message queued. If the sender dies before that final write, only the
initial reservation survives.

The lock serializes cooperating local writers. Herdr 0.9.5
[resolves the pane on its server](../proposal/engineering-enforcement.md#herdr-transport-on-version-095).
An external pane replacement can still change the recipient. The prompt
contains a count, sender names and the inbox command. Message text stays
in the local inbox. Tests use a simulated Herdr client.

## Antigravity wake coverage

On 21 December we rechecked the nine archived cases behind `0dc49135f`.
The 7 December fixture used Antigravity CLI 1.5.25 over ACP stdio, isolated
profiles, a dummy key and a loopback endpoint. The sandbox restricted
network traffic to loopback. No production requests were made.

| Case | Requests observed at the fixture |
| --- | --- |
| New session, control | Title generation and main response |
| New session, explicit `PreInvocation` termination | One title request before the hook. The hook stopped the main response. |
| Existing session, direct follow-up with the same veto | Zero follow-up requests |
| Existing session, one recurring tick per run | One request after the hook in the control, zero with the veto |
| Hook exited with status 2 or returned malformed JSON | One follow-up in each case |
| Hook switched to deny after a simulated 429 or 503 | Two requests in each case. The retry went through. |

A running peer can read the local inbox. Keep Antigravity's recurring
`schedule` wake disabled until the installed client can stop cold-start
requests, failures and retries before they reach the provider.
The archived fixture cannot verify
the current subscription transport or a production schedule. See the
[CLI hooks](https://antigravity.google/docs/hooks/?tab=cli) and
[schedule command](https://antigravity.google/docs/commands/schedule/).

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
