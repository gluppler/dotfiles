# systemd, networking, iwd, BlueZ and Tailscale

This note covers the confirmed networking and service-management stack for the NixOS daily driver (`systemd`, `systemd-networkd`, `systemd-resolved`, `iwd`, `BlueZ`, and `Tailscale`).

## Auditing systemd services and resource usage

List running units, check boot/startup critical path, and inspect per-service memory:

```sh
systemctl list-units --type=service --state=running
systemd-analyze time
systemd-analyze blame
systemctl status <unit>
```

Read `/proc/<pid>/smaps_rollup` (`Pss`, `Private_Clean`, `Private_Dirty`) to measure actual process Proportional Set Size without double-counting shared pages.

## systemd-networkd and systemd-resolved

Inspect link state, routing, and DNS resolution:

```sh
networkctl status
resolvectl status
resolvectl query example.com
```

When pairing `systemd-networkd` with `iwd` for Wi-Fi, let `iwd` manage wireless association while `systemd-networkd` handles DHCP/IPv4/IPv6 addressing and `systemd-resolved` handles DNS.

## iwd (`iwctl`)

Manage wireless interfaces interactively or via one-shot commands:

```sh
iwctl device list
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "<SSID>"
```

Verify Wi-Fi hardware compatibility (e.g., Intel AX201 on ThinkPad T14 Gen 2) on the live target before finalizing host-specific wireless options.

## BlueZ (`bluetoothctl`)

Inspect controller and pair/connect devices from the keyboard:

```sh
bluetoothctl list
bluetoothctl power on
bluetoothctl scan on
bluetoothctl pair <MAC>
bluetoothctl trust <MAC>
bluetoothctl connect <MAC>
```

## Tailscale

Connect interactively (`tailscale up` via browser auth) so no auth keys are committed to Git or placed in the Nix store:

```sh
tailscale status
tailscale netcheck
```

Keep `tailscale0` untrusted by default in the firewall (open only the Tailscale UDP port) and verify MagicDNS resolution alongside `systemd-resolved` in VM tests.
