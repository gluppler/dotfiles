import QtQuick
import QtQuick.Layouts
import Quickshell.Bluetooth
import Quickshell.Io
import Quickshell.Services.Pipewire

Rectangle {
    id: root
    required property var theme
    required property var adapter
    property var soundCue: null
    property bool open: true
    property bool reducedMotion: false
    property real shown: 0
    property real confirmLeft: 0
    property int sectionIndex: 0
    property int selectedIndex: 0
    property int pendingConfirmIndex: -1
    property bool keyMapOpen: false
    property string queryKey: ""
    property string result: ""
    property string shownDescription: ""
    property string selectedDeviceKey: ""
    property var wifiNetworks: []
    property string usbName: ""
    property string requestedSection: ""
    readonly property bool usbSelected: open && !keyMapOpen && action?.action === "usb-boot"

    onUsbSelectedChanged: {
        if (usbSelected) refreshUsbName()
        else {
            usbName = ""
            usbProbe.pending = false
            usbProbe.running = false
        }
    }

    function refreshUsbName() {
        if (!usbSelected) return
        if (usbProbe.running) usbProbe.pending = true
        else usbProbe.running = true
    }

    Process {
        id: usbProbe
        property bool pending: false
        command: ["timeout", "4s", "kh-boot-usb", "--device-name"]
        stdout: StdioCollector { id: usbNameOutput }
        onExited: function(code) {
            if (!root.usbSelected) return
            root.usbName = code === 0 ? usbNameOutput.text.trim() : ""
            if (pending) {
                pending = false
                Qt.callLater(root.refreshUsbName)
            }
        }
    }

    Process {
        running: root.usbSelected
        command: ["udevadm", "monitor", "--udev", "--subsystem-match=block"]
        stdout: SplitParser {
            onRead: line => {
                const message = line.trim()
                if (message.startsWith("UDEV - ") || message.endsWith("(block)")) root.refreshUsbName()
            }
        }
    }
    readonly property var selectedWifi: wifiNetworks.find(network => network.path === selectedDeviceKey)
    required property date now
    readonly property real unit: Math.min(width, height * 16 / 9) / 100
    readonly property real rowHeight: Math.max(28, unit * 2.4)
    readonly property real rowPitch: rowHeight + unit * 0.32
    readonly property string menuFont: theme.fontData || theme.fontMenu || theme.fontUi
    readonly property var audioSink: Pipewire.defaultAudioSink
    readonly property var audio: audioSink?.audio ?? null
    readonly property var audioOutputs: open && action?.action === "output" && Pipewire.ready
        ? Pipewire.nodes.values.filter(node => node.audio && node.isSink && !node.isStream) : []
    readonly property var selectedOutput: selectedDeviceKey
        ? audioOutputs.find(node => node.name === selectedDeviceKey)
        : audioOutputs.find(node => node === audioSink) ?? audioOutputs[0]
    readonly property var bluetoothAdapter: open && section?.label === "Bluetooth" ? Bluetooth.defaultAdapter : null
    readonly property var pairedDevices: bluetoothAdapter?.devices.values.filter(device => device.paired && !device.blocked) ?? []
    readonly property var selectedBluetoothDevice: selectedDeviceKey
        ? pairedDevices.find(device => device.dbusPath === selectedDeviceKey) : pairedDevices[0]
    readonly property string selectionKey: sectionIndex + ":" + selectedIndex
    readonly property var sections: [
        { label: "Status", title: "状態", slots: [
            { label: "Key Map", title: "キー配置", desc: "Show workstation keyboard shortcuts", action: "keymap" },
            { label: "User services", title: "稼働状態", desc: "List active user services", action: "inspect",
              command: ["systemctl", "--user", "list-units", "--type=service", "--state=running", "--no-pager", "--no-legend"] }
        ] },
        { label: "Audio", title: "音声", slots: [
            { label: "Output device", title: "出力先", desc: "Choose with ← / →, then press Enter to use the selected output", action: "output" },
            { label: "Output volume", title: "音量", desc: "Change the default output volume with ← / → or H / L", action: "volume" },
            { label: "Mute output", title: "消音", desc: "Toggle mute on the default output", action: "mute" }
        ] },
        { label: "Network", title: "通信", slots: [
            { label: "Network links", title: "接続状態", desc: "Read link state from systemd-networkd", action: "inspect",
              command: ["networkctl", "list", "--no-pager"] },
            { label: "Saved Wi-Fi", title: "保存済み Wi-Fi", desc: "Enter lists visible saved networks. Choose with ← / →, press Enter to connect, or R to reload.", action: "wifi" },
            { label: "Wireless setup", title: "無線設定", desc: "Open iwd in a terminal to scan or join a new Wi-Fi network",
              command: ["foot", "--hold", "-e", "iwctl"] },
            { label: "VPN status", title: "VPN 状態", desc: "Show the active VPN provider", action: "inspect",
              command: ["vpn-switch", "status"] },
            { label: "VPN menu", title: "VPN 接続・切断", desc: "Open the keyboard menu for Tailscale and VPN disconnect",
              command: ["foot", "--hold", "-e", "vpn-switch", "menu"] }
        ] },
        { label: "Bluetooth", title: "機器", slots: [
            { label: "Adapter power", title: "Bluetooth 電源", desc: "Turn Bluetooth on or off. Turning it off disconnects devices.", action: "bluetooth-power", confirm: true },
            { label: "Paired devices", title: "登録機器", desc: "Choose with ← / →. Press Enter to connect or disconnect.", action: "bluetooth-device" },
            { label: "Pair a device", title: "機器登録", desc: "Open bluetoothctl in a terminal to pair a new device",
              command: ["foot", "--hold", "-e", "bluetoothctl"] }
        ] },
        { label: "Display", title: "表示", slots: [
            { label: "Reduced Motion", title: "動作軽減", desc: "Stop travel and keep colour and state changes", action: "motion" },
            { label: "Outputs", title: "画面情報", desc: "Show connected displays and their modes. Mod+Alt+← / → focuses a monitor.", action: "inspect",
              command: ["niri", "msg", "outputs"] }
        ] },
        { label: "Save Point", title: "保存", slots: [
            { label: "Booted system", title: "起動状態", desc: "Read the active NixOS version and revision", action: "inspect",
              command: ["nixos-version", "--json"] },
            { label: "Last backup", title: "保存日", desc: "Read the latest backup time from the configured Restic repository",
              action: "inspect", timeout: "15s",
              command: ["bash", "-o", "pipefail", "-c", "restic snapshots --no-lock --json latest | jq -er '.[0].time'"] }
        ] },
        { label: "Power", title: "電源", slots: [
            { label: "Lock", title: "施錠", desc: "Lock the session", command: ["systemctl", "--user", "start", "swaylock.service"] },
            { label: "Log Out", title: "作業終了", desc: "Exit Niri and return to the greeter", confirm: true,
              command: ["niri", "msg", "action", "quit", "--skip-confirmation"] },
            { label: "Suspend", title: "待機", desc: "Lock the session and suspend to RAM",
              command: ["sh", "-c", "systemctl --user start swaylock.service && systemctl suspend"] },
            { label: "Reboot", title: "再起動", desc: "Restart the system", confirm: true, command: ["systemctl", "reboot"] },
            { label: "Power Off", title: "終了", desc: "Shut down the system", confirm: true, command: ["systemctl", "poweroff"] },
            { label: "USB Boot", title: "USB 起動", desc: "Open the keyboard chooser for an attached live USB", action: "usb-boot",
              command: ["foot", "--hold", "-e", "kh-boot-usb"] }
        ] }
    ]
    readonly property var section: sections[sectionIndex]
    readonly property var slots: section.slots
    readonly property var action: slots[selectedIndex]
    signal closeRequested()
    signal motionToggled()
    signal hidden()

    focus: true
    color: Qt.alpha(theme.surface0, 0.69)
    opacity: shown

    Behavior on shown {
        NumberAnimation {
            duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.open ? Easing.OutExpo : Easing.InCubic
        }
    }

    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: {
        pendingConfirmIndex = -1
        if (open) {
            openRequestedSection()
            forceActiveFocus()
        } else {
            clearSelectionFeedback()
            inspect.running = false
        }
    }

    Component.onCompleted: {
        shown = Qt.binding(function() { return root.open ? 1 : 0 })
        openRequestedSection()
        shownDescription = action.desc
        if (!open) hidden()
        forceActiveFocus()
    }

    onActionChanged: if (open && action) descriptionSwap.restart()
    onRequestedSectionChanged: if (open) openRequestedSection()
    onBluetoothAdapterChanged: {
        pendingConfirmIndex = -1
        selectedDeviceKey = ""
    }

    SequentialAnimation {
        id: descriptionSwap
        NumberAnimation { target: actionDescription; property: "opacity"; to: 0; duration: root.reducedMotion ? 0 : 70 }
        ScriptAction { script: root.shownDescription = root.action.desc }
        NumberAnimation { target: actionDescription; property: "opacity"; to: 1; duration: root.reducedMotion ? 0 : 90 }
    }

    onPendingConfirmIndexChanged: {
        if (pendingConfirmIndex >= 0) {
            confirmCountdown.restart()
        } else {
            confirmCountdown.stop()
            confirmLeft = 0
        }
    }

    NumberAnimation {
        id: confirmCountdown
        target: root
        property: "confirmLeft"
        from: 1
        to: 0
        duration: 3000
        onFinished: root.pendingConfirmIndex = -1
    }

    PwObjectTracker {
        objects: root.open && root.section.label === "Audio" && root.audioSink ? [root.audioSink] : []
    }

    Process {
        id: inspect
        property string operation: ""
        environment: ({ SYSTEMD_COLORS: "0", SYSTEMD_PAGER: "cat", NO_COLOR: "1" })
        stdout: StdioCollector { id: stdout }
        stderr: StdioCollector { id: stderr }
        onExited: function(code) {
            if (root.open && root.queryKey === root.selectionKey) {
                const message = (code === 0 ? stdout.text : stderr.text || stdout.text).trim().slice(0, 4096)
                if (code === 0 && operation === "wifi-list") {
                    root.readWifiNetworks(stdout.text)
                } else if (code === 0 && operation === "wifi-connect") {
                    root.result = "Connected. Press R to refresh."
                } else {
                    root.result = message || (code === 0 ? "No entries returned" : "The selected service is unavailable")
                }
            }
            root.queryKey = ""
        }
    }

    function clearSelectionFeedback() {
        pendingConfirmIndex = -1
        keyMapOpen = false
        selectedDeviceKey = ""
        queryKey = ""
        result = ""
        wifiNetworks = []
        work.contentY = 0
    }

    function openRequestedSection() {
        const index = sections.findIndex(entry => entry.label === requestedSection)
        if (index >= 0 && index !== sectionIndex) selectSection(index)
    }

    function selectSection(index) {
        clearSelectionFeedback()
        selectedIndex = 0
        sectionIndex = index
    }

    function moveSelection(step) {
        if (keyMapOpen) return
        clearSelectionFeedback()
        selectedIndex = (selectedIndex + step + slots.length) % slots.length
    }

    function nextDevice(items, current, step) {
        const index = items.indexOf(current)
        return items[index < 0 ? 0 : (index + step + items.length) % items.length]
    }

    function adjustSelection(step) {
        if (action.action === "output") {
            selectedDeviceKey = nextDevice(audioOutputs, selectedOutput, step)?.name ?? ""
            return
        }
        if (action.action === "bluetooth-device" && bluetoothAdapter?.enabled) {
            selectedDeviceKey = nextDevice(pairedDevices, selectedBluetoothDevice, step)?.dbusPath ?? ""
            return
        }
        if (action.action === "wifi") {
            if (inspect.running) return
            selectedDeviceKey = nextDevice(wifiNetworks, selectedWifi, step)?.path ?? ""
            return
        }
        if (action.action !== "volume" || !audio) return
        audio.volume = Math.min(1, Math.max(0, audio.volume + step * 0.05))
    }

    function outputSummary() {
        if (!Pipewire.ready) return "Connecting to PipeWire…"
        if (!audioOutputs.length) return "No audio output available"
        const rows = audioOutputs.map(node => {
            const status = node === audioSink ? " · Active" : node === Pipewire.preferredDefaultAudioSink ? " · Preferred" : ""
            const label = node.description || node.nickname || node.name
            return (node === selectedOutput ? "> " : "  ") + label + status
        })
        if (!selectedOutput) rows.unshift("Selected output disconnected. Choose again.")
        return rows.join("\n")
    }

    function readWifiNetworks(payload) {
        wifiNetworks = []
        try {
            const reply = JSON.parse(payload)
            if (reply.type !== "a{oa{sa{sv}}}" || !reply.data?.[0]) throw new Error("Unexpected iwd data")
            const objects = reply.data[0]
            const networks = []
            const iwdPath = /^\/net\/connman\/iwd\/(?:[A-Za-z0-9_]+\/)*[A-Za-z0-9_]+$/
            for (const path of Object.keys(objects)) {
                const properties = objects[path]?.["net.connman.iwd.Network"]
                const profile = properties?.KnownNetwork
                if (!iwdPath.test(path) || profile?.type !== "o" || typeof profile.data !== "string"
                    || !iwdPath.test(profile.data) || typeof properties.Name?.data !== "string") continue
                networks.push({ path, name: properties.Name.data, connected: properties.Connected?.data === true })
            }
            wifiNetworks = networks
            result = wifiNetworks.length ? "Choose a visible saved network" : "No saved networks are visible"
        } catch (error) {
            result = "iwd returned an unreadable network list"
        }
    }

    function runInspection(command, operation, status, seconds) {
        if (inspect.running) return
        queryKey = selectionKey
        result = status
        inspect.operation = operation
        inspect.command = ["timeout", seconds].concat(command)
        inspect.running = true
    }

    function listWifiNetworks() {
        if (inspect.running) return
        selectedDeviceKey = ""
        wifiNetworks = []
        runInspection(["busctl", "--system", "--json=short", "call", "net.connman.iwd", "/",
            "org.freedesktop.DBus.ObjectManager", "GetManagedObjects"], "wifi-list", "Reading saved networks…", "4s")
    }

    function bluetoothSummary() {
        if (!bluetoothAdapter) return "No Bluetooth adapter available"
        if (action.action === "bluetooth-power")
            return bluetoothAdapter.name + " · " + BluetoothAdapterState.toString(bluetoothAdapter.state)
        if (!bluetoothAdapter.enabled) return "Bluetooth is off"
        if (!pairedDevices.length) return "No paired Bluetooth devices"
        const rows = pairedDevices.map(device => (device === selectedBluetoothDevice ? "> " : "  ")
            + device.name + " · " + BluetoothDeviceState.toString(device.state))
        if (!selectedBluetoothDevice) rows.unshift("Selected device disappeared. Choose again.")
        return rows.join("\n")
    }

    function triggerSlot() {
        if (keyMapOpen) return
        const item = action
        if (item.action === "bluetooth-power") {
            const state = bluetoothAdapter?.state
            if (state !== BluetoothAdapterState.Enabled && state !== BluetoothAdapterState.Disabled) return
        }
        if (item.confirm && pendingConfirmIndex !== selectedIndex) {
            pendingConfirmIndex = selectedIndex
            return
        }
        if (soundCue) soundCue.play("button-pressed")
        switch (item.action) {
        case "keymap": keyMapOpen = !keyMapOpen; break
        case "motion": motionToggled(); break
        case "output": if (selectedOutput) Pipewire.preferredDefaultAudioSink = selectedOutput; break
        case "bluetooth-power":
            bluetoothAdapter.enabled = !bluetoothAdapter.enabled
            pendingConfirmIndex = -1
            break
        case "bluetooth-device":
            if (bluetoothAdapter?.enabled && selectedBluetoothDevice) {
                const state = selectedBluetoothDevice.state
                if (state === BluetoothDeviceState.Connected) selectedBluetoothDevice.disconnect()
                if (state === BluetoothDeviceState.Disconnected) selectedBluetoothDevice.connect()
            }
            break
        case "wifi":
            if (selectedWifi) {
                runInspection(["busctl", "--system", "call", "net.connman.iwd", selectedWifi.path,
                    "net.connman.iwd.Network", "Connect"], "wifi-connect", "Connecting to " + selectedWifi.name + "…", "25s")
            } else listWifiNetworks()
            break
        case "mute": if (audio) audio.muted = !audio.muted; break
        case "volume": break
        case "inspect":
            runInspection(item.command, "inspect", "Reading…", item.timeout || "4s")
            break
        default:
            if (adapter) adapter.spawnCommand(item.command)
            pendingConfirmIndex = -1
            closeRequested()
        }
    }

    Keys.onUpPressed: moveSelection(-1)
    Keys.onDownPressed: moveSelection(1)
    Keys.onLeftPressed: adjustSelection(-1)
    Keys.onRightPressed: adjustSelection(1)
    function dismiss() {
        if (keyMapOpen) {
            keyMapOpen = false
            work.contentY = 0
        } else if (pendingConfirmIndex >= 0) {
            pendingConfirmIndex = -1
        } else {
            closeRequested()
        }
    }
    Keys.onEscapePressed: function(event) { if (!event.isAutoRepeat) dismiss() }
    Keys.onPressed: function(event) {
        const modifiers = event.modifiers & ~Qt.KeypadModifier
        const tab = event.key === Qt.Key_Tab || event.key === Qt.Key_Backtab
        if (modifiers !== Qt.NoModifier && !(tab && modifiers === Qt.ShiftModifier)) return
        switch (event.key) {
        case Qt.Key_Return:
        case Qt.Key_Enter:
            if (!event.isAutoRepeat) triggerSlot()
            break
        case Qt.Key_Tab:
        case Qt.Key_Backtab:
            const step = event.key === Qt.Key_Backtab || (event.modifiers & Qt.ShiftModifier) ? -1 : 1
            if (!keyMapOpen) selectSection((sectionIndex + step + sections.length) % sections.length)
            break
        case Qt.Key_J: moveSelection(1); break
        case Qt.Key_K: moveSelection(-1); break
        case Qt.Key_H:
        case Qt.Key_L:
            if (!keyMapOpen && ["output", "volume", "bluetooth-device", "wifi"].includes(action.action)) {
                adjustSelection(event.key === Qt.Key_L ? 1 : -1)
            } else if (!event.isAutoRepeat) {
                if (event.key === Qt.Key_H) dismiss()
                else triggerSlot()
            }
            break
        case Qt.Key_R:
            if (keyMapOpen || action.action !== "wifi" || event.isAutoRepeat) return
            listWifiNetworks()
            break
        case Qt.Key_PageUp: work.contentY = Math.max(0, work.contentY - work.height); break
        case Qt.Key_PageDown: work.contentY = Math.max(0, Math.min(work.contentHeight - work.height, work.contentY + work.height)); break
        default: return
        }
        event.accepted = true
    }

    Rectangle {
        id: stage
        anchors.fill: parent
        anchors.margins: root.unit
        transform: Translate { y: root.reducedMotion ? 0 : (1 - root.shown) * root.unit * 0.5 }
        color: root.theme.lightCanvas
        border.color: root.theme.accentMutedGold
        radius: root.theme.radius
        clip: true

        Image {
            anchors.fill: parent
            source: root.theme.defaultWallpaper ?? ""
            sourceSize.width: Math.min(1280, Math.ceil(width))
            fillMode: Image.PreserveAspectCrop
            asynchronous: true
            cache: false
            opacity: 0.24
        }

        Rectangle {
            anchors.fill: parent
            gradient: Gradient {
                orientation: Gradient.Horizontal
                GradientStop { position: 0.37; color: root.theme.lightCanvas }
                GradientStop { position: 1; color: Qt.alpha(root.theme.lightWatermark, 0.25) }
            }
        }

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: stage.border.width
            spacing: 0

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: root.rowHeight * 1.25
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: root.theme.surface0 }
                    GradientStop { position: 1; color: root.theme.surface2 }
                }

                Text {
                    anchors.left: parent.left
                    anchors.leftMargin: root.unit * 1.3
                    anchors.verticalCenter: parent.verticalCenter
                    text: "一時停止"
                    color: root.theme.textHighlight
                    font.family: root.menuFont
                    font.pixelSize: Math.max(16, root.unit * 1.26)
                }
                Text {
                    anchors.centerIn: parent
                    text: Qt.formatTime(root.now, "HH:mm")
                    color: root.theme.textPrimary
                    font.family: root.menuFont
                    font.pixelSize: Math.max(12, root.unit * 0.88)
                }
                Rectangle {
                    anchors.bottom: parent.bottom
                    width: parent.width
                    height: 1
                    color: root.theme.accentMutedGold
                }
            }

            Item {
                Layout.fillWidth: true
                Layout.preferredHeight: tabs.height + root.unit * 1.35
                Rectangle {
                    anchors.bottom: parent.bottom
                    width: parent.width
                    height: 1
                    color: root.theme.lightRule
                }
                RowLayout {
                    id: tabs
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.margins: root.unit * 1.3
                    y: root.unit * 0.75
                    height: root.rowHeight
                    spacing: root.unit * 0.62

                    Repeater {
                        id: tabsModel
                        model: root.sections
                        delegate: Rectangle {
                            required property var modelData
                            required property int index
                            readonly property bool selected: index === root.sectionIndex
                            Layout.fillWidth: true
                            Layout.preferredWidth: 1
                            Layout.fillHeight: true
                            color: selected ? root.theme.surface2 : Qt.alpha(root.theme.border, 0.14)
                            Behavior on color { ColorAnimation { duration: root.reducedMotion ? 0 : 120 } }

                            Text {
                                anchors.centerIn: parent
                                text: parent.modelData.title
                                color: parent.selected ? root.theme.textHighlight : root.theme.lightTextActive
                                font.family: root.menuFont
                                font.pixelSize: Math.max(12, root.unit * 0.95)
                            }
                            TapHandler {
                                onTapped: {
                                    root.selectSection(index)
                                    root.forceActiveFocus()
                                }
                            }
                        }
                    }
                }
                Rectangle {
                    anchors.bottom: parent.bottom
                    x: tabs.x + (tabsModel.itemAt(root.sectionIndex)?.x ?? 0)
                    width: tabsModel.itemAt(root.sectionIndex)?.width ?? 0
                    height: Math.max(2, root.unit * 0.2)
                    color: root.theme.accentInfo
                    Behavior on x { NumberAnimation { duration: root.reducedMotion ? 0 : 160; easing.type: Easing.OutExpo } }
                }
            }

            ColumnLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.margins: root.unit * 1.8
                spacing: root.unit * 0.7

                Text {
                    Layout.fillWidth: true
                    text: root.section.title
                    color: root.theme.lightTextActive
                    font.family: root.menuFont
                    font.pixelSize: Math.max(22, root.unit * 2.05)
                }
                Text {
                    Layout.fillWidth: true
                    Layout.bottomMargin: root.unit * 0.7
                    text: "↑ / ↓ · 項目選択"
                    color: root.theme.lightTextActive
                    font.family: root.menuFont
                    font.pixelSize: Math.max(12, root.unit)
                }

                Item {
                    id: body
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    readonly property real gap: root.unit * 1.4

                    Item {
                        id: list
                        width: body.width * 0.18
                        height: root.slots.length * root.rowPitch
                        Rectangle {
                            id: slab
                            width: parent.width
                            height: root.rowHeight
                            y: root.selectedIndex * root.rowPitch
                            gradient: Gradient {
                                orientation: Gradient.Horizontal
                                GradientStop { position: 0; color: root.pendingConfirmIndex >= 0 ? root.theme.stateDanger : root.theme.lightSelectBarStart }
                                GradientStop { position: 1; color: root.theme.lightSelectBarMid }
                            }
                            Behavior on y {
                                NumberAnimation { duration: root.reducedMotion ? 0 : 160; easing.type: Easing.OutExpo }
                            }
                        }

                        Column {
                            anchors.fill: parent
                            spacing: root.rowPitch - root.rowHeight
                            Repeater {
                                model: root.slots
                                delegate: Rectangle {
                                    required property var modelData
                                    required property int index
                                    readonly property bool selected: index === root.selectedIndex
                                    width: list.width
                                    height: root.rowHeight
                                    color: selected ? "transparent" : Qt.alpha(root.theme.border, 0.14)

                                    Rectangle {
                                        width: Math.max(1, root.unit * 0.17)
                                        height: parent.height
                                        color: parent.selected ? root.theme.accentMutedGold : root.theme.border
                                    }
                                    Text {
                                        anchors.fill: parent
                                        leftPadding: root.rowHeight * 0.95
                                        rightPadding: root.unit * 0.3
                                        verticalAlignment: Text.AlignVCenter
                                        text: parent.modelData.title
                                        elide: Text.ElideRight
                                        color: root.theme.lightTextActive
                                        font.family: root.menuFont
                                        font.pixelSize: Math.max(12, root.unit * 0.95)
                                    }
                                    TapHandler {
                                        onTapped: {
                                            if (root.keyMapOpen) return
                                            if (index === root.selectedIndex) {
                                                root.triggerSlot()
                                            } else {
                                                root.clearSelectionFeedback()
                                                root.selectedIndex = index
                                            }
                                            root.forceActiveFocus()
                                        }
                                    }
                                }
                            }
                        }

                    Image {
                        id: pauseGloveCursor
                        x: root.unit * 0.18
                        y: slab.y + (slab.height - height) / 2
                        width: root.rowHeight * 0.75
                        height: width * 0.75
                        source: root.theme.menuGlove ?? ""
                        fillMode: Image.PreserveAspectFit
                        mipmap: true
                        sourceSize.width: Math.ceil(width * 2)
                    }
                    }

                    ColumnLayout {
                        id: summary
                        anchors.left: list.right
                        anchors.leftMargin: body.gap
                        width: body.width * 0.21
                        spacing: root.unit * 0.55
                        Text {
                            Layout.fillWidth: true
                            text: root.action.title + " · " + root.action.label
                            wrapMode: Text.Wrap
                            color: root.theme.lightTextActive
                            font.family: root.menuFont
                            font.pixelSize: Math.max(12, root.unit * 0.95)
                        }
                        Text {
                            id: actionDescription
                            Layout.fillWidth: true
                            text: root.shownDescription
                            wrapMode: Text.Wrap
                            color: root.theme.lightTextActive
                            font.family: root.theme.fontUi
                            font.pixelSize: Math.max(12, root.unit)
                        }
                    }

                    Rectangle {
                        anchors.left: summary.right
                        anchors.leftMargin: body.gap
                        anchors.right: parent.right
                        height: Math.min(body.height, workHeader.height + details.implicitHeight + root.unit * 1.7)
                        color: root.theme.lightCanvas
                        border.color: root.theme.lightRule
                        radius: root.theme.radius
                        clip: true

                        ColumnLayout {
                            anchors.fill: parent
                            spacing: 0

                            Rectangle {
                                id: workHeader
                                Layout.fillWidth: true
                                Layout.preferredHeight: root.rowHeight
                                gradient: Gradient {
                                    orientation: Gradient.Horizontal
                                    GradientStop { position: 0; color: root.theme.surface1 }
                                    GradientStop { position: 1; color: root.theme.surface3 }
                                }

                                Text {
                                    anchors.left: parent.left
                                    anchors.leftMargin: root.unit
                                    anchors.verticalCenter: parent.verticalCenter
                                    text: root.action.title
                                    color: root.theme.textPrimary
                                    font.family: root.menuFont
                                    font.pixelSize: Math.max(12, root.unit * 0.95)
                                }
                            }

                            Flickable {
                                id: work
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                clip: true
                                contentHeight: details.implicitHeight + root.unit * 1.3
                                boundsBehavior: Flickable.StopAtBounds

                                Text {
                                    id: details
                                    x: root.unit
                                    y: root.unit * 0.65
                                    width: Math.max(0, work.width - 2 * x)
                                    text: {
                                        if (root.pendingConfirmIndex >= 0) return "Press Enter or L again within 3 s, or Esc to cancel"
                                        if (root.keyMapOpen) return root.keyMapText
                                        if (root.action.action === "usb-boot") return root.usbName || "USB 起動先なし"
                                        if (root.action.action === "output") return root.outputSummary()
                                        if (root.action.action === "bluetooth-device" || root.action.action === "bluetooth-power")
                                            return root.bluetoothSummary()
                                        if (root.action.action === "wifi" && root.wifiNetworks.length) {
                                            return root.result + "\n\n" + root.wifiNetworks.map(network =>
                                                (network === root.selectedWifi ? "> " : "  ") + network.name + (network.connected ? " · Connected" : "")).join("\n")
                                        }
                                        if (root.section.label === "Audio") {
                                            if (!root.audio) return "No audio output available"
                                            return (root.audioSink.description || "Default output") + "\n"
                                                + Math.round(root.audio.volume * 100) + "% · "
                                                + (root.audio.muted ? "Muted" : "Unmuted")
                                        }
                                        if (root.action.action === "motion") return root.reducedMotion ? "Reduced motion on" : "Reduced motion off"
                                        return root.result || "Enter · 決定"
                                    }
                                    wrapMode: Text.Wrap
                                    textFormat: Text.PlainText
                                    color: root.theme.lightTextActive
                                    font.family: root.theme.fontMono
                                    font.pixelSize: Math.max(12, root.unit * 0.86)
                                }
                            }

                            Rectangle {
                                Layout.preferredWidth: parent.width * root.confirmLeft
                                Layout.preferredHeight: Math.max(2, root.unit * 0.12)
                                visible: root.pendingConfirmIndex >= 0
                                color: root.theme.stateDanger
                            }
                        }
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: root.rowHeight * 1.25
                color: root.theme.lightWatermark

                Rectangle {
                    width: parent.width
                    height: 1
                    color: root.theme.lightRule
                }
                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: root.unit * 1.3
                    anchors.rightMargin: root.unit * 1.3
                    spacing: root.unit

                    Text {
                        Layout.fillWidth: true
                        text: root.keyMapOpen ? "PgUp / PgDn · 移動" : "Tab · 項目切替"
                        color: root.theme.lightTextActive
                        font.family: root.menuFont
                        font.pixelSize: Math.max(12, root.unit * 0.8)
                    }
                    Text {
                        Layout.fillWidth: true
                        horizontalAlignment: Text.AlignHCenter
                        text: root.keyMapOpen ? "" : "Enter · 決定"
                        color: root.theme.lightTextActive
                        font.family: root.menuFont
                        font.pixelSize: Math.max(12, root.unit * 0.8)
                    }
                    Text {
                        Layout.fillWidth: true
                        horizontalAlignment: Text.AlignRight
                        text: root.keyMapOpen ? "戻る · Esc" : "復帰 · Esc"
                        color: root.theme.lightTextActive
                        font.family: root.menuFont
                        font.pixelSize: Math.max(12, root.unit * 0.8)
                        TapHandler { onTapped: root.dismiss() }
                    }
                }
            }
        }
    }

    readonly property string keyMapText: [
        "Mod+Space  Command Menu",
        "Mod+Enter  Terminal",
        "Mod+Alt+1..3 Terminal / Files / Web",
        "Mod+Alt+4   Toggle Audio Mute",
        "Mod+Alt+Space  ショートカット",
        "Mod+Alt+B Bluetooth setup",
        "Mod+Alt+W Wi-Fi setup",
        "Mod+Alt+V VPN menu",
        "Mod+Alt+U USB boot",
        "Mod+Alt+Left/Right Focus monitors",
        "Mod+Alt+E   Neovim",
        "Mod+Alt+L   Lock Screen",
        "Mod+Esc    Pause Menu",
        "Mod+S      Save Point",
        "Mod+N      Notifications",
        "Mod+R      Situation Run",
        "Mod+Shift+R Situation Dismiss",
        "Mod+T      Lock or release window target",
        "Mod+]/[    Next or previous window target",
        "Mod+W      Overview",
        "Mod+Shift+N Do Not Disturb",
        "Mod+Shift+F Drive Form Cycle",
        "Mod+Left/Right Focus Columns",
        "Mod+Up/Down Focus Window or World",
        "Mod+Ctrl+Up/Down Focus Workspace",
        "Mod+1..9   Workspaces"
    ].join("\n")
}
