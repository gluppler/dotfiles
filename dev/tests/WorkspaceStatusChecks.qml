import QtQuick
import "../../config/quickshell" as Desktop

Window {
    id: output
    width: Math.round(2560 / screen.devicePixelRatio)
    height: Math.round(1440 / screen.devicePixelRatio)
    visible: true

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

    QtObject {
        id: playback
        property string trackTitle: "音楽 · Dearly Beloved"
        property string trackArtist: "下村陽子 · Yoko Shimomura"
        property string trackArtUrl: ""
        property bool isPlaying: true
        property bool canTogglePlaying: true
    }

    Component {
        id: playingHud
        Desktop.HudGauges {
            property Item rail: rails.itemAt(0)
            theme: Object.assign({}, rail.theme, {
                accentGold: "gold", border: "navy", surface1: "navy", surface3: "blue",
                textPrimary: "white", textMuted: "silver", textHighlight: "gold",
                lightCursorGlow: "gold", workspaceEmblem: "",
                ansiBrightBlack: "gray", surface0: "navy"
            })
            showMedia: rail.media
            showGauges: rail.meters
            showPlaybackArt: rail.expandedMedia
            reducedMotion: rail.reducedMotion
            workspaceIndex: 1
            adapter: null
            soundCue: null
            metrics: rail.metrics
            mediaPlayer: metrics.mediaPlayer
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
                fontData: "KHData",
                lightSelectBarMid: "#bfe6ff",
                lightDescStrip: "#d7e2ef",
                accentInfo: "#76b5ed",
                gaugeMpCobalt: "#3b82f6",
                lightWatermark: "#e4e9f2",
                lightCanvas: "#f8f9fb",
                workspaceGlassBorder: "#7883bcf0",
                workspaceRailBottom: "#0f233c",
                workspaceRailMiddle: "#152e50"
            })
            metrics: ({
                unlocked: true, cpu: 0.06, cpuModel: modelData, availableGiB: -1, memoryRatio: -1, diskUsed: -1,
                gpuRatio: -1, gpuReading: "—", rxKiBps: -1, txKiBps: -1, battery: -1
            })
        }
    }

    function findItem(item, accepts) {
        for (const child of item.children) {
            if (child.visible && accepts(child))
                return child
            const found = findItem(child, accepts)
            if (found)
                return found
        }
        return null
    }

    function findText(item, text) {
        return findItem(item, child => child.text === text)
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

    function checkMotion() {
        const fixtures = [1, 2, 3, 4].map(index => {
            const rail = rails.itemAt(index)
            rail.reducedMotion = true
            rail.metrics = Object.assign({}, rail.metrics, {
                cpu: 0.5, memoryRatio: 0.5, gpuRatio: 0.5, battery: 0.5, gpuReading: "600 MHz"
            })
            const hud = playingHud.createObject(rail, { rail, showMedia: false, width: 360 })
            const gauge = findItem(hud, child => child.animatedMp !== undefined)
            const track = meterTrack(findText(rail, "600 MHz").parent)
            rail.reducedMotion = false
            return { rail, hud, gauge, track }
        })
        const [small, large, reduced, locked] = fixtures
        function sample(fixture, ratio) {
            fixture.rail.metrics = Object.assign({}, fixture.rail.metrics, {
                cpu: ratio, memoryRatio: ratio, gpuRatio: ratio, battery: ratio
            })
        }
        function checkReading({ gauge, track }, ratio) {
            if (gauge.animatedMp !== ratio || gauge.animatedFocus !== ratio
                    || gauge.animatedHp !== ratio || gauge.hpTrail !== ratio
                    || track.children[0].width !== Math.round(track.width * ratio))
                throw new Error("Expected all dashboard gauges and the GPU bar at " + ratio)
        }
        for (const fixture of [reduced, locked]) {
            sample(fixture, 0.95)
            checkReading(fixture, 0.5)
        }
        reduced.rail.reducedMotion = true
        locked.rail.metrics = Object.assign({}, locked.rail.metrics, { unlocked: false })
        checkReading(reduced, 0.95)
        checkReading(locked, 0.95)
        const settled = [
            [small.gauge, large.gauge, "animatedMp", 0.51, 0.9],
            [small.gauge, large.gauge, "animatedFocus", 0.51, 0.9],
            [small.track.children[0], large.track.children[0], "width",
                Math.round(small.track.width * 0.51), Math.round(large.track.width * 0.9)]
        ].map(([a, b, key, near, far]) => new Promise((resolve, reject) => {
            const changed = key + "Changed"
            let tailFrames = 0
            const check = () => {
                try {
                    checkReading(reduced, 0.95)
                    checkReading(locked, 0.95)
                } catch (error) { reject(error) }
                if (a[key] === near) tailFrames++
                if (b[key] !== far) return
                b[changed].disconnect(check)
                if (tailFrames < 2) reject(new Error(key + " did not settle sooner for a small change"))
                else resolve()
            }
            b[changed].connect(check)
        }))
        sample(large, 0.9)
        sample(small, 0.51)
        if (small.gauge.animatedMp !== 0.5 || small.gauge.animatedFocus !== 0.5
                || small.track.children[0].width !== Math.round(small.track.width / 2))
            throw new Error("Small dashboard changes snapped to the target")
        return Promise.all(settled).then(() => {
            for (const fixture of fixtures) {
                const { rail, hud } = fixture
                rail.reducedMotion = true
                sample(fixture, 0.25)
                checkReading(fixture, 0.25)
                hud.destroy()
            }
        })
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

    function checkMetadata(rail, toggle, spectrum) {
        const title = findText(rail, playback.trackTitle)
        const artist = findText(rail, playback.trackArtist)
        for (const line of [title, artist]) {
            if (!line || line.fontInfo.family !== "KHData")
                throw new Error("Missing KHData playback metadata")
            line.forceLayout()
            if (line.truncated || line.contentHeight > line.height)
                throw new Error(`Playback "${line.text}" needs ${line.contentWidth}×${line.contentHeight} in ${line.width}×${line.height}`)
        }
        const rows = spectrum ? [title, artist, spectrum.parent, toggle] : [title, artist, toggle]
        for (let i = 1; i < rows.length; ++i) {
            const previous = rows[i - 1]
            if (previous.mapToItem(rail, 0, previous.height).y > rows[i].mapToItem(rail, 0, 0).y + 0.01)
                throw new Error("Playback metadata, spectrum or controls overlap at row " + i)
        }
    }

    function checkPlayback(rail) {
        rail.metrics = Object.assign({}, rail.metrics, {
            unlocked: true, mediaPlayer: playback,
            spectrum: [0, 25, 100, 50, 15, 30, 40, 10, 80, 21, 5, 67, 40, 25, 0, 11]
        })
        rail.expandedMedia = Qt.binding(() => rail.sections === Desktop.DashboardState.Media
            && rail.metrics.unlocked && !!rail.metrics.mediaPlayer?.isPlaying)
        rail.sections = Desktop.DashboardState.Media
        rail.gauges = playingHud
        rail.children[0].forceLayout()

        const coverImage = () => findItem(rail, child => child.cache === false)
        const bands = () => findItem(rail, child => child.count === 16 && child.itemAt)
        const transport = () => findItem(rail, child => child.name === "一時停止")
        const toggle = transport()
        if (!toggle?.activeFocusOnTab) throw new Error("Missing keyboard-accessible transport")
        if (rail.height > rail.availableHeight / 7) throw new Error("Expanded playback card is too tall")

        const png = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
        const jpeg = "data:image/jpeg;base64,/9j/4AAQSkZJRgABAgAAAQABAAD//gAPTGF2YzYzLjEuMTAyAP/bAEMACAQEBAQEBQUFBQUFBgYGBgYGBgYGBgYGBgcHBwgICAcHBwYGBwcICAgICQkJCAgICAkJCgoKDAwLCw4ODhERFP/EAEwAAQEAAAAAAAAAAAAAAAAAAAAHAQEBAAAAAAAAAAAAAAAAAAAFBxABAAAAAAAAAAAAAAAAAAAAABEBAAAAAAAAAAAAAAAAAAAAAP/AABEIAAIAAgMBIgACEQADEQD/2gAMAwEAAhEDEQA/AI4Av4p//9k="
        for (const url of ["", "https://example.invalid/cover.png", "file://example.invalid/cover.png",
                           "data:image/svg+xml;base64,PHN2Zy8+", "data:image/png;base64,PHN2Zy8+",
                           png + "A".repeat(2 * 1024 * 1024)]) {
            playback.trackArtUrl = url
            if (String(coverImage()?.source) !== "") throw new Error("Requested unsupported cover art")
        }
        if (!bands() || bands().itemAt(0).height !== 0
                || Math.abs(bands().itemAt(1).height * 4 - bands().itemAt(2).height) > 0.1)
            throw new Error("Spectrum bars do not follow the supplied values")
        checkMetadata(rail, toggle, bands())
        rail.metrics = Object.assign({}, rail.metrics, { spectrum: [] })
        if (bands()) throw new Error("Missing spectrum data left visible bars")
        rail.metrics = Object.assign({}, rail.metrics, { spectrum: Array(16).fill(25) })
        rail.reducedMotion = true
        if (bands() || !coverImage()) throw new Error("Reduced motion did not keep static cover art only")
        rail.reducedMotion = false

        playback.isPlaying = false
        if (coverImage() || bands()) throw new Error("Pause did not restore the compact player")
        checkMetadata(rail, toggle, null)
        playback.isPlaying = true
        if (transport() !== toggle || !bands())
            throw new Error("Playback transition did not preserve the transport control")

        for (const mask of [0, 65, 96, Desktop.DashboardState.All]) {
            rail.sections = mask
            if (coverImage() || bands()) throw new Error("Expanded playback leaked into mask " + mask)
        }
        rail.sections = Desktop.DashboardState.Media
        rail.metrics = Object.assign({}, rail.metrics, { unlocked: false })
        if (coverImage() || bands()) throw new Error("Lock left artwork or spectrum active")
        rail.metrics = Object.assign({}, rail.metrics, { unlocked: true, mediaPlayer: null })
        if (coverImage() || bands() || !findText(rail, "音源なし"))
            throw new Error("Missing player left stale playback content")
        rail.reducedMotion = true
        rail.metrics = Object.assign({}, rail.metrics, { mediaPlayer: playback })
        const image = coverImage()
        const side = image.width
        const covers = ["cover.ppm", "portrait.ppm", "square.ppm", png, jpeg]
        const checkCover = () => {
            const first = findItem(rail, child => child.name === "前の音源")
            const right = image.mapToItem(rail, side, 0).x
            const adjacent = [first, findText(rail, playback.trackTitle), findText(rail, playback.trackArtist)]
            if (adjacent.some(item => !item || item.mapToItem(rail, 0, 0).x < right))
                throw new Error("Playback text or buttons overlap the cover")
            if (image.status === Image.Loading) return
            if (image.status !== Image.Ready || image.opacity !== 1 || bands()
                    || image.width !== side || image.height !== side || side < 110 * rail.unit
                    || !image.clip || image.fillMode !== Image.PreserveAspectCrop
                    || image.paintedWidth + 1 < side || image.paintedHeight + 1 < side)
                throw new Error("Cover did not fill the same large square: " + image.source)
            if (!covers.length) return Qt.exit(0)
            playback.trackArtUrl = Qt.resolvedUrl(covers.shift())
        }
        image.statusChanged.connect(() => Qt.callLater(checkCover))
        playback.trackArtUrl = Qt.resolvedUrl(covers.shift())
    }

    function checkSelections(rail) {
        rail.availableHeight = -1
        if (rail.unit < 0)
            throw new Error("Removing the panel produced a negative dial radius")
        rail.availableHeight = rail.height
        rail.height = Qt.binding(() => rail.implicitHeight)
        const stack = Array.from(rail.children).find(child => child.forceLayout && child.spacing !== undefined)
        if (!stack || rail.children.length !== 1 || stack.children.length !== 7)
            throw new Error("Expected a title, five system cards and the player in a single column")
        const cards = Array.from(stack.children).slice(1, -1)
        const hud = stack.children[6]
        for (let mask = 1; mask <= Desktop.DashboardState.All; mask++) {
            rail.sections = mask
            stack.forceLayout()
            const full = mask === Desktop.DashboardState.All
            if (stack.children[0].visible !== full) throw new Error("Wrong title for " + mask)
            const fill = Qt.alpha(rail.theme.workspaceRailMiddle, full ? 0.86 : 0.73)
            if ([hud, ...cards].some(card => card.radius <= 0 || !Qt.colorEqual(card.color, fill)))
                throw new Error("Wrong card shape or tint for " + mask)
            if (rail.height > rail.availableHeight + 1 || rail.height <= 0)
                throw new Error("Invalid height for selection " + mask)
            let end = full ? stack.y + stack.children[0].height : 0
            for (const [i, card] of cards.entries()) {
                if (card.visible !== !!(mask & (1 << i))) throw new Error("Wrong card for " + mask)
                if (!card.visible) continue
                const top = card.mapToItem(rail, 0, 0).y
                const expected = end ? end + stack.spacing : stack.y
                if (Math.abs(top - expected) > 1) throw new Error("Unexpected gap before card " + i + " for " + mask)
                end = top + card.height
            }
            if (hud.visible !== !!(mask & (Desktop.DashboardState.Gauges | Desktop.DashboardState.Media)))
                throw new Error("Incorrect player or gauges for " + mask)
            if (hud.visible) {
                const top = hud.mapToItem(rail, 0, 0).y
                if (Math.abs(top - (end ? end + stack.spacing : stack.y)) > 1)
                    throw new Error("Unexpected gap before player or gauges for " + mask)
                end = top + hud.height
            }
            if (Math.abs(rail.height - end - rail.inset) > 1)
                throw new Error("Unexpected space under selection " + mask)
            if (mask === Desktop.DashboardState.Media && rail.height > rail.availableHeight / 7)
                throw new Error("Media alone left a full-height rail")
        }
    }

    Component.onCompleted: Qt.callLater(() => {
        try {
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
            checkMotion().then(() => checkPlayback(first)).catch(error => {
                console.error(error)
                Qt.exit(1)
            })
            console.log(`CPU model text fits at ${screen.devicePixelRatio}× (${output.width} × ${output.height})`)
        } catch (error) {
            console.error(error)
            Qt.exit(1)
        }
    })
}
