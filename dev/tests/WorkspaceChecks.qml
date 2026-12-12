import QtQml
import "../../config/quickshell/WorkspaceReadings.js" as Readings
import "../../config/quickshell" as Desktop

QtObject {
    readonly property Desktop.TargetModel targets: Desktop.TargetModel {
        adapter: QtObject {
            readonly property bool gatherReady: true
            readonly property var workspaces: []
            readonly property var focusedWorkspace: ({ id: 8 })
        }
    }

    function checkTargets() {
        let reads = 0
        const rows = ["one", "two", "three"].map(key => ({ get id() { reads++; return key } }))
        targets.windows = rows
        if (targets.window !== undefined || reads !== 0)
            throw new Error("An unlocked snapshot scanned window IDs")
        targets.lockOnTargetId = "two"
        if (targets.window !== rows[1])
            throw new Error("Lock did not resolve the selected window")
        targets.open = true
        targets.mark("one")
        targets.mark("two")
        targets.advance()
        if (targets.phase !== "confirming")
            throw new Error("Multiple targets did not reach confirmation")
        targets.windows = [rows[0], rows[2]]
        if (targets.window !== undefined || targets.phase !== "selecting" ||
            targets.feedback !== "lost" || targets.selectedIds.join() !== "one")
            throw new Error("Target loss kept an obsolete lock or confirmation")
    }
    function checkReadings() {
        const first = Readings.traffic("  wlan0: 1024 0 0 0 0 0 0 0 0", "wlan0", 1000, null)
        const next = Readings.traffic("eth0: 0\n  wlan0: 4096 0 0 0 0 0 0 0 1024", "wlan0", 3000, first)
        if (first.rxKiBps !== -1 || next.rxKiBps !== 1.5 || next.txKiBps !== 0.5)
            throw new Error("Wrong interface rate")
        if (Readings.traffic(" wlan0: 0 0 0 0 0 0 0 0 0", "wlan0", 5000, next).rxKiBps !== -1)
            throw new Error("Reused counters after reset")
        if (Readings.diskDue(60999, 1000) || !Readings.diskDue(61000, 1000) || !Readings.diskDue(1000, 61000))
            throw new Error("Wrong disk interval or stale deadline after a clock correction")
    }

    Component.onCompleted: Qt.callLater(() => {
        try {
            checkReadings()
            checkTargets()
            Qt.exit(0)
        } catch (error) {
            console.error(error)
            Qt.exit(1)
        }
    })
}
