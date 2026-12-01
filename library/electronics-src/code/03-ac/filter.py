"""RC low-pass and high-pass filters swept through the corner frequency, and decibels."""
import math

r, c = 1.6e3, 100e-9
fc = 1 / (2 * math.pi * r * c)
print(f"1.6k and 100 nF: f_c = {fc:.1f} Hz")
for f in (10.0, 100.0, fc, 10e3, 100e3):
    x = 2 * math.pi * f * r * c  # omega R C, which is f / f_c
    low = 1 / math.sqrt(1 + x * x)
    high = x / math.sqrt(1 + x * x)
    angle = math.atan(x) * 180 / math.pi
    print(f"  {f:8.1f} Hz: low-pass {20 * math.log10(low):8.3f} dB at {-angle:6.1f} deg, "
          f"high-pass {20 * math.log10(high):8.3f} dB at {90 - angle:5.1f} deg")
for ratio in (2.0, 10.0, 0.5, 0.1, 1 / math.sqrt(2)):
    print(f"ratio {ratio:.3f}: {20 * math.log10(ratio):7.2f} dB as voltages, {10 * math.log10(ratio):7.2f} dB as powers")
