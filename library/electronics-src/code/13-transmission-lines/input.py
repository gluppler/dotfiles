"""Impedance seen through a length of lossless line, stubs, and a quarter-wave transformer."""
import math


def z_in(zl, z0, theta):
    """Looking into a line of impedance z0 and electrical length theta (radians) ending in zl."""
    t = math.tan(theta)
    return z0 * (zl + 1j * z0 * t) / (z0 + 1j * zl * t)


def tidy(x):
    """Round away the -0.0 that floating point leaves near zero."""
    return 0.0 if abs(x) < 0.005 else x


def show(z):
    sign = "-" if tidy(z.imag) < 0 else "+"
    return f"{tidy(z.real):.1f}{sign}{abs(tidy(z.imag)):.1f}j ohm"


z0 = 50.0
print("100 ohm load on a 50 ohm line, seen from the other end:")
for eighths in (1, 2, 3, 4):
    print(f"  {eighths}/8 wavelength: {show(z_in(100.0, z0, math.pi * eighths / 4))}")
print(f"short-circuited stub, 1/8 wavelength: {show(1j * z0 * math.tan(math.pi / 4))}")
print(f"open-circuited stub, 1/8 wavelength: {show(-1j * z0 / math.tan(math.pi / 4))}")

z1 = math.sqrt(z0 * 100.0)
print(f"quarter-wave transformer from 100 ohm to 50 ohm: {z1:.2f} ohm")
for tenths in (6, 8, 10, 12, 14):
    z = z_in(100.0, z1, math.pi / 2 * tenths / 10)
    print(f"  at {tenths / 10:.1f} f0: |gamma| {abs((z - z0) / (z + z0)):.3f}")
gm = 0.1
ratio = gm / math.sqrt(1 - gm * gm) * 2 * math.sqrt(z0 * 100.0) / abs(100.0 - z0)
print(f"  bandwidth for |gamma| below {gm}: {(2 - 4 / math.pi * math.acos(ratio)) * 100:.1f} %")
