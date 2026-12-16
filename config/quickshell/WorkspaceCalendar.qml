import QtQuick

FocusScope {
    id: root
    required property var theme
    required property var soundCue
    required property date today
    required property var calendarLocale
    required property bool reducedMotion
    property var choice: null
    property int focusPart: 0
    readonly property double todayNoon: new Date(today.getFullYear(), today.getMonth(), today.getDate(), 12).getTime()
    readonly property date selected: choice?.date ?? new Date(todayNoon)
    readonly property int firstDay: calendarLocale.firstDayOfWeek % 7
    readonly property int year: selected.getFullYear()
    readonly property int month: selected.getMonth()
    readonly property int offset: (new Date(year, month, 1, 12).getDay() + 7 - firstDay) % 7
    signal dismissed()

    implicitHeight: Math.round(width * 0.94)
    focus: true
    Accessible.role: Accessible.Dialog
    Accessible.name: Lang.t("日付")

    Rectangle {
        anchors.fill: parent
        radius: width * 0.053
        border.width: Math.max(1, width * 0.003)
        border.color: root.theme.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: root.theme.workspaceRailTop }
            GradientStop { position: 0.5; color: root.theme.workspaceRailMiddle }
            GradientStop { position: 1; color: root.theme.workspaceRailBottom }
        }
    }

    Image {
        anchors.fill: parent
        anchors.margins: root.width * 0.021
        source: root.theme.workspaceGrain
        fillMode: Image.Tile
        opacity: 0.05
    }

    function dayAt(index) {
        return new Date(year, month, 1 + index - offset, 12)
    }

    function moveMonth(delta) {
        const last = new Date(year, month + delta + 1, 0, 12).getDate()
        const preferredDay = choice?.preferredDay ?? selected.getDate()
        choice = { date: new Date(year, month + delta, Math.min(last, preferredDay), 12), preferredDay }
    }

    function moveDay(delta) {
        choice = { date: new Date(year, month, selected.getDate() + delta, 12) }
    }

    Keys.onPressed: event => {
        switch (event.key) {
        case Qt.Key_Left: moveDay(-1); break
        case Qt.Key_Right: moveDay(1); break
        case Qt.Key_Up: moveDay(-7); break
        case Qt.Key_Down: moveDay(7); break
        case Qt.Key_PageUp: moveMonth(-1); break
        case Qt.Key_PageDown: moveMonth(1); break
        case Qt.Key_Home: {
            const noChange = focusPart === 0 && selected.getTime() === todayNoon
            choice = null
            event.accepted = true
            if (noChange) return
            break
        }
        case Qt.Key_Tab:
        case Qt.Key_Backtab: {
            const reverse = event.key === Qt.Key_Backtab || !!(event.modifiers & Qt.ShiftModifier)
            focusPart = (focusPart + (reverse ? 3 : 1)) % 4
            event.accepted = true
            soundCue.play("menu-move", !event.isAutoRepeat)
            return
        }
        case Qt.Key_Escape:
            event.accepted = true
            dismissed()
            return
        default: return
        }
        focusPart = 0
        event.accepted = true
        soundCue.play("menu-move", !event.isAutoRepeat)
    }

    WheelHandler {
        objectName: "monthWheel"
        acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
        property int remainder: 0
        property int pixelsPerMonth: 0
        onActiveChanged: if (!active) {
            pixelsPerMonth = 0
            remainder = 0
        }
        onWheel: event => scroll(event.pixelDelta.y, event.angleDelta.y)

        function scroll(pixels, angle) {
            if (pixels && !pixelsPerMonth) {
                pixelsPerMonth = Math.max(1, Math.round(root.width / 10))
                remainder = 0
            }
            const unit = pixelsPerMonth || 120
            remainder += pixelsPerMonth ? pixels : angle
            const steps = Math.trunc(remainder / unit)
            if (steps !== 0) {
                remainder %= unit
                root.focusPart = 0
                root.moveMonth(-steps)
                root.soundCue.play("menu-move")
            }
        }
    }

    component Label: Text {
        font.family: root.theme.fontData
        font.pixelSize: Math.round(root.width * 0.042)
        color: root.theme.textPrimary
        textFormat: Text.PlainText
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
    }

    component Cell: Rectangle {
        id: cell
        required property string label
        property string name: label
        property int part: 0
        property bool current: false
        property bool marked: false
        property bool dim: false
        signal invoked()

        function choose() {
            root.focusPart = part
            root.soundCue.play("button-pressed", true)
            invoked()
        }

        radius: height / 2
        focus: root.focusPart === part && (part !== 0 || current)
        color: tap.pressed ? root.theme.gaugeMpCobalt : current ? Qt.darker(root.theme.gaugeMpCobalt, 1.57)
            : hover.hovered ? Qt.alpha(root.theme.accentInfo, 0.23) : part ? root.theme.surface0 : "transparent"
        border.color: activeFocus ? root.theme.lightDescStrip : marked ? root.theme.accentGold
            : hover.hovered || part ? root.theme.accentInfo : "transparent"
        border.width: Math.max(1, root.width * 0.004)
        scale: tap.pressed && !root.reducedMotion ? 0.93 : 1
        Behavior on scale {
            enabled: !root.reducedMotion
            NumberAnimation { duration: 85; easing.type: Easing.OutCubic }
        }
        Accessible.role: Accessible.Button
        Accessible.name: name
        Accessible.focused: activeFocus
        Accessible.selected: current
        Keys.onSpacePressed: event => { if (!event.isAutoRepeat) choose() }
        Keys.onReturnPressed: event => { if (!event.isAutoRepeat) choose() }
        Keys.onEnterPressed: event => { if (!event.isAutoRepeat) choose() }
        Accessible.onPressAction: choose()
        HoverHandler {
            id: hover
            onHoveredChanged: if (hovered) root.soundCue.play("menu-move", true)
        }
        TapHandler { id: tap; onTapped: cell.choose() }
        Label {
            anchors.fill: parent
            text: cell.label
            color: cell.marked ? root.theme.accentGold : root.theme.textPrimary
            opacity: cell.dim && !hover.hovered ? 0.63 : 1
            font.bold: cell.current || cell.marked
        }
    }

    Column {
        id: body
        anchors.fill: parent
        anchors.margins: root.width * 0.04

        Row {
            width: body.width
            height: body.height * 0.14
            Cell {
                objectName: "previousMonth"
                part: 2
                width: body.width / 7
                height: parent.height * 0.8
                anchors.verticalCenter: parent.verticalCenter
                label: "<"
                name: Lang.t("前月")
                onInvoked: root.moveMonth(-1)
            }
            Label {
                width: body.width * 5 / 7
                height: parent.height
                text: root.selected.toLocaleDateString(root.calendarLocale, Lang.t("yyyy年 M月"))
                font.pixelSize: Math.round(root.width * 0.056)
                fontSizeMode: Text.HorizontalFit
                font.bold: true
                color: root.theme.accentGold
            }
            Cell {
                objectName: "nextMonth"
                part: 3
                width: body.width / 7
                height: parent.height * 0.8
                anchors.verticalCenter: parent.verticalCenter
                label: ">"
                name: Lang.t("次月")
                onInvoked: root.moveMonth(1)
            }
        }

        Row {
            height: body.height * 0.1
            Repeater {
                model: 7
                Label {
                    required property int index
                    width: body.width / 7
                    height: body.height * 0.1
                    color: root.theme.accentInfo
                    font.pixelSize: Math.round(root.width * 0.034)
                    text: root.calendarLocale.dayName((root.firstDay + index) % 7, Locale.ShortFormat)
                }
            }
        }

        Grid {
            columns: 7
            Repeater {
                model: 42
                Cell {
                    required property int index
                    readonly property date day: root.dayAt(index)
                    objectName: "day-" + index
                    width: body.width / 7
                    height: body.height * 0.1
                    dim: day.getMonth() !== root.month
                    marked: day.getTime() === root.todayNoon
                    current: day.getTime() === root.selected.getTime()
                    label: String(day.getDate())
                    name: day.toLocaleDateString(root.calendarLocale, Locale.LongFormat) + (marked ? " · " + Lang.t("本日") : "")
                    onInvoked: root.choice = marked ? null : { date: day }
                }
            }
        }

        Item {
            width: body.width
            height: body.height * 0.16
            Rectangle {
                width: parent.width
                height: Math.max(1, root.width * 0.002)
                color: root.theme.workspaceGlassBorder
            }
            Image {
                id: emblem
                anchors.verticalCenter: parent.verticalCenter
                width: status === Image.Ready ? parent.height * 0.44 : 0
                height: width
                source: root.theme.workspaceEmblem
                sourceSize.width: Math.ceil(parent.height * 0.44 * Screen.devicePixelRatio)
                fillMode: Image.PreserveAspectFit
            }
            Label {
                anchors.left: emblem.right
                anchors.leftMargin: emblem.status === Image.Ready ? root.width * 0.03 : 0
                anchors.right: home.left
                anchors.rightMargin: anchors.leftMargin
                horizontalAlignment: Text.AlignLeft
                height: parent.height
                fontSizeMode: Text.HorizontalFit
                text: root.selected.toLocaleDateString(root.calendarLocale, Lang.t("M月d日 (ddd)"))
            }
            Cell {
                id: home
                objectName: "today"
                part: 1
                anchors.right: parent.right
                anchors.verticalCenter: parent.verticalCenter
                width: parent.width * 0.24
                height: parent.height * 0.72
                label: Lang.t("本日")
                onInvoked: root.choice = null
            }
        }
    }
}
