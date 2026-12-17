import QtQuick
import "../../config/quickshell" as Desktop

Window {
    id: output
    width: Math.round(2560 / screen.devicePixelRatio)
    height: Math.round(1440 / screen.devicePixelRatio)
    visible: true

    FontLoader {
        id: dataFont
        source: "KHData.otf"
    }

    Component {
        id: player
        Desktop.HudGauges {
            width: 360
            reducedMotion: true
            workspaceIndex: 1
            adapter: null
            soundCue: null
            metrics: null
            mediaPlayer: ({ trackTitle: "Dearly Beloved" })
        }
    }

    Repeater {
        id: rails
        model: [
            "QEMU Virtual CPU version 2.5+", "Intel Core i5-1135G7", "Intel Core Ultra 7 155H",
            "AMD Ryzen 7 7800X3D 8-Core Processor", "AMD Ryzen 7 PRO 7840U w/ Radeon 780M Graphics",
            "Intel Core", ""
        ]
        Desktop.WorkspaceStatus {
            required property string modelData
            width: Math.round(output.width * 0.1745)
            height: output.height - 2 * Math.round(output.width * 0.0082)
            reducedMotion: true
            gauges: Component { Item {} }
            theme: ({
                fontData: dataFont.name,
                lightSelectBarMid: "#bfe6ff",
                lightDescStrip: "#d7e2ef",
                workspaceCardFill: "#48335579",
                accentInfo: "#76b5ed",
                gaugeMpCobalt: "#3b82f6",
                lightWatermark: "#e4e9f2",
                lightCanvas: "#f8f9fb",
                workspaceGlassBorder: "#7883bcf0",
                workspaceRailTop: "#263f64",
                workspaceRailMiddle: "#152e50",
                workspaceRailBottom: "#0f233c",
                workspaceGrain: ""
            })
            metrics: ({
                cpu: 0.06, cpuModel: modelData, availableGiB: -1, memoryRatio: -1, diskUsed: -1,
                gpuRatio: -1, gpuReading: "—", rxKiBps: -1, txKiBps: -1, battery: -1
            })
        }
    }

    function findText(item, text) {
        for (const child of item.children) {
            if (child.visible && child.text === text)
                return child
            const found = findText(child, text)
            if (found)
                return found
        }
        return null
    }

    function meterTrack(reading) {
        return Array.from(reading.children).find(item => item.children.length && item.children[0].gradient)
    }

    function checkGpuTransition(rail) {
        rail.metrics = Object.assign({}, rail.metrics, { gpuRatio: 0.5, gpuReading: "600 MHz" })
        const reading = findText(rail, "600 MHz").parent
        const track = meterTrack(reading)
        if (!track || !track.visible || track.width <= 0)
            throw new Error("Missing GPU frequency meter")
        const fill = track.children[0]
        if (fill.width !== Math.round(track.width / 2))
            throw new Error("Reduced motion did not show the current GPU reading immediately")
        rail.reducedMotion = false
        rail.metrics = Object.assign({}, rail.metrics, { gpuRatio: -1, gpuReading: "—" })
        if (track.visible || fill.width !== 0)
            throw new Error("The hidden GPU meter kept animating after sampling stopped")
    }

    function checkPlayer(theme) {
        const hud = player.createObject(output.contentItem, { theme: Object.assign({}, theme, {
            workspaceEmblem: "", lightCursorGlow: "gold", accentGold: "gold", border: "navy",
            textHighlight: "gold", textPrimary: "white", textMuted: "silver", surface1: "navy", surface3: "blue"
        }) })
        for (const gauges of [true, false, true]) {
            hud.showGauges = gauges
            const title = findText(hud, "Dearly Beloved")
            if (!title) throw new Error("Missing track title")
            title.forceLayout()
            if (title.truncated || title.width < title.contentWidth || title.x + title.width > hud.width + 1)
                throw new Error("Track title clipped after changing gauges to " + gauges)
        }
        hud.mediaPlayer = { trackTitle: "Track", trackArtist: "Artist" }
        hud.showGauges = false
        if (!findText(hud, "Track") || !findText(hud, "Artist")) throw new Error("Missing compact metadata")
        hud.showGauges = true
        if (!findText(hud, "Track · Artist") || findText(hud, "Artist")) throw new Error("Invalid combined metadata")
        hud.mediaPlayer = null
        if (!findText(hud, "音源なし")) throw new Error("Missing empty player label")
        hud.destroy()
    }

    function checkSelections(rail) {
        rail.availableHeight = -1
        if (rail.unit < 0)
            throw new Error("Removing the panel produced a negative dial radius")
        rail.availableHeight = rail.height
        rail.height = Qt.binding(() => rail.implicitHeight)
        const stack = Array.from(rail.children).find(child => child.forceLayout && child.spacing !== undefined)
        const hud = Array.from(rail.children).find(child =>
            Array.from(child.children).some(item => item.sourceComponent !== undefined))
        const backing = Array.from(rail.children).find(child => child.gradient !== undefined)
        const grain = Array.from(backing?.children ?? []).find(child => child.fillMode === Image.Tile)
        if (!stack || !hud || !grain) throw new Error("Missing dashboard content")
        if (backing.opacity > 0.9 || backing.opacity < 0.7)
            throw new Error("Full dashboard backing must be tinted and translucent")
        const cards = Array.from(stack.children).slice(1)
        if (cards.length !== 5) throw new Error("Expected five system cards")
        for (let mask = 1; mask <= Desktop.DashboardState.All; mask++) {
            rail.sections = mask
            stack.forceLayout()
            const full = mask === Desktop.DashboardState.All
            if (backing.visible !== full || grain.visible !== full || stack.children[0].visible !== full)
                throw new Error("Wrong dashboard backing for " + mask)
            const fill = full ? rail.theme.workspaceCardFill : Qt.alpha(rail.theme.workspaceRailMiddle, 0.73)
            if (!Qt.colorEqual(hud.color, fill) || cards.some(card => !Qt.colorEqual(card.color, fill)))
                throw new Error("Wrong card tint for " + mask)
            if (rail.height > rail.availableHeight + 1 || rail.height <= 0)
                throw new Error("Invalid height for selection " + mask)
            let end = 0
            for (const [i, card] of cards.entries()) {
                if (card.visible !== !!(mask & (1 << i))) throw new Error("Wrong card for " + mask)
                if (!card.visible) continue
                const top = card.mapToItem(rail, 0, 0).y
                if (top < end) throw new Error("Overlapping cards for " + mask)
                end = top + card.height
            }
            if (hud.visible !== !!(mask & (Desktop.DashboardState.Gauges | Desktop.DashboardState.Media)))
                throw new Error("Incorrect player or gauges for " + mask)
            if (hud.visible && hud.y < end || end > rail.height)
                throw new Error("Overlapping dashboard for " + mask)
            if (mask === Desktop.DashboardState.Media && rail.height > rail.availableHeight / 7)
                throw new Error("Media alone left a full-height rail")
        }
    }

    Component.onCompleted: Qt.callLater(() => {
        try {
            if (dataFont.status !== FontLoader.Ready || dataFont.name !== "KHData")
                throw new Error("Could not load KHData")
            if (!rails.count || rails.count !== rails.model.length)
                throw new Error("Missing status rail fixtures")
            for (let i = 0; i < rails.count; ++i) {
                const rail = rails.itemAt(i)
                const text = rail.modelData || "CPU"
                const model = findText(rail, text)
                const caption = findText(rail, "全核負荷")
                if (!model || !caption)
                    throw new Error("Missing CPU model or load caption for " + text)
                model.forceLayout()
                if (model.truncated || model.contentWidth <= 0 || model.contentHeight <= 0 ||
                    model.contentWidth > model.width + 1 || model.contentHeight > model.height + 1)
                    throw new Error(`CPU model "${text}" does not fit ${model.width} × ${model.height} at ${screen.devicePixelRatio}× (truncated=${model.truncated})`)
                const modelTop = model.mapToItem(rail, 0, 0).y
                if (modelTop + model.height > caption.mapToItem(rail, 0, 0).y)
                    throw new Error("CPU model overlaps the load caption for " + text)
            }
            const first = rails.itemAt(0)
            for (const label of ["回線", "受信 —"]) {
                const row = findText(first, label)
                if (!row || meterTrack(row.parent))
                    throw new Error("Expected a network reading without a meter for " + label)
            }
            checkGpuTransition(first)
            checkSelections(first)
            checkPlayer(first.theme)
            console.log(`CPU model text fits at ${screen.devicePixelRatio}× (${output.width} × ${output.height})`)
            Qt.exit(0)
        } catch (error) {
            console.error(error)
            Qt.exit(1)
        }
    })
}
