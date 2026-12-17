import QtQuick

Rectangle {
    id: root
    required property var controlHost
    required property string name
    property var identity: null
    readonly property bool hovered: enabled && (hover.hovered || activeFocus)
    signal invoked()

    anchors.fill: parent
    color: "transparent"
    radius: height / 2
    border.width: Math.max(1, height * 0.035)
    border.color: activeFocus ? controlHost.theme.accentGold : "transparent"
    Behavior on border.color { ColorAnimation { duration: root.controlHost.reducedMotion ? 0 : 90 } }
    activeFocusOnTab: true
    onActiveFocusChanged: if (activeFocus) controlHost.soundCue.play("menu-move", true)
    Accessible.role: Accessible.Button
    Accessible.name: name
    Accessible.onPressAction: activate()

    function activate() {
        if (!enabled) return
        controlHost.soundCue.play("button-pressed", true)
        controlHost.finishNavigation?.()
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
        onHoveredChanged: if (hovered && root.enabled) root.controlHost.soundCue.hover(hover)
    }
    TapHandler {
        longPressThreshold: 0
        property var pressedTarget
        onPressedChanged: if (pressed) pressedTarget = root.identity
        onTapped: if (pressedTarget === root.identity) root.activate()
    }
}
