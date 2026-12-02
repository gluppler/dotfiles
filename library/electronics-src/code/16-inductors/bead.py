"""A ferrite bead: a lossy inductor. Below a few megahertz it is a small inductance; higher up the
ferrite's losses make it a resistance, which turns noise into heat. A model: L, R and C in parallel,
in series with the resistance of the conductor, gives |Z| = sqrt(R_s^2 + X^2) as datasheets plot it.
Between a source Zs and a load Zl it attenuates by IL = 20 log10 |Zs + Zl + Zb| / |Zs + Zl|. Direct
current saturates the ferrite and lowers its impedance. The model's numbers are illustrative."""
import math

pi = math.pi
rdc, ell0, rp, cp = 0.15, 1.5e-6, 800.0, 0.25e-12  # ohm, H, ohm, F


def bead(fq, amps=0.0):
    """Series resistance and reactance of the bead at fq with a direct current through it."""
    w = 2 * pi * fq
    ell = ell0 / (1 + amps / 0.3)
    g, b = 1 / rp, w * cp - 1 / (w * ell)  # admittance of the parallel L, R and C
    mag = g * g + b * b
    return rdc + g / mag, -b / mag


print("    MHz        R        X      |Z|   |Z| at 0.5 A   loss in 50 ohm   on a 0.1 ohm supply")
for fq in (1e6, 10e6, 30e6, 100e6, 300e6, 1e9):
    r, x = bead(fq)
    r5, x5 = bead(fq, 0.5)
    signal = 20 * math.log10(math.hypot(100 + r, x) / 100)
    supply = 20 * math.log10(math.hypot(0.1 + r, x) / 0.1)
    print(f"{fq / 1e6:7.0f} {r:8.1f} {x:8.1f} {math.hypot(r, x):8.1f} {math.hypot(r5, x5):11.1f} {signal:13.1f} dB"
          f" {supply:15.1f} dB")
c, esr = 10e-6, 0.010  # the capacitor after the bead
f0 = 1 / (2 * pi * math.sqrt(ell0 * c))
gain = math.sqrt(ell0 / c) / (rdc + esr)
print(f"bead with 10 uF after it: resonates at {f0 / 1e3:.1f} kHz and there gains x{gain:.2f} "
      f"({20 * math.log10(gain):.1f} dB) instead of filtering")
extra = 2 * math.sqrt(ell0 / c) - rdc - esr
print(f"about {extra:.2f} ohm more in series, or a lossy capacitor, brings Q down to 0.5 and the peak goes")
