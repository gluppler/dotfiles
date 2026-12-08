import QtQuick
import Quickshell.Io

QtObject {
    id: root
    property bool muted: false

    property var _proc: Process {
        running: false
    }

    function play(eventId) {
        if (!muted && eventId && !_proc.running) {
            _proc.command = ["canberra-gtk-play", "-i", String(eventId), "-t", "kingdom-hearts"]
            _proc.running = true
        }
    }
}
