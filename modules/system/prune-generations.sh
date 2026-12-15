systemProfile=${systemProfile:-/nix/var/nix/profiles/system}
if [[ $(readlink -f "$systemProfile") == "$(readlink -f "$systemConfig")" ]]; then
  "$nixEnv" --profile "$systemProfile" --delete-generations "+$keep" > /dev/null || true
fi
