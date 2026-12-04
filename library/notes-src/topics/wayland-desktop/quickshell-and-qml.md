# Quickshell QML, Layer-Shell & IPC

Use one Quickshell runtime with shared QML components (`ShellRoot`, `PanelWindow`, `CommandMenu`, `HudGauges`, `TargetModel`) and zero hardcoded hex colors (tokens loaded from `quickshell/palette.json`).

- **`Quickshell.Io.Process` + `SplitParser`**: supervises event-driven compositor streams (`niri msg --json event-stream`, `mmsg watch`).
- **`Quickshell.Io.FileView`**: loads `palette.json` asynchronously and sets `paletteReady` before instantiating `Component` loaders.
- **`Quickshell.Io.IpcHandler`**: exposes `commandMenu.toggle()` and `lockOn.cycle()` to compositor keybindings (`quickshell ipc call commandMenu toggle`).
- **`Quickshell.Wayland.WlrLayershell`**: grants `WlrKeyboardFocus.Exclusive` to `CommandMenu` only while open, and `WlrKeyboardFocus.None` to HUD surfaces.

Always release exclusive keyboard focus on cancel (`Esc`) and serialize action commands via `_actionQueue` to avoid overlapping `Process` races.
