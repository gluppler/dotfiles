import Quickshell
import Quickshell.Io
import Quickshell.Wayland
import QtQuick

ShellRoot {
    id: root

    property var palette: ({})
    property bool paletteReady: false
    property bool pauseMenuOpen: false
    property bool pauseShowing: false
    property bool cmdShowing: false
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

    Connections {
        target: compositorAdapter
        function onCommandMenuOpenChanged() {
            if (compositorAdapter.commandMenuOpen) root.cmdShowing = true
        }
    }

    TargetModel {
        id: targetModel
        windows: compositorAdapter.windows
    }

    SoundCue {
        id: soundCue
        muted: root.dnd
    }

    SituationCommand {
        id: situationCommand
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
        target: "pauseMenu"
        function toggle(): void {
            if (compositorAdapter.commandMenuOpen) {
                compositorAdapter.toggleCommandMenu()
            }
            notifications.open = false
            root.pauseMenuOpen = !root.pauseMenuOpen
            if (root.pauseMenuOpen) {
                soundCue.play("window-attention")
            }
        }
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
        function cycle(): void {
            compositorAdapter.cycleTarget(1)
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

    Component {
        id: hudComp
        HudGauges {
            palette: root.palette
            adapter: compositorAdapter
            driveForm: root.driveFormProfiles[root.driveFormIndex].name
            dnd: root.dnd
            reducedMotion: root.reducedMotion
        }
    }

    Component {
        id: cmdMenuComp
        CommandMenu {
            palette: root.palette
            adapter: compositorAdapter
            soundCue: soundCue
            reducedMotion: root.reducedMotion
            onHidden: root.cmdShowing = false
        }
    }

    Component {
        id: pauseMenuComp
        PauseMenu {
            palette: root.palette
            adapter: compositorAdapter
            soundCue: soundCue
            open: root.pauseMenuOpen
            reducedMotion: root.reducedMotion
            onCloseRequested: root.pauseMenuOpen = false
            onMotionToggled: root.reducedMotion = !root.reducedMotion
            onHidden: root.pauseShowing = false
        }
    }

    Variants {
        model: Quickshell.screens

        PanelWindow {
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
                anchors.fill: parent
                source: "file://" + (Quickshell.env("XDG_DATA_HOME") || (Quickshell.env("HOME") + "/.local/share")) + "/backgrounds/kingdom-hearts/active.jpg"
                fillMode: Image.PreserveAspectCrop
                asynchronous: true
                cache: false
                opacity: status === Image.Ready ? 1 : 0
                Behavior on opacity {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 420; easing.type: Easing.OutCubic }
                }
            }
        }
    }

    Notifications {
        id: notifications
        palette: root.palette
        ready: root.paletteReady
        menuOpen: root.pauseMenuOpen || compositorAdapter.commandMenuOpen
        dnd: root.dnd
        reducedMotion: root.reducedMotion
        soundCue: soundCue
    }

    PanelWindow {
        anchors {
            top: true
            left: true
        }
        margins {
            top: 12
            left: 12
        }
        visible: root.paletteReady
        implicitWidth: 360
        implicitHeight: 160
        color: "transparent"

        Loader {
            active: root.paletteReady
            anchors.fill: parent
            sourceComponent: hudComp
        }
    }

    PanelWindow {
        anchors {
            bottom: true
            left: true
        }
        margins {
            bottom: 16
            left: 16
        }
        visible: root.paletteReady && root.cmdShowing
        WlrLayershell.keyboardFocus: compositorAdapter.commandMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: 268
        implicitHeight: 226
        color: "transparent"

        Loader {
            active: root.paletteReady && root.cmdShowing
            anchors.fill: parent
            sourceComponent: cmdMenuComp
        }
    }

    PanelWindow {
        anchors {
            top: true
            bottom: true
            left: true
            right: true
        }
        visible: root.paletteReady && root.pauseShowing
        WlrLayershell.keyboardFocus: root.pauseMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: 280
        implicitHeight: 256
        color: "transparent"

        Loader {
            active: root.paletteReady && root.pauseShowing
            anchors.centerIn: parent
            sourceComponent: pauseMenuComp
        }
    }
}
