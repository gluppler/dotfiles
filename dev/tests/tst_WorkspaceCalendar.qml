import QtQuick
import QtTest

Item {
    width: 640
    height: 640

    WorkspaceCalendar {
        id: calendar
        width: 540
        theme: ({
            fontData: "Sans", textPrimary: "white", accentGold: "#ffd862",
            workspaceRailTop: "#172743", workspaceRailMiddle: "#122031",
            workspaceRailBottom: "#081236", workspaceGrain: "",
            workspaceEmblem: "", workspaceGlassBorder: "#5382b6",
            gaugeMpCobalt: "#173c82", accentInfo: "#78c0fe",
            lightDescStrip: "#f0f5ff", surface0: "#0d1223"
        })
        soundCue: tests
        calendarLocale: Qt.locale(Lang.code === "ja" ? "ja_JP" : "en_GB")
        reducedMotion: true
        today: new Date(2024, 0, 31, 23, 59)
    }

    SignalSpy { id: dismiss; target: calendar; signalName: "dismissed" }

    TestCase {
        id: tests
        name: "WorkspaceCalendar"
        when: windowShown
        property var cues: []
        function play(event) { cues.push(event) }

        function init() {
            Lang.code = "en"
            calendar.today = new Date(2024, 0, 31, 23, 59)
            calendar.forceActiveFocus()
            keyClick(Qt.Key_Home)
            mouseMove(calendar, -5, -5)
            cues = []
            dismiss.clear()
        }

        function expectDate(year, month, day) {
            compare(calendar.selected.getFullYear(), year)
            compare(calendar.selected.getMonth() + 1, month)
            compare(calendar.selected.getDate(), day)
        }

        function test_month_end_and_new_year() {
            keyClick(Qt.Key_PageDown)
            expectDate(2024, 2, 29)
            keyClick(Qt.Key_Right)
            expectDate(2024, 3, 1)
            keyClick(Qt.Key_Up)
            expectDate(2024, 2, 23)
            keyClick(Qt.Key_Left)
            expectDate(2024, 2, 22)
            keyClick(Qt.Key_Down)
            expectDate(2024, 2, 29)
            keyClick(Qt.Key_Home)
            keyClick(Qt.Key_PageUp)
            expectDate(2023, 12, 31)
            keyClick(Qt.Key_Right)
            expectDate(2024, 1, 1)
            verify(cues.every(cue => cue === "menu-move"))
            verify(cues.length >= 7)
        }

        function test_century_and_midnight() {
            calendar.today = new Date(2100, 0, 31, 23, 59)
            keyClick(Qt.Key_PageDown)
            expectDate(2100, 2, 28)
            calendar.today = new Date(2100, 1, 1, 0, 1)
            expectDate(2100, 2, 28)
            keyClick(Qt.Key_Home)
            expectDate(2100, 2, 1)
            calendar.today = new Date(2100, 1, 2, 0, 1)
            expectDate(2100, 2, 2)
        }

        function test_confirm_today_at_midnight() {
            keyClick(Qt.Key_Return)
            compare(cues, ["button-pressed"])
            calendar.today = new Date(2024, 1, 1, 0, 1)
            expectDate(2024, 2, 1)
        }

        function test_click_today_at_midnight() {
            mouseClick(findChild(calendar, "day-30"))
            compare(cues[cues.length - 1], "button-pressed")
            calendar.today = new Date(2024, 1, 1, 0, 1)
            expectDate(2024, 2, 1)
        }

        function test_week_start_and_adjacent_dates() {
            calendar.today = new Date(2024, 8, 1)
            compare(calendar.dayAt(0).getDate(), 26)
            compare(calendar.dayAt(0).getDay(), 1)
            compare(calendar.dayAt(41).getMonth(), 9)
            Lang.code = "ja"
            compare(calendar.dayAt(0).getDate(), 1)
            compare(calendar.dayAt(0).getDay(), 0)
            compare(calendar.dayAt(41).getDate(), 12)
        }

        function test_pointer_and_sound() {
            const next = findChild(calendar, "nextMonth")
            verify(next)
            mouseMove(next)
            tryVerify(() => cues[cues.length - 1] === "menu-move")
            const count = cues.length
            mouseMove(next, 5, 5)
            compare(cues.length, count)
            mouseClick(next)
            expectDate(2024, 2, 29)
            compare(cues[count], "button-pressed")
            mouseClick(findChild(calendar, "day-0"))
            expectDate(2024, 1, 29)
            mouseClick(findChild(calendar, "today"))
            expectDate(2024, 1, 31)
            mouseClick(findChild(calendar, "previousMonth"))
            expectDate(2023, 12, 31)
        }

        function test_precise_scroll() {
            mouseWheel(calendar, 240, 210, 0, -60)
            expectDate(2024, 1, 31)
            mouseWheel(calendar, 240, 210, 0, -60)
            expectDate(2024, 2, 29)
            mouseWheel(calendar, 240, 210, 0, 240)
            expectDate(2023, 12, 31)
        }

        function test_precision_touchpad() {
            const wheel = findChild(calendar, "monthWheel")
            tryVerify(() => !wheel.active)
            for (let pixel = 0; pixel < 108; ++pixel) {
                wheel.scroll(0, -5)
                wheel.scroll(-1, -5)
            }
            expectDate(2024, 3, 31)
        }

        function test_months_agree_across_event_batches() {
            mouseWheel(calendar, 240, 210, 0, -240)
            expectDate(2024, 3, 31)
            keyClick(Qt.Key_Home)
            for (let tick = 0; tick < 20; ++tick)
                mouseWheel(calendar, 240, 210, 0, -12)
            expectDate(2024, 3, 31)
            keyClick(Qt.Key_Home)
            mouseWheel(calendar, 240, 210, 0, -120)
            expectDate(2024, 2, 29)
            mouseWheel(calendar, 240, 210, 0, -120)
            expectDate(2024, 3, 31)
            keyClick(Qt.Key_PageUp)
            expectDate(2024, 2, 29)
            keyClick(Qt.Key_Left)
            keyClick(Qt.Key_PageUp)
            expectDate(2024, 1, 28)
        }

        function test_tab_navigation_and_activation() {
            const current = findChild(calendar, "day-30")
            verify(current.activeFocus)
            keyClick(Qt.Key_PageDown)
            expectDate(2024, 2, 29)
            keyClick(Qt.Key_Tab)
            verify(findChild(calendar, "today").activeFocus)
            keyClick(Qt.Key_Space)
            expectDate(2024, 1, 31)
            keyClick(Qt.Key_Tab)
            verify(findChild(calendar, "previousMonth").activeFocus)
            keyClick(Qt.Key_Return)
            expectDate(2023, 12, 31)
            keyClick(Qt.Key_Tab)
            verify(findChild(calendar, "nextMonth").activeFocus)
            keyClick(Qt.Key_Return)
            expectDate(2024, 1, 31)
            keyClick(Qt.Key_Tab)
            verify(current.activeFocus)
            keyClick(Qt.Key_Return)
            compare(dismiss.count, 0)
            compare(cues[cues.length - 1], "button-pressed")
            keyClick(Qt.Key_Backtab, Qt.ShiftModifier)
            verify(findChild(calendar, "nextMonth").activeFocus)
            keyClick(Qt.Key_Left)
            expectDate(2024, 1, 30)
            verify(findChild(calendar, "day-29").activeFocus)
        }

        function test_home_and_static_press() {
            keyClick(Qt.Key_Home)
            compare(cues.length, 0)
            const prev = findChild(calendar, "previousMonth")
            mousePress(prev)
            compare(prev.scale, 1)
            mouseRelease(prev)
            expectDate(2023, 12, 31)
            mouseClick(findChild(calendar, "today"))
            expectDate(2024, 1, 31)
        }

        function test_dismiss() {
            keyClick(Qt.Key_Escape)
            compare(dismiss.count, 1)
            compare(cues.length, 0)
        }
    }
}
