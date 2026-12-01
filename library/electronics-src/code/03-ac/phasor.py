"""Euler's formula summed from its series, and the impedance of R, L and C in series."""
import math


def euler(theta, terms):
    """e^(j theta) as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k."""
    re, im = 1.0, 0.0
    sum_re, sum_im = 1.0, 0.0
    for k in range(1, terms):
        re, im = -im * theta / k, re * theta / k
        sum_re += re
        sum_im += im
    return sum_re, sum_im


for theta in (math.pi / 3, 1.0, 2.5):
    re, im = euler(theta, 20)
    print(f"theta {theta:.4f}: series {re:.6f} + {im:.6f}j, cos + j sin {math.cos(theta):.6f} + {math.sin(theta):.6f}j")

r, l, c = 100.0, 10e-6, 100e-9
print("100 ohm, 10 uH and 100 nF in series:")
for f in (1e3, 50e3, 500e3, 10e6):
    w = 2 * math.pi * f
    x_l, x_c = w * l, 1 / (w * c)
    x = x_l - x_c  # Z = R + j (omega L - 1 / (omega C))
    print(f"  {f / 1e3:8.0f} kHz: X_L {x_l:9.2f}, X_C {x_c:9.2f}, |Z| {math.hypot(r, x):9.2f} ohm "
          f"at {math.atan2(x, r) * 180 / math.pi:6.1f} deg")
