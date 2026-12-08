import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var palette
    required property var adapter
    property var soundCue: null
    property bool reducedMotion: false
    property int selectedIndex: 0
    property int category: -1
    property string errorText: ""
    readonly property bool open: adapter ? adapter.commandMenuOpen : false
    readonly property real unit: width / 268
    readonly property real rowPitch: 38 * unit
    property real shown: 0
    signal hidden()
    signal pauseRequested()
    signal driveFormRequested()

    readonly property var categories: [
        { label: "Launch", desc: "Choose an application", entries: [
            { label: "Terminal", desc: "Open foot", command: ["foot"] },
            { label: "Files", desc: "Open Yazi", command: ["foot", "-e", "yazi"] },
            { label: "Browser", desc: "Open LibreWolf", command: ["librewolf"] },
            { label: "tmux", desc: "Attach the workstation session", command: ["foot", "-e", "tmux", "new-session", "-A", "-s", "workstation"] }
        ] },
        { label: "Windows", desc: "Choose a window target", entries: [
            { label: "Next target", desc: "Focus the next window", run: () => cycleTarget(1) },
            { label: "Previous target", desc: "Focus the previous window", run: () => cycleTarget(-1) },
            { label: "Focus target", desc: "Focus the locked window", run: () => focusTarget() }
        ] },
        { label: "Workspaces", desc: "Choose a workspace action", entries: [
            { label: "World Map", desc: "Open the Niri overview", run: () => adapter.openOverview() },
            { label: "Next world", desc: "Focus the workspace below", run: () => nextWorkspace() }
        ] },
        { label: "System", desc: "Choose a desktop control", entries: [
            { label: "Pause Menu", desc: "Open desktop controls", run: () => pauseRequested() },
            { label: "Drive Form", desc: "Cycle the workflow mode", run: () => driveFormRequested() }
        ] }
    ]
    readonly property var slots: category < 0 ? categories : categories[category].entries
    readonly property string description: errorText || ((slots[selectedIndex]?.desc ?? "") + " · Enter")

    focus: open
    implicitHeight: Math.round((74 + 38 * slots.length) * unit)
    color: palette.surface1
    border.color: palette.accentGold
    border.width: palette.borderWidth
    radius: palette.radius

    opacity: shown
    transform: Translate { x: root.reducedMotion ? 0 : (root.shown - 1) * 28 * root.unit }

    Behavior on shown {
        NumberAnimation {
            duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.open ? Easing.OutExpo : Easing.InCubic
        }
    }

    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: {
        if (open) {
            select(-1, 0)
            forceActiveFocus()
        } else if (shown === 0) {
            hidden()
        }
    }
    onDescriptionChanged: if (open) descSwap.restart()

    Component.onCompleted: {
        descText.text = description
        shown = Qt.binding(function() { return root.open ? 1 : 0 })
        if (open) forceActiveFocus()
        else hidden()
    }

    SequentialAnimation {
        id: descSwap
        NumberAnimation { target: descText; property: "opacity"; to: 0; duration: root.reducedMotion ? 0 : 70 }
        ScriptAction { script: descText.text = root.description }
        NumberAnimation { target: descText; property: "opacity"; to: 1; duration: root.reducedMotion ? 0 : 90 }
    }

    SequentialAnimation {
        id: tap
        NumberAnimation { target: gloveCursor; property: "tapOffset"; to: 6; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.OutCubic }
        NumberAnimation { target: gloveCursor; property: "tapOffset"; to: 0; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.InCubic }
    }

    function select(level, index) {
        selectedIndex = 0
        category = level
        selectedIndex = index
        errorText = ""
    }

    function move(step) {
        selectedIndex = (selectedIndex + step + slots.length) % slots.length
        errorText = ""
    }

    function back() {
        if (category >= 0) select(-1, category)
        else adapter.toggleCommandMenu()
    }

    function cycleTarget(step) {
        if (!adapter.windows.length) return false
        return adapter.cycleTarget(step)
    }

    function focusTarget() {
        const id = adapter.lockOnTargetId
        if (!adapter.windows.some(window => window.id === id)) return false
        return adapter.focusWindow(id)
    }

    function nextWorkspace() {
        const output = adapter.focusedOutput
        const index = adapter.activeWorkspace + 1
        if (!adapter.workspaceOn(output, index)) return false
        return adapter.focusWorkspaceOn(output, index)
    }

    function activateSlot(index) {
        if (!open || index < 0 || index >= slots.length) return
        if (soundCue) soundCue.play("button-pressed")
        tap.restart()
        if (category < 0) {
            select(index, 0)
            return
        }
        selectedIndex = index
        const item = slots[index]
        if (category !== 3 && !adapter.workspaceSnapshotReady) {
            errorText = "Compositor unavailable"
            return
        }
        const outcome = item.run ? item.run() : adapter.spawnCommand(item.command)
        if (outcome === false) {
            errorText = category === 1 ? "No eligible window target" : "Workspace unavailable"
        } else if (open) {
            adapter.toggleCommandMenu()
        }
    }

    Keys.onPressed: function(event) {
        if (!open || (event.modifiers & ~Qt.KeypadModifier)) return
        switch (event.key) {
        case Qt.Key_Up:
        case Qt.Key_K:
            move(-1)
            break
        case Qt.Key_Down:
        case Qt.Key_J:
            move(1)
            break
        case Qt.Key_Return:
        case Qt.Key_Enter:
        case Qt.Key_L:
        case Qt.Key_Right:
            if (!event.isAutoRepeat) activateSlot(selectedIndex)
            break
        case Qt.Key_Escape:
        case Qt.Key_H:
        case Qt.Key_Left:
            if (!event.isAutoRepeat) back()
            break
        default:
            if (event.key < Qt.Key_1 || event.key > Qt.Key_4) return
            if (!event.isAutoRepeat) activateSlot(event.key - Qt.Key_1)
        }
        event.accepted = true
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10 * root.unit
        spacing: 4 * root.unit

        Text {
            Layout.fillWidth: true
            text: root.category < 0 ? "指令" : root.categories[root.category].label
            color: root.palette.accentGold
            font.family: root.palette.fontData || root.palette.fontUi
            font.pixelSize: 12 * root.unit
            font.bold: true
            font.letterSpacing: 2.0 * root.unit
        }

        Item {
            id: list
            Layout.fillWidth: true
            Layout.preferredHeight: root.slots.length * root.rowPitch - 4 * root.unit

            Rectangle {
                id: slab
                width: parent.width
                height: 34 * root.unit
                y: root.selectedIndex * root.rowPitch
                radius: root.palette.radius
                border.color: root.palette.lightCanvas
                border.width: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: root.palette.gaugeMpCobalt }
                    GradientStop { position: 0.55; color: root.palette.lightSelectBarStart }
                    GradientStop { position: 1.0; color: root.palette.gaugeMpCobalt }
                }
                Behavior on y {
                    NumberAnimation { duration: root.reducedMotion ? 0 : 160; easing.type: Easing.OutExpo }
                }
            }

            Column {
                anchors.fill: parent
                spacing: root.rowPitch - 34 * root.unit

                Repeater {
                    model: root.slots
                    delegate: Rectangle {
                        required property var modelData
                        required property int index
                        readonly property bool isSelected: index === root.selectedIndex
                        width: list.width
                        height: 34 * root.unit
                        radius: root.palette.radius
                        color: isSelected ? "transparent" : root.palette.surface2
                        border.color: root.palette.border
                        border.width: isSelected ? 0 : 1
                        Behavior on color {
                            ColorAnimation { duration: root.reducedMotion ? 0 : 120 }
                        }

                        Text {
                            anchors.verticalCenter: parent.verticalCenter
                            anchors.left: parent.left
                            anchors.leftMargin: 32 * root.unit
                            text: (index + 1) + "  " + modelData.label
                            color: isSelected ? root.palette.lightTextActive : root.palette.textPrimary
                            font.family: root.palette.fontData || root.palette.fontUi
                            font.pixelSize: 13 * root.unit
                            font.bold: isSelected
                            font.letterSpacing: 1.0 * root.unit
                        }
                    }
                }
            }

            Image {
                id: gloveCursor
                property real tapOffset: 0
                x: (4 + tapOffset) * root.unit
                y: slab.y + (slab.height - height) / 2
                width: 24 * root.unit
                height: width * 0.75
                source: root.palette.menuGlove ?? ""
                fillMode: Image.PreserveAspectFit
                mipmap: true
                sourceSize.width: Math.ceil(width * 2)
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 26 * root.unit
            radius: 2
            color: root.palette.surface0
            border.color: root.palette.border
            border.width: 1

            Text {
                id: descText
                anchors.fill: parent
                anchors.leftMargin: 8 * root.unit
                anchors.rightMargin: 8 * root.unit
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                color: root.palette.accentInfo
                font.family: root.palette.fontUi
                font.pixelSize: 11 * root.unit
            }
        }
    }
}
