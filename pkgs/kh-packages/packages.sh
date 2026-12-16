unset FZF_DEFAULT_OPTS FZF_DEFAULT_OPTS_FILE
state="${XDG_STATE_HOME:-$HOME/.local/state}/workstation"
language_file="$state/language"
language=${LANG:-}
if [[ -f $language_file && -r $language_file ]]; then read -r language < "$language_file" || true; fi
if [[ $language == ja* ]]; then
  title='個人用パッケージ'
  prompt='検索'
  install='追加'
  remove='削除'
  empty='個人用の項目がありません'
  done_text='完了'
  close='Enter で閉じる'
  update='システムを更新して有効にします。古い世代は設定により削除されます。続けるには update と入力'
  unavailable='作業環境の構成がありません。設定元で更新してください。'
  busy='個人用パッケージの変更中です。'
  changed='選択した項目が変更されました。選び直してください。'
else
  title='Personal packages'
  prompt='Search'
  install='Install'
  remove='Remove'
  empty='No personal packages to remove'
  done_text='Done'
  close='Enter to close'
  update='Update and activate this system. The generation policy may delete older versions. Type update to proceed'
  unavailable='Workstation files missing. Update from your configuration checkout.'
  busy='Another package change is in progress.'
  changed='The selected package changed. Choose it again.'
fi

finish() {
  if [[ -t 0 ]]; then
    printf '\n%s ' "$close"
    read -r || true
  fi
}

choose() {
  local status
  if selection=$(fzf --layout=reverse --border=rounded --prompt="$1 › " --header="$title" --no-multi <<< "$choices"); then
    [[ $selection =~ ^[a-zA-Z0-9_][a-zA-Z0-9_+.-]*$ && ! $selection =~ ^[0-9]+$ ]] || exit 1
  else
    status=$?
    case $status in 1|130) trap - EXIT; exit 0 ;; *) exit "$status" ;; esac
  fi
}

change_profile() (
  mkdir -p -- "$state"
  exec 9< "$state"
  flock -n 9 || { printf '%s\n' "$busy" >&2; exit 1; }
  if [[ $1 == install ]]; then
    nix profile add "$2"
  else
    current=$(nix profile list --json)
    if ! printf '%s\n' "$2" "$current" | jq -se --arg name "$selection" '
      .[0].elements[$name] != null and .[0].elements[$name] == .[1].elements[$name]
    ' >/dev/null; then
      printf '%s\n' "$changed" >&2
      exit 1
    fi
    nix profile remove "$selection"
  fi
)

trap finish EXIT
case ${1:-} in
  search|install)
    printf '%s · nixpkgs\n' "$title"
    catalog=$(nix flake metadata --json nixpkgs | jq -er '.path | select(startswith("/nix/store/"))')
    choices=$(nix eval --json "path:$catalog#legacyPackages.x86_64-linux" --apply builtins.attrNames |
      jq -r '.[] | select(test("^[a-zA-Z0-9_][a-zA-Z0-9_+-]*$") and (test("^[0-9]+$") | not))')
    if [[ $1 == search ]]; then choose "$prompt"; else choose "$install"; fi
    package="path:$catalog#$selection"
    nix eval --raw "$package" --apply 'p: if (p.type or "") == "derivation" then p.name + " · " + (p.meta.description or "") else throw "Not an installable package"'
    if [[ $1 == search ]]; then printf '\n'; exit 0; fi
    printf '\n%s nixpkgs#%s? [y/N] ' "$install" "$selection"
    read -r reply || exit 0
    [[ $reply == y || $reply == Y ]] || exit 0
    change_profile install "$package"
    ;;
  remove)
    manifest=$(nix profile list --json)
    choices=$(jq -r '.elements | keys[] | select(test("^[a-zA-Z0-9_][a-zA-Z0-9_+.-]*$") and (test("^[0-9]+$") | not))' <<< "$manifest")
    if [[ -z $choices ]]; then printf '%s\n' "$empty"; exit 0; fi
    choose "$remove"
    printf '%s %s? [y/N] ' "$remove" "$selection"
    read -r reply || exit 0
    [[ $reply == y || $reply == Y ]] || exit 0
    change_profile remove "$manifest"
    ;;
  update)
    target=/etc/nixos-workstation
    if [[ ! -f $target/flake.nix || ! -f $target/flake.lock || -L $target/flake.lock ]]; then
      printf '%s\n%s\n' "$target" "$unavailable" >&2
      exit 1
    fi
    printf '%s\n> ' "$update"
    read -r reply || exit 0
    [[ $reply == update ]] || exit 0
    sudo -k -- "$UPDATE"
    ;;
  *) printf 'kh-packages search | install | remove | update\n' >&2; exit 2 ;;
esac
printf '%s\n' "$done_text"
