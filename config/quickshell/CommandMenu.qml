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
        { label: "起動", desc: "起動先を選択", entries: [
            { label: "端末", desc: "Foot を起動", command: ["foot"] },
            { label: "書類", desc: "Yazi を起動", command: ["foot", "-e", "yazi"] },
            { label: "閲覧", desc: "LibreWolf を起動", command: ["librewolf"] },
            { label: "tmux", desc: "作業を再開", command: ["foot", "-e", "tmux", "new-session", "-A", "-s", "workstation"] }
        ] },
        { label: "窓", desc: "操作対象を選択", entries: [
            { label: "次の対象", desc: "次の窓へ移動", run: () => adapter.cycleTarget(1) },
            { label: "前の対象", desc: "前の窓へ移動", run: () => adapter.cycleTarget(-1) },
            { label: "対象へ", desc: "選択対象に移動", run: () => adapter.focusTarget() }
        ] },
        { label: "世界", desc: "移動先を選択", entries: [
            { label: "世界地図", desc: "作業環境の一覧", run: () => adapter.openOverview() },
            { label: "次の世界", desc: "下の世界へ移動", run: () => adapter.focusWorkspaceOn(adapter.focusedOutput, adapter.activeWorkspace + 1) }
        ] },
        { label: "設定", desc: "操作を選択", entries: [
            { label: "一時停止", desc: "設定を開く", run: () => pauseRequested() },
            { label: "形態切替", desc: "作業環境を変更", run: () => driveFormRequested() }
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
            errorText = "接続なし"
            return
        }
        const outcome = item.run ? item.run() : adapter.spawnCommand(item.command)
        if (outcome === false) {
            errorText = ["起動失敗", "対象なし", "移動先なし", "操作失敗"][category]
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
