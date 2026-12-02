"""A real inductor: its inductance, the resistance of its wire in series, and the capacitance between
its turns across both, Z = (R + j w L) / (1 - w^2 L C + j w R C). Below its self-resonant frequency
f0 = 1 / (2 pi sqrt(L C)) it acts as an inductor; above, as a capacitor. Q = w L / R says how little
it loses, with R the resistance at the working frequency, which skin effect and core loss make far
larger than the DC resistance. Current crowds to the surface of a wire within a skin depth d = sqrt(rho / (pi f mu)),
so only an outer ring of a thick wire carries it, and its resistance rises."""
import math

pi = math.pi
# name, L, DC resistance, resistance where it is used, that frequency, capacitance across it
parts = (("100 nH wirewound chip", 100e-9, 0.08, 0.6, 1e8, 0.05e-12),
         ("10 uH shielded power", 10e-6, 0.025, 1.8, 1e6, 4e-12),
         ("1 mH drum", 1e-3, 2.5, 2.5, 1e4, 8e-12))
print("part                    f0 MHz   Q where used      |Z| at 100 kHz   1 MHz      10 MHz    100 MHz")
for name, ell, r, rac, fuse, c in parts:
    f0 = 1 / (2 * pi * math.sqrt(ell * c))
    row = f"{name:22s} {f0 / 1e6:8.2f} {2 * pi * fuse * ell / rac:6.1f} at {fuse / 1e6:5.2f} MHz"
    for fq in (1e5, 1e6, 1e7, 1e8):
        w = 2 * pi * fq
        nr, ni, dr, di = r, w * ell, 1 - w * w * ell * c, w * r * c  # Z = (nr + j ni) / (dr + j di)
        row += f" {math.hypot(nr, ni) / math.hypot(dr, di):10.2f}" + ("L" if ni * dr - nr * di > 0 else "C")
    print(row)
rho, mu0 = 1.72e-8, 4e-7 * pi  # copper, ohm m; H/m
radius = 0.5e-3  # a 1 mm wire
print("copper skin depth, and the resistance of 1 mm wire against its DC value:")
for fq in (50.0, 1e4, 1e5, 1e6, 1e7, 1e8):
    depth = math.sqrt(rho / (pi * fq * mu0))
    inner = max(radius - depth, 0.0)
    ratio = radius * radius / (radius * radius - inner * inner)
    print(f"  {fq:11.0f} Hz: {depth * 1e6:8.2f} um, x{ratio:6.2f}")
