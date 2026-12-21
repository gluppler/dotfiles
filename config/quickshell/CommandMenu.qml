import QtCore
import QtQuick
import QtQuick.Layouts
import Quickshell

Rectangle {
    id: root
    required property var theme
    required property var adapter
    required property string outputName
    property var soundCue: null
    property bool reducedMotion: false
    property var selectedKey: null
    property string query: ""
    readonly property int selectedIndex: slots.findIndex(row => row.key === selectedKey)
    readonly property int pageSize: 6
    readonly property int visibleRows: Math.min(pageSize, slots.length)
    property real tapOffset: 0
    property int category: -1
    property string errorText: ""
    property bool confirmingUpdate: false
    readonly property bool open: adapter ? adapter.commandMenuOpen : false
    readonly property real unit: width / 352
    readonly property real rowPitch: 42 * unit
    property bool shortcutReady: false
    property bool shortcutHeld: false
    readonly property bool searchReady: open && category < 0 && searchField.activeFocus
    property bool revealed: false
    property real shown: 0
    signal hidden()
    signal pauseRequested()
    signal driveFormRequested()

    readonly property var categories: [
        { label: Lang.t("起動"), error: Lang.t("起動失敗"), desc: Lang.t("起動先を選択"), entries: [
            { label: Lang.t("端末"), desc: Lang.t("Foot を起動"), command: ["foot"] },
            { label: Lang.t("書類"), desc: Lang.t("Yazi を起動"), command: ["foot", "-e", "yazi"] },
            { label: Lang.t("閲覧"), desc: Lang.t("LibreWolf を起動"), command: ["librewolf"] },
            { label: "tmux", desc: Lang.t("作業を再開"), command: ["foot", "-e", "tmux", "new-session", "-A", "-s", "workstation"] }
        ] },
        { label: Lang.t("窓"), error: Lang.t("対象なし"), desc: Lang.t("操作対象を選択"), entries: [
            { label: Lang.t("次の対象"), desc: Lang.t("次の窓へ移動"), run: () => adapter.cycleTarget(1) },
            { label: Lang.t("前の対象"), desc: Lang.t("前の窓へ移動"), run: () => adapter.cycleTarget(-1) },
            { label: Lang.t("対象へ"), desc: Lang.t("選択対象に移動"), run: () => adapter.focusTarget() }
        ] },
        { label: Lang.t("世界"), error: Lang.t("移動先なし"), desc: Lang.t("移動先を選択"), entries: [
            { label: Lang.t("世界地図"), desc: Lang.t("作業環境の一覧"), run: () => adapter.openOverview() },
            { label: Lang.t("次の世界"), desc: Lang.t("下の世界へ移動"), run: () => nextWorld() }
        ] },
        { label: Lang.t("設定"), local: true, error: Lang.t("操作失敗"), desc: Lang.t("操作を選択"), entries: [
            { label: Lang.t("一時停止"), desc: Lang.t("設定を開く"), run: () => pauseRequested() },
            { label: Lang.t("形態切替"), desc: Lang.t("作業環境を変更"), run: () => driveFormRequested() }
        ] },
        { label: Lang.t("Nix 操作"), local: true, error: Lang.t("起動失敗"), desc: Lang.t("Nix の操作を選択"),
          keywords: "packages nix search install add remove uninstall update upgrade restore recover", entries: [
            { label: Lang.t("検索"), desc: Lang.t("Nix で名前を検索"), run: () => launchPackage("search") },
            { label: Lang.t("追加"), desc: Lang.t("Nix に追加"), run: () => launchPackage("install") },
            { label: Lang.t("削除"), desc: Lang.t("Nix から削除"), run: () => launchPackage("remove") },
            { label: Lang.t("入替"), desc: Lang.t("NixOS を入替"), confirm: Lang.t("入替を実行"), run: () => launchPackage("update-widget") },
            { label: Lang.t("復旧"), desc: Lang.t("中断した入替を戻す"), confirm: Lang.t("復旧を実行"), run: () => launchPackage("restore-widget") }
        ] }
    ].map((group, key) => Object.assign(group, {
        key, entries: group.entries.map((row, index) => Object.assign(row, { key: index }))
    }))
    readonly property var applications: applicationRows(DesktopEntries.applications.values)
    readonly property var slots: category < 0 ? matchingRows(query) : categories[category].entries
    readonly property string searchLabel: Lang.t("名前で検索")
    readonly property string description: confirmingUpdate ? Lang.t("旧世代の削除あり · Esc 取消")
        : errorText || (slots.length === 0 ? Lang.t("結果なし")
        : selectedIndex < 0 ? Lang.t("上・下 · 項目選択") : slots[selectedIndex].desc + " · Enter")

    enabled: open
    implicitHeight: Math.round((84 + (category < 0 ? 36 : 0) + 42 * visibleRows) * unit)
    color: theme.surface1
    border.color: theme.accentGold
    border.width: theme.borderWidth
    radius: theme.radius

    opacity: shown
    transform: Translate { x: root.reducedMotion ? 0 : (root.shown - 1) * 28 * root.unit }

    NumberAnimation {
        id: fade
        objectName: "visibilityFade"
        target: root
        property: "shown"
    }

    function setRevealed(show) {
        revealed = show
        fade.stop()
        fade.to = show ? 1 : 0
        if (!show && shown === 0) hidden()
        else if (reducedMotion) shown = fade.to
        else {
            fade.duration = show ? 220 : 140
            fade.easing.type = show ? Easing.OutExpo : Easing.InCubic
            fade.start()
        }
    }

    onReducedMotionChanged: if (reducedMotion && fade.running) fade.complete()
    onSearchReadyChanged: if (searchReady && !revealed) setRevealed(true)
    onShortcutReadyChanged: if (!shortcutReady) shortcutHeld = false
    onShownChanged: if (shown === 0 && !open) hidden()
    onOpenChanged: {
        confirmingUpdate = false
        if (!open) setRevealed(false)
        else if (searchField) select(-1, 0)
    }
    onSelectedKeyChanged: confirmingUpdate = false
    onCategoryChanged: confirmingUpdate = false
    onEnabledChanged: if (enabled && !searchReady && fade.running) {
        fade.stop()
        shown = 0
    }
    onDescriptionChanged: if (open) descSwap.restart()

    Component.onCompleted: {
        descText.text = description
        if (open) select(-1, 0)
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
        NumberAnimation { target: root; property: "tapOffset"; to: 6; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.OutCubic }
        NumberAnimation { target: root; property: "tapOffset"; to: 0; duration: root.reducedMotion ? 0 : 70; easing.type: Easing.InCubic }
    }

    function searchText(text) {
        return text.normalize("NFC").toLowerCase()
    }

    function applicationRows(entries) {
        return Array.from(entries, entry => ({
            key: entry.id,
            appId: entry.id,
            label: entry.name,
            desc: entry.genericName || entry.comment || entry.name,
            search: searchText([entry.name, entry.genericName, ...entry.keywords].join("\n"))
        })).sort((first, second) => first.label.localeCompare(second.label) || first.appId.localeCompare(second.appId))
    }

    function matchingRows(value) {
        const rows = categories.concat(applications)
        const words = searchText(value.trim()).split(/\s+/)
        if (!words[0]) return rows
        return rows.filter(item => {
            const text = item.search ?? searchText([item.label, item.desc, item.keywords].join("\n"))
            return words.every(word => text.includes(word))
        })
    }

    function updateQuery(text) {
        query = text
        choose(0)
    }

    function select(level, index) {
        category = level
        query = ""
        searchField?.clear()
        choose(index)
        if (level < 0) searchField?.forceActiveFocus()
        else root.forceActiveFocus()
    }

    function choose(index) {
        selectedKey = slots?.[index]?.key ?? null
        errorText = ""
    }

    function highlight(index) {
        if (!revealed || !slots[index]) return
        choose(index)
        soundCue?.play("menu-move")
    }

    function move(step) {
        if (!slots.length) return
        const index = selectedIndex < 0 && step < 0 ? 0 : selectedIndex
        highlight((index + step + slots.length) % slots.length)
    }

    function nextWorld() {
        const current = adapter.activeWorkspaceOn(root.outputName)
        return current > 0 && adapter.focusWorkspaceOn(root.outputName, current + 1)
    }

    function back(closeMenu) {
        if (root.confirmingUpdate) root.confirmingUpdate = false
        else if (root.shortcutHeld) shortcutHeld = false
        else if (!closeMenu && category >= 0) select(-1, category)
        else adapter.toggleCommandMenu()
    }

    function available(program) {
        return !!program && StandardPaths.findExecutable(program, []).toString() !== ""
    }

    function launchPackage(action) {
        if (!available("kh-packages")) return false
        if (action === "update-widget" || action === "restore-widget") {
            Quickshell.execDetached(["kh-packages", action])
        } else {
            if (!available("foot")) return false
            Quickshell.execDetached(["foot", "--app-id=kh-packages", "-e", "kh-packages", action])
        }
        return true
    }

    function launchApp(id) {
        const entry = DesktopEntries.byId(id)
        if (!entry || entry.noDisplay || !available(entry.command[0])) return false
        if (entry.runInTerminal) {
            if (!available("foot")) return false
            Quickshell.execDetached({
                command: ["foot", "--", ...entry.command],
                workingDirectory: entry.workingDirectory
            })
        } else {
            entry.execute()
        }
        return true
    }

    function activateSlot(index) {
        if (!revealed || index < 0 || index >= slots.length) return
        if (soundCue) soundCue.play("button-pressed")
        tap.restart()
        const item = slots[index]
        if (item.entries) {
            select(item.key, 0)
            return
        }
        choose(index)
        if (item.confirm && !confirmingUpdate) {
            confirmingUpdate = true
            return
        }
        confirmingUpdate = false
        const group = categories[category]
        if (group && !group.local && !adapter.workspaceSnapshotReady) {
            errorText = Lang.t("接続なし")
            return
        }
        const outcome = item.appId ? launchApp(item.appId)
            : item.run ? item.run() : adapter.spawnCommand(item.command)
        if (outcome === false) {
            errorText = group?.error ?? Lang.t("起動失敗")
        } else if (open) {
            adapter.toggleCommandMenu()
        }
    }

    function handleKey(event) {
        if (!open || (category < 0 && searchField.inputMethodComposing)) return
        const modifiers = event.modifiers & ~Qt.KeypadModifier
        const shortcuts = category >= 0 ? !modifiers : !query && modifiers === Qt.ControlModifier
        let key = event.key
        if (shortcuts) {
            switch (key) {
            case Qt.Key_H: key = Qt.Key_Left; break
            case Qt.Key_J: key = Qt.Key_Down; break
            case Qt.Key_K: key = Qt.Key_Up; break
            case Qt.Key_L: key = Qt.Key_Right; break
            }
        }
        const numbered = shortcuts && key >= Qt.Key_1 && key <= (category >= 0 ? Qt.Key_5 : Qt.Key_4)
        if (modifiers && key === event.key && !numbered) return
        switch (key) {
        case Qt.Key_Tab:
            if (shortcutReady && !event.isAutoRepeat) shortcutHeld = true
            break
        case Qt.Key_Up: move(-1); break
        case Qt.Key_Down: move(1); break
        case Qt.Key_Right:
            if (query) return
        case Qt.Key_Return:
        case Qt.Key_Enter:
            if (!event.isAutoRepeat) activateSlot(selectedIndex)
            break
        case Qt.Key_Left:
            if (query) return
        case Qt.Key_Escape:
            if (!event.isAutoRepeat) back(key === Qt.Key_Escape)
            break
        default:
            if (!numbered) return
            const index = key - Qt.Key_1
            if (!event.isAutoRepeat && (category >= 0 || index < categories.length)) activateSlot(index)
        }
        event.accepted = true
    }

    Keys.onPressed: event => handleKey(event)

    Keys.onReleased: event => {
        if (!shortcutHeld || (event.key !== Qt.Key_Tab && event.key !== Qt.Key_Backtab)) return
        if (!event.isAutoRepeat) shortcutHeld = false
        event.accepted = true
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 14 * root.unit
        spacing: 4 * root.unit

        Text {
            Layout.fillWidth: true
            text: root.category < 0 ? Lang.t("指令") : root.categories[root.category].label
            color: root.theme.accentGold
            font.family: root.theme.fontData || root.theme.fontUi
            font.pixelSize: 15 * root.unit
            font.bold: true
            font.letterSpacing: 2.0 * root.unit

            Text {
                anchors.right: parent.right
                visible: root.slots.length > root.pageSize
                text: (root.selectedIndex + 1) + " / " + root.slots.length
                color: root.theme.textMuted
                font.family: root.theme.fontUi
                font.pixelSize: 13 * root.unit
            }
        }

        ListView {
            id: list
            enabled: root.revealed
            Layout.fillWidth: true
            Layout.preferredHeight: root.visibleRows * root.rowPitch - 4 * root.unit
            visible: root.visibleRows > 0
            clip: true
            model: root.slots.length
            currentIndex: root.selectedIndex
            keyNavigationEnabled: false
            spacing: 4 * root.unit
            boundsBehavior: Flickable.StopAtBounds
            snapMode: ListView.SnapToItem
            highlightMoveDuration: root.reducedMotion ? 0 : 160
            highlightMoveVelocity: -1

            highlight: Rectangle {
                radius: root.theme.radius
                border.color: root.theme.lightCanvas
                border.width: 2
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: root.theme.gaugeMpCobalt }
                    GradientStop { position: 0.55; color: root.theme.lightSelectBarStart }
                    GradientStop { position: 1.0; color: root.theme.gaugeMpCobalt }
                }
                Image {
                    id: gloveCursor
                    x: (4 + root.tapOffset) * root.unit
                    anchors.verticalCenter: parent.verticalCenter
                    width: 24 * root.unit
                    height: width * 0.75
                    source: root.theme.menuGlove ?? ""
                    fillMode: Image.PreserveAspectFit
                    mipmap: true
                    sourceSize.width: Math.ceil(width * 2)
                }
                Text {
                    visible: gloveCursor.status !== Image.Ready
                    anchors.centerIn: gloveCursor
                    text: ">"
                    color: root.theme.lightTextActive
                    font.family: root.theme.fontData || root.theme.fontUi
                    font.pixelSize: 18 * root.unit
                }
            }

            delegate: Rectangle {
                id: option
                required property int index
                readonly property var row: root.slots[index]
                readonly property bool isSelected: index === root.selectedIndex
                width: list.width
                height: 38 * root.unit
                radius: root.theme.radius
                color: isSelected ? "transparent" : root.theme.surface2
                border.color: root.theme.border
                border.width: isSelected ? 0 : 1
                Behavior on color {
                    ColorAnimation { duration: root.reducedMotion ? 0 : 120 }
                }
                HoverHandler { onHoveredChanged: if (hovered && !list.moving) root.highlight(option.index) }
                TapHandler {
                    property var pressedRow: null
                    onPressedChanged: if (pressed) pressedRow = option.row
                    onTapped: if (pressedRow === root.slots[option.index]) root.activateSlot(option.index)
                }

                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    width: parent.width
                    leftPadding: 32 * root.unit
                    rightPadding: 8 * root.unit
                    elide: Text.ElideRight
                    textFormat: Text.PlainText
                    text: (root.category >= 0 ? (option.index + 1) + "  " : "")
                        + (option.isSelected && root.confirmingUpdate ? option.row.confirm : (option.row?.label ?? ""))
                    Accessible.role: Accessible.MenuItem
                    Accessible.name: text
                    Accessible.selectable: true
                    Accessible.selected: option.isSelected
                    Accessible.onPressAction: root.activateSlot(option.index)
                    color: option.isSelected ? root.theme.lightTextActive : root.theme.textPrimary
                    font.family: root.theme.fontData || root.theme.fontUi
                    font.pixelSize: 17 * root.unit
                    font.bold: option.isSelected
                    font.letterSpacing: 1.0 * root.unit
                }
            }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.preferredHeight: 32 * root.unit
            visible: root.category < 0
            radius: 2
            color: root.theme.surface0
            border.color: searchField.activeFocus ? root.theme.accentInfo : root.theme.border
            border.width: 1

            Text {
                anchors.fill: searchField
                visible: !searchField.displayText
                verticalAlignment: Text.AlignVCenter
                text: root.searchLabel
                color: root.theme.textMuted
                font: searchField.font
            }

            TextInput {
                id: searchField
                anchors.fill: parent
                anchors.leftMargin: 8 * root.unit
                anchors.rightMargin: 8 * root.unit
                verticalAlignment: TextInput.AlignVCenter
                clip: true
                color: root.theme.textPrimary
                selectionColor: root.theme.gaugeMpCobalt
                selectedTextColor: root.theme.textPrimary
                font.family: root.theme.fontUi
                font.pixelSize: 16 * root.unit
                Accessible.name: root.searchLabel
                onTextEdited: root.updateQuery(text)
                Keys.onPressed: event => root.handleKey(event)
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
                textFormat: Text.PlainText
                color: root.theme.accentInfo
                font.family: root.theme.fontUi
                font.pixelSize: 14 * root.unit
            }
        }
    }
}
