"""An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters."""
import math


def tidy(x):
    """Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


rin, rf, cf = 10e3, 100e3, 1.6e-9
fc = 1 / (2 * math.pi * rf * cf)
print(f"inverting low-pass, 100k over 10k with 1.6 nF: gain {rf / rin:.0f}, f_c {fc:.1f} Hz")
for ratio in (0.1, 1.0, 10.0):
    mag = rf / rin / math.sqrt(1 + ratio * ratio)
    print(f"  {ratio * fc:7.1f} Hz: gain {mag:6.3f}, {20 * math.log10(mag):6.2f} dB")
r1, r2 = 10e3, 10e3
for c1, c2 in ((10e-9, 10e-9), (20e-9, 10e-9), (40e-9, 10e-9)):
    root = math.sqrt(r1 * r2 * c1 * c2)
    fc = 1 / (2 * math.pi * root)
    q = root / (c2 * (r1 + r2))
    print(f"Sallen-Key, 10k and 10k, C1 {c1 * 1e9:.0f} nF, C2 {c2 * 1e9:.0f} nF: f_c {fc:.1f} Hz, Q {q:.3f}")
    for ratio in (0.5, 1.0, 2.0, 10.0):
        re, im = 1 - ratio * ratio, ratio / q  # H = 1 / (1 - x^2 + j x / Q), x = f / f_c
        print(f"    at {ratio:4.1f} f_c: {tidy(-10 * math.log10(re * re + im * im)):7.2f} dB")
