import QtQuick
import QtQuick.Layouts

Rectangle {
    id: root
    required property var targets
    required property var driveForms
    required property var theme
    required property real unit
    required property bool reducedMotion
    property string cursorId: ""
    readonly property var rows: targets.ready ? targets.windows : []
    readonly property int cursor: rows.findIndex(window => window.id === cursorId)
    onRowsChanged: if (!rows.some(window => window.id === cursorId)) cursorId = rows[0]?.id ?? ""
    onCursorChanged: if (cursor >= 0) list.positionViewAtIndex(cursor, ListView.Contain)
    readonly property bool choosing: targets.ready && targets.phase === "selecting"
    readonly property real rowHeight: Math.round(42 * unit)
    readonly property var messages: ({
        minimum: Lang.t("対象を2つ以上選択"),
        present: Lang.t("全対象が移動先にあります"),
        changed: Lang.t("対象変更。選択を確認"),
        lost: Lang.t("対象が閉じました。選択を確認"),
        workspace: Lang.t("移動先変更。再確認"),
        unavailable: Lang.t("接続なし。再接続後に選択"),
        failed: Lang.t("移動中断。対象の位置を確認")
    })
    readonly property string summary: {
        if (!targets.ready) return messages.unavailable
        if (targets.feedback) {
            const note = messages[targets.feedback]
            const counts = targets.outcome
            if (!counts) return note
            return note + "\n" + Lang.t("移動済 %1  ·  元から %2  ·  未移動 %3  ·  終了 %4")
                .arg(counts.moved).arg(counts.present).arg(counts.remaining).arg(counts.closed)
        }
        if (targets.phase === "executing") return Lang.t("移動中")
        const place = targets.destination
        const selected = targets.selectedIds.length + Lang.t(" 選択")
        if (place) return Lang.t("移動先 ") + root.workspaceLabel(place) + "  ·  " + place.output + "  ·  " + selected
        return rows.length ? selected : Lang.t("対象なし")
    }

    implicitHeight: body.implicitHeight + 24 * unit
    color: theme.surface1
    radius: theme.radius * unit
    border.color: theme.accentGold
    border.width: theme.borderWidth * unit
    focus: true
    Component.onCompleted: forceActiveFocus()

    NumberAnimation on opacity {
        from: root.reducedMotion ? 1 : 0.65
        to: 1
        duration: root.reducedMotion ? 0 : 150
    }

    function step(delta) {
        const windows = targets.windows
        if (!choosing || windows.length === 0) return
        const start = cursor < 0 ? (delta > 0 ? -1 : 0) : cursor
        cursorId = windows[(start + delta + windows.length) % windows.length].id
    }

    function workspaceLabel(workspace) {
        const form = driveForms.find(profile => profile.name.toLowerCase() === workspace.name)
        return form?.title ?? (workspace.name || Lang.t("世界 ") + workspace.idx)
    }

    Keys.onPressed: event => {
        if (event.modifiers & ~Qt.KeypadModifier) return
        switch (event.key) {
        case Qt.Key_Up: case Qt.Key_K: step(-1); break
        case Qt.Key_Down: case Qt.Key_J: step(1); break
        case Qt.Key_Space: if (!event.isAutoRepeat) targets.mark(cursorId); break
        case Qt.Key_Return: case Qt.Key_Enter: if (!event.isAutoRepeat) targets.advance(); break
        case Qt.Key_Escape: targets.dismiss(); break
        default: return
        }
        event.accepted = true
    }

    component Label: Text {
        color: root.theme.textPrimary
        font.family: root.theme.fontData
        font.pixelSize: Math.max(12, 16 * root.unit)
        textFormat: Text.PlainText
    }

    ColumnLayout {
        id: body
        anchors.fill: parent
        anchors.margins: 12 * root.unit
        spacing: 7 * root.unit

        Label {
            text: Lang.t("対象選択")
            color: root.theme.accentGold
            font.pixelSize: Math.max(15, 20 * root.unit)
        }

        ListView {
            id: list
            Layout.fillWidth: true
            Layout.preferredHeight: Math.min(count, 6) * root.rowHeight
            visible: count > 0
            model: root.rows
            currentIndex: root.cursor
            keyNavigationEnabled: false
            clip: true
            delegate: Rectangle {
                id: row
                required property var modelData
                required property int index
                readonly property int mark: root.targets.selectedIds.indexOf(modelData.id)
                readonly property string title: modelData.title || modelData.app_id || Lang.t("無題")
                width: list.width
                height: root.rowHeight
                color: index === root.cursor ? root.theme.surface3 : root.theme.surface1
                border.color: index === root.cursor ? root.theme.accentInfo : "transparent"
                Accessible.role: Accessible.CheckBox
                Accessible.name: title
                Accessible.checkable: true
                Accessible.checked: mark >= 0
                Accessible.focused: root.activeFocus && index === root.cursor
                Accessible.onPressAction: root.targets.mark(modelData.id)
                Accessible.onToggleAction: root.targets.mark(modelData.id)

                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 6 * root.unit
                    Image {
                        Layout.preferredWidth: 23 * root.unit
                        Layout.preferredHeight: 18 * root.unit
                        source: root.theme.menuGlove
                        opacity: row.index === root.cursor ? 1 : 0
                        fillMode: Image.PreserveAspectFit
                    }
                    Label {
                        text: row.mark < 0 ? "[ ]" : "[" + (row.mark + 1) + "]"
                        color: row.mark < 0 ? root.theme.textMuted : root.theme.accentGold
                        Accessible.ignored: true
                    }
                    Label {
                        Layout.fillWidth: true
                        text: row.title
                        elide: Text.ElideRight
                        Accessible.ignored: true
                    }
                    Label {
                        text: {
                            const place = root.targets.workspaces.find(workspace => workspace.id === row.modelData.workspace_id)
                            return place ? root.workspaceLabel(place) : ""
                        }
                        Layout.maximumWidth: row.width * 0.4
                        color: root.theme.textMuted
                        elide: Text.ElideRight
                    }
                }
            }
        }

        Label {
            Layout.fillWidth: true
            wrapMode: Text.Wrap
            text: root.summary
        }

        Label {
            Layout.fillWidth: true
            wrapMode: Text.Wrap
            color: root.theme.textMuted
            text: root.targets.phase === "executing" ? Lang.t("Esc 残りの移動を停止")
                : root.choosing ? Lang.t("上・下 移動   Space 選択\nEnter 確認   Esc 取消")
                : root.targets.phase === "confirming" ? Lang.t("Enter 決定   Esc 取消") : Lang.t("Esc 取消")
        }
    }
}
