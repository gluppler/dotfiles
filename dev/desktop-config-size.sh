set -euo pipefail
cd "$1"
home_files=$2
journal=$3
settings=$4
cursor_index="$home_files/.local/share/icons/default/index.theme"
export LC_ALL=C

modules=(home-quickshell kh-launcher workspace-calendar wallpaper-gallery quickshell-shotlock quickshell-pause quickshell-notifications quickshell-workspace-chrome quickshell-workspace-metrics compositor-niri
  home-shell home-neovim home-kh-theme home-kh-assets librewolf-journal desktop-language)
niri_units=(systemd/user/{polkit-agent,swayidle,swaylock,workstation-awake}.service)
rendering=fontconfig/conf.d/10-hm-rendering.conf
fcitx_service="$home_files/.local/share/dbus-1/services/org.fcitx.Fcitx5.service"
optional=()
if [[ -e "$rendering" || -L "$rendering" ]]; then optional+=("home-shell:$rendering"); fi
if [[ -e "$fcitx_service" || -L "$fcitx_service" ]]; then optional+=("desktop-language:$fcitx_service"); fi
declare -A owners totals
for entry in \
  kh-launcher:quickshell/CommandMenu.qml \
  workspace-calendar:quickshell/WorkspaceCalendar.qml \
  wallpaper-gallery:quickshell/Wallpaper{Picker,State,View}.qml \
  kh-launcher:"$settings/bin/kh-packages" \
  kh-launcher:"$settings/bin/kh-workstation-update" \
  home-quickshell:quickshell/{SituationCommand,SoundCue,TargetModel,shell}.qml \
  home-quickshell:quickshell/palette.json \
  home-quickshell:"$settings/bin/workstation-refresh-quickshell" \
  desktop-language:quickshell/{Lang.qml,strings-en.json} \
  desktop-language:fcitx5/{config,profile,conf/classicui.conf} \
  desktop-language:"$home_files/.local/share/fcitx5/themes/kingdom-hearts/theme.conf" \
  desktop-language:autostart/org.fcitx.Fcitx5.desktop \
  desktop-language:"$settings/bin/workstation-language" \
  quickshell-shotlock:quickshell/Shotlock.qml \
  quickshell-pause:quickshell/PauseMenu.qml \
  quickshell-notifications:quickshell/Notifications.qml \
  quickshell-workspace-chrome:quickshell/{HudGauges,PillInput,PlaybackArt,WorkspaceBar,WorkspaceStatus,WorldTravel}.qml \
  quickshell-workspace-metrics:quickshell/{AudioSpectrum,DashboardState,WorkspaceMetrics}.qml \
  quickshell-workspace-metrics:quickshell/{WorkspaceReadings.js,spectrum.conf} \
  quickshell-workspace-metrics:"$settings/bin/workstation-network-status" \
  home-kh-assets:"$settings/bin/kh-stage-assets" \
  compositor-niri:quickshell/Adapter.qml \
  compositor-niri:niri/{config.kdl,mic-mute.lua} \
  compositor-niri:"$settings/bin/workstation-keep-awake" \
  compositor-niri:"$settings/bin/kh-swaylock" \
  compositor-niri:"$settings/kh-swaylock-session.conf" \
  compositor-niri:swaylock/config \
  compositor-niri:xdg-desktop-portal-wlr/{config,picker.ini} \
  "${niri_units[@]/#/compositor-niri:}" \
  home-shell:"$home_files"/{.zshenv,.ssh/config} \
  home-shell:zsh/{.zshenv,.zprofile,.zshrc} \
  home-shell:btop/btop.conf \
  home-shell:user-dirs.{dirs,conf} \
  home-shell:"$settings/bin/fastfetch" \
  home-shell:fastfetch/config.jsonc \
  home-shell:environment.d/10-home-manager.conf \
  home-shell:fontconfig/conf.d/{10-hm-fonts,52-hm-default-fonts}.conf \
  "${optional[@]}" \
  home-shell:direnv/lib/hm-nix-direnv.sh \
  compositor-niri:systemd/user/tray.target \
  home-shell:foot/foot.ini \
  home-shell:git/config \
  home-shell:imv/config \
  home-shell:lazygit/config.yml \
  home-shell:mpv/mpv.conf \
  home-neovim:nvim/{init.lua,lua/workstation/{start,debugger}.lua} \
  home-shell:tmux/tmux.conf \
  home-shell:yazi/{keymap,theme}.toml \
  home-shell:zathura/zathurarc \
  home-kh-theme:"$home_files"/{.gtkrc-2.0,.Xresources} \
  home-kh-theme:"$cursor_index" \
  home-kh-theme:"$settings/hm-dconf.ini" \
  home-kh-theme:gtk-{3,4}.0/{gtk.css,settings.ini} \
  home-kh-theme:kingdom-hearts/qt.qss \
  home-kh-theme:"$home_files"/.librewolf/default/chrome/user{Chrome,Content}.css \
  librewolf-journal:"$settings/policies.json" \
  librewolf-journal:"$home_files"/.librewolf/{librewolf.overrides.cfg,profiles.ini,default/user.js} \
  librewolf-journal:"$journal"/{index.html,reference.html,journal.css,journal.js,palette.css}
