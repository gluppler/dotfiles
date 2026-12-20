unset FZF_DEFAULT_OPTS FZF_DEFAULT_OPTS_FILE
state="${XDG_STATE_HOME:-$HOME/.local/state}/workstation"
language_file="$state/language"
language=${LANG:-}
if [[ -f $language_file && -r $language_file ]]; then read -r language < "$language_file" || true; fi
if [[ $language == ja* ]]; then
  title='個人用パッケージ'
  prompt='検索'
  hint='Tab 詳細  Shift+↑↓ スクロール'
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
  hint='Tab Details  Shift+↑↓ Scroll'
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

details() {
  nix eval --json "path:$catalog#$1" --apply '
    p: if (p.type or "") != "derivation" then throw "Not an installable package"
    else let
      lib = import '"$catalog"'/lib;
      m = p.meta or {};
      licenseName = l:
        if builtins.isString l then l
        else if l ? licenseType then lib.licenses.toSPDX l
        else l.spdxId or l.shortName or l.fullName or "";
    in {
      inherit (p) name;
      version = p.version or null;
      description = m.description or null;
      longDescription = m.longDescription or null;
      homepage = m.homepage or null;
      license = builtins.concatStringsSep ", " (map licenseName (lib.toList (m.license or [])));
      mainProgram = m.mainProgram or null;
    }
  ' | jq -ers --arg attr "$1" --arg lang "$language" '
    def clean: strings | gsub("[\u0000-\u001f\u007f-\u009f\u2028-\u202e\u2066-\u2069]+"; " ") | select(test("\\S"));
    def field($en; $ja; $value):
      ($value | clean) as $text | (if $lang | startswith("ja") then $ja else $en end) + "  " + $text;
    if length != 1 then error("Expected one package") else .[0] end |
    ((.name | clean) // error("Missing package name")) as $name |
    "nixpkgs#\($attr)  ·  \($name)",
    (.description | clean),
    field("Version"; "版"; .version | strings | select(. as $v | $name | endswith("-" + $v) | not)),
    field("Command"; "コマンド"; .mainProgram),
    field("License"; "ライセンス"; .license),
    field("Homepage"; "公式サイト"; .homepage),
    (.longDescription | strings | split("\n") | map(clean // "") | join("\n")
      | gsub("\\A\\n+|\\n+\\z"; "") | select(length > 0) | "\n" + .)
  '
}

choose() {
  local status
  if selection=$(
    export -f details
    export catalog language
    fzf --layout=reverse --border=rounded --prompt="$1 › " --header="$title" --no-multi "${@:2}" <<< "$choices"
  ); then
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
    catalog=$(nix flake metadata --json nixpkgs | jq -er '.path | select(test("^/nix/store/[a-zA-Z0-9][a-zA-Z0-9+_.-]*\\z"))')
    choices=$(nix eval --json "path:$catalog#legacyPackages.x86_64-linux" --apply builtins.attrNames |
      jq -r '.[] | select(test("^[a-zA-Z0-9_][a-zA-Z0-9_+-]*$") and (test("^[0-9]+$") | not))')
    if [[ $1 == install ]]; then prompt=$install; fi
    title="$title  ·  $hint"
    choose "$prompt" --with-shell "$BASH -c" --preview 'details {}' \
      --preview-window='right,60%,wrap,hidden,<62(down,55%,wrap,hidden)' \
      --color=header:3,pointer:3,prompt:6,hl:6,hl+:11,preview-border:3 \
      --bind 'tab:toggle-preview,shift-up:preview-up,shift-down:preview-down'
    package="path:$catalog#$selection"
    details "$selection"
    if [[ $1 == search ]]; then exit 0; fi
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
