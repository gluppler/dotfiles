"""Antennas and range. A wave's length is c / f. A quarter-wave monopole over a ground plane is about lambda / 4,
and a printed one on FR-4 is shorter, because part of its field is in the board: here by the square root of
(1 + 4.4) / 2. Between two antennas in free space the received power follows the Friis formula, in decibels
Pr = Pt + Gt + Gr - 20 log10(4 pi d / lambda), and the range is where that falls to the receiver's sensitivity
less a fade margin. Obstacles near the straight line between them matter as well: the first Fresnel zone, of
radius sqrt(lambda d1 d2 / d), should be mostly clear, which is why long links need tall masts."""
import math

c = 299792458.0
print("  band        lambda mm   quarter wave mm   printed on FR-4 mm")
for name, f in (("433 MHz", 433.92e6), ("868 MHz", 868e6), ("915 MHz", 915e6), ("2.4 GHz", 2.44e9),
                ("5.8 GHz", 5.8e9)):
    lam = c / f * 1000
    print(f"  {name:<10}{lam:11.1f}{lam / 4:18.1f}{lam / 4 / math.sqrt(2.7):21.1f}")
print("  distance m   free-space loss dB at 433.92 MHz   at 2.44 GHz")
for d in (1, 10, 100, 1000):
    low = 20 * math.log10(4 * math.pi * d / (c / 433.92e6))
    high = 20 * math.log10(4 * math.pi * d / (c / 2.44e9))
    print(f"{d:12d}{low:35.2f}{high:14.2f}")
print("range in free space, 2 dBi antennas at both ends, 10 dB fade margin")
print("  radio               Pt dBm   sensitivity dBm   allowed dB   range m")
for name, f, pt, sens in (("BLE 1 Mb/s", 2.44e9, 0.0, -95.0), ("Wi-Fi 54 Mb/s", 2.44e9, 17.0, -74.0),
                          ("LoRa SF7 868 MHz", 868e6, 14.0, -123.0), ("LoRa SF12 868 MHz", 868e6, 14.0, -137.0)):
    allowed = pt + 2.0 + 2.0 - (sens + 10.0)
    d = c / f / (4 * math.pi) * 10 ** (allowed / 20)
    print(f"  {name:<20}{pt:6.0f}{sens:18.0f}{allowed:13.0f}{d:10.0f}")
print("  link                 distance m   Fresnel radius at midpoint m")
for name, f, d in (("2.44 GHz", 2.44e9, 100.0), ("2.44 GHz", 2.44e9, 1000.0), ("868 MHz", 868e6, 1000.0),
                   ("868 MHz", 868e6, 10000.0)):
    print(f"  {name:<20}{d:11.0f}{math.sqrt(c / f * (d / 2) * (d / 2) / d):30.2f}")
