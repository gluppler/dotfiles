import QtQuick
import "." as UI

Item {
    id: root
    required property var theme
    required property Component gauges
    required property var metrics
    required property bool reducedMotion
    property int sections: UI.DashboardState.All
    property real availableHeight: width * 1398 / 447
    readonly property real unit: Math.max(1 / 16, Math.min(width / 447, availableHeight / 1398))
    readonly property bool media: !!(sections & UI.DashboardState.Media)
    readonly property bool meters: !!(sections & UI.DashboardState.Gauges)
    readonly property bool cards: !!(sections & ~(UI.DashboardState.Media | UI.DashboardState.Gauges))
    readonly property bool full: sections === UI.DashboardState.All
    implicitHeight: full ? availableHeight : (cards ? stack.y + stack.implicitHeight : inset)
        + (media || meters ? hud.height + (cards ? 11 * unit : 0) : 0) + inset
    readonly property real inset: 20 * unit
    readonly property color track: Qt.alpha(theme.lightSelectBarMid, 0.19)

    function percent(value) {
        return value < 0 ? "—" : Math.round(value * 100) + "%"
    }

    function speed(rate) {
        if (rate < 0) return "—"
        return rate < 1024 ? Math.round(rate) + " KiB/s" : (rate / 1024).toFixed(1) + " MiB/s"
    }

    component Label: Text {
        font.family: root.theme.fontData
        font.pixelSize: Math.round(25.5 * root.unit)
        color: root.theme.lightDescStrip
        verticalAlignment: Text.AlignVCenter
        textFormat: Text.PlainText
        elide: Text.ElideRight
        height: root.unit * 36
    }

    component Card: Rectangle {
        width: root.width - 2 * root.inset
        radius: 23 * root.unit
        color: root.full ? root.theme.workspaceCardFill : Qt.alpha(root.theme.workspaceRailMiddle, 0.73)
        border.color: Qt.alpha(root.theme.accentInfo, 0.28)
    }

    component Heading: Label {
        x: root.inset
        y: root.unit * 17
        font.pixelSize: Math.round(24 * root.unit)
        color: root.theme.lightWatermark
        font.bold: true
    }

    component Reading: Item {
        required property string label
        required property string value
        x: root.inset
        width: parent.width - 2 * root.inset
        height: 36 * root.unit

        Label {
            width: parent.width - number.width - root.unit * 10
            text: parent.label
            fontSizeMode: Text.HorizontalFit
            minimumPixelSize: Math.round(18 * root.unit)
        }

        Label {
            id: number
            anchors.right: parent.right
            width: Math.min(implicitWidth, parent.width * 0.49)
            horizontalAlignment: Text.AlignRight
            fontSizeMode: Text.HorizontalFit
            minimumPixelSize: Math.round(16 * root.unit)
            color: root.theme.lightCanvas
            font.bold: true
            text: parent.value
        }
    }

    component MeterReading: Reading {
        required property real fraction
        property alias meterVisible: meterTrack.visible

        Rectangle {
            id: meterTrack
            y: 41 * root.unit
            width: parent.width
            height: 9 * root.unit
            radius: height / 2
            color: root.track
            Rectangle {
                height: parent.height
                radius: height / 2
                width: meterTrack.visible
                    ? Math.round(parent.width * Math.max(0, Math.min(1, meterTrack.parent.fraction))) : 0
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: root.theme.gaugeMpCobalt }
                    GradientStop { position: 1; color: Qt.lighter(root.theme.accentInfo, 1.13) }
                }
                Behavior on width {
                    enabled: meterTrack.visible && !root.reducedMotion
                    NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
                }
            }
        }
    }

    Rectangle {
        anchors.fill: parent
        radius: root.unit * 37
        visible: root.full
        opacity: 0.84
        border.color: root.theme.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: root.theme.workspaceRailTop }
            GradientStop { position: 0.52; color: root.theme.workspaceRailMiddle }
            GradientStop { position: 1; color: root.theme.workspaceRailBottom }
        }

        Image {
            anchors.fill: parent
            anchors.margins: root.unit * 12
            source: visible ? root.theme.workspaceGrain : ""
            fillMode: Image.Tile
            opacity: 0.065
        }
    }

    Column {
        id: stack
        visible: root.cards
        x: root.inset
        y: root.unit * 22
        spacing: 11 * root.unit

        Label {
            visible: root.full
            x: 8 * root.unit
            text: Lang.t("稼働状況")
            height: 32 * root.unit
            font.pixelSize: Math.round(18 * root.unit)
            color: root.theme.lightCanvas
        }

        Card {
            visible: !!(root.sections & UI.DashboardState.Cpu)
            height: 210 * root.unit
            Heading { text: Lang.t("処理装置") }

            Canvas {
                id: dial
                x: root.inset
                y: 63 * root.unit
                width: 99 * root.unit
                height: width
                readonly property int load: Math.round(root.metrics.cpu * 100)
                onVisibleChanged: if (visible) requestPaint()
                onLoadChanged: if (visible) requestPaint()
                onPaint: {
                    if (!visible || width <= 0) return
                    const ctx = getContext("2d")
                    ctx.reset()
                    const mid = width / 2
                    ctx.lineWidth = width * 0.11
                    ctx.strokeStyle = root.track
                    ctx.beginPath()
                    ctx.arc(mid, mid, mid * 0.88, 0, 2 * Math.PI)
                    ctx.stroke()
                    if (load <= 0) return
                    ctx.strokeStyle = Qt.lighter(root.theme.accentInfo, 1.13)
                    ctx.beginPath()
                    ctx.arc(mid, mid, mid * 0.88, -Math.PI / 2, Math.PI * (load / 50 - 0.5))
                    ctx.stroke()
                }
                Label {
                    anchors.centerIn: parent
                    font.pixelSize: Math.round(18 * root.unit)
                    color: root.theme.lightCanvas
                    text: root.percent(root.metrics.cpu)
                }
            }
            Column {
                x: dial.x + dial.width + root.unit * 16
                anchors.verticalCenter: dial.verticalCenter
                width: parent.width - x - root.inset
                spacing: 9 * root.unit
                Label {
                    width: parent.width
                    text: root.metrics.cpuModel || "CPU"
                    height: 78 * root.unit
                    wrapMode: Text.Wrap
                    fontSizeMode: Text.Fit
                    minimumPixelSize: Math.round(18 * root.unit)
                }
                Label { text: Lang.t("全核負荷") }
            }
        }

        Card {
            visible: !!(root.sections & UI.DashboardState.Memory)
            height: 189 * root.unit
            Heading { text: Lang.t("記憶・保存") }
            MeterReading {
                y: 63 * root.unit
                label: Lang.t("空き容量")
                value: root.metrics.availableGiB < 0 ? "—" : root.metrics.availableGiB.toFixed(1) + " GiB"
                fraction: root.metrics.memoryRatio
            }
            MeterReading {
                y: 124 * root.unit
                label: root.metrics.fileSystem === "btrfs" ? "Btrfs" : root.metrics.fileSystem || Lang.t("保存領域")
                value: root.metrics.diskUsed < 0 ? "—" : Lang.t("使用") + root.percent(root.metrics.diskUsed)
                fraction: root.metrics.diskUsed
            }
        }

        Card {
            visible: !!(root.sections & UI.DashboardState.Gpu)
            height: 173 * root.unit
            Heading { text: root.metrics.gpuPath ? Lang.t("描画 · 実測値") : Lang.t("描画") }
            MeterReading {
                y: 63 * root.unit
                label: root.metrics.gpu || Lang.t("描画装置")
                value: root.metrics.gpuReading
                meterVisible: root.metrics.gpuRatio >= 0
                fraction: root.metrics.gpuRatio
            }
        }

        Card {
            visible: !!(root.sections & UI.DashboardState.Network)
            height: 162 * root.unit
            Heading { text: Lang.t("通信") }
            Reading {
                y: 63 * root.unit
                label: root.metrics.networkType === "wireless" ? Lang.t("無線") : root.metrics.interfaceName || Lang.t("回線")
                value: root.metrics.interfaceName ? Lang.t("接続済") : root.metrics.networkLabel || "—"
            }
            Reading {
                y: 108 * root.unit
                label: Lang.t("受信 ") + root.speed(root.metrics.rxKiBps)
                value: Lang.t("送信 ") + root.speed(root.metrics.txKiBps)
            }
        }

        Card {
            visible: !!(root.sections & UI.DashboardState.Power)
            height: 128 * root.unit
            Heading { text: Lang.t("電源") }
            MeterReading {
                y: 63 * root.unit
                label: root.metrics.powerSource || Lang.t("電源状態")
                value: root.percent(root.metrics.battery)
                fraction: root.metrics.battery
            }
        }
    }

    Card {
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: root.inset
        id: hud
        visible: root.meters || root.media
        height: (root.meters ? (root.media ? 357 : 273) : 118) * root.unit
        Loader {
            active: hud.visible
            anchors.fill: parent
            anchors.margins: root.inset
            anchors.topMargin: root.unit * 14
            anchors.bottomMargin: anchors.topMargin
            sourceComponent: root.gauges
        }
    }
}
