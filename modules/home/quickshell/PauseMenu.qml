import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property var soundCue: null
    signal closeRequested()
    property int selectedIndex: 0
    property int pendingConfirmIndex: -1
    property bool keyMapOpen: false
    readonly property var slots: [
        { label: "Lock", desc: "Lock the session", confirm: false, command: ["systemctl", "--user", "start", "swaylock.service"] },
        { label: "Log Out", desc: "Exit Niri session and return to greeter", confirm: true, command: ["niri", "msg", "action", "quit", "--skip-confirmation"] },
        { label: "Suspend", desc: "Lock the session and suspend to RAM", confirm: false,
          command: ["sh", "-c", "systemctl --user start swaylock.service && systemctl suspend"] },
        { label: "Reboot", desc: "Restart system cleanly", confirm: true, command: ["systemctl", "reboot"] },
        { label: "Power Off", desc: "Shut down system cleanly", confirm: true, command: ["systemctl", "poweroff"] },
        { label: "Key Map", desc: "Show workstation keyboard shortcuts", confirm: false, action: "keymap", command: [] }
    ]

    focus: true
    width: 280
    height: keyMapOpen ? 268 : (slots.length * 36 + 76)
    color: palette.surface1
    border.color: palette.accentGold
    border.width: palette.borderWidth
    radius: palette.radius

    onVisibleChanged: {
        if (visible) {
            pendingConfirmIndex = -1
            forceActiveFocus()
        }
    }

    Component.onCompleted: {
        forceActiveFocus()
    }

    function triggerSlot(idx) {
        if (idx < 0 || idx >= slots.length) return
        var item = slots[idx]
        if (item.action === "keymap") {
            keyMapOpen = !keyMapOpen
            if (soundCue) soundCue.play("button-pressed")
            return
        }
        if (item.confirm && pendingConfirmIndex !== idx) {
            pendingConfirmIndex = idx
            return
        }
        if (soundCue) soundCue.play("button-pressed")
        if (adapter) {
            adapter.spawnCommand(item.command)
        }
        pendingConfirmIndex = -1
        closeRequested()
    }

    Keys.onUpPressed: {
        pendingConfirmIndex = -1
        selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
    }
    Keys.onDownPressed: {
        pendingConfirmIndex = -1
        selectedIndex = (selectedIndex + 1) % slots.length
    }
    Keys.onReturnPressed: triggerSlot(selectedIndex)
    Keys.onEscapePressed: {
        if (keyMapOpen) {
            keyMapOpen = false
        } else if (pendingConfirmIndex >= 0) {
            pendingConfirmIndex = -1
        } else {
            closeRequested()
        }
    }
    Keys.onPressed: function(event) {
        if (event.key === Qt.Key_J) {
            pendingConfirmIndex = -1
            selectedIndex = (selectedIndex + 1) % slots.length
            event.accepted = true
        } else if (event.key === Qt.Key_K) {
            pendingConfirmIndex = -1
            selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
            event.accepted = true
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 4

        Text {
            Layout.fillWidth: true
            text: root.keyMapOpen ? "KEY MAP (ESC BACK)" : "PAUSE"
            color: root.palette.accentGold
            font.family: root.palette.fontMenu || root.palette.fontUi
            font.pixelSize: 12
            font.bold: true
            font.letterSpacing: 2.0
        }

        Column {
            visible: root.keyMapOpen
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 4
            Repeater {
                model: [
                    "Mod+Space  Command Menu",
                    "Mod+Esc    Pause Menu",
                    "Mod+N      Notifications",
                    "Mod+R      Situation Run",
                    "Mod+Shift+R Situation Dismiss",
                    "Mod+T      Lock-On Cycle",
                    "Mod+W      Overview",
                    "Mod+Shift+N DND Audio Toggle",
                    "Mod+Shift+F Drive Form Cycle",
                    "Mod+1..9   Workspaces"
                ]
                delegate: Text {
                    required property string modelData
                    text: modelData
                    color: root.palette.textPrimary
                    font.family: root.palette.fontMono
                    font.pixelSize: 11
                }
            }
        }

        Repeater {
            model: root.keyMapOpen ? [] : root.slots
            delegate: Rectangle {
                required property var modelData
                required property int index
                readonly property bool isSelected: index === root.selectedIndex
                readonly property bool isConfirming: index === root.pendingConfirmIndex
                Layout.fillWidth: true
                Layout.preferredHeight: 32
                radius: root.palette.radius
                border.color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.lightCanvas : root.palette.border)
                border.width: isSelected ? 2 : 1
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.gaugeMpCobalt : root.palette.surface1) }
                    GradientStop { position: 0.55; color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.lightSelectBarStart : root.palette.surface2) }
                    GradientStop { position: 1.0; color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.gaugeMpCobalt : root.palette.surface1) }
                }

                Canvas {
                    id: pauseGloveCursor
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 4
                    width: 24
                    height: 18
                    visible: isSelected
                    onVisibleChanged: if (visible) requestPaint()

                    SequentialAnimation on anchors.leftMargin {
                        running: pauseGloveCursor.visible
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
                    text: isConfirming ? ("CONFIRM " + modelData.label.toUpperCase() + "?") : modelData.label.toUpperCase()
                    color: isSelected ? root.palette.textHighlight : root.palette.textPrimary
                    font.family: root.palette.fontMenu || root.palette.fontUi
                    font.pixelSize: 12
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
                text: root.pendingConfirmIndex >= 0 ? "Press Enter again to confirm or Esc to cancel" : root.slots[root.selectedIndex].desc
                color: root.pendingConfirmIndex >= 0 ? root.palette.stateDanger : root.palette.accentInfo
                font.family: root.palette.fontUi
                font.pixelSize: 11
            }
        }
    }
}
