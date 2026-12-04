{ config, lib, pkgs, inputs, khPalette, ... }:

let
  niriPkg = inputs.niri.packages.${pkgs.stdenv.hostPlatform.system}.niri-stable or pkgs.niri;
in
{
  home.packages = [ niriPkg ];

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  xdg.configFile."niri/config.kdl".text = ''
    input {
      keyboard {
        xkb {
          layout "us"
        }
      }
    }

    layout {
      gaps ${toString khPalette.spacing}
      focus-ring {
        width ${toString khPalette.borderWidth}
        active-color "${khPalette.accentGold}"
        inactive-color "${khPalette.border}"
      }
    }

    spawn-at-startup "quickshell"

    binds {
      Mod+Return { spawn "foot"; }
      Mod+D { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+Left { focus-column-left; }
      Mod+Right { focus-column-right; }
      Mod+1 { focus-workspace 1; }
      Mod+2 { focus-workspace 2; }
      Mod+3 { focus-workspace 3; }
      Mod+4 { focus-workspace 4; }
      Mod+Q { close-window; }
    }
  '';
}
