import Quickshell
import Quickshell.Services.Pipewire
import Quickshell.Services.UPower
import QtQuick

Item {
    id: root
    required property var palette
    required property var adapter
    required property string outputName
    required property date now
    required property string driveForm
    required property bool reducedMotion
    signal pauseRequested()
    readonly property real unit: height
    readonly property int activeIndex: adapter.activeWorkspaceOn(outputName)
    readonly property int firstIndex: activeIndex > 5 ? activeIndex - 2 : 1
    readonly property var audio: Pipewire.defaultAudioSink?.audio
    readonly property var battery: UPower.displayDevice

    component Plate: Rectangle {
        height: root.unit
        radius: height / 2
        border.width: Math.max(1, height * 0.018)
        border.color: root.palette.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: root.palette.workspaceGlassTop }
            GradientStop { position: 0.52; color: root.palette.workspaceGlassMiddle }
            GradientStop { position: 1; color: root.palette.workspaceGlassBottom }
        }
    }

    component Label: Text {
        font.family: root.palette.fontData
        font.pixelSize: Math.round(root.unit * 0.36)
        color: root.palette.textPrimary
        verticalAlignment: Text.AlignVCenter
    }

    Plate {
        width: root.width * 0.2825
        border.color: root.palette.accentMutedGold

        Image {
            anchors.left: parent.left
            anchors.leftMargin: root.unit * 0.26
            anchors.verticalCenter: parent.verticalCenter
            width: root.unit * 0.48
            height: width
            fillMode: Image.PreserveAspectFit
            source: root.palette.workspaceEmblem
        }

        Label {
            x: parent.width * 0.24
            height: parent.height
            text: "世界"
        }

        Item {
            id: worlds
            anchors.right: parent.right
            anchors.rightMargin: root.unit * 0.17
            anchors.verticalCenter: parent.verticalCenter
            width: parent.width * 0.56
            height: parent.height * 0.82
            readonly property real keyWidth: width / 5

            Rectangle {
                visible: root.activeIndex > 0
                x: (root.activeIndex - root.firstIndex) * worlds.keyWidth
                width: worlds.keyWidth
                height: worlds.height
                radius: height / 2
                gradient: Gradient {
                    GradientStop { position: 0; color: root.palette.accentInfo }
                    GradientStop { position: 1; color: root.palette.gaugeMpCobalt }
                }

                Behavior on x {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 180; easing.type: Easing.OutCubic }
                }
            }

            Row {
                anchors.fill: parent

                Repeater {
                    model: 5

                    Label {
                        id: workspaceKey
                        required property int index
                        width: worlds.keyWidth
                        height: worlds.height
                        horizontalAlignment: Text.AlignHCenter
                        readonly property int number: root.firstIndex + index
                        enabled: !!root.adapter.workspaceOn(root.outputName, number)
                        text: String(number).padStart(2, "0")
                        opacity: enabled ? 1 : 0.45
                        Accessible.role: Accessible.Button
                        Accessible.name: "世界 " + number

                        TapHandler { onTapped: root.adapter.focusWorkspaceOn(root.outputName, workspaceKey.number) }
                    }
                }
            }
        }
    }

    Plate {
        x: root.width * 0.33
        width: root.width * 0.125

        Label {
            anchors.fill: parent
            horizontalAlignment: Text.AlignHCenter
            text: root.now.toLocaleString(Qt.locale("ja_JP"), "hh:mm M月d日(ddd)")
            font.pixelSize: Math.round(root.unit * 0.34)
        }
    }

    Plate {
        anchors.right: parent.right
        width: root.width * 0.395

        Row {
            anchors.centerIn: parent
            spacing: root.unit * 0.25

            Label {
                visible: !!root.audio
                text: "音量 " + (root.audio?.muted ? 0 : Math.round((root.audio?.volume ?? 0) * 100))
            }

            Label {
                visible: root.battery?.ready && root.battery?.isLaptopBattery
                text: "残量 " + Math.round((root.battery?.percentage ?? 0) * 100) + "%"
            }

            Label {
                color: root.palette.accentGold
                text: root.driveForm
            }

            Label {
                text: "一時停止"
                Accessible.role: Accessible.Button
                Accessible.name: text
                TapHandler { onTapped: root.pauseRequested() }
            }
        }
    }
}
