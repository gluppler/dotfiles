import QtQuick
import QtQuick.Layouts
import Quickshell.Services.UPower
import Quickshell.Services.Pipewire

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property string driveForm: "ENGINEERING"
    property bool dnd: false
    readonly property bool onBattery: UPower.displayDevice.ready && UPower.displayDevice.isLaptopBattery
    readonly property real hpRatio: onBattery ? UPower.displayDevice.percentage : 1.0
    readonly property var audioSink: Pipewire.defaultAudioSink
    readonly property bool audioMuted: audioSink && audioSink.audio ? audioSink.audio.muted : false
    readonly property real mpRatio: audioSink && audioSink.audio ? (audioMuted ? 0.0 : Math.min(1.0, audioSink.audio.volume)) : 0.85
    property real driveLoad: adapter ? adapter.driveGauge : 0.0
    readonly property string lockedId: adapter && adapter.lockOnTargetId ? adapter.lockOnTargetId : ""

    PwObjectTracker {
        objects: [ Pipewire.defaultAudioSink ]
    }

    width: 300
    height: 116
    color: palette.surface0
    border.color: lockedId !== "" ? palette.accentGold : palette.border
    border.width: palette.borderWidth
    radius: palette.radius

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 5

        RowLayout {
            Layout.fillWidth: true
            Text {
                text: adapter ? adapter.compositorName.toUpperCase() : "NIRI"
                color: root.palette.accentGold
                font.family: root.palette.fontMenu || root.palette.fontMono
                font.pixelSize: 12
                font.bold: true
                font.letterSpacing: 1.2
            }
            Text {
                visible: root.lockedId !== ""
                text: "LOCKED #" + root.lockedId
                color: root.palette.lightCursorGlow
                font.family: root.palette.fontData || root.palette.fontMono
                font.pixelSize: 11
                font.bold: true
            }
            Item { Layout.fillWidth: true }
            Text {
                visible: root.dnd
                text: "DND"
                color: root.palette.textMuted
                font.family: root.palette.fontData || root.palette.fontMono
                font.pixelSize: 10
                font.bold: true
            }
            Text {
                text: root.driveForm + " · WS " + (adapter && adapter.activeWorkspace > 0 ? adapter.activeWorkspace : "—")
                color: root.palette.textHighlight
                font.family: root.palette.fontGummi || root.palette.fontMono
                font.pixelSize: 11
                font.bold: true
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

        RowLayout {
            Layout.fillWidth: true
            spacing: 6
            Text {
                text: "HP"
                color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
                font.family: root.palette.fontGummi || root.palette.fontMono
                font.pixelSize: 10
                font.bold: true
                Layout.preferredWidth: 26
            }
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 8
                radius: 2
                color: root.palette.surface2
                Rectangle {
                    width: Math.max(4, parent.width * Math.min(1, Math.max(0, root.hpRatio)))
                    height: parent.height
                    radius: 2
                    color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 6
            Text {
                text: "MP"
                color: root.audioMuted ? root.palette.textMuted : root.palette.gaugeMpCobalt
                font.family: root.palette.fontGummi || root.palette.fontMono
                font.pixelSize: 10
                font.bold: true
                Layout.preferredWidth: 26
            }
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 8
                radius: 2
                color: root.palette.surface2
                Rectangle {
                    width: Math.max(4, parent.width * Math.min(1, Math.max(0, root.mpRatio)))
                    height: parent.height
                    radius: 2
                    color: root.audioMuted ? root.palette.textMuted : root.palette.gaugeMpCobalt
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 6
            Text {
                text: "DR"
                color: root.palette.gaugeDriveCyan
                font.family: root.palette.fontGummi || root.palette.fontMono
                font.pixelSize: 10
                font.bold: true
                Layout.preferredWidth: 26
            }
            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 8
                radius: 2
                color: root.palette.surface2
                Rectangle {
                    width: Math.max(4, parent.width * Math.min(1, Math.max(0, root.driveLoad)))
                    height: parent.height
                    radius: 2
                    color: root.driveLoad >= 0.75 ? root.palette.accentGold : root.palette.gaugeDriveCyan
                }
            }
        }
    }
}
