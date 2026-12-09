import Quickshell
import Quickshell.Io
import Quickshell.Wayland
import QtQuick

ShellRoot {
    id: root

    property var palette: ({})
    property bool paletteReady: false
    readonly property ShellScreen focusedScreen:
        Array.from(Quickshell.screens).find(screen => screen.name === compositorAdapter.focusedOutput) ?? null
    readonly property ShellScreen interactionScreen: focusedScreen ?? Quickshell.screens[0] ?? null
    readonly property real interactionScale: interactionScreen
        ? Math.max(0.65, Math.min(interactionScreen.width / 2560, interactionScreen.height / 1440)) : 1
    property ShellScreen requestedPauseScreen: null
    property string requestedPauseSection: ""
    property bool pauseMenuOpen: false
    property bool pauseShowing: false
    property bool cmdShowing: false
    property bool shortcutMenuOpen: false
    readonly property bool shortcutMenuBlocked: !paletteReady || !compositorAdapter.workspaceSnapshotReady
        || focusedScreen === null || pauseShowing || cmdShowing || notifications.open
    property bool reducedMotion: false
    property bool dnd: false
    property int driveFormIndex: 0
    readonly property var driveFormProfiles: [
        { name: "ENGINEERING", workspace: 1, dnd: false },
        { name: "RESEARCH", workspace: 2, dnd: false },
        { name: "FOCUS", workspace: 3, dnd: true },
        { name: "PRESENTATION", workspace: 4, dnd: true }
    ]

    function applyDriveForm(index) {
        var count = root.driveFormProfiles.length
        var next = ((index % count) + count) % count
        var profile = root.driveFormProfiles[next]
        root.driveFormIndex = next
        root.dnd = profile.dnd
        compositorAdapter.focusWorkspace(profile.workspace)
        soundCue.play("button-pressed")
    }

    FileView {
        id: paletteFile
        path: Quickshell.env("XDG_CONFIG_HOME") ? (Quickshell.env("XDG_CONFIG_HOME") + "/quickshell/palette.json") : (Quickshell.env("HOME") + "/.config/quickshell/palette.json")
        onLoaded: {
            try {
                root.palette = JSON.parse(text())
                root.reducedMotion = root.palette.reducedMotion === true
                root.paletteReady = true
            } catch (e) {
            }
        }
    }

    Adapter {
        id: compositorAdapter
    }

    onPauseMenuOpenChanged: if (pauseMenuOpen) pauseShowing = true
    onShortcutMenuBlockedChanged: if (shortcutMenuBlocked) shortcutMenuOpen = false

    Connections {
        target: compositorAdapter
        function onCommandMenuOpenChanged() {
            if (compositorAdapter.commandMenuOpen) root.cmdShowing = true
        }
    }

    SoundCue {
        id: soundCue
        muted: root.dnd
    }

    SituationCommand {
        id: situationCommand
        screen: root.interactionScreen
        viewportScale: root.interactionScale
        palette: root.palette
        ready: root.paletteReady
        reducedMotion: root.reducedMotion
        adapter: compositorAdapter
        soundCue: soundCue
    }

    IpcHandler {
        target: "commandMenu"
        function toggle(): void {
            root.pauseMenuOpen = false
            notifications.open = false
            compositorAdapter.toggleCommandMenu()
            if (compositorAdapter.commandMenuOpen) {
                soundCue.play("window-attention")
            }
        }
    }

    IpcHandler {
        target: "shortcutMenu"
        function toggle(): void {
            if (!root.shortcutMenuBlocked) root.shortcutMenuOpen = !root.shortcutMenuOpen
        }
    }

    function togglePauseMenu(screen, section) {
        if (compositorAdapter.commandMenuOpen) compositorAdapter.toggleCommandMenu()
        notifications.open = false
        root.requestedPauseSection = section || ""
        if (!root.pauseMenuOpen) root.requestedPauseScreen = screen ?? null
        root.pauseMenuOpen = !!section || !root.pauseMenuOpen
        if (root.pauseMenuOpen) soundCue.play("window-attention")
    }

    IpcHandler {
        target: "pauseMenu"
        function toggle(): void { root.togglePauseMenu() }
        function savePoint(): void { root.togglePauseMenu(null, "Save Point") }
    }

    IpcHandler {
        target: "notifications"
        function toggle(): void {
            if (compositorAdapter.commandMenuOpen) {
                compositorAdapter.toggleCommandMenu()
            }
            root.pauseMenuOpen = false
            notifications.open = !notifications.open
        }
    }

    IpcHandler {
        target: "lockOn"
        function toggle(): void { compositorAdapter.toggleTarget() }
        function cycle(): void { compositorAdapter.cycleTarget(1) }
        function previous(): void { compositorAdapter.cycleTarget(-1) }
        function focus(): void { compositorAdapter.focusTarget() }
    }

    IpcHandler {
        target: "situation"
        function trigger(): void {
            situationCommand.trigger()
        }
        function dismiss(): void {
            situationCommand.dismiss()
        }
        function push(title: string, detail: string, cmd: string): void {
            situationCommand.push(title, detail, cmd ? ["sh", "-c", cmd] : [], 12000)
        }
    }

    IpcHandler {
        target: "motion"
        function toggle(): void {
            root.reducedMotion = !root.reducedMotion
        }
    }

    IpcHandler {
        target: "dnd"
        function toggle(): void {
            root.dnd = !root.dnd
        }
    }

    IpcHandler {
        target: "driveForm"
        function cycle(): void {
            root.applyDriveForm(root.driveFormIndex + 1)
        }
        function setForm(name: string): void {
            var upper = String(name || "").toUpperCase()
            for (var i = 0; i < root.driveFormProfiles.length; i++) {
                if (root.driveFormProfiles[i].name === upper) {
                    root.applyDriveForm(i)
                    return
                }
            }
        }
    }

    SystemClock {
        id: workspaceClock
        precision: SystemClock.Minutes
    }

    WorkspaceMetrics {
        id: workspaceMetrics
        enabled: root.paletteReady
    }

    IpcHandler {
        target: "workspaceStatus"
        function refresh(): void { workspaceMetrics.refresh() }
    }

    component EdgeReservation: PanelWindow {
        implicitWidth: 1
        implicitHeight: 1
        color: "transparent"
        mask: Region {}
        WlrLayershell.layer: WlrLayer.Bottom
    }

    Component {
        id: cmdMenuComp
        CommandMenu {
            palette: root.palette
            adapter: compositorAdapter
            soundCue: soundCue
            reducedMotion: root.reducedMotion
            onHidden: root.cmdShowing = false
            onPauseRequested: root.togglePauseMenu()
            onDriveFormRequested: root.applyDriveForm(root.driveFormIndex + 1)
        }
    }

    Component {
        id: pauseMenuComp
        PauseMenu {
            theme: root.palette
            adapter: compositorAdapter
            soundCue: soundCue
            now: workspaceClock.date
            open: root.pauseMenuOpen
            requestedSection: root.requestedPauseSection
            reducedMotion: root.reducedMotion
            onCloseRequested: root.pauseMenuOpen = false
            onMotionToggled: root.reducedMotion = !root.reducedMotion
            onHidden: {
                root.pauseShowing = false
                root.requestedPauseScreen = null
            }
        }
    }

    Variants {
        model: Quickshell.screens

        PanelWindow {
            id: wallpaperWindow
            required property ShellScreen modelData
            screen: modelData
            anchors { top: true; bottom: true; left: true; right: true }
            exclusionMode: ExclusionMode.Ignore
            WlrLayershell.layer: WlrLayer.Background
            WlrLayershell.namespace: "workstation-wallpaper"
            visible: root.paletteReady
            mask: Region {}
            color: root.palette.surface0 ?? "black"

            Rectangle {
                anchors.fill: parent
                gradient: Gradient {
                    GradientStop { position: 0; color: root.palette.surface1 ?? "black" }
                    GradientStop { position: 1; color: root.palette.surface0 ?? "black" }
                }
            }

            Image {
                id: wallpaper
                property bool useDefaultWallpaper: false
                anchors.fill: parent
                source: useDefaultWallpaper
                    ? (root.palette.defaultWallpaper ?? "")
                    : ("file://" + (Quickshell.env("XDG_DATA_HOME") || (Quickshell.env("HOME") + "/.local/share")) + "/backgrounds/kingdom-hearts/active.jpg")
                onStatusChanged: if (status === Image.Error) useDefaultWallpaper = true
                fillMode: Image.PreserveAspectCrop
                sourceSize.width: useDefaultWallpaper
                    ? Math.ceil(Math.max(width, height * 5 / 3) * (wallpaperWindow.devicePixelRatio || 1))
                    : 0
                asynchronous: true
                cache: false
                opacity: status === Image.Ready ? 1 : 0
                Behavior on opacity {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 420; easing.type: Easing.OutCubic }
                }
            }

            Rectangle {
                anchors.fill: parent
                opacity: wallpaper.opacity
                gradient: Gradient {
                    GradientStop { position: 0; color: root.palette.wallpaperTintTop ?? "transparent" }
                    GradientStop { position: 0.5; color: root.palette.wallpaperTintMiddle ?? "transparent" }
                    GradientStop { position: 1; color: root.palette.wallpaperTintBottom ?? "transparent" }
                }
            }
        }
    }

    Notifications {
        id: notifications
        screen: root.interactionScreen
        viewportScale: root.interactionScale
        palette: root.palette
        ready: root.paletteReady
        menuOpen: root.pauseMenuOpen || compositorAdapter.commandMenuOpen
        dnd: root.dnd
        reducedMotion: root.reducedMotion
        soundCue: soundCue
    }

    Variants {
        model: root.paletteReady ? Quickshell.screens : []

        Scope {
            required property ShellScreen modelData

            PanelWindow {
                id: topBar
                screen: modelData
                anchors { top: true; left: true; right: true }
                margins {
                    top: Math.round(modelData.width * 0.0055)
                    left: Math.round(modelData.width * 0.009)
                    right: Math.round(modelData.width * 0.1925)
                }
                implicitHeight: Math.round(modelData.width * 0.0236)
                visible: root.paletteReady
                exclusionMode: ExclusionMode.Ignore
                color: "transparent"
                WlrLayershell.namespace: "workstation-top-bar"

                WorkspaceBar {
                    anchors.fill: parent
                    palette: root.palette
                    adapter: compositorAdapter
                    now: workspaceClock.date
                    driveForm: ["基本", "調査", "集中", "発表"][root.driveFormIndex]
                    reducedMotion: root.reducedMotion
                    outputName: modelData.name
                    onPauseRequested: root.togglePauseMenu(modelData)
                }
            }

            Component {
                id: hudComp
                HudGauges {
                    palette: root.palette
                    adapter: compositorAdapter
                    workspaceIndex: compositorAdapter.activeWorkspaceOn(modelData.name)
                    driveForm: root.driveFormProfiles[root.driveFormIndex].name
                    dnd: root.dnd
                    reducedMotion: root.reducedMotion
                }
            }

            PanelWindow {
                id: statusRail
                screen: modelData
                anchors { top: true; bottom: true; right: true }
                margins {
                    top: Math.round(modelData.width * 0.0082)
                    bottom: Math.round(modelData.width * 0.0082)
                    right: Math.round(modelData.width * 0.0085)
                }
                implicitWidth: Math.round(modelData.width * 0.1745)
                visible: root.paletteReady
                exclusionMode: ExclusionMode.Ignore
                color: "transparent"
                WlrLayershell.namespace: "workstation-status-rail"

                WorkspaceStatus {
                    anchors.fill: parent
                    palette: root.palette
                    metrics: workspaceMetrics
                    gauges: hudComp
                    reducedMotion: root.reducedMotion
                }
            }

            EdgeReservation {
                screen: modelData
                anchors.top: true
                exclusiveZone: topBar.implicitHeight + topBar.margins.top
                visible: topBar.visible
                WlrLayershell.namespace: "workstation-top-reservation"
            }

            EdgeReservation {
                screen: modelData
                anchors.right: true
                exclusiveZone: statusRail.implicitWidth + statusRail.margins.right
                visible: statusRail.visible
                WlrLayershell.namespace: "workstation-right-reservation"
            }
        }
    }

    PanelWindow {
        anchors {
            bottom: true
            left: true
        }
        margins {
            bottom: Math.round(16 * root.interactionScale)
            left: Math.round(16 * root.interactionScale)
        }
        screen: root.interactionScreen
        visible: screen !== null && root.paletteReady && root.cmdShowing
        WlrLayershell.keyboardFocus: compositorAdapter.commandMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: Math.round(268 * root.interactionScale)
        implicitHeight: commandMenuLoader.item?.implicitHeight ?? Math.round(226 * root.interactionScale)
        color: "transparent"

        Loader {
            id: commandMenuLoader
            active: root.paletteReady && root.cmdShowing
            anchors.fill: parent
            sourceComponent: cmdMenuComp
        }
    }

    PanelWindow {
        id: shortcutWindow
        anchors { bottom: true; left: true }
        margins {
            bottom: Math.round(16 * root.interactionScale)
            left: Math.round(16 * root.interactionScale)
        }
        screen: root.focusedScreen
        visible: root.shortcutMenuOpen && !root.shortcutMenuBlocked
        implicitWidth: Math.round(268 * root.interactionScale)
        implicitHeight: Math.round(156 * root.interactionScale)
        exclusionMode: ExclusionMode.Ignore
        WlrLayershell.namespace: "workstation-shortcut-menu"
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.keyboardFocus: WlrKeyboardFocus.None
        mask: Region {}
        color: "transparent"

        Loader {
            active: shortcutWindow.visible
            anchors.fill: parent
            sourceComponent: Rectangle {
                id: shortcutDeck
                readonly property real unit: root.interactionScale
                color: root.palette.surface1
                border.color: root.palette.accentGold
                border.width: root.palette.borderWidth * unit
                radius: root.palette.radius * unit
                NumberAnimation on opacity {
                    from: 0
                    to: 1
                    duration: 180
                    easing.type: Easing.OutCubic
                }
                transform: Translate {
                    y: root.reducedMotion ? 0 : (1 - shortcutDeck.opacity) * 12 * shortcutDeck.unit
                }

                Column {
                    anchors.fill: parent
                    anchors.margins: 10 * shortcutDeck.unit
                    spacing: 4 * shortcutDeck.unit

                    Text {
                        text: "ショートカット"
                        color: root.palette.accentGold
                        font.family: root.palette.fontData || root.palette.fontUi
                        font.pixelSize: 15 * shortcutDeck.unit
                        font.bold: true
                    }

                    Repeater {
                        model: ["foot", "Yazi", "LibreWolf", "Audio mute"]

                        delegate: Row {
                            id: slot
                            required property int index
                            required property string modelData
                            height: 25 * shortcutDeck.unit
                            spacing: 10 * shortcutDeck.unit

                            Rectangle {
                                width: 116 * shortcutDeck.unit
                                height: slot.height
                                radius: root.palette.radius * shortcutDeck.unit
                                color: root.palette.surface0
                                border.color: root.palette.border
                                border.width: root.palette.borderWidth * shortcutDeck.unit / 2

                                Text {
                                    anchors.centerIn: parent
                                    text: "Super+Alt+" + (slot.index + 1)
                                    color: root.palette.accentInfo
                                    font.family: root.palette.fontMono
                                    font.pixelSize: 13 * shortcutDeck.unit
                                }
                            }

                            Text {
                                anchors.verticalCenter: parent.verticalCenter
                                text: slot.modelData
                                color: root.palette.textPrimary
                                font.family: root.palette.fontUi
                                font.pixelSize: 15 * shortcutDeck.unit
                            }
                        }
                    }
                }
            }
        }
    }

    PanelWindow {
        anchors {
            top: true
            bottom: true
            left: true
            right: true
        }
        screen: root.requestedPauseScreen ?? root.interactionScreen
        visible: screen !== null && root.paletteReady && root.pauseShowing
        WlrLayershell.keyboardFocus: root.pauseMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        exclusionMode: ExclusionMode.Ignore
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.namespace: "workstation-pause"
        color: "transparent"

        Loader {
            active: root.paletteReady && root.pauseShowing
            anchors.fill: parent
            sourceComponent: pauseMenuComp
        }
    }
}
