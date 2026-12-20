import QtQuick
import Quickshell
import Quickshell.Io

QtObject {
    id: root
    readonly property string compositorName: "niri"
    readonly property var focusedWorkspace: workspaces.find(workspace => workspace.is_focused)
    readonly property int activeWorkspace: focusedWorkspace?.idx ?? 0
    readonly property string focusedOutput: focusedWorkspace?.output ?? ""
    readonly property bool workspaceSnapshotReady: _workspacesReady
    readonly property string socketPath: Quickshell.env("NIRI_SOCKET") ?? ""
    property var workspaces: []
    readonly property string focusedWindowTitle: windows.find(window => window.id === _focusedWindowId)?.title ?? ""
    property var windows: []
    property bool commandMenuOpen: false
    property bool overviewOpen: false
    property alias lockOnTargetId: targets.lockOnTargetId
    readonly property var lockOnTarget: targets.window
    readonly property bool gatherReady: _stream.connected && _windowsReady && _workspacesReady
        && Boolean(focusedWorkspace?.output) && /^\d+$/.test(focusedWorkspace?.id ?? "")
    property string _focusedWindowId: ""
    property string _commandMenuWindowId: ""
    readonly property TargetModel targetModel: TargetModel {
        id: targets
        adapter: root
        windows: root.windows
    }
    property var _actionQueue: []
    property var _actionPending: null
    property bool _windowsReady: false
    property bool _workspacesReady: false

    property var _reconnectTimer: Timer {
        interval: 1000
        repeat: false
        onTriggered: _stream.connected = true
    }

    property var _stream: Socket {
        path: root.socketPath
        Component.onCompleted: if (path) connected = true
        onConnectedChanged: {
            if (connected) {
                write('"EventStream"\n')
                flush()
            } else {
                root._disconnect()
            }
        }
        onError: root._disconnect()
        parser: SplitParser {
            onRead: function(line) {
                if (!line || line.length === 0) return
                try {
                    var ev = root._parseEvent(line)
                    if (ev.WorkspacesChanged && ev.WorkspacesChanged.workspaces) {
                        root.workspaces = ev.WorkspacesChanged.workspaces
                        root._workspacesReady = true
                    } else if (ev.WorkspaceActivated) {
                        root._activateWorkspace(ev.WorkspaceActivated)
                    } else if (ev.OverviewOpenedOrClosed) {
                        root.overviewOpen = ev.OverviewOpenedOrClosed.is_open
                    } else if (ev.WindowsChanged && ev.WindowsChanged.windows) {
                        root.windows = ev.WindowsChanged.windows
                        root._windowsReady = true
                        if (!root._hasWindow(root.lockOnTargetId)) {
                            root.lockOnTargetId = ""
                        }
                        root._focusedWindowId = root.windows.find(window => window.is_focused)?.id ?? ""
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
                        if (win.is_focused) root._focusedWindowId = win.id
                        else if (win.id === root._focusedWindowId) root._focusedWindowId = ""
                    } else if (ev.WindowClosed) {
                        var closedId = ev.WindowClosed.id
                        var filtered = []
                        for (var m = 0; m < root.windows.length; m++) {
                            if (root.windows[m].id !== closedId) {
                                filtered.push(root.windows[m])
                            }
                        }
                        root.windows = filtered
                        if (closedId === root.lockOnTargetId) root.lockOnTargetId = ""
                        if (closedId === root._focusedWindowId) root._focusedWindowId = ""
                    } else if (ev.WindowFocusChanged) {
                        root._focusedWindowId = ev.WindowFocusChanged.id ?? ""
                    }
                } catch (e) {
                }
            }
        }
    }

    property var _commands: Socket {
        path: root.socketPath
        onConnectedChanged: {
            if (connected) root._drainQueue()
            else root._dropCommands()
        }
        onError: root._dropCommands()
        parser: SplitParser {
            onRead: function(line) {
                const reply = JSON.parse(line)
                if (reply.Err) console.warn("Niri action:", reply.Err)
                root._settleAction(reply.Ok === "Handled" ? "" : "failed")
                root._drainQueue()
            }
        }
    }

    function _activateWorkspace(event) {
        const target = workspaces.find(workspace => workspace.id === event.id)
        if (!target) return
        workspaces = workspaces.map(workspace => Object.assign({}, workspace, {
            is_active: workspace.output === target.output ? workspace.id === target.id : workspace.is_active,
            is_focused: event.focused ? workspace.id === target.id : workspace.is_focused
        }))
    }

    function activeWorkspaceOn(output) {
        if (!output) return 0
        return workspaces.find(workspace => workspace.output === output && workspace.is_active)?.idx ?? 0
    }

    function workspaceOn(output, index) {
        if (!output) return undefined
        return workspaces.find(workspace => workspace.output === output && workspace.idx === index)
    }

    function _parseEvent(line) {
        var exactIds = line.replace(/"(?:[^"\\]|\\.)*"(?:\s*:\s*[0-9]+(?=\s*[,}]))?/g, function(token) {
            return token.replace(/^"(id|workspace_id|active_window_id)"(\s*:\s*)([0-9]+)$/, '"$1"$2"$3"')
        })
        return JSON.parse(exactIds)
    }

    function _hasWindow(id) {
        if (!id) return false
        return windows.some(function(window) { return window.id === id })
    }

    function _settleAction(result) {
        const settled = _actionPending?.settled
        _actionPending = null
        if (settled) settled(result)
    }

    function _dropCommands() {
        const dropped = _actionQueue
        _actionQueue = []
        _settleAction("unavailable")
        for (const action of dropped) {
            if (action.settled) action.settled("unavailable")
        }
    }

    function _disconnect() {
        _windowsReady = false
        _workspacesReady = false
        overviewOpen = false
        lockOnTargetId = ""
        workspaces = []
        windows = []
        _focusedWindowId = ""
        _commandMenuWindowId = ""
        _dropCommands()
        _commands.connected = false
        _reconnectTimer.restart()
    }

    function _drainQueue() {
        if (!_commands.connected || _actionPending) return
        while (_actionQueue.length > 0) {
            const next = _actionQueue.shift()
            if (next.valid && !next.valid()) {
                if (next.settled) next.settled("invalid")
                continue
            }
            _actionPending = next
            _commands.write('{"Action":' + next.action + '}\n')
            _commands.flush()
            return
        }
    }

    function _exec(action, valid, settled) {
        if (!_stream.connected) return false
        _actionQueue.push({ action, valid, settled })
        if (_commands.connected) _drainQueue()
        else _commands.connected = true
        return true
    }

    function openOverview() {
        return _exec(JSON.stringify({OpenOverview: {}}))
    }

    function focusWorkspace(index) {
        _exec(JSON.stringify({FocusWorkspace: {reference: {Index: index}}}))
    }

    function _focusWorkspaceId(id, valid) {
        if (!/^\d+$/.test(id)) return false
        return _exec('{"FocusWorkspace":{"reference":{"Id":' + id + '}}}', valid)
    }

    function focusWorkspaceOn(output, index) {
        const workspace = workspaceOn(output, index)
        if (!workspace) return false
        return _focusWorkspaceId(workspace.id, () => workspaceOn(output, index)?.id === workspace.id)
    }

    function focusWorkspaceNamed(name) {
        const workspace = workspaces.find(candidate => candidate.name === name && Boolean(candidate.output))
        if (!workspace) return false
        return _focusWorkspaceId(workspace.id, () => workspaces.some(candidate =>
            candidate.id === workspace.id && candidate.name === name && Boolean(candidate.output)))
    }

    function focusWindow(id) {
        if (!_windowsReady || !_workspacesReady || !_hasWindow(id) || !/^\d+$/.test(id)) return false
        return _exec('{"FocusWindow":{"id":' + id + '}}', () => _hasWindow(id))
    }

    function gatherTargets(ids, destination, active, finished) {
        if (ids.length < 2 || new Set(ids).size !== ids.length || ids.some(id => !/^\d+$/.test(id))) {
            finished("lost")
            return
        }
        function unavailable() {
            if (!root.gatherReady) return "unavailable"
            if (root.focusedWorkspace.id !== destination) return "workspace"
            if (!ids.every(id => root._hasWindow(id))) return "lost"
            return ""
        }
        function move(index) {
            if (!active()) return
            const reason = unavailable()
            if (reason) {
                finished(reason)
                return
            }
            while (index < ids.length && root.windows.find(window => window.id === ids[index]).workspace_id === destination)
                index++
            if (index === ids.length) {
                finished("")
                return
            }
            const action = '{"MoveWindowToWorkspace":{"window_id":' + ids[index]
                + ',"reference":{"Id":' + destination + '},"focus":false}}'
            if (!root._exec(action, () => active() && !unavailable(), result => {
                if (!active()) return
                if (result === "") move(index + 1)
                else finished(result === "invalid" ? unavailable() : result)
            })) finished("unavailable")
        }
        move(0)
    }

    function spawnCommand(cmd) {
        const command = Array.isArray(cmd) ? cmd : [String(cmd)]
        return _exec(JSON.stringify({Spawn: {command}}))
    }

    function toggleCommandMenu() {
        _commandMenuWindowId = commandMenuOpen ? "" : _focusedWindowId
        commandMenuOpen = !commandMenuOpen
    }

    function toggleTarget() {
        if (lockOnTargetId) lockOnTargetId = ""
        else if (_windowsReady && _workspacesReady && _hasWindow(_focusedWindowId)) {
            lockOnTargetId = _focusedWindowId
        }
    }

    function focusTarget() {
        return focusWindow(lockOnTargetId)
    }

    function cycleTarget(delta) {
        if (!_windowsReady || !_workspacesReady) return false
        const current = lockOnTargetId || _focusedWindowId || _commandMenuWindowId
        const index = windows.findIndex(window => window.id === current)
        if (index < 0) return false
        const next = windows[(index + delta + windows.length) % windows.length].id
        if (!focusWindow(next)) return false
        lockOnTargetId = next
        return true
    }
}
