import QtQuick

QtObject {
    id: root
    property var windows: []
    property int lockedIndex: 0
    property string lockOnTargetId: ""

    function cycle(delta) {
        if (!windows || windows.length === 0) {
            lockedIndex = 0
            lockOnTargetId = ""
            return
        }
        var next = (lockedIndex + delta) % windows.length
        if (next < 0) next += windows.length
        lockedIndex = next
        lockOnTargetId = windows[lockedIndex].id ? String(windows[lockedIndex].id) : ""
    }

    function currentTarget() {
        if (!windows || windows.length === 0 || lockedIndex >= windows.length) {
            return null
        }
        return windows[lockedIndex]
    }
}
