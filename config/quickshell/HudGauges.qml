import QtQuick
import "." as UI

Item {
    id: root
    required property var theme
    required property var adapter
    required property var metrics
    required property var mediaPlayer
    required property var soundCue
    required property int workspaceIndex
    property string driveForm: Lang.t("基本")
    property bool dnd: false
    property bool reducedMotion: false
    property bool showMedia: true
    property bool showGauges: true
    property bool showPlaybackArt: false
    readonly property int designHeight: showGauges ? (showMedia ? 320 : 240) : (showMedia ? (showPlaybackArt ? 120 : 92) : 0)
    readonly property real designScale: designHeight > 0 ? Math.max(1 / 16, Math.min(width / 360, height / designHeight)) : 0
    implicitHeight: width * designHeight / 360

    component Label: Text {
        height: root.designScale * 24
        font.family: root.theme.fontData
        font.pixelSize: Math.round(root.designScale * 18)
        color: root.theme.textPrimary
        verticalAlignment: Text.AlignVCenter
        textFormat: Text.PlainText
        elide: Text.ElideRight
    }

    component Entry: Item {
        required property string label
        required property string value
        width: parent.width
        height: 23 * root.designScale
        Label { text: parent.label }
        Label {
            anchors.right: parent.right
            width: parent.width * 0.78
            horizontalAlignment: Text.AlignRight
            text: parent.value
            font.bold: true
            color: root.theme.textHighlight
        }
    }

    component Control: Rectangle {
        id: control
        required property string glyph
        required property string action
        signal invoked()
        width: 65 * root.designScale
        height: 36 * root.designScale
        radius: height / 2
        opacity: enabled ? 1 : 0.65
        border.color: input.hovered ? root.theme.accentInfo : root.theme.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: input.hovered ? root.theme.border : root.theme.surface3 }
            GradientStop { position: 1; color: root.theme.surface1 }
        }
        Label { anchors.centerIn: parent; text: parent.glyph }
        UI.PillInput {
            id: input
            name: control.action
            identity: root.mediaPlayer
            controlHost: root
            onInvoked: control.invoked()
        }
    }

    Loader {
        active: root.showMedia
        anchors.fill: parent
        sourceComponent: Item {
            Label {
                id: nowPlayingLabel
                visible: root.showGauges
                text: Lang.t("試聴")
                font.pixelSize: Math.round(root.designScale * 16)
            }
            component TrackLabel: Label {
                height: Math.max(implicitHeight, 24 * root.designScale)
                maximumLineCount: 1
            }
            TrackLabel {
                id: trackTitle
                visible: !root.showPlaybackArt
                anchors.left: root.showGauges ? nowPlayingLabel.right : parent.left
                anchors.leftMargin: root.showGauges ? Math.round(root.designScale * 12) : 0
                anchors.right: parent.right
                horizontalAlignment: root.showGauges ? Text.AlignRight : Text.AlignLeft
                font.pixelSize: Math.round(root.designScale * (root.showGauges ? 16 : 18))
                text: [root.mediaPlayer?.trackTitle, root.showGauges && root.mediaPlayer?.trackArtist]
                    .filter(Boolean).join(" · ") || root.mediaPlayer?.identity || Lang.t("音源なし")
            }
            TrackLabel {
                width: parent.width
                anchors.top: trackTitle.bottom
                font.pixelSize: Math.round(root.designScale * 16)
                color: root.theme.textMuted
                text: root.mediaPlayer?.trackArtist || ""
                visible: !root.showGauges && !root.showPlaybackArt && !!text
            }

            Rectangle {
                visible: root.showGauges
                y: root.designScale * 261
                width: parent.width
                height: root.designScale * 9
                radius: height / 2
                color: root.theme.workspaceRailBottom
                Rectangle {
                    width: parent.width * (parent.visible && root.mediaPlayer?.positionSupported
                        && root.mediaPlayer.lengthSupported && root.mediaPlayer.length > 0
                        ? Math.min(1, Math.max(0, root.mediaPlayer.position / root.mediaPlayer.length)) : 0)
                    height: parent.height
                    radius: parent.radius
                    color: root.theme.accentInfo
                }
            }

            Loader {
                active: root.showPlaybackArt && root.visible
                anchors.horizontalCenter: parent.horizontalCenter
                width: parent.width
                height: root.designHeight * root.designScale
                sourceComponent: UI.PlaybackArt {
                    unit: root.designScale
                    theme: root.theme
                    player: root.mediaPlayer
                    reducedMotion: root.reducedMotion
                    spectrum: root.metrics?.spectrum ?? []
                }
            }

            Row {
                anchors.horizontalCenter: parent.horizontalCenter
                anchors.horizontalCenterOffset: root.showPlaybackArt ? 64 * root.designScale : 0
                anchors.bottom: parent.bottom
                anchors.bottomMargin: 2 * root.designScale
                spacing: root.designScale * 8
                Control {
                    glyph: "‹"
                    action: Lang.t("前の音源")
                    enabled: !!root.mediaPlayer?.canGoPrevious
                    onInvoked: root.metrics?.media("previous")
                }
                Control {
                    glyph: root.mediaPlayer?.isPlaying ? Lang.t("止") : Lang.t("再")
                    action: root.mediaPlayer?.isPlaying ? Lang.t("一時停止") : Lang.t("再生")
                    enabled: !!root.mediaPlayer?.canTogglePlaying
                    onInvoked: root.metrics?.media("toggle")
                }
                Control {
                    glyph: "›"
                    action: Lang.t("次の音源")
                    enabled: !!root.mediaPlayer?.canGoNext
                    onInvoked: root.metrics?.media("next")
                }
            }
        }
    }

    Loader {
        active: root.showGauges
        y: root.showMedia ? 0 : -20 * root.designScale
        width: parent.width
        height: parent.height
        sourceComponent: Item {
            id: gauges
            readonly property var theme: root.theme
            readonly property real hpRatio: root.metrics?.battery ?? -1
            readonly property real mpRatio: root.metrics?.memoryRatio ?? -1
            readonly property bool lowMp: mpRatio >= 0 && mpRatio < 0.15
            readonly property real focusRatio: root.metrics?.cpu ?? -1
            readonly property bool lowHp: hpRatio >= 0 && hpRatio < 0.2
            readonly property bool locked: !!root.adapter?.lockOnTargetId
            readonly property bool animate: visible && !root.reducedMotion && !!root.metrics?.unlocked
            readonly property real mpTarget: Math.max(0, Math.round(mpRatio * 200) / 200)
            readonly property real focusTarget: Math.max(0, Math.round(focusRatio * 100) / 100)
            property real animatedHp: hpRatio
            property real hpTrail: hpRatio
            property real animatedMp: mpTarget
            property real animatedFocus: focusTarget
            property real pulse: 0

            Behavior on animatedHp {
                enabled: gauges.animate
                onEnabledChanged: if (!enabled && animation?.running)
                    gauges.animatedHp = Qt.binding(() => gauges.hpRatio)
                NumberAnimation { duration: 200; easing.type: Easing.OutCubic }
            }
            Behavior on hpTrail {
                enabled: gauges.animate
                onEnabledChanged: if (!enabled && animation?.running)
                    gauges.hpTrail = Qt.binding(() => gauges.hpRatio)
                SequentialAnimation {
                    PauseAnimation { duration: 450 }
                    NumberAnimation { duration: 600; easing.type: Easing.InOutCubic }
                }
            }
            Behavior on animatedMp {
                enabled: gauges.animate
                onEnabledChanged: if (!enabled && animation?.running)
                    gauges.animatedMp = Qt.binding(() => gauges.mpTarget)
                SmoothedAnimation { duration: 420; velocity: 0.35 }
            }
            Behavior on animatedFocus {
                enabled: gauges.animate
                onEnabledChanged: if (!enabled && animation?.running)
                    gauges.animatedFocus = Qt.binding(() => gauges.focusTarget)
                SmoothedAnimation { duration: 420; velocity: 0.35 }
            }
            SequentialAnimation {
                running: gauges.animate && gauges.lowHp
                onRunningChanged: if (!running) gauges.pulse = 0
                NumberAnimation { target: gauges; property: "pulse"; to: 1; duration: 260 }
                NumberAnimation { target: gauges; property: "pulse"; to: 0; duration: 480 }
            }

            onAnimatedHpChanged: hudCanvas.requestPaint()
            onHpTrailChanged: hudCanvas.requestPaint()
            onAnimatedMpChanged: hudCanvas.requestPaint()
            onAnimatedFocusChanged: hudCanvas.requestPaint()
            onPulseChanged: hudCanvas.requestPaint()
            onThemeChanged: hudCanvas.requestPaint()
            onLowMpChanged: if (animatedMp > 0) hudCanvas.requestPaint()
            onLockedChanged: if (animatedFocus > 0) hudCanvas.requestPaint()

            Canvas {
                id: hudCanvas
                anchors.horizontalCenter: parent.horizontalCenter
                y: 20 * root.designScale
                width: 360 * root.designScale
                height: 140 * root.designScale
                onPaint: {
                    const ctx = getContext("2d")
                    const pal = root.theme
                    const trackColor = Qt.alpha(pal.lightCanvas, 0.11)
                    ctx.reset()
                    ctx.scale(root.designScale, root.designScale)
                    ctx.translate(0, 68)
                    ctx.lineCap = "round"

                    function strokeHp(fill, color) {
                        if (fill <= 0) return
                        const arc = Math.PI * 45
                        const length = fill * (arc + 240)
                        ctx.beginPath()
                        ctx.arc(300, 0, 60, -Math.PI / 2, -Math.PI / 2 - Math.min(arc, length) / 60, true)
                        if (length > arc) ctx.lineTo(257.57 - (length - arc), 42.43)
                        ctx.lineWidth = 11
                        ctx.strokeStyle = color
                        ctx.stroke()
                    }

                    const hpClamp = Math.max(0, gauges.animatedHp)
                    const trailClamp = Math.max(0, gauges.hpTrail)
                    strokeHp(1, trackColor)
                    if (gauges.hpRatio >= 0) {
                        if (trailClamp > hpClamp) strokeHp(trailClamp, pal.stateDanger)
                        ctx.globalAlpha = 1 - gauges.pulse * 0.35
                        strokeHp(hpClamp, gauges.lowHp ? pal.stateDanger : pal.gaugeHpEmerald)
                        ctx.globalAlpha = 1
                    }
                    ctx.lineWidth = 7
                    ctx.strokeStyle = trackColor
                    ctx.beginPath()
                    ctx.moveTo(255, 65)
                    ctx.lineTo(77, 65)
                    ctx.stroke()
                    if (gauges.animatedMp > 0) {
                        ctx.strokeStyle = gauges.lowMp ? pal.accentGold : pal.gaugeMpCobalt
                        ctx.beginPath()
                        ctx.moveTo(255, 65)
                        ctx.lineTo(255 - 178 * gauges.animatedMp, 65)
                        ctx.stroke()
                    }

                    const bevelGrad = ctx.createRadialGradient(291, -13, 0, 291, -13, 58)
                    bevelGrad.addColorStop(0, pal.lightCanvas)
                    bevelGrad.addColorStop(0.55, pal.lightDescStrip)
                    bevelGrad.addColorStop(1, pal.ansiBrightBlack)
                    ctx.strokeStyle = bevelGrad
                    ctx.fillStyle = pal.surface0
                    ctx.beginPath()
                    ctx.arc(300, 0, 41, 0, Math.PI * 2)
                    ctx.fill()
                    ctx.stroke()
                    if (gauges.animatedFocus > 0) {
                        ctx.lineWidth = 3.5
                        ctx.strokeStyle = gauges.locked ? pal.gaugeDriveCyan : pal.accentGold
                        ctx.beginPath()
                        ctx.arc(300, 0, 50, -Math.PI / 2, (gauges.animatedFocus * 2 - 0.5) * Math.PI)
                        ctx.stroke()
                    }
                }
                Image {
                    x: root.designScale * 281
                    y: root.designScale * 49
                    width: root.designScale * 38
                    sourceSize.width: Math.ceil(width * Screen.devicePixelRatio)
                    height: width
                    fillMode: Image.PreserveAspectFit
                    source: root.theme.workspaceEmblem
                }
            }

            Label {
                visible: gauges.locked
                y: 46 * root.designScale
                width: parent.width * 0.63
                fontSizeMode: Text.HorizontalFit
                minimumPixelSize: Math.round(root.designScale * 14)
                text: Lang.t("照準 ") + (root.adapter?.lockOnTarget?.app_id?.split(".").pop() || root.adapter?.lockOnTarget?.title || Lang.t("窓"))
                color: root.theme.lightCursorGlow
            }
            Label {
                visible: root.dnd
                y: 72 * root.designScale
                text: Lang.t("通知停止")
                color: root.theme.lightSelectBarMid
            }

            Column {
                y: root.designScale * 163
                width: parent.width
                Entry { label: "HP"; value: gauges.hpRatio < 0 ? root.metrics?.powerSource || "—" : Math.round(gauges.hpRatio * 100) + Lang.t("% · 電池") }
                Entry { label: "MP"; value: (root.metrics?.availableGiB ?? -1) < 0 ? "—" : root.metrics.availableGiB.toFixed(1) + Lang.t(" GiB 空き") }
                Entry { label: Lang.t("集中"); value: gauges.focusRatio < 0 ? "—" : Math.round(gauges.focusRatio * 100) + "% CPU" }
                Entry {
                    label: Lang.t("形態")
                    value: root.driveForm
                    Accessible.name: Lang.t("世界 ") + root.workspaceIndex + Lang.t(" · 形態 ") + value
                }
            }

        }
    }
}
