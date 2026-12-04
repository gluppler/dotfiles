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
    property var _actionQueue: []

    property var _reconnectTimer: Timer {
        interval: 1000
        repeat: false
        onTriggered: {
            _streamProc.running = true
        }
    }

    property var _streamProc: Process {
        command: ["niri", "msg", "--json", "event-stream"]
        running: true
        onExited: function(code, status) {
            _reconnectTimer.start()
        }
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
                        var targetId = ev.WorkspaceActivated.id
                        for (var w = 0; w < root.workspaces.length; w++) {
                            if (root.workspaces[w].id === targetId) {
                                root.activeWorkspace = root.workspaces[w].idx || (w + 1)
                                break
                            }
                        }
                    } else if (ev.WindowsChanged && ev.WindowsChanged.windows) {
                        root.windows = ev.WindowsChanged.windows
                        root.driveGauge = Math.min(1.0, root.windows.length / 8.0)
                        for (var j = 0; j < root.windows.length; j++) {
                            if (root.windows[j].is_focused) {
                                root.focusedWindowTitle = root.windows[j].title || ""
                                break
                            }
                        }
                    } else if (ev.WindowOpenedOrChanged && ev.WindowOpenedOrChanged.window) {
                        var win = ev.WindowOpenedOrChanged.window
                        var nextWins = root.windows.slice()
                        var found = false
                        for (var k = 0; k < nextWins.length; k++) {
                            if (nextWins[k].id === win.id) {
                                nextWins[k] = win
                                found = true
                                break
                            }
                        }
                        if (!found) {
                            nextWins.push(win)
                        }
                        root.windows = nextWins
                        root.driveGauge = Math.min(1.0, root.windows.length / 8.0)
                        if (win.is_focused) {
                            root.focusedWindowTitle = win.title || ""
                        }
                    } else if (ev.WindowClosed) {
                        var closedId = ev.WindowClosed.id
                        var filtered = []
                        for (var m = 0; m < root.windows.length; m++) {
                            if (root.windows[m].id !== closedId) {
                                filtered.push(root.windows[m])
                            }
                        }
                        root.windows = filtered
                        root.driveGauge = Math.min(1.0, root.windows.length / 8.0)
                        if (String(closedId) === root.lockOnTargetId) {
                            root.lockOnTargetId = ""
                        }
                    } else if (ev.WindowFocusChanged) {
                        var fid = ev.WindowFocusChanged.id
                        if (!fid) {
                            root.focusedWindowTitle = ""
                        } else {
                            for (var p = 0; p < root.windows.length; p++) {
                                if (root.windows[p].id === fid) {
                                    root.focusedWindowTitle = root.windows[p].title || ""
                                    break
                                }
                            }
                        }
                    }
                } catch (e) {
                }
            }
        }
    }

    property var _actionProc: Process {
        running: false
        onExited: function(code, status) {
            root._drainQueue()
        }
    }

    function _drainQueue() {
        if (_actionProc.running || _actionQueue.length === 0) return
        var next = _actionQueue.shift()
        _actionProc.command = next
        _actionProc.running = true
    }

    function _exec(args) {
        _actionQueue.push(args)
        _drainQueue()
    }

    function focusWorkspace(id) {
        _exec(["niri", "msg", "action", "focus-workspace", String(id)])
    }

    function focusWindow(id) {
        _exec(["niri", "msg", "action", "focus-window", "--id", String(id)])
    }

    function spawnCommand(cmd) {
        var argv = Array.isArray(cmd) ? cmd : [String(cmd)]
        _exec(["niri", "msg", "action", "spawn", "--"].concat(argv))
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
