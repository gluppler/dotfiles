import QtQuick
import Quickshell.Io

QtObject {
    id: root
    readonly property string compositorName: "mangowm"
    property int activeWorkspace: 0
    property var workspaces: []
    property string focusedWindowTitle: ""
    property var windows: []
    property real driveGauge: 0.0
    property bool commandMenuOpen: false
    property string lockOnTargetId: ""
    property var _actionQueue: []
    property bool _clientsReady: false
    property bool _monitorsReady: false

    property var _reconnectTimer: Timer {
        interval: 1000
        repeat: false
        onTriggered: {
            if (!_clientStreamProc.running) _clientStreamProc.running = true
            if (!_monitorStreamProc.running) _monitorStreamProc.running = true
        }
    }

    property var _clientStreamProc: Process {
        command: ["mmsg", "watch", "all-clients"]
        running: true
        onExited: function(code, status) {
            root._disconnect()
        }
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                try {
                    root._acceptClients(JSON.parse(line))
                } catch (e) {
                    root._acceptClients({})
                }
            }
        }
    }

    property var _monitorStreamProc: Process {
        command: ["mmsg", "watch", "all-monitors"]
        running: true
        onExited: function(code, status) {
            root._disconnect()
        }
        stdout: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                try {
                    root._acceptMonitors(JSON.parse(line))
                } catch (e) {
                    root._acceptMonitors({})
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

    function _acceptClients(packet) {
        _clientsReady = Array.isArray(packet.clients)
        windows = _clientsReady ? packet.clients.filter(function(client) {
            return Number.isInteger(client.id) && client.id >= 0 && client.id <= 4294967295
        }).map(function(client) {
            return {
                id: String(client.id),
                title: client.title || client.appid || "",
                is_focused: client.is_focused,
                monitor: client.monitor,
                tags: client.tags
            }
        }) : []
        var focused = windows.find(function(window) { return window.is_focused })
        focusedWindowTitle = focused ? focused.title : ""
        if (!_hasWindow(lockOnTargetId)) lockOnTargetId = ""
        driveGauge = Math.min(1.0, windows.length / 8.0)
    }

    function _acceptMonitors(packet) {
        var selected = Array.isArray(packet.monitors)
            ? packet.monitors.filter(function(monitor) { return monitor.active === true })
            : []
        _monitorsReady = selected.length === 1 && Array.isArray(selected[0].tags)
        workspaces = _monitorsReady ? selected[0].tags : []
        var active = workspaces.find(function(tag) { return tag.is_active === true })
        activeWorkspace = active ? active.index : 0
    }

    function _hasWindow(id) {
        if (!id) return false
        return windows.some(function(window) { return window.id === id })
    }

    function _disconnect() {
        _actionQueue = []
        _acceptClients({})
        _acceptMonitors({})
        _actionProc.running = false
        _clientStreamProc.running = false
        _monitorStreamProc.running = false
        _reconnectTimer.restart()
    }

    function _drainQueue() {
        while (!_actionProc.running && _actionQueue.length > 0) {
            var next = _actionQueue.shift()
            if (!next.targetId || (_clientsReady && _monitorsReady && _hasWindow(next.targetId))) {
                _actionProc.command = next.args
                _actionProc.running = true
                return
            }
        }
    }

    function _exec(args, targetId) {
        _actionQueue.push({ args: args, targetId: targetId })
        _drainQueue()
    }

    function focusWorkspace(id) {
        _exec(["mmsg", "dispatch", "view", String(id)])
    }

    function focusWindow(id) {
        if (_clientsReady && _monitorsReady && _hasWindow(id)) {
            _exec(["mmsg", "dispatch", "focusid", "client," + id], id)
        }
    }

    function spawnCommand(cmd) {
        var cmdStr = Array.isArray(cmd) ? cmd.join(" ") : String(cmd)
        _exec(["mmsg", "dispatch", "spawn", cmdStr])
    }

    function toggleCommandMenu() {
        commandMenuOpen = !commandMenuOpen
    }

    function cycleTarget(delta) {
        if (!_clientsReady || !_monitorsReady || windows.length === 0) return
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
