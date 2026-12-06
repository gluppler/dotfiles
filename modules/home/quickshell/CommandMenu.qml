import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property var soundCue: null
    property int selectedIndex: 0
    readonly property var slots: [
        { label: "Attack", desc: "Open foot terminal (OpenMono Nerd Font)", command: ["foot"] },
        { label: "Magic", desc: "Launch Yazi file manager", command: ["foot", "-e", "yazi"] },
        { label: "Items", desc: "Open LibreWolf & offline library", command: ["librewolf"] },
        { label: "Drive", desc: "Attach tmux engineering session", command: ["foot", "-e", "tmux"] }
    ]

    focus: true
    visible: adapter ? adapter.commandMenuOpen : false
    width: 268
    height: slots.length * 38 + 74
    color: palette.surface1
    border.color: palette.accentGold
    border.width: palette.borderWidth
    radius: palette.radius

    onVisibleChanged: {
        if (visible) {
            forceActiveFocus()
        }
    }

    Component.onCompleted: {
        if (visible) {
            forceActiveFocus()
        }
    }

    function activateSlot(idx) {
        if (adapter && idx >= 0 && idx < slots.length) {
            if (soundCue) {
                soundCue.play("button-pressed")
            }
            adapter.spawnCommand(slots[idx].command)
            adapter.toggleCommandMenu()
        }
    }

    Keys.onUpPressed: selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
    Keys.onDownPressed: selectedIndex = (selectedIndex + 1) % slots.length
    Keys.onReturnPressed: activateSlot(selectedIndex)
    Keys.onEscapePressed: {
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

        Repeater {
            model: root.slots
            delegate: Rectangle {
                required property var modelData
                required property int index
                readonly property bool isSelected: index === root.selectedIndex
                Layout.fillWidth: true
                Layout.preferredHeight: 34
                radius: root.palette.radius
                border.color: isSelected ? root.palette.lightCanvas : root.palette.border
                border.width: isSelected ? 2 : 1
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: isSelected ? root.palette.gaugeMpCobalt : root.palette.surface1 }
                    GradientStop { position: 0.55; color: isSelected ? root.palette.lightSelectBarStart : root.palette.surface2 }
                    GradientStop { position: 1.0; color: isSelected ? root.palette.gaugeMpCobalt : root.palette.surface1 }
                }

                Canvas {
                    id: gloveCursor
                    width: 24
                    height: 18
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 4
                    visible: isSelected
                    onVisibleChanged: if (visible) requestPaint()

                    SequentialAnimation on anchors.leftMargin {
                        running: gloveCursor.visible
                        loops: Animation.Infinite
                        NumberAnimation { from: 4; to: 8; duration: 420; easing.type: Easing.InOutSine }
                        NumberAnimation { from: 8; to: 4; duration: 420; easing.type: Easing.InOutSine }
                    }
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

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 26
            radius: 2
            color: root.palette.surface0
            border.color: root.palette.border
            border.width: 1

            Text {
                anchors.fill: parent
                anchors.leftMargin: 8
                anchors.rightMargin: 8
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                text: root.slots[root.selectedIndex].desc
                color: root.palette.accentInfo
                font.family: root.palette.fontUi
                font.pixelSize: 11
            }
        }
    }
}
