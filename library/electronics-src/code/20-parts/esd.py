"""Electrostatic discharge. A charged person is modelled as a capacitor discharging through a resistor: the
human body model used to rate chips is 100 pF and 1.5 kohm; the IEC 61000-4-2 test that products must pass is
150 pF and 330 ohm, with a faster edge whose first peak the standard sets at 3.75 A per kV. A TVS diode across
the line conducts above its breakdown voltage and holds the line near Vc = Vbr + I Rdyn, and a resistor between
it and the chip limits the current into the pin's own small clamp diodes. The TVS's capacitance loads the signal:
on a 50 ohm line it sees 25 ohm, source and load in parallel, and the edge rolls off at 1 / (2 pi 25 C)."""
import math

print("  kV   HBM peak A   HBM mJ   IEC V/R A   IEC first peak A   IEC mJ")
for kv in (2, 4, 8, 15):
    v = kv * 1000.0
    print(f"{kv:4d}{v / 1500:13.3f}{0.5 * 100e-12 * v * v * 1000:9.3f}{v / 330:12.2f}{3.75 * kv:19.2f}"
          f"{0.5 * 150e-12 * v * v * 1000:9.3f}")
vbr, rdyn = 6.0, 0.4
print(f"a TVS breaking down at {vbr:.1f} V with {rdyn:.1f} ohm, before a 3.3 V chip whose pin clamps at 3.9 V")
print("  kV   current A   clamp V   pin mA through 22, 47, 100 and 220 ohm")
for kv in (2, 4, 8, 15):
    i = 3.75 * kv
    vc = vbr + i * rdyn
    line = f"{kv:4d}{i:12.2f}{vc:10.2f}"
    for r in (22, 47, 100, 220):
        line += f"{(vc - 3.9) / r * 1000:8.0f}"
    print(line)
print("  series ohm   corner with a 5 pF pin, MHz")
for r in (22, 47, 100, 220):
    print(f"{r:12d}{1 / (2 * math.pi * r * 5e-12) / 1e6:12.0f}")
print("  TVS pF   corner on a 50 ohm line, MHz")
for c in (0.2, 0.5, 1.0, 5.0, 30.0):
    print(f"{c:8.1f}{1 / (2 * math.pi * 25 * c * 1e-12) / 1e6:10.0f}")
