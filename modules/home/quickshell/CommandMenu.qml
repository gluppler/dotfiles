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
                border.color: isSelected ? root.palette.accentInfo : root.palette.border
                border.width: 1
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: isSelected ? root.palette.accentInfo : root.palette.surface2 }
                    GradientStop { position: 0.65; color: isSelected ? root.palette.surface3 : root.palette.surface2 }
                    GradientStop { position: 1.0; color: isSelected ? "transparent" : root.palette.surface2 }
                }

                Rectangle {
                    id: cursorTile
                    width: 12
                    height: 12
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
                        width: 6
                        height: 6
                        radius: 1
                        color: root.palette.lightCursorGlow
                    }
                }

                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 28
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
