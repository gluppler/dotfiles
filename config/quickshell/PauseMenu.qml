import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property var soundCue: null
    property bool open: true
    property bool reducedMotion: false
    property real shown: 0
    property real confirmLeft: 0
    readonly property int rowPitch: 36
    signal closeRequested()
    signal motionToggled()
    signal hidden()
    property int selectedIndex: 0
    property int pendingConfirmIndex: -1
    property string shownDesc: slots[0].desc
    property bool keyMapOpen: false
    readonly property var slots: [
        { label: "Lock", desc: "Lock the session", confirm: false, command: ["systemctl", "--user", "start", "swaylock.service"] },
        { label: "Log Out", desc: "Exit Niri session and return to greeter", confirm: true, command: ["niri", "msg", "action", "quit", "--skip-confirmation"] },
        { label: "Suspend", desc: "Lock the session and suspend to RAM", confirm: false,
          command: ["sh", "-c", "systemctl --user start swaylock.service && systemctl suspend"] },
        { label: "Reboot", desc: "Restart system cleanly", confirm: true, command: ["systemctl", "reboot"] },
        { label: "Power Off", desc: "Shut down system cleanly", confirm: true, command: ["systemctl", "poweroff"] },
        { label: "Reduced Motion", desc: "Stop travel and keep colour and state changes", confirm: false, action: "motion", command: [] },
        { label: "Key Map", desc: "Show workstation keyboard shortcuts", confirm: false, action: "keymap", command: [] }
    ]

    focus: true
    width: 280
    height: (keyMapOpen ? keyMap.implicitHeight : slots.length * rowPitch) + 76
    color: palette.surface1
    border.color: palette.accentGold
    border.width: palette.borderWidth
    radius: palette.radius
    opacity: shown
    scale: reducedMotion ? 1 : 0.97 + 0.03 * shown
    transform: Translate { y: root.reducedMotion ? 0 : (1 - root.shown) * 12 }

    Behavior on shown {
        NumberAnimation {
            duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.open ? Easing.OutExpo : Easing.InCubic
        }
    }

    Behavior on height {
        NumberAnimation { duration: root.reducedMotion ? 0 : 220; easing.type: Easing.OutExpo }
    }

    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: {
        if (open) {
            pendingConfirmIndex = -1
            forceActiveFocus()
        }
    }
    onPendingConfirmIndexChanged: {
        if (pendingConfirmIndex >= 0) {
            confirmCountdown.restart()
        } else {
            confirmCountdown.stop()
            confirmLeft = 0
        }
    }

    Component.onCompleted: {
        shown = Qt.binding(function() { return root.open ? 1 : 0 })
        if (!open) hidden()
        forceActiveFocus()
    }

    onSelectedIndexChanged: descSwap.restart()

    SequentialAnimation {
        id: descSwap
        NumberAnimation { target: descText; property: "opacity"; to: 0; duration: root.reducedMotion ? 0 : 70 }
        ScriptAction { script: root.shownDesc = root.slots[root.selectedIndex].desc }
        NumberAnimation { target: descText; property: "opacity"; to: 1; duration: root.reducedMotion ? 0 : 90 }
    }

    NumberAnimation {
        id: confirmCountdown
        target: root
        property: "confirmLeft"
        from: 1
        to: 0
        duration: 3000
        onFinished: root.pendingConfirmIndex = -1
    }

    function triggerSlot(idx) {
        if (keyMapOpen || idx < 0 || idx >= slots.length) return
        var item = slots[idx]
        if (item.action === "keymap") {
            keyMapOpen = !keyMapOpen
            if (soundCue) soundCue.play("button-pressed")
            return
        }
        if (item.action === "motion") {
            motionToggled()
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

    function confirmSelection(event) {
        if (!event.isAutoRepeat) triggerSlot(selectedIndex)
    }

    function moveSelection(step) {
        if (keyMapOpen) return
        pendingConfirmIndex = -1
        selectedIndex = (selectedIndex + step + slots.length) % slots.length
    }

    function dismiss() {
        if (keyMapOpen) {
            keyMapOpen = false
        } else if (pendingConfirmIndex >= 0) {
            pendingConfirmIndex = -1
        } else {
            closeRequested()
        }
    }

    Keys.onUpPressed: moveSelection(-1)
    Keys.onDownPressed: moveSelection(1)
    Keys.onReturnPressed: function(event) { confirmSelection(event) }
    Keys.onEnterPressed: function(event) { confirmSelection(event) }
    Keys.onEscapePressed: dismiss()
    Keys.onPressed: function(event) {
        if (event.modifiers !== Qt.NoModifier) return
        if (event.key === Qt.Key_J) {
            moveSelection(1)
        } else if (event.key === Qt.Key_K) {
            moveSelection(-1)
        } else if (event.key === Qt.Key_L) {
            confirmSelection(event)
        } else if (event.key === Qt.Key_H) {
            dismiss()
        } else {
            return
        }
        event.accepted = true
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 4

        Text {
            Layout.fillWidth: true
            text: root.keyMapOpen ? "KEY MAP (ESC / H BACK)" : "PAUSE"
            color: root.palette.accentGold
            font.family: root.palette.fontMenu || root.palette.fontUi
            font.pixelSize: 12
            font.bold: true
            font.letterSpacing: 2.0
        }

        Column {
            id: keyMap
            visible: root.keyMapOpen
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 4
            Repeater {
                model: [
                    "Mod+Space  Command Menu",
                    "Mod+Enter  Terminal",
                    "Mod+Alt+1..3 Terminal / Files / Web",
                    "Mod+Alt+4   Toggle Audio Mute",
                    "Mod+Alt+E   Neovim",
                    "Mod+Alt+L   Lock Screen",
                    "Mod+Esc    Pause Menu",
                    "Mod+N      Notifications",
                    "Mod+R      Situation Run",
                    "Mod+Shift+R Situation Dismiss",
                    "Mod+T      Lock-On Cycle",
                    "Mod+W      Overview",
                    "Mod+Shift+N Do Not Disturb",
                    "Mod+Shift+F Drive Form Cycle",
                    "Mod+Left/Right Focus Columns",
                    "Mod+Up/Down Focus Window or World",
                    "Mod+Ctrl+Up/Down Focus Workspace",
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

        Item {
            id: list
            visible: !root.keyMapOpen
            Layout.fillWidth: true
            Layout.preferredHeight: root.slots.length * root.rowPitch - 4

            Rectangle {
                id: slab
                readonly property bool confirming: root.pendingConfirmIndex === root.selectedIndex
                width: parent.width
                height: 32
                y: root.selectedIndex * root.rowPitch
                radius: root.palette.radius
                border.color: confirming ? root.palette.stateDanger : root.palette.lightCanvas
                border.width: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: slab.confirming ? root.palette.stateDanger : root.palette.gaugeMpCobalt }
                    GradientStop { position: 0.55; color: slab.confirming ? root.palette.stateDanger : root.palette.lightSelectBarStart }
                    GradientStop { position: 1.0; color: slab.confirming ? root.palette.stateDanger : root.palette.gaugeMpCobalt }
                }
                Behavior on y {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 160; easing.type: Easing.OutExpo }
                }
            }

            Column {
                anchors.fill: parent
                spacing: root.rowPitch - 32

                Repeater {
                    model: root.slots
                    delegate: Rectangle {
                        required property var modelData
                        required property int index
                        readonly property bool isSelected: index === root.selectedIndex
                        readonly property bool isConfirming: index === root.pendingConfirmIndex
                        width: list.width
                        height: 32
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
                            text: isConfirming ? ("CONFIRM " + modelData.label.toUpperCase() + "?") : modelData.label.toUpperCase()
                            color: isSelected ? root.palette.textHighlight : root.palette.textPrimary
                            font.family: root.palette.fontMenu || root.palette.fontUi
                            font.pixelSize: 12
                            font.bold: isSelected
                            font.letterSpacing: 1.0
                        }
                    }
                }
            }

            Canvas {
                id: pauseGloveCursor
                x: 4
                y: slab.y + 7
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
                text: root.pendingConfirmIndex >= 0 ? "Press Enter again within 3 s, or Esc to cancel" : root.shownDesc
                color: root.pendingConfirmIndex >= 0 ? root.palette.stateDanger : root.palette.accentInfo
                font.family: root.palette.fontUi
                font.pixelSize: 11
            }

            Rectangle {
                anchors.left: parent.left
                anchors.bottom: parent.bottom
                height: 2
                width: parent.width * root.confirmLeft
                visible: root.pendingConfirmIndex >= 0
                color: root.palette.stateDanger
            }
        }
    }
}
