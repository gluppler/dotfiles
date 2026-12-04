# Security hardening, LUKS2, firewall and backups

This note covers offline Linux and NixOS security verification commands. Never disable security protections solely to reduce memory or improve benchmark scores.

## LUKS2 disk encryption

Inspect header, keyslots, and cipher parameters without modifying the device:

```sh
sudo cryptsetup luksDump /dev/<luks-part>
```

## Firewall and network exposure

Verify active `nftables` rules and listening sockets:

```sh
sudo nft list ruleset
ss -tulnp
```

Keep inbound ports closed by default; when using Tailscale, open only its UDP port and leave `tailscale0` untrusted so services still require explicit rules.

## SSH and user keys

Generate Ed25519 keys for key-only SSH (keep private keys out of Git and `/nix/store`):

```sh
ssh-keygen -t ed25519 -C "<label>"
```

## Debugging vs kernel hardening

Check `yama` ptrace scope when `gdb` or `pwndbg` attaches to running processes:

```sh
sysctl kernel.yama.ptrace_scope
```

Test any sysctl hardening against GDB, virtualization, and hardware probes before enabling it globally.

## Encrypted backups and isolated labs (`restic`, `libvirt`)

Verify `restic` snapshots and test-restore a sample path:

```sh
restic snapshots
restic restore latest --target /tmp/restore-check --include <path>
```

Run vulnerable cybersecurity/malware labs only inside isolated `libvirt` VM networks separated from personal data.
