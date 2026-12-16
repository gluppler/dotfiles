import QtQuick
import "." as UI

FocusScope {
    id: root
    property bool navigating: false
    property bool calendarBlocked: false
    property bool worldBlocked: false
    signal dismissed()
    onNavigatingChanged: {
        if (navigating) worldTriggerHover.forceActiveFocus(Qt.TabFocusReason)
        else focus = false
    }
    Keys.onEscapePressed: dismissed()
    required property var theme
    required property var adapter
    required property string outputName
    required property date now
    required property string driveForm
    required property bool reducedMotion
    required property var metrics
    required property var soundCue
    readonly property var clockLocale: Qt.locale(Lang.code === "ja" ? "ja_JP" : "en_GB")
    readonly property real clockCenter: clockIsland.x + clockIsland.width / 2
    signal calendarRequested()
    signal sectionRequested(string section)
    signal overviewRequested()
    signal commandRequested()
    signal pauseRequested()
    signal worldTravelRequested()
    readonly property real unit: height
    readonly property real iconSize: unit * 0.49
    readonly property real iconGap: unit * 0.10
    readonly property int activeIndex: adapter.activeWorkspaceOn(outputName)
    readonly property int firstIndex: activeIndex > 5 ? activeIndex - 2 : 1
    readonly property var audio: metrics.audio
    readonly property var icons: theme.workspaceIcons ?? ({})
    enabled: metrics.unlocked

    function finishNavigation() {
        if (navigating) dismissed()
    }

    function changeVolume(steps) {
        if (audio && steps) audio.volume = Math.max(0, Math.min(1, audio.volume + steps * 0.05))
    }

    function scrollVolume(angle, pixels) {
        changeVolume(angle ? angle / 120 : pixels / unit)
    }

    component Plate: Rectangle {
        height: root.unit
        radius: height / 2
        border.width: Math.max(1, height * 0.018)
        border.color: root.theme.workspaceGlassBorder
        Image {
            anchors.fill: parent
            anchors.margins: root.unit * 0.04
            anchors.leftMargin: root.unit * 0.32
            anchors.rightMargin: anchors.leftMargin
            source: root.theme.workspaceGrain
            fillMode: Image.Tile
            opacity: 0.05
        }
        gradient: Gradient {
            GradientStop { position: 0; color: root.theme.workspaceGlassTop }
            GradientStop { position: 0.52; color: root.theme.workspaceGlassMiddle }
            GradientStop { position: 1; color: root.theme.workspaceGlassBottom }
        }
    }

    component Label: Text {
        font.family: root.theme.fontData
        font.pixelSize: Math.round(root.unit * 0.34)
        color: root.theme.textPrimary
        verticalAlignment: Text.AlignVCenter
        horizontalAlignment: Text.AlignHCenter
        textFormat: Text.PlainText
        topPadding: root.unit * 0.05
    }

    Plate {
        width: root.width * 0.2843
        border.color: root.theme.accentMutedGold

        UI.PillInput {
            id: worldTriggerHover
            controlHost: root
            anchors.fill: null
            anchors { left: parent.left; top: parent.top; bottom: parent.bottom }
            width: parent.width * 0.43
            enabled: !root.worldBlocked
            objectName: "worlds"
            name: Lang.t("世界選択")
            onInvoked: root.worldTravelRequested()

            Image {
                id: worldEmblem
                x: (parent.width - width - worldLabel.implicitWidth - root.iconGap) / 2
                anchors.verticalCenter: parent.verticalCenter
                width: root.iconSize
                height: width
                sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
                fillMode: Image.PreserveAspectFit
                source: root.theme.workspaceEmblem
            }
            Label {
                id: worldLabel
                x: worldEmblem.x + worldEmblem.width + root.iconGap
                height: parent.height
                text: Lang.t("世界")
                color: worldTriggerHover.hovered ? root.theme.accentGold : root.theme.textPrimary
            }
        }

        Item {
            id: worlds
            anchors.right: parent.right
            anchors.rightMargin: root.unit * 0.28
            anchors.verticalCenter: parent.verticalCenter
            width: parent.width * 0.535
            height: parent.height * 0.78
            readonly property real keyWidth: width / 5

            Rectangle {
                id: selection
                visible: root.activeIndex > 0
                x: (root.activeIndex - root.firstIndex) * worlds.keyWidth
                width: worlds.keyWidth
                height: worlds.height
                radius: height / 2
                gradient: Gradient {
                    GradientStop { position: 0; color: root.theme.accentInfo }
                    GradientStop { position: 0.57; color: Qt.darker(root.theme.gaugeMpCobalt, 1.18) }
                    GradientStop { position: 1; color: Qt.darker(root.theme.gaugeMpCobalt, 1.5) }
                }

                Behavior on x {
                    enabled: root.visible && !root.reducedMotion
                    NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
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
                        readonly property int number: root.firstIndex + index
                        color: selection.visible && Math.abs(selection.x - x) < width / 2
                            ? root.theme.lightCanvas : root.theme.lightDescStrip
                        font.bold: number === root.activeIndex
                        readonly property var workspace: root.adapter.workspaceOn(root.outputName, number)
                        enabled: !!workspace
                        font.underline: keyInput.hovered
                        text: String(number).padStart(2, "0")
                        opacity: enabled ? 1 : 0.73
                        UI.PillInput {
                            id: keyInput
                            controlHost: root
                            objectName: "workspace-" + workspaceKey.index
                            name: Lang.t("世界 ") + workspaceKey.number
                            identity: workspaceKey.workspace?.id
                            onInvoked: root.adapter.focusWorkspaceOn(root.outputName, workspaceKey.number)
                        }
                    }
                }
            }
        }
    }

    Plate {
        id: clockIsland
        x: root.width * 0.33
        width: root.width * 0.128
        border.color: clockInput.hovered ? root.theme.accentGold : root.theme.workspaceGlassBorder
        UI.PillInput {
            id: clockInput
            controlHost: root
            enabled: !root.calendarBlocked
            objectName: "calendar"
            name: Lang.t("日付") + " " + clockLabel.text
            onInvoked: root.calendarRequested()
        }

        Label {
            id: clockLabel
            anchors.fill: parent
            text: root.now.toLocaleString(root.clockLocale, Lang.t("hh:mm M月d日(ddd)"))
            font.pixelSize: Math.round(root.unit * 0.375)
            fontSizeMode: Text.HorizontalFit
            minimumPixelSize: Math.round(root.unit * 0.30)
            leftPadding: root.unit * 0.18
            rightPadding: leftPadding
        }
    }

    component Status: Label {
        id: pill
        required property string action
        required property string label
        required property var icon
        property color tint: root.theme.textPrimary
        property var badge
        property var identity: null
        property bool available: true
        property var activate: () => root.sectionRequested(action)
        color: statusInput.hovered ? root.theme.accentInfo : tint
        opacity: statusInput.enabled ? 1 : 0.7
        UI.PillInput {
            id: statusInput
            controlHost: root
            enabled: pill.available
            objectName: pill.action
            name: pill.label + " " + pill.text
            identity: pill.identity
            onInvoked: pill.activate()
        }
        height: root.unit * 0.68
        leftPadding: rightPadding + root.iconSize + root.iconGap
        rightPadding: root.unit * 0.12
        fontSizeMode: Text.HorizontalFit
        minimumPixelSize: Math.round(root.unit * 0.28)
        elide: Text.ElideRight
        Image {
            x: (pill.width - pill.contentWidth - width - root.iconGap) / 2
            anchors.verticalCenter: parent.verticalCenter
            width: root.iconSize
            height: width
            sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
            fillMode: Image.PreserveAspectFit
            source: pill.icon || ""
            Image {
                anchors.right: parent.right
                anchors.bottom: parent.bottom
                width: parent.width * 0.57
                height: width
                source: pill.badge || ""
                sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
            }
        }
        Rectangle {
            height: parent.height
            width: Math.max(1, root.unit * 0.015)
            color: Qt.alpha(root.theme.accentInfo, 0.2)
        }
    }

    component Action: Rectangle {
        required property string label
        required property var icon
        signal invoked()
        width: root.unit * 0.76
        height: root.unit * 0.68
        radius: height / 2
        border.color: hover.hovered ? root.theme.lightSelectBarMid : root.theme.accentInfo
        gradient: Gradient {
            GradientStop { position: 0; color: hover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassTop }
            GradientStop { position: 1; color: root.theme.surface1 }
        }
        UI.PillInput {
            id: hover
            controlHost: root
            name: parent.label
            objectName: parent.label
            onInvoked: parent.invoked()
        }
        Image {
            id: mark
            anchors.centerIn: parent
            width: root.iconSize
            height: width
            sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
            fillMode: Image.PreserveAspectFit
            source: parent.icon || ""
        }
        Label {
            anchors.centerIn: parent
            visible: mark.status !== Image.Ready
            text: parent.label[0]
        }
    }

    Plate {
        anchors.right: parent.right
        width: status.width + root.unit * 0.65
        Row {
            id: status
            anchors.centerIn: parent
            Status {
                action: "Network"
                label: Lang.t("通信") + (root.metrics.interfaceName ? " " + root.metrics.networkLabel : "")
                width: root.unit * 2.82
                icon: root.icons.network
                text: root.metrics.interfaceName || root.metrics.networkLabel || "—"
            }
            Status {
                action: "Bluetooth"
                label: "Bluetooth"
                width: root.unit * 2.81
                icon: (root.metrics.bluetoothChanging ? root.icons.search : root.icons.bluetooth)
                text: root.metrics.bluetoothStatus || "—"
            }
            Status {
                action: "Volume"
                label: Lang.t("音量") + (root.audio?.muted ? " " + Lang.t("消音中") : "")
                width: root.unit * 2.41
                icon: root.icons.note
                badge: root.audio?.muted ? root.icons.cross : null
                tint: root.audio?.muted ? root.theme.accentMutedGold : root.theme.textPrimary
                identity: root.audio
                available: !!root.audio
                text: root.audio ? Math.round(root.audio.volume * 100) + "%" : "—"
                activate: () => { root.audio.muted = !root.audio.muted }
                Keys.onUpPressed: event => { if (!event.isAutoRepeat) root.changeVolume(1) }
                Keys.onDownPressed: event => { if (!event.isAutoRepeat) root.changeVolume(-1) }
                WheelHandler {
                    property var sink
                    acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
                    onActiveChanged: sink = active ? root.audio : null
                    onWheel: event => {
                        if (sink === root.audio) root.scrollVolume(event.angleDelta.y, event.pixelDelta.y)
                    }
                }
            }
            Status {
                action: "Power"
                label: root.metrics.powerSource || Lang.t("電源")
                width: root.unit * 2.14
                icon: (root.metrics.usingBattery ? root.icons.item : root.icons.power)
                text: root.metrics.battery < 0 ? "—" : Math.round(root.metrics.battery * 100) + "%"
            }
            Status {
                action: "Drive Forms"
                label: Lang.t("作業形態")
                width: root.unit * 3.46
                icon: root.icons.drive
                text: root.driveForm
                tint: root.theme.accentGold
            }
            Row {
                spacing: root.unit * 0.25
                Action {
                    label: Lang.t("窓を表示")
                    icon: root.icons.overview
                    onInvoked: root.overviewRequested()
                }
                Action {
                    label: Lang.t("指令")
                    icon: root.icons.command
                    onInvoked: root.commandRequested()
                }
                Action {
                    label: Lang.t("一時停止")
                    icon: root.icons.pause
                    onInvoked: root.pauseRequested()
                }
            }
        }
    }
}
