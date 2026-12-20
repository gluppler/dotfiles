import QtQuick
import QtTest

Item {
    width: 480
    height: 540

    QtObject {
        id: compositor
        property bool gatherReady: true
        property var workspaces: []
        readonly property var focusedWorkspace: workspaces.find(w => w.is_focused)
        property var requests: []
        function moveTarget(id, destination, valid, reply) {
            requests.push({id, destination, valid, reply})
            return true
        }
    }

    TargetModel {
        id: model
        adapter: compositor
    }

    Shotlock {
        id: view
        width: 440
        targets: model
        driveForms: []
        theme: ({
            fontData: "Sans", textPrimary: "white", textMuted: "#b1bfcc", accentGold: "#ffd862",
            accentInfo: "#78c0fe", surface1: "#081236", surface3: "#284379",
            borderWidth: 1, radius: 10, menuGlove: ""
        })
        unit: 1
        reducedMotion: true
    }

    TestCase {
        name: "Shotlock"
        when: windowShown

        function init() {
            model.dismiss()
            model.windows = []
            compositor.requests = []
            compositor.gatherReady = true
            compositor.workspaces = [{id: "7", name: "World", idx: 1, output: "eDP-1", is_focused: true}]
            model.windows = [{id: "11", title: "A", workspace_id: "2"},
                             {id: "12", title: "B", workspace_id: "3"},
                             {id: "13", title: "C", workspace_id: "7"}]
            model.open = true
            view.forceActiveFocus()
        }

        function begin() {
            model.mark("11")
            model.mark("12")
            keyClick(Qt.Key_Return)
            compare(model.phase, "confirming")
            compare(compositor.requests.length, 0)
            keyClick(Qt.Key_Return)
            compare(compositor.requests.length, 1)
        }

        function arrive(id) {
            model.windows = model.windows.map(w => w.id === id ? Object.assign({}, w, {workspace_id: "7"}) : w)
        }

        function test_one_ack_is_not_a_move() {
            begin()
            compositor.requests[0].reply("")
            compare(model.phase, "executing")
            compare(compositor.requests.length, 1)
            tryCompare(model, "phase", "selecting", 3800)
            compare(model.feedback, "failed")
            compare(model.selectedIds, ["11", "12"])
            compare(compositor.requests.length, 1)
            keyClick(Qt.Key_Return)
            compare(model.phase, "confirming")
            arrive("11")
            compare(model.phase, "selecting")
            compare(model.feedback, "changed")
            compare(model.selectedIds, ["12"])
            compare(model.outcome, {moved: 1, present: 0, closed: 0, remaining: 1})
            compare(compositor.requests.length, 1)
            verify(model.open)
        }

        function test_reconfirm_after_interruption() {
            begin()
            compositor.requests[0].reply("failed")
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_Return)
            compare(model.phase, "executing")
            compare(model.outcome, null)
            compare(compositor.requests.length, 2)
            compare(compositor.requests[1].id, "11")
            keyClick(Qt.Key_Escape)
            verify(!compositor.requests[1].valid())
        }

        function test_placement_and_reply_can_arrive_in_either_order() {
            begin()
            arrive("11")
            compare(compositor.requests.length, 1)
            compositor.requests[0].reply("")
            compare(compositor.requests[1].id, "12")
            compositor.requests[1].reply("")
            verify(model.open)
            arrive("12")
            verify(!model.open)
        }

        function test_partial_response_counts_only_live_placements() {
            model.mark("13")
            begin()
            compare(compositor.requests[0].id, "11")
            arrive("11")
            compositor.requests[0].reply("")
            compositor.requests[1].reply("failed")
            compare(model.selectedIds, ["12"])
            compare(model.outcome, {moved: 1, present: 1, closed: 0, remaining: 1})
            verify(view.summary.includes("移動済 1"))
            verify(view.summary.includes("未移動 1"))
            verify(model.open)
            keyClick(Qt.Key_Return)
            compare(model.feedback, "minimum")
            arrive("12")
            compare(model.selectedIds, [])
            compare(model.outcome, {moved: 2, present: 1, closed: 0, remaining: 0})
            compare(compositor.requests.length, 2)
        }

        function test_confirmed_window_disappears() {
            begin()
            compositor.requests[0].reply("")
            arrive("11")
            model.windows = model.windows.slice(1)
            compare(model.feedback, "lost")
            compare(model.outcome, {moved: 0, present: 0, closed: 1, remaining: 1})
            verify(view.summary.includes("終了 1"))
            compare(model.selectedIds, ["12"])
            verify(!compositor.requests[1].valid())
            compositor.requests[1].reply("")
            compare(model.phase, "selecting")
            model.windows = model.windows.filter(w => w.id !== "12")
            compare(model.selectedIds, [])
            compare(model.outcome, {moved: 0, present: 0, closed: 2, remaining: 0})
            verify(!view.summary.includes("未移動 1"))
        }

        function test_lost_reply_does_not_overwrite_a_new_attempt() {
            begin()
            const first = compositor.requests[0]
            arrive("11")
            tryCompare(model, "phase", "selecting", 3800)
            compare(model.outcome, {moved: 1, present: 0, remaining: 1, closed: 0})
            compare(model.selectedIds, ["12"])
            model.mark("13")
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_Return)
            first.reply("failed")
            compare(model.phase, "executing")
            compositor.requests[1].reply("")
            arrive("12")
            verify(!model.open)
        }

        function test_escape_invalidates_the_waiting_reply() {
            begin()
            keyClick(Qt.Key_Escape)
            verify(!compositor.requests[0].valid())
            model.open = true
            arrive("11")
            compositor.requests[0].reply("")
            compare(model.selectedIds, [])
            compare(compositor.requests.length, 1)
        }

        function test_output_change_and_rename() {
            model.mark("11")
            model.mark("12")
            keyClick(Qt.Key_Return)
            compositor.workspaces = [{id: "7", name: "New", idx: 3, output: "eDP-1", is_focused: true}]
            compare(model.destination.name, "New")
            verify(view.summary.includes("New"))
            verify(view.summary.includes("eDP-1"))
            compositor.workspaces = [{id: "7", name: "New", idx: 3, output: "DP-1", is_focused: true}]
            compare(model.phase, "selecting")
            compare(model.feedback, "workspace")
            keyClick(Qt.Key_Return)
            compare(compositor.requests.length, 0)
        }

        function test_windows_already_home_need_no_request() {
            arrive("11")
            model.mark("11")
            model.mark("13")
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_Return)
            compare(compositor.requests.length, 0)
            compare(model.feedback, "present")
            compare(model.selectedIds, [])
            verify(view.summary.includes("元から 2"))
            model.windows = model.windows.filter(w => w.id !== "11")
            compare(model.feedback, "lost")
            compare(model.outcome, {moved: 0, present: 1, closed: 1, remaining: 0})
        }

        function test_lost_placement_does_not_resend() {
            begin()
            compositor.requests[0].reply("")
            arrive("11")
            model.windows = model.windows.map(w => w.id === "11" ? Object.assign({}, w, {workspace_id: "3"}) : w)
            compare(model.feedback, "failed")
            verify(!compositor.requests[1].valid())
            compare(model.selectedIds, ["11", "12"])
            compare(compositor.requests.length, 2)
        }

        function test_focus_follows_live_rows() {
            tryCompare(view, "cursorId", "11")
            keyClick(Qt.Key_Down)
            compare(view.cursorId, "12")
            model.windows = model.windows.filter(w => w.id !== "12")
            tryVerify(() => view.cursor >= 0)
            keyClick(Qt.Key_Space)
            compare(model.selectedIds, [view.cursorId])
            model.windows = []
            compare(view.cursor, -1)
            model.windows = [{id: "14", title: "D", workspace_id: "2"}]
            tryCompare(view, "cursorId", "14")
        }
    }
}
