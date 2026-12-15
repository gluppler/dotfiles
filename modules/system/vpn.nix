{ config, lib, pkgs, ... }:

let
  cfg = config.networking.vpnAlternatives;
  vpnSwitch = pkgs.writeShellScriptBin "vpn-switch" ''
    set -euo pipefail
    cmd="''${1:-status}"
    wg_unit="wg-quick-${cfg.wireguard.interface}.service"
    ovpn_unit="openvpn-${cfg.openvpn.profileName}.service"

    list_active_vpns() {
      systemctl list-units --type=service --state=active,activating --legend=no --plain 'wg-quick-*.service' 'openvpn-*.service' 'tailscaled.service' | awk '{print $1}'
    }

    switch_vpn() (
      local target="$1" load_state units unit
      local attempted=false already_active=false
      local displaced=()
      shift

      if ! ${pkgs.util-linux}/bin/flock --nonblock 9; then
        printf 'Another VPN switch is in progress.\n' >&2
        return 1
      fi
      if [ -n "$target" ]; then
        load_state=$(systemctl show --property=LoadState --value "$target")
        if [ "$load_state" != loaded ]; then
          printf 'VPN service unavailable: %s (%s)\n' "$target" "$load_state" >&2
          return 1
        fi
      fi
      units=$(list_active_vpns)

      restore_vpns() {
        local status=$?
        if [ "$status" -eq 0 ]; then return; fi
        if "$attempted" && ! "$already_active" && ! systemctl stop "$target"; then
          printf 'Cannot restore the previous VPN until %s is stopped.\n' "$target" >&2
          exit "$status"
        fi
        if [ -n "''${displaced[*]-}" ] && ! systemctl start "''${displaced[@]}"; then
          printf 'Failed to restore the previous VPN service.\n' >&2
        fi
        exit "$status"
      }
      trap restore_vpns EXIT
      trap 'exit 129' HUP
      trap 'exit 130' INT
      trap 'exit 143' TERM
      while IFS= read -r unit; do
        if [ -z "$unit" ]; then continue; fi
        if [ "$unit" = "$target" ]; then
          already_active=true
        else
          displaced+=("$unit")
          systemctl stop "$unit"
        fi
      done <<< "$units"
      if [ -n "$target" ]; then
        attempted=true
        systemctl start "$target"
        if [ "$#" -gt 0 ]; then "$@"; fi
      fi
    ) 9>"/run/vpn-switch.lock"

    case "$cmd" in
      menu)
        "$0" status
        language=$(cat "''${XDG_STATE_HOME:-$HOME/.local/state}/workstation/language" 2>/dev/null || echo ${config.workstation.language})
        if [ "$language" = ja ]; then
          printf '\n1  Tailscale 接続\n2  切断\nEnter  閉じる\n'
          prompt='VPN 選択: ' invalid='1、2、または Enter を選択してください。'
        else
          printf '\n1  Connect Tailscale\n2  Disconnect\nEnter  Close\n'
          prompt='VPN choice: ' invalid='Choose 1, 2 or Enter.'
        fi
        read -r -p "$prompt" selection || exit 0
        case "$selection" in
          1) exec "$0" on ;;
          2) exec "$0" off ;;
          "") exit 0 ;;
          *) printf '%s\n' "$invalid" >&2; exit 2 ;;
        esac
        ;;
      status)
        active_units=$(list_active_vpns)
        if [ -n "$active_units" ]; then
          printf "%s\n" "$active_units"
        else
          printf "wireguard (%s): %s\n" "$wg_unit" "$(systemctl is-active "$wg_unit" 2>/dev/null || true)"
          printf "tailscale (tailscaled.service): %s\n" "$(systemctl is-active tailscaled.service 2>/dev/null || true)"
          printf "openvpn (%s): %s\n" "$ovpn_unit" "$(systemctl is-active "$ovpn_unit" 2>/dev/null || true)"
        fi
        ;;
      wireguard)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        iface="''${2:-${cfg.wireguard.interface}}"
        switch_vpn "wg-quick-$iface.service"
        ;;
      on|tailscale)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        switch_vpn tailscaled.service tailscale up
        ;;
      openvpn)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        profile="''${2:-${cfg.openvpn.profileName}}"
        switch_vpn "openvpn-$profile.service"
        ;;
      off)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        switch_vpn ""
        ;;
      *)
        printf "usage: vpn-switch {menu|on|status|tailscale|wireguard [iface]|openvpn [profile]|off}\n" >&2
        exit 2
        ;;
    esac
  '';
in
{
  options.networking.vpnAlternatives = {
    enable = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Enable multi-client VPN alternatives.";
    };

    wireguard = {
      enable = lib.mkOption {
        type = lib.types.bool;
        default = true;
      };
      interface = lib.mkOption {
        type = lib.types.str;
        default = "wg0";
      };
      configFile = lib.mkOption {
        type = lib.types.nullOr lib.types.str;
        default = null;
      };
    };

    tailscale = {
      enable = lib.mkOption {
        type = lib.types.bool;
        default = true;
      };
      autostart = lib.mkOption {
        type = lib.types.bool;
        default = false;
      };
    };

    openvpn = {
      enable = lib.mkOption {
        type = lib.types.bool;
        default = true;
      };
      profileName = lib.mkOption {
        type = lib.types.str;
        default = "fallback";
      };
      configFile = lib.mkOption {
        type = lib.types.nullOr lib.types.str;
        default = null;
      };
    };
  };

  config = lib.mkIf cfg.enable {
    networking.firewall.checkReversePath = lib.mkDefault "loose";

    networking.wireguard.enable = lib.mkIf cfg.wireguard.enable true;

    networking.wg-quick.interfaces = lib.mkIf (cfg.wireguard.enable && cfg.wireguard.configFile != null) {
      ${cfg.wireguard.interface} = {
        configFile = cfg.wireguard.configFile;
        autostart = false;
      };
    };

    services.tailscale = lib.mkIf cfg.tailscale.enable {
      enable = true;
      useRoutingFeatures = lib.mkDefault "client";
      openFirewall = true;
    };

    systemd.services.tailscaled.wantedBy = lib.mkIf (cfg.tailscale.enable && !cfg.tailscale.autostart) (lib.mkForce []);

    services.openvpn.servers = lib.mkIf (cfg.openvpn.enable && cfg.openvpn.configFile != null) {
      ${cfg.openvpn.profileName} = {
        config = ''
          config ${cfg.openvpn.configFile}
          script-security 2
          up ${pkgs.update-systemd-resolved}/libexec/openvpn/update-systemd-resolved
          up-restart
          down ${pkgs.update-systemd-resolved}/libexec/openvpn/update-systemd-resolved
          down-pre
        '';
        autoStart = false;
        updateResolvConf = false;
      };
    };

    systemd.services."openvpn-${cfg.openvpn.profileName}".path = lib.mkIf (cfg.openvpn.enable && cfg.openvpn.configFile != null) [
      pkgs.update-systemd-resolved
      pkgs.systemd
    ];

    security.sudo.extraRules = [{
      groups = [ "wheel" ];
      commands = map (choice: { command = "${vpnSwitch}/bin/vpn-switch ${choice}"; options = [ "NOPASSWD" ]; }) [ "on" "off" ];
    }];

    environment.systemPackages =
      [ vpnSwitch ]
      ++ lib.optionals cfg.wireguard.enable [ pkgs.wireguard-tools ]
      ++ lib.optionals cfg.openvpn.enable [ pkgs.openvpn pkgs.update-systemd-resolved ];
  };
}
