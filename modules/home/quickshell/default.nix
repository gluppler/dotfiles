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
    xdg.configFile."quickshell/shell.qml".source = ../../../config/quickshell/shell.qml;
    xdg.configFile."quickshell/TargetModel.qml".source = ../../../config/quickshell/TargetModel.qml;
    xdg.configFile."quickshell/CommandMenu.qml".source = ../../../config/quickshell/CommandMenu.qml;
    xdg.configFile."quickshell/HudGauges.qml".source = ../../../config/quickshell/HudGauges.qml;
    xdg.configFile."quickshell/PauseMenu.qml".source = ../../../config/quickshell/PauseMenu.qml;
    xdg.configFile."quickshell/Notifications.qml".source = ../../../config/quickshell/Notifications.qml;
    xdg.configFile."quickshell/SoundCue.qml".source = ../../../config/quickshell/SoundCue.qml;
    xdg.configFile."quickshell/SituationCommand.qml".source = ../../../config/quickshell/SituationCommand.qml;
  };
}
