root=${INSTALL_ROOT:-}
target=$root/etc/nixos-workstation
legacy=$root/etc/nixos
command="sudo nix --extra-experimental-features 'nix-command flakes' run github:gluppler/dotfiles#install"
export NIX_CONFIG="${NIX_CONFIG:+$NIX_CONFIG
}extra-experimental-features = nix-command flakes"

fail() {
  printf 'install: %s\n' "$1" >&2
  exit 1
}

say() {
  printf '%s\n' "$@"
}

ask() {
  local reply=""
  read -r -p "$1${2:+ [$2]}: " reply || true
  printf '%s' "${reply:-${2:-}}"
}

confirm() {
  local reply=""
  read -r -p "$1 [$2] " reply || return 1
  [[ ${reply:-$2} =~ ^[Yy]([Ee][Ss])?$ ]]
}

valid() {
  [[ $2 =~ $3 ]] || fail "$1 '$2' is not valid"
}

lock_workstation() {
  exec 9< "$target"
  flock -n 9 || fail "a workstation install or update is in progress"
  [[ ! -e $target/.update.pending && ! -L $target/.update.pending ]] ||
    fail "reconcile $target/.update.pending before installing"
}

[[ $(id -u) == 0 ]] || fail "run as root: $command"
[[ -e $root/etc/NIXOS ]] || fail "this installer needs an installed NixOS system"
[[ $(uname -m) == x86_64 ]] || fail "the desktop supports x86-64 only"
[[ -d $root/sys/firmware/efi ]] || fail "boot the machine in UEFI mode; legacy BIOS is not supported"
[[ -f $legacy/hardware-configuration.nix ]] || fail "$legacy/hardware-configuration.nix is missing; run nixos-generate-config first"

if [[ -f $target/flake.nix ]]; then
  lock_workstation
  say "Reusing the existing configuration in $target."
  login=$(sed -n 's/^ *login = "\([^"]*\)";.*/\1/p' "$target/flake.nix")
  [[ -n $login ]] || fail "$target/flake.nix has no login; finish editing it or move it aside"
  confirm "Build and start the saved desktop for $login until reboot?" Y || fail "stopped before building the desktop"
  keepManager=0
  grep -q 'networking.networkmanager.enable = true' "$target/machine.nix" 2>/dev/null && keepManager=1
