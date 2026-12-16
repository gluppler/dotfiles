import QtQuick

Rectangle {
    id: root
    required property var soundCue
    required property bool reducedMotion
    required property color focusColor
    required property string name
    property var identity: null
    readonly property bool hovered: enabled && (hover.hovered || activeFocus)
    signal invoked()

    anchors.fill: parent
    color: "transparent"
    radius: height / 2
    border.width: Math.max(1, height * 0.035)
    border.color: activeFocus ? focusColor : "transparent"
    Behavior on border.color { ColorAnimation { duration: root.reducedMotion ? 0 : 90 } }
    activeFocusOnTab: true
    onActiveFocusChanged: if (activeFocus) soundCue.play("menu-move", true)
    Accessible.role: Accessible.Button
    Accessible.name: name
    Accessible.onPressAction: activate()

    function activate() {
        if (!enabled) return
        soundCue.play("button-pressed", true)
        invoked()
    }

    Keys.onPressed: event => {
        if ([Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space].includes(event.key)) {
            event.accepted = true
            if (!event.isAutoRepeat) activate()
        } else if (event.key === Qt.Key_Left || event.key === Qt.Key_Right) {
            event.accepted = true
            nextItemInFocusChain(event.key === Qt.Key_Right).forceActiveFocus(Qt.TabFocusReason)
        }
    }

    HoverHandler {
        id: hover
        onHoveredChanged: if (hovered && root.enabled) root.soundCue.hover(hover)
    }
    TapHandler {
        property var pressedTarget
        onPressedChanged: if (pressed) pressedTarget = root.identity
        onTapped: if (pressedTarget === root.identity) root.activate()
    }
}
