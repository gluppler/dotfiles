{ config, lib, pkgs, inputs, khPalette, ... }:

let
  mangowmPkg = inputs.mangowm.packages.${pkgs.stdenv.hostPlatform.system}.default or pkgs.mangowc;
in
{
  home.packages = [ mangowmPkg ];

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  xdg.configFile."mango/config.conf".text = ''
    gappih=${toString khPalette.spacing}
    gappiv=${toString khPalette.spacing}
    gappoh=${toString khPalette.spacing}
    gappov=${toString khPalette.spacing}
    borderpx=${toString khPalette.borderWidth}
    focuscolor=0x${lib.removePrefix "#" khPalette.accentGold}ff
    bordercolor=0x${lib.removePrefix "#" khPalette.border}ff
    xkb_rules_layout=us
    exec-once=quickshell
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
