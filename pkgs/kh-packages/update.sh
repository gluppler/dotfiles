cd /etc/nixos-workstation
exec 9< .
flock -n 9 || { printf 'An update is already running.\n' >&2; exit 1; }
pending=$PWD/.update.pending
stage=$PWD/.update.work
if [[ -e "$pending" || -L "$pending" ]]; then
  printf 'Unresolved update in %s. Reconcile the active generation, system profile and lock files before retrying.\n' "$pending" >&2
  exit 1
fi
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
  [[ -f flake.lock && ! -L flake.lock && ! -L flake.lock.previous ]] || return 1
  [[ $(sha256sum -- ./*.nix) == "$sources" ]] || return 1
  cmp -s flake.lock "$stage/original" || return 1
  if [[ -f $stage/previous ]]; then
    [[ -f flake.lock.previous ]] && cmp -s flake.lock.previous "$stage/previous"
  else
    [[ ! -e flake.lock.previous ]]
  fi
}

sources=$(sha256sum -- ./*.nix)
cp -p flake.lock "$stage/original"
if [[ -f flake.lock.previous ]]; then
  cp -p flake.lock.previous "$stage/previous"
  sync "$stage/previous"
else
  : > "$stage/no-previous"
fi
nix flake update --output-lock-file "$stage/flake.lock"
nix build --out-link "$stage/system" --no-update-lock-file '.#nixosConfigurations.workstation.config.system.build.toplevel^out' \
  --reference-lock-file "$stage/flake.lock"
active=/run/current-system
profile=/nix/var/nix/profiles/system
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
sync "$stage/original" "$stage/flake.lock" "$stage" .
keep_stage=true
ln -s .update.work "$pending"
sync .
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
