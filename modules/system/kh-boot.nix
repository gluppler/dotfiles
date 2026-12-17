{ config, lib, pkgs, khPalette, plymouthOpening, ... }:

let
  hex = c: lib.removePrefix "#" c;
  terminalPalette = lib.concatMapStringsSep ";" hex;
  inherit (config.services.xserver) xkb;
  inherit (config.workstation) khBoot language;
  say = japanese: builtins.toJSON (import ../../config/language/text.nix language japanese);
  cursorPackage = pkgs.callPackage ../../theme/kingdom-hearts/menu-glove-cursor.nix { };
  khSounds = "${pkgs.callPackage ../../theme/kingdom-hearts/sound-theme.nix { }}/share/sounds/kingdom-hearts/stereo";
  stockFonts = pkgs.callPackage ../../pkgs/recollection-stock-typography { };
  greeterWeston = pkgs.weston.overrideAttrs (old: {
    patches = (old.patches or [ ]) ++ [ ../../pkgs/weston-kiosk-requested-output.patch ];
  });
  greeterWestonIni = (pkgs.formats.ini { }).generate "weston.ini" {
    libinput = {
      enable-tap = config.services.libinput.mouse.tapping;
      left-handed = config.services.libinput.mouse.leftHanded;
    };
    keyboard = {
      keymap_model = xkb.model;
      keymap_layout = xkb.layout;
      keymap_variant = xkb.variant;
      keymap_options = xkb.options;
    };
  };
  titleWallpaper = pkgs.callPackage ../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  artPython = pkgs.python3.withPackages (p: [ p.pillow ]);
  sleepHeart = pkgs.fetchurl {
    url = "${artworkSource}/Detailed/Logos/KH%20Birth%20by%20Sleep%20Logo.png";
    hash = "sha256-wJ35RHFCS8f0+oeBZgvUJd0QedYW42FgGqdeLapNeck=";
  };
  crown = pkgs.fetchurl {
    url = "${artworkSource}/Progression/Unique%20Icons/Gold%20Crown.png";
    hash = "sha256-PyI2du17VLVYmn/8m1ygepujsgGbYG9cB9DhYzgtw24=";
  };
  wayfinder = pkgs.fetchurl {
    name = "aqua-wayfinder.png";
    url = "${artworkSource}/Detailed/Key%20Items/BBS%20Key%20Items/Aqua%27s%20Wayfinder.png";
    hash = "sha256-cjKb1577Kge3zLgnXQzMZywfxCjHw7v+iztLpEQgqe8=";
  };
  bootEmblem = pkgs.runCommand "kh-boot-emblem.png" { } ''
    ${artPython}/bin/python3 -IB ${../../theme/kingdom-hearts/boot-emblem.py} \
      ${sleepHeart} ${crown} ${stockFonts}/share/fonts/opentype '${khPalette.lightCanvas}' "$out"
    test "$(stat -c %s "$out")" -le 65536
  '';
  menuFontHash = "915c8d812c429b0c72f95d14ba127db1d5cb11ac17b1947c54f02daea8b879adaf35deef3c02f572208783975c5c18c0dd3c9fe8a310a83054171b1364b467e0";
  limineMenu = pkgs.runCommand "kh-limine-menu" {
    nativeBuildInputs = [ artPython pkgs.librsvg ];
  } ''
    mkdir -p "$out"
    tar -Oxzf ${pkgs.limine.src} --wildcards '*/common/lib/gterm.c' > gterm.c
    rsvg-convert --width 1240 --height 1600 ${../../theme/kingdom-hearts/greeter-title-mask.svg} > mask.png
    python3 -IB ${../../theme/kingdom-hearts/limine-menu.py} gterm.c \
      ${titleWallpaper} mask.png ${bootEmblem} ${stockFonts}/share/fonts "$out" ${language} \
      '${khPalette.lightCanvas}' '${khPalette.lightTextActive}'
    test "$(stat -c %s "$out/kh-menu.f16")" = 4096
    test "$(stat -c %s "$out/wallpaper.jpg")" -le 393216
    printf '%s  %s\n' '${menuFontHash}' "$out/kh-menu.f16" | b2sum -c -
  '';
  artworkSource = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a";
  plymouthEnsemble = pkgs.callPackage ../../theme/kingdom-hearts/workspace-wallpaper.nix { boxart = true; };
  plymouthDive = pkgs.fetchurl {
    url = "${artworkSource}/Detailed/Worlds/No%20Logo%20Versions/Dive%20to%20the%20Heart%20No%20Logo.png";
    hash = "sha256-3a5XVClvHQA/kAAx4RVyjz9hxO52Q0UFe7tObZcOB+M=";
  };
  plymouthTwilight = pkgs.fetchurl {
    url = "${artworkSource}/Detailed/Worlds/No%20Logo%20Versions/Twilight%20Town%20KH2%20No%20Logo.png";
    hash = "sha256-UmnxbMGqHRL3khZDfg/oJptB0/jVOacQ2l8YE3p2RLI=";
  };
  titleHeart = pkgs.fetchurl {
    url = "${artworkSource}/Detailed/Logos/Kingdom%20Hearts%20I%20Logo.png";
    hash = "sha256-xJWOuQfJgjgs1tWPPRQfisghe/Q2aTraGB9B5NEAPAw=";
  };
  openingHeart = pkgs.fetchurl {
    url = "${artworkSource}/Detailed/Logos/Kingdom%20Hearts%20II%20Logo.png";
    hash = "sha256-n4P7mWM8OuIxLhftukSqijeg8Ga2kf+J+fGOJC6XM6M=";
  };
  opening = plymouthOpening;
  gallery = khBoot.splashStyle == "gallery";
  privateOpening = name: hash: pkgs.requireFile {
    inherit name hash;
    message = "Add the owner-supplied ${name} locally with nix-store --add-fixed sha256 /path/to/${name}.";
  };
  privatePlates = lib.optionals config.workstation.khBoot.usePrivateOpeningArt [
    (privateOpening "Opening_Menu_KH.png" "sha256-5pOLOfaabCjhrsJCoQcFA2RW9H8/Kdghtti5F6+2LZo=")
    (privateOpening "Opening_Menu_KHFM.png" "sha256-uC+sZiIkjT5BGqx52Ke4UOf9cAYD7xNccEf+cCDGv3Q=")
  ];
  khPlymouthTheme = pkgs.runCommand "kh-plymouth-theme" {
    nativeBuildInputs = [ pkgs.imagemagick ] ++ lib.optionals (!gallery) [ artPython pkgs.librsvg ];
    preferLocalBuild = true;
    allowSubstitutes = privatePlates == [ ];
  } ''
    dir="$out/share/plymouth/themes/kingdom-hearts"
    mkdir -p "$dir"
    sh ${../../theme/kingdom-hearts/build-plymouth-art.sh} "$dir" \
      '${if gallery then khPalette.lightCanvas else opening.paper}' \
      "${titleWallpaper}" "${plymouthEnsemble}" \
      ${../../theme/kingdom-hearts/greeter-title-mask.svg} ${../../theme/kingdom-hearts/plymouth-ensemble-mask.svg} \
      ${if khBoot.enableIllustrationReveal then "1" else "0"} ${khBoot.splashStyle} '${opening.pencil}' \
      ${lib.optionalString gallery "${bootEmblem} ${wayfinder} ${plymouthDive} ${plymouthTwilight}"} \
      ${lib.escapeShellArgs (map toString privatePlates)}
    cat > "$dir/kingdom-hearts.plymouth" <<EOF
    [Plymouth Theme]
    Name=Kingdom Hearts
    Description=Illustrated Kingdom Hearts title screen
    ModuleName=script

    [script]
    ImageDir=$dir
    ScriptFile=/etc/plymouth/themes/kingdom-hearts/kingdom-hearts.script
    EOF
    ${if gallery then ''
    cat > "$dir/kingdom-hearts.script" <<'EOF'
    Window.SetBackgroundTopColor(0.973, 0.976, 0.984);
    Window.SetBackgroundBottomColor(0.973, 0.976, 0.984);

    sw = Window.GetWidth();
    sh = Window.GetHeight();
    unit = Math.Min(sw / 1280, sh / 720);
    body_font = "${khPalette.fontData} " + Math.Max(10, Math.Int(unit * 14));

    fun fit(image, max_w, max_h) {
      local.scale = Math.Min(max_w / image.GetWidth(), max_h / image.GetHeight());
      return image.Scale(Math.Max(1, Math.Int(image.GetWidth() * local.scale)),
                         Math.Max(1, Math.Int(image.GetHeight() * local.scale)));
    }

    count = ${toString (4 + builtins.length privatePlates)};
    first = Math.Clamp(Math.Int(Math.Random() * count), 0, count - 1);
    state.index = -1;
    reveal = ${if config.workstation.khBoot.enableIllustrationReveal then "1" else "0"};
    state.interval = 0;
    state.asking = 0;
    picture = Sprite();

    fun show_plate(index, detail) {
      if (index == state.index && detail == state.detail) return;
      local.prefix = "plate-";
      if (detail) local.prefix = "detail-";
      local.art = Image(local.prefix + index + ".png");
      if (!local.art) return;
      if (state.index >= 0) picture.SetImage(fill);
      local.art = fit(local.art, Math.Min(sw * 0.59, 1536), Math.Min(sh, 1440));
      local.y = (sh - local.art.GetHeight()) / 2;
      picture.SetImage(local.art);
      picture.SetPosition(sw - local.art.GetWidth(), local.y, 0);
      state.index = index;
      state.detail = detail;
    }
    show_plate(first, reveal);

    logo = Image("emblem.png");
    logo = fit(logo, Math.Min(sw * 0.43, 960), Math.Min(sh * 0.43, 540));
    logo_sprite = Sprite(logo);
    center = Math.Int(sw * 0.27);
    logo_sprite.SetPosition(center - logo.GetWidth() / 2, sh * 0.19, 10);

    bar_w = Math.Max(1, Math.Int(logo.GetWidth() * 0.88));
    bar_h = Math.Max(1, Math.Int(unit * 9));
    bar_x = Math.Int(center - bar_w / 2);
    bar_y = Math.Int(sh * 0.66);
    rail = Image("rail.png").Scale(bar_w, bar_h);
    fill = Image("fill.png");
    rail_sprite = Sprite(rail);
    rail_sprite.SetPosition(bar_x, bar_y, 10);
    fill_sprite = Sprite();
    fill_sprite.SetPosition(bar_x, bar_y, 11);
    finder = fit(Image("wayfinder.png"), Math.Min(44 * unit, 96), Math.Min(44 * unit, 96));
    marker = Sprite(finder);
    marker_x = Math.Int(bar_x - finder.GetWidth() / 2);
    marker_y = Math.Int(bar_y + (bar_h - finder.GetHeight()) / 2);
    marker.SetPosition(marker_x, marker_y, 12);
    state.width = 0;

    message = Image.Text("ESC  DIAGNOSTICS", 0.26, 0.29, 0.34, 1, body_font);
    message_sprite = Sprite(message);
    message_sprite.SetPosition(bar_x, bar_y + sh * 0.05, 10);
    prompt_sprite = Sprite();
    prompt_sprite.SetOpacity(0);
    answer_sprite = Sprite();
    answer_sprite.SetOpacity(0);

    Plymouth.SetBootProgressFunction(fun(duration, progress) {
      interval = Math.Int(duration / 12);
      if (reveal && !state.asking && (interval != state.interval ||
          (state.detail && (duration >= 1.5 || progress >= 0.99)))) {
        show_plate((first + interval) % count, 0);
        state.interval = interval;
      }
      width = Math.Int(bar_w * Math.Clamp(progress, 0, 1));
      if (width != state.width) {
        if (width > 0) fill_sprite.SetImage(fill.Scale(width, bar_h));
        fill_sprite.SetOpacity(width > 0 && !state.asking);
        marker.SetPosition(marker_x + width, marker_y, 12);
        state.width = width;
      }
    });

    fun prompt_line(sprite, text, y) {
      local.line = Image.Text(text, 0.094, 0.098, 0.137, 1, body_font);
      if (local.line.GetWidth() > sw * 0.84)
        local.line = fit(local.line, sw * 0.84, sh * 0.12);
      sprite.SetImage(local.line);
      sprite.SetPosition(sw * 0.08, y, 21);
      sprite.SetOpacity(1);
    }

    fun ask(prompt, value) {
      state.asking = 1;
      picture.SetOpacity(0);
      rail_sprite.SetOpacity(0);
      fill_sprite.SetOpacity(0);
      marker.SetOpacity(0);
      message_sprite.SetOpacity(0);
      prompt_line(prompt_sprite, prompt, sh * 0.70);
      prompt_line(answer_sprite, value, sh * 0.82);
    }
    Plymouth.SetDisplayPasswordFunction(fun(prompt, bullets) {
      stars = "";
      for (i = 0; i < Math.Min(bullets, 32); i++) stars += "*";
      ask(prompt, stars + "_");
    });
    Plymouth.SetDisplayQuestionFunction(fun(prompt, entry) {
      ask(prompt, entry + "_");
    });
    Plymouth.SetDisplayNormalFunction(fun() {
      if (state.asking && state.detail) show_plate(first, 0);
      state.asking = 0;
      prompt_sprite.SetOpacity(0);
      answer_sprite.SetOpacity(0);
      picture.SetOpacity(1);
      rail_sprite.SetOpacity(1);
      fill_sprite.SetOpacity(state.width > 0);
      marker.SetOpacity(1);
      message_sprite.SetOpacity(1);
    });
    EOF
    '' else ''
    rsvg-convert -w 350 ${pkgs.nixos-icons}/share/icons/hicolor/scalable/apps/nix-snowflake-white.svg > mark.png
    python3 -IB ${../../theme/kingdom-hearts/opening-art.py} "$dir" ${openingHeart} ${crown} \
      ${stockFonts}/share/fonts ${language} '${builtins.toJSON opening}' \
      ${../../theme/kingdom-hearts/opening.script} ${if khBoot.enableIllustrationReveal then "1" else "0"} \
      ${toString (2 + builtins.length privatePlates)} "${khPalette.fontData}"
    ''}
  '';
  khSddmTheme = pkgs.runCommand "kh-sddm-theme" { nativeBuildInputs = [ pkgs.imagemagick ]; } ''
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
    sh ${../../theme/kingdom-hearts/build-greeter-cover.sh} \
      "${titleWallpaper}" "${titleHeart}" "$dir" \
      "${../../theme/kingdom-hearts/greeter-title-mask.svg}" \
      "${khPalette.lightCanvas}" "${khPalette.lightSelectBarStart}"
    cat > "$dir/Main.qml" <<'EOF'
    import QtQuick
    import QtQuick.Layouts
    import QtQuick.Controls.Basic as Controls
    import QtMultimedia

    Rectangle {
        id: root
        width: 1280
        height: 800
        color: "${khPalette.lightCanvas}"
        readonly property real u: Math.min(width / 1280, height / 800)
        readonly property real edge: Math.round(Math.max(1, u))
        readonly property int bodySize: Math.max(13, Math.round(17 * u))
        readonly property real menuWidth: Math.min(width * 0.60, 489 * u)
        readonly property color ink: "${khPalette.lightTextActive}"
        readonly property color rule: "${khPalette.lightRule}"
        readonly property color blue: "${khPalette.lightSelectBarStart}"
        readonly property color sky: "${khPalette.lightSelectBarMid}"
        property bool failed: false
        readonly property string statusMessage: failed ? ${say "認証に失敗しました。認証情報を再入力してください"} :
            userInput.activeFocus ? ${say "Enter で認証情報へ"} :
            sessionBox.activeFocus ? ${say "上・下で環境を選択"} :
            rebootBtn.activeFocus ? ${say "Enter で再起動"} :
            powerOffBtn.activeFocus ? ${say "Enter で電源を切る"} : ${say "Enter で認証"}

        function submit() {
            failed = false
            chooseCue.play()
            sddm.login(userInput.text, passwordInput.text, sessionBox.currentIndex)
        }

        property bool cuesReady: false
        function moved() { if (cuesReady) moveCue.play() }
        SoundEffect { id: moveCue; source: "file://${khSounds}/menu-move.wav" }
        SoundEffect { id: chooseCue; source: "file://${khSounds}/button-pressed.wav" }
        SoundEffect { id: deniedCue; source: "file://${khSounds}/bell-window-system.wav" }
        Timer { interval: 500; running: true; onTriggered: root.cuesReady = true }

        Component.onCompleted: {
            if (!userInput.text.length)
                userInput.forceActiveFocus()
        }

        Connections {
            target: sddm
            function onLoginFailed() {
                passwordInput.clear()
                root.failed = true
                deniedCue.play()
                passwordInput.forceActiveFocus()
            }
        }

        component InkText: Text {
            color: root.ink
            font.family: "${khPalette.fontData}"
            font.pixelSize: root.bodySize
            verticalAlignment: Text.AlignVCenter
        }

        component LightRow: Rectangle {
            id: row
            required property bool selected
            readonly property real inset: Math.round(31 * root.u)
            implicitHeight: Math.max(root.bodySize * 1.85, 41 * root.u)
            color: "transparent"
            Rectangle {
                anchors.fill: parent
                visible: row.selected
                gradient: Gradient {
                    orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: root.blue }
                    GradientStop { position: 0.55; color: root.sky }
                    GradientStop { position: 1; color: "transparent" }
                }
            }
            Rectangle {
                anchors.left: parent.left
                anchors.leftMargin: 10 * root.u
                anchors.verticalCenter: parent.verticalCenter
                width: 12 * root.u
                height: width
                visible: row.selected
                color: "${khPalette.lightCursorGlow}"
                border.color: "${khPalette.lightCursorBevel}"
                border.width: Math.max(1, 2 * root.u)
                Rectangle {
                    anchors.centerIn: parent
                    width: parent.width * 0.32
                    height: width
                    color: "${khPalette.lightCanvas}"
                }
            }
            Rectangle {
                anchors.left: parent.left
                anchors.right: parent.right
                anchors.bottom: parent.bottom
                height: root.edge
                color: root.rule
            }
        }

        component FormRow: LightRow {
            required property string label
            Layout.fillWidth: true
            InkText {
                anchors.left: parent.left
                anchors.leftMargin: parent.inset
                anchors.verticalCenter: parent.verticalCenter
                text: parent.label
            }
        }

        component LoginInput: TextInput {
            anchors.fill: parent
            anchors.leftMargin: 158 * root.u
            anchors.rightMargin: 10 * root.u
            clip: true
            verticalAlignment: TextInput.AlignVCenter
            Accessible.name: parent.label
            color: root.ink
            selectionColor: "${khPalette.lightCursorBevel}"
            selectedTextColor: "${khPalette.lightCanvas}"
            font.family: "${khPalette.fontData}"
            font.pixelSize: root.bodySize
            onActiveFocusChanged: if (activeFocus) root.moved()
        }

        component TitleAction: LightRow {
            id: action
            required property string label
            signal activated()
            selected: activeFocus
            implicitWidth: Math.ceil(labelText.implicitWidth + 44 * root.u)
            activeFocusOnTab: true
            Accessible.role: Accessible.Button
            Accessible.name: label
            Accessible.onPressAction: press()
            Keys.onReturnPressed: press()
            Keys.onEnterPressed: press()
            Keys.onSpacePressed: press()
            onActiveFocusChanged: if (activeFocus) root.moved()
            function press() {
                if (action !== loadBtn) chooseCue.play()
                activated()
            }
            InkText {
                id: labelText
                anchors.left: parent.left
                anchors.leftMargin: action.inset
                anchors.verticalCenter: parent.verticalCenter
                text: action.label
                font.pixelSize: Math.max(12, Math.round(15 * root.u))
            }
            MouseArea {
                anchors.fill: parent
                hoverEnabled: true
                onEntered: if (!action.activeFocus) root.moved()
                onClicked: { action.forceActiveFocus(); action.press() }
            }
        }

        Image {
            anchors.left: parent.left
            anchors.leftMargin: parent.width * 0.012
            anchors.bottom: parent.bottom
            anchors.bottomMargin: parent.height * 0.09
            width: Math.min(90 * root.u, parent.width * 0.056)
            height: width
            source: "title-heart.png"
            fillMode: Image.PreserveAspectFit
            opacity: 0.055
            rotation: -16
        }

        Item {
            id: cover
            anchors.centerIn: parent
            width: Math.min(parent.width * 0.84, 1130 * root.u)
            height: Math.min(parent.height * 0.86, 680 * root.u)

            Item {
                id: title
                x: 0
                y: cover.height * 0.045
                width: root.menuWidth
                height: cover.height * 0.34
                Image {
                    anchors.centerIn: parent
                    width: parent.height * 1.12
                    height: parent.height
                    source: "title-heart.png"
                    fillMode: Image.PreserveAspectFit
                    smooth: true
                }
                Text {
                    anchors.centerIn: parent
                    anchors.verticalCenterOffset: 4 * root.u
                    text: "KINGDOM HEARTS"
                    font.family: "${khPalette.fontTitle}"
                    font.pixelSize: Math.round(49 * root.u)
                    color: root.ink
                    style: Text.Outline
                    styleColor: "${khPalette.lightCanvas}"
                }
            }

            Image {
                id: figure
                anchors.right: parent.right
                anchors.rightMargin: -parent.width * 0.02
                anchors.bottom: parent.bottom
                anchors.bottomMargin: parent.height * 0.055
                width: parent.width * 0.51
                height: parent.height * 0.89
                source: "title-plate.jpg"
                fillMode: Image.PreserveAspectFit
                smooth: true
            }

            ColumnLayout {
                id: menu
                x: 0
                y: cover.height * 0.445
                width: root.menuWidth
                spacing: 0
                RowLayout {
                    Layout.fillWidth: true
                    Layout.bottomMargin: Math.round(10 * root.u)
                    spacing: 12 * root.u
                    InkText {
                        text: ${say "利用者認証"}
                        font.pixelSize: Math.max(12, Math.round(15 * root.u))
                        font.letterSpacing: 1.8 * root.u
                    }
                    Rectangle { Layout.fillWidth: true; implicitHeight: root.edge; color: root.rule }
                }
                FormRow {
                    label: ${say "利用者"}
                    selected: userInput.activeFocus
                    LoginInput {
                        id: userInput
                        text: userModel.lastUser
                        KeyNavigation.tab: passwordInput
                        KeyNavigation.backtab: powerOffBtn
                        Keys.onReturnPressed: passwordInput.forceActiveFocus()
                        Keys.onEnterPressed: passwordInput.forceActiveFocus()
                    }
                    TapHandler { onTapped: userInput.forceActiveFocus() }
                }
                FormRow {
                    label: ${say "認証情報"}
                    selected: passwordInput.activeFocus
                    LoginInput {
                        id: passwordInput
                        echoMode: TextInput.Password
                        focus: true
                        onTextEdited: root.failed = false
                        KeyNavigation.tab: sessionBox.visible ? sessionBox : loadBtn
                        KeyNavigation.backtab: userInput
                        Keys.onReturnPressed: root.submit()
                        Keys.onEnterPressed: root.submit()
                    }
                    TapHandler { onTapped: passwordInput.forceActiveFocus() }
                }
                FormRow {
                    label: ${say "環境"}
                    visible: sessionModel.count > 1
                    selected: sessionBox.activeFocus
                    Controls.ComboBox {
                        id: sessionBox
                        anchors.fill: parent
                        anchors.leftMargin: 158 * root.u
                        Accessible.name: parent.label
                        font.family: "${khPalette.fontData}"
                        font.pixelSize: root.bodySize
                        model: sessionModel
                        textRole: "name"
                        currentIndex: Math.max(0, sessionModel.lastIndex)
                        palette.buttonText: root.ink
                        palette.highlight: root.blue
                        palette.highlightedText: root.ink
                        leftPadding: 0
                        background: Item {}
                        KeyNavigation.tab: loadBtn
                        KeyNavigation.backtab: passwordInput
                        onActiveFocusChanged: if (activeFocus) root.moved()
                        onCurrentIndexChanged: root.moved()
                    }
                }
                RowLayout {
                    Layout.fillWidth: true
                    Layout.topMargin: Math.round(15 * root.u)
                    spacing: Math.round(7 * root.u)
                    TitleAction {
                        id: loadBtn
                        label: ${say "認証"}
                        Layout.fillWidth: true
                        KeyNavigation.tab: rebootBtn
                        KeyNavigation.backtab: sessionBox.visible ? sessionBox : passwordInput
                        onActivated: root.submit()
                    }
                    TitleAction {
                        id: rebootBtn
                        visible: sddm.canReboot
                        label: ${say "再起動"}
                        KeyNavigation.tab: powerOffBtn
                        KeyNavigation.backtab: loadBtn
                        onActivated: sddm.reboot()
                    }
                    TitleAction {
                        id: powerOffBtn
                        visible: sddm.canPowerOff
                        label: ${say "電源を切る"}
                        KeyNavigation.tab: userInput
                        KeyNavigation.backtab: rebootBtn
                        onActivated: sddm.powerOff()
                    }
                }
            }
        }

        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 37 * root.u
            width: cover.width * 0.90
            height: Math.max(35 * root.u, root.bodySize * 1.8)
            gradient: Gradient {
                orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "transparent" }
                GradientStop { position: 0.18; color: "${khPalette.lightDescStrip}" }
                GradientStop { position: 0.56; color: "${khPalette.lightDescStrip}" }
                GradientStop { position: 1; color: "transparent" }
            }
            Row {
                anchors.centerIn: parent
                spacing: 15 * root.u
                InkText { text: ${say "Tab  移動"}; font.pixelSize: Math.max(12, Math.round(14 * root.u)) }
                Rectangle { anchors.verticalCenter: parent.verticalCenter; width: root.edge; height: 13 * root.u; color: root.ink; opacity: 0.35 }
                InkText { text: root.statusMessage; font.pixelSize: Math.max(12, Math.round(14 * root.u)) }
            }
        }
    }
    EOF
  '';
  splashHold = pkgs.writeShellScript "kh-splash-hold" ''
    pid=$(< "$1") || exit 0
    shown=$(${pkgs.procps}/bin/ps -o etimes= -p "$pid") || exit 0
    left=$(( $2 - ''${shown// /} ))
    if (( left > 0 )); then
      ${pkgs.coreutils}/bin/sleep "$left"
    fi
  '';
in
{
  options.workstation.khBoot.splashSeconds = lib.mkOption {
    type = lib.types.ints.between 0 15;
    default = 15;
    description = "Keep the boot splash on screen for at least this many seconds, up to 15, which stays inside plymouth-quit's 20-second start timeout. 0 hides it as soon as boot finishes.";
  };
  options.workstation.khBoot.splashStyle = lib.mkOption {
    type = lib.types.enum [ "opening" "gallery" ];
    default = "opening";
    description = "Show the illustrated title sequence or the rotating gallery with boot progress.";
  };
  options.workstation.khBoot.enableIllustrationReveal = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = "Animate the opening or rotate gallery illustrations. Disable for a single still.";
  };
  options.workstation.khBoot.usePrivateOpeningArt = lib.mkEnableOption
    "the two owner-supplied PS2 opening illustrations in this local initrd";
  options.workstation.khBoot.enableGreeter = lib.mkEnableOption "Wayland SDDM Light KH Title-Screen greeter";

  config = lib.mkMerge [
    (lib.mkIf config.boot.loader.limine.enable {
      boot.loader.limine.additionalFiles."limine/kh-menu.f16" = "${limineMenu}/kh-menu.f16";
      boot.loader.limine.extraConfig = lib.mkBefore "term_font: boot():/limine/kh-menu.f16#${menuFontHash}";
      boot.loader.limine.style = {
        wallpapers = lib.mkDefault [ "${limineMenu}/wallpaper.jpg" ];
        wallpaperStyle = lib.mkDefault "stretched";
        interface = {
          branding = lib.mkDefault "NixOS";
          brandingColor = lib.mkDefault (hex khPalette.lightTextActive);
          helpColor = lib.mkDefault (hex khPalette.lightTextActive);
          helpColorBright = lib.mkDefault (hex khPalette.gaugeMpCobalt);
        };
        backdrop = lib.mkDefault (hex khPalette.lightCanvas);
        graphicalTerminal = {
          font.spacing = lib.mkDefault 1;
          margin = lib.mkDefault 32;
          marginGradient = lib.mkDefault 0;
          foreground = lib.mkDefault "203f86";
          background = lib.mkDefault "ff${hex khPalette.lightCanvas}";
          brightForeground = lib.mkDefault (hex khPalette.accentGold);
          brightBackground = lib.mkDefault (hex khPalette.lightDescStrip);
          palette = lib.mkDefault (terminalPalette (with khPalette; [
            lightTextActive stateDanger gaugeHpEmerald accentGold
            gaugeMpCobalt accentMutedGold ansiBlack lightCanvas
          ]));
          brightPalette = lib.mkDefault (terminalPalette (with khPalette; [
            lightTextMuted stateDanger gaugeHpEmerald lightCursorGlow
            lightSelectBarStart accentMutedGold ansiBlack lightCanvas
          ]));
        };
      };
    })

    {
      boot.plymouth = {
        enable = lib.mkDefault true;
        theme = lib.mkDefault "kingdom-hearts";
        font = lib.mkDefault "${stockFonts}/share/fonts/opentype/KHData.otf";
        themePackages = [ khPlymouthTheme ];
      };
    }

    (lib.mkIf config.boot.plymouth.enable {
      boot.consoleLogLevel = lib.mkDefault 3;
      boot.kernelParams = [ "quiet" "udev.log_level=3" "rd.udev.log_level=3" "systemd.show_status=auto" "rd.systemd.show_status=auto" ];
    })

    (lib.mkIf (config.boot.plymouth.enable && khBoot.splashSeconds > 0) {
      systemd.services.plymouth-quit.serviceConfig.ExecStartPre = [
        "-${splashHold} /run/plymouth/pid ${toString khBoot.splashSeconds}"
      ];
    })

    (lib.mkIf khBoot.enableGreeter {
      services.displayManager.sddm = {
        enable = lib.mkDefault true;
        wayland.enable = true;
        wayland.compositor = "weston";
        wayland.compositorCommand = "${lib.getExe greeterWeston} --shell=kiosk -c ${greeterWestonIni}";
        theme = "kingdom-hearts";
        settings = {
          General.GreeterEnvironment = "XCURSOR_PATH=${cursorPackage}/share/icons:${pkgs.bibata-cursors}/share/icons";
          Theme = {
            CursorTheme = cursorPackage.themeName;
            CursorSize = cursorPackage.size;
          };
        };
        extraPackages = [ khSddmTheme pkgs.kdePackages.qtmultimedia ];
      };
      environment.systemPackages = [ khSddmTheme ];
    })
  ];
}
