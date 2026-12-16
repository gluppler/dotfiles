import QtQuick
import QtQuick.Layouts
import Quickshell
import Quickshell.Io
import Quickshell.Wayland

Scope {
  id: root
  required property var theme
  required property var adapter
  required property var screen
  property real unit: 1
  property bool ready: false
  property bool menuOpen: false
  property bool reducedMotion: false
  property var soundCue: null
  property bool open: false
  property string popupOutput: ""
  readonly property bool switching: open || popupShown > 0
  readonly property string outputName: switching ? popupOutput : (bannerActive || bannerShown > 0) ? bannerWorld?.output ?? "" : ""
  onScreenChanged: if (!screen) { open = false; bannerActive = false }
  property int selectedIndex: 0
  property string activeWorldId: adapter?.focusedWorkspace?.id ?? ""
  property string lastWorldId: ""
  property bool initialized: false
  property bool bannerActive: false
  property real bannerShown: bannerActive && !open ? 1 : 0
  property real popupShown: open ? 1 : 0
  property var bannerWorld: null
  signal overviewRequested()

  readonly property int topMargin: Math.round((screen?.width ?? 2560) * 0.035)
  readonly property int leftEdge: Math.round((screen?.width ?? 2560) * 0.009)
  readonly property int usableWidth: Math.round((screen?.width ?? 2560) * (1 - 0.009 - 0.1925))

  function px(v) { return Math.round(v * root.unit) }

  component GlassPlate: Rectangle {
    border.width: Math.max(1, root.px(root.theme.borderWidth))
    border.color: root.theme.accentMutedGold
    gradient: Gradient {
      GradientStop { position: 0; color: root.theme.workspaceGlassTop }
      GradientStop { position: 0.52; color: root.theme.workspaceGlassMiddle }
      GradientStop { position: 1; color: root.theme.workspaceGlassBottom }
    }
    Image {
      anchors.fill: parent; anchors.margins: root.px(8)
      source: root.theme.workspaceGrain; fillMode: Image.Tile; opacity: 0.05
    }
  }

  component CobaltGrad: Gradient {
    GradientStop { position: 0; color: root.theme.accentInfo }
    GradientStop { position: 0.57; color: Qt.darker(root.theme.gaugeMpCobalt, 1.18) }
    GradientStop { position: 1; color: Qt.darker(root.theme.gaugeMpCobalt, 1.5) }
  }

  component Label: Text {
    color: root.theme.textPrimary
    font.family: root.theme.fontData
    textFormat: Text.PlainText
    elide: Text.ElideRight
  }

  Behavior on bannerShown {
    enabled: !root.menuOpen
    NumberAnimation {
      duration: root.bannerActive ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
      easing.type: root.bannerActive ? Easing.OutExpo : Easing.InCubic
    }
  }

  Behavior on popupShown {
    enabled: !root.menuOpen
    NumberAnimation {
      duration: root.open ? (root.reducedMotion ? 120 : 220) : (root.reducedMotion ? 90 : 140)
      easing.type: root.open ? Easing.OutExpo : Easing.InCubic
    }
  }

    function worldMeta(ws) {
        const idx = ws?.idx ?? 0
        const pad = String(idx).padStart(2, "0")
        const key = String(ws?.name || "").toLowerCase()
        const known = {
            engineering: { jp: Lang.t("開発"), en: "ENGINEERING", desc: Lang.t("開発領域") },
            research: { jp: Lang.t("調査"), en: "RESEARCH", desc: Lang.t("調査領域") },
            focus: { jp: Lang.t("集中"), en: "FOCUS", desc: Lang.t("集中領域") },
            presentation: { jp: Lang.t("発表"), en: "PRESENTATION", desc: Lang.t("発表領域") }
        }
        return known[key] || { jp: Lang.t("世界 ") + pad, en: "WORLD " + pad, desc: Lang.t("作業領域") }
    }

    function outputWorlds(output = screen?.name) {
        if (!adapter || !output) return []
        const wins = adapter.windows || []
        const list = (adapter.workspaces || [])
            .filter(ws => ws.output === output)
            .slice()
            .sort((a, b) => a.idx - b.idx)
        return list.map(ws => {
            const meta = worldMeta(ws)
            const wlist = wins.filter(w => w.workspace_id === ws.id)
            const preview = wlist.slice(0, 2).map(w => {
                const raw = String(w.app_id || w.title || "window")
                return raw.length > 18 ? raw.slice(0, 17) + "…" : raw
            })
            return {
                id: ws.id, idx: ws.idx, output, number: String(ws.idx).padStart(2, "0"),
                name: ws.name || "", isActive: !!ws.is_active,
                jp: meta.jp, en: meta.en, desc: meta.desc,
                windowCount: wlist.length, preview: preview
            }
        })
    }

  function showBanner(ws) {
    if (!ws || menuOpen) return
    const found = outputWorlds(ws.output).find(w => w.id === ws.id)
    if (found) bannerWorld = found
    else {
      const m = worldMeta(ws)
      bannerWorld = { id: ws.id, idx: ws.idx, output: ws.output, number: String(ws.idx).padStart(2, "0"), jp: m.jp, en: m.en, desc: m.desc, windowCount: 0 }
    }
    bannerActive = true
    bannerTimer.restart()
  }

  function toggle(output) {
    if (!ready || !screen || (!open && menuOpen)) return
    if (open) { open = false; return }
    popupOutput = output?.name || adapter.focusedOutput || screen.name
    bannerActive = false
    const i = outputWorlds(popupOutput).findIndex(w => w.isActive)
    selectedIndex = i >= 0 ? i : 0
    open = true
    if (!output) soundCue?.play("window-attention")
  }

  function moveSelection(step, repeated) {
    const n = outputWorlds().length
    if (!n) return
    selectedIndex = (selectedIndex + step + n) % n
    soundCue?.play("menu-move", !repeated)
  }

  function openMap() {
    open = false
    soundCue?.play("button-pressed", true)
    overviewRequested()
  }

  function choose(index) {
    const worlds = outputWorlds()
    if (index < 0 || index >= worlds.length || !screen) return
    const w = worlds[index]
    const output = screen.name
    showBanner(w)
    open = false
    adapter.focusWorkspaceOn(output, w.idx)
    soundCue?.play("button-pressed", true)
  }

  function chooseByNumber(num) {
    const idx = outputWorlds().findIndex(w => w.idx === num)
    if (idx >= 0) choose(idx)
  }

  onActiveWorldIdChanged: {
    if (!activeWorldId || !adapter?.workspaceSnapshotReady) return
    if (!initialized) { lastWorldId = activeWorldId; initialized = true; return }
    if (activeWorldId !== lastWorldId) {
      lastWorldId = activeWorldId
      if (ready && !open && !menuOpen) showBanner(adapter.focusedWorkspace)
    }
  }

  onMenuOpenChanged: if (menuOpen) {
    bannerTimer.stop()
    open = false
    bannerActive = false
    bannerWorld = null
    popupOutput = ""
  }

  Timer { id: bannerTimer; interval: 1600; repeat: false; onTriggered: root.bannerActive = false }

  IpcHandler {
    target: "worldTravel"
    function toggle(): void { root.toggle() }
    function banner(): void { const w = root.adapter?.focusedWorkspace; if (w && root.ready) root.showBanner(w) }
  }

  PanelWindow {
    id: bannerWindow
    screen: root.screen
    anchors { top: true; left: true }
    margins { top: root.topMargin; left: root.leftEdge + Math.round((root.usableWidth - implicitWidth) / 2) }
    implicitWidth: root.px(420); implicitHeight: root.px(68)
    visible: root.screen !== null && root.ready && !root.menuOpen && !!root.bannerWorld && (root.bannerActive || root.bannerShown > 0) && !root.switching
    exclusionMode: ExclusionMode.Ignore
    WlrLayershell.namespace: "workstation-world-banner"
    WlrLayershell.layer: WlrLayer.Overlay
    WlrLayershell.keyboardFocus: WlrKeyboardFocus.None
    mask: Region {}
    color: "transparent"

    Loader {
      active: bannerWindow.visible; anchors.fill: parent
      sourceComponent: GlassPlate {
        id: bannerPlate
        readonly property var world: root.bannerWorld
        radius: height / 2; opacity: root.bannerShown
        transform: Translate { y: root.reducedMotion ? 0 : (1 - root.bannerShown) * -root.px(14) }
        RowLayout {
          anchors.fill: parent; anchors.leftMargin: root.px(18); anchors.rightMargin: root.px(18); spacing: root.px(12)
          Image {
            Layout.preferredWidth: root.px(28); Layout.preferredHeight: root.px(28)
            sourceSize.width: Math.ceil(width * Screen.devicePixelRatio); fillMode: Image.PreserveAspectFit; source: root.theme.workspaceEmblem
          }
          Rectangle {
            Layout.preferredWidth: root.px(44); Layout.preferredHeight: root.px(32); radius: height / 2
            border.width: Math.max(1, root.px(1)); border.color: root.theme.accentGold
            gradient: CobaltGrad {}
            Label { anchors.centerIn: parent; text: bannerPlate.world?.number ?? "01"; color: root.theme.lightCanvas; font.pixelSize: root.px(16); font.bold: true }
          }
          Column {
            Layout.fillWidth: true; spacing: root.px(2)
            Label { width: parent.width; text: bannerPlate.world?.jp ?? Lang.t("世界"); font.pixelSize: root.px(18); font.bold: true }
            Label { width: parent.width; text: bannerPlate.world?.en ?? "WORLD"; color: root.theme.lightWatermark; font.pixelSize: root.px(11) }
          }
          Rectangle {
            Layout.preferredWidth: root.px(64); Layout.preferredHeight: root.px(28); radius: height / 2
            color: root.theme.workspaceCardFill; border.width: 1; border.color: root.theme.workspaceGlassBorder
            Label {
              anchors.centerIn: parent
              text: (bannerPlate.world?.windowCount ?? 0) > 0 ? bannerPlate.world.windowCount + Lang.t(" 窓") : Lang.t("空き")
              color: root.theme.lightDescStrip; font.family: root.theme.fontUi; font.pixelSize: root.px(13)
            }
          }
        }
      }
    }
  }

  PanelWindow {
    id: popupWindow
    screen: root.screen
    anchors { top: true; left: true }
    margins { top: root.topMargin; left: root.leftEdge + Math.round((root.usableWidth - implicitWidth) / 2) }
    implicitWidth: Math.min(root.px(860), Math.round(root.usableWidth * 0.92)); implicitHeight: root.px(272)
    visible: root.screen !== null && root.ready && !root.menuOpen && !!root.popupOutput && root.switching
    exclusionMode: ExclusionMode.Ignore
    WlrLayershell.namespace: "workstation-world-travel"
    WlrLayershell.layer: WlrLayer.Overlay
    WlrLayershell.keyboardFocus: root.open ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None
    color: "transparent"

    Loader {
      active: popupWindow.visible; focus: true; anchors.fill: parent
      sourceComponent: FocusScope {
        id: switcherScope
        enabled: root.open
        focus: true
        readonly property var worlds: root.outputWorlds()
        Keys.onPressed: function(event) {
          if (!root.open) return
          switch (event.key) {
          case Qt.Key_Left: case Qt.Key_H: case Qt.Key_Up: case Qt.Key_K: root.moveSelection(-1, event.isAutoRepeat); event.accepted = true; break
          case Qt.Key_Right: case Qt.Key_L: case Qt.Key_Down: case Qt.Key_J: case Qt.Key_Tab: root.moveSelection(1, event.isAutoRepeat); event.accepted = true; break
          case Qt.Key_Return: case Qt.Key_Enter: case Qt.Key_Space:
            if (!event.isAutoRepeat) root.choose(root.selectedIndex)
            event.accepted = true
            break
          case Qt.Key_O: case Qt.Key_W: root.openMap(); event.accepted = true; break
          case Qt.Key_Escape: case Qt.Key_Q: root.open = false; event.accepted = true; break
          default: if (event.key >= Qt.Key_1 && event.key <= Qt.Key_9) { root.chooseByNumber(event.key - Qt.Key_0); event.accepted = true } break
          }
        }

        GlassPlate {
          anchors.fill: parent; radius: root.px(24); opacity: root.popupShown
          transform: Translate { y: root.reducedMotion ? 0 : (1 - root.popupShown) * -root.px(16) }
          ColumnLayout {
            anchors.fill: parent; anchors.margins: root.px(18); spacing: root.px(14)
            RowLayout {
              Layout.fillWidth: true; spacing: root.px(10)
              Image {
                Layout.preferredWidth: root.px(26); Layout.preferredHeight: root.px(26)
                sourceSize.width: Math.ceil(width * Screen.devicePixelRatio); fillMode: Image.PreserveAspectFit; source: root.theme.workspaceEmblem
              }
              Label { text: Lang.t("世界選択"); font.pixelSize: root.px(18); font.bold: true }
              Label { Layout.fillWidth: true; text: "WORLD TRAVEL"; color: root.theme.lightWatermark; font.pixelSize: root.px(12) }
              Rectangle {
                Layout.preferredWidth: root.px(104); Layout.preferredHeight: root.px(30); radius: height / 2
                border.width: 1; border.color: mapHover.hovered ? root.theme.accentGold : root.theme.accentInfo
                gradient: Gradient {
                  GradientStop { position: 0; color: mapHover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassTop }
                  GradientStop { position: 1; color: root.theme.surface1 }
                }
                HoverHandler {
                  id: mapHover
                  enabled: root.open
                  onHoveredChanged: if (hovered) root.soundCue?.play("menu-move", true)
                }
                TapHandler { onTapped: root.openMap() }
                Label { anchors.centerIn: parent; text: Lang.t("世界地図"); font.family: root.theme.fontUi; font.pixelSize: root.px(13) }
              }
            }

            RowLayout {
              Layout.fillWidth: true; Layout.fillHeight: true; spacing: root.px(10)
              Repeater {
                model: switcherScope.worlds
                Rectangle {
                  id: worldCard
                  required property int index
                  required property var modelData
                  readonly property bool selected: index === root.selectedIndex
                  Layout.fillWidth: true; Layout.fillHeight: true; radius: root.px(18)
                  color: selected ? "transparent" : root.theme.workspaceCardFill
                  border.width: selected ? root.px(2) : 1
                  border.color: selected ? root.theme.accentGold : (cardHover.hovered ? root.theme.accentInfo : root.theme.workspaceGlassBorder)
                  Rectangle { visible: worldCard.selected; anchors.fill: parent; radius: parent.radius; gradient: CobaltGrad {} }
                  HoverHandler {
                    id: cardHover
                    enabled: root.open
                    onHoveredChanged: if (hovered) {
                      root.selectedIndex = worldCard.index
                      root.soundCue?.play("menu-move", true)
                    }
                  }
                  TapHandler { onTapped: root.choose(worldCard.index) }

                  ColumnLayout {
                    anchors.fill: parent; anchors.margins: root.px(12); spacing: root.px(4)
                    RowLayout {
                      Layout.fillWidth: true
                      Image { visible: worldCard.selected; Layout.preferredWidth: root.px(24); Layout.preferredHeight: root.px(18); fillMode: Image.PreserveAspectFit; mipmap: true; sourceSize.width: Math.ceil(width * 2); source: root.theme.menuGlove ?? "" }
                      Label { visible: worldCard.modelData.isActive && !worldCard.selected; text: Lang.t("現在"); color: root.theme.accentInfo; font.family: root.theme.fontUi; font.pixelSize: root.px(11) }
                      Item { Layout.fillWidth: true }
                      Label { text: worldCard.modelData.number; color: worldCard.selected ? root.theme.lightCanvas : root.theme.accentGold; font.pixelSize: root.px(18); font.bold: true }
                    }
                    Label { Layout.fillWidth: true; horizontalAlignment: Text.AlignRight; text: worldCard.modelData.jp; color: worldCard.selected ? root.theme.lightCanvas : root.theme.textPrimary; font.pixelSize: root.px(16); font.bold: true }
                    Label { Layout.fillWidth: true; horizontalAlignment: Text.AlignRight; text: worldCard.modelData.en; color: worldCard.selected ? root.theme.lightDescStrip : root.theme.lightWatermark; font.pixelSize: root.px(10) }
                    Item { Layout.fillHeight: true }
                    Label {
                      Layout.fillWidth: true; horizontalAlignment: Text.AlignRight
                      text: worldCard.modelData.windowCount > 0 ? worldCard.modelData.windowCount + Lang.t(" 窓 · ") + worldCard.modelData.preview.join(", ") : Lang.t("空き")
                      color: worldCard.selected ? root.theme.lightCanvas : root.theme.lightDescStrip; font.family: root.theme.fontUi; font.pixelSize: root.px(11)
                    }
                  }
                }
              }
            }

            Label {
              Layout.fillWidth: true; horizontalAlignment: Text.AlignHCenter
              text: Lang.t("左/右 選択  ·  Enter 移動  ·  1–9 直接移動  ·  O 世界地図  ·  Esc 閉じる")
              color: root.theme.lightDescStrip; font.family: root.theme.fontUi; font.pixelSize: root.px(12)
            }
          }
        }
      }
    }
  }
}
