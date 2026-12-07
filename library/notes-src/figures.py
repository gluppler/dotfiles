"""Offline animated SVG figures for mechanism-teaching note pages."""

import html

SVG_CSS = (
    "<style>"
    ".nf-box{fill:#0a0a0a;stroke:var(--fg);stroke-width:1.4}"
    ".nf-sub{fill:#141414;stroke:var(--dim);stroke-width:1.1}"
    ".nf-wire{fill:none;stroke:var(--dim);stroke-width:1.4}"
    ".nf-flow{fill:none;stroke:var(--fg);stroke-width:2;stroke-dasharray:6 10;animation:nf-flow 1.8s linear infinite}"
    ".nf-pulse{fill:none;stroke:var(--fg);stroke-width:1.8;animation:nf-pulse 2.2s ease-in-out infinite}"
    ".nf-t{fill:var(--fg);font:12.5px monospace}"
    ".nf-s{fill:var(--dim);font:11px monospace}"
    "@keyframes nf-flow{from{stroke-dashoffset:0}to{stroke-dashoffset:-32}}"
    "@keyframes nf-pulse{0%,100%{opacity:.35}50%{opacity:1}}"
    "</style>"
)


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _box(x: int, y: int, w: int, h: int, title: str, sub: str = "", cls: str = "nf-box") -> str:
    cx = x + w // 2
    ty = y + (h // 2 + 4 if not sub else h // 2 - 4)
    parts = [
        f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>',
        f'<text class="nf-t" x="{cx}" y="{ty}" text-anchor="middle">{_esc(title)}</text>',
    ]
    if sub:
        parts.append(f'<text class="nf-s" x="{cx}" y="{y + h // 2 + 13}" text-anchor="middle">{_esc(sub)}</text>')
    return "".join(parts)


def _edge(x1: int, y1: int, x2: int, y2: int, label: str = "", flow: bool = True) -> str:
    cls = "nf-flow" if flow else "nf-wire"
    parts = [f'<path class="{cls}" d="M {x1} {y1} L {x2} {y2}"/>']
    if label:
        mx, my = (x1 + x2) // 2, min(y1, y2) - 7
        parts.append(f'<text class="nf-s" x="{mx}" y="{my}" text-anchor="middle">{_esc(label)}</text>')
    return "".join(parts)


def _wrap(title: str, caption: str, height: int, body: list[str]) -> str:
    sid = _esc(title.lower().replace(" ", "-"))
    return (
        f'<figure><svg viewBox="0 0 880 {height}" width="880" height="{height}" role="img" aria-labelledby="{sid}">'
        f'<title id="{sid}">{_esc(title)}</title>'
        f"{SVG_CSS}{''.join(body)}</svg>"
        f"<figcaption>{_esc(caption)}</figcaption></figure>"
    )


def _stages(items: list[tuple[str, str]], y: int = 58, bw: int = 132, bh: int = 56, gap: int = 34) -> list[str]:
    total = len(items) * bw + (len(items) - 1) * gap
    x0 = (880 - total) // 2
    out = []
    for idx, (title, sub) in enumerate(items):
        x = x0 + idx * (bw + gap)
        out.append(_box(x, y, bw, bh, title, sub))
        if idx + 1 < len(items):
            out.append(_edge(x + bw, y + bh // 2, x + bw + gap, y + bh // 2))
    return out


def _pipeline_hazards() -> str:
    body = _stages([
        ("IF", "Fetch PC"),
        ("ID", "Decode / Regs"),
        ("EX", "ALU / Branch"),
        ("MEM", "L1 Data"),
        ("WB", "Writeback"),
    ], y=38, bw=128, gap=36)
    ex_x = (880 - (5 * 128 + 4 * 36)) // 2 + 2 * 164 + 64
    mem_x = ex_x + 164
    body.append(f'<path class="nf-flow" d="M {mem_x} 94 L {mem_x} 138 L {ex_x} 138 L {ex_x} 94"/>')
    body.append(f'<text class="nf-s" x="{(ex_x + mem_x) // 2}" y="156" text-anchor="middle">EX/MEM forwarding bypass (avoids stall)</text>')
    return _wrap(
        "Five-stage pipeline with forwarding",
        "Instructions stream across IF -> ID -> EX -> MEM -> WB while EX/MEM forwarding returns ALU results before writeback.",
        175,
        body,
    )


def _mesi_hierarchy() -> str:
    body = [
        _box(90, 26, 170, 52, "Core 0 / L1", "~1 ns | 32-64 KiB"),
        _box(355, 26, 170, 52, "Core 1 / L1", "~1 ns | MESI: S/E/M/I"),
        _box(620, 26, 170, 52, "Core N / L1", "~1 ns | store buffer"),
        _edge(175, 78, 175, 108),
        _edge(440, 78, 440, 108),
        _edge(705, 78, 705, 108),
        '<path class="nf-flow" d="M 140 108 L 740 108"/>',
        '<text class="nf-s" x="440" y="125" text-anchor="middle">cache-line coherence / invalidate bus (64 B lines)</text>',
        _box(240, 134, 400, 48, "Shared L3 + DRAM Controller", "L3 ~10-20 ns | DRAM ~60-100 ns", "nf-sub"),
    ]
    return _wrap(
        "Cache hierarchy and MESI coherence",
        "Private L1 caches trade invalidations across the 64-byte coherence bus before misses fall through to shared L3 and DRAM.",
        200,
        body,
    )


def _serial_buses() -> str:
    body = [
        _box(36, 26, 244, 108, "SPI (Full Duplex)", "SCLK + MOSI + MISO + CS"),
        '<path class="nf-flow" d="M 56 108 L 260 108"/>',
        _box(318, 26, 244, 108, "I2C (Open-Drain)", "SCL + SDA (pull-ups, ACK)"),
        '<path class="nf-flow" d="M 338 108 L 542 108"/>',
        _box(600, 26, 244, 108, "UART (Async)", "TX -> RX, 8N1 start/stop"),
        '<path class="nf-flow" d="M 620 108 L 824 108"/>',
    ]
    return _wrap(
        "SPI I2C and UART bus signalling",
        "SPI clocks full-duplex frames per chip-select, I2C shares open-drain SCL/SDA with ACK bits, and UART frames bytes asynchronously.",
        152,
        body,
    )


def _nixos_boot_chain() -> str:
    body = _stages([
        ("UEFI Firmware", "NVMe0n1p1 ESP"),
        ("Limine Loader", "10 gens / recovery"),
        ("Initrd + Kernel", "NixOS 26.05"),
        ("Rootfs + Store", "Btrfs / /nix /home"),
    ], y=46, bw=164, gap=36)
    return _wrap(
        "NixOS UEFI and Limine boot chain",
        "UEFI hands off to Limine on the FAT32 ESP, which selects either the default Niri generation or recovery target on Btrfs.",
        142,
        body,
    )


def _wayland_scanout() -> str:
    body = _stages([
        ("Wayland Client", "SHM / dmabuf buffer"),
        ("Niri Compositor", "wl_surface + layer"),
        ("DRM / KMS", "atomic CRTC commit"),
        ("Panel Scanout", "tear-free vblank"),
    ], y=46, bw=164, gap=36)
    return _wrap(
        "Wayland client to DRM scanout pipeline",
        "Clients attach surfaces and layer-shell panels to Niri, which submits atomic DRM/KMS commits synchronized to display vblank.",
        142,
        body,
    )


def _luks2_kdf() -> str:
    body = _stages([
        ("Passphrase", "User secret input"),
        ("Argon2id KDF", "Memory-hard hash"),
        ("LUKS2 Keyslot", "Unwraps volume key"),
        ("dm-crypt", "AES-XTS sector I/O"),
    ], y=46, bw=164, gap=36)
    return _wrap(
        "LUKS2 keyslot derivation and dm-crypt",
        "Argon2id hardens the passphrase before unwrapping the master key in a LUKS2 keyslot for inline AES-XTS block encryption.",
        142,
        body,
    )


def _raft_quorum() -> str:
    body = [
        _box(40, 62, 148, 54, "Client Write", "cmd -> Leader"),
        _edge(188, 89, 254, 89, "1. append"),
        _box(254, 56, 176, 66, "Raft Leader", "term T, log[idx]"),
        _edge(430, 74, 580, 42, "AppendEntries"),
        _edge(430, 104, 580, 134, "AppendEntries"),
        _box(580, 18, 224, 48, "Follower A (ACK)", "quorum 2 of 3"),
        _box(580, 110, 224, 48, "Follower B (ACK)", "committed -> apply", "nf-sub"),
    ]
    return _wrap(
        "Raft leader replication and quorum commit",
        "A write is committed only after the leader replicates AppendEntries to a strict majority of followers and advances commitIndex.",
        178,
        body,
    )


def _linux_net_stack() -> str:
    body = _stages([
        ("Userspace App", "DNS + sockets"),
        ("systemd-resolved", "127.0.0.53 stub"),
        ("systemd-networkd", "links & routes"),
        ("iwd / WireGuard", "802.11 / wg0 NIC"),
    ], y=46, bw=164, gap=36)
    return _wrap(
        "Linux networkd resolved and iwd stack",
        "Applications query resolved on loopback while networkd configures IP/routing over iwd wireless stations and WireGuard tunnels.",
        142,
        body,
    )


def _debug_probes() -> str:
    body = [
        _box(46, 52, 180, 62, "Host GDB / probe-rs", "OpenOCD / ELF symbols"),
        _edge(226, 83, 330, 83, "USB"),
        _box(330, 52, 180, 62, "Debug Probe", "SWDIO / SWCLK / UART"),
        _edge(510, 70, 620, 46, "SWD 2-pin"),
        _edge(510, 96, 620, 120, "TX / RX"),
        _box(620, 20, 210, 48, "Target CoreSight DAP", "halt, step, mem R/W"),
        _box(620, 96, 210, 48, "Target UART Console", "boot & panic logs", "nf-sub"),
    ]
    return _wrap(
        "SWD and UART hardware debug path",
        "A two-wire SWD probe drives the target CoreSight debug access port for breakpoints while UART captures early serial console logs.",
        166,
        body,
    )


def _packet_encap() -> str:
    body = [
        _box(34, 24, 812, 122, "", "", "nf-sub"),
        '<text class="nf-s" x="52" y="44">L2 Ethernet Frame (MAC hdr + FCS)</text>',
        _box(64, 54, 752, 78, "", ""),
        '<text class="nf-s" x="82" y="74">L3 IP Packet (Src/Dst IP + TTL)</text>',
        _box(94, 82, 692, 38, "L4 TCP/UDP Segment  |  Application Payload", ""),
        '<path class="nf-flow" d="M 44 162 L 836 162"/>',
        '<text class="nf-s" x="440" y="178" text-anchor="middle">wire transmission -> L2 strip -> L3 route -> L4 port demux</text>',
    ]
    return _wrap(
        "Packet encapsulation across L2 L3 and L4",
        "Each protocol layer wraps the inner payload with addressing headers on egress and peels them back up the stack on ingress.",
        192,
        body,
    )


FIGURES = {
    "pipeline-hazards": _pipeline_hazards,
    "mesi-hierarchy": _mesi_hierarchy,
    "serial-buses": _serial_buses,
    "nixos-boot-chain": _nixos_boot_chain,
    "wayland-scanout": _wayland_scanout,
    "luks2-kdf": _luks2_kdf,
    "raft-quorum": _raft_quorum,
    "linux-net-stack": _linux_net_stack,
    "debug-probes": _debug_probes,
    "packet-encap": _packet_encap,
}


def render(key: str) -> str:
    if key not in FIGURES:
        raise ValueError(f"Unknown note figure: {key}")
    return FIGURES[key]()
