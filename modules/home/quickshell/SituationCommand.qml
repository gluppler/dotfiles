import Quickshell
import Quickshell.Wayland
import QtQuick
import QtQuick.Layouts

Scope {
    id: root
    required property var palette
    required property bool ready
    required property var adapter
    property var soundCue: null
    property string title: ""
    property string detail: ""
    property var actionCommand: []
    property bool active: false

    Timer {
        id: expireTimer
        interval: 12000
        running: false
        onTriggered: root.dismiss()
    }

    function push(label, detailText, commandArgv, ttlMs) {
        title = label ? String(label) : "Situation Command"
        detail = detailText ? String(detailText) : ""
        actionCommand = Array.isArray(commandArgv) ? commandArgv : []
        active = true
        expireTimer.interval = ttlMs > 0 ? ttlMs : 12000
        expireTimer.restart()
        if (soundCue) {
            soundCue.play("dialog-information")
        }
    }

    function trigger() {
        if (!active) return
        if (adapter && actionCommand.length > 0) {
            adapter.spawnCommand(actionCommand)
        }
        if (soundCue) {
            soundCue.play("button-pressed")
        }
        active = false
        expireTimer.stop()
    }

    function dismiss() {
        active = false
        expireTimer.stop()
    }

    PanelWindow {
        id: promptWindow
        anchors { bottom: true; left: true }
        margins { bottom: 248; left: 16 }
        implicitWidth: 268
        implicitHeight: 54
        visible: root.ready && root.active
        exclusionMode: ExclusionMode.Ignore
        mask: Region {}
        WlrLayershell.namespace: "workstation-situation"
        color: "transparent"

        Loader {
            active: promptWindow.visible
            anchors.fill: parent
            sourceComponent: Rectangle {
                color: root.palette.surface1
                radius: root.palette.radius
                border.color: root.palette.accentInfo
                border.width: root.palette.borderWidth

                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 8
                    spacing: 8

                    Rectangle {
                        width: 24
                        height: 24
                        radius: 4
                        color: root.palette.surface2
                        border.color: root.palette.accentGold
                        border.width: 1
                        Text {
                            anchors.centerIn: parent
                            text: "Δ"
                            color: root.palette.accentGold
                            font.family: root.palette.fontMenu || root.palette.fontUi
                            font.pixelSize: 14
                            font.bold: true
                        }
                    }

                    Column {
                        Layout.fillWidth: true
                        spacing: 2
                        Text {
                            width: parent.width
                            text: root.title
                            elide: Text.ElideRight
                            color: root.palette.textHighlight
                            font.family: root.palette.fontMenu || root.palette.fontUi
                            font.pixelSize: 12
                            font.bold: true
                        }
                        Text {
                            width: parent.width
                            text: root.detail || "Mod+R Run · Mod+Shift+R Dismiss"
                            elide: Text.ElideRight
                            color: root.palette.accentInfo
                            font.family: root.palette.fontUi
                            font.pixelSize: 10
                        }
                    }
                }
            }
        }
    }
}
