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
                border.color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.accentInfo : root.palette.border)
                border.width: 1
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: isConfirming ? root.palette.stateDanger : (isSelected ? root.palette.accentInfo : root.palette.surface2) }
                    GradientStop { position: 0.65; color: isSelected ? root.palette.surface3 : root.palette.surface2 }
                    GradientStop { position: 1.0; color: isSelected ? "transparent" : root.palette.surface2 }
                }

                Rectangle {
                    width: 10
                    height: 10
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 8
                    radius: 2
                    visible: isSelected
                    color: root.palette.lightCursorBevel
                    border.color: root.palette.accentGold
                    border.width: 1

                    Rectangle {
                        anchors.centerIn: parent
                        width: 5
                        height: 5
                        radius: 1
                        color: isConfirming ? root.palette.stateDanger : root.palette.lightCursorGlow
                    }
                }

                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 26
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
