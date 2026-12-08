# Development environments and performance verification

The workstation flake manages the desktop. The development shells below
describe planned toolchains. The ThinkPad hardware inventory is recorded,
and physical performance acceptance is still pending.

---

## Planned development shells

Use per-project `devShells` for language toolchains and opt-in host profiles
for tools that need system services, devices, or permissions.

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

## Verify performance on the ThinkPad

Use the Intel ThinkPad T14 Gen 2 and record its actual memory and GPU.
The inventory of the installed NixOS system reports 16 GB RAM.
[ThinkPad hardware inventory](../engineering/t14-hardware-discovery.md)

Use [Decision 0019](../decisions.md#0019--rejection-of-500-mib--384640-mib-ram-floors-and-mandate-for-kib-level-footprint-overhaul-owner-directive-2026-12-07)
for current resource requirements. Earlier figures are historical
comparison points. Keep Niri and Quickshell, the same desktop functions,
and the same visual and motion settings in both runs. Final acceptance
requires authorized physical hardware testing.

### Match the workload

1. Record the exact system build, kernel, display resolution and refresh
   rate, renderer, power source and profile, enabled services, and theme
   settings. Use the same setup before and after each change.
2. Measure the graphical session after a fixed settling period for idle.
   Repeat the sample with the same duration and report the sample count
   and range.
3. Repeat the same active keyboard sequence with the Command Menu open and
   foot, tmux, Zsh, Neovim, and Yazi active. Track browser workloads, VMs,
   and other heavier applications in separate runs.
4. Repeat cold startup, sustained use, and battery measurements. Check
   frame pacing and input responsiveness under the same interactions.
   Use the shared VM for preliminary checks and record its renderer and
   architecture in the result.

### Record and compare the counters

| Measure | Evidence |
| --- | --- |
| Whole-system memory in KiB | `MemTotal - MemAvailable` from `/proc/meminfo`. Record `MemAvailable`, reclaimable cache, `Slab`, `SReclaimable`, `SUnreclaim`, `PageTables`, `KernelStack`, `Shmem`, and swap separately. |
| Process memory in KiB | `Pss`, `Pss_Anon`, `Pss_File`, `Pss_Shmem`, and private memory from `/proc/<pid>/smaps_rollup` when exported. Account for Niri, Quickshell, and the same support service group in both runs. |
| Integrated graphics | GPU load, frame times, and available allocation counters. Report shared GPU memory separately to avoid counting the same RAM twice. |
| Responsiveness and system load | CPU use, wakeups, startup and input latency, disk activity, and long-duration memory growth. |
| Power and thermal behavior | Battery draw, GPU activity, thermals, and suspend and resume behavior under the recorded power profile. |

Mark unavailable counters with the reason. Keep process PSS out of the
whole-system total. Compare savings against responsiveness, power, and
visual quality before accepting a change.

Evaluate kernel, `zram`, filesystem, and daemon changes separately.
Use `systemd-analyze blame` to identify boot delays, then measure services
under the matched desktop workload. Keep the session capabilities,
firewall, and kernel protections enabled throughout the comparison.
