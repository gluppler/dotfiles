{ config, lib, pkgs, khPalette, ... }:

let
  hex = c: lib.removePrefix "#" c;
  cursorPackage = pkgs.callPackage ../../theme/kingdom-hearts/menu-glove-cursor.nix { };
  stockFonts = pkgs.callPackage ../../pkgs/recollection-stock-typography { };
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  khPlymouthTheme = pkgs.runCommand "kh-plymouth-theme" {
    nativeBuildInputs = [ pkgs.imagemagick ];
  } ''
    dir="$out/share/plymouth/themes/kingdom-hearts"
    mkdir -p "$dir"
    magick "${emblem}" -trim +repage -resize 256x256 -strip PNG32:"$dir/emblem.png"
    test "$(wc -c < "$dir/emblem.png")" -le 65536
    magick -size 1x1 xc:"${khPalette.lightRule}" PNG32:"$dir/rail.png"
    magick -size 1x1 xc:"${khPalette.accentInfo}" PNG32:"$dir/fill.png"
    cat > "$dir/kingdom-hearts.plymouth" <<EOF
    [Plymouth Theme]
    Name=Kingdom Hearts
    Description=Minimal Light Title-Screen Boot Splash
    ModuleName=script

    [script]
    ImageDir=$dir
    ScriptFile=$dir/kingdom-hearts.script
    EOF
    cat > "$dir/kingdom-hearts.script" <<'EOF'
    Window.SetBackgroundTopColor(0.973, 0.976, 0.984);
    Window.SetBackgroundBottomColor(0.973, 0.976, 0.984);

    sw = Window.GetWidth();
    sh = Window.GetHeight();
    size = Math.Int(sh * 0.016);
    title_font = "${khPalette.fontData} " + Math.Int(sh * 0.028);
    body_font = "${khPalette.fontData} " + size;

    logo = Image("emblem.png");
    logo_h = Math.Int(sh * 0.10);
    logo = logo.Scale(logo.GetWidth() * logo_h / logo.GetHeight(), logo_h);
    logo_sprite = Sprite(logo);
    logo_sprite.SetPosition((sw - logo.GetWidth()) / 2, sh * 0.27, 10);

    title = Image.Text("KINGDOM HEARTS", 0.094, 0.098, 0.137, 1, title_font);
    title_sprite = Sprite(title);
    title_sprite.SetPosition((sw - title.GetWidth()) / 2, sh * 0.42, 10);

    bar_w = Math.Int(sw * 0.14);
    bar_h = Math.Int(sh * 0.003);
    bar_x = (sw - bar_w) / 2;
    bar_y = sh * 0.50;
    rail = Image("rail.png").Scale(bar_w, bar_h);
    fill = Image("fill.png");
    rail_sprite = Sprite(rail);
    rail_sprite.SetPosition(bar_x, bar_y, 10);
    fill_sprite = Sprite();
    fill_sprite.SetPosition(bar_x, bar_y, 11);
    state.width = 0;

    message = Image.Text("ESC  DIAGNOSTICS", 0.36, 0.40, 0.49, 1, body_font);
    message_sprite = Sprite(message);
    message_sprite.SetPosition((sw - message.GetWidth()) / 2, bar_y + sh * 0.02, 10);
    prompt_sprite = Sprite();

    Plymouth.SetBootProgressFunction(fun(duration, progress) {
      width = Math.Int(bar_w * progress);
      if (width > bar_w) width = bar_w;
      if (width > 0 && width != state.width) {
        fill_sprite.SetImage(fill.Scale(width, bar_h));
        state.width = width;
      }
    });

    Plymouth.SetDisplayPasswordFunction(fun(prompt, bullets) {
      text = prompt + "  ";
      for (i = 0; i < bullets; i++) text = text + "*";
      image = Image.Text(text, 0.094, 0.098, 0.137, 1, body_font);
      prompt_sprite.SetImage(image);
      prompt_sprite.SetPosition((sw - image.GetWidth()) / 2, bar_y + sh * 0.07, 20);
      prompt_sprite.SetOpacity(1);
    });

    Plymouth.SetDisplayNormalFunction(fun() {
      prompt_sprite.SetOpacity(0);
    });
    EOF
  '';
  khSddmTheme = pkgs.runCommand "kh-sddm-theme" { } ''
    dir="$out/share/sddm/themes/kingdom-hearts"
    mkdir -p "$dir"
    cat > "$dir/metadata.desktop" <<'EOF'
    [SddmGreeterTheme]
    Name=Kingdom Hearts Light
    Description=Kingdom Hearts Title-Screen Greeter
    Author=gluppler
    Version=1.0
    Type=sddm-theme
    MainScript=Main.qml
    ConfigFile=theme.conf
    QtVersion=6
    EOF
    cat > "$dir/theme.conf" <<'EOF'
    [General]
    background=
    EOF
    cat > "$dir/Main.qml" <<'EOF'
    import QtQuick
    import QtQuick.Layouts
    import SddmComponents 2.0

    Rectangle {
        id: root
        width: 1280
        height: 800
        color: "${khPalette.lightCanvas}"
        readonly property real layoutScale: Math.min(width / 1280, height / 800)
        property string statusMessage: sessionBox.visible ? "環境を選択して、Enterで認証" : "Enterで認証"
        function submit() {
            sddm.login(userInput.text, passwordInput.text, sessionBox.index)
        }

        component TitleAction: Rectangle {
            id: action
            required property string label
            signal activated()

            implicitWidth: Math.ceil(labelText.implicitWidth + 32 * root.layoutScale)
            implicitHeight: Math.ceil(Math.max(34 * root.layoutScale, labelText.implicitHeight * 1.65))
            Layout.minimumWidth: implicitWidth
            radius: height * 0.12
            color: "${khPalette.lightDescStrip}"
            border.color: activeFocus ? "${khPalette.lightCursorBevel}" : "transparent"
            border.width: Math.max(1, Math.round(root.layoutScale * 2))
            activeFocusOnTab: true
            Accessible.role: Accessible.Button
            Accessible.name: label
            Accessible.onPressAction: activated()
            Keys.onReturnPressed: activated()
            Keys.onEnterPressed: activated()
            Keys.onSpacePressed: activated()

            Text {
                id: labelText
                anchors.centerIn: parent
                text: action.label
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontData}"
                font.pixelSize: Math.max(14, Math.round(root.layoutScale * 12))
            }
            MouseArea {
                anchors.fill: parent
                onClicked: action.activated()
            }
        }

        Connections {
            target: sddm
            function onLoginFailed() {
                root.statusMessage = "認証に失敗しました"
                passwordInput.text = ""
                passwordInput.forceActiveFocus()
            }
        }

        ColumnLayout {
            anchors.left: parent.left
            anchors.leftMargin: Math.round(root.layoutScale * 96)
            anchors.verticalCenter: parent.verticalCenter
            width: Math.round(root.layoutScale * 460)
            spacing: Math.round(root.layoutScale * 14)

            Text {
                text: "KINGDOM HEARTS"
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontTitle}"
                font.pixelSize: Math.round(root.layoutScale * 34)
                font.bold: true
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: Math.max(1, Math.round(root.layoutScale * 2))
                color: "${khPalette.lightRule}"
            }

            Text {
                text: "利用者"
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontData}"
                font.pixelSize: Math.max(14, Math.round(root.layoutScale * 11))
                font.letterSpacing: root.layoutScale * 0.8
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: Math.round(root.layoutScale * 40)
                radius: 4
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: "${khPalette.lightSelectBarStart}" }
                    GradientStop { position: 0.55; color: "${khPalette.lightSelectBarMid}" }
                    GradientStop { position: 1.0; color: "transparent" }
                }

                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: Math.round(root.layoutScale * 10)
                    spacing: Math.round(root.layoutScale * 10)
                    Rectangle {
                        width: Math.round(root.layoutScale * 12)
                        height: Math.round(root.layoutScale * 12)
                        color: "${khPalette.lightCursorGlow}"
                        border.color: "${khPalette.lightCursorBevel}"
                        border.width: Math.round(root.layoutScale * 2)
                    }
                    TextInput {
                        id: userInput
                        Layout.fillWidth: true
                        text: userModel.lastUser
                        color: "${khPalette.lightTextActive}"
                        selectionColor: "${khPalette.lightCursorBevel}"
                        selectedTextColor: "${khPalette.lightCanvas}"
                        Accessible.name: "利用者"
                        font.family: "${khPalette.fontData}"
                        font.pixelSize: Math.round(root.layoutScale * 15)
                        KeyNavigation.tab: passwordInput
                        KeyNavigation.backtab: powerOffBtn
                        Keys.onReturnPressed: passwordInput.forceActiveFocus()
                        Keys.onEnterPressed: passwordInput.forceActiveFocus()
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: Math.round(root.layoutScale * 40)
                radius: 4
                color: "${khPalette.lightDescStrip}"
                border.color: passwordInput.activeFocus ? "${khPalette.lightCursorBevel}" : "${khPalette.lightRule}"
                border.width: 1

                TextInput {
                    id: passwordInput
                    anchors.fill: parent
                    anchors.leftMargin: Math.round(root.layoutScale * 10)
                    anchors.rightMargin: anchors.leftMargin
                    echoMode: TextInput.Password
                    verticalAlignment: TextInput.AlignVCenter
                    Accessible.name: "認証情報"
                    color: "${khPalette.lightTextActive}"
                    selectionColor: "${khPalette.lightCursorBevel}"
                    selectedTextColor: "${khPalette.lightCanvas}"
                    font.family: "${khPalette.fontData}"
                    font.pixelSize: Math.round(root.layoutScale * 15)
                    focus: true
                    KeyNavigation.tab: sessionBox.visible ? sessionBox : loadBtn
                    KeyNavigation.backtab: userInput
                    Keys.onReturnPressed: root.submit()
                    Keys.onEnterPressed: root.submit()
                }
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: Math.round(root.layoutScale * 12)
                ComboBox {
                    id: sessionBox
                    visible: sessionModel.count > 1
                    Layout.fillWidth: true
                    Layout.preferredHeight: loadBtn.implicitHeight
                    font.family: "${khPalette.fontData}"
                    font.pixelSize: Math.round(root.layoutScale * 15)
                    model: sessionModel
                    index: Math.max(0, sessionModel.lastIndex)
                    KeyNavigation.tab: loadBtn
                    KeyNavigation.backtab: passwordInput
                }
                TitleAction {
                    id: loadBtn
                    label: "認証"
                    color: "${khPalette.lightSelectBarStart}"
                    KeyNavigation.tab: rebootBtn
                    KeyNavigation.backtab: sessionBox.visible ? sessionBox : passwordInput
                    onActivated: root.submit()
                }
                TitleAction {
                    id: rebootBtn
                    label: "再起動"
                    KeyNavigation.tab: powerOffBtn
                    KeyNavigation.backtab: loadBtn
                    onActivated: sddm.reboot()
                }
                TitleAction {
                    id: powerOffBtn
                    label: "電源を切る"
                    KeyNavigation.tab: userInput
                    KeyNavigation.backtab: rebootBtn
                    onActivated: sddm.powerOff()
                }
            }
        }

        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: Math.round(root.layoutScale * 36)
            width: Math.round(root.layoutScale * 680)
            height: Math.round(root.layoutScale * 36)
            radius: 4
            color: "${khPalette.lightDescStrip}"
            border.color: "${khPalette.lightRule}"
            border.width: 1
            Text {
                anchors.centerIn: parent
                text: root.statusMessage
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontData}"
                font.pixelSize: Math.round(root.layoutScale * 13)
            }
        }
    }
    EOF
  '';
