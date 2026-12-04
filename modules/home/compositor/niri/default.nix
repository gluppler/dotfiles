{ pkgs, khPalette, ... }:

{
  home.packages = [ pkgs.niri ];

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  xdg.configFile."niri/config.kdl".text = ''
    prefer-no-csd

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
        active-gradient from="${khPalette.accentGold}" to="${khPalette.accentInfo}" angle=45
        inactive-color "${khPalette.border}"
      }
      shadow {
        on
        softness 16
        spread 2
        offset x=0 y=4
        color "${khPalette.surface0}99"
      }
    }

    window-rule {
      geometry-corner-radius ${toString khPalette.radius}
      clip-to-geometry true
    }

    animations {
      slowdown 0.85
    }

    spawn-at-startup "quickshell"

    binds {
      Mod+Return { spawn "foot"; }
      Mod+Space { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+D { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+Escape { spawn "quickshell" "ipc" "call" "pauseMenu" "toggle"; }
      Mod+T { spawn "quickshell" "ipc" "call" "lockOn" "cycle"; }
      Mod+W { toggle-overview; }
      Mod+Left { focus-column-left; }
      Mod+Right { focus-column-right; }
      Mod+H { focus-column-left; }
      Mod+L { focus-column-right; }
      Mod+1 { focus-workspace 1; }
      Mod+2 { focus-workspace 2; }
      Mod+3 { focus-workspace 3; }
      Mod+4 { focus-workspace 4; }
      Mod+5 { focus-workspace 5; }
      Mod+6 { focus-workspace 6; }
      Mod+7 { focus-workspace 7; }
      Mod+8 { focus-workspace 8; }
      Mod+9 { focus-workspace 9; }
      Mod+Q { close-window; }
    }
  '';
}
