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
    property var _actionQueue: []

    property var _reconnectTimer: Timer {
        interval: 1000
        repeat: false
        onTriggered: {
            if (!_clientStreamProc.running) _clientStreamProc.running = true
            if (!_tagStreamProc.running) _tagStreamProc.running = true
        }
    }

    property var _clientStreamProc: Process {
        command: ["mmsg", "watch", "all-clients"]
        running: true
        onExited: function(code, status) {
            _reconnectTimer.start()
        }
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                var trimmed = line.trim()
                if (trimmed.charAt(0) === "[" || trimmed.charAt(0) === "{") {
                    try {
                        var parsed = JSON.parse(trimmed)
                        var list = Array.isArray(parsed) ? parsed : (parsed.clients || [])
                        var mapped = []
                        var focusedTitle = ""
                        for (var i = 0; i < list.length; i++) {
                            var c = list[i]
                            var item = {
                                id: c.id !== undefined ? c.id : i,
                                title: c.title || c.app_id || "",
                                is_focused: Boolean(c.focused || c.is_focused)
                            }
                            if (item.is_focused) {
                                focusedTitle = item.title
                            }
                            mapped.push(item)
                        }
                        root.windows = mapped
                        root.focusedWindowTitle = focusedTitle
                        root.driveGauge = Math.min(1.0, mapped.length / 8.0)
                        return
                    } catch (e) {
                    }
                }
                var parts = trimmed.split(/\s+/)
                if (parts.length >= 3 && parts[1] === "title") {
                    root.focusedWindowTitle = parts.slice(2).join(" ")
                }
            }
        }
    }

    property var _tagStreamProc: Process {
        command: ["mmsg", "watch", "all-tags"]
        running: true
        onExited: function(code, status) {
            _reconnectTimer.start()
        }
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                var trimmed = line.trim()
                if (trimmed.charAt(0) === "[" || trimmed.charAt(0) === "{") {
                    try {
                        var parsed = JSON.parse(trimmed)
                        var list = Array.isArray(parsed) ? parsed : (parsed.tags || [])
                        root.workspaces = list
                        for (var i = 0; i < list.length; i++) {
                            if (list[i].focused || list[i].is_active) {
                                root.activeWorkspace = list[i].id || (i + 1)
                                break
                            }
                        }
                        return
                    } catch (e) {
                    }
                }
                var parts = trimmed.split(/\s+/)
                if (parts.length >= 4 && parts[1] === "tag" && parts[3] === "1") {
                    var idx = parseInt(parts[2])
                    if (!isNaN(idx)) {
                        root.activeWorkspace = idx
                    }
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
        _exec(["mmsg", "dispatch", "view", String(id)])
    }

    function focusWindow(id) {
        _exec(["mmsg", "dispatch", "focusid", "client," + String(id)])
    }

    function spawnCommand(cmd) {
        var cmdStr = Array.isArray(cmd) ? cmd.join(" ") : String(cmd)
        _exec(["mmsg", "dispatch", "spawn", cmdStr])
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
