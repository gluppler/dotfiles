"""Track resistance by counting squares: R = R_s L / w with R_s = rho / t, the voltage it drops
and the power it wastes, and how much it rises as the copper warms."""

rho, alpha = 1.72e-8, 0.00393  # copper: ohm m, and the rise per degree
for ounces in (1, 2):
    t = 35e-6 * ounces
    print(f"{ounces} oz copper, {t * 1e6:.0f} um: R_s = rho / t = {rho / t * 1000:.3f} mohm per square")
sheet = rho / 35e-6
for w, length in ((0.15, 30), (0.25, 100), (0.5, 100), (1.0, 100), (3.0, 50)):
    squares = length / w
    r = sheet * squares
    print(f"{w:4.2f} mm by {length:3d} mm: {squares:4.0f} squares, {r * 1000:6.1f} mohm; at 1 A it drops "
          f"{r:.3f} V and turns {r * 1000:6.1f} mW to heat")
r = sheet * 100 / 0.25
for rise in (10, 20, 40):
    print(f"the 0.25 mm track {rise:2d} C warmer: {r * (1 + alpha * rise) * 1000:.1f} mohm, "
          f"{alpha * rise * 100:.1f}% more")
