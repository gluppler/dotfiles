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
| `native` | Clang, clangd, LLVM, LLD, CMake, Make, Ninja and GDB for C and C++. Use NASM for x86 or [llvm-mc](https://llvm.org/docs/CommandGuide/llvm-mc.html) with `--triple=arm-none-eabi` or `--triple=mips-none-elf` for assembly. |
| `nix` | nixd for work on flakes and Nix modules. |
| `kernel` | GCC, binutils, and the build dependencies for a separately supplied Linux source tree. |
| `wasm` | Freestanding WebAssembly with `clang --target=wasm32`, `wasm-ld` and WABT. The [cross-compiler](https://clang.llvm.org/docs/CrossCompilation.html) skips the x86 wrapper. Supply a target sysroot if your program uses a C library. |
| `rust`, `go`, `python` | Rust with a host linker for executables and [Cargo build scripts](https://doc.rust-lang.org/cargo/reference/build-scripts.html), rust-analyzer and GDB. Go includes gopls and Delve. Python includes Pyright. |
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
a definition, `Ctrl+o` to return, or `Space c d` to read a diagnostic.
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
| `Space c d` | Read diagnostics on the current line |
| `Space s d`, `Space x x` | List diagnostics |
| `Space g g` | Open Lazygit |
| `]h`, `[h`, `Space g h p` | Next or previous change, preview it |
| `Shift+h`, `Shift+l` | Previous or next buffer |
| `Ctrl+h`, `Ctrl+j`, `Ctrl+k`, `Ctrl+l` | Move between splits |

The completion menu opens while you type. Press `Enter` to accept an
item and `Ctrl+n` or `Ctrl+p` to move through the list.

### Debug a local program

Nix supplies [nvim-dap](https://github.com/mfussenegger/nvim-dap)
and [its panels](https://github.com/rcarriga/nvim-dap-ui). They load
on the first debugger command. The stock editor calls GDB and
[Delve](https://github.com/go-delve/delve/blob/master/Documentation/api/dap/README.md)
directly from the Nix store. If you set `workstation.development.enable = false;`,
start Neovim in the matching `native`, `rust`, `go`, `embedded` or
`zephyr` shell to put the debugger on its path.

Start Neovim in the project directory and open a source file. For C or
C++, build with `-g -O0`. For Rust, build with `cargo build` and use the
binary in `target/debug/`. For Go, open a file in the `main` package.
Delve builds the package containing that file with debug information.

Set a breakpoint with `Space d b` and start with `Space d c`. For C, C++,
and Rust, enter the path to the executable when GDB prompts for it.
Inspect the stack and variables in the debugger panels. Press `Space d c`
again to resume.

| Keys | Action |
| --- | --- |
| `Space d b`, `Space d B` | Toggle a breakpoint or set a conditional breakpoint |
| `Space d c`, `Space d a`, `Space d l` | Run or continue, run with arguments, or repeat the last session |
| `Space d i`, `Space d O`, `Space d o` | Step into, over, or out |
| `Space d j`, `Space d k` | Move down or up the call stack |
| `Space d P`, `Space d t` | Pause or end the session |
| `Space d C`, `Space d g` | Run to the cursor or jump without executing, if the adapter supports it |
| `Space d s`, `Space d w` | Show the session name or inspect the value under the cursor |
| `Space d u`, `Space d r`, `Space d e` | Toggle panels, toggle the debugger REPL, or evaluate an expression |

With `Space d a`, press `Enter` at the empty prompt to keep the project's
arguments. Type a replacement such as `--name "two words"` or press `Esc`
to cancel. The debugger still resolves the project's launch inputs.
While a session is active, `Space d a` leaves it alone. Use `Space d c`
to continue it or `Space d t` to finish it before changing arguments.

Use `Space d` to see all debugger keys. Use `:DapShowLog` after trying
a debug session to inspect the adapter log.

### Attach to an Arm board

Use a board and probe supported by OpenOCD. Keep the exact, unstripped ELF
for the firmware on the board. From the `embedded` development shell,
start `openocd -f /path/to/board.cfg` with your board configuration.

For a Zephyr board that supports the OpenOCD runner, enter the `zephyr`
development shell from the Zephyr application directory. Use the board's
configured runner to build and flash the firmware when needed. Start its
local GDB server from the same shell. [Zephyr West debugging](https://docs.zephyrproject.org/latest/develop/west/build-flash-debug.html#debugging-west-debug-west-debugserver)

```sh
west debugserver -d build -r openocd
```

1. Leave the GDB server running and open the firmware source in Neovim.
2. Set a breakpoint with `Space d b`. Run `:DapAttachArm` and enter the
   firmware ELF and OpenOCD's GDB port. The default port is `3333`.
   For a Zephyr build in the application directory, the default ELF is
   `build/zephyr/zephyr.elf`.
3. Press `Space d c` from the source window to resume the board. Press
   `Space d t` to detach. Stop OpenOCD in the shell when you finish.

Neovim uses the Nix-managed Python-enabled GDB with Arm target support.
OpenOCD handles board access. [GDB DAP attach parameters](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Debug-Adapter-Protocol.html)
