"""Controlled impedance: microstrip impedance by IPC-2141, the width for 50 ohms, the effective
permittivity, how fast a signal travels, and how long a track can be before it must be
treated as a transmission line."""
import math

er, t = 4.3, 0.035  # FR-4 and 1 oz copper, mm


def impedance(w, h):
    return 87 / math.sqrt(er + 1.41) * math.log(5.98 * h / (0.8 * w + t))


def width_for(ohms, h):
    return (5.98 * h * math.exp(-ohms * math.sqrt(er + 1.41) / 87) - t) / 0.8


def effective(w, h):
    return (er + 1) / 2 + (er - 1) / 2 / math.sqrt(1 + 12 * h / w)


h = 0.2  # mm of prepreg to the plane below
for w in (0.1, 0.2, 0.3, 0.38):
    print(f"w {w:.2f} mm over h {h:.1f} mm, w/h {w / h:.2f}: Z0 = {impedance(w, h):6.2f} ohm")
w50 = width_for(50, h)
print(f"50 ohm needs {w50:.4f} mm; back through the formula: {impedance(w50, h):.4f} ohm")
print(f"on a 1.6 mm two-layer board it needs {width_for(50, 1.6):.3f} mm")
e = effective(w50, h)
speed = 299.792458 / math.sqrt(e)  # mm per ns
inner = 299.792458 / math.sqrt(er)
print(f"effective permittivity {e:.4f}: {speed:.1f} mm/ns on the surface, {inner:.1f} mm/ns inside the board")
print(f"100 mm of the 50 ohm track delays a signal {100 / speed:.4f} ns")
for rise in (5.0, 1.0, 0.5, 0.1):
    print(f"rise time {rise:3.1f} ns: a transmission line beyond {speed * rise / 6:6.1f} mm, a sixth of the rise time")
