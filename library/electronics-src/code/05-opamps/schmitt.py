"""Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger."""
r1, r2, vsat = 10e3, 100e3, 12.0
vt = r1 / r2 * vsat
print(f"R1 10k, R2 100k, output +-{vsat:.0f} V: thresholds +-{vt:.2f} V, hysteresis {2 * vt:.2f} V")

seed = 1
plain, plain_switches = -vsat, 0
schmitt, schmitt_switches, when = -vsat, 0, []
for k in range(800):
    # Two periods of a triangle from -2 V to +2 V ...
    phase = k % 400
    v = -2.0 + phase * 0.02 if phase < 200 else 6.0 - phase * 0.02
    # ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
    seed = (seed * 1103515245 + 12345) % 2147483648
    v += (seed / 2147483648 - 0.5) * 1.0
    level = vsat if v > 0 else -vsat
    if level != plain:
        plain, plain_switches = level, plain_switches + 1
    if (schmitt < 0 and v > vt) or (schmitt > 0 and v < -vt):
        schmitt, schmitt_switches = -schmitt, schmitt_switches + 1
        when.append(k)
print(f"plain comparator: {plain_switches} switches")
print(f"Schmitt trigger: {schmitt_switches} switches, at samples {', '.join(str(k) for k in when)}")
