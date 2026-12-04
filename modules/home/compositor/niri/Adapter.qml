import QtQuick
import Quickshell.Io

QtObject {
    id: root
    readonly property string compositorName: "niri"
    property int activeWorkspace: 1
    property var workspaces: []
    property string focusedWindowTitle: ""
    property var windows: []
    property real driveGauge: 0.0
    property bool commandMenuOpen: false
    property string lockOnTargetId: ""

    property var _streamProc: Process {
        command: ["niri", "msg", "--json", "event-stream"]
        running: true
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                try {
                    var ev = JSON.parse(line)
                    if (ev.WorkspacesChanged && ev.WorkspacesChanged.workspaces) {
                        root.workspaces = ev.WorkspacesChanged.workspaces
                        for (var i = 0; i < root.workspaces.length; i++) {
                            if (root.workspaces[i].is_active) {
                                root.activeWorkspace = root.workspaces[i].idx || (i + 1)
                                break
                            }
                        }
                    } else if (ev.WorkspaceActivated) {
                        root.activeWorkspace = ev.WorkspaceActivated.id || root.activeWorkspace
                    } else if (ev.WindowsChanged && ev.WindowsChanged.windows) {
                        root.windows = ev.WindowsChanged.windows
                        for (var j = 0; j < root.windows.length; j++) {
                            if (root.windows[j].is_focused) {
                                root.focusedWindowTitle = root.windows[j].title || ""
                                break
                            }
                        }
                    } else if (ev.WindowFocusChanged) {
                        root.lockOnTargetId = ev.WindowFocusChanged.id ? String(ev.WindowFocusChanged.id) : ""
                    }
                } catch (e) {
                }
            }
        }
    }

    property var _actionProc: Process {
        running: false
    }

    function _exec(args) {
        _actionProc.command = args
        _actionProc.running = true
    }

    function focusWorkspace(id) {
        _exec(["niri", "msg", "action", "focus-workspace", String(id)])
    }

    function focusWindow(id) {
        _exec(["niri", "msg", "action", "focus-window", "--id", String(id)])
    }

    function spawnCommand(cmd) {
        _exec(["niri", "msg", "action", "spawn", "--", cmd])
    }

    function toggleCommandMenu() {
        commandMenuOpen = !commandMenuOpen
    }

    function cycleTarget(delta) {
        if (!windows || windows.length === 0) return
        var idx = 0
        for (var i = 0; i < windows.length; i++) {
            if (String(windows[i].id) === lockOnTargetId) {
                idx = i
                break
            }
        }
        var next = (idx + delta) % windows.length
        if (next < 0) next += windows.length
        lockOnTargetId = String(windows[next].id)
        focusWindow(windows[next].id)
    }
}
