{ config, lib, pkgs, osConfig, khPalette, ... }:

let
  systemFcitx = osConfig.workstation.systemFcitxService or false;
  command = pkgs.writeShellApplication {
    name = "workstation-language";
    runtimeInputs = [ pkgs.coreutils ];
    text = lib.replaceStrings [ "@default@" "@journal_en@" "@journal_ja@" ]
      [ osConfig.workstation.language "${config.workstation.journal.en}" "${config.workstation.journal.ja}" ]
      (builtins.readFile ./workstation-language.sh);
  };
in
{
  i18n.inputMethod = {
    enable = true;
    type = "fcitx5";
    fcitx5 = {
      fcitx5-with-addons = pkgs.qt6Packages.fcitx5-with-addons.override { withConfigtool = false; };
      addons = [ pkgs.fcitx5-mozc ];
      waylandFrontend = true;
      systemd.enable = false;
      themes.kingdom-hearts.theme = {
        Metadata = { Name = "Kingdom Hearts"; Version = 1; ScaleWithDPI = "True"; };
        InputPanel = {
          NormalColor = khPalette.textPrimary;
          CandidateLabelColor = khPalette.accentInfo;
          HighlightColor = khPalette.surface0;
          HighlightBackgroundColor = khPalette.accentGold;
          HighlightCandidateColor = khPalette.surface0;
          HighlightCandidateLabelColor = khPalette.surface0;
          FullWidthHighlight = "True";
        };
        "InputPanel/Background" = {
          Color = khPalette.surface1;
          BorderColor = khPalette.accentGold;
          BorderWidth = 2;
        };
        "InputPanel/Background/Margin" = { Left = 2; Right = 2; Top = 2; Bottom = 2; };
        "InputPanel/Highlight".Color = khPalette.accentGold;
        "InputPanel/Highlight/Margin" = { Left = 6; Right = 6; Top = 4; Bottom = 4; };
        "InputPanel/ContentMargin" = { Left = 3; Right = 3; Top = 3; Bottom = 3; };
        "InputPanel/TextMargin" = { Left = 8; Right = 8; Top = 5; Bottom = 5; };
      };
      settings = {
        addons.classicui.globalSection = {
          Theme = "kingdom-hearts";
          DarkTheme = "kingdom-hearts";
          Font = "${khPalette.fontUi},Datascape JP 11";
        };
        globalOptions = {
          Behavior = {
            ShareInputState = "All";
            ActiveByDefault = false;
            ShowInputMethodInformation = true;
            PreloadInputMethod = false;
          };
          "Behavior/DisabledAddons" = { "0" = "xcb"; "1" = "clipboard"; };
          "Hotkey/TriggerKeys" = { };
          "Hotkey/AltTriggerKeys" = { };
          "Hotkey/EnumerateGroupForwardKeys" = { };
          "Hotkey/EnumerateGroupBackwardKeys" = { };
        };
        inputMethod = {
          "Groups/0" = { Name = "Default"; "Default Layout" = "us"; DefaultIM = "mozc"; };
          "Groups/0/Items/0".Name = "keyboard-us";
          "Groups/0/Items/1".Name = "mozc";
          GroupOrder."0" = "Default";
        };
      };
    };
  };
  xdg.configFile."autostart/org.fcitx.Fcitx5.desktop".text = ''
    [Desktop Entry]
    Type=Application
    Name=Fcitx 5
    Hidden=true
  '';
  xdg.dataFile."dbus-1/services/org.fcitx.Fcitx5.service" = lib.mkIf (!systemFcitx) {
    source = "${config.i18n.inputMethod.package}/share/dbus-1/services/org.fcitx.Fcitx5.service";
  };
  home.extraProfileCommands = lib.mkIf systemFcitx ''
    (
      shopt -s dotglob nullglob
      service=share/dbus-1/services/org.fcitx.Fcitx5.service
      source=$(realpath "${config.i18n.inputMethod.package}/$service")
      if [[ -e $out/$service && $(realpath "$out/$service") == "$source" ]]; then
        current=$out
        for part in share dbus-1 services; do
          current="$current/$part"
          if [[ -L $current ]]; then
            target=$(realpath "$current")
            rm "$current"
            mkdir "$current"
            for item in "$target"/*; do
              ln -s "$item" "$current/''${item##*/}"
            done
          fi
        done
        if [[ -L $out/$service ]]; then
          rm "$out/$service"
        fi
      fi
    )
  '';

  home.packages = [ command ];
  home.activation.workstationLanguage = lib.hm.dag.entryAfter [ "writeBoundary" ] ''
    run ${lib.getExe command} refresh > /dev/null
  '';
}
