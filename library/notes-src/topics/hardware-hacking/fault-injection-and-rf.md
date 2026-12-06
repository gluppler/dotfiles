# Power Analysis, Glitching & SDR Basics

Side-channel measurements, fault injection, and software-defined radio (SDR) expose physical-layer behavior on authorized lab hardware and test benches.

## Power Analysis (SPA & DPA)

CMOS logic draws dynamic current `I_dd` proportional to bit transitions (`0 -> 1` and `1 -> 0` switching capacitance). Inserting a small `1–10 Ohm` non-inductive shunt resistor in series with `VDD` (or `GND` return) after removing decoupling capacitors near the core pin lets an oscilloscope capture instruction-dependent current traces:

- **SPA (Simple Power Analysis)**: Visually distinguishes branch outcomes (e.g., square-and-multiply vs always-multiply in RSA/ECC) from a single trace.
- **DPA / CPA (Differential / Correlation Power Analysis)**: Collects hundreds or thousands of traces and correlates instantaneous power against Hamming weight (`HW(SBox(pt ^ key_guess))`) at each sample point.
- **Countermeasures**: Constant-time algorithms, masking/blinding, dual-rail precharge logic, and local decoupling + clock jitter.

## Fault Injection (Voltage & Clock Glitching)

A brief under-voltage pulse ("crowbar" MOSFET shorting `VCC` to `GND` for `10–100 ns`) or a narrow extra clock edge violates setup/hold timing in the CPU fetch/execute pipeline, causing an instruction skip or corrupted comparison (`BNE` / `BEQ` bypass).

- **Timing precision**: FPGA-based crowbar controllers (`ChipWhisperer` / `PicoEMP` / `RP2040` PIO) sweep two parameters: `offset` (delay from trigger edge) and `width` (pulse duration).
- **Safety**: Limit crowbar current with a small series resistor on the supply side so the glitch MOSFET only discharges local board capacitance rather than shorting a high-current bench supply.

## SDR & Sub-GHz RF Inspection

| Frequency Band | Common Devices | Typical Modulation |
| --- | --- | --- |
| `315 / 433.92 MHz` | Key fobs, weather sensors, garage remotes | OOK / ASK / 2-FSK |
| `868 / 915 MHz` | LoRa, Zigbee (US), smart meters | CSS (LoRa), O-QPSK, FSK |
| `2.4 GHz` | BLE, Wi-Fi, Zigbee, proprietary 2.4G | GFSK, OFDM, DSSS |

```sh
rtl_433 -f 433.92M -s 1024k
```

Always conduct RF transmissions inside a shielded Faraday box or directly over coax with inline attenuators (`20–30 dB`) to avoid interfering with licensed or ISM spectrum outside the test bench, and work strictly on hardware and spectrum you own or are explicitly authorized to test.
