import Quickshell
import QtQuick
import Quickshell.Bluetooth
import Quickshell.Io
import Quickshell.Services.Mpris
import Quickshell.Services.Pipewire
import Quickshell.Services.UPower
import "WorkspaceReadings.js" as Readings

Scope {
    id: root
    required property bool enabled
    property bool locked: true
    property var inputNode: null
    readonly property bool unlocked: enabled && !locked
    readonly property bool sampling: unlocked
    property var previousCpu: null
    property string cpuModel: ""
    property real cpu: -1
    property real availableGiB: -1
    property real memoryRatio: -1
    property real diskUsed: -1
    property string fileSystem: ""
    property var network: null
    property bool retryUsed: false
    readonly property string networkType: network?.type ?? ""
    readonly property string networkLabel: ({ wireless: Lang.t("無線"), connected: Lang.t("接続"), disconnected: Lang.t("切断") })[networkType] ?? ""
    readonly property string interfaceName: network?.interfaceName ?? ""
    property var traffic: null
    readonly property real rxKiBps: traffic?.rxKiBps ?? -1
    readonly property real txKiBps: traffic?.txKiBps ?? -1
    property string card: ""
    property string gpu: ""
    property string gpuPath: ""
    property string gpuMaxPath: ""
    property string gpuUnit: " MHz"
    property real gpuMHz: -1
    property real gpuMaxMHz: -1
    readonly property string gpuReading: gpuMHz < 0 ? "—" : gpuMHz + gpuUnit
    readonly property real gpuRatio: gpuUnit === "%"
        ? (gpuMHz >= 0 ? Math.min(1, gpuMHz / 100) : -1)
        : (gpuMaxMHz > 0 && gpuMHz >= 0 ? gpuMHz / gpuMaxMHz : -1)
    readonly property var audio: unlocked ? (Pipewire.defaultAudioSink?.audio ?? null) : null
    readonly property bool usingBattery: UPower.onBattery
    readonly property var power: UPower.displayDevice
    readonly property real battery: power?.ready && power?.isLaptopBattery ? power.percentage : -1
    readonly property string powerSource: !power?.ready ? "" : UPower.onBattery ? Lang.t("電池駆動") : Lang.t("電源接続")
    readonly property var radio: unlocked ? Bluetooth.defaultAdapter : null
    readonly property bool bluetoothChanging: !!radio && radio.state !== BluetoothAdapterState.Enabled
        && radio.state !== BluetoothAdapterState.Disabled
    readonly property string bluetoothStatus: !radio ? "" : radio.state === BluetoothAdapterState.Enabled
        ? Lang.t("有効") : radio.state === BluetoothAdapterState.Disabled ? Lang.t("無効") : Lang.t("切替中")
    readonly property var players: unlocked ? Array.from(Mpris.players.values) : []
    readonly property var playingPlayer: players.find(player => player.isPlaying) ?? null
    property var lastPlayingPlayer: null
    onPlayingPlayerChanged: if (playingPlayer) lastPlayingPlayer = playingPlayer
    readonly property var mediaPlayer: playingPlayer ??
        (players.includes(lastPlayingPlayer) ? lastPlayingPlayer : players[0]) ?? null

    PwObjectTracker {
        objects: root.unlocked ? [Pipewire.defaultAudioSink, root.inputNode].filter(node => node != null) : []
    }

    function media(action) {
        if (action === "previous" && mediaPlayer?.canGoPrevious) mediaPlayer.previous()
        else if (action === "next" && mediaPlayer?.canGoNext) mediaPlayer.next()
        else if (action === "toggle" && mediaPlayer?.canTogglePlaying) mediaPlayer.togglePlaying()
    }

    function refresh() {
        if (!unlocked) return
        retryUsed = false
        if (routes.running) routes.write("\n")
        else routes.running = true
        disk.running = true
    }

    function routeExited() {
        network = null
        if (!unlocked || retryUsed) return
        retryUsed = true
        Qt.callLater(() => {
            if (unlocked && retryUsed && !routes.running) routes.running = true
        })
    }

    onUnlockedChanged: {
        retryUsed = false
        routes.running = unlocked
        if (unlocked) disk.running = true
        else network = null
    }
    onInterfaceNameChanged: traffic = null
    onSamplingChanged: {
        if (sampling) return
        previousCpu = null
        traffic = null
        gpuMHz = -1
    }

    FileView {
        readonly property string runtimeDirectory: Quickshell.env("XDG_RUNTIME_DIR") ?? ""
        path: runtimeDirectory ? runtimeDirectory + "/workstation-screen-locked" : ""
        printErrors: false
        preload: false
        blockAllReads: true
        watchChanges: true
        Component.onCompleted: text()
        onFileChanged: {
            reload()
            text()
        }
        onLoaded: root.locked = true
        onLoadFailed: error => root.locked = error !== FileViewError.FileNotFound
    }

    Timer {
        running: root.sampling
        interval: 2000
        repeat: true
        onTriggered: {
            cpuStat.reload()
            memoryInfo.reload()
            if (!disk.running && Readings.diskDue(Date.now(), disk.lastUpdate)) disk.running = true
            if (root.interfaceName) netDev.reload()
            if (root.gpuPath) gpuClock.reload()
            if (root.mediaPlayer?.isPlaying && root.mediaPlayer.positionSupported)
                root.mediaPlayer.positionChanged()
        }
    }

    FileView {
        path: root.enabled ? "/proc/cpuinfo" : ""
        onLoaded: root.cpuModel = Readings.cpuName(text())
    }

    FileView {
        id: cpuStat
        path: root.sampling ? "/proc/stat" : ""
        onLoaded: {
            if (!root.sampling) return
            const fields = text().split("\n", 1)[0].trim().split(/\s+/).slice(1, 9).map(Number)
            if (fields.length !== 8 || fields.some(value => !Number.isFinite(value))) return
            const total = fields.reduce((a, b) => a + b, 0)
            const idle = fields[3] + fields[4]
            const previous = root.previousCpu
            const delta = previous ? total - previous.total : 0
            if (delta > 0) root.cpu = Math.min(1, Math.max(0, 1 - (idle - previous.idle) / delta))
            root.previousCpu = { total, idle }
        }
    }

    FileView {
        id: memoryInfo
        path: root.sampling ? "/proc/meminfo" : ""
        onLoaded: {
            if (!root.sampling) return
            const data = text()
            const free = Number(data.match(/^MemAvailable:\s+(\d+)/m)?.[1])
            const capacity = Number(data.match(/^MemTotal:\s+(\d+)/m)?.[1])
            if (!Number.isFinite(free) || !Number.isFinite(capacity) || capacity <= 0) return
            root.availableGiB = free / 1048576
            root.memoryRatio = Math.min(1, free / capacity)
        }
    }

    Process {
        id: routes
        command: ["workstation-network-status"]
        stdinEnabled: true
        stdout: SplitParser {
            onRead: line => {
                if (!root.unlocked) return
                const [status, interfaceName = ""] = line.split("\t", 2)
                switch (status) {
                    case "wireless": root.network = { type: "wireless", interfaceName }; break
                    case "connected": root.network = { type: "connected", interfaceName }; break
                    case "disconnected": root.network = { type: "disconnected" }; break
                }
            }
        }
        onExited: root.routeExited()
    }

    FileView {
        id: netDev
        path: root.sampling && root.interfaceName ? "/proc/net/dev" : ""
        printErrors: false
        onLoaded: {
            if (!root.sampling) return
            root.traffic = Readings.traffic(text(), root.interfaceName, Date.now(), root.traffic)
        }
        onLoadFailed: root.traffic = null
    }

    Process {
        command: ["sh", "-c", "cd /sys/class/drm && printf '%s\\n' card[0-9]*/gt/gt0/rps_act_freq_mhz card[0-9]*/device/tile0/gt0/freq0/act_freq card[0-9]*/device/gpu_busy_percent card[0-9]*"]
        running: root.enabled
        stdout: StdioCollector {
            onStreamFinished: root.card = Readings.primaryCard(text)
        }
    }

    FileView {
        path: root.card ? root.card + "/device/uevent" : ""
        printErrors: false
        onLoaded: {
            const info = text()
            const telemetry = Readings.gpuTelemetry(root.card, info)
            root.gpu = Readings.gpuName(info)
            root.gpuPath = telemetry.path
            root.gpuMaxPath = telemetry.maxPath
            root.gpuUnit = telemetry.unit
            root.gpuMaxMHz = -1
        }
    }

    FileView {
        path: root.gpuMaxPath
        printErrors: false
        onLoaded: root.gpuMaxMHz = Readings.readClock(text())
        onLoadFailed: root.gpuMaxMHz = -1
    }

    FileView {
        id: gpuClock
        path: root.sampling ? root.gpuPath : ""
        printErrors: false
        onLoaded: {
            if (!root.sampling) return
            root.gpuMHz = Readings.readClock(text())
        }
        onLoadFailed: root.gpuMHz = -1
    }

    Process {
        id: disk
        property double lastUpdate: 0
        onRunningChanged: if (running) lastUpdate = Date.now()
        command: ["df", "-P", "-T", "/"]
        stdout: StdioCollector {
            onStreamFinished: {
                const lines = text.trim().split("\n")
                const values = lines[lines.length - 1].split(/\s+/)
                const used = parseInt(values?.[5], 10)
                if (!values || !Number.isFinite(used)) return
                root.fileSystem = values[1]
                root.diskUsed = used / 100
            }
        }
    }
}
