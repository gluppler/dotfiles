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
    readonly property string lockedId: adapter && adapter.lockOnTargetId ? adapter.lockOnTargetId : ""

    PwObjectTracker {
        objects: [ Pipewire.defaultAudioSink ]
    }

    width: 340
    height: 152

    onHpRatioChanged: hudCanvas.requestPaint()
    onMpRatioChanged: hudCanvas.requestPaint()
    onDriveLoadChanged: hudCanvas.requestPaint()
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

            var cx = 284
            var cy = 62
            var startAng = Math.PI * 0.78
            var endAng = Math.PI * 1.25
            var span = endAng - startAng

            var hpClamp = Math.min(1.0, Math.max(0.0, root.hpRatio))
            var mpClamp = Math.min(1.0, Math.max(0.0, root.mpRatio))
            var drClamp = Math.min(1.0, Math.max(0.0, root.driveLoad))

            ctx.lineCap = "round"

            ctx.lineWidth = 12
            ctx.strokeStyle = pal.surface2
            ctx.beginPath()
            ctx.arc(cx, cy, 74, startAng, endAng, false)
            ctx.stroke()

            ctx.lineWidth = 8
            ctx.strokeStyle = (root.onBattery && hpClamp < 0.2) ? pal.stateDanger : pal.gaugeHpEmerald
            ctx.beginPath()
            ctx.arc(cx, cy, 74, startAng, startAng + span * Math.max(0.04, hpClamp), false)
            ctx.stroke()

            ctx.lineWidth = 10
            ctx.strokeStyle = pal.surface2
            ctx.beginPath()
            ctx.arc(cx, cy, 56, startAng, endAng, false)
            ctx.stroke()

            ctx.lineWidth = 6
            ctx.strokeStyle = root.audioMuted ? pal.textMuted : pal.gaugeMpCobalt
            ctx.beginPath()
            ctx.arc(cx, cy, 56, startAng, startAng + span * Math.max(0.04, mpClamp), false)
            ctx.stroke()

            var drLeft = 14
            var drRight = 194
            var drY = 96
            ctx.lineWidth = 9
            ctx.strokeStyle = pal.surface2
            ctx.beginPath()
            ctx.moveTo(drLeft, drY)
            ctx.lineTo(drRight, drY)
            ctx.stroke()

            ctx.lineWidth = 5
            ctx.strokeStyle = drClamp >= 0.75 ? pal.accentGold : pal.gaugeDriveCyan
            ctx.beginPath()
            ctx.moveTo(drLeft, drY)
            ctx.lineTo(drLeft + (drRight - drLeft) * Math.max(0.04, drClamp), drY)
            ctx.stroke()

            ctx.fillStyle = pal.surface1
            ctx.strokeStyle = root.lockedId !== "" ? pal.lightCursorGlow : pal.accentGold
            ctx.lineWidth = pal.borderWidth || 2
            ctx.beginPath()
            ctx.arc(cx, cy, 40, 0, Math.PI * 2, false)
            ctx.fill()
            ctx.stroke()
        }
    }

    Text {
        x: 248
        y: 42
        width: 72
        horizontalAlignment: Text.AlignHCenter
        text: "DRIVE FORM"
        color: root.palette.accentGold
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 9
        font.bold: true
        font.letterSpacing: 0.8
    }

    Text {
        x: 246
        y: 56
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
        x: 248
        y: 72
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
        width: 180
        elide: Text.ElideRight
        text: (root.adapter ? root.adapter.compositorName.toUpperCase() : "NIRI") + " · " + (root.adapter && root.adapter.focusedWindowTitle ? root.adapter.focusedWindowTitle : "Desktop")
        color: root.palette.textPrimary
        font.family: root.palette.fontUi
        font.pixelSize: 11
    }

    Text {
        x: 14
        y: 58
        width: 90
        text: "HP " + Math.round(root.hpRatio * 100) + "%" + (root.onBattery ? "" : " AC")
        color: root.onBattery && root.hpRatio < 0.2 ? root.palette.stateDanger : root.palette.gaugeHpEmerald
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 108
        y: 58
        width: 86
        text: "MP " + (root.audioMuted ? "MUTE" : Math.round(root.mpRatio * 100) + "%")
        color: root.audioMuted ? root.palette.textMuted : root.palette.accentInfo
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 14
        y: 112
        width: 64
        text: "DR " + Math.round(root.driveLoad * 100) + "%"
        color: root.palette.gaugeDriveCyan
        font.family: root.palette.fontGummi || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 84
        y: 112
        width: 110
        elide: Text.ElideRight
        visible: root.lockedId !== ""
        text: "LOCKED #" + root.lockedId
        color: root.palette.lightCursorGlow
        font.family: root.palette.fontData || root.palette.fontMono
        font.pixelSize: 10
        font.bold: true
    }

    Text {
        x: 248
        y: 112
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
