import Quickshell
import QtQuick

Item {
    id: root
    required property var palette
    required property Component gauges
    required property var metrics
    required property bool reducedMotion
    readonly property real unit: width
    readonly property real gap: unit * 0.025

    component DataText: Text {
        font.family: root.palette.fontData
        font.pixelSize: Math.round(root.unit * 0.046)
        color: root.palette.textPrimary
        verticalAlignment: Text.AlignVCenter
        textFormat: Text.PlainText
    }

    component Card: Rectangle {
        required property string heading
        required property string value
        property real fraction: -1
        width: parent.width
        radius: root.unit * 0.05
        color: root.palette.workspaceCardFill
        border.width: Math.max(1, root.unit * 0.0024)
        border.color: root.palette.workspaceGlassBorder

        DataText {
            anchors.left: parent.left
            anchors.top: parent.top
            anchors.margins: root.gap
            text: parent.heading
        }

        DataText {
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            anchors.margins: root.gap
            horizontalAlignment: Text.AlignRight
            text: parent.value
            elide: Text.ElideRight
        }

        Rectangle {
            visible: parent.fraction >= 0
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.bottom: parent.bottom
            anchors.margins: root.gap
            height: root.unit * 0.021
            radius: height / 2
            color: root.palette.surface3

            Rectangle {
                height: parent.height
                width: parent.width * Math.min(1, Math.max(0, parent.parent.fraction))
                radius: height / 2
                Behavior on width {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 180; easing.type: Easing.OutCubic }
                }

                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: root.palette.gaugeMpCobalt }
                    GradientStop { position: 1; color: root.palette.accentInfo }
                }
            }
        }
    }

    Rectangle {
        anchors.fill: parent
        radius: root.unit * 0.08
        border.width: Math.max(1, root.unit * 0.0024)
        border.color: root.palette.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: root.palette.workspaceGlassTop }
            GradientStop { position: 0.52; color: root.palette.workspaceGlassMiddle }
            GradientStop { position: 1; color: root.palette.workspaceGlassBottom }
        }
    }

    Column {
        id: cards
        anchors.fill: parent
        anchors.margins: root.gap
        spacing: root.gap

        DataText { text: "稼働状況"; height: cards.height * 0.032 }

        Card {
            heading: "処理装置"
            value: root.metrics.cpu < 0 ? "測定中" : Math.round(root.metrics.cpu * 100) + "%"
            fraction: root.metrics.cpu
            height: cards.height * 0.154
        }

        Card {
            heading: "記憶・保存"
            value: (root.metrics.availableGiB < 0 ? "測定中" : root.metrics.availableGiB.toFixed(1) + " GiB 空き") +
                (root.metrics.fileSystem ? "\n" + root.metrics.fileSystem + " " + Math.round(root.metrics.diskUsed * 100) + "%" : "")
            fraction: root.metrics.diskUsed
            height: cards.height * 0.144
        }

        Card {
            heading: "描画"
            value: root.metrics.gpu || "描画装置"
            height: cards.height * 0.123
        }

        Card { heading: "通信"; value: root.metrics.networkType; height: cards.height * 0.106 }

        Card {
            heading: "電源"
            value: root.metrics.battery < 0 ? "電源接続" : Math.round(root.metrics.battery * 100) + "%"
            fraction: root.metrics.battery
            height: cards.height * 0.091
        }
    }

    Loader {
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        anchors.margins: root.gap
        height: width * 4 / 9
        sourceComponent: root.gauges
    }
}
