import Quickshell
import Quickshell.Wayland
import QtQuick
import QtQuick.Layouts

Scope {
    id: root
    required property var palette
    required property bool ready
    required property ShellScreen screen
    required property real viewportScale
    required property var adapter
    property var soundCue: null
    property bool reducedMotion: false
    property real ttlLeft: 0
    property real beckon: 0
    property real shown: ready && active ? 1 : 0
    property string title: ""
    property string detail: ""
    property var actionCommand: []
    property bool active: false

    Behavior on shown {
        NumberAnimation {
            duration: root.active ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.active ? Easing.OutExpo : Easing.InCubic
        }
    }

    NumberAnimation {
        id: ttlCountdown
        target: root
        property: "ttlLeft"
        from: 1
        to: 0
        duration: expireTimer.interval
    }

    SequentialAnimation {
        loops: Animation.Infinite
        running: promptWindow.visible && root.active && !root.reducedMotion
        onRunningChanged: if (!running) root.beckon = 0
        NumberAnimation { target: root; property: "beckon"; to: 1; duration: 1400; easing.type: Easing.InOutSine }
        NumberAnimation { target: root; property: "beckon"; to: 0; duration: 1400; easing.type: Easing.InOutSine }
    }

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
        ttlCountdown.restart()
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
        screen: root.screen
        id: promptWindow
        anchors { bottom: true; left: true }
        margins { bottom: Math.round(248 * root.viewportScale); left: Math.round(16 * root.viewportScale) }
        implicitWidth: 268 * root.viewportScale
        implicitHeight: 54 * root.viewportScale
        visible: root.screen !== null && root.ready && (root.active || root.shown > 0)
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
                border.color: root.palette.gaugeHpEmerald
                border.width: root.palette.borderWidth
                opacity: root.shown
                transform: Translate { x: root.reducedMotion ? 0 : (root.shown - 1) * 48 * root.viewportScale }

                Rectangle {
                    anchors.fill: parent
                    radius: parent.radius
                    color: "transparent"
                    border.color: root.palette.accentGold
                    border.width: root.palette.borderWidth
                    opacity: root.beckon * 0.8
                }

                Rectangle {
                    anchors.left: parent.left
                    anchors.bottom: parent.bottom
                    anchors.margins: 2 * root.viewportScale
                    height: 2 * root.viewportScale
                    width: (parent.width - 4) * root.ttlLeft
                    color: root.palette.accentGold
                }

                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 8 * root.viewportScale
                    spacing: 8 * root.viewportScale

                    Rectangle {
                        width: 24 * root.viewportScale
                        height: 24 * root.viewportScale
                        radius: 4 * root.viewportScale
                        color: root.palette.surface0
                        border.color: root.palette.gaugeHpEmerald
                        border.width: 1.5 * root.viewportScale
                        Text {
                            anchors.centerIn: parent
                            text: "Δ"
                            color: root.palette.gaugeHpEmerald
                            font.family: root.palette.fontData || root.palette.fontUi
                            font.pixelSize: 14 * root.viewportScale
                            font.bold: true
                        }
                    }

                    Column {
                        Layout.fillWidth: true
                        spacing: 2 * root.viewportScale
                        Text {
                            width: parent.width
                            text: root.title
                            textFormat: Text.PlainText
                            elide: Text.ElideRight
                            color: root.palette.textHighlight
                            font.family: root.palette.fontData || root.palette.fontUi
                            font.pixelSize: 12 * root.viewportScale
                            font.bold: true
                        }
                        Text {
                            width: parent.width
                            text: root.detail || "Mod+R 決定 · Shift+Mod+R 閉じる"
                            textFormat: Text.PlainText
                            elide: Text.ElideRight
                            color: root.palette.accentInfo
                            font.family: root.palette.fontUi
                            font.pixelSize: 10 * root.viewportScale
                        }
                    }
                }
            }
        }
    }
}
