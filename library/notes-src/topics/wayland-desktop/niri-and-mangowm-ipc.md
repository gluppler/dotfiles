# Niri & MangoWM IPC Contracts

Both compositors implement the shared `CompositorAdapter` QML contract in `modules/home/compositor/{niri,mangowm}/Adapter.qml`.

## MangoWM IPC (`mmsg`)

```sh
mmsg watch all-clients
mmsg watch all-tags
mmsg dispatch focusid client,<id>
mmsg dispatch view <tag>
```

Each `watch` stream runs via Quickshell `Process` and updates `windows`, `workspaces`, `focusedWindowTitle`, and `driveGauge`.

## Niri IPC (`niri msg`)

```sh
niri msg --json event-stream
niri msg --json windows
niri msg --json workspaces
niri msg action focus-window --id <id>
niri msg action focus-workspace <idx>
```

`EventStream` delivers initial snapshots and incremental `WindowOpenedOrChanged`, `WindowClosed`, `WindowFocusChanged`, and `WorkspaceActivated` events.