else
  state=$(sed -n 's/^ *system\.stateVersion *= *"\([0-9][0-9]\.[0-9][0-9]\)".*/\1/p' "$legacy/configuration.nix" 2>/dev/null | head -n 1)
  [[ -n $state ]] || state=$(ask "NixOS state version from /etc/nixos/configuration.nix, such as 24.11")
  valid "state version" "$state" '^[0-9]{2}\.[0-9]{2}$'
  login=${SUDO_USER:-}
  if [[ -z $login || $login == root ]]; then
    people=$(awk -F: '$3 >= 1000 && $3 < 30000 && $7 !~ /nologin|false/ { print $1 }' "$root/etc/passwd")
    [[ $people =~ ^[a-z_][a-z0-9_-]*$ ]] || fail "run the installer with sudo from the account that will use the desktop"
    login=$people
  fi
  valid "login" "$login" '^[a-z_][a-z0-9_-]{0,31}$'
  IFS=: read -r _ _ _ _ _ home _ < <(grep "^$login:" "$root/etc/passwd" || true) || fail "account $login does not exist; the installer only sets up existing accounts"
  current=$(cat "$root/proc/sys/kernel/hostname" 2>/dev/null || true)
  host=$(ask "Host name" "${current:-workstation}")
  valid "host name" "$host" '^[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?$'
  language=$(ask "Desktop language, en (English) or ja (Japanese)" en)
  valid "language" "$language" '^(en|ja)$'
  zone=$(sed -n 's/^ *time\.timeZone *= *"\([^"]*\)".*/\1/p' "$legacy/configuration.nix" 2>/dev/null | head -n 1)
  if [[ -z $zone ]]; then
    zone=$(readlink "$root/etc/localtime" 2>/dev/null || true)
    zone=${zone##*/zoneinfo/}
    [[ $zone == */* && $zone != Etc/* ]] || zone=""
  fi

  settings=("workstation.language = \"$language\";")
  if [[ -n $zone ]]; then
    valid "time zone" "$zone" '^[A-Za-z0-9_+-]+(/[A-Za-z0-9_+-]+)*$'
    settings+=("time.timeZone = \"$zone\";")
  fi
  if [[ $home != "/home/$login" ]]; then
    [[ $home =~ ^/[A-Za-z0-9._/-]+$ ]] || fail "the home directory of $login is not supported: $home"
    settings+=("users.users.$login.home = \"$home\";")
  fi
  grep -q GenuineIntel "$root/proc/cpuinfo" 2>/dev/null && settings+=("hardware.cpu.intel.updateMicrocode = true;")
  grep -q AuthenticAMD "$root/proc/cpuinfo" 2>/dev/null && settings+=("hardware.cpu.amd.updateMicrocode = true;")
  keepManager=0
  if systemctl is-active --quiet NetworkManager; then
    keepManager=1
    settings+=("networking.networkmanager.enable = true;" "networking.wireless.iwd.enable = false;")
  fi
  if systemctl is-active --quiet sshd; then
    say "" "SSH is running now. The desktop turns it off unless you keep it."
  fi
  if confirm "Allow SSH logins on this network?" N; then
    settings+=("services.openssh.enable = true;")
  fi
  kept=()
  for name in $(cat "$root/var/lib/nixos/declarative-users" 2>/dev/null || true); do
    [[ $name == "$login" || ! $name =~ ^[a-z_][a-z0-9_-]{0,31}$ ]] && continue
    IFS=: read -r _ _ uid _ _ home _ < <(grep "^$name:" "$root/etc/passwd" || true) || continue
    [[ $uid -ge 1000 && $uid -lt 30000 && $home =~ ^/[A-Za-z0-9._/-]+$ ]] || continue
    account="users.users.$name = { isNormalUser = true; home = \"$home\";"
    if grep -Eq "^wheel:[^:]*:[^:]*:(.*,)?$name(,.*)?$" "$root/etc/group"; then
      account+=" extraGroups = [ \"wheel\" ];"
    fi
    settings+=("$account };")
    kept+=("$name")
  done
  nvidia=0
  earlyKms=()
  for device in "$root"/sys/bus/pci/devices/*; do
    [[ -f $device/class && -f $device/vendor && $(cat "$device/class") == 0x03* ]] || continue
    [[ $(cat "$device/vendor") == 0x10de ]] && nvidia=1
    driver=$(basename "$(readlink "$device/driver" 2>/dev/null)")
    if [[ $driver =~ ^(i915|xe|amdgpu|radeon)$ && " ${earlyKms[*]} " != *" \"$driver\" "* ]]; then
      earlyKms+=("\"$driver\"")
    fi
  done
  if ((${#earlyKms[@]})); then
    settings+=("boot.initrd.kernelModules = [ ${earlyKms[*]} ];")
  fi

  say "" "The installer will create $target with:" \
    "  login              $login" \
    "  host name          $host" \
    "  NixOS state        $state" \
    "  hardware           $legacy/hardware-configuration.nix"
  for line in "${settings[@]}"; do
    say "  machine.nix        $line"
  done
  if ((nvidia)); then
    say "" "An NVIDIA GPU was found. NVIDIA drivers are untested, so the installer leaves them off." \
      "Add them to $target/machine.nix later as the README's Hardware options describe."
  fi
  if ((${#kept[@]})); then
    say "" "Other accounts declared in /etc/nixos are kept: ${kept[*]}."
  fi
  say "" "The installer leaves /etc/nixos and your partition layout in place."
  confirm "Create this configuration and start the desktop until reboot?" Y || fail "stopped before writing anything"

  mkdir -p "$target"
  lock_workstation
  [[ ! -e $target/flake.nix ]] || fail "another installer created this configuration; run again to reuse it"
  cp "$legacy/hardware-configuration.nix" "$target/hardware-configuration.nix"
  {
    say "{ ... }:" "{"
    for line in "${settings[@]}"; do
      say "  $line"
    done
    say "}"
  } > "$target/machine.nix"
  sed -e "s|systemStateVersion = throw \"[^\"]*\";|systemStateVersion = \"$state\";|" \
    -e "s|login = throw \"[^\"]*\";|login = \"$login\";|" \
    -e "s|hostName = \"workstation\";|hostName = \"$host\";|" \
    -e "s|extraModules = \[ \];|extraModules = [ ./machine.nix ];|" \
    "$TEMPLATE" > "$target/flake.nix"
  for expected in "systemStateVersion = \"$state\";" "login = \"$login\";" "hostName = \"$host\";" "extraModules = [ ./machine.nix ];"; do
    grep -qF "$expected" "$target/flake.nix" || fail "the workstation template changed; update the installer"
  done
fi

cd "$target"
source=${WORKSTATION_SOURCE:-}
[[ -z $source && -n ${WORKSTATION_REV:-} ]] && source="github:gluppler/dotfiles/$WORKSTATION_REV"
if [[ ! -f flake.lock ]]; then
  if [[ -n $source ]]; then
    nix flake lock --override-input workstation "$source"
  else
    nix flake lock
  fi
fi
needPassword=0
hash=$(grep "^$login:" "$root/etc/shadow" | cut -d: -f2 || true)
if [[ -z $hash || $hash == "!"* || $hash == "*"* ]]; then
  needPassword=1
fi
say "" "Building the desktop. The first build downloads several gigabytes."
nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel
nixos-rebuild test --no-update-lock-file --flake .#workstation
if ((needPassword)); then
  say "" "$login has no password the greeter can check. Set one now."
  passwd "$login"
fi

say "" "The desktop runs until the next reboot. Your boot menu has not changed." \
  "Check that a second console (Ctrl+Alt+F2) accepts $login, then sign in at the greeter and choose Niri." \
  "Come back to this console to finish."
if ((!keepManager)); then
  say "Wi-Fi now uses iwd. If it drops, reconnect with Super+Alt+W."
fi
say "The default keeps one system generation. To keep more, set workstation.keepGenerations before switching."
if confirm "Make the desktop the boot default now?" N; then
  nixos-rebuild switch --no-update-lock-file --flake "$target#workstation"
  say "" "Done. For later updates, run kh-packages update."
else
  say "" "Not switched. The boot default is unchanged. Rerun the installer to switch later."
fi
