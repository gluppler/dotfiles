import QtQml
import Quickshell
import Quickshell.Io

Scope {
    id: root
    required property var target
    property var capture: null
    readonly property var heights: target && capture && !capture.stopping && capture.sink === target
        ? capture.heights : []

    function startCapture() {
        if (target && !capture)
            capture = captureComponent.createObject(root, { sink: target, sinkName: target.name })
    }

    function parseFrame(line) {
        const fields = line.trim().split(";")
        if (fields[fields.length - 1] === "") fields.pop()
        if (fields.length !== 16) return null
        const heights = []
        for (const field of fields) {
            if (!/^[0-9]{1,3}$/.test(field)) return null
            const height = Number(field)
            if (height > 100) return null
            heights.push(height)
        }
        return heights
    }

    onTargetChanged: {
        if (capture && (!target || capture.sink !== target) && !capture.stopping) {
            capture.stopping = true
            capture.running = false
        }
        if (target) Qt.callLater(startCapture)
    }
    Component.onCompleted: if (target) Qt.callLater(startCapture)

    Component {
        id: captureComponent

        Process {
            id: process
            required property var sink
            required property string sinkName
            property bool stopping: false
            property var heights: []
            command: ["@cava@", "-p", "@spectrumConfig@"]
            environment: ({
                XDG_CONFIG_HOME: "/dev/null",
                PIPEWIRE_NODE: sinkName,
                PIPEWIRE_PROPS: "stream.capture.sink=true node.dont-fallback=true node.dont-move=true node.name=workstation-spectrum"
            })
            running: true
            stdout: SplitParser {
                onRead: line => {
                    if (!process.running || process.stopping) return
                    const frame = root.parseFrame(line)
                    if (frame) process.heights = frame
                }
            }
            onRunningChanged: if (!running) {
                root.capture = null
                if (stopping) Qt.callLater(root.startCapture)
                destroy()
            }
        }
    }
}
