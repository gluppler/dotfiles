"""A current-sense resistor: R = V_full / I_full, and the power it takes, I^2 R. The solder and copper
at each end add resistance that only a four-terminal (Kelvin) connection leaves out; the element's
tempco and the thermocouple voltage where it meets the copper set the rest of the error."""

full, drop = 10.0, 0.05  # A at full scale, and the drop wanted then, V
r = drop / full
p = full * full * r
print(f"{drop * 1e3:.0f} mV at {full:.0f} A: R = {r * 1e3:.1f} mohm, taking {p:.2f} W at full scale, "
      f"{p / 2 * 100:.0f}% of a 2 W part")
pad = 0.25e-3  # ohm of solder and copper at each end, inside the current path
two = r + 2 * pad
print(f"measured at the current pads: {two * 1e3:.2f} mohm, {(two - r) / r * 100:.1f}% high; "
      f"at separate sense pads: {r * 1e3:.2f} mohm")
for rise in (10, 40):
    for name, ppm in (("manganin element, 50 ppm/C", 50), ("copper track, 3930 ppm/C", 3930)):
        print(f"{rise} C warmer, {name}: reads {ppm * 1e-6 * rise * 100:.2f}% high")
emf = 1e-6 * 3  # manganin against copper: about 1 uV per C, with the ends 3 C apart
for amps in (10.0, 1.0, 0.1, 0.01):
    v = amps * r
    print(f"{amps:6.2f} A: {v * 1e6:8.1f} uV across it, and 3 uV of thermocouple voltage is {emf / v * 100:.3f}% of that")
