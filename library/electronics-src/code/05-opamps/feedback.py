"""Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate."""
import math

a, rail = 100000.0, 12.0
for diff in (1e-6, 10e-6, 100e-6, 1e-3):
    out = a * diff
    print(f"open loop, inputs {diff * 1e6:4.0f} uV apart: A (v+ - v-) = {out:5.1f} V, "
          f"the output reaches {min(out, rail):4.1f} V")
beta = 0.01
for a in (1e3, 1e4, 1e5, 1e6):
    gain = a / (1 + a * beta)
    print(f"A {a:7.0f} with beta {beta:.2f}: closed-loop gain {gain:.3f}, "
          f"{(1 / beta - gain) * beta * 100:.3f}% short of 1 / beta")
gbw = 1e6
for gain in (1.0, 10.0, 100.0, 1000.0):
    print(f"GBW 1 MHz at a gain of {gain:4.0f}: bandwidth {gbw / gain / 1e3:7.1f} kHz")
v_p = 5.0
for name, slew in (("LM358", 0.3e6), ("MCP6002", 0.6e6), ("NE5532", 9e6), ("TL072", 13e6)):
    print(f"{name:8s} at {slew / 1e6:4.1f} V/us: a {v_p:.0f} V peak sine is full size up to "
          f"{slew / (2 * math.pi * v_p) / 1e3:6.1f} kHz")
