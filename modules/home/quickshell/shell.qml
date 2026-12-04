import Quickshell
import Quickshell.Io
import Quickshell.Wayland
import QtQuick

ShellRoot {
    id: root

    property var palette: ({})
    property bool paletteReady: false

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
            compositorAdapter.toggleCommandMenu()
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
        implicitWidth: 280
        implicitHeight: 96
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
        implicitWidth: 240
        implicitHeight: 184
        color: "transparent"

        Loader {
            active: root.paletteReady
            anchors.fill: parent
            sourceComponent: cmdMenuComp
        }
    }
}
