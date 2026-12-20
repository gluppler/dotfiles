//@ pragma DefaultEnv QSG_ATLAS_WIDTH = 512
//@ pragma DefaultEnv QSG_ATLAS_HEIGHT = 512
//@ pragma DefaultEnv QSG_NO_DEPTH_BUFFER = 1
//@ pragma DefaultEnv QSG_NO_STENCIL_BUFFER = 1
import Quickshell
import Quickshell.Io
import Quickshell.Wayland
import QtCore
import QtQuick
import "." as UI

ShellRoot {
    id: root

    PersistentProperties {
        id: preferences
        reloadableId: "workstationPreferences"
        property var motionOverride: null
        property bool dnd: false
        property int driveFormIndex: -1
    }

    property var palette: ({})
    property bool paletteReady: false
    readonly property string loadStamp: String(Date.now())
    readonly property real rightInset: dashboardState.active ? 0.1925 : 0.009
    readonly property var usableScreens: Array.from(Quickshell.screens).filter(screen => screen.width > 0 && screen.height > 0)
    readonly property ShellScreen focusedScreen:
        usableScreens.find(screen => screen.name === compositorAdapter.focusedOutput) ?? null
    readonly property ShellScreen interactionScreen: focusedScreen ?? usableScreens[0] ?? null
    readonly property real interactionScale: screenScale(interactionScreen)
    property ShellScreen requestedCommandScreen: null
    readonly property ShellScreen commandScreen: availableScreen(requestedCommandScreen)
    readonly property real commandScale: screenScale(commandScreen)
    property ShellScreen requestedPauseScreen: null
    readonly property ShellScreen pauseScreen: availableScreen(requestedPauseScreen)
    property string requestedPauseSection: ""
    property bool pauseMenuOpen: false
    property bool pauseShowing: false
    property bool cmdShowing: false
    property bool shortcutMenuOpen: false
    readonly property bool activeMenu: pauseMenuOpen || shortcutMenuOpen || compositorAdapter.commandMenuOpen || compositorAdapter.targetModel?.open === true
    readonly property bool shortcutMenuBlocked: !paletteReady || !compositorAdapter.workspaceSnapshotReady
        || focusedScreen === null || pauseShowing || cmdShowing || notifications.open || compositorAdapter.targetModel?.open === true
    readonly property bool preferredReducedMotion: preferences.motionOverride ?? (root.palette.reducedMotion === true)
    property alias preferredDnd: preferences.dnd
    readonly property bool reducedMotion: preferredReducedMotion || driveForm?.motion === true
    readonly property bool dnd: preferredDnd || driveForm?.dnd === true
    property alias driveFormIndex: preferences.driveFormIndex
    readonly property var driveForm: driveFormProfiles[driveFormIndex]
    readonly property var driveFormProfiles: [
        { name: "ENGINEERING", title: Lang.t("開発"), desc: Lang.t("開発領域へ移動") },
        { name: "RESEARCH", title: Lang.t("調査"), desc: Lang.t("調査領域へ移動") },
        { name: "FOCUS", title: Lang.t("集中"), dnd: true, motion: true,
          desc: Lang.t("集中領域へ移動。通知表示と操作音を停止し、動きを減らす") },
        { name: "PRESENTATION", title: Lang.t("発表"), dnd: true,
          desc: Lang.t("発表領域へ移動。通知表示と操作音を停止する") }
    ]

    function applyDriveForm(index) {
        root.driveFormIndex = root.driveFormProfiles[index] ? index : -1
        if (root.requestedPauseSection === "Drive Forms") root.pauseMenuOpen = false
        if (root.driveForm) compositorAdapter.focusWorkspaceNamed(root.driveForm.name.toLowerCase())
        menuSounds.play("button-pressed", true)
    }

    FileView {
        path: `${Quickshell.env("XDG_CONFIG_HOME") || Quickshell.env("HOME") + "/.config"}/quickshell/palette.json`
        onLoaded: {
            try {
                root.palette = JSON.parse(text())
                root.paletteReady = true
            } catch (e) {
            }
        }
    }

    Adapter {
        id: compositorAdapter
    }

    onUsableScreensChanged: reconcileScreens()
    Component.onCompleted: reconcileScreens()

    function reconcileScreens() {
        if (!root.usableScreens.includes(root.calendarScreen)) root.calendarScreen = null
        if (!root.usableScreens.includes(root.requestedCommandScreen)) root.requestedCommandScreen = null
        if (!root.usableScreens.includes(root.requestedPauseScreen)) root.requestedPauseScreen = null
        if (root.usableScreens.length) return

        root.navigatingPills = false
        root.shortcutMenuOpen = false
        root.pauseMenuOpen = false
        root.requestedPauseSection = ""
        root.pauseShowing = false
        wallpaperPicker.active = false
        if (compositorAdapter.commandMenuOpen) compositorAdapter.toggleCommandMenu()
        root.cmdShowing = false
        notifications.open = false
        if (compositorAdapter.targetModel?.open) compositorAdapter.targetModel.dismiss()
    }

    onPauseMenuOpenChanged: {
        if (pauseMenuOpen) pauseShowing = true
        else wallpaperPicker.active = false
    }
    onCommandScreenChanged: if (commandMenuLoader.item) commandMenuLoader.item.shortcutHeld = false
    onShortcutMenuBlockedChanged: if (shortcutMenuBlocked) shortcutMenuOpen = false

    Connections {
        target: compositorAdapter
        function onCommandMenuOpenChanged() {
            if (compositorAdapter.commandMenuOpen) root.cmdShowing = true
        }
    }

    SoundCue {
        id: menuSounds
        muted: root.dnd
        coveredScreen: root.pauseShowing ? root.pauseScreen : root.calendarScreen
    }

    SituationCommand {
        id: situationCommand
        banners: notifications
        screen: root.interactionScreen
        viewportScale: root.interactionScale
        palette: root.palette
        ready: notifications.ready && !notifications.menuOpen && !notifications.open && (!root.dnd || notifications.critical)
        reducedMotion: root.reducedMotion
        adapter: compositorAdapter
        soundCue: menuSounds
    }

    function screenScale(screen) {
        return screen ? Math.max(0.65, Math.min(screen.width / 2560, screen.height / 1440)) : 1
    }

    function availableScreen(preferred) {
        return root.usableScreens.includes(preferred) ? preferred : root.interactionScreen
    }

    function toggleCommandMenu(screen, fromBar) {
        if (!root.interactionScreen) return
        compositorAdapter.targetModel.dismiss()
        root.pauseMenuOpen = false
        notifications.open = false
        if (!compositorAdapter.commandMenuOpen) root.requestedCommandScreen = screen ?? null
        compositorAdapter.toggleCommandMenu()
        if (!fromBar && compositorAdapter.commandMenuOpen) menuSounds.play("window-attention")
    }

    IpcHandler {
        target: "workstationConfig"
        function stamp(): string { return root.paletteReady && compositorAdapter.workspaceSnapshotReady ? root.loadStamp : "" }
        function reload(): void { Qt.callLater(() => Quickshell.reload(false)) }
    }

    IpcHandler {
        target: "commandMenu"
        function toggle(): void { root.toggleCommandMenu() }
        function searchReady(): bool { return commandMenuLoader.item?.searchReady === true }
    }

    IpcHandler {
        target: "shortcutMenu"
        function toggle(): void {
            if (!root.shortcutMenuBlocked) root.shortcutMenuOpen = !root.shortcutMenuOpen
        }
    }

    function togglePauseMenu(screen, section, fromBar) {
        if (!root.interactionScreen) return
        if (section) wallpaperPicker.active = false
        compositorAdapter.targetModel.dismiss()
        if (compositorAdapter.commandMenuOpen) compositorAdapter.toggleCommandMenu()
        notifications.open = false
        const open = !!section || !root.pauseMenuOpen
        if (root.pauseMenuOpen && section && section === root.requestedPauseSection)
            pauseMenuLoader.item?.openRequestedSection()
        if (open) root.requestedPauseSection = section || ""
        if (open && (screen || !root.pauseMenuOpen)) root.requestedPauseScreen = screen ?? null
        root.pauseMenuOpen = open
        if (!fromBar && root.pauseMenuOpen) menuSounds.play("window-attention")
    }

    IpcHandler {
        target: "pauseMenu"
        function toggle(): void { root.togglePauseMenu() }
        function keyMap(): void {
            root.togglePauseMenu(null, root.pauseMenuOpen && root.requestedPauseSection === "Key Map" ? "" : "Key Map")
        }
        function savePoint(): void { root.togglePauseMenu(null, "Save Point") }
    }

    IpcHandler {
        target: "notifications"
        function toggle(): void {
            if (!root.interactionScreen) return
            compositorAdapter.targetModel.dismiss()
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
        target: "shotlock"
        function toggle(): void {
            if (compositorAdapter.targetModel.open) {
                compositorAdapter.targetModel.dismiss()
            } else if (root.paletteReady && root.interactionScreen) {
                if (compositorAdapter.commandMenuOpen) compositorAdapter.toggleCommandMenu()
                root.pauseMenuOpen = false
                notifications.open = false
                compositorAdapter.targetModel.open = true
            }
        }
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
            if (root.interactionScreen) situationCommand.push(title, detail, cmd ? ["sh", "-c", cmd] : [])
        }
    }

    IpcHandler {
        target: "motion"
        function toggle(): void {
            preferences.motionOverride = !root.preferredReducedMotion
        }
    }

    IpcHandler {
        target: "dnd"
        function toggle(): void {
            root.preferredDnd = !root.preferredDnd
        }
    }

    IpcHandler {
        target: "driveForm"
        function open(): void { root.togglePauseMenu(null, "Drive Forms") }
        function reset(): void { root.applyDriveForm(-1) }
        function cycle(): void {
            root.applyDriveForm((root.driveFormIndex + 1) % root.driveFormProfiles.length)
        }
        function setForm(name: string): void {
            const upper = String(name || "").toUpperCase()
            const index = root.driveFormProfiles.findIndex(profile => profile.name === upper)
            if (index >= 0) root.applyDriveForm(index)
        }
    }

    property ShellScreen calendarScreen: null
    readonly property bool calendarBlocked: !paletteReady || !workspaceMetrics.unlocked
        || interactionScreen === null || activeMenu || notifications.open || worldTravel.open || compositorAdapter.overviewOpen

    property bool navigatingPills: false
    readonly property bool pillsBlocked: calendarBlocked || calendarScreen !== null || focusedScreen === null
    onPillsBlockedChanged: if (pillsBlocked) navigatingPills = false

    function toggleCalendar(screen, fromBar) {
        if (root.calendarBlocked || (!root.calendarScreen && !root.usableScreens.includes(screen))) return
        root.calendarScreen = root.calendarScreen ? null : screen
        if (!fromBar) menuSounds.play("button-pressed", true)
    }

    onCalendarBlockedChanged: if (calendarBlocked) calendarScreen = null
    onFocusedScreenChanged: {
        navigatingPills = false
        if (calendarScreen && focusedScreen && focusedScreen !== calendarScreen) calendarScreen = null
    }

    IpcHandler {
        target: "calendar"
        function toggle(): void { root.toggleCalendar(root.focusedScreen) }
    }

    SystemClock {
        id: workspaceClock
        precision: SystemClock.Minutes
    }

    UI.DashboardState {
        id: dashboardState
        path: (Quickshell.env("XDG_STATE_HOME") || Quickshell.env("HOME") + "/.local/state")
            + "/workstation/dashboard.ini"
    }

    component WallpaperFile: FileView {
        required property string preference
        path: (Quickshell.env("XDG_STATE_HOME") || Quickshell.env("HOME") + "/.local/state")
            + "/workstation/" + preference
        blockAllReads: true
        blockWrites: true
        printErrors: false
        property bool committed: false
        onSaved: committed = true
        function saveChoice(key) {
            reload()
            const data = key + "\n"
            if (text() === data) return true
            committed = false
            setText(data)
            return committed
        }
    }

    function locateWallpaper() {
        return StandardPaths.locate(StandardPaths.GenericDataLocation, "backgrounds/kingdom-hearts/active.jpg")
    }

    UI.WallpaperState {
        id: wallpaperState
        storage: WallpaperFile { preference: "wallpaper" }
        designs: root.palette.wallpaperDesigns ?? []
        personal: root.locateWallpaper()
        title: root.palette.defaultWallpaper ?? ""
        directory: root.palette.wallpaperDirectory ?? ""
    }

    WorkspaceMetrics {
        id: workspaceMetrics
        sections: dashboardState.active
        reducedMotion: root.reducedMotion
        enabled: root.paletteReady
        inputNode: pauseMenuLoader.item?.inputNode ?? null
    }

    IpcHandler {
        target: "workspaceStatus"
        function dashboard(): void { dashboardState.toggle() }
        function settings(): void { root.togglePauseMenu(null, "Dashboard") }
        function navigate(): void { root.navigatingPills = !root.pillsBlocked && !root.navigatingPills }
        function refresh(): void { workspaceMetrics.refresh() }
        function media(action: string): void { workspaceMetrics.media(action) }
    }

    Component {
        id: cmdMenuComp
        CommandMenu {
            theme: root.palette
            adapter: compositorAdapter
            outputName: root.commandScreen?.name ?? ""
            shortcutReady: open && commandMenuLoader.activeFocus && compositorAdapter.workspaceSnapshotReady
            soundCue: menuSounds
            reducedMotion: root.reducedMotion
            onHidden: {
                root.cmdShowing = false
                root.requestedCommandScreen = null
            }
            onPauseRequested: root.togglePauseMenu(root.commandScreen)
            onDriveFormRequested: root.togglePauseMenu(root.commandScreen, "Drive Forms")
        }
    }

    Component {
        id: pauseMenuComp
        UI.PauseMenu {
            dashboard: dashboardState
            theme: root.palette
            adapter: compositorAdapter
            soundCue: menuSounds
            now: workspaceClock.date
            open: root.pauseMenuOpen
            requestedSection: root.requestedPauseSection
            driveForms: root.driveFormProfiles
            currentDriveForm: root.driveFormIndex
            reducedMotion: root.reducedMotion
            preferredReducedMotion: root.preferredReducedMotion
            preferredDnd: root.preferredDnd
            onDndToggled: root.preferredDnd = !root.preferredDnd
            onWallpaperRequested: {
                wallpaperState.personal = root.locateWallpaper()
                wallpaperPicker.active = true
            }
            onCloseRequested: root.pauseMenuOpen = false
            onDriveFormSelected: index => root.applyDriveForm(index)
            onMotionToggled: preferences.motionOverride = !root.preferredReducedMotion
            onHidden: {
                root.pauseShowing = false
                root.requestedPauseScreen = null
            }
        }
    }

    Variants {
        model: root.usableScreens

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

            UI.WallpaperView {
                anchors.fill: parent
                gallery: wallpaperState
                selection: wallpaperState.selected
                theme: root.palette
                pixelRatio: wallpaperWindow.devicePixelRatio
                reducedMotion: root.reducedMotion
            }
        }
    }

    Notifications {
        id: notifications
        rightInset: root.rightInset
        screen: root.interactionScreen
        viewportScale: root.interactionScale
        palette: root.palette
        ready: workspaceMetrics.unlocked
        menuOpen: root.activeMenu || worldTravel.open
        dnd: root.dnd
        reducedMotion: root.reducedMotion
    }

    WorldTravel {
        id: worldTravel; theme: root.palette; adapter: compositorAdapter
        rightInset: root.rightInset
        screen: outputName ? root.usableScreens.find(s => s.name === outputName) ?? null : root.interactionScreen
        unit: root.screenScale(worldTravel.screen); ready: root.paletteReady && workspaceMetrics.unlocked
        menuOpen: root.interactionScreen === null || root.activeMenu || notifications.open || root.calendarScreen !== null
        reducedMotion: root.reducedMotion; soundCue: menuSounds
        onOverviewRequested: compositorAdapter.openOverview()
    }

    Variants {
        model: root.paletteReady ? root.usableScreens : []

        Scope {
            required property ShellScreen modelData

            PanelWindow {
                id: topBar
                screen: modelData
                anchors { top: true; left: true; right: true }
                margins {
                    top: Math.round(modelData.width * 0.0055)
                    left: Math.round(modelData.width * 0.009)
                    right: Math.round(modelData.width * root.rightInset)
                }
                implicitHeight: Math.round(modelData.width * 0.0236)
                visible: root.paletteReady
                exclusiveZone: implicitHeight
                color: "transparent"
                WlrLayershell.namespace: "workstation-top-bar"
                WlrLayershell.keyboardFocus: bar.navigating ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None

                WorkspaceBar {
                    id: bar
                    anchors.fill: parent
                    soundCue: menuSounds
                    calendarBlocked: root.calendarBlocked
                    worldBlocked: !worldTravel.open && worldTravel.menuOpen
                    navigating: root.navigatingPills && root.focusedScreen === modelData
                    onDismissed: root.navigatingPills = false
                    onCalendarRequested: root.toggleCalendar(modelData, true)
                    onSectionRequested: section => root.togglePauseMenu(modelData, section, true)
                    theme: root.palette
                    adapter: compositorAdapter
                    metrics: workspaceMetrics
                    now: workspaceClock.date
                    driveForm: root.driveForm?.title ?? Lang.t("基本")
                    reducedMotion: root.reducedMotion
                    outputName: modelData.name
                    onOverviewRequested: compositorAdapter.openOverview()
                    onCommandRequested: root.toggleCommandMenu(modelData, true)
                    onPauseRequested: root.togglePauseMenu(modelData, "", true)
                    onWorldTravelRequested: worldTravel.toggle(modelData)
                }
            }

            LazyLoader {
                active: root.calendarScreen !== null && !root.calendarBlocked

                PanelWindow {
                    id: calendarLayer
                    readonly property bool ownsCalendar: root.calendarScreen === modelData
                    anchors { top: true; bottom: true; left: true; right: true }
                    screen: modelData
                    visible: true
                    exclusionMode: ExclusionMode.Ignore
                    color: "transparent"
                    WlrLayershell.namespace: ownsCalendar ? "workstation-calendar" : "workstation-calendar-backdrop"
                    WlrLayershell.layer: WlrLayer.Overlay
                    WlrLayershell.keyboardFocus: ownsCalendar ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None

                    MouseArea {
                        id: backdrop
                        anchors.fill: parent
                        acceptedButtons: Qt.AllButtons
                        onPressed: event => {
                            if (!calendar.active || !calendar.contains(calendar.mapFromItem(backdrop, event.x, event.y)))
                                root.calendarScreen = null
                        }
                    }

                    Loader {
                        id: calendar
                        active: calendarLayer.ownsCalendar
                        focus: active
                        width: Math.round(Math.min(modelData.width * 0.50, modelData.height * 0.39))
                        x: Math.max(0, Math.round(topBar.margins.left + bar.clockCenter - width / 2))
                        y: Math.round(topBar.margins.top * 2 + topBar.implicitHeight)
                        sourceComponent: WorkspaceCalendar {
                            theme: root.palette
                            today: workspaceClock.date
                            calendarLocale: bar.clockLocale
                            soundCue: menuSounds
                            reducedMotion: root.reducedMotion
                            onDismissed: root.calendarScreen = null
                        }
                    }
                }
            }

            Component {
                id: hudComp
                HudGauges {
                    showMedia: !!(dashboardState.active & UI.DashboardState.Media)
                    showGauges: !!(dashboardState.active & UI.DashboardState.Gauges)
                    showPlaybackArt: rail.expandedMedia
                    theme: root.palette
                    soundCue: menuSounds
                    adapter: compositorAdapter
                    metrics: workspaceMetrics
                    mediaPlayer: workspaceMetrics.mediaPlayer
                    workspaceIndex: compositorAdapter.activeWorkspaceOn(modelData.name)
                    driveForm: root.driveForm?.title ?? Lang.t("基本")
                    dnd: root.dnd
                    reducedMotion: root.reducedMotion
                }
            }

            PanelWindow {
                id: statusRail
                readonly property int insetRight: Math.round(modelData.width * 0.0085)
                readonly property int insetVertical: Math.round(modelData.width * 0.0082)
                screen: modelData
                anchors { top: true; bottom: true; right: true }
                implicitWidth: Math.round(modelData.width * 0.1745) + insetRight
                visible: topBar.backingWindowVisible && dashboardState.active !== 0
                margins.top: -topBar.margins.top - topBar.implicitHeight
                exclusiveZone: implicitWidth
                color: "transparent"
                WlrLayershell.namespace: "workstation-status-rail"
                mask: Region { item: rail }

                WorkspaceStatus {
                    id: rail
                    sections: dashboardState.active
                    expandedMedia: sections === UI.DashboardState.Media
                        && workspaceMetrics.unlocked && !!workspaceMetrics.mediaPlayer?.isPlaying
                    availableHeight: parent.height - 2 * statusRail.insetVertical
                    anchors.left: parent.left
                    anchors.right: parent.right
                    anchors.rightMargin: statusRail.insetRight
                    height: implicitHeight
                    y: statusRail.insetVertical
                    theme: root.palette
                    metrics: workspaceMetrics
                    gauges: hudComp
                    reducedMotion: root.reducedMotion
                }
            }
        }
    }

    PanelWindow {
        id: commandWindow
        anchors {
            bottom: true
            left: true
        }
        margins {
            bottom: Math.round(24 * root.commandScale)
            left: Math.round(24 * root.commandScale)
        }
        screen: root.commandScreen
        visible: root.commandScreen !== null && root.paletteReady && root.cmdShowing
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.keyboardFocus: compositorAdapter.commandMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: Math.round(352 * root.commandScale)
        implicitHeight: commandMenuLoader.item?.implicitHeight ?? Math.round(372 * root.commandScale)
        color: "transparent"

        Loader {
            id: commandMenuLoader
            active: commandWindow.visible
            focus: true
            anchors.fill: parent
            sourceComponent: cmdMenuComp
        }
    }

    PanelWindow {
        id: shortcutWindow
        readonly property bool held: commandMenuLoader.item?.shortcutHeld ?? false
        readonly property real unit: held ? root.commandScale : root.interactionScale
        anchors { bottom: true; left: true }
        margins {
            bottom: Math.round((held ? 32 : 16) * unit) + (held ? commandWindow.implicitHeight : 0)
            left: Math.round(16 * unit)
        }
        screen: held ? root.commandScreen : root.focusedScreen
        visible: held ? root.commandScreen !== null : root.shortcutMenuOpen && !root.shortcutMenuBlocked
        implicitWidth: Math.round(268 * unit)
        implicitHeight: Math.round(156 * unit)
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
                readonly property real unit: shortcutWindow.unit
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
                        text: Lang.t("ショートカット")
                        color: root.palette.accentGold
                        font.family: root.palette.fontData || root.palette.fontUi
                        font.pixelSize: 15 * shortcutDeck.unit
                        font.bold: true
                    }

                    Repeater {
                        model: [Lang.t("端末"), Lang.t("書類"), Lang.t("閲覧"), Lang.t("消音切替")]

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
                                    font.family: root.palette.fontUi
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
        id: pauseWindow
        anchors { top: true; bottom: true; left: true; right: true }
        screen: root.pauseScreen
        visible: root.pauseScreen !== null && root.paletteReady && root.pauseShowing && pauseMenuLoader.status === Loader.Ready
        WlrLayershell.keyboardFocus: visible && root.pauseMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        exclusionMode: ExclusionMode.Ignore
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.namespace: "workstation-pause"
        color: "transparent"

        Loader {
            id: pauseMenuLoader
            active: root.pauseScreen !== null && root.paletteReady && root.pauseShowing
            focus: !wallpaperPicker.active
            enabled: !wallpaperPicker.active
            anchors.fill: parent
            sourceComponent: pauseMenuComp
            onStatusChanged: if (status === Loader.Error) {
                root.pauseMenuOpen = false
                root.pauseShowing = false
                root.requestedPauseScreen = null
            }
        }
        Loader {
            id: wallpaperPicker
            anchors.fill: parent
            active: false
            focus: active
            sourceComponent: UI.WallpaperPicker {
                gallery: wallpaperState
                lockStorage: WallpaperFile { preference: "lock-wallpaper" }
                theme: root.palette
                reducedMotion: root.reducedMotion
                soundCue: menuSounds
                pixelRatio: pauseWindow.devicePixelRatio
                onFinished: applied => {
                    wallpaperPicker.active = false
                    if (applied) root.pauseMenuOpen = false
                }
            }
        }
    }

    PanelWindow {
        id: shotlockWindow
        anchors { top: true; right: true }
        margins { top: 16 * root.interactionScale; right: 16 * root.interactionScale }
        screen: root.interactionScreen
        visible: root.interactionScreen !== null && compositorAdapter.targetModel?.open === true
        implicitWidth: Math.max(1, Math.min(440 * root.interactionScale, (root.interactionScreen?.width ?? 0) - 2 * margins.right))
        implicitHeight: shotlockLoader.item?.implicitHeight ?? 1
        exclusionMode: ExclusionMode.Ignore
        WlrLayershell.namespace: "workstation-shotlock"
        WlrLayershell.layer: WlrLayer.Overlay
        WlrLayershell.keyboardFocus: visible ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        color: "transparent"
        mask: Region {}

        Loader {
            id: shotlockLoader
            anchors.fill: parent
            active: shotlockWindow.visible
            focus: true
            sourceComponent: Shotlock {
                targets: compositorAdapter.targetModel
                driveForms: root.driveFormProfiles
                theme: root.palette
                unit: root.interactionScale
                reducedMotion: root.reducedMotion
            }
        }
    }
}
