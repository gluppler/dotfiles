# Development environments

Everyday tools are on every user's `PATH`: GCC as `cc`, Clang and clangd,
Make, CMake, Ninja, pkg-config, GDB, NASM, Go with gopls, Rust with Cargo,
rustfmt, Clippy and rust-analyzer, Python, and KiCad with its symbol,
footprint and 3D model libraries. Set
`workstation.development.enable = false;` in `machine.nix` to leave them out.

Open a dev shell from the dotfiles checkout on x86-64 Linux for a
specialised kit. For example, `nix develop ~/dotfiles#embedded` enters the
ARM and RISC-V embedded environment. The flake lock pins every toolchain.
The desktop configuration and its running services stay independent of
these shells.

| Shell | Tools and use |
| --- | --- |
| `native` | Clang, clangd, LLVM, LLD, CMake, Make, Ninja, and GDB for C, C++, and x86, ARM, or MIPS assembly. Select a target with the toolchain's target flags. Bring the target's runtime or sysroot when linking against it. |
| `nix` | nixd for work on flakes and Nix modules. |
| `kernel` | GCC, binutils, and the build dependencies for a separately supplied Linux source tree. |
| `wasm` | Clang, LLD, and WABT for WebAssembly object files, disassembly, and interpreter tests. |
| `rust`, `go`, `python` | Rust with rust-analyzer, Go with gopls, or Python with Pyright. |
| `electronics` | OpenOCD and Sigrok's CLI for attached debug adapters and instruments. |
| `embedded` | Arm GNU Toolchain (`arm-none-eabi-gcc` and its GDB), the RISC-V `riscv32-none-elf-gcc`, OpenOCD, probe-rs, dfu-util and picocom for bare-metal C and assembly on Cortex-M and RISC-V boards. |
| `rust-embedded` | Stable Rust from the pinned [rust-overlay](https://github.com/oxalica/rust-overlay) with the `thumbv6m`, `thumbv7m`, `thumbv7em` (soft and hard float), `thumbv8m.main` and `riscv32imc`/`riscv32imac` targets, plus probe-rs, flip-link, cargo-binutils and elf2uf2-rs. |
| `zephyr` | West, CMake, Ninja, dtc, gperf and Zephyr's Python dependencies, with `ZEPHYR_TOOLCHAIN_VARIANT=gnuarmemb` pointing at the Arm GNU Toolchain. Run `west init` and `west update` in your workspace to fetch Zephyr itself. |
| `virtualization` | QEMU tools for development on x86-64 Linux. |
| `network` | iproute2, ethtool, and tcpdump for diagnostics and authorized traffic inspection. |

Exit the shell to return to the ordinary desktop environment. Nix can reuse
cached toolchain packages the next time you open that shell.

## Neovim in a project

Open the project directory and start Neovim inside its development shell.
For a Go project with a `go.mod`, run the following command with the path
to your dotfiles checkout.

```sh
nix develop /path/to/dotfiles#go --command nvim main.go
```

The [Neovim configuration](../../config/neovim/default.nix) looks for
the server on the shell's path and a matching project file. Use
`:checkhealth vim.lsp` to inspect the attached client. Press `gd` to follow
a definition, `Ctrl+o` to return, or `Space d` to read a diagnostic.
[Neovim's LSP manual](https://neovim.io/doc/user/lsp.html) covers the
other mappings.

For automatic shell entry, use [nix-direnv](https://github.com/nix-community/nix-direnv)
with `use flake` in the project's `.envrc`. Review that file and the
project flake before running `direnv allow` in the project. The first
activation may download tools. The desktop already includes the
[mini.base16 palette](https://nvim-mini.org/mini.nvim/doc/mini-base16.html)
and parsers for shell, C, C++, Go, Nix, Python, Rust, CMake, Make, Lua,
devicetree and Kconfig.

### Keys

Press `Space` and wait to see every shortcut. The layout follows
[LazyVim](https://www.lazyvim.org/keymaps), with each plugin installed by
Nix, so nothing downloads on first start.

| Keys | Action |
| --- | --- |
| `Space Space`, `Space f f` | Find a file in the project |
| `Space /` | Search text in the project |
| `Space ,` | Switch buffer |
| `Space e` | Open the file explorer |
| `Space f r` | Open a recent file |
| `gd`, `gr`, `gI`, `gy` | Definition, references, implementation, type |
| `K` | Show documentation for the symbol under the cursor |
| `Space c a`, `Space c r` | Code action, rename |
| `Space c f` | Format. C, C++, Go and Rust also format on save |
| `Space s d`, `Space x x` | List diagnostics |
| `Space g g` | Open Lazygit |
| `]h`, `[h`, `Space g h p` | Next or previous change, preview it |
| `Shift+h`, `Shift+l` | Previous or next buffer |
| `Ctrl+h`, `j`, `k`, `l` | Move between splits |

The completion menu opens while you type. Press `Enter` to accept an
item and `Ctrl+n` or `Ctrl+p` to move through the list.
