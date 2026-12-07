# networkd, resolved, iwd & BlueZ

NetworkManager is disabled; `systemd-networkd` handles DHCP/IPv4/IPv6 addressing and `systemd-resolved` handles DNS.

## Inspection Commands

::figure linux-net-stack

```sh
networkctl status
resolvectl status
```

## iwd (`iwctl`)

```sh
iwctl device list
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "<SSID>"
```

Verify Wi-Fi hardware compatibility (e.g., Intel AX201 on ThinkPad T14 Gen 2) on the live target before finalizing host-specific wireless options.

## BlueZ (`bluetoothctl`)

```sh
bluetoothctl list
bluetoothctl power on
bluetoothctl scan on
bluetoothctl pair <MAC>
bluetoothctl trust <MAC>
bluetoothctl connect <MAC>
```
