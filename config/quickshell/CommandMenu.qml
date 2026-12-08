import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property var soundCue: null
    property bool reducedMotion: false
    property int selectedIndex: 0
    readonly property bool open: adapter ? adapter.commandMenuOpen : false
    readonly property int rowPitch: 38
    property real shown: 0
    signal hidden()
    readonly property var slots: [
        { label: "Attack", desc: "Open foot terminal", command: ["foot"] },
        { label: "Magic", desc: "Launch Yazi file manager", command: ["foot", "-e", "yazi"] },
        { label: "Items", desc: "Open LibreWolf", command: ["librewolf"] },
        { label: "Drive", desc: "Attach tmux engineering session", command: ["foot", "-e", "tmux"] }
    ]

    focus: true
    width: 268
    height: slots.length * 38 + 74
    color: palette.surface1
    border.color: palette.accentGold
    border.width: palette.borderWidth
    radius: palette.radius

    opacity: shown
    transform: Translate { x: root.reducedMotion ? 0 : (root.shown - 1) * 28 }

    Behavior on shown {
        NumberAnimation {
            duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.open ? Easing.OutExpo : Easing.InCubic
        }
    }

    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: if (open) forceActiveFocus()
    onSelectedIndexChanged: descSwap.restart()

    Component.onCompleted: {
        shown = Qt.binding(function() { return root.open ? 1 : 0 })
        if (!open) hidden()
        forceActiveFocus()
    }

    SequentialAnimation {
        id: descSwap
        NumberAnimation { target: descText; property: "opacity"; to: 0; duration: root.reducedMotion ? 0 : 70 }
        ScriptAction { script: descText.text = root.slots[root.selectedIndex].desc }
        NumberAnimation { target: descText; property: "opacity"; to: 1; duration: root.reducedMotion ? 0 : 90 }
    }

    SequentialAnimation {
        id: tap
        NumberAnimation { target: gloveCursor; property: "x"; to: 10; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.OutCubic }
        NumberAnimation { target: gloveCursor; property: "x"; to: 4; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.InCubic }
    }

    function activateSlot(idx) {
        if (adapter && idx >= 0 && idx < slots.length) {
            if (soundCue) {
                soundCue.play("button-pressed")
            }
            tap.restart()
            adapter.spawnCommand(slots[idx].command)
            adapter.toggleCommandMenu()
        }
    }

    Keys.onUpPressed: selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
    Keys.onDownPressed: selectedIndex = (selectedIndex + 1) % slots.length
    Keys.onReturnPressed: activateSlot(selectedIndex)
    Keys.onEscapePressed: dismiss()

    function dismiss() {
        if (adapter && adapter.commandMenuOpen) {
            adapter.toggleCommandMenu()
        }
    }
    Keys.onPressed: function(event) {
        if (event.key === Qt.Key_J) {
            selectedIndex = (selectedIndex + 1) % slots.length
            event.accepted = true
        } else if (event.key === Qt.Key_K) {
            selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
            event.accepted = true
        } else if (event.key === Qt.Key_L && event.modifiers === Qt.NoModifier) {
            activateSlot(selectedIndex)
            event.accepted = true
        } else if (event.key === Qt.Key_H && event.modifiers === Qt.NoModifier) {
            dismiss()
            event.accepted = true
        } else if (event.key >= Qt.Key_1 && event.key <= Qt.Key_4) {
            var idx = event.key - Qt.Key_1
            selectedIndex = idx
            activateSlot(idx)
            event.accepted = true
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 4

        Text {
            Layout.fillWidth: true
            text: "COMMAND"
            color: root.palette.accentGold
            font.family: root.palette.fontMenu || root.palette.fontUi
            font.pixelSize: 12
            font.bold: true
            font.letterSpacing: 2.0
        }

        Item {
            id: list
            Layout.fillWidth: true
            Layout.preferredHeight: root.slots.length * root.rowPitch - 4

            Rectangle {
                id: slab
                width: parent.width
                height: 34
                y: root.selectedIndex * root.rowPitch
                radius: root.palette.radius
                border.color: root.palette.lightCanvas
                border.width: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: root.palette.gaugeMpCobalt }
                    GradientStop { position: 0.55; color: root.palette.lightSelectBarStart }
                    GradientStop { position: 1.0; color: root.palette.gaugeMpCobalt }
                }
                Behavior on y {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 160; easing.type: Easing.OutExpo }
                }
            }

            Column {
                anchors.fill: parent
                spacing: root.rowPitch - 34

                Repeater {
                    model: root.slots
                    delegate: Rectangle {
                        required property var modelData
                        required property int index
                        readonly property bool isSelected: index === root.selectedIndex
                        width: list.width
                        height: 34
                        radius: root.palette.radius
                        color: isSelected ? "transparent" : root.palette.surface2
                        border.color: root.palette.border
                        border.width: isSelected ? 0 : 1
                        Behavior on color {
                            ColorAnimation { duration: root.reducedMotion ? 0 : 120 }
                        }

                        Text {
                            anchors.verticalCenter: parent.verticalCenter
                            anchors.left: parent.left
                            anchors.leftMargin: 32
                            text: (index + 1) + "  " + modelData.label.toUpperCase()
                            color: isSelected ? root.palette.textHighlight : root.palette.textPrimary
                            font.family: root.palette.fontMenu || root.palette.fontUi
                            font.pixelSize: 13
                            font.bold: isSelected
                            font.letterSpacing: 1.0
                        }
                    }
                }
            }

            Canvas {
                id: gloveCursor
                x: 4
                y: slab.y + 8
                width: 24
                height: 18
                Component.onCompleted: requestPaint()
                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    ctx.save()
                    ctx.scale(0.46, 0.46)
                    ctx.fillStyle = root.palette.lightCanvas
                    ctx.strokeStyle = root.palette.lightTextActive
                    ctx.lineWidth = 2.6
                    ctx.lineJoin = "round"
                    ctx.fillRect(1, 12, 8, 14)
                    ctx.strokeRect(1, 12, 8, 14)
                    ctx.beginPath()
                    ctx.moveTo(9, 12)
                    ctx.bezierCurveTo(12, 6, 18, 5, 22, 8)
                    ctx.lineTo(23, 3)
                    ctx.bezierCurveTo(25, 1, 29, 2, 28, 6)
                    ctx.lineTo(25, 12)
                    ctx.lineTo(43, 12)
                    ctx.bezierCurveTo(47, 12, 47, 17, 43, 17)
                    ctx.lineTo(28, 17)
                    ctx.bezierCurveTo(32, 17, 32, 22, 27, 22)
                    ctx.bezierCurveTo(31, 22, 30, 27, 25, 27)
                    ctx.bezierCurveTo(27, 28, 25, 31, 20, 30)
                    ctx.lineTo(9, 25)
                    ctx.closePath()
                    ctx.fill()
                    ctx.stroke()
                    ctx.strokeStyle = root.palette.lightTextActive
                    ctx.lineWidth = 1.8
                    ctx.beginPath()
                    ctx.moveTo(13, 14)
                    ctx.lineTo(18, 17)
                    ctx.moveTo(12, 18)
                    ctx.lineTo(17, 21)
                    ctx.stroke()
                    ctx.restore()
                }
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 26
            radius: 2
            color: root.palette.surface0
            border.color: root.palette.border
            border.width: 1

            Text {
                id: descText
                anchors.fill: parent
                anchors.leftMargin: 8
                anchors.rightMargin: 8
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                text: root.slots[0].desc
                color: root.palette.accentInfo
                font.family: root.palette.fontUi
                font.pixelSize: 11
            }
        }
    }
}
