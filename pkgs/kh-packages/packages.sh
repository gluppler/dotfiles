unset FZF_DEFAULT_OPTS FZF_DEFAULT_OPTS_FILE
state="${XDG_STATE_HOME:-$HOME/.local/state}/workstation"
language_file="$state/language"
language=${LANG:-}
if [[ -f $language_file && -r $language_file ]]; then read -r language < "$language_file" || true; fi
if [[ $language == ja* ]]; then
  title='個人用パッケージ'
  prompt='検索'
  hint='Tab 詳細  Shift+↑↓ スクロール  Ctrl+R 更新'
  install='追加'
  remove='削除'
  empty='個人用の項目がありません'
  done_text='完了'
  close='Enter で閉じる'
  update='システムを更新して有効にします。古い世代は設定により削除されます。続けるには update と入力'
  unavailable='作業環境の構成がありません。設定元で更新してください。'
  busy='個人用パッケージの変更中です。'
  changed='選択した項目が変更されました。選び直してください。'
  pinned_label='固定'
  refreshing='nixpkgs を更新中...'
  refreshed='更新済み'
  refresh_failed='更新に失敗しました — 現在のカタログを使用'
  unavailable_pkg='利用不可'
  not_package='インストール可能なパッケージではありません'
  broken_pkg='壊れているため利用できません'
  unsupported_pkg='この環境では利用できません'
  replacement_label='確認済みの代替パッケージ'
  use_replacement='確認済みの代替パッケージを使用'
  no_replacement='確認済みの代替パッケージはありません'
  pick_replacement='代替パッケージを選択'
else
  title='Personal packages'
  prompt='Search'
  hint='Tab Details  Shift+↑↓ Scroll  Ctrl+R Refresh'
  install='Install'
  remove='Remove'
  empty='No personal packages to remove'
  done_text='Done'
  close='Enter to close'
  update='Update and activate this system. The generation policy may delete older versions. Type update to proceed'
  unavailable='Workstation files missing. Update from your configuration checkout.'
  busy='Another package change is in progress.'
  changed='The selected package changed. Choose it again.'
  pinned_label='pinned'
  refreshing='Refreshing nixpkgs...'
  refreshed='Refreshed'
  refresh_failed='Refresh failed — using current catalog'
  unavailable_pkg='Unavailable'
  not_package='Not an installable package'
  broken_pkg='Marked broken in nixpkgs'
  unsupported_pkg='Unsupported on this platform'
  replacement_label='Verified replacement'
  use_replacement='Use verified replacement'
  no_replacement='No verified replacement available'
  pick_replacement='Select verified replacement'
fi

finish() {
  if [[ -t 0 ]]; then
    printf '\n%s ' "$close"
    read -r || true
  fi
}

