# ESP32, ESP32-S3, C3 & C6

The Espressif ESP32 line spans Xtensa LX6/LX7 and RISC-V (RV32IMC/RV32IMAC) SoCs with integrated 2.4 GHz radios. Match the exact target chip before compiling because register maps, USB-JTAG support, and strapping pins differ across variants.

## Variant Comparison

| Chip | Core & ISA | Max Clock | Radio | USB Support | Key Differentiator |
| --- | --- | --- | --- | --- | --- |
| ESP32 | Dual Xtensa LX6 | 240 MHz | Wi-Fi 4 + BT 4.2 BR/EDR/BLE | External UART bridge | Classic dual-core, 2x DAC, Ethernet MAC |
| ESP32-S3 | Dual Xtensa LX7 + SIMD | 240 MHz | Wi-Fi 4 + BLE 5.0 | Native USB-OTG + USB-JTAG | Octal PSRAM/Flash, LCD/Camera DVP, vector instructions |
| ESP32-C3 | Single RV32IMC | 160 MHz | Wi-Fi 4 + BLE 5.0 | Native USB-Serial/JTAG | Pin-compatible small QFN32, low BOM |
| ESP32-C6 | Single RV32IMAC + LP core | 160 MHz | Wi-Fi 6 + BLE 5.3 + 802.15.4 | Native USB-Serial/JTAG | Thread/Zigbee/Matter + Wi-Fi 6 TWT |

## Strapping Pins & Boot Modes

Boot mode is sampled on the rising edge of `CHIP_PU` (`EN`). External pull-ups or pull-downs on strapping pins can prevent normal flash boot.

| Pin (ESP32) | Normal SPI Flash Boot | Download Mode (`esptool`) | Pitfall |
| --- | --- | --- | --- |
| `GPIO0` | High (internal pull-up) | Low (hold to GND at reset) | Capacitive load delays rising edge |
| `GPIO2` | Don't care / Low | Must be Low or floating | Connected to onboard LED on many devkits |
| `GPIO12` (`MTDI`) | Low = 3.3 V flash | — | Pulling High selects 1.8 V flash LDO and browns out 3.3 V flash |
| `GPIO15` (`MTDO`) | High = normal boot log | — | Pulling Low silences ROM UART0 boot messages |

On ESP32-S3 and ESP32-C3/C6, holding `GPIO0` (S3) or `GPIO9` (C3/C6) Low during reset enters the ROM USB/UART bootloader.

## Flash, PSRAM & Partition Tables

Default 4 MB / 8 MB / 16 MB SPI NOR flash uses a partition table at offset `0x8000`:

- `nvs` (Non-Volatile Storage): key-value Wi-Fi calibration and user settings.
- `otadata`: 8 KiB active OTA slot selector (`ota_0` vs `ota_1`).
- `phy_init`: RF calibration data.
- `factory` / `ota_0` / `ota_1`: application images (1 MB+ each).

```sh
esptool.py --chip esp32s3 --port /dev/ttyACM0 flash_id
esptool.py --chip esp32s3 --port /dev/ttyACM0 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin
```

## Power Modes, ADC & Brownout Pitfalls

- **Peak TX current**: Wi-Fi TX bursts draw `300–500 mA` for milliseconds; a weak LDO or long jumper wire triggers `Brownout detector was triggered`. Add a `100 uF` bulk capacitor + `0.1 uF` ceramic close to `3V3`/`VDD3P3`.
- **Deep sleep**: Main CPU and SRAM power down (`10–20 uA` on bare module; devkits draw `1–10 mA` because of the USB-UART bridge and LDO quiescent current). Only RTC GPIOs can wake the chip.
- **ADC nonlinearity**: ESP32 SAR ADC is nonlinear near `0 V` and `3.3 V` and depends on attenuation (`ADC_ATTEN_DB_11` / `DB_12` for ~`0.15–2.5 V` usable range). Always read factory eFuse `Vref` two-point calibration rather than assuming ideal `3.3 V / 4095`.
