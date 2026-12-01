"""3D views of equations in the chapters on parts."""
import math

import page
from in3d import curve


# 14 Resistors.
def resistor_paths():
    """Z / R of an 0603 chip (0.5 nH in series, 0.05 pF across) moving through the complex plane as
    frequency rises from 1 MHz to 30 GHz, for three values."""
    ell, cap = 0.5e-9, 0.05e-12
    out = []
    for name, r in (('1 Ω', 1.0), ('100 Ω', 100.0), ('10 kΩ', 10e3)):
        pts = []
        for k in range(161):
            w = 2 * math.pi * 10 ** (6 + 4.5 * k / 160)
            z = complex(r, w * ell) / complex(1 - w * w * ell * cap, w * r * cap) / r
            pts.append((6 * k / 160, max(-3, min(3, z.real)), max(-3, min(3, z.imag))))
        out.append((name, pts))
    return out


page.IN3D[('14-resistors', 'Resistor impedance')] = lambda: curve(
    'Impedance of three chip resistors against frequency', None,
    [((0, 0, 0), (6.4, 0, 0), 'f, 1 MHz to 30 GHz'), ((0, 0, 0), (0, 1.3, 0), 'Re Z / R'),
     ((0, 0, 0), (0, 0, 1.3), 'Im Z / R')],
    'Each value as a point in the complex plane, divided by its own R so all start at 1, moving as frequency rises '
    '(along). 1 Ω climbs the imaginary axis as its inductance takes over; 10 kΩ swings down and in towards zero as '
    'the capacitance across it shorts it; 100 Ω, near √(L/C), stays at 1 the longest. Clipped at ±3.',
    walls=False, frames=resistor_paths())
