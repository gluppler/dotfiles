# systemd Units & Journal Diagnostics

```sh
systemctl status
systemctl --failed
systemctl --user status
journalctl -b -p err..alert
journalctl -u systemd-networkd --no-pager -n 50
```

Keep optional background units disabled (`wantedBy = lib.mkForce []` when not needed at boot) so idle memory remains in the sub-GiB MiB range.
