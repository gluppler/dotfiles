{ config, lib, pkgs, ... }:

let
  cfg = config.networking.vpnAlternatives;
  vpnSwitch = pkgs.writeShellScriptBin "vpn-switch" ''
    set -euo pipefail
    cmd="''${1:-status}"
    wg_unit="wg-quick-${cfg.wireguard.interface}.service"
    ovpn_unit="openvpn-${cfg.openvpn.profileName}.service"

    stop_all_vpns() {
      local unit
      while IFS= read -r unit; do
        if [ -n "$unit" ]; then
          systemctl stop "$unit"
        fi
      done < <(systemctl list-units --type=service --state=active,activating --no-legend --plain 'wg-quick-*.service' 'openvpn-*.service' 'tailscaled.service' | awk '{print $1}')
    }

    case "$cmd" in
      status)
        active_units=$(systemctl list-units --type=service --state=active,activating --no-legend --plain 'wg-quick-*.service' 'openvpn-*.service' 'tailscaled.service' | awk '{print $1}')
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
        stop_all_vpns
        systemctl start "wg-quick-$iface.service"
        ;;
      tailscale)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        stop_all_vpns
        systemctl start tailscaled.service
        tailscale status || true
        ;;
      openvpn)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        profile="''${2:-${cfg.openvpn.profileName}}"
        stop_all_vpns
        systemctl start "openvpn-$profile.service"
        ;;
      off)
        if [ "$(id -u)" -ne 0 ]; then
          exec sudo "$0" "$@"
        fi
        stop_all_vpns
        ;;
      *)
        printf "usage: vpn-switch {status|wireguard [iface]|tailscale|openvpn [profile]|off}\n" >&2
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

    environment.systemPackages =
      [ vpnSwitch ]
      ++ lib.optionals cfg.wireguard.enable [ pkgs.wireguard-tools ]
      ++ lib.optionals cfg.openvpn.enable [ pkgs.openvpn pkgs.update-systemd-resolved ];
  };
}
