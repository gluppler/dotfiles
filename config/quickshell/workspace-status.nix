{ pkgs, ... }:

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
  xdg.configFile."quickshell/DashboardState.qml".source = ./DashboardState.qml;
  xdg.configFile."quickshell/WorkspaceMetrics.qml".source = ./WorkspaceMetrics.qml;
  xdg.configFile."quickshell/WorkspaceReadings.js".source = ./WorkspaceReadings.js;
  xdg.configFile."quickshell/WorkspaceStatus.qml".source = ./WorkspaceStatus.qml;
  xdg.configFile."quickshell/WorldTravel.qml".source = ./WorldTravel.qml;
}
