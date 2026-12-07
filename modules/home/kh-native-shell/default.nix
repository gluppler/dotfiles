{ config, lib, pkgs, khPalette, osConfig ? {}, ... }:

let
  nativeEnabled = (osConfig.system or {}).ultraLowRam.disableResidentQtShell or false;
  khNativeShell = pkgs.callPackage ../../../pkgs/kh-native-shell { };
in
lib.mkIf nativeEnabled {
  home.packages = [ khNativeShell ];
  xdg.configFile."kh-shell/palette.json".text = builtins.toJSON khPalette;
}
