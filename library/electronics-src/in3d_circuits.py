"""3D views of equations in the AC and digital chapters."""
import math

import page
from in3d import Model, curve, register


# 03 AC.
def helix(turns=2, samples=240, length=6.0, radius=1.0, phase=0.0):
    return [(length * k / samples, radius * math.cos(2 * math.pi * turns * k / samples + phase),
             radius * math.sin(2 * math.pi * turns * k / samples + phase)) for k in range(samples + 1)]


page.IN3D['Sinusoid'] = lambda: curve(
    'A sinusoid as a turning phasor', helix(), [((0, 0, 0), (6.4, 0, 0), 'ωt'), ((0, 0, 0), (0, 1, 0), 'V_p')],
    'A point going round a circle at ω while the circle moves along time traces this helix. Its shadow on the back '
    'wall (dotted) is V_p sin(ωt + φ); its shadow on the floor (dashed) is the cosine. Changing φ just turns the '
    'helix about its axis.')
page.IN3D["Euler's formula"] = lambda: curve(
    "Euler's formula", helix(2, 240, 6.0),
    [((0, 0, 0), (6.4, 0, 0), 'θ'), ((0, 0, 0), (0, 1.3, 0), 'Re'), ((0, 0, 0), (0, 0, 1.3), 'Im')],
    'e^{jθ} as θ grows: a point on the unit circle of the complex plane, drawn moving along θ, is a helix. Its shadow '
    'on the floor is cos θ, the real part; on the back wall, sin θ, the imaginary part.')


def impedance_paths():
    out = []
    for name, z in (('resistor, 100 Ω', lambda w: complex(100, 0)), ('inductor, 1 mH', lambda w: complex(0, w * 1e-3)),
                    ('capacitor, 1 µF', lambda w: complex(0, -1 / (w * 1e-6)))):
        pts = []
        for k in range(121):
            f = 10 ** (1 + 4 * k / 120)
            value = z(2 * math.pi * f)
            pts.append((6 * k / 120, max(-3, min(3, value.real / 100)), max(-3, min(3, value.imag / 100))))
        out.append((name, pts))
    return out


page.IN3D['Impedance'] = lambda: curve(
    'Impedance of R, L and C against frequency', None,
    [((0, 0, 0), (6.4, 0, 0), 'f, 10 Hz to 100 kHz'), ((0, 0, 0), (0, 1.2, 0), 'Re Z'),
     ((0, 0, 0), (0, 0, 1.2), 'Im Z')],
    'Impedance as a point in the complex plane, moving as frequency rises (along). A resistor stays put on the real '
    'axis; an inductor climbs the positive imaginary axis; a capacitor starts far down the negative imaginary axis '
    'and rises towards zero. Values are clipped at ±300 Ω.', walls=False, frames=impedance_paths())

# 06 Digital.


@register("Two's complement")
def twos():
    m = Model("Four-bit two's complement on a wheel", 900, 420, azimuth=-30, elevation=30)
    pts = []
    for n in range(16):
        angle = 2 * math.pi * n / 16
        signed = n - 16 if n >= 8 else n
        p = (2 * math.cos(angle), 2 * math.sin(angle), signed * 0.15)
        pts.append(p)
        m.line([(p[0], p[1], 0), p], 'w faint')
        m.point(p, 4)
        m.label(p, f'{n:04b} = {signed}', 0, -10)
    m.line(pts[:8], 'w curve')
    m.line(pts[8:], 'w curve')
    m.line([pts[7], pts[8]], 'w dash')
    m.line([(2 * math.cos(2 * math.pi * k / 64), 2 * math.sin(2 * math.pi * k / 64), 0) for k in range(65)], 'w faint')
    return m, ('The 16 four-bit patterns round a wheel, as a counter steps through them, raised to their signed value. '
               'Counting up climbs from 0 to +7, then the dashed step drops to −8 (overflow) and climbs back to −1, '
               'which sits next to 0. Negating is reflecting across the wheel: invert the bits and add 1.')


def cube(title, functions, names, note):
    m = Model(title, 900, 420, azimuth=-35, elevation=25)
    corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    for a, b in ((p, q) for p in corners for q in corners if sum(abs(x - y) for x, y in zip(p, q)) == 1 and p < q):
        # Stopped short of the corners, so the dots there stay whole whichever way the cube is turned.
        m.line([tuple(2 * u + 0.12 * (v - u) for u, v in zip(a, b)), tuple(2 * v - 0.12 * (v - u) for u, v in zip(a, b))],
               'w faint')
    for k, name in enumerate(names):
        tip = tuple(2.5 if i == k else 0 for i in range(3))
        m.arrow((0, 0, 0), tip)
        m.label(tip, name, 0, -8, cls='t')
    for label, fn in functions:
        m.frame(label)
        for a, b, c in corners:
            p = (2 * a, 2 * b, 2 * c)
            m.point(p, 7, 'fill' if fn(a, b, c) else 'w hollow')
            m.label((p[0] + 0.18, p[1], p[2] + 0.18), f'{fn(a, b, c)}')
    return m, note


page.IN3D['Full adder'] = lambda: cube(
    'A full adder on the cube of its inputs',
    [('S', lambda a, b, c: a ^ b ^ c), ('C_out', lambda a, b, c: (a & b) | (c & (a ^ b)))], ('A', 'B', 'C_in'),
    'Each corner of the cube is one combination of A, B and C_in; filled corners output 1. The sum is 1 on corners '
    'with an odd number of 1s, a checkerboard; the carry is 1 on the corners with two or three 1s, the corners '
    'nearest the far vertex.')
page.IN3D['Multiplexer'] = lambda: cube(
    'A 2:1 multiplexer on the cube of its inputs', [('Y', lambda s, d0, d1: d1 if s else d0)], ('S', 'D_0', 'D_1'),
    'Filled corners output 1. On the face S = 0 the output copies D₀; on the face S = 1 it copies D₁: the select '
    'input chooses which face, and so which data input, decides.')
