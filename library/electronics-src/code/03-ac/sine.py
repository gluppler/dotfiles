"""A sine wave's numbers, and RMS found by averaging the square over one period."""
import math


def wave(kind, x):
    """One period of a wave of peak 1, at x from 0 to 1."""
    if kind == 0:
        return math.sin(2 * math.pi * x)
    if kind == 1:
        return 1.0 if x < 0.5 else -1.0
    return 4 * x - 1 if x < 0.5 else 3 - 4 * x


def rms(kind, samples):
    """The square root of the mean of v^2, by the midpoint rule."""
    total = 0.0
    for k in range(samples):
        x = wave(kind, (k + 0.5) / samples)
        total += x * x
    return math.sqrt(total / samples)


v_rms, f = 230.0, 50.0
v_p = v_rms * math.sqrt(2)
print(f"mains, {v_rms:.0f} V RMS at {f:.0f} Hz: V_p {v_p:.1f} V, V_pp {2 * v_p:.1f} V, "
      f"omega {2 * math.pi * f:.2f} rad/s, T {1 / f * 1e3:.0f} ms")
phase = 30.0
for t in (0.0, 2.5e-3, 5e-3, 10e-3):
    print(f"  with a {phase:.0f} deg phase, at {t * 1e3:.1f} ms: {v_p * math.sin(2 * math.pi * f * t + phase * math.pi / 180):.1f} V")
for kind, name, exact in ((0, "sine", 1 / math.sqrt(2)), (1, "square", 1.0), (2, "triangle", 1 / math.sqrt(3))):
    print(f"RMS of a {name} of peak 1: {rms(kind, 1000):.6f} from 1000 samples, exactly {exact:.6f}")
