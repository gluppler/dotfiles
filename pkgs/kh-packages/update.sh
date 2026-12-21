cd /etc/nixos-workstation
export PATH="$PATH:/run/current-system/sw/bin"
exec 9< .
flock -n 9 || { printf 'An update is already running.\n' >&2; exit 1; }
pending=$PWD/.update.pending
stage=$PWD/.update.work
active=/run/current-system
profile=/nix/var/nix/profiles/system
[[ -f flake.nix && -f flake.lock && ! -L flake.lock ]] || {
  printf 'Expected the installed workstation flake and lock.\n' >&2
  exit 1
}
if [[ -L flake.lock.previous || ( -e flake.lock.previous && ! -f flake.lock.previous ) ]]; then
  printf 'Expected a regular lock backup or no backup.\n' >&2
  exit 1
fi
discard_preparation() {
  [[ -d "$stage" && ! -L "$stage" ]] || return 1
  if [[ -f "$stage/.kh-updater" ]]; then
    rm -f -- "$stage"/{original,previous,no-previous,flake.lock,system,active.before,profile.before,publish-lock,publish-backup}
    unlink "$stage/.kh-updater"
  fi
  rmdir "$stage"
}

metadata() {
  stat -c %a:%u:%g "$@"
}

same_metadata() {
  local saved
  saved=$(metadata "$2") || return 1
  [[ -n $saved && $(metadata "$1") == "$saved" ]]
}

