# Wayland desktop, compositor IPC and Quickshell

This note covers the Wayland session primitives used by the NixOS daily driver.
Hyprland is superseded for active implementation; MangoWM and Niri are the two
approved compositor candidates.

## Core Wayland protocols and utilities

- **`xdg-shell`**: standard surface lifecycle for application windows (toplevels and popups).
- **`wlr-layer-shell`**: anchors panels, overlays, notification toasts, and lock/command menus (`keyboard_interactivity`: `none`, `on_demand`, or `exclusive`).
- **`xdg-desktop-portal`**: mediates screen sharing, file pickers, and URI opening across portals (`xdg-desktop-portal-wlr` / `xdg-desktop-portal-gnome` + `xdg-desktop-portal-gtk`).
- **`wl-clipboard`**: `wl-copy` and `wl-paste` for terminal (`foot`, `tmux`) and browser clipboard integration.

## MangoWM IPC (`7489df10`)

MangoWM exposes state subscriptions and explicit window dispatch through `mmsg`:

```sh
mmsg watch all-clients
mmsg watch focusing-client
mmsg watch all-tags
mmsg dispatch focusid client,<id>
```

Each `watch` stream is an independent subscription; adapters should wait for initial snapshots from all required streams before exposing window-targeting actions.

## Niri IPC (`81367d1c`)

Niri exposes a newline-delimited JSON protocol over `$NIRI_SOCKET`:

```sh
niri msg --json event-stream
niri msg --json windows
niri msg --json workspaces
niri msg action focus-window --id <id>
```

A single `EventStream` connection delivers initial state and incremental upserts/removals. Key workspaces by stable `workspace.id` rather than mutable indices, and run `xwayland-satellite` where X11 applications are required.

## Quickshell and QML (`v0.3.2`)

Use one Quickshell runtime with shared QML singletons and event-driven IPC:

- `Quickshell.Io.Socket` for direct Unix socket streams (such as `$NIRI_SOCKET`).
- `Quickshell.Io.Process` for supervised line-oriented streams (such as `mmsg watch`).
- `Quickshell.Wayland.WlrLayershell` for Command Menu (`KeyboardFocus.Exclusive` only while open) and non-focus-stealing HUD surfaces (`KeyboardFocus.None`).

Always release exclusive keyboard focus on cancel (`Esc`) and invalidate cached window IDs on IPC reconnect. Verify exact `niri msg` CLI flags and Quickshell `v0.3.2` QML types against the Nix-pinned builds.
