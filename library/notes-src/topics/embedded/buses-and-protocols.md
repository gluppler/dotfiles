# Hardware Buses & Protocols

::figure serial-buses

| Bus | Wires | Clocking / Framing | Typical Levels | Key Pitfalls |
| --- | --- | --- | --- | --- |
| UART | `TX`, `RX`, `GND` | Async (`115200 8N1`) | 3.3 V TTL (never raw RS-232) | Swapped `TX`/`RX`, clock skew, missing common ground |
| SPI | `SCLK`, `MOSI`, `MISO`, `CS` | Sync full-duplex (CPOL/CPHA modes 0–3) | 3.3 V push-pull | Wrong SPI mode, floating `CS`, trace length at >20 MHz |
| I2C | `SDA`, `SCL` | Sync open-drain, 7-bit/10-bit addr | 3.3 V with pull-ups (2.2 k–10 k) | Missing pull-ups, address collision, clock stretching |
| CAN | `CANH`, `CANL` | Differential NRZ + bit stuffing | 2.5 V ± 1 V differential | Missing 120 Ω termination resistors at bus ends |
| SWD | `SWDIO`, `SWCLK`, `GND`, `VREF` | Sync 2-wire ARM debug | 1.8 V–3.3 V target-referenced | Disabled SWD pins in firmware, missing `NRST` recovery |

Verify signal edges and idle states with a logic analyzer (`sigrok-cli` / PulseView) or oscilloscope before blaming firmware drivers.
