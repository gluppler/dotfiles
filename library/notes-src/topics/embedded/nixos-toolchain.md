# NixOS Firmware Toolchain & West

A firmware build uses tools that run on the host and libraries compiled for the target. A laptop's C compiler can build a test for a packet parser. Building the same parser into firmware also requires the target's instruction set, ABI, startup code and memory layout.

## Build a Zephyr sample

Start in the firmware project that supplies your development shell. If its flake defines a default shell, run `nix develop` there. The environment needs west, Zephyr's Python dependencies, CMake, Ninja, devicetree tools, a compatible Arm cross-toolchain and QEMU with the emulated board. For offline work, prepare the shell and fetch the modules before disconnecting.

In an existing project workspace, `west topdir` prints the workspace root. Run `west update` while online to fetch the modules selected by its manifest. For a standalone upstream example, start in a directory outside any west workspace and set `ZEPHYR_REV` to the Zephyr release tag supported by your toolchain.

```sh
west init -m https://github.com/zephyrproject-rtos/zephyr --mr "${ZEPHYR_REV:?set ZEPHYR_REV first}" zephyr-workspace
cd zephyr-workspace
west update
cd zephyr
```

From the root of the Zephyr source checkout in that initialized west workspace, build Hello World for an emulated Cortex-M3:

```sh
west boards
west build -b qemu_cortex_m3 -d build/hello-m3 samples/hello_world -- -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
west build -d build/hello-m3 -t run
```

The console prints a greeting. Press `Ctrl-A` then `x` to exit QEMU. The build directory contains `zephyr/zephyr.elf` and `zephyr/zephyr.dts`. For `clangd`, point its compilation database directory at `build/hello-m3`. Explore kernel options with `west build -d build/hello-m3 -t menuconfig` and save persistent settings in `prj.conf`. See also [Zephyr Reference](../zephyr-reference/index.html) and [Zephyr build commands](https://docs.zephyrproject.org/latest/develop/west/build-flash-debug.html).
