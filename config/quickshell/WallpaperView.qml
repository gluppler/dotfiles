import QtQuick
import "." as UI

Rectangle {
    id: root
    required property UI.WallpaperState gallery
    required property var theme
    required property real pixelRatio
    required property string selection
    property bool reducedMotion: false
    property bool preview: false
    property bool tint: true
    readonly property url requested: gallery.image(selection, preview)
    property url failed
    onSelectionChanged: failed = ""
    readonly property bool unavailable: requested.toString() !== "" && requested === failed
    readonly property bool ready: wallpaper.status === Image.Ready && !unavailable
    gradient: Gradient {
        GradientStop { position: 0; color: root.theme.surface1 ?? "black" }
        GradientStop { position: 1; color: root.theme.surface0 ?? "black" }
    }

    Image {
        id: wallpaper
        anchors.fill: parent
        readonly property bool packaged: root.selection !== "personal" || root.unavailable
        source: root.unavailable ? (root.preview ? "" : root.gallery.title) : root.requested
        onStatusChanged: if (status === Image.Error && !root.unavailable) root.failed = source
        fillMode: Image.PreserveAspectCrop
        sourceSize.height: packaged ? 0 : Math.ceil(height * (root.pixelRatio || 1))
        sourceSize.width: Math.ceil((packaged ? Math.max(width, height * 5 / 3) : width) * (root.pixelRatio || 1))
        asynchronous: true
        cache: packaged && (!root.preview || root.selection === root.gallery.selected)
        retainWhileLoading: true
        opacity: status === Image.Ready ? 1 : 0
        Behavior on opacity {
            NumberAnimation { duration: root.reducedMotion ? 0 : root.preview ? 110 : 420; easing.type: Easing.OutCubic }
        }
    }

    Rectangle {
        anchors.fill: parent
        visible: root.tint
        opacity: wallpaper.opacity
        gradient: Gradient {
            GradientStop { position: 0; color: root.theme.wallpaperTintTop ?? "transparent" }
            GradientStop { position: 0.5; color: root.theme.wallpaperTintMiddle ?? "transparent" }
            GradientStop { position: 1; color: root.theme.wallpaperTintBottom ?? "transparent" }
        }
    }
}
