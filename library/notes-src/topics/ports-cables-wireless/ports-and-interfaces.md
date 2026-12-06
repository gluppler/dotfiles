# Ports, Buses & Connectors

Modern systems combine high-speed differential interconnects (USB, PCIe, HDMI/DP) with low-speed board buses (UART, SPI, I2C, CAN). Matching impedance, termination, and voltage levels prevents silent link failures.

## USB & USB-C Power Delivery (PD)

| Standard | Max Signaling Rate | Differential Impedance | Notes |
| --- | --- | --- | --- |
| USB 2.0 High-Speed | 480 Mbps (half-duplex) | 90 Ohm | `D+/D-` present on all USB-C receptacles |
| USB 3.2 Gen 1 / Gen 2 | 5 Gbps / 10 Gbps | 85–90 Ohm | Uses `TX1/RX1` or `TX2/RX2` SuperSpeed pairs + `AC` coupling caps (`100 nF` on TX) |
| USB4 / Thunderbolt 4 | 40 Gbps (20 Gbps x2) | 85 Ohm | Tunneled PCIe + DisplayPort + USB3 |

- **USB-C `CC1`/`CC2` resistors**: A sink (device) requiring 5 V up to 3 A **must** place separate `5.1 kOhm` (`1%`) pull-down resistors (`Rd`) from `CC1` -> GND and `CC2` -> GND. Do not tie `CC1` and `CC2` together to one resistor; active e-marked cables use the other `CC` wire for `VCONN` (`5 V`).
- **USB-C PD**: Higher voltages (`9 V`, `15 V`, `20 V`, `28–48 V` EPR) are negotiated digitally over the active `CC` line using BMC-coded `PDO` messages (`TPS65987`, `STUSB4500`, `FUSB302`).

## Display, Expansion & Board-to-Board Ports

| Interface | Signaling & Impedance | Key Design Rule |
| --- | --- | --- |
| HDMI 2.0 / 2.1 | TMDS / FRL (`100 Ohm` diff) | ESD protection (`<0.5 pF` junction cap) at connector |
| DisplayPort / eDP | ML0–3 (`100 Ohm` diff) + `AUX` | `100 nF` AC-coupling caps on main lanes and AUX |
| PCIe Gen 3 / 4 | `85 Ohm` diff (`8` / `16 GT/s`) | `100 nF`–`220 nF` AC coupling on TX; `100 MHz` HCSL `REFCLK` |
| M.2 Key B / M / E | Socket notch defines signals | Key M = PCIe x4 NVMe; Key E = Wi-Fi/BT (`PCIe x1` + `USB2` + `SDIO`); Key B = WWAN/SATA |

## Field & MCU Buses

| Bus | Wires | Topology & Termination | Voltage & Max Speed |
| --- | --- | --- | --- |
| UART (TTL) | TX, RX, GND | Point-to-point, cross TX<->RX | 1.8 / 3.3 / 5 V, ~1–12 Mbps |
| RS-232 | TX, RX, GND | Single-ended bipolar (`±3 V` to `±15 V`) | Inverted logic, ~15 m @ 115.2 kbps |
| RS-485 | A, B (half) or 4-wire | Multi-drop bus, `120 Ohm` at both ends | Differential (`120 Ohm`), up to 1.2 km |
| CAN / CAN-FD | CANH, CANL | Multi-master differential, `120 Ohm` at both ends | 1 Mbps (classic), 5–8 Mbps (FD data phase) |
| SPI | SCLK, MOSI, MISO, CS | Push-pull, one `CS` per target | 10–80 MHz (short PCB traces) |
| I2C | SDA, SCL | Open-drain with pull-ups (`2.2–4.7 kOhm` to `VDD`) | 100 kHz / 400 kHz / 1 MHz |
| I2S | BCLK, LRCLK, DOUT, DIN | Synchronous PCM audio | MCLK = `256 * f_s` typically |
