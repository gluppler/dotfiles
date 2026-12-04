import QtQuick
import Quickshell.Io

QtObject {
    id: root
    readonly property string compositorName: "mangowm"
    property int activeWorkspace: 1
    property var workspaces: []
    property string focusedWindowTitle: ""
    property var windows: []
    property real driveGauge: 0.0
    property bool commandMenuOpen: false
    property string lockOnTargetId: ""

    property var _streamProc: Process {
        command: ["mmsg", "-w"]
        running: true
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                var parts = line.trim().split(/\s+/)
                if (parts.length < 3) return
                var kind = parts[1]
                if (kind === "tag") {
                    var idx = parseInt(parts[2])
                    if (!isNaN(idx) && parts[3] === "1") {
                        root.activeWorkspace = idx
                    }
                } else if (kind === "title") {
                    root.focusedWindowTitle = parts.slice(2).join(" ")
                } else if (kind === "clients") {
                    root.driveGauge = Math.min(1.0, parseInt(parts[2]) / 8.0)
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
        activeWorkspace = id
        _exec(["mmsg", "-t", String(id)])
    }

    function focusWindow(id) {
        lockOnTargetId = String(id)
        _exec(["mmsg", "-d", "focusid,client," + String(id)])
    }

    function spawnCommand(cmd) {
        _exec(["mmsg", "-d", "spawn," + cmd])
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
