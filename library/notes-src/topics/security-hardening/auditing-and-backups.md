# SSH Keys, Backups & Isolated Labs

## SSH Keys

Generate Ed25519 keys for key-only SSH (keep private keys out of Git and `/nix/store`):

```sh
ssh-keygen -t ed25519 -C "<label>"
```

## Encrypted Backups (`restic`)

Verify `restic` snapshots and test-restore a sample path regularly:

```sh
restic snapshots
restic restore latest --target /tmp/restore-check --include <path>
```

## Isolated Cybersecurity & Hardware Labs

Run vulnerable cybersecurity/malware labs only inside isolated `libvirt` VM networks separated from personal data and host credentials.
