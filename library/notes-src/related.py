ARM = ('arm-reference/latest_aarch64/index.html', "Jon's Arm Reference: every AArch64 instruction")
ARM_HOME = ('arm-reference/index.html', "Jon's Arm Reference")
C = ('c-reference/index.html', 'C Reference')
CPP = ('cpp-reference/index.html', 'C++ Reference')
GO = ('go-reference/index.html', 'Go Reference')
RUST = ('rust-reference/index.html', 'Rust Reference')
EMBEDDED_BOOK = ('rust-reference/embedded-book/index.html', 'The Embedded Rust Book')
ELEC = ('electronics/00-contents.html', 'Electronics guide')

RELATED = {
    'assembly': [
        ARM,
        ('go-reference/assembler.html', "Go: a quick guide to Go's assembler"),
        ('rust-reference/reference/inline-assembly.html', 'Rust Reference: inline assembly'),
        ('rust-reference/core/arch/index.html', 'Rust core::arch: SIMD and CPU intrinsics'),
        ('c-reference/language/asm.html', 'C: inline assembly'),
        ('cpp-reference/language/asm.html', 'C++: the asm declaration'),
        ('computer-architecture-reference/index.html', 'Computer Architecture Reference'),
    ],
    'computer-architecture': [
        ARM,
        ('assembly-reference/index.html', 'Assembly Reference'),
        ('go-reference/memory.html', 'The Go memory model'),
        ('rust-reference/nomicon/atomics.html', 'The Rustonomicon: atomics'),
        ('cpp-reference/atomic.html', 'C++: atomic operations'),
        ('c-reference/atomic.html', 'C: atomic operations'),
        ('electronics/19-memory.html', 'Electronics guide: memory'),
    ],
    'hardware-optimization': [
        ('computer-architecture-reference/index.html', 'Computer Architecture Reference'),
        ('cpp-reference/memory.html', 'C++: memory management'),
        ('c-reference/memory.html', 'C: memory management'),
        ('rust-reference/std/sync/index.html', 'Rust std::sync'),
        ('go-reference/pkg/sync/index.html', 'Go sync package'),
        ('nixos-reference/index.html', 'NixOS Reference'),
    ],
    'embedded': [
        ARM_HOME, EMBEDDED_BOOK, C,
        ('zephyr-reference/index.html', 'Zephyr Reference'),
        ('boards-and-cyberdecks-reference/index.html', 'Boards and Cyberdecks Reference'),
        ('electronics/09-interfaces.html', 'Electronics guide: interfaces and buses'),
        ('electronics/18-ics.html', 'Electronics guide: integrated circuits'),
    ],
    'zephyr': [
        C, ARM_HOME, EMBEDDED_BOOK,
        ('embedded-reference/index.html', 'Embedded Reference'),
        ('electronics/09-interfaces.html', 'Electronics guide: interfaces and buses'),
    ],
    'boards-and-cyberdecks': [
        ELEC, ARM_HOME,
        ('embedded-reference/index.html', 'Embedded Reference'),
        ('ports-cables-wireless-reference/index.html', 'Ports, Cables and Wireless Reference'),
        ('electronics/10-pcb.html', 'Electronics guide: PCB design'),
    ],
    'hardware-hacking': [
        ('electronics/09-interfaces.html', 'Electronics guide: interfaces and buses'),
        ('electronics/19-memory.html', 'Electronics guide: memory and flash'),
        ('electronics/22-rf-and-em.html', 'Electronics guide: RF and EM'),
        ('embedded-reference/index.html', 'Embedded Reference'),
        ('assembly-reference/index.html', 'Assembly Reference'),
        ARM_HOME,
    ],
    'kicad': [
        ('electronics/10-pcb.html', 'Electronics guide: PCB design'),
        ('electronics/01-symbols.html', 'Electronics guide: schematic symbols'),
        ('electronics/13-transmission-lines.html', 'Electronics guide: transmission lines'),
        ('boards-and-cyberdecks-reference/index.html', 'Boards and Cyberdecks Reference'),
    ],
    'ports-cables-wireless': [
        ('electronics/09-interfaces.html', 'Electronics guide: interfaces and buses'),
        ('electronics/22-rf-and-em.html', 'Electronics guide: RF and EM'),
        ('electronics/13-transmission-lines.html', 'Electronics guide: transmission lines'),
        ('systemd-network-reference/index.html', 'systemd and Networking Reference'),
        ('secret-knowledge/networks.html', 'The Book of Secret Knowledge: networks'),
    ],
    'python': [
        C, ('c-reference/io.html', 'C: input and output'),
        ('shell-reference/index.html', 'Shell Reference'),
        ('secret-knowledge/one-liners.html', 'The Book of Secret Knowledge: one-liners'),
    ],
    'shell': [
        ('secret-knowledge/shell-tricks.html', 'The Book of Secret Knowledge: shell tricks'),
        ('secret-knowledge/one-liners.html', 'The Book of Secret Knowledge: one-liners'),
        ('secret-knowledge/tools.html', 'The Book of Secret Knowledge: tools'),
        ('rust-reference/std/process/index.html', 'Rust std::process'),
        ('go-reference/pkg/os/exec/index.html', 'Go os/exec package'),
        ('neovim-reference/index.html', 'Neovim Reference'),
    ],
    'neovim': [
        ('shell-reference/index.html', 'Shell Reference'),
        ('secret-knowledge/tools.html', 'The Book of Secret Knowledge: tools'),
        ('nixos-reference/index.html', 'NixOS Reference'),
    ],
    'nixos': [
        ('systemd-network-reference/index.html', 'systemd and Networking Reference'),
        ('security-hardening-reference/index.html', 'Security Hardening Reference'),
        ('hardware-optimization-reference/index.html', 'Hardware Optimization Reference'),
        ('wayland-desktop-reference/index.html', 'Wayland Desktop Reference'),
        ('shell-reference/index.html', 'Shell Reference'),
    ],
    'systemd-network': [
        ('nixos-reference/index.html', 'NixOS Reference'),
        ('security-hardening-reference/index.html', 'Security Hardening Reference'),
        ('secret-knowledge/networks.html', 'The Book of Secret Knowledge: networks'),
        ('secret-knowledge/services.html', 'The Book of Secret Knowledge: services'),
        ('go-reference/pkg/net/index.html', 'Go net package'),
        ('rust-reference/std/net/index.html', 'Rust std::net'),
    ],
    'security-hardening': [
        ('nixos-reference/index.html', 'NixOS Reference'),
        ('systemd-network-reference/index.html', 'systemd and Networking Reference'),
        ('hardware-hacking-reference/index.html', 'Hardware Hacking Reference'),
        ('secret-knowledge/services.html', 'The Book of Secret Knowledge: services'),
        ('secret-knowledge/networks.html', 'The Book of Secret Knowledge: networks'),
    ],
    'wayland-desktop': [
        ('nixos-reference/index.html', 'NixOS Reference'),
        ('systemd-network-reference/index.html', 'systemd and Networking Reference'),
        ('neovim-reference/index.html', 'Neovim Reference'),
        CPP,
    ],
    'system-design': [
        ('go-reference/memory.html', 'The Go memory model'),
        ('rust-reference/std/sync/index.html', 'Rust std::sync'),
        ('cpp-reference/thread.html', 'C++: concurrency support'),
        ('systemd-network-reference/index.html', 'systemd and Networking Reference'),
        GO, RUST,
    ],
}
