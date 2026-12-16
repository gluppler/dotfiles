import QtQuick
import QtCore
import QtTest

TestCase {
    id: test
    name: "Dashboard"
    when: windowShown
    readonly property string directory: decodeURIComponent(String(Qt.resolvedUrl(".")).slice("file://".length))

    Component {
        id: layout
        DashboardState {}
    }

    Component {
        id: settings
        Settings {}
    }

    function restore(path = directory + "settings-Dashboard.ini") {
        const value = createTemporaryObject(layout, test, { path })
        verify(!!value)
        return value
    }

    function init() {
        const instance = restore()
        instance.show(DashboardState.All)
        instance.destroy()
    }

    function test_hide_and_restore() {
        const state = restore()
        compare(state.active, DashboardState.All)
        state.change(DashboardState.Cpu)
        state.change(DashboardState.Network)
        const selected = DashboardState.All ^ DashboardState.Cpu ^ DashboardState.Network
        compare(state.active, selected)
        state.toggle()
        compare(state.active, 0)
        const next = restore()
        compare(next.active, 0)
        next.toggle()
        compare(next.active, selected)
    }

    function test_reserved_characters_in_state_path() {
        const path = directory + "state #?%2F 日本語/workstation/dashboard.ini"
        const expected = createTemporaryObject(settings, test, {
            location: Qt.resolvedUrl("state%20%23%3F%252F%20日本語/workstation/dashboard.ini")
        })
        expected.setValue("sections", DashboardState.All)
        expected.setValue("visible", true)
        expected.sync()

        const state = restore(path)
        state.show(DashboardState.Media)
        state.toggle()
        expected.sync()
        compare(Number(expected.value("sections")), DashboardState.Media)
        const restarted = restore(path)
        compare(restarted.active, 0)
        restarted.toggle()
        compare(restarted.active, DashboardState.Media)
    }

    function test_media_only_and_last_card() {
        const state = restore()
        state.show(DashboardState.Media)
        compare(state.active, DashboardState.Media)
        state.change(DashboardState.Media)
        compare(state.active, 0)
        state.toggle()
        compare(state.active, DashboardState.Media)
        state.change(DashboardState.Gauges)
        compare(state.active, DashboardState.Gauges | DashboardState.Media)
        state.show(DashboardState.All)
        compare(state.active, DashboardState.All)
    }

    function test_change_while_hidden() {
        const state = restore()
        state.toggle()
        state.change(DashboardState.Cpu)
        compare(state.active, DashboardState.Cpu)
        compare(restore().active, DashboardState.Cpu)
        state.show(DashboardState.All)
        compare(restore().active, DashboardState.All)
    }

    function test_invalid_saved_choice() {
        const state = restore()
        state.mask = 4096
        compare(state.active, DashboardState.All)
        state.mask = -1
        compare(state.active, DashboardState.All)
        state.mask = 0
        compare(state.active, DashboardState.All)
        state.toggle()
        state.toggle()
        compare(state.active, DashboardState.All)
    }
}
