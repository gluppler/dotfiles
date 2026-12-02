"""Where a return current flows, in a model of two paths through the ground plane: straight
back across the plane, with less resistance but a large loop, or right under the track, a
longer way round but the smallest loop. The current divides by the impedance of each,
Z = R + j 2 pi f L, so resistance rules at low frequency and inductance at high."""
import math

ra, la = 0.8e-3, 20e-9  # straight across: ohms and henries
rb, lb = 2.0e-3, 1e-9   # under the track
print("     frequency  share under the track")
for f in (0.0, 1e3, 1e4, 3e4, 1e5, 1e6, 1e7, 1e8):
    w = 2 * math.pi * f
    # I_b / I = Z_a / (Z_a + Z_b), as magnitudes
    za = math.sqrt(ra * ra + (w * la) * (w * la))
    total = math.sqrt((ra + rb) * (ra + rb) + (w * (la + lb)) * (w * (la + lb)))
    print(f"{f:14.0f} Hz  {za / total * 100:5.1f}%")
crossover = math.sqrt((rb * rb - ra * ra) / (la * la - lb * lb)) / (2 * math.pi)
print(f"the two paths carry equal shares at {crossover / 1e3:.2f} kHz, where |Z_a| = |Z_b|")
print(f"well above it the shares go as the inductances: {la / (la + lb) * 100:.1f}% under the track")
