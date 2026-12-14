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
    property int keyPage: 0
    property string queryKey: ""
    property string result: ""
    property string shownDescription: ""
    property string selectedDeviceKey: ""
    property var audioChoice: null
    property var wifiNetworks: []
    property var usbMedia: null
    property string requestedSection: ""
    property var driveForms: []
    property int currentDriveForm: -1
    property bool preferredReducedMotion: false
    readonly property bool driveSelecting: requestedSection === "Drive Forms" && driveForms.length > 0
    readonly property bool usbSelected: open && !keyMapOpen && action?.action === "usb-boot"

    onUsbSelectedChanged: {
        if (usbSelected) refreshUsbName()
        else {
            usbMedia = null
            usbProbe.pending = false
            usbProbe.running = false
        }
    }

    function refreshUsbName() {
        if (!usbSelected) return
        usbMedia = null
        if (usbProbe.running) usbProbe.pending = true
        else usbProbe.running = true
    }

    function readUsbMedia(payload) {
        try {
            const media = JSON.parse(payload)
            if (typeof media?.name === "string" && media.name && typeof media.fingerprint === "string"
                && /^[0-9a-f]{64}$/.test(media.fingerprint)) return media
        } catch (error) {}
        return null
    }

    Process {
        id: usbProbe
        property bool pending: false
        command: ["timeout", "4s", "kh-boot-usb", "--device-info"]
        stdout: StdioCollector { id: usbNameOutput }
        onExited: function(code) {
            if (!root.usbSelected) return
            if (pending) {
                pending = false
                Qt.callLater(root.refreshUsbName)
            } else if (code === 0) {
                root.usbMedia = root.readUsbMedia(usbNameOutput.text)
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
    readonly property bool inputMode: action?.input === true
    readonly property var audioNode: open && section.label === "Audio" && Pipewire.ready
        ? audioEndpoint(inputMode ? Pipewire.defaultAudioSource : Pipewire.defaultAudioSink) : null
    readonly property bool sharedInput: inputMode && audioNode?.isSink === true
    readonly property var inputNode: inputMode && !sharedInput ? audioNode : null
    readonly property var audio: !sharedInput && audioNode?.ready ? audioNode.audio : null
    readonly property var audioDevices: open && action?.action === "audio-device" && Pipewire.ready
        ? Array.from(Pipewire.nodes.values).filter(audioEndpoint) : []
    readonly property var selectedAudioDevice: audioChoice
        ? audioDevices.find(node => node === audioChoice.node) : null
    readonly property var bluetoothAdapter: open && section?.label === "Bluetooth" ? Bluetooth.defaultAdapter : null
    readonly property var pairedDevices: bluetoothAdapter
        ? Array.from(bluetoothAdapter.devices.values).filter(device => device.paired && !device.blocked) : []
    readonly property var selectedBluetoothDevice: selectedDeviceKey
        ? pairedDevices.find(device => device.dbusPath === selectedDeviceKey) : pairedDevices[0]
    readonly property string selectionKey: sectionIndex + ":" + selectedIndex
    readonly property var sections: [
        { label: "Status", title: "状態", slots: [
            { label: "Key Map", title: "キー配置", desc: "キー操作を表示", action: "keymap" },
            { label: "User services", title: "稼働状態", desc: "稼働中の機能を表示", action: "inspect",
              command: ["systemctl", "--user", "list-units", "--type=service", "--state=running", "--no-pager", "--legend=no"] }
        ] },
        { label: "Audio", title: "音声", slots: [
            { label: "Output device", title: "出力先", desc: "左・右で出力先を選択、Enterで決定", action: "audio-device" },
            { label: "Output volume", title: "音量", desc: "左・右またはH・Lで音量を変更", action: "volume" },
            { label: "Mute output", title: "消音", desc: "出力の消音を切替", action: "mute" },
            { label: "Input device", title: "入力元", desc: "左・右で入力元を選択、Enterで決定", action: "audio-device", input: true },
            { label: "Input volume", title: "入力音量", desc: "左・右またはH・Lで入力音量を変更", action: "volume", input: true },
            { label: "Mute input", title: "入力消音", desc: "入力の消音を切替", action: "mute", input: true }
        ] },
        { label: "Network", title: "通信", slots: [
            { label: "Network links", title: "接続状態", desc: "接続状態を表示", action: "inspect",
              command: ["networkctl", "list", "--no-pager"] },
            { label: "Saved Wi-Fi", title: "保存済み Wi-Fi", desc: "Enterで保存済み無線を表示。左・右で選択、Enterで接続、Rで再読込", action: "wifi" },
            { label: "Wireless setup", title: "無線設定", desc: "端末で無線を検索・接続",
              command: ["foot", "-e", "wifi-setup"] },
            { label: "VPN status", title: "VPN 状態", desc: "VPNサービスの稼働状態を表示", action: "inspect",
              command: ["vpn-switch", "status"] },
            { label: "VPN menu", title: "VPN 接続・切断", desc: "Tailscaleの接続・切断を選択",
              command: ["foot", "--hold", "-e", "vpn-switch", "menu"] }
        ] },
        { label: "Bluetooth", title: "機器", slots: [
            { label: "Adapter power", title: "Bluetooth 電源", desc: "Bluetoothの電源を切替。停止すると機器が切断", action: "bluetooth-power", confirm: true },
            { label: "Paired devices", title: "登録機器", desc: "左・右で機器を選択、Enterで接続・切断", action: "bluetooth-device" },
            { label: "Pair a device", title: "機器登録", desc: "端末で機器を登録",
              command: ["foot", "--hold", "-e", "bluetoothctl"] }
        ] },
        { label: "Display", title: "表示", slots: [
            { label: "Reduced Motion", title: "動作軽減", desc: "画面移動を軽減し、色と状態の変化を表示", action: "motion" },
            { label: "Outputs", title: "画面情報", desc: "接続画面と設定を確認。Mod+Alt+左・右で画面を選択", action: "outputs",
              command: ["niri", "msg", "outputs"] }
        ] },
        { label: "Save Point", title: "保存", slots: [
            { label: "Booted system", title: "起動状態", desc: "起動中のNixOSと変更番号を表示", action: "inspect",
              command: ["nixos-version", "--json"] },
            { label: "Last backup", title: "保存日", desc: "最後の保存日時を表示",
              action: "inspect", timeout: "15s",
              command: ["bash", "-o", "pipefail", "-c", "restic snapshots --no-lock --json latest | jq -er '.[0].time'"] }
        ] },
        { label: "Power", title: "電源", slots: [
            { label: "Lock", title: "施錠", desc: "作業環境を施錠", command: ["systemctl", "--user", "start", "swaylock.service"] },
            { label: "Log Out", title: "作業終了", desc: "作業を終了して認証画面に戻る", confirm: true,
              command: ["niri", "msg", "action", "quit", "--skip-confirmation"] },
            { label: "Suspend", title: "待機", desc: "施錠して待機",
              command: ["sh", "-c", "systemctl --user start swaylock.service && systemctl suspend"] },
            { label: "Reboot", title: "再起動", desc: "機器を再起動", confirm: true, command: ["systemctl", "reboot"] },
            { label: "Power Off", title: "終了", desc: "機器の電源を切る", confirm: true, command: ["systemctl", "poweroff"] },
            { label: "USB Boot", title: "USB 起動", desc: "USBの起動先を選択", action: "usb-boot",
              command: ["foot", "--hold", "-e", "kh-boot-usb"] }
        ] }
    ]
    readonly property var section: driveSelecting ? ({ title: "形態選択", slots: driveForms }) : sections[sectionIndex]
    readonly property var slots: section.slots
    readonly property var action: slots[selectedIndex] ?? slots[0]
    signal closeRequested()
    signal driveFormSelected(int index)
    signal motionToggled()
    signal hidden()

    enabled: open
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

    Process {
        id: inspect
        property string operation: ""
        environment: ({ SYSTEMD_COLORS: "0", SYSTEMD_PAGER: "cat", NO_COLOR: "1" })
        stdout: StdioCollector { id: stdout }
        stderr: StdioCollector { id: stderr }
        onExited: function(code) {
            const current = root.open && root.queryKey === root.selectionKey
            root.queryKey = ""
            if (!current) return
            if (code === 0 && operation === "wifi-connect") {
                root.listWifiNetworks(true)
                return
            }
            if (operation === "wifi-refresh" || (code === 0 && operation === "wifi-list")) {
                if (code !== 0 || !root.readWifiNetworks(stdout.text))
                    root.result = (operation === "wifi-refresh" ? "接続完了。" : "") + "無線一覧の読込失敗。Rで再読込"
                if (!root.selectedWifi) root.selectedDeviceKey = ""
            } else {
                let message = (code === 0 ? stdout.text : stderr.text || stdout.text).trim()
                if (code === 0 && operation === "outputs" && message.length > 4096)
                    message = message.replace(/^  Available modes:(?:\n    .*)*/gm, "  Available modes: niri msg outputs")
                root.result = message.slice(0, 4096) || (code === 0 ? "項目なし" : "対象の機能を利用できません")
            }
        }
    }

    function clearSelectionFeedback() {
        pendingConfirmIndex = -1
        keyMapOpen = false
        keyPage = 0
        selectedDeviceKey = ""
        audioChoice = null
        queryKey = ""
        result = ""
        wifiNetworks = []
        work.contentY = 0
    }

    function openRequestedSection() {
        if (driveSelecting) {
            selectSection(0)
            selectedIndex = Math.max(0, currentDriveForm)
            return
        }
        if (requestedSection === "Key Map") {
            selectSection(0)
            keyMapOpen = true
            return
        }
        const index = sections.findIndex(entry => entry.label === requestedSection)
        if (index >= 0 && index !== sectionIndex) selectSection(index)
    }

    function selectSection(index) {
        clearSelectionFeedback()
        selectedIndex = 0
        sectionIndex = index
    }

    function moveSelection(step) {
        if (keyMapOpen) {
            work.contentY = Math.max(0, Math.min(work.contentHeight - work.height, work.contentY + step * work.height / 5))
            return
        }
        clearSelectionFeedback()
        selectedIndex = (selectedIndex + step + slots.length) % slots.length
        if (soundCue) soundCue.play("menu-move")
    }

    function nextDevice(items, current, step) {
        const index = items.indexOf(current)
        return items[index < 0 ? 0 : (index + step + items.length) % items.length]
    }

    function changeKeyPage(step) {
        keyPage = (keyPage + step + keyPages.length) % keyPages.length
        work.contentY = 0
    }

    function adjustSelection(step) {
        if (keyMapOpen) {
            changeKeyPage(step)
            return
        }
        if (action.action === "audio-device") {
            if (audioDevices.length) {
                const current = audioChoice ? selectedAudioDevice : audioNode
                audioChoice = {node: nextDevice(audioDevices, current, step)}
            }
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

    function audioEndpoint(node) {
        const role = inputMode ? PwNodeType.AudioSource : PwNodeType.AudioSink
        return node && !node.isStream && (node.type & role) === role ? node : null
    }

    function deviceSummary() {
        if (!Pipewire.ready) return "PipeWireに接続中"
        const unavailable = inputMode ? "音声入力なし" : "音声出力なし"
        if (action.action !== "audio-device") {
            if (sharedInput) return "入出力共通。別の入力元を選択"
            if (!audioNode) return unavailable
            if (!audio) return "PipeWireに接続中"
            return (audioNode.description || audioNode.name) + "\n"
                + Math.round(audio.volume * 100) + "% · " + (audio.muted ? "消音中" : "消音なし")
        }
        if (!audioDevices.length && !audioChoice) return unavailable
        const preferred = inputMode ? Pipewire.preferredDefaultAudioSource : Pipewire.preferredDefaultAudioSink
        const labels = audioDevices.map(node => node.description || node.nickname || node.name)
        const rows = audioDevices.map((node, index) => {
            const status = node === audioNode ? " · 使用中" : node === preferred ? " · 選択済み" : ""
            const label = labels[index]
            const suffix = labels.indexOf(label) === labels.lastIndexOf(label) ? "" : " [" + node.id + "]"
            return (node === selectedAudioDevice ? "> " : "  ") + label + suffix + status
        })
        if (audioChoice && !selectedAudioDevice) rows.unshift(action.title + "が切断。再選択")
        return rows.join("\n")
    }

    function nmWifiNetworks(payload) {
        const networks = []
        for (const line of payload.split("\n")) {
            const fields = [""]
            for (let i = 0; i < line.length; i++) {
                if (line[i] === "\\" && i + 1 < line.length) fields[fields.length - 1] += line[++i]
                else if (line[i] === ":") fields.push("")
                else fields[fields.length - 1] += line[i]
            }
            if (fields.length === 4 && fields[2] === "802-11-wireless")
                networks.push({ path: fields[1], name: fields[0], connected: fields[3] === "yes" })
        }
        return networks
    }

    function readWifiNetworks(payload) {
        wifiNetworks = []
        if (theme.networkManager) {
            wifiNetworks = nmWifiNetworks(payload)
            result = wifiNetworks.length ? "表示中の保存済み無線を選択" : "表示中の保存済み無線なし"
            return true
        }
        try {
            const reply = JSON.parse(payload)
            const objects = reply.data?.[0]
            if (reply.type !== "a{oa{sa{sv}}}" || !objects || typeof objects !== "object" || Array.isArray(objects))
                return false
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
            result = wifiNetworks.length ? "表示中の保存済み無線を選択" : "表示中の保存済み無線なし"
            return true
        } catch (error) {
            return false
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

    function listWifiNetworks(afterConnect = false) {
        if (inspect.running) return
        if (!afterConnect) selectedDeviceKey = ""
        wifiNetworks = []
        runInspection(theme.networkManager
            ? ["nmcli", "-t", "-e", "yes", "-f", "NAME,UUID,TYPE,ACTIVE", "connection", "show"]
            : ["busctl", "--system", "--json=short", "call", "net.connman.iwd", "/",
                "org.freedesktop.DBus.ObjectManager", "GetManagedObjects"],
            afterConnect ? "wifi-refresh" : "wifi-list", "保存済み無線を読込中", "4s")
    }

    function bluetoothSummary() {
        if (!bluetoothAdapter) return "Bluetooth機器なし"
        if (action.action === "bluetooth-power")
            return bluetoothAdapter.name + " · " + BluetoothAdapterState.toString(bluetoothAdapter.state)
        if (!bluetoothAdapter.enabled) return "Bluetoothは無効"
        if (!pairedDevices.length) return "登録機器なし"
        const rows = pairedDevices.map(device => (device === selectedBluetoothDevice ? "> " : "  ")
            + device.name + " · " + BluetoothDeviceState.toString(device.state))
        if (!selectedBluetoothDevice) rows.unshift("機器が切断。再選択")
        return rows.join("\n")
    }

    function triggerSlot() {
        if (keyMapOpen) return
        if (driveSelecting) {
            driveFormSelected(selectedIndex)
            return
        }
        const item = action
        if (item.action === "audio-device" && !selectedAudioDevice) return
        if (item.action === "usb-boot" && !usbMedia) {
            if (!usbProbe.running) refreshUsbName()
            return
        }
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
        case "audio-device":
            if (inputMode) Pipewire.preferredDefaultAudioSource = selectedAudioDevice
            else Pipewire.preferredDefaultAudioSink = selectedAudioDevice
            break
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
                runInspection(theme.networkManager
                    ? ["nmcli", "connection", "up", "uuid", selectedWifi.path]
                    : ["busctl", "--system", "call", "net.connman.iwd", selectedWifi.path,
                        "net.connman.iwd.Network", "Connect"], "wifi-connect", selectedWifi.name + "に接続中", "25s")
            } else listWifiNetworks()
            break
        case "mute": if (audio) audio.muted = !audio.muted; break
        case "volume": break
        case "usb-boot":
            if (adapter) adapter.spawnCommand(item.command.concat(["--select", usbMedia.fingerprint]))
            closeRequested()
            break
        case "outputs":
        case "inspect":
            runInspection(item.command, item.action, "読込中", item.timeout || "4s")
            break
        default:
            if (adapter) adapter.spawnCommand(item.command)
            pendingConfirmIndex = -1
            closeRequested()
        }
    }

    function dismiss() {
        if (keyMapOpen && requestedSection === "Key Map") {
            closeRequested()
        } else if (keyMapOpen) {
            clearSelectionFeedback()
        } else if (pendingConfirmIndex >= 0) {
            pendingConfirmIndex = -1
        } else {
            closeRequested()
        }
    }
    Keys.onPressed: function(event) {
        const modifiers = event.modifiers & ~Qt.KeypadModifier
        const tab = event.key === Qt.Key_Tab || event.key === Qt.Key_Backtab
        if (modifiers !== Qt.NoModifier && !(tab && modifiers === Qt.ShiftModifier)) return
        if (driveSelecting && event.key >= Qt.Key_1 && event.key <= Qt.Key_4) {
            if (!event.isAutoRepeat) driveFormSelected(event.key - Qt.Key_1)
            event.accepted = true
            return
        }
        const sectionShortcut = event.key - Qt.Key_1
        if (!keyMapOpen && !driveSelecting && sectionShortcut >= 0 && sectionShortcut < sections.length) {
            if (!event.isAutoRepeat) selectSection(sectionShortcut)
            event.accepted = true
            return
        }
        switch (event.key) {
        case Qt.Key_Return:
        case Qt.Key_Enter:
            if (!event.isAutoRepeat) triggerSlot()
            break
        case Qt.Key_Tab:
        case Qt.Key_Backtab:
            const step = event.key === Qt.Key_Backtab || (event.modifiers & Qt.ShiftModifier) ? -1 : 1
            if (keyMapOpen) changeKeyPage(step)
            else if (!driveSelecting) {
                selectSection((sectionIndex + step + sections.length) % sections.length)
                if (soundCue) soundCue.play("menu-move")
            }
            break
        case Qt.Key_Escape: if (!event.isAutoRepeat) dismiss(); break
        case Qt.Key_Left: adjustSelection(-1); break
        case Qt.Key_Right: adjustSelection(1); break
        case Qt.Key_Down:
        case Qt.Key_J: moveSelection(1); break
        case Qt.Key_Up:
        case Qt.Key_K: moveSelection(-1); break
        case Qt.Key_H:
        case Qt.Key_L:
            if (!keyMapOpen && ["audio-device", "volume", "bluetooth-device", "wifi"].includes(action.action)) {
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

    component MenuLabel: Text {
        font.family: root.menuFont
        font.pixelSize: Math.max(12, root.unit * 0.95)
        color: root.theme.lightTextActive
    }

    component FooterLabel: MenuLabel {
        Layout.fillWidth: true
        font.pixelSize: Math.max(12, root.unit * 0.8)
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

                MenuLabel {
                    anchors.left: parent.left
                    anchors.leftMargin: root.unit * 1.3
                    anchors.verticalCenter: parent.verticalCenter
                    text: root.driveSelecting ? "作業形態" : "一時停止"
                    color: root.theme.textHighlight
                    font.pixelSize: Math.max(16, root.unit * 1.26)
                }
                MenuLabel {
                    anchors.centerIn: parent
                    text: Qt.formatTime(root.now, "HH:mm")
                    color: root.theme.textPrimary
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
                visible: !root.driveSelecting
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

                            MenuLabel {
                                anchors.centerIn: parent
                                text: parent.modelData.title
                                Accessible.role: Accessible.PageTab
                                Accessible.name: text
                                Accessible.focusable: false
                                Accessible.selectable: true
                                Accessible.selected: parent.selected
                                Accessible.onPressAction: root.selectSection(index)
                                color: parent.selected ? root.theme.textHighlight : root.theme.lightTextActive
                            }
                            TapHandler {
                                onTapped: {
                                    root.selectSection(index)
                                    list.forceActiveFocus()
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
                Layout.leftMargin: root.unit * 1.3
                Layout.rightMargin: root.unit * 1.3
                Layout.topMargin: root.unit * 1.8
                Layout.bottomMargin: root.unit * 1.8
                spacing: root.unit * 0.7

                MenuLabel {
                    Layout.fillWidth: true
                    text: root.section.title
                    font.pixelSize: Math.max(22, root.unit * 2.05)
                }
                MenuLabel {
                    Layout.fillWidth: true
                    Layout.bottomMargin: root.unit * 0.7
                    text: root.keyMapOpen ? "左・右 / Tab · 項目切替    上・下 · 表示を移動" : "上・下 · 項目選択"
                    font.pixelSize: Math.max(12, root.unit)
                }

                Item {
                    id: body
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    readonly property real gap: root.unit * 1.4

                    FocusScope {
                        id: list
                        focus: root.open && !root.keyMapOpen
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
                                    MenuLabel {
                                        anchors.fill: parent
                                        leftPadding: root.rowHeight * 1.1
                                        rightPadding: root.unit * 0.3
                                        verticalAlignment: Text.AlignVCenter
                                        text: root.driveSelecting ? (index + 1) + " · " + modelData.title : modelData.title
                                        enabled: !root.keyMapOpen
                                        focus: parent.selected
                                        onFocusChanged: if (focus && !parent.selected) choose()
                                        Accessible.role: Accessible.MenuItem
                                        Accessible.name: text
                                        Accessible.selectable: true
                                        Accessible.selected: parent.selected
                                        Accessible.onPressAction: choose()
                                        elide: Text.ElideRight
                                    }
                                    function choose() {
                                        if (!root.open || root.keyMapOpen) return
                                        if (selected) {
                                            root.triggerSlot()
                                        } else {
                                            root.clearSelectionFeedback()
                                            root.selectedIndex = index
                                        }
                                        if (!root.keyMapOpen) list.forceActiveFocus()
                                    }
                                    TapHandler { onTapped: choose() }
                                }
                            }
                        }

                    Image {
                        id: pauseGloveCursor
                        x: root.unit * 0.34
                        y: slab.y + (slab.height - height) / 2
                        width: root.rowHeight * 0.75
                        height: width * 0.75
                        source: root.theme.menuGlove ?? ""
                        fillMode: Image.PreserveAspectFit
                        mipmap: true
                        sourceSize.width: Math.ceil(width * 2)
                    }
                    }

                    Text {
                        id: actionDescription
                        anchors.left: list.right
                        anchors.leftMargin: body.gap
                        width: body.width * 0.21
                        topPadding: Math.max(0, (root.rowHeight - contentHeight) / 2)
                        text: root.shownDescription
                        wrapMode: Text.Wrap
                        color: root.theme.lightTextActive
                        font.family: root.theme.fontUi
                        font.pixelSize: Math.max(12, root.unit)
                    }

                    Rectangle {
                        anchors.left: actionDescription.right
                        anchors.leftMargin: body.gap
                        anchors.right: parent.right
                        height: Math.min(body.height, workHeader.height + work.detailHeight + root.unit * 1.7)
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

                                MenuLabel {
                                    anchors.left: parent.left
                                    anchors.leftMargin: root.unit
                                    anchors.verticalCenter: parent.verticalCenter
                                    text: root.keyMapOpen ? (root.currentKeyPage[0] ?? "") : root.action.title
                                    color: root.theme.textPrimary
                                }
                            }

                            Flickable {
                                id: work
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                clip: true
                                readonly property real detailHeight: root.keyMapOpen ? shortcuts.implicitHeight : details.implicitHeight
                                contentHeight: detailHeight + root.unit * 1.3
                                boundsBehavior: Flickable.StopAtBounds

                                GridLayout {
                                    id: shortcuts
                                    visible: root.keyMapOpen
                                    focus: root.open && root.keyMapOpen
                                    Accessible.role: Accessible.StaticText
                                    Accessible.name: root.keyMapText
                                    x: details.x
                                    y: details.y
                                    width: details.width
                                    columns: 2
                                    columnSpacing: details.font.pixelSize
                                    rowSpacing: Math.round(details.font.pixelSize * 0.15)

                                    Repeater {
                                        model: Math.max(0, root.currentKeyPage.length - 1) * 2
                                        delegate: Text {
                                            required property int index
                                            readonly property bool shortcut: index % 2 === 0
                                            Layout.alignment: Qt.AlignLeft | Qt.AlignTop
                                            Layout.fillWidth: !shortcut
                                            Layout.maximumWidth: shortcut ? shortcuts.width * 0.48 : Infinity
                                            text: root.currentKeyPage[1 + Math.floor(index / 2)]?.[index % 2] ?? ""
                                            textFormat: Text.PlainText
                                            wrapMode: Text.Wrap
                                            font: details.font
                                            color: shortcut ? root.theme.surface3 : details.color
                                            Accessible.ignored: true
                                        }
                                    }
                                }

                                MenuLabel {
                                    id: details
                                    visible: !root.keyMapOpen
                                    Accessible.name: text
                                    x: root.unit
                                    y: root.unit * 0.65
                                    width: Math.max(0, work.width - 2 * x)
                                    text: {
                                        if (root.driveSelecting) return root.currentDriveForm === root.selectedIndex ? "使用中" : "Enter · 決定"
                                        if (root.pendingConfirmIndex >= 0) return "3秒以内にEnterまたはLで決定、Escで取消"
                                        if (root.action.action === "usb-boot")
                                            return root.usbMedia?.name || (usbProbe.running ? "読込中" : "USB 起動先なし\nEnterで再読込")
                                        if (root.section.label === "Audio") return root.deviceSummary()
                                        if (root.action.action === "bluetooth-device" || root.action.action === "bluetooth-power")
                                            return root.bluetoothSummary()
                                        if (root.action.action === "wifi" && root.wifiNetworks.length) {
                                            return root.result + "\n\n" + root.wifiNetworks.map(network =>
                                                (network === root.selectedWifi ? "> " : "  ") + network.name + (network.connected ? " · 接続済み" : "")).join("\n")
                                        }
                                        if (root.action.action === "motion") return root.preferredReducedMotion ? "動作軽減設定 · 有効" : "動作軽減設定 · 無効"
                                        return root.result || "Enter · 決定"
                                    }
                                    wrapMode: Text.Wrap
                                    textFormat: Text.PlainText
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
                    uniformCellSizes: true

                    FooterLabel {
                        text: root.driveSelecting ? "1–4 · 直接選択" : root.keyMapOpen ? "PgUp / PgDn · 移動" : "Tab / 1–7 · 項目切替"
                    }
                    FooterLabel {
                        horizontalAlignment: Text.AlignHCenter
                        text: root.keyMapOpen ? "左 · " + (root.keyPage + 1) + " / " + root.keyPages.length + " · 右" : "Enter · 決定"
                    }
                    FooterLabel {
                        horizontalAlignment: Text.AlignRight
                        text: root.driveSelecting ? "取消 · Esc" : root.keyMapOpen ? "戻る · Esc" : "復帰 · Esc"
                        TapHandler { onTapped: root.dismiss() }
                    }
                }
            }
        }
    }

    readonly property var currentKeyPage: keyPages[keyPage] ?? []
    readonly property string keyMapText: currentKeyPage.slice(1).map(row => row.join("   ")).join("\n")
    readonly property var keyPages: !keyMapOpen ? [] : [
        [
            "世界・指令   ·   Mod = Super",
            ["Mod+F1", "キー配置"],
            ["Mod+Space", "指令"],
            ["Mod+Esc", "一時停止"],
            ["Mod+Shift+Esc", "キー入力先を切替"],
            ["Mod+Enter", "端末"],
            ["Mod+Alt+Space", "ショートカット"],
            ["Mod+Alt+1..3", "端末・書類・閲覧"],
            ["Mod+Alt+E", "Neovim"],
            ["Mod+Alt+T", "tmux"],
            ["Mod+Alt+K", "KeePassXC"],
            ["Mod+J", "資料目録"],
            ["Mod+S", "保存"],
            ["Mod+Q", "窓を閉じる"]
        ],
        [
            "窓・世界の移動",
            ["Mod+W", "世界地図"],
            ["Mod+Shift+W", "世界選択"],
            ["Mod+左・右", "列を選択"],
            ["Mod+Shift+左・右", "列を移動"],
            ["Mod+Shift+上・下", "列内で窓を移動"],
            ["Mod+Shift+[/]", "窓を列に入れる・出す"],
            ["Mod+=", "列の広さを切替"],
            ["Mod+F", "列を広げる・戻す"],
            ["Mod+Ctrl+F", "全画面切替"],
            ["Mod+C", "列を画面の中へ"],
            ["Mod+Home / End", "最初・最後の列"],
            ["Mod+V", "独立窓に切替・戻す"],
            ["Mod+Shift+V", "独立窓と列の間を移動"],
            ["Mod+上・下", "窓または世界を選択"],
            ["Mod+Ctrl+上・下", "世界を選択"],
            ["Mod+Ctrl+Shift+上・下", "窓を世界へ移動"],
            ["Mod+1..9", "世界"],
            ["Mod+Shift+1..9", "列を世界へ移動"]
        ],
        [
            "対象・形態・通知",
            ["Mod+T", "対象を固定・解除"],
            ["Mod+]/[", "次・前の対象"],
            ["Mod+Shift+T", "選択した窓を現在の世界へ移動"],
            ["Space", "対象を追加・解除"],
            ["Enter × 2", "実行"],
            ["Mod+R", "状況指令"],
            ["Mod+Shift+R", "状況指令を取消"],
            ["Mod+D", "形態選択"],
            ["Mod+Shift+D", "基本形態"],
            ["Mod+Shift+F", "形態切替"],
            ["Mod+N", "通知   ·   Delete   削除"],
            ["Mod+Shift+N", "通知を一時停止"]
        ],
        [
            "画面・画像保存",
            ["Mod+Alt+矢印", "画面選択"],
            ["Mod+Alt+Shift+矢印", "窓を画面へ移動"],
            ["Print", "領域を選択"],
            ["Mod+Shift+矢印", "領域を移動"],
            ["Mod+Ctrl+- / =", "広さを変更"],
            ["Mod+Ctrl+Shift+- / =", "高さを変更"],
            ["p", "矢印の表示・非表示"],
            ["Enter", "保存   ·   Ctrl+c   コピー"],
            ["Esc", "取消"],
            ["Ctrl+Print", "全画面"],
            ["Alt+Print", "選択中の窓"]
        ],
        [
            "音声・接続・電源",
            ["Mod+Alt+A", "音声の状態"],
            ["Mod+Alt+- / =", "音量変更"],
            ["Mod+Alt+4", "消音切替"],
            ["Mod+Alt+M", "マイク消音"],
            ["Mod+Alt+P", "再生・一時停止"],
            ["Mod+Alt+[/]", "前・次の音源"],
            ["Mod+Alt+B", "Bluetooth 設定"],
            ["Mod+Alt+W", "Wi-Fi 設定"],
            ["Mod+Alt+V", "VPN 設定"],
            ["Mod+Alt+U", "USB 起動"],
            ["Mod+Alt+L", "施錠"],
            ["Mod+Alt+I", "稼働状況を再取得"]
        ],
        [
            "端末   ·   Foot / Zsh",
            ["Ctrl+Shift+c / v", "コピー・貼り付け"],
            ["Shift+PgUp / PgDn", "履歴を移動"],
            ["Ctrl+a / e", "行頭・行末"],
            ["Tab", "入力補完"],
            ["Ctrl+r", "履歴を検索"],
            ["Ctrl+t", "パス入力"],
            ["Alt+c", "移動先を選択"],
            ["z", "移動履歴から選択"],
            ["y", "Yazi を開く"]
        ],
        [
            "書類   ·   Yazi",
            ["h / j / k / l", "移動"],
            ["Space", "選択"],
            ["y / x / p", "コピー・切り取り・貼り付け"],
            ["r", "名前変更"],
            ["s", "名前検索   ·   f   一覧内を検索"],
            ["Ctrl+t", "現在の位置を別タブで開く"],
            ["Ctrl+w", "タブを閉じる"],
            ["Ctrl+PgUp / PgDn", "前・次のタブ"],
            ["F1", "キー配置"]
        ],
        [
            "書類と検索   ·   Neovim",
            ["Space", "の後に入力"],
            ["w / q", "保存・閉じる"],
            ["e / f", "書類一覧・パス指定"],
            ["b / n / p / x", "一覧・次・前・閉じる"],
            ["s / v", "上下・左右に分ける"],
            ["h / j / k / l", "窓を選択"],
            ["g / c", "検索・結果一覧"],
            ["[ / ]", "前・次の結果"],
            ["d", "診断情報"],
            ["LSP · gd", "定義   ·   grr   参照"],
            ["grn", "名前変更   ·   gra   操作一覧"]
        ],
        [
            "閲覧   ·   LibreWolf",
            ["Ctrl+l", "アドレス入力"],
            ["Alt+左 / 右", "戻る・進む"],
            ["Ctrl+t / w", "タブを開く・閉じる"],
            ["Ctrl+Shift+t", "閉じたタブを復元"],
            ["Ctrl+Tab", "次   ·   Shift で前へ"],
            ["Alt+1..8", "タブを選択   ·   Alt+9   最後"],
            ["Ctrl+f", "検索   ·   '   リンク検索"],
            ["Tab / Shift+Tab", "次・前の項目"],
            ["F6", "領域を切替   ·   Shift+F10   操作"]
        ],
        [
            "窓と領域   ·   tmux",
            ["Ctrl+Space", "の後に入力"],
            ["c / n / p", "窓を開く・次・前"],
            ["w / s", "窓・接続先を選択"],
            ["Alt+h / l", "窓を左右に移動"],
            ["| / -", "左右・上下に分ける"],
            ["h / j / k / l", "領域を選択"],
            ["H / J / K / L", "広さを変更"],
            ["z", "全面表示・復帰"],
            ["[", "履歴   ·   v   選択   ·   y   コピー"],
            ["]", "貼り付け   ·   d   接続を切る"]
        ]
    ]
}
