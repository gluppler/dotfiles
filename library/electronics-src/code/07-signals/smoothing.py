"""Smoothing noisy readings: an 8-sample moving average and an exponential moving average
with alpha = 1/8, both in integers as firmware does them."""
import math

seed = 1
ring, total = [1000] * 8, 8000  # both start settled at the resting level, 1000
avg8 = 8 * 1000                 # eight times the exponential average
errors = [0, 0, 0]
print(" n   raw  mean8   ema8")
for n in range(48):
    seed = (seed * 1103515245 + 12345) % 2147483648
    x = (1000 if n < 16 else 2000) + (seed >> 16) % 129 - 64  # a step, plus noise of up to 64 each way
    total += x - ring[n % 8]  # a running sum: add the newest, drop the oldest
    ring[n % 8] = x
    mean = total >> 3
    avg8 += x - (avg8 >> 3)   # y += (x - y) / 8, kept scaled up by 8 so no step is lost
    ema = avg8 >> 3
    if n % 4 == 3:
        print(f"{n:2d}  {x:4d}   {mean:4d}   {ema:4d}")
    if n >= 32:
        for k, v in enumerate((x, mean, ema)):
            errors[k] += (v - 2000) * (v - 2000)
print(f"RMS error over the last 16 readings: raw {math.sqrt(errors[0] / 16):.1f}, "
      f"moving average {math.sqrt(errors[1] / 16):.1f}, exponential {math.sqrt(errors[2] / 16):.1f}")
dt = 1e-3
print(f"alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, {7 * dt * 1e3:.0f} ms, "
      f"a cutoff of {1 / (2 * math.pi * 7 * dt):.1f} Hz")
