"""A MOSFET's on-resistance rises with temperature, here by 0.6 % per C, so its loss heats it, which
raises the loss: TJ = TA + thJA I^2 R25 (1 + a (TJ - 25)). Solved for TJ, this settles if
thJA I^2 R25 a < 1 and runs away otherwise. An inductive load switched off with nothing to clamp it
drives the MOSFET into avalanche, which it survives only up to its rated energy:
E = L I^2 / 2 x VBR / (VBR - VDD), more than the energy the inductor held."""

ta, amps, a = 50.0, 10.0, 0.006
print("10 A held on in 50 C air:")
for name, r25, ja in (("4 mOhm, 40 C/W ", 0.004, 40.0), ("10 mOhm, 40 C/W", 0.010, 40.0),
                      ("20 mOhm, 40 C/W", 0.020, 40.0), ("25 mOhm, 70 C/W", 0.025, 70.0)):
    k = ja * amps * amps * r25
    den = 1 - k * a
    if den <= 0:
        print(f"  {name}: runs away; every degree adds more than a degree")
        continue
    tj = (ta + k * (1 - 25 * a)) / den
    r = r25 * (1 + a * (tj - 25))
    print(f"  {name}: junction {tj:6.1f} C, R {r * 1000:5.2f} mOhm, {amps * amps * r:5.2f} W"
          + (", over the 150 C limit" if tj > 150 else ""))
ell, i, vbr, vdd = 1e-3, 5.0, 60.0, 24.0
stored = ell * i * i / 2
print(f"1 mH carrying 5 A, switched off from 24 V with no clamp, VBR 60 V: the inductor held {stored * 1000:.1f} mJ, "
      f"the MOSFET takes {stored * vbr / (vbr - vdd) * 1000:.1f} mJ")
