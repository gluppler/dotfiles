import QtQuick
import QtTest

Item {
    width: 2044
    height: 130

    QtObject {
        id: speakers
        property real volume: 0.5
        property bool muted: false
    }
    QtObject {
        id: headset
        property real volume: 0.8
        property bool muted: false
    }
    QtObject {
        id: readings
        property var audio: speakers
        property int sections: DashboardState.All
        property bool unlocked: true
        property string interfaceName: "wlp0s20f3"
        property string networkLabel: "無線"
        property bool bluetoothChanging: false
        property bool usingBattery: true
        property string powerSource: usingBattery ? "Battery" : "AC"
        property string bluetoothStatus: "On"
        property real battery: 0.84
    }
    QtObject {
        id: wm
        property int current: 2
        function activeWorkspaceOn(output) { return current }
        function workspaceOn(output, number) { return number <= 9 ? { id: String(number) } : null }
        function focusWorkspaceOn(output, number) { tests.invoked.push([output, number]) }
    }

    WorkspaceBar {
        id: bar
        width: parent.width
        height: Math.round(width * 0.0236 / 0.7985)
        reducedMotion: true
        outputName: "DP-1"
        now: new Date(2026, 11, 16, 14, 42)
        driveForm: "Base"
        metrics: readings
        adapter: wm
        soundCue: tests
        theme: ({
            fontData: "Sans", textPrimary: "white", workspaceGlassTop: "#263f64",
            workspaceGlassMiddle: "#152e50", workspaceGlassBottom: "#122239",
            workspaceGlassBorder: "#5382b6", accentMutedGold: "#c5a659",
            accentGold: "#ffd862", accentInfo: "#76b5ed", lightCanvas: "white",
            lightDescStrip: "#f0f5ff", surface1: "#18233c", gaugeMpCobalt: "#3b82f6",
            lightSelectBarMid: "#478aec", workspaceEmblem: "",
            workspaceOverviewIcon: "", workspaceCommandIcon: ""
        })
        onCalendarRequested: tests.invoked.push("calendar")
        onDismissed: navigating = false
        onSectionRequested: section => tests.invoked.push(section)
        onWorldTravelRequested: tests.invoked.push("worlds")
        onCommandRequested: tests.invoked.push("command")
        onOverviewRequested: tests.invoked.push("overview")
        onPauseRequested: tests.invoked.push("pause")
    }

    Component {
        id: clockLayout

        WorkspaceBar {
            required property int outputWidth
            property int sections: DashboardState.All
            readonly property int leftInset: Math.round(outputWidth * 0.009)

            width: outputWidth - leftInset - (sections ? Math.round(outputWidth * 0.1925) : leftInset)
            height: Math.round(outputWidth * 0.0236)
            visible: false
            reducedMotion: true
            outputName: bar.outputName
            now: bar.now
            driveForm: bar.driveForm
            metrics: ({ sections, unlocked: true, battery: -1 })
            adapter: wm
            soundCue: tests
            theme: bar.theme
        }
    }

    TestCase {
        id: tests
        name: "WorkspacePills"
        when: windowShown
        property var cues: []
        property var invoked: []
        function play(cue) { cues.push(cue) }
        function hover() { play("menu-move") }
        function control(name) {
            const item = findChild(bar, name)
            verify(!!item, "Missing control " + name)
            return item
        }

        function init() {
            bar.navigating = false
            Lang.code = "ja"
            readings.unlocked = true
            readings.audio = speakers
            speakers.volume = 0.5
            speakers.muted = false
            readings.interfaceName = "wlp0s20f3"
            readings.networkLabel = "無線"
            readings.bluetoothStatus = "On"
            readings.battery = 0.84
            readings.usingBattery = true
            bar.driveForm = "Base"
            wm.current = 2
            mouseMove(bar, 2, bar.height + 5)
            tryVerify(() => control("Network").mapToItem(bar, 0, 0).x > 0)
            invoked = []
            cues = []
        }

        function test_clock_centers_when_dashboard_is_hidden_data() {
            const cases = []
            for (const width of [2560, 2048, 1707, 1920, 1536, 1280])
                for (const language of ["ja", "en"])
                    cases.push({ tag: width + "-" + language, width, language })
            return cases
        }

        function test_clock_centers_when_dashboard_is_hidden(data) {
            const layout = createTemporaryObject(clockLayout, bar.parent, { outputWidth: data.width })
            verify(!!layout)
            Lang.code = data.language
            const clock = findChild(layout, "calendar")
            const worldPlate = findChild(layout, "worlds").parent
            const statusPlate = findChild(layout, "Network").parent.parent.parent
            const visibleCenter = layout.width * 0.394

            for (const sections of [DashboardState.All, 0, DashboardState.Media, 0, DashboardState.All]) {
                layout.sections = sections
                const clockX = clock.mapToItem(layout, 0, 0).x
                const clockCenter = clockX + clock.width / 2
                fuzzyCompare(layout.clockCenter, clockCenter, 0.01)
                if (sections)
                    fuzzyCompare(clockCenter, visibleCenter, 0.01)
                else
                    fuzzyCompare(layout.leftInset + clockCenter, data.width / 2, 0.01)
                verify(clockX > worldPlate.x + worldPlate.width, "Clock overlaps the World plate")
                tryVerify(() => clockX + clock.width < statusPlate.x, 200, "Clock overlaps the status plate")
            }
        }

        function test_blocked_popups_are_quiet_on_other_outputs() {
            bar.calendarBlocked = true
            bar.worldBlocked = true
            for (const name of ["worlds", "calendar"]) {
                const item = control(name)
                mouseMove(item)
                mouseClick(item)
                verify(!item.enabled)
            }
            compare(invoked, [])
            compare(cues, [])
            bar.calendarBlocked = false
            bar.worldBlocked = false
        }

        function test_sink_change_during_scrolling() {
            const volume = control("Volume")
            headset.volume = 0.8
            mouseWheel(volume, 10, 10, 0, 30)
            fuzzyCompare(speakers.volume, 0.5125, 0.0001)
            readings.audio = headset
            mouseWheel(volume, 10, 10, 0, 30)
            fuzzyCompare(headset.volume, 0.8, 0.0001)
            fuzzyCompare(speakers.volume, 0.5125, 0.0001)
            wait(220)
            mouseWheel(volume, 10, 10, 0, 120)
            fuzzyCompare(headset.volume, 0.85, 0.0001)
            wait(220)
        }

        function test_pointer_entry_and_confirm() {
            for (const [id, target] of [
                ["worlds", "worlds"], ["workspace-2", ["DP-1", 3]], ["calendar", "calendar"],
                ["Network", "Network"], ["Bluetooth", "Bluetooth"], ["Power", "Power"],
                ["Drive Forms", "Drive Forms"], ["窓を表示", "overview"], ["指令", "command"],
                ["一時停止", "pause"]
            ]) {
                const item = control(id)
                cues = []
                invoked = []
                mouseMove(item)
                tryVerify(() => cues.length > 0)
                mouseMove(item, item.width / 2, item.height / 3)
                mouseClick(item)
                compare(cues, ["menu-move", "button-pressed"], id)
                compare(invoked, [target], id)
            }
        }

        function test_keyboard_traversal_and_restore() {
            readings.audio = null
            bar.navigating = true
            tryVerify(() => control("worlds").activeFocus)
            compare(cues, ["menu-move"])
            keyClick(Qt.Key_Right)
            verify(control("workspace-0").activeFocus)
            keyClick(Qt.Key_Left)
            verify(control("worlds").activeFocus)
            for (let i = 0; i < 8; ++i) keyClick(Qt.Key_Tab)
            verify(control("Bluetooth").activeFocus)
            keyClick(Qt.Key_Tab)
            verify(control("Power").activeFocus)
            keyClick(Qt.Key_Backtab)
            verify(control("Bluetooth").activeFocus)
            keyClick(Qt.Key_Return)
            compare(invoked, ["Bluetooth"])
            compare(cues[cues.length - 1], "button-pressed")
            verify(!bar.navigating)
            bar.navigating = true
            tryVerify(() => control("worlds").activeFocus)
            keyClick(Qt.Key_Escape)
            verify(!bar.navigating)
            compare(invoked, ["Bluetooth"])
        }

        function test_mouse_with_pixel_and_angle_deltas() {
            bar.scrollVolume(120, 15)
            fuzzyCompare(speakers.volume, 0.55, 0.0001)
            bar.scrollVolume(-120, -15)
            fuzzyCompare(speakers.volume, 0.5, 0.0001)
            bar.scrollVolume(0, bar.unit / 2)
            fuzzyCompare(speakers.volume, 0.525, 0.0001)
        }

        function test_sink_lost_while_navigating() {
            bar.navigating = true
            control("Volume").forceActiveFocus()
            readings.audio = null
            keyClick(Qt.Key_Tab)
            verify(!control("Volume").activeFocus)
            keyClick(Qt.Key_Escape)
            verify(!bar.navigating)
        }

        function test_volume_keys() {
            bar.navigating = true
            tryVerify(() => control("worlds").activeFocus)
            control("Volume").forceActiveFocus()
            keyClick(Qt.Key_Up)
            fuzzyCompare(speakers.volume, 0.55, 0.0001)
            keyClick(Qt.Key_Down)
            fuzzyCompare(speakers.volume, 0.5, 0.0001)
            keyClick(Qt.Key_Space)
            verify(speakers.muted)
            verify(!bar.navigating)
        }

        function test_volume_and_external_mute() {
            const volume = control("Volume")
            mouseMove(volume)
            mouseClick(volume)
            compare(cues, ["menu-move", "button-pressed"])
            compare(speakers.muted, true)
            compare(speakers.volume, 0.5)
            compare(volume.parent.text, "50%")
            compare(volume.name, "音量 消音中 50%")
            cues = []
            mouseWheel(volume, 9, 9, 0, 120)
            fuzzyCompare(speakers.volume, 0.55, 0.0001)
            compare(volume.parent.text, "55%")
            verify(speakers.muted)
            for (let i = 0; i < 8; ++i) mouseWheel(volume, 9, 9, 0, -15)
            fuzzyCompare(speakers.volume, 0.5, 0.0001)
            mouseWheel(volume, 9, 9, 0, 4800)
            compare(speakers.volume, 1)
            mouseWheel(volume, 9, 9, 0, -4800)
            compare(speakers.volume, 0)
            speakers.volume = 0.25
            speakers.muted = false
            compare(volume.parent.text, "25%")
            compare(cues, [])
        }

        function test_held_button_invokes_once_on_release() {
            const volume = control("Volume")
            mousePress(volume)
            wait(Qt.styleHints.mousePressAndHoldInterval + 150)
            verify(!speakers.muted)
            mouseRelease(volume)
            verify(speakers.muted)
            compare(cues.filter(cue => cue === "button-pressed").length, 1)
        }

        function test_missing_device_and_switch_during_click() {
            const volume = control("Volume")
            mousePress(volume)
            readings.audio = headset
            mouseRelease(volume)
            verify(!speakers.muted && !headset.muted)
            compare(volume.parent.text, "80%")
            readings.audio = null
            verify(!volume.enabled)
            verify(volume.parent.enabled)
            cues = []
            mouseClick(volume)
            mouseWheel(volume, 12, 12, 0, 120)
            compare(volume.parent.text, "—")
            compare(cues, [])
            readings.audio = speakers
            mouseWheel(volume, 12, 12, 0, 30)
            compare(speakers.volume, 0.5)
            wait(220)
            mouseWheel(volume, 12, 12, 0, 120)
            fuzzyCompare(speakers.volume, 0.55, 0.0001)
            wait(220)
        }

        function test_workspace_moved_and_locked() {
            const key = control("workspace-2")
            mousePress(key)
            wm.current = 7
            mouseRelease(key)
            compare(invoked, [])
            readings.unlocked = false
            cues = []
            mouseClick(control("Network"))
            mouseWheel(control("Volume"), 11, 11, 0, 120)
            compare(speakers.volume, 0.5)
            compare(invoked, [])
            compare(cues, [])
        }

        function test_device_arrival_under_stationary_pointer() {
            readings.audio = null
            const volume = control("Volume")
            mouseMove(volume)
            verify(waitForRendering(bar))
            compare(cues, [])
            readings.audio = speakers
            tryVerify(() => volume.hovered)
            compare(cues, [])
            mouseMove(bar, 5, bar.height + 5)
            mouseMove(volume)
            compare(cues, ["menu-move"])
        }

        function test_icons_follow_their_labels_without_shrinking_controls() {
            for (const name of ["Network", "Bluetooth", "Volume", "Power", "Drive Forms"]) {
                const button = control(name)
                const label = button.parent
                const icon = Array.from(label.children).find(item => item.sourceSize !== undefined)
                verify(!!icon, name)
                compare(button.width, label.width)
                compare(button.height, label.height)
                const start = (label.width - label.contentWidth + label.leftPadding - label.rightPadding) / 2
                const gap = start - icon.x - icon.width
                verify(gap > 0 && gap <= bar.height * 0.11, name + " gap " + gap)
                fuzzyCompare(icon.x, label.width - start - label.contentWidth, 0.01)
            }
        }

        function test_fixed_hit_areas_and_live_readings() {
            const power = control("Power")
            const network = control("Network")
            const start = network.mapToItem(bar, 0, 0).x
            const clock = control("calendar")
            verify(clock.mapToItem(bar, clock.width, 0).x < start)
            readings.battery = -1
            compare(power.parent.text, "—")
            readings.battery = 1
            compare(power.parent.text, "100%")
            compare(power.name, "Battery 100%")
            readings.usingBattery = false
            compare(power.name, "AC 100%")
            readings.interfaceName = "enp0s31f6"
            verify(waitForRendering(bar))
            verify(!network.parent.truncated, network.parent.text)
            readings.bluetoothStatus = "Switching"
            readings.interfaceName = "enp0s29f7u3c2"
            bar.driveForm = "Presentation"
            speakers.volume = 1
            speakers.muted = true
            verify(waitForRendering(bar))
            compare(network.mapToItem(bar, 0, 0).x, start)
            compare(network.parent.text, readings.interfaceName)
            verify(network.name.includes("無線"))
            verify(network.name.includes(readings.interfaceName))
            readings.interfaceName = "enp0s25"
            verify(network.name.includes("enp0s25"))
            readings.interfaceName = ""
            readings.networkLabel = "切断"
            compare(network.parent.text, "切断")
            compare(control("Bluetooth").parent.text, "Switching")
            compare(cues, [])
        }
    }
}
