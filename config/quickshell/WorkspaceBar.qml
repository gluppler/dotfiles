import Quickshell
import Quickshell.Services.Pipewire
import QtQuick

Item {
    id: root
    required property var theme
    required property var adapter
    required property string outputName
    required property date now
    required property string driveForm
    required property bool reducedMotion
    required property var metrics
    required property var soundCue
    readonly property real clockCenter: clockIsland.x + clockIsland.width / 2
    readonly property var clockLocale: Qt.locale(Lang.code === "ja" ? "ja_JP" : "en_GB")
    signal calendarRequested()
    signal overviewRequested()
    signal commandRequested()
    signal pauseRequested()
    signal worldTravelRequested()
    readonly property real unit: height
    readonly property int activeIndex: adapter.activeWorkspaceOn(outputName)
    readonly property int firstIndex: activeIndex > 5 ? activeIndex - 2 : 1
    readonly property var audio: Pipewire.defaultAudioSink?.audio

    component Plate: Rectangle {
        height: root.unit
        radius: height / 2
        border.width: Math.max(1, height * 0.018)
        border.color: root.theme.workspaceGlassBorder
        Image {
            anchors.fill: parent
            anchors.leftMargin: root.unit * 0.32
            anchors.rightMargin: anchors.leftMargin
            anchors.topMargin: root.unit * 0.04
            anchors.bottomMargin: anchors.topMargin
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
        textFormat: Text.PlainText
        topPadding: root.unit * 0.05
    }

    Plate {
        width: root.width * 0.2843
        border.color: root.theme.accentMutedGold

        Image {
            anchors.left: parent.left
            anchors.leftMargin: root.unit * 0.33
            anchors.verticalCenter: parent.verticalCenter
            width: root.unit * 0.48
            sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
            height: width
            fillMode: Image.PreserveAspectFit
            source: root.theme.workspaceEmblem
        }

        Label {
            x: parent.width * 0.23
            height: parent.height
            text: Lang.t("世界")
            color: worldTriggerHover.hovered ? root.theme.accentGold : root.theme.textPrimary
        }

        Item {
            anchors { left: parent.left; top: parent.top; bottom: parent.bottom }
            width: parent.width * 0.43
            HoverHandler { id: worldTriggerHover }
            TapHandler { onTapped: root.worldTravelRequested() }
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
                        horizontalAlignment: Text.AlignHCenter
                        readonly property int number: root.firstIndex + index
                        color: selection.visible && Math.abs(selection.x - x) < width / 2
                            ? root.theme.lightCanvas : root.theme.lightDescStrip
                        font.bold: number === root.activeIndex
                        enabled: !!root.adapter.workspaceOn(root.outputName, number)
                        text: String(number).padStart(2, "0")
                        opacity: enabled ? 1 : 0.73
                        Accessible.role: Accessible.Button
                        Accessible.name: Lang.t("世界 ") + number

                        Accessible.onPressAction: if (enabled) root.adapter.focusWorkspaceOn(root.outputName, number)
                        TapHandler { onTapped: root.adapter.focusWorkspaceOn(root.outputName, workspaceKey.number) }
                    }
                }
            }
        }
    }

    Plate {
        id: clockIsland
        x: root.width * 0.33
        width: root.width * 0.128
        border.color: clockHover.hovered ? root.theme.accentGold : root.theme.workspaceGlassBorder
        Accessible.role: Accessible.Button
        Accessible.name: Lang.t("日付") + " " + clockLabel.text
        Accessible.onPressAction: root.calendarRequested()
        HoverHandler {
            id: clockHover
            onHoveredChanged: if (hovered) root.soundCue.play("menu-move")
        }
        TapHandler { onTapped: root.calendarRequested() }

        Label {
            id: clockLabel
            anchors.fill: parent
            horizontalAlignment: Text.AlignHCenter
            text: root.now.toLocaleString(root.clockLocale, Lang.t("hh:mm M月d日(ddd)"))
            font.pixelSize: Math.round(root.unit * 0.375)
            fontSizeMode: Text.HorizontalFit
            minimumPixelSize: Math.round(root.unit * 0.30)
            leftPadding: root.unit * 0.18
            rightPadding: leftPadding
        }
    }

    component Status: Label {
        height: root.unit * 0.68
        width: Math.min(implicitWidth, root.unit * 5.2)
        leftPadding: root.unit * 0.19
        rightPadding: leftPadding
        elide: Text.ElideRight
        fontSizeMode: Text.HorizontalFit
        minimumPixelSize: Math.round(root.unit * 0.28)
        Rectangle {
            height: parent.height
            width: Math.max(1, root.unit * 0.015)
            color: Qt.alpha(root.theme.accentInfo, 0.2)
        }
    }

    component Action: Rectangle {
        required property string label
        property url icon: ""
        signal invoked()
        width: root.unit * (icon.toString() ? 0.72 : 1.85)
        height: root.unit * 0.68
        radius: height / 2
        border.color: hover.hovered ? root.theme.lightSelectBarMid : root.theme.accentInfo
        gradient: Gradient {
            GradientStop { position: 0; color: hover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassTop }
            GradientStop { position: 1; color: root.theme.surface1 }
        }
        Accessible.role: Accessible.Button
        Accessible.name: label
        Accessible.onPressAction: invoked()
        HoverHandler { id: hover }
        TapHandler { onTapped: parent.invoked() }
        Image {
            id: mark
            anchors.centerIn: parent
            width: root.unit * 0.39
            sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
            height: width
            source: parent.icon
            fillMode: Image.PreserveAspectFit
        }
        Label {
            anchors.centerIn: parent
            visible: mark.status !== Image.Ready
            text: parent.icon.toString() ? parent.label[0] : parent.label
        }
    }

    Plate {
        anchors.right: parent.right
        width: status.width + root.unit * 0.65
        Row {
            id: status
            anchors.centerIn: parent
            Status { text: Lang.t("通信 ") + (root.metrics.interfaceName || root.metrics.networkLabel || "—") }
            Status { text: Lang.t("近接 ") + (root.metrics.bluetoothStatus || "—") }
            Status { text: Lang.t("音量 ") + (!root.audio ? "—" : root.audio.muted ? 0 : Math.round(root.audio.volume * 100)) }
            Status { text: Lang.t("残量 ") + (root.metrics.battery < 0 ? "—" : Math.round(root.metrics.battery * 100) + "%") }
            Status { text: root.driveForm; color: root.theme.accentGold; rightPadding: root.unit * 0.29 }
            Row {
                spacing: root.unit * 0.33
                Action {
                    label: Lang.t("窓を表示")
                    icon: root.theme.workspaceOverviewIcon || ""
                    onInvoked: root.overviewRequested()
                }
                Action {
                    label: Lang.t("指令")
                    icon: root.theme.workspaceCommandIcon || ""
                    onInvoked: root.commandRequested()
                }
                Action {
                    label: Lang.t("一時停止")
                    onInvoked: root.pauseRequested()
                }
            }
        }
    }
}
