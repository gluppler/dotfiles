{ config, lib, pkgs, inputs, khPalette, osConfig ? {}, ... }:

let
  nativeEnabled = (osConfig.system or {}).ultraLowRam.disableResidentQtShell or false;
  quickshellPkg = pkgs.quickshell or inputs.quickshell.packages.${pkgs.stdenv.hostPlatform.system}.default;
in
lib.mkIf (!nativeEnabled) {
  home.packages = [ quickshellPkg ];

  xdg.configFile."quickshell/palette.json".text = builtins.toJSON khPalette;
  xdg.configFile."quickshell/shell.qml".source = ./shell.qml;
  xdg.configFile."quickshell/TargetModel.qml".source = ./TargetModel.qml;
  xdg.configFile."quickshell/CommandMenu.qml".source = ./CommandMenu.qml;
  xdg.configFile."quickshell/HudGauges.qml".source = ./HudGauges.qml;
  xdg.configFile."quickshell/PauseMenu.qml".source = ./PauseMenu.qml;
  xdg.configFile."quickshell/Notifications.qml".source = ./Notifications.qml;
  xdg.configFile."quickshell/SoundCue.qml".source = ./SoundCue.qml;
  xdg.configFile."quickshell/SituationCommand.qml".source = ./SituationCommand.qml;
}
