import QtQuick
import Quickshell

QtObject {
    property bool muted: false
    property QtObject coveredScreen
    property var _lastPlayed: ({})
    property QtObject _pointer
    property var _held: null
    property double _uncovered: 0
    onCoveredScreenChanged: {
        if (coveredScreen) cover()
        else uncover()
    }

    function cover() {
        const pos = _pointer?.hovered ? _pointer.point.position : null
        _held = pos ? {x: pos.x, y: pos.y} : null
    }

    function uncover() {
        if (_pointer?.hovered) _held = null
        _uncovered = Date.now()
    }

    function hover(pointer) {
        const pos = pointer.point.position
        const same = _held && pointer === _pointer && pos.x === _held.x && pos.y === _held.y
            && Date.now() - _uncovered < 2000
        _held = null
        _pointer = pointer
        if (!same) play("menu-move", true)
    }

    function play(eventId, distinct) {
        const now = Date.now()
        if (muted || !eventId || (!distinct && now - (_lastPlayed[eventId] || 0) < 100)) return
        _lastPlayed[eventId] = now
        Quickshell.execDetached(["canberra-gtk-play", "-i", String(eventId), "--property=canberra.xdg-theme.name=kingdom-hearts", "--property=canberra.enable=1"])
    }
}
