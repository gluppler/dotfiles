import QtQuick
import Quickshell
import Quickshell.Io

ShellRoot {
    id: root
    property var stream: null
    property int requests: 0
    property bool retried: false

    function send(peer, message) {
        peer.write(JSON.stringify(message) + "\n")
        peer.flush()
    }

    function receive(peer, message) {
        if (message === "EventStream") {
            stream = peer
            send(peer, {WorkspacesChanged: {workspaces: [{id: 7, is_focused: true, output: "eDP-1"}]}})
            send(peer, {WindowsChanged: {windows: [11, 12, 13, 14].map(id => ({id, workspace_id: 8}))}})
            return
        }
        const action = message.Action
        const moved = action.MoveWindowToWorkspace?.window_id
        requests++
        if (requests === 1 && moved === 11) {
            peer.stalled = true
            return
        }
        if (!retried || peer.stalled) throw Error("reused stalled connection")
        if (requests === 2 && action.FocusWindow?.id === 13) {
            send(peer, {Ok: "Handled"})
            return
        }
        if ((requests !== 3 || moved !== 11) && (requests !== 4 || moved !== 12))
            throw Error("unexpected command " + JSON.stringify(action))
        send(peer, {Ok: "Handled"})
        send(stream, {WindowOpenedOrChanged: {window: {id: moved, workspace_id: 7}}})
    }

    SocketServer {
        id: server
        path: Quickshell.env("XDG_RUNTIME_DIR") + "/shotlock-test.sock"
        active: Quickshell.env("NIRI_SOCKET") === path
        handler: Socket {
            id: connection
            property bool stalled: false
            parser: SplitParser {
                onRead: line => root.receive(connection, JSON.parse(line))
            }
        }
    }

    Loader {
        id: loader
        active: false
        sourceComponent: Adapter {}
        Component.onCompleted: Qt.callLater(() => active = server.active)
    }

    Connections {
        target: loader.item?.targetModel ?? null

        function onReadyChanged() {
            if (!target.ready || !root.stream || root.requests) return
            target.open = true
            target.mark("11")
            target.mark("12")
            target.advance()
            target.advance()
        }

        function onFeedbackChanged() {
            if (target.feedback !== "failed" || root.retried) return
            root.retried = true
            loader.item.focusWindow("13")
            loader.item.focusWindow("14")
            root.send(root.stream, {WindowClosed: {id: 14}})
            target.advance()
            target.advance()
        }

        function onOpenChanged() {
            if (!target.open && root.retried && root.requests === 4) {
                console.log("Shotlock queue recovered")
                Qt.quit()
            }
        }
    }

    Timer {
        interval: 8000
        running: true
        onTriggered: {
            console.error("Queue stalled after", root.requests, "requests", loader.item?.targetModel.feedback)
            Qt.exit(1)
        }
    }
}
