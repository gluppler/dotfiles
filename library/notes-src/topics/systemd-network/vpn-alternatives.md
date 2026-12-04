# WireGuard, Tailscale & OpenVPN Switching

`modules/system/vpn.nix` configures three mutually-exclusive on-demand VPN client alternatives under `networking.vpnAlternatives`:

- **Primary (`wireguard`):** Default tunnel for laptop, server, and NAS (`wg-quick`, `autostart = false`).
- **Secondary fallback (`tailscale`):** Activated on demand when WireGuard is blocked or inconvenient (`tailscaled.wantedBy` forced empty at boot when `autostart = false`).
- **Tertiary fallback (`openvpn`):** Kept available via `openvpn` + `update-systemd-resolved` (`autoStart = false`, `script-security 2`).

## Mutually-Exclusive Switching (`vpn-switch`)

```sh
vpn-switch status
vpn-switch wireguard
vpn-switch tailscale
vpn-switch openvpn
vpn-switch off
```

`vpn-switch` stops all active `wg-quick-*.service`, `tailscaled.service`, and `openvpn-*.service` units before starting the requested client, keeping credentials and `.conf`/`.ovpn` files out of Git and `/nix/store`.
