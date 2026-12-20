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
    required property real rightInset
    required property bool menuOpen
    property bool dnd: false
    property bool reducedMotion: false
    property bool open: false
    property real ttlLeft: 0
    readonly property bool critical: isCritical(latest) && latest.tracked
    readonly property bool wanted: ready && (open || (!menuOpen && latest !== null && (critical || !dnd && ttlCountdown.running)))
    property real shown: wanted ? 1 : 0

    Behavior on shown {
        NumberAnimation {
            duration: root.wanted ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.wanted ? Easing.OutExpo : Easing.InCubic
        }
    }
    property Notification latest: null
    property alias activeCriticalId: history.criticalId
    PersistentProperties {
        id: history
        reloadableId: "workstationCriticalBanner"
        property double criticalId: -1
    }
    property Notification selected: null
    readonly property var pending: Array.from(server.trackedNotifications.values)
    readonly property var inbox: open ? pending.filter(message => !message.transient).reverse() : []
    readonly property int index: Math.max(0, inbox.indexOf(selected))
    readonly property Notification current: open ? (inbox[index] ?? null) : latest
    readonly property int limit: 12
    readonly property int rows: Math.max(1, Math.min(5, inbox.length))
    readonly property real edge: screen?.width ?? 2560

    onOpenChanged: {
        selected = null
        clearBanner()
    }
    onDndChanged: if (dnd && latest && !critical) clearBanner()
    onMenuOpenChanged: if (menuOpen && latest && !critical) clearBanner()
    onReadyChanged: if (!ready) clearBanner()

    function isCritical(message) {
        return message?.urgency === NotificationUrgency.Critical
    }

    function px(value) {
        return Math.round(value * viewportScale)
    }

    function clearBanner() {
        ttlCountdown.stop()
        root.activeCriticalId = -1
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
        keepOnReload: true
        actionsSupported: true
        onNotification: message => {
            if (message.lastGeneration && message.transient) return
            if (root.pending.length >= root.limit) {
                root.pending[0].expire()
            }
            message.tracked = true
            const urgent = root.isCritical(message)
            if (message.lastGeneration) {
                if (!urgent || message.id !== root.activeCriticalId) return
            } else if (!root.ready || root.open || !urgent && (root.menuOpen || root.dnd || root.critical)) {
                return
            }
            root.latest = message
            root.activeCriticalId = urgent ? message.id : -1
            if (urgent) {
                ttlCountdown.stop()
                root.ttlLeft = 1
            } else {
                ttlCountdown.restart()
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
            running: modelData.expireTimeout > 0 || modelData.transient || modelData.expireTimeout < 0 && !root.isCritical(modelData)
            onTriggered: modelData.expire()
        }
    }

    component MessageText: Text {
        width: parent.width
        textFormat: Text.PlainText
        elide: Text.ElideRight
        color: root.palette.textPrimary
        font.family: root.palette.fontUi
        font.pixelSize: root.px(13)
    }

    component Crest: Rectangle {
        id: crestBadge
        property bool alert: false
        readonly property color tone: alert ? root.palette.stateDanger : root.palette.gaugeMpCobalt
        width: root.px(44)
        height: width
        radius: width / 2
        border.width: Math.max(1, root.px(2))
        border.color: alert ? root.palette.textHighlight : root.palette.accentGold
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.lighter(crestBadge.tone, 1.35) }
            GradientStop { position: 0.57; color: Qt.darker(crestBadge.tone, 1.18) }
            GradientStop { position: 1; color: Qt.darker(crestBadge.tone, 1.5) }
        }

        Image {
            anchors.centerIn: parent
            width: root.px(26)
            height: width
            sourceSize.width: width * 2
            fillMode: Image.PreserveAspectFit
            source: root.palette.workspaceEmblem
        }
    }

    PanelWindow {
        screen: root.screen
        id: notificationWindow
        anchors { top: true; right: true }
        margins { top: Math.round(root.edge * 0.035); right: Math.round(root.edge * root.rightInset) + root.px(16) }
        implicitWidth: root.px(root.open ? 460 : 400)
        implicitHeight: root.px(root.open ? 170 + 44 * root.rows : 120)
        visible: root.screen !== null && root.ready && (root.open ||
            (root.latest !== null && (root.critical || !root.dnd) && (root.wanted || root.shown > 0)))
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
                id: card
                readonly property bool alert: !root.open && root.critical
                radius: root.px(18)
                border.color: alert ? root.palette.stateDanger : root.palette.accentMutedGold
                border.width: Math.max(1, root.px(root.palette.borderWidth))
                gradient: Gradient {
                    GradientStop { position: 0; color: root.palette.workspaceGlassTop }
                    GradientStop { position: 0.52; color: root.palette.workspaceGlassMiddle }
                    GradientStop { position: 1; color: root.palette.workspaceGlassBottom }
                }
                focus: true
                opacity: root.shown
                Component.onCompleted: if (!root.open && !root.reducedMotion) arrival.start()
                transform: Translate { x: root.reducedMotion ? 0 : (1 - root.shown) * root.px(48) }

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

                Rectangle {
                    id: alarm
                    objectName: "criticalPulse"
                    visible: card.alert
                    anchors.fill: parent
                    radius: parent.radius
                    color: "transparent"
                    border.color: root.palette.stateDanger
                    border.width: root.px(6)
                    opacity: 0
                }

                SequentialAnimation {
                    running: alarm.visible && root.shown > 0 && !root.reducedMotion
                    loops: 3
                    onRunningChanged: if (!running) alarm.opacity = 0
                    NumberAnimation { target: alarm; property: "opacity"; to: 0.85; duration: 260; easing.type: Easing.OutCubic }
                    NumberAnimation { target: alarm; property: "opacity"; to: 0; duration: 420; easing.type: Easing.InCubic }
                }

                NumberAnimation {
                    id: arrival
                    target: crest
                    property: "scale"
                    from: 0.55
                    to: 1
                    duration: 300
                    easing.type: Easing.OutBack
                }

                Connections {
                    target: root
                    function onReducedMotionChanged() {
                        if (root.reducedMotion && arrival.running) arrival.complete()
                    }
                    function onLatestChanged() {
                        if (root.latest !== null && !root.reducedMotion) arrival.restart()
                    }
                }

                Item {
                    visible: !root.open
                    anchors.fill: parent
                    anchors.margins: root.px(14)

                    Crest {
                        id: crest
                        objectName: "bannerCrest"
                        alert: card.alert
                    }

                    Column {
                        x: crest.width + root.px(14)
                        width: parent.width - x
                        spacing: root.px(3)

                        Row {
                            width: parent.width
                            spacing: root.px(8)

                            Rectangle {
                                width: tag.implicitWidth + root.px(16)
                                height: root.px(20)
                                radius: height / 2
                                color: card.alert ? root.palette.stateDanger : root.palette.gaugeMpCobalt
                                border.width: 1
                                border.color: card.alert ? root.palette.textHighlight : root.palette.accentInfo

                                Text {
                                    id: tag
                                    anchors.centerIn: parent
                                    text: card.alert ? Lang.t("警告") : Lang.t("情報")
                                    color: root.palette.lightCanvas
                                    font.family: root.palette.fontUi
                                    font.pixelSize: root.px(12)
                                    font.bold: true
                                }
                            }

                            MessageText {
                                width: parent.width - x
                                anchors.verticalCenter: parent.verticalCenter
                                text: root.current?.appName.slice(0, 128) || Lang.t("通知")
                                color: root.palette.accentGold
                                font.pixelSize: root.px(12)
                            }
                        }

                        MessageText {
                            text: root.current?.summary.slice(0, 256) ?? ""
                            font.pixelSize: root.px(15)
                            font.bold: true
                        }

                        MessageText {
                            text: root.current?.body.slice(0, 1024) ?? ""
                            color: root.palette.lightDescStrip
                            wrapMode: Text.Wrap
                            maximumLineCount: 2
                            font.pixelSize: root.px(12)
                        }
                    }

                    Rectangle {
                        visible: !card.alert
                        anchors.left: parent.left
                        anchors.right: parent.right
                        anchors.bottom: parent.bottom
                        height: root.px(4)
                        radius: height / 2
                        color: root.palette.workspaceCardFill

                        Rectangle {
                            width: parent.width * root.ttlLeft
                            height: parent.height
                            radius: parent.radius
                            gradient: Gradient {
                                orientation: Gradient.Horizontal
                                GradientStop { position: 0; color: root.palette.gaugeMpCobalt }
                                GradientStop { position: 1; color: root.palette.accentInfo }
                            }
                        }
                    }

                    MessageText {
                        visible: card.alert
                        anchors.bottom: parent.bottom
                        horizontalAlignment: Text.AlignRight
                        text: Lang.t("Super+N 一覧   Super+Shift+R 閉じる")
                        color: root.palette.textMuted
                        font.pixelSize: root.px(11)
                    }
                }

                Column {
                    visible: root.open
                    anchors.fill: parent
                    anchors.margins: root.px(16)
                    spacing: root.px(10)

                    Row {
                        width: parent.width
                        spacing: root.px(10)

                        Image {
                            width: root.px(24)
                            height: width
                            sourceSize.width: width * 2
                            fillMode: Image.PreserveAspectFit
                            source: root.palette.workspaceEmblem
                        }

                        MessageText {
                            width: implicitWidth
                            anchors.verticalCenter: parent.verticalCenter
                            text: Lang.t("通知一覧")
                            font.pixelSize: root.px(16)
                            font.bold: true
                        }

                        MessageText {
                            width: parent.width - x
                            anchors.verticalCenter: parent.verticalCenter
                            text: "INFORMATION"
                            color: root.palette.lightWatermark
                            font.pixelSize: root.px(11)
                        }
                    }

                    ListView {
                        id: list
                        width: parent.width
                        height: root.px(44) * root.rows
                        clip: true
                        interactive: false
                        keyNavigationEnabled: false
                        model: root.inbox
                        currentIndex: root.index
                        highlightMoveDuration: root.reducedMotion ? 0 : 160
                        highlightResizeDuration: 0

                        highlight: Rectangle {
                            radius: root.palette.radius
                            border.color: root.palette.lightCanvas
                            border.width: Math.max(1, root.px(2))
                            gradient: Gradient {
                                orientation: Gradient.Horizontal
                                GradientStop { position: 0; color: root.palette.gaugeMpCobalt }
                                GradientStop { position: 0.55; color: root.palette.lightSelectBarStart }
                                GradientStop { position: 1; color: root.palette.gaugeMpCobalt }
                            }

                            Rectangle {
                                x: root.px(6)
                                anchors.verticalCenter: parent.verticalCenter
                                width: root.px(10)
                                height: width
                                radius: width / 2
                                color: root.palette.lightCursorGlow
                            }
                        }

                        delegate: Item {
                            id: row
                            required property var modelData
                            readonly property bool chosen: ListView.isCurrentItem
                            width: ListView.view.width
                            height: root.px(44)

                            Rectangle {
                                x: root.px(24)
                                anchors.verticalCenter: parent.verticalCenter
                                width: root.px(8)
                                height: width
                                rotation: 45
                                color: root.isCritical(modelData) ? root.palette.stateDanger : root.palette.accentGold
                            }

                            Column {
                                x: root.px(42)
                                width: parent.width - x - root.px(10)
                                anchors.verticalCenter: parent.verticalCenter

                                MessageText {
                                    text: modelData.appName.slice(0, 128) || Lang.t("通知")
                                    color: row.chosen ? root.palette.lightTextActive : root.palette.accentGold
                                    font.pixelSize: root.px(11)
                                }

                                MessageText {
                                    text: modelData.summary.slice(0, 256)
                                    color: row.chosen ? root.palette.lightTextActive : root.palette.textPrimary
                                    font.pixelSize: root.px(14)
                                    font.bold: true
                                }
                            }
                        }
                    }

                    Rectangle {
                        width: parent.width
                        height: root.px(64)
                        radius: root.palette.radius
                        color: root.palette.workspaceCardFill

                        MessageText {
                            x: root.px(12)
                            width: parent.width - 2 * x
                            anchors.verticalCenter: parent.verticalCenter
                            text: root.current ? root.current.body.slice(0, 1024) : Lang.t("通知なし")
                            color: root.palette.lightDescStrip
                            wrapMode: Text.Wrap
                            maximumLineCount: 3
                            font.pixelSize: root.px(12)
                        }
                    }

                    MessageText {
                        text: (root.inbox.length ? (root.index + 1) + "/" + root.inbox.length + "   " : "") + Lang.t("上下 切替   Del 消去   Esc 閉じる")
                        color: root.palette.textMuted
                        horizontalAlignment: Text.AlignHCenter
                        font.pixelSize: root.px(12)
                    }
                }
            }
        }
    }
}
