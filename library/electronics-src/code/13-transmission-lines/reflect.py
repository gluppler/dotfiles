"""Reflection coefficient, VSWR, return loss and mismatch loss of a load."""
import math


def reflection(zl, z0=50.0):
    """What a load zl does to a wave arriving on a line of impedance z0."""
    gamma = (zl - z0) / (zl + z0)
    mag = abs(gamma)
    vswr = (1 + mag) / (1 - mag)
    return_loss = -20 * math.log10(mag)
    mismatch_loss = -10 * math.log10(1 - mag * mag)
    return gamma, vswr, return_loss, mismatch_loss


for zl in (75 + 0j, 100 + 0j, 30 - 40j, 50 + 50j):
    gamma, vswr, rl, ml = reflection(zl)
    angle = math.degrees(math.atan2(gamma.imag + 0.0, gamma.real))
    sign = "-" if zl.imag < 0 else "+"
    print(f"ZL {zl.real:.0f}{sign}{abs(zl.imag):.0f}j ohm: |gamma| {abs(gamma):.3f} at {angle:.1f} deg, "
          f"VSWR {vswr:.2f}, return loss {rl:.1f} dB, mismatch loss {ml:.2f} dB")
