import QtQuick
import "." as UI

FocusScope {
    id: root
    required property UI.WallpaperState gallery
    required property var theme
    required property var soundCue
    required property bool reducedMotion
    required property real pixelRatio
    readonly property real unit: Math.min(width / 48, height / 15)
    readonly property int count: gallery.keys.length
    property int index: Math.max(0, gallery.keys.indexOf(gallery.selected))
    readonly property string key: gallery.keys[index]
    readonly property bool canApply: view.ready
    readonly property string caption: {
        if (key === "personal") return Lang.t("設定画像")
        if (key === "title") return "KH2FM · " + Lang.t("表題画")
        if (key === "boxart") return "KH2FM · " + Lang.t("表紙画")
        return gallery.labels[key] + " · " + (key.endsWith("-rando") ? Lang.t("別配置") : Lang.t("標準"))
    }
    property int control: 2
    property bool saveFailed: false
    onKeyChanged: saveFailed = false
    signal finished(bool applied)
    focus: true
    Accessible.role: Accessible.Dialog
    Accessible.name: Lang.t("壁紙")

    function select(next, repeat) {
        control = 2
        next = (next % count + count) % count
        if (next === index) return
        index = next
        soundCue.play("menu-move", !repeat)
    }

    function activate(part) {
        if (part === 2 && !canApply) return
        soundCue.play("button-pressed", true)
        if (part < 2) {
            index = (index + count + (part ? 1 : -1)) % count
        } else if (part === 3) finished(false)
        else if (gallery.apply(key)) finished(true)
        else saveFailed = true
    }

    Keys.onPressed: event => {
        const back = event.key === Qt.Key_Backtab || (event.modifiers & Qt.ShiftModifier)
        event.accepted = true
        switch (event.key) {
        case Qt.Key_Left:
        case Qt.Key_Up:
        case Qt.Key_H:
        case Qt.Key_K: select(index - 1, event.isAutoRepeat); break
        case Qt.Key_Right:
        case Qt.Key_Down:
        case Qt.Key_L:
        case Qt.Key_J: select(index + 1, event.isAutoRepeat); break
        case Qt.Key_Home: select(0, event.isAutoRepeat); break
        case Qt.Key_End: select(count - 1, event.isAutoRepeat); break
        case Qt.Key_Tab:
        case Qt.Key_Backtab:
            control = (control + (back ? 3 : 1)) % 4
            soundCue.play("menu-move", !event.isAutoRepeat)
            break
        case Qt.Key_Escape: if (!event.isAutoRepeat) activate(3); break
        case Qt.Key_Space:
        case Qt.Key_Return:
        case Qt.Key_Enter: if (!event.isAutoRepeat) activate(control); break
        }
    }

    WheelHandler {
        objectName: "wallpaperWheel"
        acceptedDevices: PointerDevice.Mouse | PointerDevice.TouchPad
        property real remainder: 0
        onActiveChanged: if (!active) remainder = 0
        onWheel: event => scroll(event.angleDelta.y, event.pixelDelta.y)

        function scroll(angle, pixels) {
            const detents = angle && angle % 120 === 0
            remainder += detents || !pixels ? angle / 120 : pixels / root.unit
            const steps = Math.trunc(remainder)
            if (!steps) return
            root.select(root.index - steps, true)
            remainder -= steps
        }
    }

    UI.WallpaperView {
        id: view
        anchors.fill: parent
        gallery: root.gallery
        selection: root.key
        theme: root.theme
        reducedMotion: root.reducedMotion
        pixelRatio: root.pixelRatio
        preview: true
    }

    component Label: Text {
        font.family: root.theme.fontData
        font.pixelSize: Math.round(root.unit * 0.58)
        textFormat: Text.PlainText
        color: root.theme.textPrimary
        verticalAlignment: Text.AlignVCenter
    }

    Rectangle {
        anchors.bottom: parent.bottom
        width: parent.width
        height: root.unit * 4.8
        gradient: Gradient {
            GradientStop { position: 0; color: "transparent" }
            GradientStop { position: 0.62; color: Qt.alpha(root.theme.surface0, 0.85) }
            GradientStop { position: 1; color: root.theme.surface0 }
        }

        Rectangle {
            id: rule
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height * 0.69
            width: parent.width - 3 * root.unit
            height: Math.max(1, root.unit * 0.032)
            color: root.theme.accentMutedGold
        }

        Row {
            anchors.left: rule.left
            anchors.bottom: rule.top
            anchors.bottomMargin: root.unit * 0.22
            spacing: root.unit * 0.28
            Image {
                width: root.unit * 1.12
                height: width
                source: root.theme.workspaceEmblem
                sourceSize.width: Math.ceil(width * root.pixelRatio)
                fillMode: Image.PreserveAspectFit
            }
            Label {
                height: root.unit * 1.12
                color: root.theme.accentGold
                text: Lang.t("壁紙") + "   " + String(root.index + 1).padStart(2, "0") + " / " + root.count
            }
            Label {
                height: root.unit * 1.12
                leftPadding: root.unit * 0.48
                font.pixelSize: Math.round(root.unit * 0.73)
                text: root.caption
                Accessible.name: text
            }
        }

        Label {
            anchors.left: rule.left
            anchors.top: rule.bottom
            height: root.unit * 1.18
            font.pixelSize: Math.round(root.unit * 0.49)
            text: root.saveFailed ? Lang.t("保存失敗") : view.unavailable ? Lang.t("読込失敗") : !view.ready ? Lang.t("読込中")
                : root.key === root.gallery.selected ? Lang.t("使用中") : Lang.t("壁紙を選択")
            color: view.ready ? root.theme.accentGold : root.theme.textPrimary
        }

        Row {
            id: actions
            anchors.right: rule.right
            anchors.bottom: rule.top
            anchors.bottomMargin: root.unit * 0.2
            spacing: root.unit * 0.3
            Repeater {
                model: [Lang.t("前へ"), Lang.t("次へ"), Lang.t("決定"), Lang.t("戻る")]
                delegate: Rectangle {
                    id: button
                    required property int index
                    required property string modelData
                    readonly property bool selected: root.control === index
                    enabled: index !== 2 || root.canApply
                    opacity: enabled ? 1 : 0.45
                    width: root.unit * 4.7
                    height: root.unit * 1.22
                    radius: height / 2
                    color: tap.pressed ? root.theme.gaugeMpCobalt : hover.hovered || selected
                        ? Qt.darker(root.theme.gaugeMpCobalt, 1.35) : root.theme.surface0
                    Behavior on color { ColorAnimation { duration: root.reducedMotion ? 0 : 90 } }
                    border.width: Math.max(1, root.unit * 0.05)
                    border.color: selected ? root.theme.accentGold : hover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassBorder
                    Accessible.role: Accessible.Button
                    Accessible.name: modelData
                    Accessible.focused: selected
                    Accessible.onPressAction: root.activate(index)
                    HoverHandler {
                        id: hover
                        onHoveredChanged: if (hovered) root.soundCue.hover(hover)
                    }
                    TapHandler {
                        id: tap
                        onTapped: root.activate(button.index)
                    }
                    Image {
                        anchors.left: parent.left
                        anchors.leftMargin: root.unit * 0.14
                        anchors.verticalCenter: parent.verticalCenter
                        width: root.unit * 0.82
                        height: width * 0.75
                        source: root.theme.menuGlove
                        sourceSize.width: Math.ceil(width * root.pixelRatio)
                        fillMode: Image.PreserveAspectFit
                        visible: button.selected
                    }
                    Label {
                        anchors.centerIn: parent
                        text: button.modelData
                        leftPadding: button.selected ? root.unit * 0.54 : 0
                    }
                }
            }
        }

        Label {
            anchors.top: rule.bottom
            anchors.right: rule.right
            height: root.unit * 1.18
            font.pixelSize: Math.round(root.unit * 0.49)
            text: "H / L  " + Lang.t("選択") + "     Enter  " + Lang.t("決定") + "     Esc  " + Lang.t("戻る")
        }
    }
}
