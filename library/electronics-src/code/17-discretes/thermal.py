"""Heat in power semiconductors. Heat flows from the junction through the case and a heatsink to the
air, and each step has a thermal resistance in degrees per watt; in series they add, as resistors do:
TJ = TA + P (thJC + thCS + thSA). A datasheet's maximum power assumes the case held at 25 C; at a case
temperature TC the part may dissipate only (TJmax - TC) / thJC. Small packages shed their heat through
the board's copper and are rated junction to ambient, for a stated area of copper."""

vin, vout, amps = 12.0, 5.0, 1.5  # a linear regulator
ta, tj = 40.0, 110.0  # the hottest air, and the junction temperature aimed for
p = (vin - vout) * amps
total = (tj - ta) / p
print(f"linear regulator, 12 V to 5 V at 1.5 A: {p:.1f} W to get rid of")
print(f"for the junction to stay at {tj:.0f} C in {ta:.0f} C air: {total:.2f} C/W in all")
jc = 1.5  # junction to case, C/W
for name, cs in (("bare tab, thin grease  ", 0.2), ("mica washer and grease ", 0.5), ("insulating silicone pad", 1.5)):
    print(f"  {name}: heatsink at most {total - jc - cs:.2f} C/W")
tjmax, jc = 175.0, 1.0
print("a part rated 150 W with its case at 25 C, junction limit 175 C:")
for tc in (25.0, 75.0, 100.0, 125.0, 150.0):
    print(f"  case at {tc:3.0f} C: {(tjmax - tc) / jc:5.1f} W")
power, air, limit = 0.8, 50.0, 150.0
print("0.8 W in 50 C air, typical junction-to-ambient figures on a small board:")
for name, ja in (("SOT-23            ", 300.0), ("SOT-223           ", 70.0), ("DPAK              ", 55.0),
                 ("D2PAK             ", 40.0), ("TO-220 in free air", 62.0)):
    t = air + power * ja
    print(f"  {name} {ja:4.0f} C/W: junction {t:4.0f} C, " + ("fine" if t <= limit else "too hot"))
