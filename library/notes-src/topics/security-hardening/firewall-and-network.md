# Firewall, Sockets & VPN Isolation

Verify active `nftables` rules and listening sockets:

```sh
sudo nft list ruleset
ss -tulnp
```

Keep inbound ports closed by default. When using Tailscale as a fallback VPN, open only its UDP port and leave `tailscale0` untrusted in the firewall so local services still require explicit rules. When switching between WireGuard, Tailscale, and OpenVPN via `vpn-switch`, verify only the intended tunnel interface is active (`ip addr`, `resolvectl status`).
