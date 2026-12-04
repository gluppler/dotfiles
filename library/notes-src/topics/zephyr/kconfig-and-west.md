# Kconfig, prj.conf & west Commands

From the Zephyr workspace, keep board-specific overlays (`boards/<board>.overlay`) alongside `prj.conf` and `CMakeLists.txt`.

```sh
west build -p always -b <board> -d build/<board> app -- -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
west build -d build/<board> -t menuconfig
west flash -d build/<board>
west debug -d build/<board>
```

Inspect `build/<board>/zephyr/zephyr.dts` and `build/<board>/zephyr/.config` to verify final devicetree pinmux and Kconfig symbols.
