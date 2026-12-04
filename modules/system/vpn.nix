{ config, lib, pkgs, ... }:

let
  cfg = config.kh.vpn;
  khVpn = pkgs.writeShellScriptBin "kh-vpn" ''
    set -euo pipefail
    cmd="''${1:-status}"
    wg_unit="wg-quick-${cfg.wireguard.interface}"
    ovpn_unit="openvpn-${cfg.openvpn.profileName}"

    case "$cmd" in
      status)
        printf "wireguard (%s): %s\n" "$wg_unit" "$(systemctl is-active "$wg_unit" 2>/dev/null || true)"
        printf "tailscale (tailscaled): %s\n" "$(systemctl is-active tailscaled 2>/dev/null || true)"
        printf "openvpn (%s): %s\n" "$ovpn_unit" "$(systemctl is-active "$ovpn_unit" 2>/dev/null || true)"
        ;;
      wireguard)
        iface="''${2:-${cfg.wireguard.interface}}"
        systemctl stop tailscaled "$ovpn_unit" 2>/dev/null || true
        systemctl start "wg-quick-$iface"
        ;;
      tailscale)
        systemctl stop "$wg_unit" "$ovpn_unit" 2>/dev/null || true
        systemctl start tailscaled
        tailscale status || true
        ;;
      openvpn)
        profile="''${2:-${cfg.openvpn.profileName}}"
        systemctl stop "$wg_unit" tailscaled 2>/dev/null || true
        systemctl start "openvpn-$profile"
        ;;
      off)
        systemctl stop "$wg_unit" tailscaled "$ovpn_unit" 2>/dev/null || true
        ;;
      *)
        printf "usage: kh-vpn {status|wireguard [iface]|tailscale|openvpn [profile]|off}\n" >&2
        exit 2
        ;;
    esac
  '';
in
{
  options.kh.vpn = {
    enable = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Enable Kingdom Hearts multi-client VPN alternatives.";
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
        config = "config ${cfg.openvpn.configFile}";
        autoStart = false;
        updateResolvConf = false;
      };
    };

    environment.systemPackages =
      [ khVpn ]
      ++ lib.optionals cfg.wireguard.enable [ pkgs.wireguard-tools ]
      ++ lib.optionals cfg.openvpn.enable [ pkgs.openvpn pkgs.update-systemd-resolved ];
  };
}
