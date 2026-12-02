"""Aliasing: where frequencies above half the sampling rate land, and samples that cannot
tell two sines apart."""
import math


def tidy(x):
    """Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


def alias(f, fs):
    """|f - k f_s| for the nearest whole k: the frequency the samples show."""
    k = math.floor(f / fs + 0.5)
    return abs(f - k * fs)


fs = 10e3
for f in (1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3):
    print(f"{f / 1e3:2.0f} kHz sampled at {fs / 1e3:.0f} kHz looks like {alias(f, fs) / 1e3:.0f} kHz")
for n in range(6):
    a = math.sin(2 * math.pi * 1e3 * n / fs)
    b = math.sin(2 * math.pi * 11e3 * n / fs)
    print(f"sample {n}: 1 kHz gives {tidy(a):7.4f}, 11 kHz gives {tidy(b):7.4f}")
print(f"to keep audio up to 20 kHz, sample faster than {2 * 20e3 / 1e3:.0f} kHz; CDs use 44.1 kHz")
