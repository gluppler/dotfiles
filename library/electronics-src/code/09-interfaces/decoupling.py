"""Real capacitors: impedance against frequency with ESR and ESL, the self-resonant frequency,
and the load capacitors a crystal needs."""
import math

E12 = (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82)  # tenths of a picofarad, and ten times those

for name, c, esl, esr in (("100 nF", 100e-9, 1e-9, 0.02), ("10 uF", 10e-6, 2e-9, 0.005)):
    f0 = 1 / (2 * math.pi * math.sqrt(esl * c))
    print(f"{name}: ESL {esl * 1e9:.0f} nH, ESR {esr * 1000:.0f} mohm, self-resonant at {f0 / 1e6:.3f} MHz")
    for f in (1e5, 1e6, f0, 1e8, 1e9):
        w = 2 * math.pi * f
        x = w * esl - 1 / (w * c)  # the reactance: negative is a capacitor, positive an inductor
        z = math.sqrt(esr * esr + x * x)
        words = "only the ESR left" if abs(x) < 1e-9 else ("still a capacitor" if x < 0 else "now an inductor")
        print(f"  {f / 1e6:9.3f} MHz: |Z| = {z:9.4f} ohm, {words}")
for cl, stray in ((12.5, 4.0), (8.0, 4.0), (6.0, 3.0), (18.0, 4.0)):
    want = 2 * (cl - stray)
    best = 0
    for decade in (1, 10):
        for e in E12:
            if best == 0 or abs(e * decade - want * 10) < abs(best - want * 10):
                best = e * decade
    print(f"crystal C_L {cl:4.1f} pF, {stray:.0f} pF stray: C1 = C2 = 2 (C_L - C_stray) = {want:4.1f} pF, "
          f"fit {best / 10:4.1f} pF, giving {best / 10 / 2 + stray:5.2f} pF")
