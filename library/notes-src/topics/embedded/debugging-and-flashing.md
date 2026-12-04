# Flashing & Hardware Debugging

With a completed Zephyr board build, `west flash --context` from its build directory shows the configured runners and their options. Check the probe model, wiring, and Linux udev USB permissions before using a runner on the bench.

## Common Offline Debug & Flash Commands

```sh
probe-rs info
probe-rs run --chip STM32F411CEUx target/thumbv7em-none-eabihf/release/app
openocd -f interface/cmsis-dap.cfg -f target/stm32f4x.cfg
st-flash write firmware.bin 0x08000000
esptool.py --chip esp32s3 --port /dev/ttyACM0 write_flash 0x0 build/zephyr/zephyr.bin
gdb-multiarch -ex "target extended-remote :3333" build/zephyr/zephyr.elf
```

Prefer RTT (`probe-rs` / SEGGER RTT) or SWO for high-speed logging without perturbing interrupt timing.
