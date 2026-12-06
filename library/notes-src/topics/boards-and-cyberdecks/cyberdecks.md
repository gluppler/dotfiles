# Cyberdeck Hardware Architecture

A cyberdeck integrates a single-board or modular computer, battery management, display, mechanical input, and field-service I/O (serial, SDR, CAN, Ethernet) into a rugged portable chassis.

## Power Tree & Battery Budget

Design the power tree from the worst-case load rail backward:

```
USB-C PD (20 V / 3 A = 60 W)
  -> Buck-Boost Charger (BQ25792 / IP2368) <-> 3S or 4S Li-Ion BMS (11.1–14.8 V nominal)
       |-> 5.1 V / 5 A Synchronous Buck (SBC + USB peripherals)
       |-> 3.3 V / 3 A Buck (MCU, LoRa, SDR, sensors)
       |-> 12 V / 1.5 A Buck (eDP/HDMI display backlight driver)
```

**Battery runtime calculation:**

`T_run (h) = (E_pack (Wh) * eta_conv) / P_load (W)`

**Worked example:** A 4S2P 18650 pack (`14.4 V * 6.0 Ah = 86.4 Wh`) at `88%` DC-DC efficiency powering a `14 W` compute + display load yields `(86.4 * 0.88) / 14 = 5.43 hours`. Never omit per-cell balancing (`BMS`) and hardware under-voltage cutoff (`3.0 V/cell` under load) + fuse/TVS protection on the input.

## Compute & Display Selection

| Compute Option | Typical Idle / Load | Display Interface | Best Fit |
| --- | --- | --- | --- |
| Raspberry Pi CM4 / CM5 | 2.5 W / 10–15 W | Dual HDMI 2.0 + DSI | Compact Linux/NixOS deck with PCIe NVMe/SDR carrier |
| x86-64 Mini-ITX / N100 / Framework board | 4–6 W / 20–35 W | eDP / USB-C DP Alt Mode | Full virtualization, KiCad, local compilation |
| Radxa / Orange Pi RK3588 | 3 W / 12–18 W | eDP + HDMI + MIPI-DSI | High-core-count ARM64 + NPU |

- **Display panels**: Prefer raw `eDP` panels with a compact eDP-to-HDMI/USB-C controller or native `MIPI-DSI` to eliminate bulky external HDMI cables inside the shell. Matte IPS (`400+ nits`) stays readable outdoors; e-ink (`SPI`) cuts power for pure terminal/telemetry decks.

## Input, Expansion & Thermal/EMI Layout

- **Keyboard**: Ortholinear or 60%/65% mechanical matrix running `QMK` or `ZMK` on RP2040/nRF52840, connected internally via shielded USB (`D+/D-` routed as a `90 Ohm` differential pair) + trackpoint/trackball over `I2C`/`PS2`.
- **Field bay**: Expose `UART` (with ESD diodes + switchable 3.3 V/5 V reference), `CAN-FD` (isolated transceiver + switchable `120 Ohm` terminator), `RJ45` GbE, and `SMA` bulkheads for `RTL-SDR` / `LoRa` / `2.4 GHz` antennas.
- **EMI & thermals**: Keep switching buck inductors (`SW` node) away from SDR RF front-ends and unshielded audio/I2C lines; bond metal SMA bulkheads and chassis shields to ground at a single reference point, and vent the heatsink out the top or rear edge away from the user's palms.
