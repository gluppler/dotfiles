# Quota telemetry evidence

Local version and help inspection on 2026-12-03. No usage request, agent
prompt, wakeup or provider probe was sent. The [availability snapshot](availability.json)
contains cached evidence only.

| Installed tool | Supported surface | Verified limits |
| --- | --- | --- |
| Claude Code 2.1.331 | Documented `/usage` and `statusLine` stdin. Optional `rate_limits.five_hour`, `seven_day` and applicable gateway `spend_limit` carry used percentages and reset times. Documented `PreToolUse` and subagent lifecycle hooks. | Version checked, payload and hooks untested on this account. Do not assume absent windows are zero or that model-group/native quota is exposed. [Status line](https://code.claude.com/docs/en/statusline), [hooks](https://code.claude.com/docs/en/hooks) |
| Codex CLI 0.173.0 | Interactive `/status` and configurable status line. Installed CLI generated schemas for `account/rateLimits/read` and `account/rateLimits/updated` with scoped buckets. The read is an active fetch. | Schema generation is local. Live account bucket mapping, coverage of all quota dimensions, and whether the active host can gate all collaboration-tool launches remain unverified. [CLI commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli), [App Server](https://learn.chatgpt.com/docs/app-server), [hooks](https://learn.chatgpt.com/docs/hooks) |
| Antigravity CLI 1.5.22 | `agy usage --help` exposes text and JSON formats. Google documents `/usage`, native subagents and lifecycle hooks. | JSON field meanings, passive quota feed and prelaunch veto/coverage of automatic subagents are unverified. [Commands](https://antigravity.google/docs/slash-commands/), [plugins and hooks](https://antigravity.google/docs/cli/plugins) |
| Herdr 0.9.5 | Installed `agent --help` and bundled socket schema show agent list/get/explain/wait/prompt and events subscribe/wait. | Pane lifecycle is distinct from inference quota. Current work turn lacks `HERDR_ENV=1`. No running server state or event integration was inspected. [Agents](https://herdr.dev/tui/docs/agents/), [socket API](https://herdr.dev/tui/docs/socket-api/) |

Codex documents pre-tool denials for supported local tools, including a
`spawn_agent` alias. Its `SubagentStart` event provides lifecycle context,
and a pre-tool hook error or timeout can allow a call. Treat this as a
candidate integration, pending verification of the current host path and
fail-closed behavior. Claude Code documents a pre-tool veto as well. Confirm
its Agent matcher and timing locally before relying on it.

The installed Herdr 0.9.5 request schema exposes `agent.prompt` with
`target`, `text` and optional `wait`. The released source resolves the
current live pane or name and checks its occupant on the server. The
client cannot bind that request to a previously inspected session identity.
The [enforcement proposal](../proposal/engineering-enforcement.md#herdr-transport-on-version-095)
records the fail-closed implication. No prompt, test agent or live
provider request was used in this inspection.

Treat context and usage statistics as separate. No authoritative account,
provider, model-group or native subagent pool mapping, complete passive
telemetry feed or pre-inference veto across all harnesses has been verified.
Exact automatic shutdown at 5% cannot yet be claimed. Prefer existing
documented local events and owner-supplied scoped observations. Never use
private credentials, undocumented endpoints, scraped private state or periodic
active checks. No paid continuation setting was changed in this inspection.

Pstack's local setup skill was present. The `no_comments` hook was unavailable
in the inspected Codex/Claude plugin and hook locations. For this amendment,
keep new code free of unnecessary comments and preserve useful existing
comments. Native routing, fan-out and recovery from pstack remain subject to
the quota guard.
