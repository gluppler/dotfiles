import QtQuick
import Quickshell

QtObject {
    property bool muted: false
    property var _lastPlayed: ({})

    function play(eventId) {
        const now = Date.now()
        if (muted || !eventId || now - (_lastPlayed[eventId] || 0) < 100) return
        _lastPlayed[eventId] = now
        Quickshell.execDetached(["canberra-gtk-play", "-i", String(eventId), "--property=canberra.xdg-theme.name=kingdom-hearts", "--property=canberra.enable=1"])
    }
}
