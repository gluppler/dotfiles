import QtQuick
import Quickshell.Services.UPower
import Quickshell.Services.Pipewire

Item {
    id: root
    required property var palette
    required property var adapter
    property string driveForm: "ENGINEERING"
    property bool dnd: false
    readonly property bool onBattery: UPower.displayDevice.ready && UPower.displayDevice.isLaptopBattery
    readonly property real hpRatio: onBattery ? UPower.displayDevice.percentage : 1.0
    readonly property var audioSink: Pipewire.defaultAudioSink
    readonly property bool audioMuted: audioSink && audioSink.audio ? audioSink.audio.muted : false
    readonly property real mpRatio: audioSink && audioSink.audio ? (audioMuted ? 0.0 : Math.min(1.0, audioSink.audio.volume)) : 0.85
    property real driveLoad: adapter ? adapter.driveGauge : 0.0
    property real animatedHp: hpRatio
    property real animatedMp: mpRatio
    property real animatedDrive: driveLoad
    readonly property string lockedId: adapter && adapter.lockOnTargetId ? adapter.lockOnTargetId : ""

    Behavior on animatedHp {
        NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
    }
    Behavior on animatedMp {
        NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
    }
    Behavior on animatedDrive {
        NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
    }

    PwObjectTracker {
        objects: [ Pipewire.defaultAudioSink ]
    }

    width: 360
    height: 160

    onAnimatedHpChanged: hudCanvas.requestPaint()
    onAnimatedMpChanged: hudCanvas.requestPaint()
    onAnimatedDriveChanged: hudCanvas.requestPaint()
    onDriveFormChanged: hudCanvas.requestPaint()
    onLockedIdChanged: hudCanvas.requestPaint()
    onAudioMutedChanged: hudCanvas.requestPaint()
    onDndChanged: hudCanvas.requestPaint()
    onPaletteChanged: hudCanvas.requestPaint()

    Canvas {
        id: hudCanvas
        anchors.fill: parent
        Component.onCompleted: requestPaint()
        onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            var pal = root.palette
            if (!pal || !pal.surface1) return

            var cx = 294
            var cy = 74
            var ringR = 50
            var ringY = cy + ringR
            var tailLeft = 40
            var totalHpLen = (cx - tailLeft) + Math.PI * ringR
            var hpClamp = Math.min(1.0, Math.max(0.0, root.animatedHp))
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

            var hpFillLen = Math.max(16, totalHpLen * hpClamp)
            var arcLen = Math.PI * ringR
            ctx.lineWidth = 11
            ctx.strokeStyle = (root.onBattery && hpClamp < 0.2) ? pal.stateDanger : pal.gaugeHpEmerald
            ctx.beginPath()
            if (hpFillLen <= arcLen) {
                var frac = hpFillLen / arcLen
                ctx.arc(cx, cy, ringR, -Math.PI * 0.5, -Math.PI * 0.5 + Math.PI * frac, false)
            } else {
                var tailDist = hpFillLen - arcLen
                ctx.moveTo(cx - tailDist, ringY)
                ctx.lineTo(cx, ringY)
                ctx.arc(cx, cy, ringR, Math.PI * 0.5, -Math.PI * 0.5, true)
            }
            ctx.stroke()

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
        }
    }

    Text {
        x: 258
        y: 54
        width: 72
        horizontalAlignment: Text.AlignHCenter
        text: "DRIVE FORM"
        color: root.palette.accentGold
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 8
        font.bold: true
        font.letterSpacing: 0.8
    }

    Text {
        x: 256
        y: 68
        width: 76
        horizontalAlignment: Text.AlignHCenter
        elide: Text.ElideRight
        text: root.driveForm
        color: root.palette.textHighlight
        font.family: root.palette.fontMenu || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 258
        y: 84
        width: 72
        horizontalAlignment: Text.AlignHCenter
        text: "WS " + (root.adapter && root.adapter.activeWorkspace > 0 ? root.adapter.activeWorkspace : "1")
        color: root.palette.accentInfo
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 9
        font.bold: true
    }

    Text {
        x: 14
        y: 36
        width: 210
        elide: Text.ElideRight
        text: (root.adapter ? root.adapter.compositorName.toUpperCase() : "NIRI") + " · " + (root.adapter && root.adapter.focusedWindowTitle ? root.adapter.focusedWindowTitle : "Desktop")
        color: root.palette.textPrimary
        font.family: root.palette.fontUi
        font.pixelSize: 11
    }

    Text {
        x: 14
        y: 118
        width: 24
        text: "HP"
        color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
        font.italic: true
    }

    Text {
        x: 14
        y: 140
        width: 24
        text: "MP"
        color: root.audioMuted ? root.palette.textMuted : root.palette.accentInfo
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
        font.italic: true
    }

    Text {
        x: 14
        y: 62
        width: 96
        text: "HP " + Math.round(root.hpRatio * 100) + "%" + (root.onBattery ? "" : " AC")
        color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 114
        y: 62
        width: 96
        text: "MP " + (root.audioMuted ? "MUTE" : Math.round(root.mpRatio * 100) + "%")
        color: root.audioMuted ? root.palette.textMuted : root.palette.accentInfo
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 14
        y: 82
        width: 72
        text: "DR " + Math.round(root.driveLoad * 100) + "%"
        color: root.palette.gaugeDriveCyan
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 92
        y: 82
        width: 132
        elide: Text.ElideRight
        visible: root.lockedId !== ""
        text: "LOCKED #" + root.lockedId
        color: root.palette.lightCursorGlow
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 258
        y: 140
        width: 72
        horizontalAlignment: Text.AlignHCenter
        visible: root.dnd
        text: "DND"
        color: root.palette.textMuted
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }
}
