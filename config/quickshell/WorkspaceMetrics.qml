import Quickshell
import QtQuick
import Quickshell.Io
import Quickshell.Services.UPower

Scope {
    id: root
    required property bool enabled
    property var previousCpu: null
    property real cpu: -1
    property real availableGiB: -1
    property real diskUsed: -1
    property string fileSystem: ""
    property string networkType: ""
    property string gpu: ""
    readonly property var power: UPower.displayDevice
    readonly property real battery: power?.ready && power?.isLaptopBattery ? power.percentage : -1

    function refresh() {
        if (!enabled) return
        previousCpu = null
        cpuStat.reload()
        memoryInfo.reload()
        routes.reload()
        disk.running = true
        cpuFollowUp.restart()
    }

    onEnabledChanged: {
        if (enabled) refresh()
        else cpuFollowUp.stop()
    }

    Timer {
        id: cpuFollowUp
        interval: 1000
        repeat: false
        onTriggered: cpuStat.reload()
    }

    FileView {
        id: cpuStat
        path: "/proc/stat"
        onLoaded: {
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
        path: "/proc/meminfo"
        onLoaded: {
            const available = text().match(/^MemAvailable:\s+(\d+)/m)
            if (available) root.availableGiB = Number(available[1]) / 1048576
        }
    }

    FileView {
        id: routes
        path: "/proc/net/route"
        onLoaded: {
            const connected = text().split("\n").slice(1).some(line => {
                const [iface, destination, , flags] = line.trim().split(/\s+/)
                if (!iface || destination !== "00000000" || !(parseInt(flags, 16) & 1)) return false
                root.networkType = iface.startsWith("wl") ? "無線" : "接続"
                return true
            })
            if (!connected) root.networkType = "切断"
        }
    }

    FileView {
        path: "/sys/class/drm/card0/device/vendor"
        printErrors: false
        onLoaded: if (text().trim() === "0x8086") root.gpu = "Intel iGPU"
    }

    FileView {
        path: "/sys/class/drm/card1/device/vendor"
        printErrors: false
        onLoaded: if (text().trim() === "0x8086") root.gpu = "Intel iGPU"
    }

    Process {
        id: disk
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
