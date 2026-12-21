import QtQuick
import QtTest
import Quickshell

Item {
    width: 2560
    height: 1440

    QtObject {
        id: session
        property bool commandMenuOpen: false
        property bool workspaceSnapshotReady: true
        property string lockOnTargetId: ""

        function toggleCommandMenu() { commandMenuOpen = !commandMenuOpen }
        function cycleTarget() { return false }
        function focusTarget() {
            if (!lockOnTargetId) return false
            tests.launches.push(lockOnTargetId)
            return true
        }
        function spawnCommand(command) {
            tests.launches.push(command)
            return true
        }
        function openOverview() {
            tests.launches.push("overview")
            return true
        }
        function activeWorkspaceOn(output) { return output === "fixture" ? 2 : 0 }
        function focusWorkspaceOn(output, index) {
            tests.launches.push([output, index])
            return true
        }
    }

    CommandMenu {
        id: menu
        width: 352
        anchors.bottom: parent.bottom
        adapter: session
        outputName: "fixture"
        reducedMotion: true
        theme: ({
            surface0: "black", surface1: "black", surface2: "black", accentGold: "white",
            accentInfo: "white", textMuted: "white", textPrimary: "white", lightCanvas: "white",
            lightTextActive: "black", lightSelectBarStart: "white", gaugeMpCobalt: "blue",
            border: "white", radius: 0, borderWidth: 1, fontUi: Qt.fontFamilies()[0]
        })
        soundCue: QtObject {
            function play(cue) { tests.cues.push(cue) }
        }
        onPauseRequested: {
            tests.launches.push("pause")
            session.toggleCommandMenu()
        }
        onDriveFormRequested: tests.launches.push("drive")
    }

    SignalSpy { id: dismissed; target: menu; signalName: "hidden" }

    Window {
        id: panel
        visible: false
        property int dismissals: 0
        width: menu.width
        height: 390
        Loader {
            id: freshMenu
            active: false
            focus: true
            width: parent.width
            sourceComponent: CommandMenu {
                theme: menu.theme
                adapter: session
                outputName: "fixture"
                reducedMotion: true
                onHidden: panel.dismissals++
            }
        }
    }

    TestCase {
        id: tests
        name: "CommandMenuInput"
        when: windowShown
        property var cues: []
        property var launches: []

        function app(id, name, genericName = "", keywords = []) {
            return {
                id, name, genericName, keywords, comment: "", noDisplay: false,
                runInTerminal: false, command: ["fixture"], execute() { launches.push(id) }
            }
        }

        function reopen() {
            verify(!session.commandMenuOpen)
            session.toggleCommandMenu()
        }

        function labelItem(label, item) {
            if (item.text === label) return item
            for (const child of item.children) {
                const match = labelItem(label, child)
                if (match) return match
            }
            return null
        }

        function buttonPoint(label) {
            const button = labelItem(label, menu)?.parent
            if (!button || !button.visible) return null
            const point = button.mapToItem(menu, button.width / 2, button.height / 2)
            for (let parent = button.parent; parent !== menu; parent = parent.parent) {
                if (!parent.clip) continue
                const local = parent.mapFromItem(menu, point.x, point.y)
                if (parent.moving || !parent.contains(local)) return null
            }
            return point
        }

        function init() {
            failOnWarning(/\.qml:\d+:/)
            session.workspaceSnapshotReady = true
            session.lockOnTargetId = ""
            menu.outputName = "fixture"
            const count = 14 - menu.categories.length
            DesktopEntries.applications = {
                values: Array.from({length: count}, (_, index) => {
                    const name = "App " + String(index + 1).padStart(2, "0")
                    return app(name, name, index + 1 === count ? "Web Browser" : "")
                })
            }
            session.toggleCommandMenu()
            tryCompare(menu, "shown", 1)
            verify(waitForRendering(menu))
            mouseMove(menu, 3, 3)
            cues = []
            launches = []
            Quickshell.calls = []
            compare(menu.slots.length, 14)
        }

        function cleanup() {
            if (freshMenu.active) {
                panel.hide()
                freshMenu.active = false
                menu.Window.window.requestActivate()
                tryVerify(() => menu.Window.active)
            }
            if (session.commandMenuOpen) session.toggleCommandMenu()
            tryCompare(menu, "shown", 0)
            menu.reducedMotion = true
        }

        function test_reduced_motion_is_immediate() {
            dismissed.clear()
            session.toggleCommandMenu()
            compare(menu.shown, 0)
            compare(menu.opacity, 0)
            compare(dismissed.count, 1)
            session.toggleCommandMenu()
            compare(menu.shown, 1)
            compare(menu.opacity, 1)
            compare(dismissed.count, 1)
        }

        function test_enable_reduced_motion_during_fade_data() {
            return [
                { tag: "closing", opening: false },
                { tag: "opening", opening: true }
            ]
        }

        function test_enable_reduced_motion_during_fade(data) {
            if (data.opening) session.toggleCommandMenu()
            dismissed.clear()
            menu.reducedMotion = false

            const fade = findChild(menu, "visibilityFade")
            let timing
            function recordTiming() { timing = [fade.duration, fade.easing.type] }
            fade.started.connect(recordTiming)
            session.toggleCommandMenu()
            fade.started.disconnect(recordTiming)
            compare(timing, data.opening ? [220, Easing.OutExpo] : [140, Easing.InCubic])
            tryVerify(() => menu.shown > 0 && menu.shown < 1, 500,
                      "The normal fade should reach an intermediate opacity")
            menu.reducedMotion = true

            const endpoint = data.opening ? 1 : 0
            const hiddenCount = data.opening ? 0 : 1
            compare(menu.shown, endpoint)
            compare(menu.opacity, endpoint)
            compare(dismissed.count, hiddenCount)

            menu.reducedMotion = false
            wait(250)
            compare(menu.shown, endpoint)
            compare(dismissed.count, hiddenCount)
        }

        function test_keyboard_then_pointer_on_final_viewport() {
            const first = buttonPoint(menu.slots[0].label)
            verify(first)
            keyClick(Qt.Key_Up)
            compare(menu.selectedIndex, 13)
            const app = menu.slots[8]
            const button = buttonPoint(app.label)
            verify(button, "Item 8 should be visible at the top of the final six-row viewport")
            compare(button.y, first.y)

            cues = []
            mouseMove(menu, button.x, button.y)
            mouseMove(menu, button.x + 8, button.y)
            const hoveredIndex = menu.selectedIndex
            mouseClick(menu, button.x + 8, button.y)
            compare(launches, [app.appId], "Clicking the hovered row should launch the app originally under the pointer")
            compare(hoveredIndex, 8)
            compare(cues, ["menu-move", "button-pressed"])
            verify(!session.commandMenuOpen)
        }

        function test_wheel_reaches_offscreen_app() {
            const app = menu.slots[13]
            verify(!buttonPoint(app.label))
            const middle = buttonPoint(menu.slots[3].label)
            verify(middle)
            mouseWheel(menu, middle.x, middle.y, 0, -1200)
            tryVerify(() => buttonPoint(app.label) !== null, 1500,
                "Wheel scrolling should make the final app visible from the first page")
            const button = buttonPoint(app.label)
            mouseMove(menu, button.x, button.y)
            mouseClick(menu, button.x, button.y)
            compare(launches, [app.appId])
            verify(!session.commandMenuOpen)
        }

        function test_keyboard_search_launch_and_escape_after_reopen() {
            const app = menu.slots[13]
            keyClick(Qt.Key_W)
            keyClick(Qt.Key_E)
            keyClick(Qt.Key_B)
            compare(menu.query, "web")
            compare(menu.slots.length, 1)
            keyClick(Qt.Key_Return)
            compare(launches, [app.appId])
            verify(!session.commandMenuOpen)
            keyClick(Qt.Key_Escape)
            verify(!session.commandMenuOpen)

            session.toggleCommandMenu()
            tryCompare(menu, "shown", 1)
            compare(menu.query, "")
            compare(menu.selectedIndex, 0)
            verify(buttonPoint(menu.slots[0].label))
            keyClick(Qt.Key_Escape)
            verify(!session.commandMenuOpen)
            compare(launches, [app.appId])
        }

        function test_search_app_names_and_terminal_launch() {
            const terminal = app("kitty", "Kitty", "Console", ["shell"])
            terminal.runInTerminal = true
            terminal.command = ["kitty", "literal ; value", "$(value)"]
            terminal.workingDirectory = "/working dir"
            DesktopEntries.applications = { values: [
                app("browser", "LibreWolf", "Web Browser", ["privacy"]),
                app("editor", "Éditeur", "Text", ["code"]),
                app("lang", "日本語入力", "Input Method", ["かな"]),
                terminal
            ] }

            compare(menu.slots.length, 9)
            menu.updateQuery(" WEB  Privacy ")
            compare(menu.slots.map(row => row.appId), ["browser"])
            keyClick(Qt.Key_Return)
            compare(launches, ["browser"])
            reopen()

            menu.updateQuery("e\u0301DITEUR")
            compare(menu.slots.map(row => row.appId), ["editor"])
            menu.updateQuery("かな")
            compare(menu.slots.map(row => row.appId), ["lang"])
            menu.updateQuery("missing")
            compare(menu.slots.length, 0)
            compare(menu.selectedIndex, -1)
            keyClick(Qt.Key_Down)
            keyClick(Qt.Key_Return)
            compare(launches, ["browser"])
            verify(session.commandMenuOpen)

            menu.updateQuery("shell")
            keyClick(Qt.Key_Return)
            compare(Quickshell.calls, [{
                command: ["foot", "--", "kitty", "literal ; value", "$(value)"],
                workingDirectory: "/working dir"
            }])
            compare(launches, ["browser"])
            verify(!session.commandMenuOpen)
        }

        function test_removed_app_cannot_launch_or_select_replacement() {
            const installed = [app("browser", "LibreWolf", "Web Browser")]
            DesktopEntries.applications = { values: installed }
            menu.updateQuery("browser")
            compare(menu.slots[menu.selectedIndex].appId, "browser")

            installed.splice(0, 1, app("different", "Another", "Web Browser"))
            keyClick(Qt.Key_Return)
            compare(menu.errorText, "起動失敗")
            compare(launches, [])
            verify(session.commandMenuOpen)

            DesktopEntries.applications = { values: installed }
            compare(menu.slots.map(row => row.appId), ["different"])
            compare(menu.selectedIndex, -1)
            keyClick(Qt.Key_Return)
            compare(launches, [])
            keyClick(Qt.Key_Down)
            compare(menu.slots[menu.selectedIndex].appId, "different")
            keyClick(Qt.Key_Return)
            compare(launches, ["different"])
            verify(!session.commandMenuOpen)
        }

        function test_press_cannot_launch_a_replacement_entry() {
            DesktopEntries.applications = { values: [app("first", "Browser")] }
            menu.updateQuery("browser")
            tryVerify(() => buttonPoint("Browser") !== null)
            const point = buttonPoint("Browser")
            mousePress(menu, point.x, point.y)
            DesktopEntries.applications = { values: [app("second", "Browser")] }
            compare(menu.slots[0].appId, "second")
            mouseRelease(menu, point.x, point.y)
            compare(launches, [])
            verify(session.commandMenuOpen)
        }

        function test_missing_executable_keeps_attempted_app_selected() {
            const missing = app("missing", "App Missing")
            missing.command = ["command-menu-nonexistent-fixture"]
            DesktopEntries.applications = { values: [app("available", "App Available"), missing] }
            menu.updateQuery("app")
            compare(menu.slots[menu.selectedIndex].appId, "available")
            compare(menu.slots[1].appId, "missing")
            menu.activateSlot(1)
            verify(session.commandMenuOpen, "The menu closed after activating a missing executable")
            compare(menu.slots[menu.selectedIndex].appId, "missing", "Keep the attempted app selected")
            compare(menu.errorText, "起動失敗")
            tryVerify(() => {
                const error = labelItem("起動失敗", menu)
                return error && error.visible
            })
            compare(launches, [])
            compare(Quickshell.calls, [])
        }

        function test_window_group_selection_and_recovery() {
            DesktopEntries.applications = { values: [] }
            compare(menu.slots.map(row => row.label), ["起動", "窓", "世界", "設定", "Nix 操作"])
            menu.choose(0)
            keyClick(Qt.Key_Down)
            compare(menu.selectedIndex, 1)
            menu.choose(0)
            keyClick(Qt.Key_Up)
            compare(menu.selectedIndex, 4)
            menu.activateSlot(1)
            compare(cues, ["menu-move", "menu-move", "button-pressed"])

            keyClick(Qt.Key_1)
            compare(menu.errorText, "対象なし")
            verify(session.commandMenuOpen)
            keyClick(Qt.Key_3)
            compare(menu.selectedIndex, 2)
            compare(menu.errorText, "対象なし")
            compare(launches, [])
            verify(session.commandMenuOpen)
            keyClick(Qt.Key_H)
            compare(menu.category, -1)
            compare(menu.selectedIndex, 1)
            keyClick(Qt.Key_Return)
            session.lockOnTargetId = "18446744073709551615"
            keyClick(Qt.Key_3)
            compare(launches, ["18446744073709551615"])
            verify(!session.commandMenuOpen)
        }

        function test_command_and_workspace_routes() {
            menu.activateSlot(0)
            session.workspaceSnapshotReady = false
            menu.activateSlot(1)
            compare(menu.errorText, "接続なし")
            compare(launches, [])
            verify(session.commandMenuOpen)
            session.workspaceSnapshotReady = true
            menu.activateSlot(1)
            compare(launches, [["foot", "-e", "yazi"]])
            reopen()

            menu.activateSlot(2)
            menu.activateSlot(0)
            compare(launches[1], "overview")
            reopen()
            menu.activateSlot(2)
            menu.activateSlot(1)
            compare(launches[2], ["fixture", 3])
            reopen()
            menu.outputName = ""
            menu.activateSlot(2)
            menu.activateSlot(1)
            compare(launches.length, 3)
            compare(menu.errorText, "移動先なし")
            verify(session.commandMenuOpen)
        }

        function test_settings_routes() {
            menu.activateSlot(3)
            menu.activateSlot(0)
            compare(launches, ["pause"])
            reopen()
            menu.activateSlot(3)
            menu.activateSlot(1)
            compare(launches, ["pause", "drive"])
            verify(!session.commandMenuOpen)
        }

        function test_cancel_before_focus() {
            panel.dismissals = 0
            freshMenu.active = true
            freshMenu.item.activateSlot(0)
            compare(freshMenu.item.category, -1)
            verify(!freshMenu.item.searchReady)
            session.toggleCommandMenu()
            compare(panel.dismissals, 1)
            compare(freshMenu.item.opacity, 0)
        }

        function test_reopen_during_close_before_focus_returns() {
            freshMenu.active = true
            panel.show()
            panel.requestActivate()
            tryVerify(() => freshMenu.item.searchReady)
            menu.Window.window.requestActivate()
            tryVerify(() => !freshMenu.activeFocus)
            freshMenu.item.reducedMotion = false
            session.toggleCommandMenu()
            session.toggleCommandMenu()
            verify(!freshMenu.item.searchReady)
            compare(freshMenu.item.opacity, 0)
            panel.requestActivate()
            tryVerify(() => freshMenu.item.searchReady)
            tryCompare(freshMenu.item, "opacity", 1)
        }

        function test_reverse_fade_with_keyboard_focus() {
            menu.reducedMotion = false
            session.toggleCommandMenu()
            tryVerify(() => menu.shown > 0 && menu.shown < 1, 500)
            const partial = menu.shown
            session.toggleCommandMenu()
            verify(menu.searchReady)
            compare(menu.shown, partial)
            tryCompare(menu, "shown", 1)
        }

        function test_search_on_first_open() {
            freshMenu.active = true
            verify(!freshMenu.activeFocus)
            compare(freshMenu.item.opacity, 0)
            panel.show()
            panel.requestActivate()
            tryVerify(() => freshMenu.activeFocus)
            verify(freshMenu.item.searchReady)
            compare(freshMenu.item.opacity, 1)
            keyClick(Qt.Key_N)
            keyClick(Qt.Key_I)
            keyClick(Qt.Key_X)
            compare(freshMenu.item.query, "nix")
            keyClick(Qt.Key_Return)
            compare(freshMenu.item.category, 4)
            verify(!freshMenu.item.searchReady)
            compare(freshMenu.item.opacity, 1)
            compare(launches, [])
            compare(Quickshell.calls, [])
        }

        function test_package_routes() {
            session.workspaceSnapshotReady = false
            const actions = ["search", "install", "remove"]
            for (const [index, action] of actions.entries()) {
                menu.updateQuery("NIX " + action)
                compare(menu.selectedIndex, 0)
                keyClick(Qt.Key_Return)
                compare(menu.category, 4)
                compare(menu.query, "")
                compare(menu.slots.length, 5)
                menu.activateSlot(index)
                compare(Quickshell.calls[index], ["foot", "--app-id=kh-packages", "-e", "kh-packages", action])
                if (index + 1 < actions.length) reopen()
            }
            compare(Quickshell.calls.length, actions.length)
            verify(!session.commandMenuOpen)
        }

        function test_update_requires_confirmation_and_does_not_launch_foot() {
            menu.updateQuery("nix upgrade")
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_4)
            compare(Quickshell.calls, [])
            verify(session.commandMenuOpen)
            keyClick(Qt.Key_Escape)
            compare(Quickshell.calls, [])
            verify(session.commandMenuOpen)
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_Up)
            keyClick(Qt.Key_Down)
            keyClick(Qt.Key_Return)
            compare(Quickshell.calls, [])
            keyClick(Qt.Key_Return)
            compare(Quickshell.calls, [["kh-packages", "update-widget"]])
            verify(!session.commandMenuOpen)
        }

        function test_pointer_update() {
            menu.select(4, 0)
            tryVerify(() => buttonPoint("4  入替") !== null)
            const point = buttonPoint("4  入替")
            mouseClick(menu, point.x, point.y)
            compare(Quickshell.calls, [])
            tryVerify(() => buttonPoint("4  入替を実行") !== null)
            mouseClick(menu, point.x, point.y)
            compare(Quickshell.calls, [["kh-packages", "update-widget"]])
            verify(!session.commandMenuOpen)
        }

        function test_restore_has_separate_confirmation() {
            menu.select(4, 3)
            keyClick(Qt.Key_Return)
            keyClick(Qt.Key_5)
            compare(Quickshell.calls, [])
            keyClick(Qt.Key_Return)
            compare(Quickshell.calls, [["kh-packages", "restore-widget"]])
        }
    }
}
