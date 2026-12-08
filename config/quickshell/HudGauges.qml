import QtQuick
import Quickshell.Services.UPower
import Quickshell.Services.Pipewire

Item {
    id: root
    required property var palette
    required property var adapter
    required property int workspaceIndex
    property string driveForm: "ENGINEERING"
    property bool dnd: false
    property bool reducedMotion: false
    readonly property bool onBattery: UPower.displayDevice.ready && UPower.displayDevice.isLaptopBattery
    readonly property real hpRatio: onBattery ? UPower.displayDevice.percentage : 1.0
    readonly property var audioSink: Pipewire.defaultAudioSink
    readonly property bool audioMuted: audioSink && audioSink.audio ? audioSink.audio.muted : false
    readonly property real mpRatio: audioSink && audioSink.audio ? (audioMuted ? 0.0 : Math.min(1.0, audioSink.audio.volume)) : 0.85
    property real driveLoad: adapter ? adapter.driveGauge : 0.0
    readonly property string lockedId: adapter && adapter.lockOnTargetId ? adapter.lockOnTargetId : ""
    readonly property bool lowHp: onBattery && hpRatio < 0.2
    property real animatedHp: hpRatio
    property real hpTrail: hpRatio
    property real animatedMp: mpRatio
    property real animatedDrive: driveLoad
    property real pulse: 0
    property real flash: 0

    Behavior on animatedHp {
        NumberAnimation { duration: root.reducedMotion ? 0 : 200; easing.type: Easing.OutCubic }
    }
    Behavior on hpTrail {
        SequentialAnimation {
            PauseAnimation { duration: root.reducedMotion ? 0 : 450 }
            NumberAnimation { duration: root.reducedMotion ? 0 : 600; easing.type: Easing.InOutCubic }
        }
    }
    Behavior on animatedMp {
        NumberAnimation { duration: root.reducedMotion ? 0 : 420; easing.type: Easing.OutCubic }
    }
    Behavior on animatedDrive {
        NumberAnimation { duration: root.reducedMotion ? 0 : 420; easing.type: Easing.OutCubic }
    }

    SequentialAnimation {
        loops: Animation.Infinite
        running: root.visible && root.lowHp && !root.reducedMotion
        onRunningChanged: if (!running) root.pulse = 0
        NumberAnimation { target: root; property: "pulse"; to: 1; duration: 1300; easing.type: Easing.InOutSine }
        NumberAnimation { target: root; property: "pulse"; to: 0; duration: 1300; easing.type: Easing.InOutSine }
    }

    SequentialAnimation {
        id: formFlash
        NumberAnimation { target: root; property: "flash"; to: 1; duration: 120; easing.type: Easing.OutCubic }
        NumberAnimation { target: root; property: "flash"; to: 0; duration: 480; easing.type: Easing.InCubic }
    }

    PwObjectTracker {
        objects: [ Pipewire.defaultAudioSink ]
    }

    readonly property real designScale: width / 360

    onAnimatedHpChanged: hudCanvas.requestPaint()
    onHpTrailChanged: hudCanvas.requestPaint()
    onAnimatedMpChanged: hudCanvas.requestPaint()
    onAnimatedDriveChanged: hudCanvas.requestPaint()
    onPulseChanged: hudCanvas.requestPaint()
    onFlashChanged: hudCanvas.requestPaint()
    onDriveFormChanged: {
        if (!reducedMotion) formFlash.restart()
        hudCanvas.requestPaint()
    }
    onLockedIdChanged: hudCanvas.requestPaint()
    onAudioMutedChanged: hudCanvas.requestPaint()
    onDndChanged: hudCanvas.requestPaint()
    onPaletteChanged: hudCanvas.requestPaint()

    Canvas {
        id: hudCanvas
        anchors.fill: parent
        Component.onCompleted: requestPaint()
        onWidthChanged: requestPaint()
        onHeightChanged: requestPaint()
        onPaint: {
            var ctx = getContext("2d")
            ctx.setTransform(1, 0, 0, 1, 0, 0)
            ctx.clearRect(0, 0, width, height)
            ctx.scale(root.designScale, root.designScale)
            var pal = root.palette
            if (!pal || !pal.surface1) return

            var cx = 294
            var cy = 74
            var ringR = 50
            var ringY = cy + ringR
            var tailLeft = 40
            var totalHpLen = (cx - tailLeft) + Math.PI * ringR
            var hpClamp = Math.min(1.0, Math.max(0.0, root.animatedHp))
            var trailClamp = Math.min(1.0, Math.max(0.0, root.hpTrail))
            var mpClamp = Math.min(1.0, Math.max(0.0, root.animatedMp))
            var drClamp = Math.min(1.0, Math.max(0.0, root.animatedDrive))

            var bevelGrad = ctx.createLinearGradient(0, cy - ringR - 10, 0, ringY + 12)
            bevelGrad.addColorStop(0.0, pal.lightCanvas)
            bevelGrad.addColorStop(0.5, pal.lightTextMuted)
            bevelGrad.addColorStop(1.0, pal.border)

            ctx.lineCap = "round"

            ctx.lineWidth = 20
            ctx.strokeStyle = pal.surface0
            ctx.beginPath()
            ctx.moveTo(tailLeft, ringY)
            ctx.lineTo(cx, ringY)
            ctx.arc(cx, cy, ringR, Math.PI * 0.5, -Math.PI * 0.5, true)
            ctx.stroke()

            ctx.lineWidth = 17
            ctx.strokeStyle = bevelGrad
            ctx.beginPath()
            ctx.moveTo(tailLeft, ringY)
            ctx.lineTo(cx, ringY)
            ctx.arc(cx, cy, ringR, Math.PI * 0.5, -Math.PI * 0.5, true)
            ctx.stroke()

            ctx.lineWidth = 12
            ctx.strokeStyle = pal.surface2
            ctx.beginPath()
            ctx.moveTo(tailLeft, ringY)
            ctx.lineTo(cx, ringY)
            ctx.arc(cx, cy, ringR, Math.PI * 0.5, -Math.PI * 0.5, true)
            ctx.stroke()

            var arcLen = Math.PI * ringR
            function strokeHp(fillLen) {
                ctx.beginPath()
                if (fillLen <= arcLen) {
                    ctx.arc(cx, cy, ringR, -Math.PI * 0.5, -Math.PI * 0.5 + Math.PI * fillLen / arcLen, false)
                } else {
                    ctx.moveTo(cx - (fillLen - arcLen), ringY)
                    ctx.lineTo(cx, ringY)
                    ctx.arc(cx, cy, ringR, Math.PI * 0.5, -Math.PI * 0.5, true)
                }
                ctx.stroke()
            }
            ctx.lineWidth = 11
            if (trailClamp > hpClamp) {
                ctx.strokeStyle = pal.stateDanger
                strokeHp(Math.max(16, totalHpLen * trailClamp))
            }
            ctx.globalAlpha = 1.0 - 0.35 * root.pulse
            ctx.strokeStyle = (root.onBattery && hpClamp < 0.2) ? pal.stateDanger : pal.gaugeHpEmerald
            strokeHp(Math.max(16, totalHpLen * hpClamp))
            ctx.globalAlpha = 1.0

            var mpLeft = 46
            var mpRight = 248
            var mpY = 146
            ctx.lineWidth = 14
            ctx.strokeStyle = pal.surface0
            ctx.beginPath()
            ctx.moveTo(mpLeft, mpY)
            ctx.lineTo(mpRight, mpY)
            ctx.stroke()

            ctx.lineWidth = 11
            ctx.strokeStyle = bevelGrad
            ctx.beginPath()
            ctx.moveTo(mpLeft, mpY)
            ctx.lineTo(mpRight, mpY)
            ctx.stroke()

            ctx.lineWidth = 8
            ctx.strokeStyle = pal.surface2
            ctx.beginPath()
            ctx.moveTo(mpLeft, mpY)
            ctx.lineTo(mpRight, mpY)
            ctx.stroke()

            ctx.lineWidth = 7
            ctx.strokeStyle = root.audioMuted ? pal.textMuted : pal.gaugeMpCobalt
            ctx.beginPath()
            ctx.moveTo(mpLeft + 2, mpY)
            ctx.lineTo(mpLeft + 2 + (mpRight - mpLeft - 4) * Math.max(0.04, mpClamp), mpY)
            ctx.stroke()

            var drStart = -Math.PI * 0.62
            var drEnd = -Math.PI * 0.14
            ctx.lineWidth = 9
            ctx.strokeStyle = bevelGrad
            ctx.beginPath()
            ctx.arc(cx, cy, 66, drStart, drEnd, false)
            ctx.stroke()

            ctx.lineWidth = 5
            ctx.strokeStyle = drClamp >= 0.75 ? pal.accentGold : pal.gaugeDriveCyan
            ctx.beginPath()
            ctx.arc(cx, cy, 66, drStart, drStart + (drEnd - drStart) * Math.max(0.06, drClamp), false)
            ctx.stroke()

            ctx.fillStyle = pal.surface0
            ctx.strokeStyle = bevelGrad
            ctx.lineWidth = 4
            ctx.beginPath()
            ctx.arc(cx, cy, 42, 0, Math.PI * 2, false)
            ctx.fill()
            ctx.stroke()

            ctx.strokeStyle = root.lockedId !== "" ? pal.lightCursorGlow : pal.accentGold
            ctx.lineWidth = 1.5
            ctx.beginPath()
            ctx.arc(cx, cy, 37, 0, Math.PI * 2, false)
            ctx.stroke()

            if (root.flash > 0) {
                ctx.globalAlpha = root.flash
                ctx.strokeStyle = pal.accentGold
                ctx.lineWidth = 3
                ctx.beginPath()
                ctx.arc(cx, cy, 42 + 10 * root.flash, 0, Math.PI * 2, false)
                ctx.stroke()
                ctx.globalAlpha = 1.0
            }
        }
    }

    Text {
        x: root.designScale * 258
        y: root.designScale * 54
        width: root.designScale * 72
        horizontalAlignment: Text.AlignHCenter
        text: "形態"
        color: root.palette.accentGold
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 8
        font.bold: true
        font.letterSpacing: root.designScale * 0.8
    }

    Text {
        x: root.designScale * 256
        y: root.designScale * 68
        width: root.designScale * 76
        horizontalAlignment: Text.AlignHCenter
        elide: Text.ElideRight
        text: root.driveForm
        color: root.palette.textHighlight
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }

    Text {
        x: root.designScale * 258
        y: root.designScale * 84
        width: root.designScale * 72
        horizontalAlignment: Text.AlignHCenter
        text: "世界 " + (root.workspaceIndex > 0 ? root.workspaceIndex : "–")
        color: root.palette.accentInfo
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 9
        font.bold: true
    }

    Text {
        x: root.designScale * 14
        y: root.designScale * 118
        width: root.designScale * 24
        text: "HP"
        color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
        font.italic: true
    }

    Text {
        x: root.designScale * 14
        y: root.designScale * 140
        width: root.designScale * 24
        text: "MP"
        color: root.audioMuted ? root.palette.textMuted : root.palette.accentInfo
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
        font.italic: true
    }

    Text {
        x: root.designScale * 14
        y: root.designScale * 62
        width: root.designScale * 96
        text: "HP " + Math.round(root.hpRatio * 100) + "%" + (root.onBattery ? "" : " AC")
        color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }

    Text {
        x: root.designScale * 114
        y: root.designScale * 62
        width: root.designScale * 96
        text: "MP " + (root.audioMuted ? "MUTE" : Math.round(root.mpRatio * 100) + "%")
        color: root.audioMuted ? root.palette.textMuted : root.palette.accentInfo
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }

    Text {
        x: root.designScale * 14
        y: root.designScale * 82
        width: root.designScale * 72
        text: "駆動 " + Math.round(root.driveLoad * 100) + "%"
        color: root.palette.gaugeDriveCyan
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }

    Text {
        x: root.designScale * 92
        y: root.designScale * 82
        width: root.designScale * 132
        elide: Text.ElideRight
        visible: root.lockedId !== ""
        text: "照準 " + (root.adapter?.lockOnTarget?.app_id || root.adapter?.lockOnTarget?.title || "Window")
        color: root.palette.lightCursorGlow
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }

    Text {
        x: root.designScale * 258
        y: root.designScale * 140
        width: root.designScale * 72
        horizontalAlignment: Text.AlignHCenter
        visible: root.dnd
        text: "通知停止"
        color: root.palette.textMuted
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: root.designScale * 10
        font.bold: true
    }
}
