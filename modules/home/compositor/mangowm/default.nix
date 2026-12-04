{ config, lib, pkgs, inputs, khPalette, ... }:

let
  mangowmPkg = inputs.mangowm.packages.${pkgs.stdenv.hostPlatform.system}.default or pkgs.mangowc;
in
{
  home.packages = [ mangowmPkg ];

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  xdg.configFile."mango/config.conf".text = ''
    gap_inner_horizontal=${toString khPalette.spacing}
    gap_inner_vertical=${toString khPalette.spacing}
    gap_outer_horizontal=${toString khPalette.spacing}
    gap_outer_vertical=${toString khPalette.spacing}
    border_px=${toString khPalette.borderWidth}
    focus_color=0x${lib.removePrefix "#" khPalette.accentGold}ff
    border_color=0x${lib.removePrefix "#" khPalette.border}ff
    xkb_rules_layout=us
    exec_once=quickshell
    bind=SUPER,Return,spawn,foot
    bind=SUPER,d,spawn,quickshell ipc call commandMenu toggle
    bind=SUPER,Left,focusdir,left
    bind=SUPER,Right,focusdir,right
    bind=SUPER,q,killclient,
    bind=SUPER,1,view,1
    bind=SUPER,2,view,2
    bind=SUPER,3,view,3
    bind=SUPER,4,view,4
  '';
}
