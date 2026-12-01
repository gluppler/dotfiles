"""A real capacitor: its capacitance C in series with an inductance ESL, from its terminations and
mounting, and a resistance ESR, from its plates and the losses of its dielectric:
Z = ESR + j (w ESL - 1 / (w C)). Below the self-resonant frequency f0 = 1 / (2 pi sqrt(ESL C)) it acts
as a capacitor, at f0 only the ESR is left, and above it acts as an inductor. The dissipation factor
tan d = w C ESR is the share of energy lost each cycle."""
import math

pi = math.pi
parts = (("10 nF with 1 nH", 10e-9, 1.0e-9, 0.050),
         ("100 nF X7R 0402", 100e-9, 0.4e-9, 0.030),
         ("1 uF X7R 0603", 1e-6, 0.6e-9, 0.010),
         ("10 uF X5R 0805", 10e-6, 0.8e-9, 0.005),
         ("100 uF aluminium can", 100e-6, 4.0e-9, 0.150),
         ("100 uF polymer", 100e-6, 2.0e-9, 0.015))
freqs = (1e4, 1e5, 1e6, 1e7, 1e8)
print("part                   f0 MHz      10 kHz     100 kHz       1 MHz      10 MHz     100 MHz")
for name, c, esl, esr in parts:
    f0 = 1 / (2 * pi * math.sqrt(esl * c))
    row = f"{name:20s} {f0 / 1e6:8.3f}"
    for fq in freqs:
        w = 2 * pi * fq
        x = w * esl - 1 / (w * c)
        row += f" {math.hypot(esr, x):10.4f}" + ("C" if x < 0 else "L")
    print(row)
print("ohms; C: still capacitive, L: past resonance")
print("dissipation factor at 120 Hz and at 1 kHz, tan d = w C ESR:")
for name, c, esl, esr in parts[4:]:
    print(f"  {name}: {2 * pi * 120 * c * esr * 100:.2f}% and {2 * pi * 1e3 * c * esr * 100:.2f}%")
