# STM32 Clock Trees, DMA & Timers

STM32 microcontrollers pair ARM Cortex-M cores with deterministic peripheral buses (`AHB`, `APB1`, `APB2`), multi-channel DMA controllers, and hardware timers capable of complementary PWM with programmable dead-time.

## Family Overview

| Series | Core | Typical Max Clock | Key Peripherals | Typical Use |
| --- | --- | --- | --- | --- |
| STM32F103 | Cortex-M3 | 72 MHz | USB FS, CAN, 12-bit ADC | Legacy motor/CNC boards (Blue Pill) |
| STM32F405 / F411 | Cortex-M4F | 168 / 100 MHz | Single-precision FPU, SDIO, USB OTG | Flight controllers, audio DSP |
| STM32G431 / G474 | Cortex-M4F | 170 MHz | High-res timer (`184 ps`), CORDIC, FMAC, CAN-FD | FOC motor drives, digital power |
| STM32H743 / H750 | Cortex-M7 | 480 MHz | Double-precision FPU, L1 I/D cache, FMC, LTDC | SDR, displays, high-rate acquisition |
| STM32U5 | Cortex-M33 | 160 MHz | TrustZone, LPBAM, ultra-low stop current | Battery-powered instrumentation |

## Clock Tree Calculation

Every peripheral clock derives from `HSI` (internal RC, typically 8 or 16 MHz) or `HSE` (external crystal, 8–25 MHz) fed through a PLL:

`f_SYSCLK = (f_IN / M) * (N / P)`

**Worked example (STM32F405 with 8 MHz HSE to 168 MHz):**
Set `M = 8` (`f_VCO_in = 1 MHz`), `N = 336` (`f_VCO_out = 336 MHz`), `P = 2` (`f_SYSCLK = 168 MHz`), `Q = 7` (`f_USB = 48 MHz`). Set flash wait states (`5 WS` at 3.3 V, 168 MHz) *before* switching `SYSCLK` to the PLL, or the CPU faults on instruction fetch.

## Boot Pins & SWD Recovery

| `BOOT0` | `BOOT1` (`PB2`) | Boot Target |
| --- | --- | --- |
| `0` | `X` | Main User Flash (`0x08000000`) |
| `1` | `0` | ST System Bootloader (UART/USB DFU/I2C/SPI) |
| `1` | `1` | Embedded SRAM |

If firmware disables `SWDIO`/`SWCLK` (`PA13`/`PA14`) or enters `STOP`/`STANDBY` immediately at boot, hold `NRST` low while connecting via SWD (`connect_under_reset`) or strap `BOOT0 = 1` to recover with `probe-rs` or `openocd`.

```sh
openocd -f interface/stlink.cfg -c "transport select hla_swd" -f target/stm32f4x.cfg -c "reset_config srst_only connect_assert_srst"
probe-rs erase --chip STM32F405RGTx --connect-under-reset
```

## DMA & Cache Coherency Pitfalls

- **STM32F4/H7 DMA alignment**: On Cortex-M7 (H7), DMA writes directly to SRAM while the CPU reads stale lines from D-Cache. Either place DMA buffers in non-cacheable MPU regions (`DTCM` or configured SRAM) or call `SCB_InvalidateDCache_by_Addr` aligned to 32-byte cache lines before reading RX buffers.
- **Circular + Half-Transfer interrupts**: Use double-buffering (`HT` + `TC` IRQ) for continuous ADC/I2S/UART streams so the CPU processes one half while DMA fills the other with zero dropped samples.

## Advanced Timers & PWM Math

For center-aligned or edge-aligned PWM on `TIM1`/`TIM8`:

`f_PWM = f_TIM_CLK / ((PSC + 1) * (ARR + 1))`

**Worked example:** With `f_TIM_CLK = 168 MHz`, `PSC = 0`, and `ARR = 8399`, edge-aligned `f_PWM = 168e6 / 8400 = 20 kHz` with `13.0 bits` (`8400` steps) of duty resolution. Hardware `BDTR` dead-time insertion prevents shoot-through in H-bridge MOSFETs, and `BKIN` (Break Input) asynchronously tri-states outputs within nanoseconds on overcurrent without waiting for software.
