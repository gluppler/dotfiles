"""Supply bounce, dV = L di/dt: the dip at a chip's supply pin when its current steps, for
decoupling capacitors placed further and further away, against the droop of the capacitor's
own charge."""

per_mm = 1e-9          # henries per millimetre of thin track, roughly, out and back
step, rise = 0.1, 10e-9  # a 100 mA step in 10 ns
print(f"a {step * 1000:.0f} mA step in {rise * 1e9:.0f} ns: di/dt = {step / rise / 1e6:.0f} mA/ns")
for mm in (2, 5, 10, 20, 50):
    dip = mm * per_mm * step / rise
    print(f"  {mm:2d} mm of path, {mm * per_mm * 1e9:2.0f} nH: the pin dips {dip * 1000:5.0f} mV, "
          f"{dip / 3.3 * 100:4.1f}% of 3.3 V")
print(f"with 1 ns edges the 2 mm path dips {2 * per_mm * step / 1e-9 * 1000:.0f} mV: faster edges need "
      f"shorter paths")
allowed = 0.05 * 3.3  # 5% of the supply
most = allowed / (step / rise)
print(f"to stay within 5%, {allowed * 1000:.0f} mV, the path may be {most * 1e9:.1f} nH: no more than "
      f"{int(most / per_mm)} whole mm")
for c in (10e-9, 100e-9, 1e-6):
    charge = step * 50e-9  # the step lasting 50 ns
    print(f"{c * 1e9:6.0f} nF gives up {charge * 1e9:.0f} nC in 50 ns and droops {charge / c * 1000:6.1f} mV")
