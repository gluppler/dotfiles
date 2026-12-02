"""Resistance against temperature, R(T) = R0 (1 + alpha (T - 25 C)), and what it does to a 1:1
divider. Separate parts may drift in opposite directions; the parts of a network drift together, so
only their difference, the tracking, moves the ratio. Then the voltage coefficient, and a
worst-case budget of tolerance, temperature and life drift for three kinds of part."""


def r_at(r0, ppm, t):
    """Resistance at t C of a part that is r0 at 25 C, with a tempco in ppm per C."""
    return r0 * (1 + ppm * 1e-6 * (t - 25))


print("10 kohm at 100 ppm/C:", ", ".join(f"{t} C {r_at(10e3, 100, t):.1f} ohm" for t in (-40, 25, 85, 125)))
for label, top, bottom in (("separate parts, +100 and -100 ppm/C", 100, -100),
                           ("thin-film network, 25 ppm/C tracking to 2", 25, 23),
                           ("foil network, 2 ppm/C tracking to 0.4", 2, 1.6)):
    print(f"{label}:")
    for t in (-40, 85):
        upper, lower = r_at(10e3, top, t), r_at(10e3, bottom, t)
        ratio = lower / (upper + lower)
        print(f"  at {t:3d} C the 1:1 divider gives {ratio:.6f}, {(ratio - 0.5) / 0.5 * 1e6:.1f} ppm off")
for volts in (50, 200):
    print(f"5 ppm/V with {volts} V across it: {5e-6 * volts * 100:.3f}% lower")
print("worst case from -40 to 85 C, the 65 C furthest from 25 C:")
for kind, tol, ppm, life in (("thick film", 1.0, 100, 1.0), ("thin film", 0.1, 25, 0.25), ("metal foil", 0.01, 2, 0.02)):
    swing = ppm * 1e-6 * 65 * 100
    print(f"  {kind:10s}: {tol:.2f}% tolerance + {swing:.4f}% temperature + {life:.2f}% life = {tol + swing + life:.4f}%")
