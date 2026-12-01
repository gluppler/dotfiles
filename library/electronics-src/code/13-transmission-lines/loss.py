"""Skin depth and the two losses of a 50 ohm microstrip on FR-4."""
import math

C0 = 299792458.0
MU0 = 4e-7 * math.pi     # permeability of free space, H/m
SIGMA = 5.8e7            # conductivity of copper, S/m
DB = 20 / math.log(10)   # decibels per neper


def skin_depth(f):
    return 1 / math.sqrt(math.pi * f * MU0 * SIGMA)


def microstrip_loss(f, w, z0, er, e_eff, tan_d):
    """Conductor and dielectric attenuation in dB per metre."""
    rs = math.sqrt(math.pi * f * MU0 / SIGMA)          # surface resistance, ohm per square
    alpha_c = rs / (z0 * w)
    k0 = 2 * math.pi * f / C0
    alpha_d = k0 * er * (e_eff - 1) * tan_d / (2 * math.sqrt(e_eff) * (er - 1))
    return DB * alpha_c, DB * alpha_d


w, z0, er, e_eff, tan_d = 0.389e-3, 50.2, 4.3, 3.266, 0.02
print("50 ohm microstrip, w 0.389 mm on FR-4 (er 4.3, tan d 0.02):")
for f in (0.1e9, 1e9, 5e9, 10e9):
    ac, ad = microstrip_loss(f, w, z0, er, e_eff, tan_d)
    print(f"  {f / 1e9:.1f} GHz: skin depth {skin_depth(f) * 1e6:.2f} um, conductor {ac:.2f} dB/m, "
          f"dielectric {ad:.2f} dB/m, 250 mm loses {(ac + ad) * 0.25:.2f} dB")
