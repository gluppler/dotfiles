{ config, lib, pkgs, khPalette, ... }:

let
  khNativeShell = pkgs.callPackage ../../pkgs/kh-native-shell { };
  hex = c: lib.removePrefix "#" c;
  khPlymouthTheme = pkgs.runCommand "kh-plymouth-theme" { } ''
    dir="$out/share/plymouth/themes/kingdom-hearts"
    mkdir -p "$dir"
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

    screen_w = Window.GetWidth();
    screen_h = Window.GetHeight();

    rule_img = Image.Text("KINGDOM HEARTS NIXOS", 0.094, 0.098, 0.137, 1, "Inter Bold 14");
    rule_sprite = Sprite(rule_img);
    rule_sprite.SetPosition(screen_w / 2 - rule_img.GetWidth() / 2, screen_h * 0.42, 10);

    bar_y = screen_h * 0.50;
    msg_img = Image.Text("PRESS ESC FOR DIAGNOSTICS", 0.604, 0.639, 0.698, 1, "Inter 10");
    msg_sprite = Sprite(msg_img);
    msg_sprite.SetPosition(screen_w / 2 - msg_img.GetWidth() / 2, bar_y + 24, 10);

    fun draw_progress(progress) {
      pct = Math.Int(progress * 100);
      pct_img = Image.Text(pct + "%", 0.094, 0.098, 0.137, 1, "Inter Bold 11");
      pct_sprite = Sprite(pct_img);
      pct_sprite.SetPosition(screen_w / 2 - pct_img.GetWidth() / 2, bar_y, 10);
    }

    Plymouth.SetBootProgressFunction(fun(duration, progress) {
      draw_progress(progress);
    });

    Plymouth.SetDisplayPasswordFunction(fun(prompt, bullets) {
      pw_img = Image.Text(prompt, 0.094, 0.098, 0.137, 1, "Inter 12");
      pw_sprite = Sprite(pw_img);
      pw_sprite.SetPosition(screen_w / 2 - pw_img.GetWidth() / 2, bar_y + 52, 20);
    });

    draw_progress(0.1);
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
        property string statusMessage: "Select session and press Enter to sign in"

        Connections {
            target: sddm
            function onLoginFailed() {
                root.statusMessage = "Authentication failed"
                passwordInput.text = ""
                passwordInput.forceActiveFocus()
            }
        }

        ColumnLayout {
            anchors.left: parent.left
            anchors.leftMargin: 96
            anchors.verticalCenter: parent.verticalCenter
            width: 460
            spacing: 14

            Text {
                text: "KINGDOM HEARTS"
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontTitle}"
                font.pixelSize: 34
                font.bold: true
            }

            Rectangle {
                Layout.fillWidth: true
                height: 2
                color: "${khPalette.lightRule}"
            }

            Text {
                text: "DEVELOPED FOR NIXOS · NIRI WORKSTATION"
                color: "${khPalette.lightTextMuted}"
                font.family: "${khPalette.fontMenu}"
                font.pixelSize: 11
                font.letterSpacing: 1.5
            }

            Rectangle {
                Layout.fillWidth: true
                height: 40
                radius: 4
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0.0; color: "${khPalette.lightSelectBarStart}" }
                    GradientStop { position: 0.55; color: "${khPalette.lightSelectBarMid}" }
                    GradientStop { position: 1.0; color: "transparent" }
                }

                RowLayout {
                    anchors.fill: parent
                    anchors.leftMargin: 10
                    spacing: 10
                    Rectangle {
                        width: 12
                        height: 12
                        color: "${khPalette.lightCursorGlow}"
                        border.color: "${khPalette.lightCursorBevel}"
                        border.width: 2
                    }
                    TextInput {
                        id: userInput
                        Layout.fillWidth: true
                        text: userModel.lastUser
                        color: "${khPalette.lightTextActive}"
                        font.family: "${khPalette.fontMenu}"
                        font.pixelSize: 15
                        KeyNavigation.tab: passwordInput
                        KeyNavigation.backtab: powerOffBtn
                        Keys.onReturnPressed: passwordInput.forceActiveFocus()
                        Keys.onEnterPressed: passwordInput.forceActiveFocus()
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 40
                radius: 4
                color: "${khPalette.lightDescStrip}"
                border.color: "${khPalette.lightRule}"
                border.width: 1

                TextInput {
                    id: passwordInput
                    anchors.fill: parent
                    anchors.margins: 10
                    echoMode: TextInput.Password
                    color: "${khPalette.lightTextActive}"
                    font.family: "${khPalette.fontUi}"
                    font.pixelSize: 15
                    focus: true
                    KeyNavigation.tab: sessionBox
                    KeyNavigation.backtab: userInput
                    Keys.onReturnPressed: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                    Keys.onEnterPressed: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                }
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 12
                ComboBox {
                    id: sessionBox
                    Layout.fillWidth: true
                    height: 34
                    model: sessionModel
                    index: sessionModel.lastIndex
                    KeyNavigation.tab: loadBtn
                    KeyNavigation.backtab: passwordInput
                }
                Rectangle {
                    id: loadBtn
                    width: 86
                    height: 34
                    radius: 4
                    color: "${khPalette.lightSelectBarStart}"
                    border.color: activeFocus ? "${khPalette.lightCursorGlow}" : "transparent"
                    border.width: 2
                    activeFocusOnTab: true
                    KeyNavigation.tab: rebootBtn
                    KeyNavigation.backtab: sessionBox
                    Keys.onReturnPressed: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                    Keys.onEnterPressed: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                    Keys.onSpacePressed: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                    Text {
                        anchors.centerIn: parent
                        text: "LOAD"
                        color: "${khPalette.lightTextActive}"
                        font.family: "${khPalette.fontMenu}"
                        font.bold: true
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
                    }
                }
                Rectangle {
                    id: rebootBtn
                    width: 86
                    height: 34
                    radius: 4
                    color: "${khPalette.lightDescStrip}"
                    border.color: activeFocus ? "${khPalette.lightCursorGlow}" : "transparent"
                    border.width: 2
                    activeFocusOnTab: true
                    KeyNavigation.tab: powerOffBtn
                    KeyNavigation.backtab: loadBtn
                    Keys.onReturnPressed: sddm.reboot()
                    Keys.onEnterPressed: sddm.reboot()
                    Keys.onSpacePressed: sddm.reboot()
                    Text {
                        anchors.centerIn: parent
                        text: "REBOOT"
                        color: "${khPalette.lightTextActive}"
                        font.family: "${khPalette.fontMenu}"
                        font.pixelSize: 12
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: sddm.reboot()
                    }
                }
                Rectangle {
                    id: powerOffBtn
                    width: 96
                    height: 34
                    radius: 4
                    color: "${khPalette.lightDescStrip}"
                    border.color: activeFocus ? "${khPalette.lightCursorGlow}" : "transparent"
                    border.width: 2
                    activeFocusOnTab: true
                    KeyNavigation.tab: userInput
                    KeyNavigation.backtab: rebootBtn
                    Keys.onReturnPressed: sddm.powerOff()
                    Keys.onEnterPressed: sddm.powerOff()
                    Keys.onSpacePressed: sddm.powerOff()
                    Text {
                        anchors.centerIn: parent
                        text: "POWER OFF"
                        color: "${khPalette.lightTextActive}"
                        font.family: "${khPalette.fontMenu}"
                        font.pixelSize: 12
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: sddm.powerOff()
                    }
                }
            }
        }

        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 36
            width: 680
            height: 36
            radius: 4
            color: "${khPalette.lightDescStrip}"
            border.color: "${khPalette.lightRule}"
            border.width: 1
            Text {
                anchors.centerIn: parent
                text: root.statusMessage
                color: "${khPalette.lightTextActive}"
                font.family: "${khPalette.fontUi}"
                font.pixelSize: 13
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
        themePackages = [ khPlymouthTheme ];
      };
    }

    (lib.mkIf (config.workstation.khBoot.enableGreeter && !config.system.ultraLowRam.disableResidentQtShell) {
      services.displayManager.sddm = {
        enable = lib.mkDefault true;
        wayland.enable = true;
        wayland.compositor = "weston";
        theme = "kingdom-hearts";
        extraPackages = [ khSddmTheme ];
      };
      environment.systemPackages = [ khSddmTheme ];
    })

    (lib.mkIf (config.workstation.khBoot.enableGreeter && config.system.ultraLowRam.disableResidentQtShell) {
      environment.etc."kh-shell/palette.json".text = builtins.toJSON khPalette;
      environment.systemPackages = [ khNativeShell ];
      services.greetd = {
        enable = lib.mkDefault true;
        settings.default_session = {
          command = "${pkgs.cage}/bin/cage -s -- ${khNativeShell}/bin/kh-greeter";
          user = "greeter";
        };
      };
    })
  ];
}
