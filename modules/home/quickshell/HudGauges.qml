import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property real cpuLoad: 0.25
    property real memLoad: 0.35

    width: 280
    height: 84
    color: palette.surface0
    border.color: palette.border
    border.width: palette.borderWidth
    radius: palette.radius

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 6

        RowLayout {
            Layout.fillWidth: true
            Text {
                text: adapter ? adapter.compositorName.toUpperCase() : "SHELL"
                color: root.palette.accentGold
                font.family: root.palette.fontMono
                font.pixelSize: 12
                font.bold: true
            }
            Item { Layout.fillWidth: true }
            Text {
                text: adapter ? ("WS " + adapter.activeWorkspace) : "WS 1"
                color: root.palette.textHighlight
                font.family: root.palette.fontMono
                font.pixelSize: 12
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 10
            radius: 2
            color: root.palette.surface2
            Rectangle {
                width: Math.max(4, parent.width * Math.min(1, root.cpuLoad))
                height: parent.height
                radius: 2
                color: root.palette.accentInfo
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 10
            radius: 2
            color: root.palette.surface2
            Rectangle {
                width: Math.max(4, parent.width * Math.min(1, root.memLoad))
                height: parent.height
                radius: 2
                color: root.palette.accentMutedGold
            }
        }
    }
}
