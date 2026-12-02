"""A touch pad charged through 1 Mohm: the time to reach the input threshold, t = R C ln(V / (V
- V_th)), counted by a 40 MHz clock, for the pad alone and with fingers of different sizes;
and how a higher threshold widens the gap."""
import math

r, period = 1e6, 25e-9  # ohms, and the clock
pad = 10e-12            # farads, the pad alone
for threshold, words in ((0.5, "half the supply"), (0.7, "a Schmitt input's 0.7 of the supply")):
    print(f"threshold {words}: ln(1 / (1 - {threshold:.1f})) = {math.log(1 / (1 - threshold)):.4f}")
    alone = int(r * pad * math.log(1 / (1 - threshold)) / period)
    for finger in (0.0, 2e-12, 5e-12, 10e-12):
        t = r * (pad + finger) * math.log(1 / (1 - threshold))
        counts = int(t / period)  # whole clock periods before the input reads high
        print(f"  {(pad + finger) * 1e12:2.0f} pF: {t * 1e6:6.3f} us, {counts:3d} counts, {counts - alone:3d} more than alone")
