import Quickshell
import Quickshell.Services.Notifications
import Quickshell.Wayland
import QtQml.Models
import QtQuick

Scope {
    id: root
    required property var palette
    required property bool ready
    required property bool menuOpen
    property bool dnd: false
    property bool reducedMotion: false
    property var soundCue: null
    property bool open: false
    property real ttlLeft: 0
    readonly property bool wanted: ready && (open || (!menuOpen && bannerTimeout.running && latest !== null))
    property real shown: wanted ? 1 : 0

    Behavior on shown {
        NumberAnimation {
            duration: root.wanted ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.wanted ? Easing.OutExpo : Easing.InCubic
        }
    }
    property Notification latest: null
    property Notification selected: null
    readonly property var pending: Array.from(server.trackedNotifications.values)
    readonly property var inbox: pending.filter(message => !message.transient).reverse()
    readonly property int index: Math.max(0, inbox.indexOf(selected))
    readonly property Notification current: open ? (inbox[index] ?? null) : latest
    readonly property int limit: 12

    onOpenChanged: {
        selected = null
        bannerTimeout.stop()
    }

    function move(step: int): void {
        if (inbox.length > 0) {
            selected = inbox[(index + step + inbox.length) % inbox.length]
        }
    }

    NotificationServer {
        id: server
        keepOnReload: false
        onNotification: message => {
            if (root.pending.length >= root.limit) {
                root.pending[0].expire()
            }
            message.tracked = true
            root.latest = message
            if (!root.open && !root.menuOpen && !root.dnd) {
                bannerTimeout.restart()
                ttlCountdown.restart()
            }
            if (!root.dnd && root.soundCue) {
                root.soundCue.play("dialog-information")
            }
        }
    }

    Timer {
        id: bannerTimeout
        interval: 5000
    }

    NumberAnimation {
        id: ttlCountdown
        target: root
        property: "ttlLeft"
        from: 1
        to: 0
        duration: bannerTimeout.interval
    }

    Instantiator {
        model: server.trackedNotifications

        delegate: Timer {
            required property Notification modelData
            interval: modelData.expireTimeout > 0 ? modelData.expireTimeout : 15000
            running: modelData.expireTimeout !== 0 || modelData.transient
            onTriggered: modelData.expire()
        }
    }

    PanelWindow {
        id: notificationWindow
        anchors { top: true; right: true }
        margins { top: 16; right: 16 }
        implicitWidth: 320
        implicitHeight: root.open ? 150 : 116
        visible: root.ready && (root.wanted || root.shown > 0)
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"
        mask: Region {}
        WlrLayershell.namespace: "workstation-notifications"
        WlrLayershell.keyboardFocus: root.open ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None

        Loader {
            active: notificationWindow.visible
            anchors.fill: parent
            focus: true

            sourceComponent: Rectangle {
                color: root.palette.surface1
                radius: root.palette.radius
                border.color: root.palette.accentGold
                border.width: root.palette.borderWidth
                focus: true
                opacity: root.shown
                transform: Translate { x: root.reducedMotion ? 0 : (1 - root.shown) * 48 }

                Keys.onUpPressed: root.move(-1)
                Keys.onDownPressed: root.move(1)
                Keys.onDeletePressed: root.current?.dismiss()
                Keys.onEscapePressed: root.open = false

                Column {
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 5

                    Text {
                        width: parent.width
                        text: root.current?.appName.slice(0, 128) || "Notifications"
                        textFormat: Text.PlainText
                        elide: Text.ElideRight
                        color: root.palette.accentGold
                        font.family: root.palette.fontUi
                        font.pixelSize: 13
                    }

                    Text {
                        width: parent.width
                        text: root.current?.summary.slice(0, 256) || (root.current ? "" : "No pending notifications")
                        textFormat: Text.PlainText
                        elide: Text.ElideRight
                        color: root.palette.textPrimary
                        font.family: root.palette.fontUi
                        font.pixelSize: 15
                        font.bold: true
                    }

                    Text {
                        width: parent.width
                        text: root.current?.body.slice(0, 1024) ?? ""
                        textFormat: Text.PlainText
                        wrapMode: Text.WrapAnywhere
                        maximumLineCount: 3
                        elide: Text.ElideRight
                        color: root.palette.textPrimary
                        font.family: root.palette.fontUi
                        font.pixelSize: 13
                    }

                    Rectangle {
                        visible: !root.open
                        width: parent.width * root.ttlLeft
                        height: 2
                        color: root.palette.accentInfo
                    }

                    Text {
                        visible: root.open && root.current !== null
                        text: (root.index + 1) + "/" + root.inbox.length + "   ↑/↓ Browse   Del Dismiss   Esc Close"
                        color: root.palette.textMuted
                        font.family: root.palette.fontUi
                        font.pixelSize: 12
                    }
                }
            }
        }
    }
}
