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
    readonly property var outcome: _report?.counts ?? null
    property var _report: null
    property var _batch: null
    property Timer _deadline: Timer {
        interval: 2000
        onTriggered: root.interrupt("failed")
    }

    onWindowsChanged: if (_report || selectedIds.length) reconcile()
    onWorkspacesChanged: if (destination) checkWorkspace()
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
        _deadline.stop()
        _batch = null
        _report = null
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
        if (_report) {
            const marks = selectedIds
            reportPlacement(_report.attempt)
            if (phase === "confirming" && (marks.length !== selectedIds.length || marks.some((id, i) => id !== selectedIds[i])))
                interrupt("changed")
            return
        }
        if (!selectedIds.every(id => windows.some(w => w.id === id))) interrupt("lost")
        else if (_batch) progress()
    }

    function checkWorkspace() {
        const current = workspaces.find(w => w.is_focused)
        if (current?.id !== destination.id || current.output !== destination.output) interrupt("workspace")
        else destination = current
    }

    function placed() {
        return selectedIds.filter(id => windows.some(w => w.id === id && w.workspace_id === destination.id))
    }

    function reportPlacement(attempt) {
        const locations = new Map(windows.map(w => [w.id, w.workspace_id]))
        attempt.ids = attempt.ids.filter(id => locations.has(id))
        const closed = attempt.total - attempt.ids.length
        selectedIds = attempt.ids.filter(id => locations.get(id) !== attempt.destination)
        const remaining = selectedIds.length
        const present = attempt.ids.filter(id => locations.get(id) === attempt.destination && attempt.present.includes(id)).length
        const moved = attempt.ids.length - remaining - present
        _report = { attempt, counts: { moved, present, closed, remaining } }
        if (feedback === "present" && (closed || remaining)) feedback = closed ? "lost" : "failed"
        if (feedback === "minimum" && remaining >= 2) feedback = "changed"
    }

    function interrupt(reason) {
        _deadline.stop()
        if (_batch) reportPlacement({ids: selectedIds, total: selectedIds.length, destination: destination.id, present: _batch.present})
        else selectedIds = selectedIds.filter(id => windows.some(w => w.id === id))
        _batch = null
        destination = null
        phase = "selecting"
        feedback = reason
    }

    function mark(id) {
        if (!open || !ready || phase !== "selecting" || !windows.some(window => window.id === id)) return
        selectedIds = selectedIds.includes(id) ? selectedIds.filter(value => value !== id) : selectedIds.concat(id)
        _report = null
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
        checkWorkspace()
        if (!destination) return
        _report = null
        phase = "executing"
        const present = placed()
        _batch = { present, confirmed: present, waiting: "", accepted: false }
        reconcile()
    }

    function progress() {
        const batch = _batch
        const there = placed()
        if (batch.confirmed.some(id => !there.includes(id))) return interrupt("failed")
        if (batch.waiting && (!batch.accepted || !there.includes(batch.waiting))) return
        const next = selectedIds.find(id => !there.includes(id))
        if (!next) {
            if (batch.present.length === selectedIds.length) interrupt("present")
            else dismiss()
            return
        }
        batch.confirmed = there
        batch.waiting = next
        batch.accepted = false
        _deadline.restart()
        const active = () => _batch === batch && batch.waiting === next
        if (!adapter.moveTarget(next, destination, active, result => {
            if (!active()) return
            if (result) {
                interrupt(result === "invalid" ? "failed" : result)
                return
            }
            batch.accepted = true
            reconcile()
        })) interrupt("unavailable")
    }
}
