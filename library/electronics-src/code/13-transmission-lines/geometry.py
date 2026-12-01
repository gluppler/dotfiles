"""Characteristic impedance from the shape of the conductors."""
import math

C0 = 299792458.0       # speed of light in vacuum, m/s
ETA0 = 376.730313668   # impedance of free space, ohm


def microstrip(w, h, er):
    """Effective permittivity and Z0 of a thin microstrip (Hammerstad and Wheeler)."""
    u = w / h
    e_eff = (er + 1) / 2 + (er - 1) / 2 / math.sqrt(1 + 12 / u)
    if u <= 1:
        z0 = 60 / math.sqrt(e_eff) * math.log(8 / u + u / 4)
    else:
        z0 = 120 * math.pi / (math.sqrt(e_eff) * (u + 1.393 + 0.667 * math.log(u + 1.444)))
    return e_eff, z0


def microstrip_width(z0, h, er):
    """Strip width for a wanted Z0: the inverse of the formulas above."""
    a = z0 / 60 * math.sqrt((er + 1) / 2) + (er - 1) / (er + 1) * (0.23 + 0.11 / er)
    b = 377 * math.pi / (2 * z0 * math.sqrt(er))
    u = 8 * math.exp(a) / (math.exp(2 * a) - 2)
    if u > 2:
        u = 2 / math.pi * (b - 1 - math.log(2 * b - 1)
                           + (er - 1) / (2 * er) * (math.log(b - 1) + 0.39 - 0.61 / er))
    return u * h


def ipc_microstrip(w, h, t, er):
    """The IPC-2141 approximation, which includes the copper thickness t."""
    return 87 / math.sqrt(er + 1.41) * math.log(5.98 * h / (0.8 * w + t))


def stripline_width(z0, b, er):
    """Width of a thin strip centred between planes b apart, for a wanted Z0."""
    x = 30 * math.pi / (math.sqrt(er) * z0) - 0.441
    if math.sqrt(er) * z0 < 120:
        return x * b
    return (0.85 - math.sqrt(0.6 - x)) * b


def coax(d_outer, d_inner, er):
    return ETA0 / (2 * math.pi * math.sqrt(er)) * math.log(d_outer / d_inner)


er, h = 4.3, 0.2e-3
w = microstrip_width(50, h, er)
e_eff, z0 = microstrip(w, h, er)
v = C0 / math.sqrt(e_eff)
print(f"microstrip on FR-4 (er {er}, h {h * 1e3:.2f} mm): 50 ohm needs w = {w * 1e3:.3f} mm")
print(f"  check: er_eff {e_eff:.3f}, Z0 {z0:.1f} ohm; "
      f"IPC-2141 with 35 um copper gives {ipc_microstrip(w, h, 35e-6, er):.1f} ohm")
print(f"  per metre: L {z0 / v * 1e9:.1f} nH, C {1 / (z0 * v) * 1e12:.1f} pF, "
      f"delay {1 / v * 1e9:.2f} ns")
print(f"stripline (er {er}, planes 0.50 mm apart): 50 ohm needs w = "
      f"{stripline_width(50, 0.5e-3, er) * 1e3:.3f} mm")
print(f"coax (er 2.25, d 0.90 mm, D 2.95 mm): Z0 {coax(2.95, 0.90, 2.25):.1f} ohm")
