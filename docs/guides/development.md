# Development environments

Open a toolchain from the dotfiles checkout on x86-64 Linux. For example,
`nix develop .#native` enters the C, C++, and assembly environment. The
flake lock pins the toolchain. The desktop configuration and its running
services stay independent of these shells.

| Shell | Tools and use |
| --- | --- |
| `native` | Clang, LLVM, LLD, CMake, Make, Ninja, and GDB for C, C++, and x86, ARM, or MIPS assembly. Select a target with the toolchain's target flags. Bring the target's runtime or sysroot when linking against it. |
| `kernel` | GCC, binutils, and the build dependencies for a separately supplied Linux source tree. |
| `wasm` | Clang, LLD, and WABT for WebAssembly object files, disassembly, and interpreter tests. |
| `rust`, `go`, `python` | Language-specific environments. Use the one your project needs. |
| `electronics` | OpenOCD and Sigrok's CLI for attached debug adapters and instruments. |
| `virtualization` | QEMU tools. Add a VM definition explicitly when you need a guest. |
| `network` | iproute2, ethtool, and tcpdump for diagnostics and authorized traffic inspection. |

Exit the shell to return to the ordinary desktop environment. Nix can reuse
cached toolchain packages the next time you open that shell.
