{ lib, pkgs, ... }:

let
  networkStatus = pkgs.runCommandCC "workstation-network-status" { } ''
    mkdir -p "$out/bin"
    cc -B${pkgs.llvmPackages.bintools}/bin/ -std=c11 -Os -Wall -Wextra -Werror -s \
      ${./network-status.c} -o "$out/bin/workstation-network-status"
    test "$(wc -c < "$out/bin/workstation-network-status")" -le 65536
  '';
in
{
  home.packages = [ networkStatus ];
  xdg.configFile = lib.genAttrs' [
    ./DashboardState.qml ./WorkspaceMetrics.qml ./WorkspaceReadings.js ./spectrum.conf
  ] (source: lib.nameValuePair "quickshell/${builtins.baseNameOf source}" { inherit source; }) // {
    "quickshell/AudioSpectrum.qml".source = pkgs.replaceVars ./AudioSpectrum.qml {
      cava = lib.getExe pkgs.cava;
      spectrumConfig = ./spectrum.conf;
    };
  };
}
