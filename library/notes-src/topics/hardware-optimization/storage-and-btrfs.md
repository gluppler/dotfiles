# Btrfs & Block Storage Inspection

Inspect Btrfs allocation, `compress=zstd` ratios, and scrub status:

```sh
sudo btrfs filesystem df /
sudo btrfs filesystem usage /
sudo btrfs scrub status /
lsblk -f
```

## NVMe Health & TRIM

```sh
sudo smartctl -a /dev/nvme0n1
sudo fstrim -v /
```

Verify `noatime` and `compress=zstd` mount options match the declarative host configuration.
