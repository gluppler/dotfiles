{ config, lib, pkgs, inputs, khPalette, osConfig ? {}, ... }:

let
  nativeEnabled = (osConfig.system or {}).ultraLowRam.disableResidentQtShell or false;
  quickshellPkg = pkgs.quickshell or inputs.quickshell.packages.${pkgs.stdenv.hostPlatform.system}.default;
  cfg = config.workstation.quickshell;
in
{
  options.workstation.quickshell.reducedMotion = lib.mkOption {
    type = lib.types.bool;
    default = false;
    description = "Start the shell with reduced motion: no travel, colour and state changes kept. Toggle at runtime with `qs ipc call motion toggle` or the Pause Menu.";
  };

  config = lib.mkIf (!nativeEnabled) {
    home.packages = [ quickshellPkg ];

    xdg.configFile."quickshell/palette.json".text = builtins.toJSON (khPalette // { inherit (cfg) reducedMotion; });
    xdg.configFile."quickshell/shell.qml".source = ./shell.qml;
    xdg.configFile."quickshell/TargetModel.qml".source = ./TargetModel.qml;
    xdg.configFile."quickshell/CommandMenu.qml".source = ./CommandMenu.qml;
    xdg.configFile."quickshell/HudGauges.qml".source = ./HudGauges.qml;
    xdg.configFile."quickshell/PauseMenu.qml".source = ./PauseMenu.qml;
    xdg.configFile."quickshell/Notifications.qml".source = ./Notifications.qml;
    xdg.configFile."quickshell/SoundCue.qml".source = ./SoundCue.qml;
    xdg.configFile."quickshell/SituationCommand.qml".source = ./SituationCommand.qml;
  };
}
