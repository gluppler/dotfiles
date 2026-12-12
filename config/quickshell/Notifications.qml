import Quickshell
import Quickshell.Services.Notifications
import Quickshell.Wayland
import QtQml.Models
import QtQuick

Scope {
    id: root
    required property var palette
    required property bool ready
    required property ShellScreen screen
    required property real viewportScale
    required property bool menuOpen
    property bool dnd: false
    property bool reducedMotion: false
    property var soundCue: null
    property bool open: false
    property real ttlLeft: 0
    readonly property bool wanted: ready && (open || (!dnd && !menuOpen && ttlCountdown.running && latest !== null))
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
    readonly property var inbox: open ? pending.filter(message => !message.transient).reverse() : []
    readonly property int index: Math.max(0, inbox.indexOf(selected))
    readonly property Notification current: open ? (inbox[index] ?? null) : latest
    readonly property int limit: 12

    onOpenChanged: {
        selected = null
        clearBanner()
    }
    onDndChanged: if (dnd) clearBanner()
    onMenuOpenChanged: if (menuOpen) clearBanner()
    onReadyChanged: if (!ready) clearBanner()

    function clearBanner() {
        ttlCountdown.stop()
        latest = null
        ttlLeft = 0
    }

    function move(step: int): void {
        if (inbox.length > 0) {
            selected = inbox[(index + step + inbox.length) % inbox.length]
        }
    }

    NotificationServer {
        id: server
        keepOnReload: false
        actionsSupported: true
        onNotification: message => {
            if (root.pending.length >= root.limit) {
                root.pending[0].expire()
            }
            message.tracked = true
            if (root.ready && !root.open && !root.menuOpen && !root.dnd) {
                root.latest = message
                ttlCountdown.restart()
            }
            if (!root.dnd && root.soundCue) {
                root.soundCue.play("dialog-information")
            }
        }
    }

    NumberAnimation {
        id: ttlCountdown
        target: root
        property: "ttlLeft"
        from: 1
        to: 0
        duration: 5000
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

    component MessageText: Text {
        width: parent.width
        textFormat: Text.PlainText
        elide: Text.ElideRight
        color: root.palette.textPrimary
        font.family: root.palette.fontUi
        font.pixelSize: 13 * root.viewportScale
    }

    PanelWindow {
        screen: root.screen
        id: notificationWindow
        anchors { top: true; right: true }
        margins { top: Math.round(16 * root.viewportScale); right: Math.round(16 * root.viewportScale) }
        implicitWidth: 320 * root.viewportScale
        implicitHeight: (root.open ? 150 : 116) * root.viewportScale
        visible: root.screen !== null && root.ready && (root.open ||
            (!root.dnd && root.latest !== null && (root.wanted || root.shown > 0)))
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"
        mask: Region {}
        WlrLayershell.namespace: "workstation-notifications"
        WlrLayershell.layer: root.open ? WlrLayer.Overlay : WlrLayer.Top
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
                transform: Translate { x: root.reducedMotion ? 0 : (1 - root.shown) * 48 * root.viewportScale }

                Keys.onPressed: event => {
                    if (!root.open || (event.modifiers & ~Qt.KeypadModifier)) return
                    switch (event.key) {
                    case Qt.Key_Up: root.move(-1); break
                    case Qt.Key_Down: root.move(1); break
                    case Qt.Key_Delete: if (!event.isAutoRepeat) root.current?.dismiss(); break
                    case Qt.Key_Escape: root.open = false; break
                    default: return
                    }
                    event.accepted = true
                }

                Column {
                    anchors.fill: parent
                    anchors.margins: 12 * root.viewportScale
                    spacing: 5 * root.viewportScale

                    MessageText {
                        text: root.current?.appName.slice(0, 128) || "通知"
                        color: root.palette.accentGold
                    }

                    MessageText {
                        text: root.current?.summary.slice(0, 256) || (root.current ? "" : "通知なし")
                        font.pixelSize: 15 * root.viewportScale
                        font.bold: true
                    }

                    MessageText {
                        text: root.current?.body.slice(0, 1024) ?? ""
                        wrapMode: Text.WrapAnywhere
                        maximumLineCount: 3
                    }

                    Rectangle {
                        visible: !root.open
                        width: parent.width * root.ttlLeft
                        height: 2 * root.viewportScale
                        color: root.palette.accentInfo
                    }

                    MessageText {
                        visible: root.open && root.current !== null
                        text: (root.index + 1) + "/" + root.inbox.length + "   上・下 切替   Del 消去   Esc 閉じる"
                        color: root.palette.textMuted
                        font.pixelSize: 12 * root.viewportScale
                    }
                }
            }
        }
    }
}