bus_token() {
  local id owner
  id=$(busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus GetId 2>/dev/null) || return 1
  owner=$(busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus GetNameOwner s org.freedesktop.Notifications 2>/dev/null) || return 1
  [[ $id =~ ^s\ \"([^[:space:]\"]+)\"$ ]] || return 1
  id=${BASH_REMATCH[1]}
  [[ $owner =~ ^s\ \"([^[:space:]\"]+)\"$ ]] || return 1
  printf '%s\t%s\n' "$id" "${BASH_REMATCH[1]}"
}

clear_alert() {
  local file=$state/update-alert saved_id saved_owner saved_notice current
  [[ -e $file || -L $file ]] || return 0
  if [[ -f $file && ! -L $file ]] &&
     IFS=$'\t' read -r saved_id saved_owner saved_notice < "$file" &&
     [[ $saved_notice =~ ^[1-9][0-9]*$ && -n $saved_id && -n $saved_owner ]] &&
     current=$(bus_token) &&
     [[ $current == "$saved_id"$'\t'"$saved_owner" ]]; then
    busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications \
      org.freedesktop.Notifications CloseNotification u "$saved_notice" >/dev/null 2>&1 || true
  fi
  rm -f -- "$file"
}

save_alert() {
  local file=$state/update-alert token tmp
  [[ $1 =~ ^[1-9][0-9]*$ ]] || return 0
  token=$(bus_token) || return 0
  tmp=$(mktemp "$state/.update-alert.XXXXXX") || return 0
  if printf '%s\t%s\n' "$token" "$1" > "$tmp"; then
    mv -fT "$tmp" "$file" || rm -f -- "$tmp"
  else
    rm -f -- "$tmp"
  fi
}

update_notice() {
  local message=$1
  if [[ $language == ja* ]]; then message=$2; fi
  if [[ ${3:-} == critical ]]; then
    clear_alert
    notice=0
  fi
  notice=$(notify-send --app-name=NixOS --expire-time=0 --print-id --replace-id="$notice" \
    --urgency="${3:-normal}" NixOS "$message") || notice=0
  if [[ ${3:-} == critical ]]; then
    save_alert "$notice"
  fi
}

recovery_pending() {
  if [[ ! -L $1/.update.pending ]]; then
    [[ -e $1/.update.pending ]] || return 1
    update_notice 'Invalid update marker. Check the recovery guide.' '更新状態が不正です。復旧ガイドを確認してください' critical
    return
  fi
  update_notice 'Update interrupted. Choose Packages → Restore.' '入替を中断しました。Nix 操作で復旧を選択してください' critical
}

widget_update() {
  local target=/etc/nixos-workstation step notice=0 operation='NixOS update'
  local -a args=()
  mkdir -p -- "$state"
  exec 8< "$state"
  if ! flock -n 8; then
    update_notice 'A package operation is in progress' 'パッケージ操作を実行中です'
    return 1
  fi
  if [[ ! -f $target/flake.nix || ! -f $target/flake.lock || -L $target/flake.lock ]]; then
    update_notice "$unavailable" "$unavailable" critical
    return 1
  fi
  if [[ $1 == restore-widget ]]; then
    if [[ ! -L $target/.update.pending ]]; then
      recovery_pending "$target" || {
        clear_alert
        update_notice 'No interrupted update to restore' '復旧する入替はありません'
      }
      return 1
    fi
    operation='Restore previous NixOS system'
    args=(restore)
  elif recovery_pending "$target"; then
    return 1
  fi
  shopt -s lastpipe
  if run0 --pipe --description="$operation" -- "$UPDATE" "${args[@]}" | while IFS= read -r step; do
    case "$step" in
      'Updating inputs') clear_alert; update_notice "$step" '更新情報を取得中' ;;
      'Building NixOS') clear_alert; update_notice "$step" 'NixOS を構築中' ;;
      'Testing NixOS') clear_alert; update_notice "$step" 'NixOS をテスト中' ;;
      'Switching NixOS') clear_alert; update_notice "$step" 'NixOS を切替中' ;;
      'Restoring NixOS') clear_alert; update_notice "$step" 'NixOS を復旧中' ;;
    esac
  done; then
    clear_alert
    if [[ $1 == restore-widget ]]; then update_notice 'Restore complete' '復旧完了'
    else update_notice 'Update complete' '更新完了'; fi
  elif [[ $1 == restore-widget ]]; then
    update_notice 'Restore canceled or failed. Check the recovery guide.' '復旧を中止したか、復旧に失敗しました' critical
    return 1
  else
    recovery_pending "$target" || {
      clear_alert
      update_notice 'Update canceled or failed' '更新を中止したか、更新に失敗しました'
    }
    return 1
  fi
}

valid_attr() {
  [[ $1 =~ ^[a-zA-Z0-9_][a-zA-Z0-9_+-]*(\.[a-zA-Z0-9_][a-zA-Z0-9_+-]*)*$ && ! $1 =~ ^[0-9]+$ ]]
}

