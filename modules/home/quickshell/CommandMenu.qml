import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property int selectedIndex: 0
    readonly property var slots: [
        { label: "Attack", command: ["foot"] },
        { label: "Magic", command: ["foot", "-e", "yazi"] },
        { label: "Items", command: ["librewolf"] },
        { label: "Drive", command: ["foot", "-e", "tmux"] }
    ]

    focus: true
    visible: adapter ? adapter.commandMenuOpen : false
    width: 240
    height: slots.length * 40 + 24
    color: palette.surface1
    border.color: palette.border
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

    Keys.onUpPressed: selectedIndex = (selectedIndex - 1 + slots.length) % slots.length
    Keys.onDownPressed: selectedIndex = (selectedIndex + 1) % slots.length
    Keys.onReturnPressed: {
        if (adapter) {
            adapter.spawnCommand(slots[selectedIndex].command)
            adapter.toggleCommandMenu()
        }
    }
    Keys.onEscapePressed: {
        if (adapter && adapter.commandMenuOpen) {
            adapter.toggleCommandMenu()
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 12
        spacing: 4

        Repeater {
            model: root.slots
            delegate: Rectangle {
                required property var modelData
                required property int index
                Layout.fillWidth: true
                Layout.preferredHeight: 36
                radius: root.palette.radius
                color: index === root.selectedIndex ? root.palette.surface3 : root.palette.surface2
                border.color: index === root.selectedIndex ? root.palette.accentGold : root.palette.border
                border.width: 1

                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 12
                    text: modelData.label
                    color: index === root.selectedIndex ? root.palette.textHighlight : root.palette.textPrimary
                    font.family: root.palette.fontUi
                    font.pixelSize: 14
                    font.bold: index === root.selectedIndex
                }
            }
        }
    }
}
