"""Real, reactive and apparent power in a load with a phase angle, and correcting its power factor."""
import math

v, f = 230.0, 50.0
z_re, z_im = 40.0, 30.0  # a motor-like load, resistive and inductive
z = math.hypot(z_re, z_im)
phi = math.atan2(z_im, z_re)
i = v / z
p, q, s = v * i * math.cos(phi), v * i * math.sin(phi), v * i
print(f"{v:.0f} V RMS across {z_re:.0f} + {z_im:.0f}j ohm: {i:.2f} A, current lags by {phi * 180 / math.pi:.2f} deg")
print(f"  P {p:.1f} W, Q {q:.1f} var, S {s:.1f} VA, power factor {p / s:.3f}")
cap = q / (2 * math.pi * f * v * v)  # a capacitor whose reactive power cancels Q
print(f"  {cap * 1e6:.1f} uF across it supplies the {q:.1f} var; the line current falls to {p / v:.2f} A")
for name, angle in (("a resistor", 0.0), ("an ideal inductor", 90.0), ("equal R and X", 45.0)):
    print(f"  {name}: power factor {math.cos(angle * math.pi / 180):.3f}")
