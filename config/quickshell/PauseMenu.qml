import QtQuick
import QtQuick.Layouts
import Quickshell
import Quickshell.Bluetooth
import Quickshell.Io
import Quickshell.Services.Pipewire
import "." as UI

Rectangle {
    id: root
    required property var theme
    required property var adapter
    property UI.DashboardState dashboard
    readonly property int visibleSections: dashboard?.active ?? 0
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
    property bool keySearching: false
    property string keyQuery: ""
    property string queryKey: ""
    property string result: ""
    property string shownDescription: ""
    property string selectedDeviceKey: ""
    property var audioChoice: null
    property var outputAvailability: null
    property var wifiNetworks: []
    property var usbMedia: null
    property string requestedSection: ""
    property var driveForms: []
    property int currentDriveForm: -1
    property bool preferredReducedMotion: false
    property bool preferredDnd: false
    property string switchState: ""
    readonly property bool switchSelected: open && !keyMapOpen && action?.action === "switch"
    readonly property bool driveSelecting: requestedSection === "Drive Forms" && driveForms.length > 0
    readonly property bool usbSelected: open && !keyMapOpen && action?.action === "usb-boot"

    onSwitchSelectedChanged: if (switchSelected) probeSwitch()

    function probeSwitch() {
        if (!action?.probe) return
        switchState = ""
        switchProbe.running = false
        switchProbe.command = action.probe
        switchProbe.running = true
    }

    Process {
        id: switchProbe
        onExited: function(code) { root.switchState = code === 0 ? "on" : "off" }
    }

    Process {
        id: switchRun
        onExited: if (root.switchSelected) root.probeSwitch()
    }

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

    Loader {
        id: outputPorts
        readonly property bool wanted: root.open && !root.keyMapOpen && !root.inputMode && root.action?.action === "audio-device"
        property bool failed: false
        active: wanted && !failed
        onWantedChanged: failed = false
        onActiveChanged: if (!active) root.outputAvailability = null

        function lost(session) {
            if (!active || item !== session) return
            root.audioChoice = null
            failed = true
        }

        sourceComponent: OutputWatch {}
    }

    component OutputWatch: Item {
        id: ports
        readonly property alias busy: probe.running
        Timer { id: handshake; running: true; interval: 3000; onTriggered: outputPorts.lost(ports) }
        Timer { interval: 150; running: handshake.running; onTriggered: hello.running = true }
        Process { id: hello; command: ["timeout", "2s", root.theme.pactl, "info"] }
        Process {
            id: probe
            property bool pending: false
            command: ["timeout", "3s", root.theme.pactl, "-f", "json", "list", "sinks"]
            environment: ({ LC_ALL: "C" })
            stdout: StdioCollector { id: sinks }
            function refresh() {
                if (outputPorts.item === ports && root.audioChoice) root.audioChoice = {node: null}
                if (running) pending = true
                else running = true
            }
            onExited: code => {
                if (!outputPorts.active || outputPorts.item !== ports) return
                const snapshot = code === 0 ? Lang.parse(sinks.text) : null
                if (!Array.isArray(snapshot)) return outputPorts.lost(ports)
                root.readOutputPorts(snapshot)
                if (pending) {
                    pending = false
                    running = true
                }
            }
        }
        Process {
            running: true
            command: [root.theme.pactl, "subscribe"]
            environment: ({ LC_ALL: "C" })
            onExited: outputPorts.lost(ports)
            stdout: SplitParser {
                onRead: line => {
                    if (handshake.running || line.includes(" on card ") || /'(new|remove)' on sink /.test(line)) {
                        handshake.stop()
                        probe.refresh()
                    }
                }
            }
        }
    }

    function readOutputPorts(sinks) {
        const next = new Map()
        for (const sink of sinks) {
            if (!sink?.name) continue
            const ports = sink.ports
            next.set(sink.name, !(Array.isArray(ports) && ports.length
                && ports.every(port => port?.availability === "not available")))
        }
        for (const node of Array.from(Pipewire.nodes.values))
            if (!next.has(node.name) && outputAvailability?.has(node.name)) next.set(node.name, false)
        outputAvailability = next
        if (next.get(audioChoice?.node?.name) === false) audioChoice = {node: null}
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
    readonly property var audioDevices: open && action?.action === "audio-device" && Pipewire.ready && (inputMode || outputAvailability)
        ? Array.from(Pipewire.nodes.values).filter(node => audioEndpoint(node) && (inputMode || outputAvailability.get(node.name) !== false)) : []
    readonly property var selectedAudioDevice: audioChoice
        ? audioDevices.find(node => node === audioChoice.node) : null
    readonly property var bluetoothAdapter: open && section?.label === "Bluetooth" ? Bluetooth.defaultAdapter : null
    readonly property var pairedDevices: bluetoothAdapter
        ? Array.from(bluetoothAdapter.devices.values).filter(device => device.paired && !device.blocked) : []
    readonly property var selectedBluetoothDevice: selectedDeviceKey
        ? pairedDevices.find(device => device.dbusPath === selectedDeviceKey) : pairedDevices[0]
    readonly property string selectionKey: sectionIndex + ":" + selectedIndex
    readonly property var sections: [
        { label: "Status", title: Lang.t("状態"), slots: [
            { label: "Key Map", title: Lang.t("キー配置"), desc: Lang.t("キー操作を表示"), action: "keymap" },
            { label: "User services", title: Lang.t("稼働状態"), desc: Lang.t("稼働中の機能を表示"), action: "inspect",
              command: ["systemctl", "--user", "list-units", "--type=service", "--state=running", "--no-pager", "--legend=no"] }
        ] },
        { label: "Audio", title: Lang.t("音声"), slots: [
            { label: "Output device", title: Lang.t("出力先"), desc: Lang.t("左・右で出力先を選択、Enterで決定"), action: "audio-device" },
            { label: "Output volume", title: Lang.t("音量"), desc: Lang.t("左・右またはH・Lで音量を変更"), action: "volume" },
            { label: "Mute output", title: Lang.t("消音"), desc: Lang.t("出力の消音を切替"), action: "mute" },
            { label: "Input device", title: Lang.t("入力元"), desc: Lang.t("左・右で入力元を選択、Enterで決定"), action: "audio-device", input: true },
            { label: "Input volume", title: Lang.t("入力音量"), desc: Lang.t("左・右またはH・Lで入力音量を変更"), action: "volume", input: true },
            { label: "Mute input", title: Lang.t("入力消音"), desc: Lang.t("入力の消音を切替"), action: "mute", input: true }
        ] },
        { label: "Network", title: Lang.t("通信"), slots: [
            { label: "Network links", title: Lang.t("接続状態"), desc: Lang.t("接続状態を表示"), action: "inspect",
              command: theme.networkManager ? ["nmcli", "-c", "no", "-f", "DEVICE,TYPE,STATE", "device", "status"]
                  : ["networkctl", "list", "--no-pager"] },
            { label: "Current Wi-Fi", title: Lang.t("接続中の無線"), desc: Lang.t("接続中の無線と信号を表示"), action: "inspect",
              command: ["wifi-now"] },
            { label: "Saved Wi-Fi", title: Lang.t("保存済み Wi-Fi"), desc: Lang.t("Enterで保存済み無線を表示。左・右で選択、Enterで接続、Rで再読込"), action: "wifi" },
            { label: "Wireless setup", title: Lang.t("無線設定"), desc: Lang.t("端末で無線を検索・接続"),
              command: ["foot", "-e", "wifi-setup"] },
            { label: "Wi-Fi radio", title: Lang.t("Wi-Fi 電源"), desc: Lang.t("Wi-Fiの電源を入・切"), action: "switch",
              probe: ["sh", "-c", "rfkill -n -o SOFT list wlan | grep -qx unblocked"],
              on: ["rfkill", "unblock", "wlan"], off: ["rfkill", "block", "wlan"] },
            { label: "Airplane mode", title: Lang.t("全無線停止"), desc: Lang.t("Wi-FiとBluetoothの電源を全て入・切"), action: "switch",
              probe: ["sh", "-c", "! rfkill -n -o SOFT list | grep -qx unblocked"],
              on: ["rfkill", "block", "all"], off: ["rfkill", "unblock", "all"] },
            { label: "VPN status", title: Lang.t("VPN 状態"), desc: Lang.t("VPNサービスの稼働状態を表示"), action: "inspect",
              command: ["vpn-switch", "status"] },
            { label: "VPN switch", title: Lang.t("VPN 入・切"), desc: Lang.t("TailscaleのVPNを入・切"), action: "switch",
              probe: ["sh", "-c", "vpn-switch status | grep -q 'service$'"],
              on: ["timeout", "30s", "vpn-switch", "on"], off: ["timeout", "30s", "vpn-switch", "off"] },
            { label: "VPN menu", title: Lang.t("VPN 接続・切断"), desc: Lang.t("Tailscaleの接続・切断を選択"),
              command: ["foot", "--hold", "-e", "vpn-switch", "menu"] }
        ] },
        { label: "Bluetooth", title: Lang.t("機器"), slots: [
            { label: "Adapter power", title: Lang.t("Bluetooth 電源"), desc: Lang.t("Bluetoothの電源を切替。停止すると機器が切断"), action: "bluetooth-power", confirm: true },
            { label: "Paired devices", title: Lang.t("登録機器"), desc: Lang.t("左・右で機器を選択、Enterで接続・切断"), action: "bluetooth-device" },
            { label: "Pair a device", title: Lang.t("機器登録"), desc: Lang.t("端末で機器を登録"),
              command: ["foot", "--hold", "-e", "bluetoothctl"] }
        ] },
        { label: "Display", title: Lang.t("表示"), slots: [
            { label: "Reduced Motion", title: Lang.t("動作軽減"), desc: Lang.t("画面移動を軽減し、色と状態の変化を表示"), action: "motion" },
            { label: "Screen recording", title: Lang.t("画面録画"), desc: Lang.t("画面を録画・停止。Mod+Alt+Rで切替可。領域はMod+Alt+Shift+R"), action: "switch",
              probe: ["screen-record", "status"],
              on: ["setsid", "-f", "screen-record"], off: ["screen-record", "stop"] },
            { label: "Do Not Disturb", title: Lang.t("通知停止"), desc: Lang.t("通知の表示を一時停止。Mod+Shift+Nで切替可"), action: "dnd" },
            { label: "Language", title: Lang.t("言語"), desc: Lang.t("表示言語を切替"), action: "language" },
            { label: "Wallpaper", title: Lang.t("壁紙"), desc: Lang.t("壁紙を選択"), action: "wallpaper" },
            { label: "Outputs", title: Lang.t("画面情報"), desc: Lang.t("接続画面と設定を確認。Mod+Alt+左・右で画面を選択"), action: "outputs",
              command: ["niri", "msg", "outputs"] }
        ] },
        { label: "Save Point", title: Lang.t("保存"), slots: [
            { label: "Booted system", title: Lang.t("起動状態"), desc: Lang.t("起動中のNixOSと変更番号を表示"), action: "inspect",
              command: ["nixos-version", "--json"] },
            { label: "Last backup", title: Lang.t("保存日"), desc: Lang.t("最後の保存日時を表示"),
              action: "inspect", timeout: "15s",
              command: ["bash", "-o", "pipefail", "-c", "restic snapshots --no-lock --json latest | jq -er '.[0].time'"] }
        ] },
        { label: "Power", title: Lang.t("電源"), slots: [
            { label: "Lock", title: Lang.t("施錠"), desc: Lang.t("作業環境を施錠"), command: ["systemctl", "--user", "start", "swaylock.service"] },
            { label: "Keep awake", title: Lang.t("起動維持"), desc: Lang.t("無操作で施錠しない。待機前の施錠は維持。Mod+Alt+Cで切替可"), action: "switch",
              probe: ["systemctl", "--user", "is-active", "--quiet", "workstation-awake.service"],
              on: ["workstation-keep-awake"], off: ["workstation-keep-awake"] },
            { label: "Log Out", title: Lang.t("作業終了"), desc: Lang.t("作業を終了して認証画面に戻る"), confirm: true,
              command: ["niri", "msg", "action", "quit", "--skip-confirmation"] },
            { label: "Suspend", title: Lang.t("待機"), desc: Lang.t("施錠して待機"),
              command: ["sh", "-c", "systemctl --user start swaylock.service && systemctl suspend"] },
            { label: "Reboot", title: Lang.t("再起動"), desc: Lang.t("機器を再起動"), confirm: true, command: ["systemctl", "reboot"] },
            { label: "Power Off", title: Lang.t("終了"), desc: Lang.t("機器の電源を切る"), confirm: true, command: ["systemctl", "poweroff"] },
            { label: "USB Boot", title: Lang.t("USB 起動"), desc: Lang.t("USBの起動先を選択"), action: "usb-boot",
              command: ["foot", "--hold", "-e", "kh-boot-usb"] }
        ] },
        { label: "Dashboard", title: Lang.t("状態表示"), slots: [
            { title: Lang.t("画面右の表示"), desc: Lang.t("状態表示の切替・元の表示に戻す"), action: "dashboard" },
            { title: Lang.t("再生のみ"), desc: Lang.t("再生操作だけを表示"), action: "layout", mask: UI.DashboardState.Media },
            { title: Lang.t("全て表示"), desc: Lang.t("全項目を表示"), action: "layout", mask: UI.DashboardState.All },
            { title: Lang.t("処理装置"), part: UI.DashboardState.Cpu },
            { title: Lang.t("記憶域"), part: UI.DashboardState.Memory },
            { title: Lang.t("描画"), part: UI.DashboardState.Gpu },
            { title: Lang.t("通信"), part: UI.DashboardState.Network },
            { title: Lang.t("電源状態"), part: UI.DashboardState.Power },
            { title: Lang.t("計器"), part: UI.DashboardState.Gauges },
            { title: Lang.t("再生操作"), part: UI.DashboardState.Media }
        ] }
    ].filter(section => dashboard || section.label !== "Dashboard")
    readonly property var section: driveSelecting ? ({ title: Lang.t("形態選択"), slots: driveForms }) : sections[sectionIndex]
    readonly property var slots: section.slots
    readonly property var action: slots[selectedIndex] ?? slots[0]
    readonly property string selectedDescription: action.part ? Lang.t("表示を切替") : action.desc
    signal closeRequested()
    signal wallpaperRequested()
    signal driveFormSelected(int index)
    signal motionToggled()
    signal dndToggled()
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
        shownDescription = selectedDescription
        if (!open) hidden()
    }

    onActionChanged: {
        if (open && action) descriptionSwap.restart()
        if (switchSelected) probeSwitch()
    }
    onRequestedSectionChanged: if (open) openRequestedSection()
    onBluetoothAdapterChanged: {
        pendingConfirmIndex = -1
        selectedDeviceKey = ""
    }

    SequentialAnimation {
        id: descriptionSwap
        NumberAnimation { target: actionDescription; property: "opacity"; to: 0; duration: root.reducedMotion ? 0 : 70 }
        ScriptAction { script: root.shownDescription = root.selectedDescription }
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
                    root.result = (operation === "wifi-refresh" ? Lang.t("接続完了。") : "") + Lang.t("無線一覧の読込失敗。Rで再読込")
                if (!root.selectedWifi) root.selectedDeviceKey = ""
            } else {
                let message = (code === 0 ? stdout.text : stderr.text || stdout.text).trim()
                if (code === 0 && operation === "outputs" && message.length > 4096)
                    message = message.replace(/^  Available modes:(?:\n    .*)*/gm, "  Available modes: niri msg outputs")
                root.result = message.slice(0, 4096) || (code === 0 ? Lang.t("項目なし") : Lang.t("対象の機能を利用できません"))
            }
        }
    }

    function clearSelectionFeedback() {
        pendingConfirmIndex = -1
        keyMapOpen = false
        keyPage = 0
        keySearching = false
        keyQuery = ""
        selectedDeviceKey = ""
        audioChoice = null
        queryKey = ""
        result = ""
        wifiNetworks = []
        work.contentY = 0
    }

    function openRequestedSection() {
        if (!sections) return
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
        if (index >= 0) selectSection(index)
    }

    function selectSection(index, activate) {
        if (activate) soundCue?.play("button-pressed", true)
        clearSelectionFeedback()
        selectedIndex = 0
        sectionIndex = index
    }

    function stepSection(step, repeated) {
        selectSection((sectionIndex + step + sections.length) % sections.length)
        soundCue?.play("menu-move", !repeated)
    }

    function moveSelection(step, repeated) {
        if (keyMapOpen) {
            work.contentY = Math.max(0, Math.min(work.contentHeight - work.height, work.contentY + step * work.height / 5))
            return
        }
        clearSelectionFeedback()
        selectedIndex = (selectedIndex + step + slots.length) % slots.length
        soundCue?.play("menu-move", !repeated)
    }

    function nextDevice(items, current, step) {
        const index = items.indexOf(current)
        return items[index < 0 ? 0 : (index + step + items.length) % items.length]
    }

    function changeKeyPage(step) {
        keyPage = (keyPage + step + keyPages.length) % keyPages.length
        work.contentY = 0
    }

    function adjustSelection(step, repeated) {
        if (keyMapOpen) {
            changeKeyPage(step)
            return
        }
        if (action.action === "audio-device") {
            if (audioDevices.length && !outputPorts.item?.busy) {
                const current = audioChoice ? selectedAudioDevice : audioNode
                audioChoice = {node: nextDevice(audioDevices, current, step)}
            }
            return
        }
        if (action.action === "bluetooth-device") {
            if (bluetoothAdapter?.enabled) selectedDeviceKey = nextDevice(pairedDevices, selectedBluetoothDevice, step)?.dbusPath ?? ""
            return
        }
        if (action.action === "wifi") {
            if (inspect.running) return
            selectedDeviceKey = nextDevice(wifiNetworks, selectedWifi, step)?.path ?? ""
            return
        }
        if (action.action !== "volume") {
            if (!driveSelecting) stepSection(step, repeated)
            return
        }
        if (audio) audio.volume = Math.min(1, Math.max(0, audio.volume + step * 0.05))
    }

    function audioEndpoint(node) {
        const role = inputMode ? PwNodeType.AudioSource : PwNodeType.AudioSink
        return node && !node.isStream && (node.type & role) === role ? node : null
    }

    function detailText() {
        const kind = action.action
        if (driveSelecting) return currentDriveForm === selectedIndex ? Lang.t("使用中") : Lang.t("Enter · 決定")
        if (pendingConfirmIndex >= 0) return Lang.t("3秒以内にEnterまたはLで決定、Escで取消")
        if (kind === "usb-boot")
            return usbMedia?.name || (usbProbe.running ? Lang.t("読込中") : Lang.t("USB 起動先なし\nEnterで再読込"))
        if (section.label === "Dashboard") {
            const shown = visibleSections
            if (!shown) return Lang.t("非表示")
            return Lang.t("表示中") + "\n\n" + slots.filter(item => item.part & shown)
                .map(item => item.title).join("  ·  ")
        }
        if (section.label === "Audio") return deviceSummary()
        if (kind === "bluetooth-device" || kind === "bluetooth-power")
            return bluetoothSummary()
        if (kind === "wifi" && wifiNetworks.length) {
            return result + "\n\n" + wifiNetworks.map(network =>
                (network === selectedWifi ? "> " : "  ") + network.name + (network.connected ? Lang.t(" · 接続済み") : "")).join("\n")
        }
        if (kind === "language") return Lang.t("言語") + " · " + (Lang.code === "ja" ? "日本語" : "English")
        if (kind === "dnd") return preferredDnd ? Lang.t("通知停止 · 有効") : Lang.t("通知停止 · 無効")
        if (kind === "switch")
            return switchState === "" ? Lang.t("読込中") : action.title + " · " + (switchState === "on" ? Lang.t("入") : Lang.t("切"))
        if (kind === "motion") return preferredReducedMotion ? Lang.t("動作軽減設定 · 有効") : Lang.t("動作軽減設定 · 無効")
        return result || Lang.t("Enter · 決定")
    }

    function deviceSummary() {
        if (outputPorts.failed) return Lang.t("出力先の読込失敗。Enterで再読込")
        if (!Pipewire.ready) return Lang.t("PipeWireに接続中")
        const unavailable = inputMode ? Lang.t("音声入力なし") : Lang.t("音声出力なし")
        if (action.action !== "audio-device") {
            if (sharedInput) return Lang.t("入出力共通。別の入力元を選択")
            if (!audioNode) return unavailable
            if (!audio) return Lang.t("PipeWireに接続中")
            return (audioNode.description || audioNode.name) + "\n"
                + Math.round(audio.volume * 100) + "% · " + (audio.muted ? Lang.t("消音中") : Lang.t("消音なし"))
        }
        if (!inputMode && !outputAvailability) return Lang.t("読込中")
        if (!audioDevices.length && !audioChoice) return unavailable
        const preferred = inputMode ? Pipewire.preferredDefaultAudioSource : Pipewire.preferredDefaultAudioSink
        const labels = audioDevices.map(node => node.description || node.nickname || node.name)
        const rows = audioDevices.map((node, index) => {
            const status = node === audioNode ? Lang.t(" · 使用中") : node === preferred ? Lang.t(" · 選択済み") : ""
            const label = labels[index]
            const suffix = labels.indexOf(label) === labels.lastIndexOf(label) ? "" : " [" + node.id + "]"
            return (node === selectedAudioDevice ? "> " : "  ") + label + suffix + status
        })
        if (audioChoice && !selectedAudioDevice)
            rows.unshift(inputMode ? action.title + Lang.t("が切断。再選択") : Lang.t("出力先変更。再選択"))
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
            result = wifiNetworks.length ? Lang.t("表示中の保存済み無線を選択") : Lang.t("表示中の保存済み無線なし")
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
            result = wifiNetworks.length ? Lang.t("表示中の保存済み無線を選択") : Lang.t("表示中の保存済み無線なし")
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
            afterConnect ? "wifi-refresh" : "wifi-list", Lang.t("保存済み無線を読込中"), "4s")
    }

    function bluetoothSummary() {
        if (!bluetoothAdapter) return Lang.t("Bluetooth機器なし")
        if (action.action === "bluetooth-power")
            return bluetoothAdapter.name + " · " + BluetoothAdapterState.toString(bluetoothAdapter.state)
        if (!bluetoothAdapter.enabled) return Lang.t("Bluetoothは無効")
        if (!pairedDevices.length) return Lang.t("登録機器なし")
        const rows = pairedDevices.map(device => (device === selectedBluetoothDevice ? "> " : "  ")
            + device.name + " · " + BluetoothDeviceState.toString(device.state))
        if (!selectedBluetoothDevice) rows.unshift(Lang.t("機器が切断。再選択"))
        return rows.join("\n")
    }

    function triggerSlot() {
        if (keyMapOpen) return
        if (driveSelecting) {
            driveFormSelected(selectedIndex)
            return
        }
        const item = action
        if (item.action === "audio-device") {
            if (!inputMode && outputPorts.failed) {
                outputPorts.failed = false
                return
            }
            if (!selectedAudioDevice || outputPorts.item?.busy) return
        }
        if (item.action === "usb-boot" && !usbMedia) {
            if (!usbProbe.running) refreshUsbName()
            return
        }
        if (item.action === "bluetooth-power") {
            const state = bluetoothAdapter?.state
            if (state !== BluetoothAdapterState.Enabled && state !== BluetoothAdapterState.Disabled) return
        }
        soundCue?.play("button-pressed", true)
        if (item.confirm && pendingConfirmIndex !== selectedIndex) {
            pendingConfirmIndex = selectedIndex
            return
        }
        switch (item.part ? "card" : item.action) {
        case "keymap": keyMapOpen = !keyMapOpen; break
        case "dashboard": dashboard.toggle(); break
        case "layout": dashboard.show(item.mask); break
        case "card": dashboard.change(item.part); break
        case "motion": motionToggled(); break
        case "wallpaper": wallpaperRequested(); break
        case "dnd": dndToggled(); break
        case "switch":
            if (switchState === "" || switchRun.running) break
            switchRun.command = switchState === "on" ? item.off : item.on
            switchState = ""
            switchRun.running = true
            break
        case "language":
            Lang.chosen = Lang.code === "ja" ? "en" : "ja"
            Quickshell.execDetached(["workstation-language", Lang.chosen])
            break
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
                        "net.connman.iwd.Network", "Connect"], "wifi-connect", selectedWifi.name + Lang.t("に接続中"), "25s")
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
            runInspection(item.command, item.action, Lang.t("読込中"), item.timeout || "4s")
            break
        default:
            if (adapter) adapter.spawnCommand(item.command)
            pendingConfirmIndex = -1
            closeRequested()
        }
    }

    function dismiss() {
        soundCue?.play("button-pressed", true)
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
        if (keyMapOpen && keySearching && ![Qt.Key_Up, Qt.Key_Down, Qt.Key_PageUp, Qt.Key_PageDown].includes(event.key)) {
            if (event.key === Qt.Key_Escape) {
                if (event.isAutoRepeat) return
                keySearching = false
                keyQuery = ""
            } else if (event.key === Qt.Key_Backspace) {
                keyQuery = keyQuery.slice(0, -1)
            } else if ((modifiers & ~Qt.ShiftModifier) === Qt.NoModifier && event.text.length === 1 && event.text >= " " && event.text !== "\x7f") {
                keyQuery += event.text
            } else if (modifiers !== Qt.NoModifier) {
                return
            }
            work.contentY = 0
            event.accepted = true
            return
        }
        if (modifiers !== Qt.NoModifier && !(tab && modifiers === Qt.ShiftModifier)) return
        if (driveSelecting && event.key >= Qt.Key_1 && event.key <= Qt.Key_4) {
            if (!event.isAutoRepeat) driveFormSelected(event.key - Qt.Key_1)
            event.accepted = true
            return
        }
        const sectionShortcut = event.key - Qt.Key_1
        if (!keyMapOpen && !driveSelecting && sectionShortcut >= 0 && sectionShortcut < sections.length) {
            if (!event.isAutoRepeat) selectSection(sectionShortcut, true)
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
            else if (!driveSelecting) stepSection(step, event.isAutoRepeat)
            break
        case Qt.Key_Escape: if (!event.isAutoRepeat) dismiss(); break
        case Qt.Key_Left: adjustSelection(-1, event.isAutoRepeat); break
        case Qt.Key_Right: adjustSelection(1, event.isAutoRepeat); break
        case Qt.Key_Down:
        case Qt.Key_J: moveSelection(1, event.isAutoRepeat); break
        case Qt.Key_Up:
        case Qt.Key_K: moveSelection(-1, event.isAutoRepeat); break
        case Qt.Key_H:
        case Qt.Key_L:
            if (!keyMapOpen && ["audio-device", "volume", "bluetooth-device", "wifi"].includes(action.action)) {
                adjustSelection(event.key === Qt.Key_L ? 1 : -1, event.isAutoRepeat)
            } else if (!event.isAutoRepeat) {
                if (event.key === Qt.Key_H) dismiss()
                else triggerSlot()
            }
            break
        case Qt.Key_R:
            if (keyMapOpen || action.action !== "wifi" || event.isAutoRepeat) return
            listWifiNetworks()
            break
        case Qt.Key_Slash:
            if (!keyMapOpen || event.isAutoRepeat) return
            keySearching = true
            keyQuery = ""
            work.contentY = 0
            soundCue?.play("menu-move", true)
            break
        case Qt.Key_PageUp: work.contentY = Math.max(0, work.contentY - work.height); break
        case Qt.Key_PageDown: work.contentY = Math.max(0, Math.min(work.contentHeight - work.height, work.contentY + work.height)); break
        default: return
        }
        event.accepted = true
    }

    function hover(hovered) {
        if (hovered && open) soundCue?.play("menu-move", true)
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

    component ActionRow: Rectangle {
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
            rightPadding: modelData.part ? root.rowHeight : root.unit * 0.3
            verticalAlignment: Text.AlignVCenter
            text: root.driveSelecting ? (index + 1) + " · " + modelData.title : modelData.title
            enabled: !root.keyMapOpen
            focus: parent.selected
            onFocusChanged: if (focus && !parent.selected) choose()
            Accessible.role: Accessible.MenuItem
            Accessible.name: text
            Accessible.checkable: !!modelData.part
            Accessible.checked: !!(modelData.part & root.visibleSections)
            Accessible.selectable: true
            Accessible.selected: parent.selected
            Accessible.onPressAction: choose()
            elide: Text.ElideRight
        }
        Rectangle {
            visible: !!modelData.part
            anchors.right: parent.right
            anchors.rightMargin: width
            anchors.verticalCenter: parent.verticalCenter
            width: root.rowHeight * 0.32
            height: width
            radius: width / 2
            border.color: root.theme.lightTextActive
            color: modelData.part & root.visibleSections ? root.theme.lightTextActive : "transparent"
        }
        function choose() {
            if (!root.open || root.keyMapOpen) return
            if (selected) {
                root.triggerSlot()
            } else {
                root.soundCue?.play("button-pressed", true)
                root.clearSelectionFeedback()
                root.selectedIndex = index
            }
            if (!root.keyMapOpen) list.forceActiveFocus()
        }
        HoverHandler {
            enabled: !root.keyMapOpen
            onHoveredChanged: root.hover(hovered)
        }
        TapHandler { onTapped: choose() }
    }

    readonly property alias work: panel.viewport

    component InspectionPane: Rectangle {
        property alias viewport: work
        height: Math.min(parent.height, workHeader.height + work.detailHeight + root.unit * 1.7)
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
                    text: root.detailText()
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
                    text: root.driveSelecting ? Lang.t("作業形態") : Lang.t("一時停止")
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
                                Accessible.onPressAction: root.selectSection(index, true)
                                color: parent.selected ? root.theme.textHighlight : root.theme.lightTextActive
                            }
                            HoverHandler { onHoveredChanged: root.hover(hovered) }
                            TapHandler {
                                onTapped: {
                                    root.selectSection(index, true)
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
                    text: root.keyMapOpen ? (root.keySearching ? Lang.t("入力で検索    Esc · 検索を閉じる") : Lang.t("左・右 / Tab · 項目切替    上・下 · 表示を移動    / · 検索")) : Lang.t("上・下 · 項目選択")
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
                                delegate: ActionRow {}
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

                    InspectionPane {
                        id: panel
                        anchors.left: actionDescription.right
                        anchors.leftMargin: body.gap
                        anchors.right: parent.right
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
                        text: root.driveSelecting ? Lang.t("1–4 · 直接選択") : root.keyMapOpen ? Lang.t("PgUp / PgDn · 移動") : Lang.t("左・右 / Tab · 項目切替")
                    }
                    FooterLabel {
                        horizontalAlignment: Text.AlignHCenter
                        text: root.keyMapOpen ? Lang.t("左 · ") + (root.keyPage + 1) + " / " + root.keyPages.length + Lang.t(" · 右") : Lang.t("Enter · 決定")
                    }
                    FooterLabel {
                        horizontalAlignment: Text.AlignRight
                        text: root.driveSelecting ? Lang.t("取消 · Esc") : root.keyMapOpen ? Lang.t("戻る · Esc") : Lang.t("復帰 · Esc")
                        HoverHandler { onHoveredChanged: root.hover(hovered) }
                        TapHandler { onTapped: root.dismiss() }
                    }
                }
            }
        }
    }

    readonly property var currentKeyPage: keySearching ? keyMatches : (keyPages[keyPage] ?? [])
    readonly property var keyMatches: {
        const query = keyQuery.trim().toLowerCase()
        const rows = Array.from(keyPages).reduce((all, page) => all.concat(Array.from(page).slice(1)), [])
            .filter(row => row.some(cell => cell.toLowerCase().includes(query)))
        return [Lang.t("検索") + "   /" + keyQuery + "   (" + rows.length + ")"].concat(rows)
    }
    readonly property string keyMapText: currentKeyPage.slice(1).map(row => row.join("   ")).join("\n")
    readonly property var keyPages: !keyMapOpen ? [] : [
        [
            Lang.t("世界・指令   ·   Mod = Super"),
            ["Mod+F1", Lang.t("キー配置")],
            ["Mod+Space", Lang.t("指令")],
            ["Alt+Shift+Space", Lang.t("日本語入力を切替")],
            ["Mod+Shift+C", Lang.t("日付")],
            ["Mod+Esc", Lang.t("一時停止")],
            ["Mod+Shift+Esc", Lang.t("キー入力先を切替")],
            ["Mod+Enter", Lang.t("端末")],
            ["Mod+Alt+Space", Lang.t("ショートカット")],
            ["Mod+Alt+1..3", Lang.t("端末・書類・閲覧")],
            ["Mod+Alt+E", "Neovim"],
            ["Mod+Alt+T", "tmux"],
            ["Mod+Alt+K", "KeePassXC"],
            ["Mod+J", Lang.t("資料目録")],
            ["Mod+S", Lang.t("保存")],
            ["Mod+Q", Lang.t("窓を閉じる")]
        ],
        [
            Lang.t("窓・世界の移動"),
            ["Mod+W", Lang.t("世界地図")],
            ["Mod+Shift+W", Lang.t("世界選択")],
            [Lang.t("Mod+左・右"), Lang.t("列を選択")],
            [Lang.t("Mod+Shift+左・右"), Lang.t("列を移動")],
            [Lang.t("Mod+Shift+上・下"), Lang.t("列内で窓を移動")],
            ["Mod+Shift+[/]", Lang.t("窓を列に入れる・出す")],
            ["Mod+=", Lang.t("列の広さを切替")],
            ["Mod+F", Lang.t("列を広げる・戻す")],
            ["Mod+Ctrl+F", Lang.t("全画面切替")],
            ["Mod+C", Lang.t("列を画面の中へ")],
            ["Mod+Home / End", Lang.t("最初・最後の列")],
            ["Mod+V", Lang.t("独立窓に切替・戻す")],
            ["Mod+Shift+V", Lang.t("独立窓と列の間を移動")],
            [Lang.t("Mod+上・下"), Lang.t("窓または世界を選択")],
            [Lang.t("Mod+Ctrl+上・下"), Lang.t("世界を選択")],
            [Lang.t("Mod+Ctrl+Shift+上・下"), Lang.t("窓を世界へ移動")],
            ["Mod+1..9", Lang.t("世界")],
            ["Mod+Shift+1..9", Lang.t("列を世界へ移動")]
        ],
        [
            Lang.t("対象・形態・通知"),
            ["Mod+T", Lang.t("対象を固定・解除")],
            ["Mod+]/[", Lang.t("次・前の対象")],
            ["Mod+Shift+T", Lang.t("選択した窓を現在の世界へ移動")],
            ["Space", Lang.t("対象を追加・解除")],
            ["Enter × 2", Lang.t("実行")],
            ["Mod+R", Lang.t("状況指令")],
            ["Mod+Shift+R", Lang.t("状況指令を取消")],
            ["Mod+D", Lang.t("形態選択")],
            ["Mod+Shift+D", Lang.t("基本形態")],
            ["Mod+Shift+F", Lang.t("形態切替")],
            ["Mod+N", Lang.t("通知   ·   Delete   削除")],
            ["Mod+Shift+N", Lang.t("通知を一時停止")]
        ],
        [
            Lang.t("画面・画像保存"),
            [Lang.t("Mod+Alt+矢印"), Lang.t("画面選択")],
            [Lang.t("Mod+Alt+Shift+矢印"), Lang.t("窓を画面へ移動")],
            ["Print · Mod+Shift+S", Lang.t("領域を選択")],
            [Lang.t("Mod+Shift+矢印"), Lang.t("領域を移動")],
            ["Mod+Ctrl+- / =", Lang.t("広さを変更")],
            ["Mod+Ctrl+Shift+- / =", Lang.t("高さを変更")],
            ["p", Lang.t("矢印の表示・非表示")],
            ["Enter", Lang.t("保存   ·   Ctrl+c   コピー")],
            ["Esc", Lang.t("取消")],
            ["Ctrl+Print · Mod+Ctrl+S", Lang.t("全画面")],
            ["Alt+Print · Mod+Alt+S", Lang.t("選択中の窓")],
            ["Mod+Alt+R", Lang.t("画面録画の開始・停止")],
            ["Mod+Alt+Shift+R", Lang.t("領域を録画")]
        ],
        [
            Lang.t("音声・接続・電源"),
            ["Mod+Alt+A", Lang.t("音声の状態")],
            ["Mod+Alt+- / =", Lang.t("音量変更")],
            ["Mod+Alt+4", Lang.t("消音切替")],
            ["Mod+Alt+M", Lang.t("マイク消音")],
            ["Mod+Alt+P", Lang.t("再生・一時停止")],
            ["Mod+Alt+[/]", Lang.t("前・次の音源")],
            ["Mod+Alt+B", Lang.t("Bluetooth 設定")],
            ["Mod+Alt+W", Lang.t("Wi-Fi 設定")],
            ["Mod+Alt+V", Lang.t("VPN 設定")],
            ["Mod+Alt+U", Lang.t("USB 起動")],
            ["Mod+Alt+L", Lang.t("施錠")],
            ["Mod+Alt+C", Lang.t("起動維持切替")],
            ["Mod+F6", Lang.t("画面上の操作")],
            ["Mod+I", Lang.t("画面右の表示")],
            ["Mod+Shift+I", Lang.t("状態表示")],
            ["Mod+Alt+I", Lang.t("稼働状況を再取得")]
        ],
        [
            Lang.t("端末   ·   Foot / Zsh"),
            ["Ctrl+Shift+c / v", Lang.t("コピー・貼り付け")],
            ["Shift+PgUp / PgDn", Lang.t("履歴を移動")],
            ["Ctrl+a / e", Lang.t("行頭・行末")],
            ["Tab", Lang.t("入力補完")],
            ["Ctrl+r", Lang.t("履歴を検索")],
            ["Ctrl+t", Lang.t("パス入力")],
            ["Alt+c", Lang.t("移動先を選択")],
            ["z", Lang.t("移動履歴から選択")],
            ["y", Lang.t("Yazi を開く")]
        ],
        [
            Lang.t("書類   ·   Yazi"),
            ["h / j / k / l", Lang.t("移動")],
            ["Space", Lang.t("選択")],
            ["y / x / p", Lang.t("コピー・切り取り・貼り付け")],
            ["r", Lang.t("名前変更")],
            ["s", Lang.t("名前検索   ·   f   一覧内を検索")],
            ["Ctrl+t", Lang.t("現在の位置を別タブで開く")],
            ["Ctrl+w", Lang.t("タブを閉じる")],
            ["Ctrl+PgUp / PgDn", Lang.t("前・次のタブ")],
            ["F1", Lang.t("キー配置")]
        ],
        [
            Lang.t("書類と検索   ·   Neovim"),
            ["Space", Lang.t("の後に入力")],
            ["w / q", Lang.t("保存・閉じる")],
            ["e / f", Lang.t("書類一覧・パス指定")],
            ["b / n / p / x", Lang.t("一覧・次・前・閉じる")],
            ["s / v", Lang.t("上下・左右に分ける")],
            ["h / j / k / l", Lang.t("窓を選択")],
            ["g / c", Lang.t("検索・結果一覧")],
            ["[ / ]", Lang.t("前・次の結果")],
            ["d", Lang.t("診断情報")],
            ["LSP · gd", Lang.t("定義   ·   grr   参照")],
            ["grn", Lang.t("名前変更   ·   gra   操作一覧")]
        ],
        [
            Lang.t("閲覧   ·   LibreWolf"),
            ["Ctrl+l", Lang.t("アドレス入力")],
            [Lang.t("Alt+左 / 右"), Lang.t("戻る・進む")],
            ["Ctrl+t / w", Lang.t("タブを開く・閉じる")],
            ["Ctrl+Shift+t", Lang.t("閉じたタブを復元")],
            ["Ctrl+Tab", Lang.t("次   ·   Shift で前へ")],
            ["Alt+1..8", Lang.t("タブを選択   ·   Alt+9   最後")],
            ["Ctrl+f", Lang.t("検索   ·   '   リンク検索")],
            ["Tab / Shift+Tab", Lang.t("次・前の項目")],
            ["F6", Lang.t("領域を切替   ·   Shift+F10   操作")]
        ],
        [
            Lang.t("窓と領域   ·   tmux"),
            ["Ctrl+Space", Lang.t("の後に入力")],
            ["c / n / p", Lang.t("窓を開く・次・前")],
            ["w / s", Lang.t("窓・接続先を選択")],
            ["Alt+h / l", Lang.t("窓を左右に移動")],
            ["| / -", Lang.t("左右・上下に分ける")],
            ["h / j / k / l", Lang.t("領域を選択")],
            ["H / J / K / L", Lang.t("広さを変更")],
            ["z", Lang.t("全面表示・復帰")],
            ["[", Lang.t("履歴   ·   v   選択   ·   y   コピー")],
            ["]", Lang.t("貼り付け   ·   d   接続を切る")]
        ]
    ]
}
