# Wi-Fi, Bluetooth & BLE

Unlicensed ISM bands (`2.4 GHz`, `5 GHz`, `6 GHz`) share spectrum across Wi-Fi, Bluetooth Classic, BLE, and 802.15.4. Understanding channels, PHY rates, and antenna keep-outs prevents link instability.

## Wi-Fi Standards & Channels

| Standard | Band(s) | Channel Widths | Key Feature |
| --- | --- | --- | --- |
| 802.11n (Wi-Fi 4) | 2.4 / 5 GHz | 20 / 40 MHz | MIMO + frame aggregation |
| 802.11ac (Wi-Fi 5) | 5 GHz | 20 / 40 / 80 / 160 MHz | 256-QAM, MU-MIMO downlink |
| 802.11ax (Wi-Fi 6 / 6E) | 2.4 / 5 / 6 GHz | 20–160 MHz | OFDMA, 1024-QAM, BSS coloring, TWT |
| 802.11be (Wi-Fi 7) | 2.4 / 5 / 6 GHz | Up to 320 MHz | Multi-Link Operation (MLO), 4096-QAM |

- **2.4 GHz non-overlapping channels**: Use only **1 (`2412 MHz`), 6 (`2437 MHz`), and 11 (`2462 MHz`)** at `20 MHz` width. Using `40 MHz` on 2.4 GHz overlaps almost the entire band and harms neighbors and Bluetooth coexistence.
- **Security**: Prefer `WPA3-SAE` (Simultaneous Authentication of Equals) with Protected Management Frames (`802.11w` / `PMF` required) to block offline dictionary and deauthentication attacks.

## Bluetooth Classic vs BLE

| Property | Bluetooth Classic (BR/EDR) | Bluetooth Low Energy (BLE 4.2 / 5.x) |
| --- | --- | --- |
| Channels | 79 x 1 MHz (AFH hopping) | 40 x 2 MHz (37/38/39 advertising, 0–36 data) |
| Modulation | GFSK / pi/4-DQPSK / 8DPSK | GFSK (`1M`, `2M`, `Coded` S=2/S=8) |
| Typical Throughput | ~1–2.1 Mbps | ~0.2–1.4 Mbps (2M PHY + DLE) |
| Architecture | L2CAP / RFCOMM / A2DP / HFP | GAP (Advertise/Scan) + GATT (Services/Characteristics) |
| Power | Continuous streaming (`10–30 mA`) | Duty-cycled bursts (`uA` average) |

## BLE GATT & Connection Timing Math

- **Advertising**: Peripheral transmits beacons on primary channels **37 (`2402 MHz`), 38 (`2426 MHz`), and 39 (`2480 MHz`)** — intentionally placed between Wi-Fi channels 1, 6, and 11.
- **Connection parameters**:
  - `connInterval`: `7.5 ms` to `4.0 s` (in `1.25 ms` steps).
  - `slaveLatency`: number of connection events the peripheral may skip if it has no data to send.
  - `supervisionTimeout`: must satisfy `timeout > (1 + slaveLatency) * connInterval * 2`.
- **Throughput formula (BLE 5 2M PHY with Data Length Extension `251 B` PDU, `244 B` ATT payload):**
  At `7.5 ms` interval sending 4 packets/event: `4 * 244 * 8 / 0.0075 = 1.04 Mbps` application throughput.

## PCB Antenna Keep-Out & RF Link Budget

1. Place chip or PCB meander antennas at a board corner with **zero copper** (no ground plane, no traces, no silkscreen/solder-mask if specified) in the antenna keep-out zone on **all** layers.
2. Connect the RF pin to the antenna via a `50 Ohm` coplanar waveguide with a `pi` matching network (`C_shunt - L_series - C_shunt` or `0 Ohm` + DNP pads) for VNA tuning inside the final plastic enclosure.
3. Free-space path loss: `FSPL(dB) = 20*log10(d_m) + 20*log10(f_MHz) - 27.55`. At `2440 MHz` over `10 m`: `20 + 67.75 - 27.55 = 60.2 dB`. With `+4 dBm` TX power and `-92 dBm` RX sensitivity (`1M` BLE), link margin is `4 - 60.2 - (-92) = 35.8 dB`.
