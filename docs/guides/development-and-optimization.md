# Development Environments and System Optimization Guide

- **Status:** Draft technical guide (awaiting Nix/Linux builder D5 and T14 baseline measurements).
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 10, 11, 35, 37.

---

## 1. Reproducible Nix Development Shells (`devshells/`)

Language toolchains, compilers, and research tools will live in per-project `devShells` and opt-in `profiles/` rather than the global base system:

| Domain (§37) | Scope / Toolchain | Isolation & Notes |
| --- | --- | --- |
| **C / C++** | `gcc`/`clang`, `cmake`, `ninja`, `pkg-config`, `gdb`, `valgrind` | Project `flake.nix` + `nix-direnv` |
| **Rust & WebAssembly** | `rustc`, `cargo`, `rust-analyzer`, `clippy`, `wasm32-unknown-unknown`, `wasmtime` | Project `devShell` (avoid global `rustup` drift) |
| **Go** | `go`, `gopls`, `delve` | Project `devShell` |
| **Python** | `python3`, stdlib-first; isolated venv/Nix packages only where justified | Project `devShell` |
| **ARM / MIPS / x86 Assembly** | Cross binutils/GCC (`aarch64`, `arm-none-eabi`, `mips`), `qemu-user`, `qemu-system` | Project `devShell` |
| **Kernel & Bare-Metal** | Kernel headers, `flex`, `bison`, `bc`, `elfutils`, `qemu-system` | Project `devShell` + QEMU boot |
| **Hardware & Firmware** | `openocd`, `picotool`, `esptool`, `sigrok`, `minicom` | Opt-in `embedded` profile (`dialout` + narrow udev rules) |
| **Cybersecurity** | `gdb` + `pwndbg`, `ghidra`, `radare2`, `binwalk`, `wireshark` | Opt-in `security-research` profile; vulnerable targets in isolated libvirt VMs only |
| **Virtualization** | `libvirt`, `qemu`, `virt-manager`, rootless `podman` | Opt-in `virtualisation` profile |
| **Electronics (KiCad)** | `kicad` | Opt-in `electronics` profile |

---

## 2. ThinkPad T14 Gen 2 Intel Optimization Checklist

Target hardware: Lenovo ThinkPad T14 Gen 2 Intel, 24 GB RAM, Intel Iris Xe integrated graphics.

### Memory & Userspace Targets (§10)
- **Full graphical idle target:** `~1.5 GiB` (`<= 2.0 GiB` acceptance ceiling), measured via `MemTotal - MemAvailable`.
- **Compositor PSS:** `<= 256 MiB`; **Quickshell UI PSS:** `<= 256 MiB`; **Support services PSS:** `<= 256 MiB`, measured via `/proc/<pid>/smaps_rollup`.
- **iGPU & shared DRAM:** Measured separately; never double-counted against process PSS.

### Evaluation Rules (§37)
1. **Audit systemd units:** Disable unused desktop/printing/discovery daemons by default; verify boot critical path with `systemd-analyze blame`.
2. **Power & thermal:** Evaluate `thermald`, `power-profiles-daemon` vs `tlp`, Intel P-state governor, and `s2idle` vs `deep` sleep battery drain on the T14.
3. **Graphics:** Verify Intel Iris Xe media/VA-API acceleration (`intel-media-driver`) and Quickshell frame pacing without always-on full-screen blur.
4. **Measure before claiming:** Every kernel, scheduler, `zram`, or filesystem tuning change must record before/after idle RAM, CPU/GPU wakeups, latency, and battery draw.
5. **Security boundary:** Never disable ASLR, SMEP/SMAP, firewall rules, or kernel mitigations merely to save memory or improve benchmark numbers.
