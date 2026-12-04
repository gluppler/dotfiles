# MCUs & Development Boards

Read the board documentation in the checked-out SDK or Zephyr release. Select the exact board and any required SoC or core qualifier, then use a separate build directory for that target.

| Target family | Core / ISA | What determines the build |
| --- | --- | --- |
| STM32 / NXP Cortex-M | ARMv6-M / ARMv7E-M / ARMv8-M | Match exact MCU, FPU ABI (`-mfloat-abi=hard`), flash and SRAM linker map, and SWD probe wiring. |
| ESP32 / ESP32-S3 / ESP32-C3 | Xtensa LX6/LX7 or RV32IMC | Uses Espressif ROM bootloader, partition table, and `esptool` serial flashing (`GPIO0` strapping). |
| RP2040 / RP2350 | Dual Cortex-M0+ / Cortex-M33 + Hazard3 | Uses UF2 mass-storage `BOOTSEL` mode or SWD; PIO state machines for deterministic timing. |
| nRF52 / nRF53 | Cortex-M4F / Dual Cortex-M33 | SoftDevice/Zephyr BLE controller split, 32.768 kHz LFCLK source, and NFC pinmux. |
| Raspberry Pi | Cortex-A (AArch64) | Linux or bare-metal via `config.txt`, UART0/PL011 console, and 40-pin 3.3 V GPIO header. |

Never apply 5 V logic directly to 3.3 V MCU pins unless the datasheet explicitly marks the pin 5 V-tolerant.
