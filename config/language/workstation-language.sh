state="${XDG_STATE_HOME:-$HOME/.local/state}/workstation"
environment="${XDG_CONFIG_HOME:-$HOME/.config}/environment.d"
current=$(cat "$state/language" 2> /dev/null || true)
[[ $current == en || $current == ja ]] || current=@default@

case ${1:-status} in
  en | ja) next=$1 ;;
  toggle) if [[ $current == en ]]; then next=ja; else next=en; fi ;;
  refresh) next=$current ;;
  status)
    printf '%s\n' "$current"
    exit 0
    ;;
  *)
    printf 'Usage: workstation-language [en|ja|toggle|status|refresh]\n' >&2
    exit 2
    ;;
esac

locale=en_US.UTF-8 journal=@journal_en@
[[ $next == ja ]] && locale=ja_JP.UTF-8 journal=@journal_ja@
mkdir -p "$state" "$environment"
if [[ $1 != refresh ]]; then
  printf '%s\n' "$next" > "$state/language.new"
  mv -f "$state/language.new" "$state/language"
fi
printf 'LANG=%s\n' "$locale" > "$environment/60-workstation-language.conf"
ln -sfn "$journal" "$state/journal"
systemctl --user set-environment "LANG=$locale" 2> /dev/null || true
quickshell ipc call language set "$next" > /dev/null 2>&1 || true
printf '%s\n' "$next"
