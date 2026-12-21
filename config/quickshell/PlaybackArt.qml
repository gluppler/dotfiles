import QtQuick

Item {
    id: root
    required property real unit
    required property var theme
    required property var player
    required property var spectrum
    required property bool reducedMotion
    Rectangle {
        id: frame
        width: parent.height
        height: width
        radius: 4 * root.unit
        color: "transparent"
        border.color: root.theme.workspaceGlassBorder

        Image {
            id: cover
            anchors.fill: parent
            anchors.margins: 2 * root.unit
            source: {
                const url = root.player?.trackArtUrl ?? ""
                if (/^file:\/\/\/[^/]/i.test(url)) return url
                if (url.length > 2 * 1024 * 1024) return ""
                return url.startsWith("data:image/png;base64,iVBORw0KGgo")
                    || url.startsWith("data:image/jpeg;base64,/9j/") ? url : ""
            }
            asynchronous: true
            cache: false
            readonly property int artworkPixels: Math.ceil(width * Screen.devicePixelRatio)
            sourceSize: Qt.size(artworkPixels, artworkPixels)
            fillMode: Image.PreserveAspectCrop
            clip: true
            opacity: status === Image.Ready ? 1 : 0
            Behavior on opacity {
                enabled: !root.reducedMotion && cover.status === Image.Ready
                NumberAnimation { duration: 120 }
            }
        }
        Image {
            anchors.centerIn: parent
            width: parent.width * 0.6
            height: width
            source: cover.status === Image.Ready ? "" : root.theme.workspaceIcons?.note ?? ""
            fillMode: Image.PreserveAspectFit
        }
    }

    Item {
        anchors.left: frame.right
        anchors.leftMargin: 8 * root.unit
        anchors.right: parent.right
        height: 76 * root.unit

        component Metadata: Text {
            width: parent.width
            maximumLineCount: 1
            font.family: root.theme.fontData
            verticalAlignment: Text.AlignVCenter
            textFormat: Text.PlainText
            elide: Text.ElideRight
        }
        Metadata {
            id: title
            height: Math.max(implicitHeight, 25 * root.unit)
            font.pixelSize: Math.round(18 * root.unit)
            color: root.theme.textPrimary
            text: root.player?.trackTitle || root.player?.identity || Lang.t("音源なし")
        }
        Metadata {
            anchors.top: title.bottom
            height: Math.max(implicitHeight, 21 * root.unit)
            font.pixelSize: Math.round(16 * root.unit)
            color: root.theme.textMuted
            text: root.player?.trackArtist || ""
        }
        Item {
            anchors.bottom: parent.bottom
            width: parent.width
            height: 20 * root.unit

            Repeater {
                model: !root.reducedMotion && root.spectrum.length === 16 ? 16 : 0
                Rectangle {
                    required property int index
                    readonly property real pitch: parent.width / 16
                    x: pitch * index
                    anchors.bottom: parent.bottom
                    width: pitch - 3 * root.unit
                    height: parent.height * (root.spectrum[index] ?? 0) / 100
                    radius: Math.min(width, height) / 4
                    color: root.theme.accentInfo
                }
            }
        }
    }
}
