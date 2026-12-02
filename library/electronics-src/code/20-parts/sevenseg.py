"""A multiplexed seven-segment display. Segments a to g of every digit are wired in parallel and each digit has
its own common pin; the driver lights one digit at a time, fast enough that the eye sees them all. Each digit is
lit for 1/N of the time, so for the same apparent brightness its segments need N times the average current, the
resistor is set for that peak, and a digit's common pin carries up to eight segments' peak at once. The Verilog
modules are the hardware: a decoder from four bits to segments, and a scanner that steps through four digits."""

SEG = (0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F, 0x77, 0x7C, 0x39, 0x5E, 0x79, 0x71)
print("  value   gfedcba   segments lit")
for v in range(16):
    s = SEG[v]
    bits = ""
    for k in range(6, -1, -1):
        bits += "1" if s >> k & 1 else "0"
    lit = ""
    for k in range(7):
        if s >> k & 1:
            lit += "abcdefg"[k]
    print(f"{v:7X}{bits:>10}   {lit}")
value = 0x2026
rows = ["  ", "  ", "  "]
for d in range(4):
    s = SEG[value >> (12 - 4 * d) & 15]
    rows[0] += " " + ("_" if s & 1 else " ") + "  "
    rows[1] += ("|" if s & 32 else " ") + ("_" if s & 64 else " ") + ("|" if s & 2 else " ") + " "
    rows[2] += ("|" if s & 16 else " ") + ("_" if s & 8 else " ") + ("|" if s & 4 else " ") + " "
print(f"the scanner showing {value:04X}:")
for row in rows:
    print(row)
print("scanned at 100 Hz, 1.5 mA average a segment, 5 V, red LEDs of 2.0 V, 0.5 V lost in the drivers")
print("  digits   on-time ms   peak mA   resistor ohm   common pin mA")
for n in (1, 2, 4, 8):
    peak = 1.5 * n
    print(f"{n:8d}{10.0 / n:13.2f}{peak:10.1f}{2.5 / (peak / 1000):15.0f}{8 * peak:16.0f}")