in
{
  options.workstation.khBoot.enableGreeter = lib.mkEnableOption "Wayland SDDM Light KH Title-Screen greeter";

  config = lib.mkMerge [
    {
      boot.loader.limine.style = {
        interface.branding = lib.mkDefault "Kingdom Hearts NixOS";
        backdrop = lib.mkDefault (hex khPalette.lightCanvas);
        graphicalTerminal = {
          foreground = lib.mkDefault (hex khPalette.lightTextActive);
          background = lib.mkDefault (hex khPalette.lightCanvas);
          brightForeground = lib.mkDefault (hex khPalette.accentGold);
          brightBackground = lib.mkDefault (hex khPalette.lightDescStrip);
          palette = lib.mkDefault "${hex khPalette.lightTextActive};${hex khPalette.stateDanger};${hex khPalette.gaugeHpEmerald};${hex khPalette.accentGold};${hex khPalette.gaugeMpCobalt};${hex khPalette.accentMutedGold};${hex khPalette.accentInfo};${hex khPalette.lightCanvas}";
          brightPalette = lib.mkDefault "${hex khPalette.lightTextMuted};${hex khPalette.stateDanger};${hex khPalette.gaugeHpEmerald};${hex khPalette.lightCursorGlow};${hex khPalette.lightSelectBarStart};${hex khPalette.accentMutedGold};${hex khPalette.gaugeDriveCyan};${hex khPalette.lightCanvas}";
        };
      };

      boot.plymouth = {
        enable = lib.mkDefault true;
        theme = lib.mkDefault "kingdom-hearts";
        font = lib.mkDefault "${stockFonts}/share/fonts/opentype/KHData.otf";
        themePackages = [ khPlymouthTheme ];
      };
    }

    (lib.mkIf config.workstation.khBoot.enableGreeter {
      services.displayManager.sddm = {
        enable = lib.mkDefault true;
        wayland.enable = true;
        wayland.compositor = "weston";
        theme = "kingdom-hearts";
        settings = {
          General.GreeterEnvironment = "XCURSOR_PATH=${cursorPackage}/share/icons:${pkgs.bibata-cursors}/share/icons";
          Theme = {
            CursorTheme = cursorPackage.themeName;
            CursorSize = cursorPackage.size;
          };
        };
        extraPackages = [ khSddmTheme ];
      };
      environment.systemPackages = [ khSddmTheme ];
    })
  ];
}