do
  file=${entry#*:}
  owners[$file]=${entry%%:*}
  if [[ ! -f "$file" || ! -s "$file" ]]; then
    printf 'Missing or empty desktop configuration file: %s\n' "${file#"$home_files/"}" >&2
    exit 1
  fi
done

if [[ ! "$home_files/.icons/default/index.theme" -ef "$cursor_index" ]]; then
  printf 'Cursor alias .icons/default/index.theme must reference the measured theme\n' >&2
  exit 1
fi

for module in "${modules[@]}"; do
  totals[$module]=0
done

find -L "$home_files" "$settings" "$journal" \
  \( -type d \( -path "$home_files/.local/share/nvim/site/pack/hm" \
    -o -path "$home_files/.icons/Kingdom-Hearts-Glove" \
    -o -path "$home_files/.local/share/icons/Kingdom-Hearts-Glove" \) -prune \) \
  -o ! -type d -print0 | sort -z | (
  while IFS= read -r -d '' file; do
    file=${file#"$PWD/"}
    case "$file" in
      "$home_files/.icons/default/index.theme") continue ;;
      "$home_files/.cache/.keep"|"$home_files/.local/state/.keep"|"$home_files/.librewolf/default/.keep"|dconf/.keep)
        if [[ -f "$file" && ! -s "$file" ]]; then continue; fi ;;
      systemd/user/graphical-session.target.wants/polkit-agent.service|systemd/user/graphical-session.target.wants/swayidle.service)
        if [[ "$file" -ef "systemd/user/${file##*/}" ]]; then continue; fi ;;
      "$journal"/KHData.otf|"$journal"/DatascapeJP.woff2|"$journal"/JournalJP.woff2|"$journal"/emblem.png) continue ;;
      "$journal"/share/doc/librewolf-journal/attribution.txt|"$journal"/share/doc/librewolf-journal/OFL.txt|"$journal"/share/doc/librewolf-journal/OFL-LINESeedJP.txt) continue ;;
    esac
    module=${owners[$file]:-}
    path=${file#"$home_files/"}
    path=${path#"$settings/"}
    if [[ $file == "$journal/"* ]]; then
      path="librewolf-journal/${file#"$journal/"}"
    fi
    if [[ -z "$module" ]]; then
      printf 'Unclassified desktop configuration file: %s\n' "$path" >&2
      exit 1
    fi
    bytes=$(wc -c < "$file")
    totals[$module]=$((totals[$module] + bytes))
    printf '%s\t%d\t%s\n' "$module" "$bytes" "$path"
  done

  status=0
  aggregate=0
  for module in "${modules[@]}"; do
    total=${totals[$module]}
    printf '%s\t%d\ttotal\n' "$module" "$total"
    aggregate=$((aggregate + total))
    if (( total > 65536 )); then
      printf '%s deployment uses %d bytes, above the 65536-byte limit\n' "$module" "$total" >&2
      status=1
    fi
  done
  printf 'desktop\t%d\taggregate\n' "$aggregate"
  exit "$status"
)
