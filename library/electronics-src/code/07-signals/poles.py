"""Poles of first- and second-order systems, their step responses, and the same poles sampled."""
import math

tau, gain = 0.5, 2.0
print(f"first order, K = {gain:.0f}, tau = {tau:.1f} s: one pole, at s = {-1 / tau:.1f}")
for t in (0.5, 1.0, 2.5):
    print(f"  step response at {t:.1f} s: {gain * (1 - math.exp(-t / tau)):.4f}")
w0, period = 10.0, 0.01  # rad/s, and a 10 ms sampling period for z = e^(sT)
for zeta in (0.2, 0.7, 1.0, 2.0, -0.1):
    if zeta < 1:
        re, im = -zeta * w0, w0 * math.sqrt(1 - zeta * zeta)
        overshoot = math.exp(-math.pi * zeta / math.sqrt(1 - zeta * zeta)) * 100
        words = f"s = {re:.3f} +- {im:.3f}j, overshoot {overshoot:.1f}%"
        radius = math.exp(re * period)
    else:
        root = w0 * math.sqrt(zeta * zeta - 1)
        a, b = -zeta * w0 + root, -zeta * w0 - root
        words = f"s = {a:.3f} and {b:.3f}, no overshoot"
        radius = math.exp(a * period)  # the slower pole is the larger z
    verdict = "stable" if radius < 1 else "unstable"
    print(f"zeta {zeta:4.1f}: {words}; |z| = {radius:.4f}, {verdict}")
