set -euo pipefail
cd "$1"
export LC_ALL=C

modules=(home-quickshell quickshell-pause quickshell-workspace-chrome compositor-niri)
niri_units=(systemd/user/{polkit-agent,swayidle,swaylock}.service)
declare -A owners totals
for entry in \
  home-quickshell:quickshell/{CommandMenu,HudGauges,Notifications,SituationCommand,SoundCue,TargetModel,shell}.qml \
  home-quickshell:quickshell/palette.json \
  quickshell-pause:quickshell/PauseMenu.qml \
  quickshell-workspace-chrome:quickshell/Workspace{Bar,Metrics,Status}.qml \
  compositor-niri:quickshell/Adapter.qml \
  compositor-niri:niri/config.kdl \
  compositor-niri:swaylock/config \
  "${niri_units[@]/#/compositor-niri:}"
do
  file=${entry#*:}
  owners[$file]=${entry%%:*}
  if [[ ! -f "$file" || ! -s "$file" ]]; then
    printf 'Missing or empty desktop configuration file: %s\n' "$file" >&2
    exit 1
  fi
done

for module in "${modules[@]}"; do
  totals[$module]=0
done

{
  find -L quickshell niri swaylock ! -type d -print0
  printf '%s\0' "${niri_units[@]}"
} | sort -z | (
  while IFS= read -r -d '' file; do
    module=${owners[$file]:-}
    if [[ -z "$module" ]]; then
      printf 'Unclassified desktop configuration file: %s\n' "$file" >&2
      exit 1
    fi
    bytes=$(wc -c < "$file")
    totals[$module]=$((totals[$module] + bytes))
    printf '%s\t%d\t%s\n' "$module" "$bytes" "$file"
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
