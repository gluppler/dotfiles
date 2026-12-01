"""A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off."""
import math


def partial(t, terms):
    """4/pi times the sum of sin(k w t) / k over the first `terms` odd k; t in periods."""
    total = 0.0
    for n in range(terms):
        k = 2 * n + 1
        total += math.sin(2 * math.pi * k * t) / k
    return 4 / math.pi * total


for terms in (1, 3, 10, 50):
    peak = 0.0
    for s in range(1, 500):  # the high half of the period
        peak = max(peak, partial(s / 1000, terms))
    print(f"{terms:2d} odd harmonics: {partial(0.25, terms):.4f} mid-way along the high half, peak {peak:.4f}")
print("the peak settles near 1.18, not 1: the Gibbs overshoot never goes away")
for k in (1, 3, 5, 7, 9, 21, 99):
    print(f"a 10 MHz clock's harmonic {k:2d}, at {10 * k:4d} MHz: {20 * math.log10(1 / k):6.1f} dB")
