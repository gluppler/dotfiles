import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var theme
    required property var adapter
    required property string outputName
    property var soundCue: null
    property bool reducedMotion: false
    property int selectedIndex: 0
    property int category: -1
    property string errorText: ""
    readonly property bool open: adapter ? adapter.commandMenuOpen : false
    readonly property real unit: width / 268
    readonly property real rowPitch: 38 * unit
    property bool shortcutReady: false
    property bool shortcutHeld: false
    property real shown: 0
    signal hidden()
    signal pauseRequested()
    signal driveFormRequested()

    readonly property var categories: [
        { label: Lang.t("起動"), desc: Lang.t("起動先を選択"), entries: [
            { label: Lang.t("端末"), desc: Lang.t("Foot を起動"), command: ["foot"] },
            { label: Lang.t("書類"), desc: Lang.t("Yazi を起動"), command: ["foot", "-e", "yazi"] },
            { label: Lang.t("閲覧"), desc: Lang.t("LibreWolf を起動"), command: ["librewolf"] },
            { label: "tmux", desc: Lang.t("作業を再開"), command: ["foot", "-e", "tmux", "new-session", "-A", "-s", "workstation"] }
        ] },
        { label: Lang.t("窓"), desc: Lang.t("操作対象を選択"), entries: [
            { label: Lang.t("次の対象"), desc: Lang.t("次の窓へ移動"), run: () => adapter.cycleTarget(1) },
            { label: Lang.t("前の対象"), desc: Lang.t("前の窓へ移動"), run: () => adapter.cycleTarget(-1) },
            { label: Lang.t("対象へ"), desc: Lang.t("選択対象に移動"), run: () => adapter.focusTarget() }
        ] },
        { label: Lang.t("世界"), desc: Lang.t("移動先を選択"), entries: [
            { label: Lang.t("世界地図"), desc: Lang.t("作業環境の一覧"), run: () => adapter.openOverview() },
            { label: Lang.t("次の世界"), desc: Lang.t("下の世界へ移動"), run: () => nextWorld() }
        ] },
        { label: Lang.t("設定"), desc: Lang.t("操作を選択"), entries: [
            { label: Lang.t("一時停止"), desc: Lang.t("設定を開く"), run: () => pauseRequested() },
            { label: Lang.t("形態切替"), desc: Lang.t("作業環境を変更"), run: () => driveFormRequested() }
        ] }
    ]
    readonly property var slots: category < 0 ? categories : categories[category].entries
    readonly property string description: errorText || ((slots[selectedIndex]?.desc ?? "") + " · Enter")

    enabled: open
    implicitHeight: Math.round((74 + 38 * slots.length) * unit)
    color: theme.surface1
    border.color: theme.accentGold
    border.width: theme.borderWidth
    radius: theme.radius

    opacity: shown
    transform: Translate { x: root.reducedMotion ? 0 : (root.shown - 1) * 28 * root.unit }

    Behavior on shown {
        NumberAnimation {
            duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
            easing.type: root.open ? Easing.OutExpo : Easing.InCubic
        }
    }

    onShortcutReadyChanged: if (!shortcutReady) shortcutHeld = false
    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: {
        if (open) select(-1, 0)
        else if (shown === 0) hidden()
    }
    onDescriptionChanged: if (open) descSwap.restart()

    Component.onCompleted: {
        descText.text = description
        shown = Qt.binding(function() { return root.open ? 1 : 0 })
        if (!open) hidden()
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
        if (soundCue) soundCue.play("menu-move")
        errorText = ""
    }

    function nextWorld() {
        const current = adapter.activeWorkspaceOn(root.outputName)
        return current > 0 && adapter.focusWorkspaceOn(root.outputName, current + 1)
    }

    function back() {
        if (root.shortcutHeld) shortcutHeld = false
        else if (category >= 0) select(-1, category)
        else adapter.toggleCommandMenu()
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
            errorText = Lang.t("接続なし")
            return
        }
        const outcome = item.run ? item.run() : adapter.spawnCommand(item.command)
        if (outcome === false) {
            errorText = [Lang.t("起動失敗"), Lang.t("対象なし"), Lang.t("移動先なし"), Lang.t("操作失敗")][category]
        } else if (open) {
            adapter.toggleCommandMenu()
        }
    }

    Keys.onPressed: function(event) {
        if (!open || (event.modifiers & ~Qt.KeypadModifier)) return
        switch (event.key) {
        case Qt.Key_Tab:
            if (shortcutReady && !event.isAutoRepeat) shortcutHeld = true
            break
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

    Keys.onReleased: event => {
        if (!shortcutHeld || (event.key !== Qt.Key_Tab && event.key !== Qt.Key_Backtab)) return
        if (!event.isAutoRepeat) shortcutHeld = false
        event.accepted = true
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10 * root.unit
        spacing: 4 * root.unit

        Text {
            Layout.fillWidth: true
            text: root.category < 0 ? Lang.t("指令") : root.categories[root.category].label
            color: root.theme.accentGold
            font.family: root.theme.fontData || root.theme.fontUi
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
                radius: root.theme.radius
                border.color: root.theme.lightCanvas
                border.width: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: root.theme.gaugeMpCobalt }
                    GradientStop { position: 0.55; color: root.theme.lightSelectBarStart }
                    GradientStop { position: 1.0; color: root.theme.gaugeMpCobalt }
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
                        radius: root.theme.radius
                        color: isSelected ? "transparent" : root.theme.surface2
                        border.color: root.theme.border
                        border.width: isSelected ? 0 : 1
                        Behavior on color {
                            ColorAnimation { duration: root.reducedMotion ? 0 : 120 }
                        }

                        Text {
                            anchors.verticalCenter: parent.verticalCenter
                            leftPadding: 32 * root.unit
                            text: (index + 1) + "  " + modelData.label
                            focus: root.open && isSelected
                            onFocusChanged: if (focus) root.selectedIndex = index
                            Accessible.role: Accessible.MenuItem
                            Accessible.name: text
                            Accessible.selectable: true
                            Accessible.selected: isSelected
                            Accessible.onPressAction: root.activateSlot(index)
                            color: isSelected ? root.theme.lightTextActive : root.theme.textPrimary
                            font.family: root.theme.fontData || root.theme.fontUi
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
                source: root.theme.menuGlove ?? ""
                fillMode: Image.PreserveAspectFit
                mipmap: true
                sourceSize.width: Math.ceil(width * 2)
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 26 * root.unit
            radius: 2
            color: root.theme.surface0
            border.color: root.theme.border
            border.width: 1

            Text {
                id: descText
                anchors.fill: parent
                anchors.leftMargin: 8 * root.unit
                anchors.rightMargin: 8 * root.unit
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                color: root.theme.accentInfo
                font.family: root.theme.fontUi
                font.pixelSize: 11 * root.unit
            }
        }
    }
}
