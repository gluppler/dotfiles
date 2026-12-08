import QtQuick

QtObject {
    property var windows: []
    property string lockOnTargetId: ""
    readonly property var window: windows.find(window => window.id === lockOnTargetId)
}
