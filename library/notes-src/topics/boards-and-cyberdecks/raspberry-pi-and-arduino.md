# Raspberry Pi & Arduino Platforms

Raspberry Pi SBCs run full Linux (or bare-metal AArch64) with VideoCore firmware initialization, while Arduino boards span 8-bit AVR (`ATmega328P`), 32-bit SAMD/RP2040, and ESP/STM32 targets.

## Raspberry Pi Boot & Device Tree

1. SoC ROM loads `bootcode.bin` (Pi 3/4 EEPROM) and `start4.elf` / `start.elf` from the FAT32 boot partition.
2. Firmware reads `config.txt` and applies device-tree blobs (`.dtb`) and overlays (`dtoverlay=...`) before starting the kernel (`kernel8.img`) with `cmdline.txt`.

Key `config.txt` directives for embedded hardware:

```ini
enable_uart=1
dtparam=i2c_arm=on,i2c_arm_baudrate=400000
dtparam=spi=on
dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4
```

- **GPIO electrical limit**: All 40-pin header GPIOs are **strictly 3.3 V** (`16 mA` max per pin, `~50 mA` total bank). Applying 5 V permanently damages the SoC.
- **Pi 5 RP1 Southbridge**: On Raspberry Pi 5, GPIO, USB, Ethernet, and CSI/DSI route through the RP1 I/O controller over PCIe Gen 2 x4, moving GPIO base addresses and requiring `libgpiod` (`gpioset`/`gpioget`) instead of legacy `/sys/class/gpio`.

## Arduino Architecture Comparison

| Board | MCU | Logic V | Flash / SRAM | Hardware Timers / Special |
| --- | --- | --- | --- | --- |
| Arduino Uno R3 | ATmega328P (AVR 8-bit, 16 MHz) | 5.0 V | 32 KB / 2 KB | 3 timers (`Timer0/1/2`), 10-bit ADC |
| Arduino Mega 2560 | ATmega2560 (AVR 8-bit, 16 MHz) | 5.0 V | 256 KB / 8 KB | 4 hardware UARTs, 54 digital I/O |
| Arduino Zero / MKR | SAMD21 (Cortex-M0+, 48 MHz) | 3.3 V | 256 KB / 32 KB | SERCOM configurable UART/SPI/I2C, 12-bit ADC/DAC |
| Raspberry Pi Pico / Pico 2 | RP2040 (2x M0+) / RP2350 (2x M33) | 3.3 V | 2–4 MB XIP / 264–520 KB | 8–12 PIO state machines for cycle-accurate bit-banging |

## Register-Level Timing & Level Shifting

On AVR (`16 MHz`), `digitalWrite()` takes ~`3–4 us`, whereas direct port manipulation (`PORTB |= (1 << PB5);`) executes in `125 ns` (2 cycles).

For 10-bit ADC voltage conversion:

`V_in = (ADC_raw / 1024) * V_ref`

When interfacing a 5 V Arduino (`ATmega328P`) to a 3.3 V sensor or Raspberry Pi:

- **I2C / open-drain bidirectional**: BSS138 N-channel MOSFET level shifter with pull-ups to 3.3 V on the low side and 5 V on the high side.
- **High-speed SPI / push-pull (>1 MHz)**: Dedicated directional buffer (`74LVC245` powered at 3.3 V with 5 V-tolerant inputs for 5 V -> 3.3 V, or `74AHCT125` powered at 5 V for 3.3 V -> 5 V). Avoid simple resistor dividers above ~`100 kHz` due to `RC` edge rounding against parasitic pin capacitance.
