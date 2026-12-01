"""A chip resistor at high frequency: R in series with its inductance L, with capacitance C across
both, so Z = (R + j w L) / (1 - w^2 L C + j w R C). Low values turn inductive, high values
capacitive, and a value near sqrt(L / C) stays flat the longest. Then a leaded 22 Mohm part with
0.5 pF across it."""
import math

L, C = 0.5e-9, 0.05e-12  # about right for an 0603 part: 0.5 nH, and 0.05 pF across it
pi = math.pi


def z(r, f):
    """Magnitude and phase in degrees of the impedance at frequency f."""
    w = 2 * pi * f
    a, b = r, w * L
    c, d = 1 - w * w * L * C, w * r * C
    mag = math.sqrt(a * a + b * b) / math.sqrt(c * c + d * d)
    return mag, (math.atan2(b, a) - math.atan2(d, c)) * 180 / pi


def tidy(x):
    """No minus sign on a value that prints as 0.0."""
    return 0.0 if abs(x) < 0.05 else x


print(f"sqrt(L / C) = {math.sqrt(L / C):.1f} ohm")
print("|Z| / R and phase in degrees at 1 MHz, 10 MHz, 100 MHz, 1 GHz and 3 GHz:")
for r in (1.0, 10.0, 100.0, 1e3, 10e3, 1e6):
    row = f"{r:8.0f} ohm"
    for f in (1e6, 1e7, 1e8, 1e9, 3e9):
        mag, phase = z(r, f)
        row += f"  {mag / r:6.3f} {tidy(phase):6.1f}"
    print(row)
for r in (1.0, 10.0, 100.0, 1e3, 10e3, 1e6):
    f_l, f_c = r / (2 * pi * L), 1 / (2 * pi * r * C)
    if abs(f_l - f_c) < 1e-9 * f_l:
        print(f"{r:8.0f} ohm: both corners at {f_l / 1e6:.1f} MHz, and their first effects cancel")
    elif f_l < f_c:
        print(f"{r:8.0f} ohm: turns inductive from R / (2 pi L) = {f_l / 1e6:.1f} MHz")
    else:
        print(f"{r:8.0f} ohm: turns capacitive from 1 / (2 pi R C) = {f_c / 1e6:.1f} MHz")
r, c = 22e6, 0.5e-12
print(f"22 Mohm with 0.5 pF across it: the capacitor's reactance falls to a tenth of R at "
      f"{10 / (2 * pi * r * c) / 1e3:.1f} kHz")
