import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property real driveLoad: adapter ? adapter.driveGauge : 0.0

    width: 280
    height: 96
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
                text: "WS " + (adapter && adapter.activeWorkspace > 0 ? adapter.activeWorkspace : "—")
                color: root.palette.textHighlight
                font.family: root.palette.fontMono
                font.pixelSize: 12
            }
        }

        Text {
            Layout.fillWidth: true
            elide: Text.ElideRight
            text: adapter && adapter.focusedWindowTitle ? adapter.focusedWindowTitle : "Desktop"
            color: root.palette.textPrimary
            font.family: root.palette.fontUi
            font.pixelSize: 11
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 10
            radius: 2
            color: root.palette.surface2
            Rectangle {
                width: Math.max(4, parent.width * Math.min(1, Math.max(0, root.driveLoad)))
                height: parent.height
                radius: 2
                color: root.palette.accentInfo
            }
        }
    }
}
