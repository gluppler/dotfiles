{ config, lib, pkgs, osConfig, khPalette, ... }:

let
  say = import ../language/text.nix osConfig.workstation.language;
  wpctl = "${pkgs.wireplumber}/bin/wpctl";
  micMute = ''"${pkgs.coreutils}/bin/timeout" "5" "${pkgs.wireplumber}/bin/wpexec" "${./mic-mute.lua}"'';
  backlight = lib.getExe pkgs.brightnessctl;
  outputLayout = config.xdg.configHome + "/niri/outputs.kdl";
  picker = config.xdg.configFile."xdg-desktop-portal-wlr/picker.ini".source;
  wallpaper = pkgs.callPackage ../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  wallpapers = pkgs.callPackage ../../theme/kingdom-hearts/wallpapers.nix { };
  lockKeys = [ "boxart" ] ++ lib.concatMap (design: [
    "${design.key}-style" "${design.key}-rando"
  ]) wallpapers.designs;
  lockBackdrops = pkgs.callPackage ../../theme/kingdom-hearts/lock-backdrop.nix {
    inherit khPalette wallpaper;
  };
  lockConfig = pkgs.runCommand "kh-swaylock-session.conf" { } ''
    sed '/^image=/d' ${config.xdg.configFile."swaylock/config".source} > "$out"
    test -s "$out"
  '';
  lockScreen = pkgs.writeShellScript "kh-swaylock" ''
    state="''${XDG_STATE_HOME:-$HOME/.local/state}/workstation"
    read_choice() {
      choice=
      if [[ -f "$state/$1" ]]; then
        if IFS=$' \t\r\n' read -r -d "" -n 40 choice < "$state/$1"; then choice=; fi
      fi
    }
    read_choice language
    case "$choice" in
      en) art=${lockBackdrops.en} ;;
      ja) art=${lockBackdrops.ja} ;;
      *) art=${lockBackdrops.${osConfig.workstation.language}} ;;
    esac
    read_choice lock-wallpaper
    effects=()
    case "$choice" in
      ${lib.concatStringsSep "|" lockKeys})
        export GLIBC_TUNABLES="''${GLIBC_TUNABLES:+$GLIBC_TUNABLES:}glibc.malloc.mmap_threshold=131072"
        export OMP_NUM_THREADS=2 OMP_WAIT_POLICY=PASSIVE
        image=${wallpapers}/$choice.jpg
        if ! ${lib.getExe' pkgs.coreutils "timeout"} 0.15 ${lib.getExe pkgs.niri} msg --json outputs |
            ${lib.getExe pkgs.jq} -e 'any(.[] | select(.current_mode != null) | .modes[.current_mode];
              .width > 2560 or .height > 1536)' >/dev/null; then
          effects+=(--effect-compose "0,0;100%x100%;northwest;$image")
          image=${lockBackdrops.en}/canvas.png
        fi
        effects+=(--effect-compose "0,0;100%x100%;northwest;$art/overlay.png")
        ;;
      *) image=$art/title.png ;;
    esac
    exec ${lib.getExe config.programs.swaylock.package} --daemonize --image "$image" \
      --config ${lockConfig} "''${effects[@]}"
  '';
  lockHex = lib.removePrefix "#";
  journal = config.programs.librewolf.profiles.default.settings."browser.startup.homepage";
  lockSession = "${pkgs.systemd}/bin/systemctl --user start swaylock.service";
  keepAwake = pkgs.writeShellScriptBin "workstation-keep-awake" ''
    set -eu
    systemctl=${pkgs.systemd}/bin/systemctl
    notify() { ${lib.getExe pkgs.libnotify} --app-name=Workstation --expire-time=4000 "$1" "$2"; }
    if "$systemctl" --user is-active --quiet workstation-awake.service; then
      "$systemctl" --user stop workstation-awake.service
      notify ${lib.escapeShellArg (say "起動維持 · 切")} ${lib.escapeShellArg (say "5分操作がないと施錠します")}
    else
      "$systemctl" --user start workstation-awake.service
      notify ${lib.escapeShellArg (say "起動維持 · 入")} ${lib.escapeShellArg (say "無操作で施錠しません")}
    fi
  '';
  wifiNow = pkgs.writeShellScriptBin "wifi-now" (
    if osConfig.networking.networkmanager.enable then ''
      ${lib.getExe' pkgs.networkmanager "nmcli"} -t -f ACTIVE,SIGNAL,SECURITY,SSID device wifi list --rescan no \
        | ${lib.getExe pkgs.gawk} -F: '$1 == "yes" {
            ssid = substr($0, length($1 $2 $3) + 4); gsub(/\\:/, ":", ssid)
            bars = $2 >= 75 ? "▂▄▆█" : $2 >= 50 ? "▂▄▆ " : $2 >= 25 ? "▂▄  " : "▂   "
            printf "%s\n%s  %s%%  %s\n", ssid, bars, $2, ($3 == "" ? "open" : $3); found = 1
          } END { if (!found) { print ${lib.escapeShellArg (builtins.toJSON (say "無線未接続"))}; exit 1 } }'
    '' else ''
      ${lib.getExe' pkgs.iwd "iwctl"} station list | ${lib.getExe pkgs.gawk} 'NR > 4 && $2 == "connected" { print $1 }' \
        | while read -r device; do ${lib.getExe' pkgs.iwd "iwctl"} station "$device" show; done | ${lib.getExe pkgs.gawk} '
          /Connected network/ { $1 = $2 = ""; sub(/^ +/, ""); ssid = $0 }
          / RSSI / { rssi = $2 }
          END { if (ssid == "") { print ${lib.escapeShellArg (builtins.toJSON (say "無線未接続"))}; exit 1 } print ssid; print rssi " dBm" }'
    ''
  );
  screenRecord = pkgs.writeShellScriptBin "screen-record" ''
    set -u
    pidfile="''${XDG_RUNTIME_DIR:?}/screen-record.pid"
    notify() { ${lib.getExe pkgs.libnotify} --app-name=Workstation --expire-time=6000 "$@"; }
    recording() { [ -s "$pidfile" ] && kill -0 "$(cat "$pidfile")" 2>/dev/null; }
    case "''${1:-toggle}" in
      status) recording; exit ;;
      stop) recording && kill -INT "$(cat "$pidfile")"; exit 0 ;;
    esac
    if recording; then kill -INT "$(cat "$pidfile")"; exit 0; fi
    args=()
    if [ "''${1:-}" = region ]; then
      geometry=$(${lib.getExe pkgs.slurp}) || exit 0
      args+=(-g "$geometry")
    else
      output=$(niri msg --json focused-output | ${lib.getExe pkgs.jq} -r '.name // empty')
      [ -n "$output" ] && args+=(-o "$output")
    fi
    sink=$(${lib.getExe' pkgs.pulseaudio "pactl"} get-default-sink 2>/dev/null) && args+=(--audio --audio-device "$sink.monitor")
    dir="$HOME/Videos/Recordings"
    mkdir -p "$dir"
    file="$dir/$(date +%Y-%m-%d_%H-%M-%S).mp4"
    ${lib.getExe pkgs.wl-screenrec} --low-power off "''${args[@]}" -f "$file" > "''${XDG_RUNTIME_DIR}/screen-record.log" 2>&1 &
    echo $! > "$pidfile"
    notify ${lib.escapeShellArg (say "録画開始")} ${lib.escapeShellArg (say "Mod+Alt+Rで停止")}
    wait $!
    rm -f "$pidfile"
    if [ -s "$file" ]; then
      notify ${lib.escapeShellArg (say "録画保存")} "$file"
    else
      rm -f "$file"
      notify --urgency=critical ${lib.escapeShellArg (say "録画失敗")} ${lib.escapeShellArg (say "画面を録画できません")}
    fi
  '';
  wifiSetup = pkgs.writeShellScriptBin "wifi-setup" (
    if osConfig.networking.networkmanager.enable
    then "exec ${lib.getExe' pkgs.networkmanager "nmtui"} connect"
    else "exec ${lib.getExe' pkgs.iwd "iwctl"}"
  );
in

{
  home.packages = (with pkgs; [ brightnessctl wl-clipboard grim slurp ]) ++ [ wifiSetup wifiNow keepAwake screenRecord ];

  xdg.configFile."xdg-desktop-portal-wlr/config".text = ''
    [screencast]
    chooser_type=dmenu
    chooser_cmd=${lib.getExe pkgs.fuzzel} --dmenu --config=${picker}
  '';

  xdg.configFile."xdg-desktop-portal-wlr/picker.ini".text = ''
    [main]
    namespace=workstation-share
    layer=overlay
    keyboard-focus=exclusive
    auto-select=no
    icons-enabled=no
    minimal-lines=yes
    lines=8
    width=64
    dpi-aware=no
    font=${khPalette.fontUi}:size=13
    prompt=${builtins.toJSON (say "画面共有  ")}
    placeholder=${say "Enter 決定    Esc 取消"}
    [colors]
    background=${lockHex khPalette.surface1}ff
    text=${lockHex khPalette.textPrimary}ff
    prompt=${lockHex khPalette.accentGold}ff
    input=${lockHex khPalette.textPrimary}ff
    placeholder=${lockHex khPalette.accentInfo}ff
    match=${lockHex khPalette.accentGold}ff
    selection=${lockHex khPalette.accentGold}ff
    selection-text=${lockHex khPalette.surface0}ff
    selection-match=${lockHex khPalette.surface0}ff
    border=${lockHex khPalette.accentGold}ff
  '';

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
    package = pkgs.swaylock-effects.overrideAttrs (old: {
      postPatch = (old.postPatch or "") + ''
        substituteInPlace meson.build --replace-fail \
          "wayland_client = dependency('wayland-client', version: '>=1.20.0')" \
          "wayland_client = [dependency('wayland-client', version: '>=1.20.0'), dependency('wayland-cursor')]"
        substituteInPlace seat.c \
          --replace-fail '#include "seat.h"' '#include "seat.h"
        #include <wayland-cursor.h>' \
          --replace-fail '	wl_pointer_set_cursor(wl_pointer, serial, NULL, 0, 0);
        }' '	struct swaylock_state *state = data;
        	static struct wl_cursor_image *image;
        	static struct wl_surface *glove;
        	if (!glove) {
        		const char *size = getenv("XCURSOR_SIZE");
        		struct wl_cursor_theme *theme = wl_cursor_theme_load(getenv("XCURSOR_THEME"),
        			size && atoi(size) > 0 ? atoi(size) : 24, state->shm);
        		struct wl_cursor *cursor = theme ? wl_cursor_theme_get_cursor(theme, "default") : NULL;
        		if (theme && !cursor) cursor = wl_cursor_theme_get_cursor(theme, "left_ptr");
        		if (cursor) {
        			image = cursor->images[0];
        			glove = wl_compositor_create_surface(state->compositor);
        			wl_surface_attach(glove, wl_cursor_image_get_buffer(image), 0, 0);
        			wl_surface_damage(glove, 0, 0, image->width, image->height);
        			wl_surface_commit(glove);
        		}
        	}
        	if (glove) wl_pointer_set_cursor(wl_pointer, serial, glove, image->hotspot_x, image->hotspot_y);
        	else wl_pointer_set_cursor(wl_pointer, serial, NULL, 0, 0);
        }'
      '';
    });
    settings = {
      image = "${lockBackdrops.${osConfig.workstation.language}}/title.png";
      scaling = "fill";
      color = lockHex khPalette.surface0;
      clock = true;
      timestr = "%H:%M";
      datestr = "%Y.%m.%d";
      font = khPalette.fontData;
      "font-size" = 44;
      indicator = true;
      "indicator-radius" = 116;
      "indicator-thickness" = 7;
      "indicator-caps-lock" = true;
      "indicator-idle-visible" = true;
      "show-failed-attempts" = true;
      "line-uses-ring" = false;
      "inside-color" = "${lockHex khPalette.surface0}dc";
      "inside-ver-color" = "${lockHex khPalette.surface1}e8";
      "inside-wrong-color" = "${lockHex khPalette.surface0}ee";
      "inside-clear-color" = "${lockHex khPalette.surface1}e8";
      "ring-color" = "${lockHex khPalette.accentGold}ff";
      "ring-ver-color" = "${lockHex khPalette.accentInfo}ff";
      "ring-wrong-color" = "${lockHex khPalette.stateDanger}ff";
      "ring-clear-color" = "${lockHex khPalette.accentMutedGold}ff";
      "line-color" = "${lockHex khPalette.border}cc";
      "line-ver-color" = "${lockHex khPalette.accentInfo}cc";
      "line-wrong-color" = "${lockHex khPalette.stateDanger}cc";
      "key-hl-color" = "${lockHex khPalette.gaugeHpEmerald}ff";
      "bs-hl-color" = "${lockHex khPalette.stateDanger}ff";
      "separator-color" = "${lockHex khPalette.surface0}ff";
      "text-color" = "${lockHex khPalette.textPrimary}ff";
      "text-ver-color" = "${lockHex khPalette.accentInfo}ff";
      "text-wrong-color" = "${lockHex khPalette.stateDanger}ff";
      "text-clear-color" = "${lockHex khPalette.accentGold}ff";
      "text-caps-lock-color" = "${lockHex khPalette.accentGold}ff";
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
        command = "${pkgs.systemd}/bin/systemctl --user is-active --quiet workstation-awake.service || ${lockSession}";
      }
    ];
  };

  systemd.user.services.workstation-awake = {
    Unit = {
      Description = "Pause automatic idle locking for this graphical session";
      Requisite = [ "graphical-session.target" ];
      After = [ "graphical-session.target" ];
      PartOf = [ "graphical-session.target" ];
    };
    Service = {
      Type = "oneshot";
      ExecStart = "${pkgs.coreutils}/bin/true";
      RemainAfterExit = true;
    };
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
      Environment = [
        "XCURSOR_THEME=${config.home.pointerCursor.name}"
        "XCURSOR_SIZE=${toString config.home.pointerCursor.size}"
      ];
      ExecStart = "${lockScreen}";
      ExecStartPost = "-${lib.getExe' pkgs.coreutils "install"} -m 0600 -T -- /dev/null %t/workstation-screen-locked";
      ExecStopPost = "-${lib.getExe' pkgs.coreutils "rm"} -f -- %t/workstation-screen-locked";
      TimeoutStartSec = 4;
    };
  };

  xdg.configFile."quickshell/Adapter.qml".source = ./Adapter.qml;

  home.activation.niriLayout = lib.hm.dag.entryAfter [ "linkGeneration" ] ''
    run ${pkgs.coreutils}/bin/cp --update=none --no-target-directory /dev/null ${lib.escapeShellArg outputLayout}
  '';

  xdg.configFile."niri/mic-mute.lua".source = ./mic-mute.lua;
  xdg.configFile."niri/config.kdl".text = ''
    include optional=true ${builtins.toJSON outputLayout}

    prefer-no-csd

    workspace "engineering"
    workspace "research"
    workspace "focus"
    workspace "presentation"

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
      mod-key-nested "Super"
      touchpad { tap; }
      keyboard {
        xkb {
          layout "us"
        }
      }
    }

    layout {
      background-color "transparent"
      gaps ${toString khPalette.spacing}
      center-focused-column "never"
      always-center-single-column
      ${lib.optionalString (pkgs.niri.expandSingleColumn or false) "expand-single-column"}
      default-column-width { proportion 0.5; }
      focus-ring {
        width ${toString khPalette.borderWidth}
        active-color "${khPalette.accentMutedGold}"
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
    }

    animations {
      slowdown 0.85
    }

    spawn-at-startup "env" "QT_QPA_PLATFORMTHEME=generic" "quickshell"

    binds {
      XF86AudioRaiseVolume allow-when-locked=true { spawn "${wpctl}" "set-volume" "-l" "1.0" "@DEFAULT_AUDIO_SINK@" "5%+"; }
      XF86AudioLowerVolume allow-when-locked=true { spawn "${wpctl}" "set-volume" "@DEFAULT_AUDIO_SINK@" "5%-"; }
      XF86AudioMute allow-when-locked=true repeat=false { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"; }
      XF86AudioMicMute allow-when-locked=true repeat=false { spawn ${micMute}; }
      XF86AudioPlay repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "toggle"; }
      XF86AudioPrev repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "previous"; }
      XF86AudioNext repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "next"; }
      XF86MonBrightnessUp allow-when-locked=true { spawn "${backlight}" "--class=backlight" "set" "+5%"; }
      XF86MonBrightnessDown allow-when-locked=true { spawn "${backlight}" "--class=backlight" "set" "5%-"; }

      Print repeat=false { screenshot; }
      Ctrl+Print repeat=false { screenshot-screen; }
      Alt+Print repeat=false { screenshot-window; }
      Mod+Shift+S repeat=false { screenshot; }
      Mod+Ctrl+S repeat=false { screenshot-screen; }
      Mod+Alt+S repeat=false { screenshot-window; }
      Mod+Print repeat=false { spawn-sh "region=$(${lib.getExe pkgs.slurp}) && ${lib.getExe pkgs.grim} -g \"$region\""; }

      Mod+Return repeat=false { spawn "foot"; }
      Mod+Alt+Space repeat=false { spawn "quickshell" "ipc" "call" "shortcutMenu" "toggle"; }
      Mod+Alt+1 repeat=false { spawn "foot"; }
      Mod+Alt+2 repeat=false { spawn "foot" "-e" "yazi"; }
      Mod+Alt+3 repeat=false { spawn "librewolf"; }
      Mod+J repeat=false { spawn "librewolf" ${builtins.toJSON journal}; }
      Mod+Alt+4 repeat=false { spawn "${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"; }
      Mod+Alt+E repeat=false { spawn "foot" "-e" "nvim"; }
      Mod+Alt+T repeat=false { spawn "foot" "-e" "tmux" "new-session" "-A" "-s" "workstation"; }
      Mod+Alt+A repeat=false { spawn "foot" "--hold" "-e" "${wpctl}" "status"; }
      Mod+Alt+Minus { spawn "${wpctl}" "set-volume" "@DEFAULT_AUDIO_SINK@" "5%-"; }
      Mod+Alt+Equal { spawn "${wpctl}" "set-volume" "-l" "1.0" "@DEFAULT_AUDIO_SINK@" "5%+"; }
      Mod+Alt+M repeat=false { spawn ${micMute}; }
      Mod+Alt+P repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "toggle"; }
      Mod+Alt+bracketleft repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "previous"; }
      Mod+Alt+bracketright repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "next"; }
      Mod+Alt+B repeat=false { spawn "foot" "--hold" "-e" "${lib.getExe' pkgs.bluez "bluetoothctl"}"; }
      Mod+Alt+W repeat=false { spawn "foot" "-e" "${lib.getExe wifiSetup}"; }
      Mod+Alt+V repeat=false { spawn "foot" "--hold" "-e" "vpn-switch" "menu"; }
      Mod+Alt+L allow-inhibiting=false repeat=false { spawn-sh "${lockSession}"; }
      Mod+Alt+U repeat=false { spawn "foot" "--hold" "-e" "kh-boot-usb"; }
      Mod+Alt+K repeat=false { spawn "keepassxc"; }
      Mod+Alt+Left { focus-monitor-left; }
      Mod+Alt+Right { focus-monitor-right; }
      Mod+Alt+Up { focus-monitor-up; }
      Mod+Alt+Down { focus-monitor-down; }
      Mod+Alt+Shift+Left { move-window-to-monitor-left; }
      Mod+Alt+Shift+Right { move-window-to-monitor-right; }
      Mod+Alt+Shift+Up { move-window-to-monitor-up; }
      Mod+Alt+Shift+Down { move-window-to-monitor-down; }
      Mod+Ctrl+Alt+Left { move-workspace-to-monitor-left; }
      Mod+Ctrl+Alt+Right { move-workspace-to-monitor-right; }
      Mod+Ctrl+Alt+Up { move-workspace-to-monitor-up; }
      Mod+Ctrl+Alt+Down { move-workspace-to-monitor-down; }
      Alt+Shift+Space repeat=false { spawn "${config.i18n.inputMethod.package}/bin/fcitx5-remote" "-t"; }
      Mod+Space repeat=false { spawn "quickshell" "ipc" "call" "commandMenu" "toggle"; }
      Mod+F6 repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "navigate"; }
      Mod+Shift+C repeat=false { spawn "quickshell" "ipc" "call" "calendar" "toggle"; }
      Mod+I repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "dashboard"; }
      Mod+Shift+I repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "settings"; }
      Mod+Alt+I repeat=false { spawn "quickshell" "ipc" "call" "workspaceStatus" "refresh"; }
      Mod+Alt+C repeat=false { spawn "${lib.getExe keepAwake}"; }
      Mod+Alt+R repeat=false { spawn "${lib.getExe screenRecord}"; }
      Mod+Alt+Shift+R repeat=false { spawn "${lib.getExe screenRecord}" "region"; }
      Mod+D repeat=false { spawn "quickshell" "ipc" "call" "driveForm" "open"; }
      Mod+Shift+D repeat=false { spawn "quickshell" "ipc" "call" "driveForm" "reset"; }
      Mod+Escape repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "toggle"; }
      Mod+Shift+Escape repeat=false { toggle-keyboard-shortcuts-inhibit; }
      Mod+F1 repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "keyMap"; }
      Mod+S repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "savePoint"; }
      Mod+N repeat=false { spawn "quickshell" "ipc" "call" "notifications" "toggle"; }
      Mod+R repeat=false { spawn "quickshell" "ipc" "call" "situation" "trigger"; }
      Mod+Shift+R repeat=false { spawn "quickshell" "ipc" "call" "situation" "dismiss"; }
      Mod+Shift+N repeat=false { spawn "quickshell" "ipc" "call" "dnd" "toggle"; }
      Mod+Shift+F repeat=false { spawn "quickshell" "ipc" "call" "driveForm" "cycle"; }
      Mod+Shift+T repeat=false { spawn "quickshell" "ipc" "call" "shotlock" "toggle"; }
      Mod+T repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "toggle"; }
      Mod+bracketright repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "cycle"; }
      Mod+bracketleft repeat=false { spawn "quickshell" "ipc" "call" "lockOn" "previous"; }
      Mod+W repeat=false { toggle-overview; }
      Mod+Shift+W repeat=false { spawn "quickshell" "ipc" "call" "worldTravel" "toggle"; }
      Mod+Left { focus-column-left; }
      Mod+Right { focus-column-right; }
      Mod+Up { focus-window-or-workspace-up; }
      Mod+Down { focus-window-or-workspace-down; }
      Mod+Ctrl+Up { focus-workspace-up; }
      Mod+Ctrl+Down { focus-workspace-down; }
      Mod+Ctrl+Shift+Up { move-window-to-workspace-up; }
      Mod+Ctrl+Shift+Down { move-window-to-workspace-down; }
      Mod+H { focus-column-left; }
      Mod+L { focus-column-right; }
      Mod+Shift+Left { move-column-left; }
      Mod+Shift+Right { move-column-right; }
      Mod+Shift+Up { move-window-up; }
      Mod+Shift+Down { move-window-down; }
      Mod+Shift+bracketleft repeat=false { consume-or-expel-window-left; }
      Mod+Shift+bracketright repeat=false { consume-or-expel-window-right; }
      Mod+equal repeat=false { switch-preset-column-width; }
      Mod+Shift+equal repeat=false { switch-preset-column-width-back; }
      Mod+Ctrl+Minus repeat=false { set-column-width "-10%"; }
      Mod+Ctrl+Equal repeat=false { set-column-width "+10%"; }
      Mod+Ctrl+Shift+Minus repeat=false { set-window-height "-10%"; }
      Mod+Ctrl+Shift+Equal repeat=false { set-window-height "+10%"; }
      Mod+F repeat=false { maximize-column; }
      Mod+C repeat=false { center-column; }
      Mod+V repeat=false { toggle-window-floating; }
      Mod+Shift+V repeat=false { switch-focus-between-floating-and-tiling; }
      Mod+Home { focus-column-first; }
      Mod+End { focus-column-last; }
      Mod+Ctrl+F repeat=false { fullscreen-window; }
      Mod+WheelScrollLeft { focus-column-left; }
      Mod+WheelScrollRight { focus-column-right; }
      Mod+Shift+WheelScrollUp { focus-column-left; }
      Mod+Shift+WheelScrollDown { focus-column-right; }
      Mod+WheelScrollUp cooldown-ms=150 { focus-workspace-up; }
      Mod+WheelScrollDown cooldown-ms=150 { focus-workspace-down; }
      Mod+1 { focus-workspace 1; }
      Mod+2 { focus-workspace 2; }
      Mod+3 { focus-workspace 3; }
      Mod+4 { focus-workspace 4; }
      Mod+5 { focus-workspace 5; }
      Mod+6 { focus-workspace 6; }
      Mod+7 { focus-workspace 7; }
      Mod+8 { focus-workspace 8; }
      Mod+9 { focus-workspace 9; }
      Mod+Shift+1 { move-column-to-workspace 1; }
      Mod+Shift+2 { move-column-to-workspace 2; }
      Mod+Shift+3 { move-column-to-workspace 3; }
      Mod+Shift+4 { move-column-to-workspace 4; }
      Mod+Shift+5 { move-column-to-workspace 5; }
      Mod+Shift+6 { move-column-to-workspace 6; }
      Mod+Shift+7 { move-column-to-workspace 7; }
      Mod+Shift+8 { move-column-to-workspace 8; }
      Mod+Shift+9 { move-column-to-workspace 9; }
      Mod+Q repeat=false { close-window; }
    }
  '';
}
