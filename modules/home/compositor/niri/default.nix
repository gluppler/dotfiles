{ config, lib, pkgs, khPalette, ... }:

let
  wpctl = "${pkgs.wireplumber}/bin/wpctl";
  backlight = lib.getExe pkgs.brightnessctl;
  wallpaper = pkgs.callPackage ../../../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  lockHex = lib.removePrefix "#";
  lockSession = "${pkgs.systemd}/bin/systemctl --user start swaylock.service";
in

{
  home.packages = with pkgs; [ brightnessctl wl-clipboard grim slurp ];

  systemd.user.services.polkit-agent = {
    Unit = {
      Description = "Graphical PolicyKit authentication agent";
      PartOf = [ "graphical-session.target" ];
      After = [ "graphical-session.target" ];
    };
    Service = {
      ExecStart = "${pkgs.lxqt.lxqt-policykit}/bin/lxqt-policykit-agent";
      Environment = [
        "QT_QPA_PLATFORM=wayland"
        "QT_QPA_PLATFORMTHEME=generic"
      ];
      Restart = "on-failure";
      RestartSec = 1;
    };
    Install.WantedBy = [ "graphical-session.target" ];
  };

  programs.swaylock = {
    enable = true;
    settings = {
      image = toString wallpaper;
      scaling = "fill";
      color = lockHex khPalette.surface0;
      font = khPalette.fontMenu;
      "inside-color" = lockHex khPalette.surface1;
      "ring-color" = lockHex khPalette.accentGold;
      "ring-ver-color" = lockHex khPalette.accentInfo;
      "ring-wrong-color" = lockHex khPalette.stateDanger;
      "key-hl-color" = lockHex khPalette.gaugeHpEmerald;
      "text-color" = lockHex khPalette.textPrimary;
      "indicator-caps-lock" = true;
    };
  };

  services.swayidle = {
    enable = true;
    systemdTargets = [ "graphical-session.target" ];
    events = {
      before-sleep = lockSession;
      lock = lockSession;
    };
    timeouts = [
      {
        timeout = 300;
        command = lockSession;
      }
    ];
  };

  systemd.user.services.swaylock = {
    Unit = {
      Description = "Lock the Niri session";
      Requisite = [ "graphical-session.target" ];
      After = [ "graphical-session.target" ];
      PartOf = [ "graphical-session.target" ];
    };
    Service = {
      Type = "forking";
      ExitType = "cgroup";
      GuessMainPID = false;
      ExecStart = "${lib.getExe pkgs.swaylock} --daemonize";
      TimeoutStartSec = 4;
    };
  };

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  xdg.configFile."niri/config.kdl".text = ''
    include optional=true ${builtins.toJSON (config.xdg.configHome + "/niri/outputs.kdl")}

    prefer-no-csd

    hotkey-overlay {
      skip-at-startup
    }

    cursor {
      xcursor-theme ${builtins.toJSON config.home.pointerCursor.name}
      xcursor-size ${toString config.home.pointerCursor.size}
    }

    xwayland-satellite {
      path "${lib.getExe pkgs.xwayland-satellite}"
    }

    input {
      keyboard {
        xkb {
          layout "us"
        }
      }
    }

    layout {
      background-color "transparent"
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

    overview {
      backdrop-color "${khPalette.surface0}"
    }

    layer-rule {
      match namespace="^workstation-wallpaper$"
      place-within-backdrop true
    }

    window-rule {
      geometry-corner-radius ${toString khPalette.radius}
      clip-to-geometry true
    }

    window-rule {
      match app-id="^foot$"
      draw-border-with-background false
      background-effect {
        xray true
        blur false
        noise 0.08
      }
    }

    animations {
      slowdown 0.85
    }

    spawn-at-startup "env" "QT_QPA_PLATFORMTHEME=generic" "quickshell"

    binds {
      XF86AudioRaiseVolume allow-when-locked=true { spawn "${wpctl}" "set-volume" "-l" "1.0" "@DEFAULT_AUDIO_SINK@" "5%+"; }
      XF86AudioLowerVolume allow-when-locked=true { spawn "${wpctl}" "set-volume" "@DEFAULT_AUDIO_SINK@" "5%-"; }
      XF86AudioMute allow-when-locked=true { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"; }
      XF86AudioMicMute allow-when-locked=true { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SOURCE@" "toggle"; }
      XF86MonBrightnessUp allow-when-locked=true { spawn "${backlight}" "--class=backlight" "set" "+5%"; }
      XF86MonBrightnessDown allow-when-locked=true { spawn "${backlight}" "--class=backlight" "set" "5%-"; }

      Print { screenshot; }
      Ctrl+Print { screenshot-screen; }
      Alt+Print { screenshot-window; }
      Mod+Print { spawn-sh "region=$(${lib.getExe pkgs.slurp}) && ${lib.getExe pkgs.grim} -g \"$region\""; }

      Mod+Return { spawn "foot"; }
      Mod+Alt+Space repeat=false { spawn "quickshell" "ipc" "call" "shortcutMenu" "toggle"; }
      Mod+Alt+1 repeat=false { spawn "foot"; }
      Mod+Alt+2 repeat=false { spawn "foot" "-e" "yazi"; }
      Mod+Alt+3 repeat=false { spawn "librewolf"; }
      Mod+Alt+4 repeat=false { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"; }
      Mod+Alt+E repeat=false { spawn "foot" "-e" "nvim"; }
      Mod+Alt+T repeat=false { spawn "foot" "-e" "tmux" "new-session" "-A" "-s" "workstation"; }
      Mod+Alt+A repeat=false { spawn "foot" "--hold" "-e" "${wpctl}" "status"; }
      Mod+Alt+Minus { spawn "${wpctl}" "set-volume" "@DEFAULT_AUDIO_SINK@" "5%-"; }
      Mod+Alt+Equal { spawn "${wpctl}" "set-volume" "-l" "1.0" "@DEFAULT_AUDIO_SINK@" "5%+"; }
      Mod+Alt+M repeat=false { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SOURCE@" "toggle"; }
      Mod+Alt+B repeat=false { spawn "foot" "--hold" "-e" "${lib.getExe' pkgs.bluez "bluetoothctl"}"; }
      Mod+Alt+W repeat=false { spawn "foot" "--hold" "-e" "${lib.getExe' pkgs.iwd "iwctl"}"; }
      Mod+Alt+V repeat=false { spawn "foot" "--hold" "-e" "vpn-switch" "menu"; }
      Mod+Alt+L repeat=false { spawn-sh "${lockSession}"; }
      Mod+Alt+U repeat=false { spawn "foot" "--hold" "-e" "kh-boot-usb"; }
      Mod+Alt+Left { focus-monitor-left; }
      Mod+Alt+Right { focus-monitor-right; }
      Mod+Space { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+Alt+I repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "refresh"; }
      Mod+D { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+Escape { spawn "quickshell" "ipc" "call" "pauseMenu" "toggle"; }
      Mod+S repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "savePoint"; }
      Mod+N { spawn "quickshell" "ipc" "call" "notifications" "toggle"; }
      Mod+R { spawn "quickshell" "ipc" "call" "situation" "trigger"; }
      Mod+Shift+R { spawn "quickshell" "ipc" "call" "situation" "dismiss"; }
      Mod+Shift+N { spawn "quickshell" "ipc" "call" "dnd" "toggle"; }
      Mod+Shift+F { spawn "quickshell" "ipc" "call" "driveForm" "cycle"; }
      Mod+T repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "toggle"; }
      Mod+bracketright repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "cycle"; }
      Mod+bracketleft repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "previous"; }
      Mod+W { toggle-overview; }
      Mod+Left { focus-column-left; }
      Mod+Right { focus-column-right; }
      Mod+Up { focus-window-or-workspace-up; }
      Mod+Down { focus-window-or-workspace-down; }
      Mod+Ctrl+Up { focus-workspace-up; }
      Mod+Ctrl+Down { focus-workspace-down; }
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
