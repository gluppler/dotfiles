import QtQuick

QtObject {
    id: root
    required property var adapter
    property var windows: []
    readonly property var workspaces: adapter.workspaces
    property string lockOnTargetId: ""
    readonly property var window: lockOnTargetId ? windows.find(window => window.id === lockOnTargetId) : undefined
    readonly property bool ready: adapter.gatherReady
    property bool open: false
    property var selectedIds: []
    property string phase: "selecting"
    property var destination: null
    property string feedback: ""
    property int _attempt: 0

    onWindowsChanged: if (selectedIds.length) reconcile()
    onReadyChanged: availabilityChanged()

    function availabilityChanged() {
        if (!open) return
        if (!ready) {
            reset()
            feedback = "unavailable"
        } else if (feedback === "unavailable") {
            feedback = ""
        }
    }

    function reset() {
        _attempt++
        selectedIds = []
        destination = null
        phase = "selecting"
        feedback = ""
    }

    function dismiss() {
        open = false
        reset()
    }

    function reconcile() {
        const live = selectedIds.filter(id => windows.some(window => window.id === id))
        if (live.length === selectedIds.length) return
        selectedIds = live
        if (phase === "confirming") {
            destination = null
            phase = "selecting"
        }
        feedback = "lost"
    }

    function mark(id) {
        if (!open || !ready || phase !== "selecting" || !windows.some(window => window.id === id)) return
        selectedIds = selectedIds.includes(id) ? selectedIds.filter(value => value !== id) : selectedIds.concat(id)
        feedback = ""
    }

    function advance() {
        if (!open || !ready || phase === "executing") return
        if (selectedIds.length < 2) {
            feedback = "minimum"
            return
        }
        if (phase === "selecting") {
            destination = adapter.focusedWorkspace
            phase = "confirming"
            feedback = ""
            return
        }
        phase = "executing"
        const attempt = ++_attempt
        adapter.gatherTargets(selectedIds, destination.id, () => attempt === _attempt, result => {
            if (attempt !== _attempt) return
            if (result === "") {
                dismiss()
            } else {
                destination = null
                phase = "selecting"
                feedback = result
            }
        })
    }
}