source_digest() {
  (
    export LC_ALL=C
    shopt -s globstar dotglob
    metadata . || exit 1
    for file in **/*; do
      case "$file" in
        .update.work|.update.work/*|.update.pending|flake.lock|flake.lock.previous) continue ;;
      esac
      [[ ! -L $file ]] || exit 1
      if [[ -d $file ]]; then
        metadata "./$file" || exit 1
        printf 'dir %s\0' "$file"
      else
        [[ -f $file ]] || exit 1
        metadata "./$file" || exit 1
        sha256sum "./$file" || exit 1
      fi
    done
  ) | sha256sum
}

backup_unchanged() {
  if [[ -f $stage/previous ]]; then
    [[ -f flake.lock.previous ]] && same_metadata flake.lock.previous "$stage/previous" &&
      cmp -s flake.lock.previous "$stage/previous"
  else
    [[ ! -e flake.lock.previous ]]
  fi
}

snapshot() {
  local backup=no-previous link
  if [[ -f $stage/previous ]]; then backup=previous; fi
  printf '%s\n' "$1"
  metadata "$stage/original" "$stage/flake.lock" "$stage/$backup" || return 1
  sha256sum -- "$stage/original" "$stage/flake.lock" "$stage/$backup" || return 1
  for link in active.before profile.before system; do
    readlink -e "$stage/$link" || return 1
  done
}

restore_inputs_match() {
  local saved current
  current=$(source_digest) || return 1
  saved=$(snapshot "$current") || return 1
  [[ -n $saved && $saved == "$(< "$stage/.kh-updater")" ]] || return 1
  [[ -f flake.lock && ! -L flake.lock && ! -L flake.lock.previous ]] || return 1
  same_metadata flake.lock "$stage/original" || return 1
  if ! cmp -s flake.lock "$stage/original"; then
    cmp -s flake.lock "$stage/flake.lock" || return 1
    if [[ -f flake.lock.previous ]] && same_metadata flake.lock.previous "$stage/original" &&
       cmp -s flake.lock.previous "$stage/original"; then
      return 0
    fi
  fi
  backup_unchanged
}

if [[ ${1:-} == restore ]]; then
  trap 'printf "Restore stopped. Inspect %s before retrying.\n" "$pending" >&2' ERR
  [[ -L $pending && ! -L $stage && $pending -ef $stage && -s $stage/.kh-updater ]]
  restore_inputs_match
  [[ $profile -ef $stage/profile.before || $profile -ef $stage/system ]]
  [[ $active -ef $stage/active.before || $active -ef $stage/profile.before || $active -ef $stage/system ]]
  printf 'Restoring NixOS\n'
  nixos-rebuild switch --store-path "$stage/profile.before"
  if [[ ! $stage/active.before -ef $stage/profile.before ]]; then
    nixos-rebuild test --store-path "$stage/active.before"
  fi
  [[ $active -ef $stage/active.before && $profile -ef $stage/profile.before ]]
  restore_inputs_match
  if [[ -f $stage/previous ]]; then
    cp -p "$stage/previous" "$stage/publish-backup"
    sync "$stage/publish-backup"
    mv -fT "$stage/publish-backup" flake.lock.previous
  elif [[ -f flake.lock.previous ]]; then
    unlink flake.lock.previous
  fi
  cp -p "$stage/original" "$stage/publish-lock"
  sync "$stage/publish-lock"
  mv -fT "$stage/publish-lock" flake.lock
  sync .
  trap - ERR
  unlink "$pending"
  sync .
  discard_preparation
  exit 0
fi
if [[ -e "$pending" || -L "$pending" ]]; then
  printf 'Unresolved update in %s. Reconcile the active generation, system profile and lock files before retrying.\n' "$pending" >&2
  exit 1
fi
if [[ -e "$stage" || -L "$stage" ]]; then discard_preparation; fi
mkdir -m 700 -- "$stage"
: > "$stage/.kh-updater"
sync "$stage"
keep_stage=false
trap '
  if "$keep_stage"; then
    printf "Update inputs retained in %s. Check its system, flake.lock and original against the active generation and system profile.\n" "$pending" >&2
  else
    discard_preparation || exit 1
  fi
' EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM

inputs_unchanged() {
  local current
  [[ -f flake.lock && ! -L flake.lock && ! -L flake.lock.previous ]] || return 1
  current=$(source_digest) || return 1
  [[ $current == "$sources" ]] || return 1
  same_metadata flake.lock "$stage/original" || return 1
  cmp -s flake.lock "$stage/original" || return 1
  backup_unchanged
}

sources=$(source_digest)
cp -p flake.lock "$stage/original"
if [[ -f flake.lock.previous ]]; then
  cp -p flake.lock.previous "$stage/previous"
  sync "$stage/previous"
else
  : > "$stage/no-previous"
fi
printf 'Updating inputs\n'
nix flake update --output-lock-file "$stage/flake.lock"
printf 'Building NixOS\n'
nix build --out-link "$stage/system" --no-update-lock-file '.#nixosConfigurations.workstation.config.system.build.toplevel^out' \
  --reference-lock-file "$stage/flake.lock"
active_before=$(readlink -e "$active")
profile_before=$(readlink -e "$profile")
candidate=$(readlink -e "$stage/system")
inputs_unchanged || {
  printf 'The installed configuration changed during the build. Start again.\n' >&2
  exit 1
}
comparison=0
cmp -s "$stage/flake.lock" "$stage/original" || comparison=$?
if (( comparison == 0 )); then
  if [[ $active_before == "$candidate" && $profile_before == "$candidate" ]]; then
    printf 'The workstation is up to date.\n'
    exit 0
  fi
else
  (( comparison == 1 )) || exit 1
  cp -p "$stage/original" "$stage/publish-lock"
  cat "$stage/flake.lock" > "$stage/publish-lock"
  cp -p "$stage/original" "$stage/publish-backup"
  sync "$stage/publish-lock" "$stage/publish-backup"
fi
nix-store --add-root "$stage/active.before" --realise "$active_before" >/dev/null
nix-store --add-root "$stage/profile.before" --realise "$profile_before" >/dev/null
inputs_unchanged
snapshot "$sources" > "$stage/.kh-updater"
sync "$stage/original" "$stage/flake.lock" "$stage/.kh-updater" "$stage" .
keep_stage=true
ln -s .update.work "$pending"
sync .
printf 'Testing NixOS\n'
nixos-rebuild test --store-path "$stage/system"
if [[ $(readlink -e "$active") != "$candidate" || $(readlink -e "$profile") != "$profile_before" ]] || ! inputs_unchanged; then
  printf 'Test activation did not match the staged system, profile or inputs. Switch canceled.\n' >&2
  exit 1
fi
printf 'Switching NixOS\n'
nixos-rebuild switch --store-path "$stage/system" || {
  status=$?
  printf 'Switch failed. Check the active generation and system profile before trying again.\n' >&2
  exit "$status"
}
if [[ $(readlink -e "$active") != "$candidate" || $(readlink -e "$profile") != "$candidate" ]]; then
  printf 'Switch did not select the built system in both the active generation and system profile.\n' >&2
  exit 1
fi
inputs_unchanged || {
  printf 'The installed configuration changed during activation. Check the active generation and inputs.\n' >&2
  exit 1
}
if (( comparison == 1 )); then
  mv -fT "$stage/publish-lock" flake.lock
  sync .
  mv -fT "$stage/publish-backup" flake.lock.previous
  sync .
fi
unlink "$pending"
sync .
keep_stage=false
