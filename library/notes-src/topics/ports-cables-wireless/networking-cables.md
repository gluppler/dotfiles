# Ethernet Twisted-Pair, PoE & Fiber

Structured copper and optical cabling carry deterministic `100 Ohm` differential pairs or single/multi-mode light pulses across buildings and racks.

## Twisted-Pair Categories

| Category | Bandwidth | Max Distance (10GBASE-T) | Shielding Variants | Typical Use |
| --- | --- | --- | --- | --- |
| Cat5e | 100 MHz | 1GBASE-T to 100 m | UTP / F/UTP | Legacy 1 GbE |
| Cat6 | 250 MHz | 10GBASE-T to 55 m (1G to 100 m) | UTP / F/UTP | Standard 1–2.5 GbE |
| Cat6A | 500 MHz | 10GBASE-T to 100 m | U/FTP or F/UTP | 10 GbE horizontal runs, high-wattage PoE++ |
| Cat7 / Cat8 | 600 / 2000 MHz | 25G/40GBASE-T to 30 m (Cat8) | S/FTP (shielded pairs + braid) | Short top-of-rack data-center links |

## T568A vs T568B Pinout

Both ends of a straight-through patch cable must use the same standard (T568B is most common in commercial installs). Modern PHYs support Auto-MDI/MDI-X.

| Pin | Pair | T568B Color | T568A Color | 100BASE-TX | 1000BASE-T |
| --- | --- | --- | --- | --- | --- |
| 1 | Pair 2 / 3 | White/Orange | White/Green | `TX+` | `BI_DA+` |
| 2 | Pair 2 / 3 | Orange | Green | `TX-` | `BI_DA-` |
| 3 | Pair 3 / 2 | White/Green | White/Orange | `RX+` | `BI_DB+` |
| 4 | Pair 1 | Blue | Blue | Unused | `BI_DC+` |
| 5 | Pair 1 | White/Blue | White/Blue | Unused | `BI_DC-` |
| 6 | Pair 3 / 2 | Green | Orange | `RX-` | `BI_DB-` |
| 7 | Pair 4 | White/Brown | White/Brown | Unused | `BI_DD+` |
| 8 | Pair 4 | Brown | Brown | Unused | `BI_DD-` |

## Power over Ethernet (PoE)

| Standard | Name | PSE Max Power | PD Guaranteed Power | Active Pairs |
| --- | --- | --- | --- | --- |
| IEEE 802.3af | PoE (Type 1) | 15.4 W | 12.95 W | 2 pairs |
| IEEE 802.3at | PoE+ (Type 2) | 30.0 W | 25.5 W | 2 pairs |
| IEEE 802.3bt | PoE++ (Type 3) | 60.0 W | 51.0 W | 4 pairs |
| IEEE 802.3bt | PoE++ (Type 4) | 90.0 W | 71.3 W | 4 pairs |

PoE uses common-mode phantom power (`44–57 V DC`) across center-tapped Ethernet magnetics, isolated from chassis ground (`1500 Vrms` isolation barrier). Use `23 AWG` solid copper (Cat6/6A) rather than copper-clad aluminum (`CCA`) for PoE+ / PoE++ to avoid resistive heating.

## Optical Fiber & Transceivers

| Fiber Type | Core / Cladding | Jacket Color | Wavelength | Typical Reach (10G) |
| --- | --- | --- | --- | --- |
| OM3 Multi-mode | 50 / 125 um | Aqua | 850 nm (VCSEL) | 300 m (`10GBASE-SR`) |
| OM4 Multi-mode | 50 / 125 um | Aqua / Erika Violet | 850 nm | 400 m (`10GBASE-SR`) |
| OS2 Single-mode | 9 / 125 um | Yellow | 1310 / 1550 nm | 10–40 km (`10GBASE-LR/ER`) |

- **SFP vs SFP+ vs QSFP28**: `SFP` (1G), `SFP+` (10G), `SFP28` (25G), `QSFP+` (4x10G = 40G), `QSFP28` (4x25G = 100G). Never insert a single-mode `LR` (`1310 nm`) optic into a multi-mode `OM3/OM4` patch without mode-conditioning, and keep dust caps on `LC` ferrules until mating.
