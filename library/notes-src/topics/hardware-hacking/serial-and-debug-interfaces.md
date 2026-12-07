# UART, JTAG & SWD Discovery

Inspecting your own embedded devices starts with identifying power rails, ground references, and unpopulated debug headers without damaging the target SoC.

## Safe Pad Identification Workflow

::figure debug-probes

1. **Power off** the board and set a multimeter to continuity/diode mode.
2. Probe suspicious 3–10 pin headers against the board shield or barrel jack outer ring (`GND`). One pin will show `~0 Ohm` to GND.
3. Power on and measure DC voltage on remaining pins relative to GND:
   - Steady `3.3 V` or `1.8 V` -> `VCC` or idle-high `UART TX` (UART idles high; wait for boot burst).
   - Rapid voltage dip at boot (`3.3 V -> ~2.0 V -> 3.3 V`) -> active `UART TX` transmitting boot logs.
   - `0 V` or weak pull-up (`~1.5–3.3 V`) -> `UART RX`, `SWDIO`, `TDI`, or `nTRST`.
4. **Never** connect a 5 V USB-UART adapter to a 1.8 V or 3.3 V target. Match `VIO` on the adapter (`FT232RL`, `CP2102N`, `FT2232H`) to the measured rail.

## Baud Rate Estimation from Bit Width

Capture the boot burst with a logic analyzer (`sigrok-cli` / `PulseView`) and measure the narrowest single pulse width `T_bit`:

`Baud = 1 / T_bit`

| Narrowest Pulse `T_bit` | Standard Baud |
| --- | --- |
| `104.2 us` | `9600` |
| `26.0 us` | `38400` |
| `17.4 us` | `57600` |
| `8.68 us` | `115200` |
| `1.09 us` | `921600` |

```sh
tio -b 115200 /dev/ttyUSB0
```

## JTAG vs SWD Pinout & Attach

| Signal | JTAG (IEEE 1149.1) | SWD (ARM) | Role |
| --- | --- | --- | --- |
| Clock | `TCK` | `SWCLK` | Synchronous clock from probe |
| Data | `TMS`, `TDI`, `TDO` | `SWDIO` | Bidirectional (`SWDIO`) or shift chain (`TDI`/`TDO`) |
| Reset | `nTRST` / `nSRST` | `nSRST` | TAP reset / target MCU reset |

When pins are unlabeled, a `JTAGulator` or `Bus Pirate` sweeps candidate pin permutations to detect the JTAG `IDCODE` (`BYPASS`/`IDCODE` DR scan). Once identified, attach with `openocd` or `probe-rs` to inspect `RDP` / flash readout protection state or dump unprotected SRAM/flash.