parse_metadata() {
  jq -er --arg pinned "$pinned_label" '
    . as $m |
    .path as $p |
    ($p | select(test("^/nix/store/[a-zA-Z0-9][a-zA-Z0-9+_.-]*\\z") and (contains("/../") | not))) |
    (($p | sub("^/nix/store/"; ""))[0:7]) as $store_rev |
    ($m.revision // $m.locked.rev // null) as $raw_rev |
    (if ($raw_rev | type) == "string" and ($raw_rev | length) > 0 then $raw_rev[0:7] else "\($pinned):\($store_rev)" end) as $rev |
    (if (($m.locked.type // "") == "path" or ($m.resolved.type // "") == "path" or $raw_rev == null)
     then ((env.KH_NIXPKGS_UPSTREAM // "") | select(length > 0)) // "github:NixOS/nixpkgs/nixos-unstable"
     else "nixpkgs" end) as $ref |
    (if (($m.locked.type // "") != "path" and (($m.url // "") | length) > 0)
     then (($m.url | select(test("^(?:github|gitlab|sourcehut|https|tarball|git\\+https):[^\\s#]+\\z") and (contains("/../") | not))) // "path:\($p)")
     else "path:\($p)" end) as $cat_ref |
    [$cat_ref, $rev, $ref] | join("\t")
  ' <<< "$1"
}

load_choices() {
  nix eval --json "$1#legacyPackages.x86_64-linux" --apply '
    p: builtins.attrNames (
      if p ? path && p ? stdenv && (p.stdenv ? hostPlatform)
      then import p.path { system = p.stdenv.hostPlatform.system; config.allowAliases = false; }
      else p
    )
  ' | jq -r '.[] | select(test("^[a-zA-Z0-9_][a-zA-Z0-9_+-]*$") and (test("^[0-9]+$") | not))'
}

eval_package_json() {
  nix eval --json "$catalog#$1" --apply '
    p:
    if (p.type or "") != "derivation" then throw "KH_NOT_PACKAGE"
    else if (p.meta.broken or false) then throw "KH_BROKEN"
    else if (p.meta.unsupported or false) then throw "KH_UNSUPPORTED"
    else let
      m = p.meta or {};
      toList = x: if builtins.isList x then x else [ x ];
      licenseName = l:
        if builtins.isString l then l
        else if (l.licenseType or "") == "OR" || (l.licenseType or "") == "AND"
        then (licenseName l.left) + " " + l.licenseType + " " + (licenseName l.right)
        else l.spdxId or l.shortName or l.fullName or "";
    in {
      inherit (p) name;
      version = p.version or null;
      description = m.description or null;
      longDescription = m.longDescription or null;
      homepage = m.homepage or null;
      license = builtins.concatStringsSep ", " (map licenseName (toList (m.license or [])));
      mainProgram = m.mainProgram or null;
    }
  ' 2>"$2"
}

format_package_json() {
  jq -ers --arg attr "$1" --arg lang "$language" '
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

sanitize_error() {
  local raw clean_line
  raw=$(cat "$1" 2>/dev/null || true)
  clean_line=$(jq -rn --arg raw "$raw" '
    $raw
    | gsub("\u001b\\[[0-9;]*[A-Za-z]"; "")
    | gsub("[\u0000-\u0009\u000b-\u001f\u007f-\u009f\u2028-\u202e\u2066-\u2069]+"; " ")
    | split("\n")
    | map(gsub("^\\s+|\\s+$"; ""))
    | (map(select(startswith("error:"))) | last // "") as $err
    | if $err != "" then ($err | sub("^error:\\s*"; "")) else (map(select(length > 0)) | last // "") end
  ')
  case "$clean_line" in
    *KH_NOT_PACKAGE*) printf '%s\n' "$not_package" ;;
    *KH_BROKEN*) printf '%s\n' "$broken_pkg" ;;
    *KH_UNSUPPORTED*) printf '%s\n' "$unsupported_pkg" ;;
    "") printf '%s\n' "$unavailable_pkg" ;;
    *) printf '%s\n' "$clean_line" ;;
  esac
}

extract_candidates() {
  jq -rn --arg self "$1" --arg text "$2" '
    [
      ($text | scan("(?i)(?:renamed to/replaced by|renamed to|replaced by|moved to|consider using|part of the|you meant|\\buse)\\s+[\u0027`\u0022]?([a-zA-Z0-9_][a-zA-Z0-9_+-]*(?:\\.[a-zA-Z0-9_][a-zA-Z0-9_+-]*)*)") | .[0])
    ] | map(select(. != $self and (test("^[0-9]+$") | not))) | unique | .[:3][]
  '
}

verify_replacements() {
  local cand pkg_json
  while IFS= read -r cand; do
    [[ -n $cand ]] || continue
    valid_attr "$cand" || continue
    if pkg_json=$(eval_package_json "$cand" /dev/null 2>/dev/null) && format_package_json "$cand" <<< "$pkg_json" >/dev/null 2>&1; then
      printf '%s\n' "$cand"
    fi
  done < <(extract_candidates "$1" "$2")
}

resolve_package() {
  local attr=$1 errfile pkg_json rep
  resolved_output=""
  resolved_reason=""
  resolved_reps=()
  errfile=$(mktemp)
  if pkg_json=$(eval_package_json "$attr" "$errfile" 2>/dev/null) &&
     resolved_output=$(format_package_json "$attr" <<< "$pkg_json" 2>/dev/null); then
    rm -f "$errfile"
    return 0
  fi
  resolved_reason=$(sanitize_error "$errfile")
  rm -f "$errfile"
  while IFS= read -r rep; do
    [[ -n $rep ]] && resolved_reps+=("$rep")
  done < <(verify_replacements "$attr" "$resolved_reason")
  return 1
}

details() {
  local attr=$1 rep resolved_output resolved_reason
  local -a resolved_reps
  valid_attr "$attr" || return 1
  if resolve_package "$attr"; then
    printf '%s\n' "$resolved_output"
    return 0
  fi
  if [[ -n ${FZF_PREVIEW_LINES:-} ]]; then
    printf 'nixpkgs#%s  ·  %s\n\n%s\n' "$attr" "$unavailable_pkg" "$resolved_reason"
    if (( ${#resolved_reps[@]} > 0 )); then
      printf '\n%s:\n' "$replacement_label"
      for rep in "${resolved_reps[@]}"; do
        printf '  nixpkgs#%s\n' "$rep"
      done
    else
      printf '\n%s\n' "$no_replacement"
    fi
    return 0
  fi
  printf '%s\n' "$resolved_reason" >&2
  return 1
}

refresh_catalog() {
  local meta parsed new_path new_rev new_choices
  printf '\r\033[K%s\n' "$refreshing" >&2
  if meta=$(nix flake metadata --json --refresh --no-write-lock-file "$refresh_ref" 2>/dev/null) &&
     parsed=$(parse_metadata "$meta" 2>/dev/null); then
    IFS=$'\t' read -r new_path new_rev _ <<< "$parsed"
    if new_choices=$(load_choices "$new_path" 2>/dev/null) && [[ -n $new_choices ]]; then
      catalog=$new_path
      revision=$new_rev
      choices=$new_choices
      status_note="$refreshed · $revision"
      return 0
    fi
  fi
  status_note="$refresh_failed ($revision)"
  return 0
}

run_fzf() {
  local action_prompt=$1 list=$2
  export -f resolve_package details valid_attr eval_package_json format_package_json sanitize_error extract_candidates verify_replacements
  export catalog language unavailable_pkg not_package broken_pkg unsupported_pkg replacement_label no_replacement
  fzf --layout=reverse --border=rounded --prompt="$action_prompt › " --header="$header_text" --no-multi "${@:3}" <<< "$list"
}

choose() {
  local status list=$2
  if selection=$(run_fzf "$1" "$list" "${@:3}"); then
    valid_attr "$selection" || exit 1
  else
    status=$?
    case $status in 1|130) trap - EXIT; exit 0 ;; *) exit "$status" ;; esac
  fi
}

choose_package() {
  local action_prompt=$1 base_title=$2 status raw_out key resolved_output resolved_reason
  local -a lines resolved_reps
  while true; do
    header_text="$base_title  ·  nixpkgs $revision  ·  $hint"
    if [[ -n $status_note ]]; then
      header_text="$header_text"$'\n'"$status_note"
    fi
    status=0
    raw_out=$(
      run_fzf "$action_prompt" "$choices" \
        --print-query --expect=ctrl-r --query="$query" \
        --with-shell "$BASH -c" --preview 'details {}' \
        --preview-window='right,60%,wrap,hidden,<62(down,55%,wrap,hidden)' \
        --color=header:3,pointer:3,prompt:6,hl:6,hl+:11,preview-border:3 \
        --bind 'tab:toggle-preview,shift-up:preview-up,shift-down:preview-down'
    ) || status=$?
    if [[ $status == 130 ]]; then
      trap - EXIT
      exit 0
    fi
    mapfile -t lines <<< "$raw_out"
    if (( ${#lines[@]} <= 1 )); then
      if [[ $status == 1 ]]; then
        query=${lines[0]:-}
        key=""
        selection=""
      else
        key=""
        selection=${lines[0]:-}
      fi
    else
      query=${lines[0]:-}
      key=${lines[1]:-}
      selection=${lines[2]:-}
    fi
    if [[ $key == ctrl-r ]]; then
      refresh_catalog
      continue
    fi
    if [[ $status == 1 ]]; then
      if [[ -n $query ]] && valid_attr "$query"; then
        selection=$query
      else
        trap - EXIT
        exit 0
      fi
    elif [[ $status != 0 ]]; then
      exit "$status"
    fi
    if [[ -z $selection ]] || ! valid_attr "$selection"; then
      exit 1
    fi
    if resolve_package "$selection"; then
      printf '%s\n' "$resolved_output"
      return 0
    fi
    if (( ${#resolved_reps[@]} == 0 )); then
      if [[ -t 0 || -n ${KH_PACKAGES_INTERACTIVE:-} ]]; then
        status_note="nixpkgs#$selection: $resolved_reason"
        continue
      fi
      printf '%s\n' "$resolved_reason" >&2
      exit 1
    fi
    printf 'nixpkgs#%s  ·  %s\n%s\n' "$selection" "$unavailable_pkg" "$resolved_reason"
    if (( ${#resolved_reps[@]} == 1 )); then
      selection=${resolved_reps[0]}
      printf '\n%s: nixpkgs#%s\n\n' "$replacement_label" "$selection"
    else
      local rep_list
      rep_list=$(printf '%s\n' "${resolved_reps[@]}")
      header_text="$pick_replacement  ·  nixpkgs $revision"
      choose "$use_replacement" "$rep_list"
    fi
    details "$selection"
    return 0
  done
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

if [[ ${1:-} == update-widget || ${1:-} == restore-widget ]]; then
  widget_update "$1"
  exit
fi

trap finish EXIT
case ${1:-} in
  search|install)
    printf '%s · nixpkgs\n' "$title"
    meta=$(nix flake metadata --json nixpkgs)
    parsed=$(parse_metadata "$meta")
    IFS=$'\t' read -r catalog revision refresh_ref <<< "$parsed"
    choices=$(load_choices "$catalog")
    query=""
    status_note=""
    if [[ $1 == install ]]; then prompt=$install; fi
    choose_package "$prompt" "$title"
    if [[ $1 == search ]]; then exit 0; fi
    printf '\n%s nixpkgs#%s (%s)? [y/N] ' "$install" "$selection" "$revision"
    read -r reply || exit 0
    [[ $reply == y || $reply == Y ]] || exit 0
    change_profile install "$catalog#$selection"
    ;;
  remove)
    manifest=$(nix profile list --json)
    choices=$(jq -r '.elements | keys[] | select(test("^[a-zA-Z0-9_][a-zA-Z0-9_+.-]*$") and (test("^[0-9]+$") | not))' <<< "$manifest")
    if [[ -z $choices ]]; then printf '%s\n' "$empty"; exit 0; fi
    header_text=$title
    choose "$remove" "$choices"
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
