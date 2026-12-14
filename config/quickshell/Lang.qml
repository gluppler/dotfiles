pragma Singleton

import QtQuick
import Quickshell
import Quickshell.Io

Singleton {
    id: root

    property string chosen: saved.text().trim()
    readonly property string fallback: parse(palette.text()).language || "en"
    readonly property var english: parse(table.text())
    readonly property string code: chosen === "en" || chosen === "ja" ? chosen : fallback

    function t(text) {
        return code === "ja" ? text : english[text] ?? text
    }

    function parse(text) {
        try {
            return JSON.parse(text)
        } catch (e) {
            return {}
        }
    }

    FileView {
        id: palette
        blockLoading: true
        path: `${Quickshell.env("XDG_CONFIG_HOME") || Quickshell.env("HOME") + "/.config"}/quickshell/palette.json`
    }

    FileView {
        id: table
        blockLoading: true
        path: `${Quickshell.env("XDG_CONFIG_HOME") || Quickshell.env("HOME") + "/.config"}/quickshell/strings-en.json`
    }

    FileView {
        id: saved
        blockLoading: true
        printErrors: false
        path: `${Quickshell.env("XDG_STATE_HOME") || Quickshell.env("HOME") + "/.local/state"}/workstation/language`
    }

    IpcHandler {
        target: "language"
        function set(code: string): void {
            root.chosen = code
        }
    }
}
