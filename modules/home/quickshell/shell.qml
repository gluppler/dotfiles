import Quickshell
import Quickshell.Io
import Quickshell.Wayland
import QtQuick

ShellRoot {
    id: root

    property var palette: ({})
    property bool paletteReady: false
    property bool pauseMenuOpen: false

    FileView {
        id: paletteFile
        path: Quickshell.env("XDG_CONFIG_HOME") ? (Quickshell.env("XDG_CONFIG_HOME") + "/quickshell/palette.json") : (Quickshell.env("HOME") + "/.config/quickshell/palette.json")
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

    TargetModel {
        id: targetModel
        windows: compositorAdapter.windows
    }

    IpcHandler {
        target: "commandMenu"
        function toggle(): void {
            root.pauseMenuOpen = false
            notifications.open = false
            compositorAdapter.toggleCommandMenu()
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

    Component {
        id: hudComp
        HudGauges {
            palette: root.palette
            adapter: compositorAdapter
        }
    }

    Component {
        id: cmdMenuComp
        CommandMenu {
            palette: root.palette
            adapter: compositorAdapter
        }
    }

    Component {
        id: pauseMenuComp
        PauseMenu {
            palette: root.palette
            adapter: compositorAdapter
            onCloseRequested: root.pauseMenuOpen = false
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
                visible: status === Image.Ready
            }
        }
    }

    Notifications {
        id: notifications
        palette: root.palette
        ready: root.paletteReady
        menuOpen: root.pauseMenuOpen || compositorAdapter.commandMenuOpen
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
        implicitWidth: 300
        implicitHeight: 116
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
        visible: root.paletteReady && compositorAdapter.commandMenuOpen
        WlrLayershell.keyboardFocus: compositorAdapter.commandMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: 268
        implicitHeight: 226
        color: "transparent"

        Loader {
            active: root.paletteReady && compositorAdapter.commandMenuOpen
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
        visible: root.paletteReady && root.pauseMenuOpen
        WlrLayershell.keyboardFocus: root.pauseMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
        implicitWidth: 280
        implicitHeight: 256
        color: "transparent"

        Loader {
            active: root.paletteReady && root.pauseMenuOpen
            anchors.centerIn: parent
            sourceComponent: pauseMenuComp
        }
    }
}
