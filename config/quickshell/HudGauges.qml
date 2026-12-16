import QtQuick

Item {
    id: root
    required property var theme
    required property var adapter
    required property var metrics
    required property var mediaPlayer
    property var soundCue: null
    required property int workspaceIndex
    property string driveForm: Lang.t("基本")
    property bool dnd: false
    property bool reducedMotion: false
    readonly property real designScale: Math.min(width / 360, height / 320)
    readonly property real hpRatio: metrics.battery
    readonly property real mpRatio: metrics.memoryRatio
    readonly property bool lowMp: mpRatio >= 0 && mpRatio < 0.15
    readonly property real focusRatio: metrics.cpu
    readonly property bool lowHp: hpRatio >= 0 && hpRatio < 0.2
    readonly property bool locked: !!adapter?.lockOnTargetId
    readonly property string track: [mediaPlayer?.trackTitle, mediaPlayer?.trackArtist].filter(Boolean).join(" · ")
    property real animatedHp: hpRatio
    property real hpTrail: hpRatio
    property real animatedMp: Math.max(0, Math.round(mpRatio * 200) / 200)
    property real animatedFocus: Math.max(0, Math.round(focusRatio * 100) / 100)
    property real pulse: 0

    Behavior on animatedHp {
        enabled: root.visible && !root.reducedMotion
        NumberAnimation { duration: 200; easing.type: Easing.OutCubic }
    }
    Behavior on hpTrail {
        SequentialAnimation {
            PauseAnimation { duration: root.reducedMotion ? 0 : 450 }
            NumberAnimation { duration: root.reducedMotion ? 0 : 600; easing.type: Easing.InOutCubic }
        }
        enabled: root.visible
    }
    Behavior on animatedMp {
        enabled: root.visible && !root.reducedMotion
        NumberAnimation { duration: 420; easing.type: Easing.OutCubic }
    }
    Behavior on animatedFocus {
        enabled: root.visible && !root.reducedMotion
        NumberAnimation { duration: 420; easing.type: Easing.OutCubic }
    }
    SequentialAnimation {
        running: root.visible && root.lowHp && !root.reducedMotion
        onRunningChanged: if (!running) root.pulse = 0
        NumberAnimation { target: root; property: "pulse"; to: 1; duration: 260 }
        NumberAnimation { target: root; property: "pulse"; to: 0; duration: 480 }
    }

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

    Label {
        id: nowPlayingLabel
        text: Lang.t("試聴")
        font.pixelSize: Math.round(root.designScale * 16)
    }
    Label {
        anchors.left: nowPlayingLabel.right
        anchors.leftMargin: Math.round(root.designScale * 12)
        anchors.right: parent.right
        horizontalAlignment: Text.AlignRight
        font.pixelSize: Math.round(root.designScale * 16)
        text: root.track || root.mediaPlayer?.identity || Lang.t("音源なし")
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

            const hpClamp = Math.max(0, root.animatedHp)
            const trailClamp = Math.max(0, root.hpTrail)
            strokeHp(1, trackColor)
            if (root.hpRatio >= 0) {
                if (trailClamp > hpClamp) strokeHp(trailClamp, pal.stateDanger)
                ctx.globalAlpha = 1 - root.pulse * 0.35
                strokeHp(hpClamp, root.lowHp ? pal.stateDanger : pal.gaugeHpEmerald)
                ctx.globalAlpha = 1
            }
            ctx.lineWidth = 7
            ctx.strokeStyle = trackColor
            ctx.beginPath()
            ctx.moveTo(255, 65)
            ctx.lineTo(77, 65)
            ctx.stroke()
            if (root.animatedMp > 0) {
                ctx.strokeStyle = root.lowMp ? pal.accentGold : pal.gaugeMpCobalt
                ctx.beginPath()
                ctx.moveTo(255, 65)
                ctx.lineTo(255 - 178 * root.animatedMp, 65)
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
            if (root.animatedFocus > 0) {
                ctx.lineWidth = 3.5
                ctx.strokeStyle = root.locked ? pal.gaugeDriveCyan : pal.accentGold
                ctx.beginPath()
                ctx.arc(300, 0, 50, -Math.PI / 2, (root.animatedFocus * 2 - 0.5) * Math.PI)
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
        visible: root.locked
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
        Entry { label: "HP"; value: root.hpRatio < 0 ? root.metrics.powerSource || "—" : Math.round(root.hpRatio * 100) + Lang.t("% · 電池") }
        Entry { label: "MP"; value: root.metrics.availableGiB < 0 ? "—" : root.metrics.availableGiB.toFixed(1) + Lang.t(" GiB 空き") }
        Entry { label: Lang.t("集中"); value: root.focusRatio < 0 ? "—" : Math.round(root.focusRatio * 100) + "% CPU" }
        Entry {
            label: Lang.t("形態")
            value: root.driveForm
            Accessible.name: Lang.t("世界 ") + root.workspaceIndex + Lang.t(" · 形態 ") + value
        }
    }

    Rectangle {
        y: root.designScale * 261
        width: parent.width
        height: root.designScale * 9
        radius: height / 2
        color: root.theme.workspaceRailBottom
        Rectangle {
            width: parent.width * (root.mediaPlayer?.positionSupported && root.mediaPlayer.lengthSupported && root.mediaPlayer.length > 0
                ? Math.min(1, Math.max(0, root.mediaPlayer.position / root.mediaPlayer.length)) : 0)
            height: parent.height
            radius: parent.radius
            color: root.theme.accentInfo
        }
    }

    component Control: Rectangle {
        required property string glyph
        required property string action
        signal invoked()
        width: 65 * root.designScale
        height: 36 * root.designScale
        radius: height / 2
        opacity: enabled ? 1 : 0.65
        border.color: hover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassBorder
        gradient: Gradient {
            GradientStop { position: 0; color: hover.hovered ? root.theme.border : root.theme.surface3 }
            GradientStop { position: 1; color: root.theme.surface1 }
        }
        Accessible.role: Accessible.Button
        Accessible.name: action
        function activate() {
            if (!enabled) return
            root.soundCue?.play("button-pressed", true)
            invoked()
        }
        Accessible.onPressAction: activate()
        Label { anchors.centerIn: parent; text: parent.glyph }
        HoverHandler {
            id: hover
            onHoveredChanged: if (hovered && parent.enabled) root.soundCue?.hover(hover)
        }
        TapHandler { onTapped: parent.activate() }
    }

    Row {
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 2 * root.designScale
        spacing: root.designScale * 8
        Control {
            glyph: "‹"
            action: Lang.t("前の音源")
            enabled: !!root.mediaPlayer?.canGoPrevious
            onInvoked: root.metrics.media("previous")
        }
        Control {
            glyph: root.mediaPlayer?.isPlaying ? Lang.t("止") : Lang.t("再")
            action: root.mediaPlayer?.isPlaying ? Lang.t("一時停止") : Lang.t("再生")
            enabled: !!root.mediaPlayer?.canTogglePlaying
            onInvoked: root.metrics.media("toggle")
        }
        Control {
            glyph: "›"
            action: Lang.t("次の音源")
            enabled: !!root.mediaPlayer?.canGoNext
            onInvoked: root.metrics.media("next")
        }
    }
}
