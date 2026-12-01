"""The resonant frequency, damping ratio and quality factor of a series RLC circuit."""
import math

l, c = 10e-6, 100e-9
w0 = 1 / math.sqrt(l * c)
f0 = w0 / (2 * math.pi)
print(f"10 uH and 100 nF: omega_0 {w0:.0f} rad/s, f_0 {f0 / 1e3:.3f} kHz, sqrt(L/C) {math.sqrt(l / c):.2f} ohm")
for r in (1.0, 5.0, 20.0, 50.0):
    zeta = r / 2 * math.sqrt(c / l)
    q = 1 / (2 * zeta)
    if abs(zeta - 1) < 1e-9:
        kind = "critically damped"
    elif zeta < 1:
        kind = f"rings at {f0 * math.sqrt(1 - zeta * zeta) / 1e3:.3f} kHz"
    else:
        kind = "overdamped"
    print(f"  R {r:4.0f} ohm: zeta {zeta:.3f}, Q {q:6.2f}, bandwidth {f0 / q / 1e3:7.3f} kHz, {kind}")
