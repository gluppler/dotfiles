# Embedded development on NixOS

A firmware build uses tools that run on the host and libraries compiled for the
target. A laptop's C compiler can build a test for a packet parser. Building the
same parser into firmware also requires the target's instruction set, ABI,
startup code and memory layout.

## Build a Zephyr sample

Start in the firmware project that supplies your development shell. If its flake
defines a default shell, run `nix develop` there. For the example below the
environment needs west, Zephyr's Python dependencies, CMake, Ninja, devicetree
tools, a compatible Arm cross-toolchain and QEMU with the emulated board. For
offline work, prepare the shell and fetch the modules before disconnecting.
This library contains the guide. Bring the development shell and the west
manifest (the file that selects module revisions) from your firmware project.

In an existing project workspace, `west topdir` prints the workspace root.
Run `west update` while online to fetch the modules selected by its manifest.
For a standalone upstream example, start in a directory outside any west
workspace. Set `ZEPHYR_REV` to the Zephyr release tag supported by your
toolchain. These commands create a new workspace using Zephyr's own manifest.

```sh
west init -m https://github.com/zephyrproject-rtos/zephyr --mr "${ZEPHYR_REV:?set ZEPHYR_REV first}" zephyr-workspace
cd zephyr-workspace
west update
cd zephyr
```

From the root of the **Zephyr source checkout** in that initialized west
workspace, build Hello World for an emulated Cortex-M3:

```sh
west boards
west build -b qemu_cortex_m3 -d build/hello-m3 samples/hello_world -- -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
west build -d build/hello-m3 -t run
```

The console should print a greeting. Press `Ctrl-A` then `x` to exit QEMU.
The build directory contains the ELF
image in `zephyr/zephyr.elf` and the resolved board description in
`zephyr/zephyr.dts`. Open `samples/hello_world/src/main.c` in Neovim.
For clangd, point its compilation database directory at `build/hello-m3` so
it sees the same headers and flags as the compiler. Explore kernel options
with `west build -d build/hello-m3 -t menuconfig`. Save persistent application
settings in the application's configuration file, here
`samples/hello_world/prj.conf`. [Zephyr build commands](https://docs.zephyrproject.org/latest/develop/west/build-flash-debug.html)

## Select a hardware target

Read the board documentation in the checked-out Zephyr release. Select the
exact board and any required SoC or core qualifier, then use a separate build
directory for that target. With a completed board build, `west flash --context`
from its build directory shows the configured runners and their options. This
may rebuild the image. Check the probe model, wiring and Linux USB device
permissions before using a runner on the bench.

| Target family | What determines the build |
| --- | --- |
| STM32 and NXP Cortex-M | Match the exact MCU, CPU, floating-point ABI, flash and RAM. The board determines which debug connectors and runners are available. |
| ESP32 | The original ESP32, S2 and S3 use Xtensa. C3, C6 and H2 use RISC-V. Select the toolchain, board and flash layout for the actual part. |
| Raspberry Pi Pico and Pico 2 | RP2040 uses Cortex-M0+. RP2350 supports an Arm Cortex-M33 or RISC-V configuration. Choose the core and board revision before selecting the target. |
| Full-size Raspberry Pi | Check the exact generation, boot firmware and peripherals supported by the chosen board port. |
| Standalone assembly | Choose the assembler backend, ISA and ABI independently. Linking an image also requires the board's memory map, entry point and startup code. |

The [Zephyr GPIO example](zephyr.md) shows how an application obtains its LED
pin from the board description. For a custom PCB, trace the net in the
[KiCad schematic](kicad.md) to the MCU pin and check its polarity before
writing the overlay.

## Bare-metal Rust

For a `#![no_std]` library targeting Cortex-M0+, start in the crate directory
with Rust's `core` library for `thumbv6m-none-eabi` present in the selected
toolchain. Cache the locked Cargo dependencies before an offline build.

```sh
nvim src/lib.rs
cargo check --locked --offline --lib --target thumbv6m-none-eabi
```

This type-checks the library. To produce a bootable binary, supply the chip's
startup code, interrupt vectors and linker script for the physical memory map.
Run hardware-independent tests on the host and check peripheral behavior on the
intended board. [Rust Cortex-M0/M0+ target](https://doc.rust-lang.org/rustc/platform-support/thumbv6m-none-eabi.html)

For Rust inside Zephyr, use the `zephyr-lang-rust` module version selected by
the project's west manifest. Check its supported platforms and start from a
matching module sample for the Cargo and CMake settings and `CONFIG_RUST=y`.
[Zephyr Rust integration](https://docs.zephyrproject.org/latest/develop/languages/rust/index.html)
