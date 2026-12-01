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


# 15 Capacitors.
def antiresonance_paths():
    """Z of two capacitors in parallel, each with 1 nH and 10 mΩ in series, moving through the complex
    plane as frequency rises from 1 to 300 MHz: 1 µF with 10 nF, and two of 1 µF."""
    def branch(w, c):
        return complex(0.010, w * 1e-9 - 1 / (w * c))
    out = []
    for name, second in (('1 µF with 10 nF', 10e-9), ('two of 1 µF', 1e-6)):
        pts = []
        for k in range(12001):  # finely, then thinned to even steps along the curve, which races near the peak
            w = 2 * math.pi * 10 ** (6 + math.log10(300) * k / 12000)
            a, b = branch(w, 1e-6), branch(w, second)
            z = a * b / (a + b)
            point = (6 * k / 12000, max(-1.5, min(2.5, z.real)), max(-1.5, min(1.5, z.imag)))
            if not pts or k == 12000 or math.dist(point, pts[-1]) > 0.03:
                pts.append(point)
        out.append((name, pts))
    return out


page.IN3D[('15-capacitors', 'Anti-resonance')] = lambda: curve(
    'Impedance of two pairs of decoupling capacitors against frequency', None,
    [((0, 0, 0), (6.4, 0, 0), 'f, 1 to 300 MHz'), ((0, 0, 0), (0, 2.6, 0), 'Re Z, Ω'),
     ((0, 0, 0), (0, 0, 1.3), 'Im Z, Ω')],
    'Each pair as a point in the complex plane, in ohms, moving as frequency rises (along). Two of 1 µF stay '
    'close to the axis, turning from capacitive (below) to inductive (above) once. 1 µF with 10 nF swings out in '
    'a loop between the two resonances: at 35.8 MHz it is a resistance of 2.4 Ω, the anti-resonant peak.',
    walls=False, frames=antiresonance_paths())


def bead_paths():
    """Z of the ferrite bead of chapter 16 as frequency rises from 1 MHz to 3 GHz, with no DC and with 0.5 A:
    resistance along one axis, reactance along the other, in units of 300 Ω."""
    out = []
    for name, amps in (('no DC', 0.0), ('0.5 A DC', 0.5)):
        pts = []
        for k in range(6001):
            fq = 10 ** (6 + math.log10(3000) * k / 6000)
            w = 2 * math.pi * fq
            ell = 1.5e-6 / (1 + amps / 0.3)
            g, b = 1 / 800.0, w * 0.25e-12 - 1 / (w * ell)
            mag = g * g + b * b
            point = (6 * k / 6000, (0.15 + g / mag) / 300, -b / mag / 300)
            if not pts or k == 6000 or math.dist(point, pts[-1]) > 0.03:
                pts.append(point)
        out.append((name, pts))
    return out


page.IN3D[('16-inductors', 'Bead impedance')] = lambda: curve(
    'Impedance of a ferrite bead against frequency', None,
    [((0, 0, 0), (6.6, 0, 0), 'f'), ((0, 0, 0), (0, 2.9, 0), 'R, to 870 Ω'),
     ((0, 0, 0), (0, 0, 1.5), 'X, to 450 Ω')],
    'The bead as a point in the complex plane, resistance and reactance, moving as frequency rises from 1 MHz '
    'to 3 GHz (along). At '
    'first it is almost pure reactance, a small inductance. The point swings out towards resistance, reaches '
    '800 Ω of pure resistance near 260 MHz, and then turns capacitive (below). With 0.5 A flowing the ferrite is '
    'part saturated and the whole path shrinks.',
    walls=False, frames=bead_paths())
