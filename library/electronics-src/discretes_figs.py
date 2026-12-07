"""Figures and geometric helpers for discretes."""
import math
from draw import Figure, Plot, arrow, begin, bjt, circle, common, dimension, dot, end, flow, ground, line, mosfet, path, rail, rect, sweep, terminal, text, two, wire


PARTS = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-band{fill:#dcdcdc}'
         '.dk-shade{fill:#8c8c8c;opacity:.4}.t.dk-print{fill:#ececec}')


DIODES = (('silicon', 0.75, 0.050, 0.045), ('ultrafast', 0.85, 0.060, 0.05), ('Schottky', 0.35, 0.040, 0.03),
          ('SiC Schottky', 0.90, 0.150, 0.03))


FOSTER = ((0.15, 1e-4), (0.35, 3e-3), (0.50, 5e-2))


def zth(t):
    """Transient thermal impedance of the transient program's part, in C/W."""
    return sum(r * (1 - math.exp(-t / tau)) for r, tau in FOSTER)


def halfbridge_bits(period=24, duty=10, dead=3, steps=48):
    """The PWM and the two gate signals of the gate program, one value a clock."""
    history, count, rows = [0] * dead, 0, ([], [], [])
    for _ in range(steps):
        pwm = 1 if count < duty else 0
        hi = 1 if pwm == 1 and min(history) == 1 else 0
        lo = 1 if pwm == 0 and max(history) == 0 else 0
        history = [pwm] + history[:-1]
        count = 0 if count == period - 1 else count + 1
        for row, bit in zip(rows, (pwm, hi, lo)):
            row.append(bit)
    return rows


def packages():
    f = Figure(900, 330, 'What discrete semiconductors look like, seen from above')
    f.css.append(PARTS)
    cy = 70
    line(f, 34, cy, 146, cy, 'w bold')
    rect(f, 62, cy - 13, 56, 26, 'dk-body', 4)
    rect(f, 100, cy - 13, 8, 26, 'dk-band')
    cx = 270
    rect(f, cx - 27, cy - 5, 12, 10, 'dk-lead')
    rect(f, cx + 15, cy - 5, 12, 10, 'dk-lead')
    rect(f, cx - 18, cy - 11, 36, 22, 'dk-body', 2)
    rect(f, cx + 7, cy - 11, 5, 22, 'dk-band')
    cx = 450
    rect(f, cx - 36, cy - 10, 14, 20, 'dk-lead')
    rect(f, cx + 22, cy - 10, 14, 20, 'dk-lead')
    rect(f, cx - 27, cy - 16, 54, 32, 'dk-body', 2)
    rect(f, cx + 13, cy - 16, 6, 32, 'dk-band')
    cx = 630
    for x0, y0 in ((cx - 13, cy + 8), (cx + 7, cy + 8), (cx - 3, cy - 18)):
        rect(f, x0, y0, 6, 10, 'dk-lead')
    rect(f, cx - 18, cy - 10, 36, 20, 'dk-body', 2)
    text(f, cx, cy + 4, '1AM', 'middle', 't s dk-print')
    cx = 810
    rect(f, cx - 16, cy - 31, 32, 14, 'dk-lead')
    for dx in (-21, -4, 13):
        rect(f, cx + dx, cy + 16, 8, 13, 'dk-lead')
    rect(f, cx - 31, cy - 19, 62, 36, 'dk-body', 2)
    cy = 225
    cx = 90
    rect(f, cx - 22, cy - 42, 44, 14, 'dk-lead')
    for dx in (-19, 12):
        rect(f, cx + dx, cy + 18, 7, 24, 'dk-lead')
    rect(f, cx - 3.5, cy + 18, 7, 5, 'dk-lead')
    rect(f, cx - 26, cy - 30, 52, 50, 'dk-body', 2)
    cx = 270
    rect(f, cx - 30, cy - 52, 60, 14, 'dk-lead')
    for dx in (-24, 16):
        rect(f, cx + dx, cy + 24, 8, 26, 'dk-lead')
    rect(f, cx - 36, cy - 40, 72, 66, 'dk-body', 2)
    cx = 450
    rect(f, cx - 25, cy - 32, 50, 62, 'dk-body', 2)
    rect(f, cx - 19, cy - 26, 38, 34, 'dk-lead')
    for k in range(4):
        rect(f, cx - 19 + 10.5 * k, cy + 15, 7, 10, 'dk-lead')
    cx = 630
    rect(f, cx - 28, cy - 62, 56, 28, 'dk-lead', 2)
    circle(f, cx, cy - 48, 7, 'w thin hollow')
    for dx in (-21, -3, 15):
        rect(f, cx + dx, cy + 8, 6, 40, 'dk-lead')
    rect(f, cx - 28, cy - 36, 56, 46, 'dk-body', 2)
    cx = 810
    for dx in (-27, -4, 19):
        rect(f, cx + dx, cy + 18, 8, 34, 'dk-lead')
    rect(f, cx - 37, cy - 66, 74, 86, 'dk-body', 3)
    circle(f, cx, cy - 44, 9, 'w thin hollow')
    for x, y, a, b in ((90, 126, 'DO-41, axial', '1 A rectifiers'),
                       (270, 126, 'SOD-123, SOD-323', 'signal and Zener'),
                       (450, 126, 'SMA, SMB, SMC', 'rectifiers, TVS'),
                       (630, 126, 'SOT-23', 'small transistors'),
                       (810, 126, 'SOT-223', '1 to 2 W on copper'),
                       (90, 298, 'DPAK (TO-252)', 'the tab is the drain'),
                       (270, 298, 'D2PAK (TO-263)', 'a few watts on copper'),
                       (450, 298, 'power SO-8, QFN 5×6', 'drain pad beneath'),
                       (630, 298, 'TO-220', 'bolts to a heatsink'),
                       (810, 298, 'TO-247', 'hundreds of watts')):
        text(f, x, y, a, 'middle', 't s')
        text(f, x, y + 16, b, 'middle', 't s')
    return f


def forward():
    f = Figure(900, 290, 'Forward current against voltage for four kinds of power diode')
    plot = Plot(f, 80, 40, 520, 210, (0, 2.0), (0, 6))
    plot.axes('V', 'I, A', [(0, '0'), (0.5, '0.5'), (1.0, '1.0'), (1.5, '1.5'), (2.0, '2.0')],
              [(0, '0'), (2, '2'), (4, '4'), (6, '6')], grid=True)
    for name, v0, r, a in DIODES:
        data = [(v0 + r * i + a * math.log(i), i) for i in (6.0 * k / 300 for k in range(1, 301))]
        plot.curve(data)
        anchor, dx = {'silicon': ('end', -3), 'ultrafast': ('start', 3)}.get(name, ('middle', 0))
        text(f, plot.X(data[-1][0]) + dx, plot.Y(6) - 7, name, anchor, 't s')
    for k, s in enumerate(('losses at 2 A average,', 'in 4 A pulses at half duty:', 'silicon rectifier: 1.90 W',
                           'ultrafast: 2.18 W', 'Schottky, 45 V: 1.02 W', 'SiC Schottky, 650 V: 3.00 W')):
        text(f, 650, 80 + 20 * k + (8 if k > 1 else 0), s, 'start', 't s')
    return f


def recovery():
    f = Figure(900, 290, 'Switching a diode off: a PN diode conducts backwards until its stored charge has gone')
    f.css.append(PARTS)
    plot = Plot(f, 80, 40, 600, 210, (0, 200), (-3, 5))
    plot.axes('t, ns', 'I, A', [(t, str(t)) for t in (0, 50, 100, 150, 200)],
              [(-2, '−2'), (0, '0'), (2, '2'), (4, '4')], grid=True)

    def pn(t):
        if t <= 20:
            return 4.0
        if t <= 80:
            return 4.0 - 0.1 * (t - 20)
        return -2.0 * math.exp(-(t - 80) / 12)

    def schottky(t):
        if t <= 20:
            return 4.0
        if t <= 60:
            return 4.0 - 0.1 * (t - 20)
        s = t - 60
        return -0.3 * (s / 2) * math.exp(1 - s / 2)

    shade = [(plot.X(t), plot.Y(pn(t))) for t in (60 + 0.5 * k for k in range(281))]
    path(f, 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in shade) + f' L {plot.X(200):.1f} {plot.Y(0):.1f} Z',
         'dk-shade')
    line(f, plot.X(0), plot.Y(0), plot.X(200), plot.Y(0), 'w thin')
    plot.curve([(k / 2, pn(k / 2)) for k in range(401)])
    plot.curve([(k / 2, schottky(k / 2)) for k in range(401)], 'w dash')
    sweep(f, 'trr', plot.X(0), plot.X(200), 40, 250, 5)
    plot.mark(80, -2)
    text(f, plot.X(80) + 8, plot.Y(-2) + 4, 'I_RRM', 'start', 't s')
    trr = 80 + 12 * math.log(4)
    dimension(f, plot.X(60), plot.Y(0.6), plot.X(trr), plot.Y(0.6), 't_rr')
    text(f, plot.X(105), plot.Y(-1.4), 'Q_rr: the shaded charge', 'start', 't s')
    text(f, plot.X(42) + 10, plot.Y(1.8), 'falls at 100 A/µs', 'start', 't s')
    text(f, 700, 80, 'solid: a fast PN diode', 'start', 't s')
    text(f, 700, 100, 'dashed: a Schottky diode', 'start', 't s')
    return f


def zener_tvs():
    f = Figure(900, 280, 'A Zener shunt regulator, and a TVS diode clamping a surge')
    wire(f, (50, 95), (50, 60), (80, 60))
    flow(f, [(50, 95), (50, 60), (80, 60)], 1.1)
    two(f, 'V', (50, 95), (50, 205), 'V_in', '9 to 15 V')
    two(f, 'R', (80, 60), (160, 60), 'R', '130 Ω')
    wire(f, (160, 60), (300, 60))
    flow(f, [(160, 60), (200, 60), (300, 60)], 1.1)
    dot(f, 200, 60)
    two(f, 'Z', (200, 205), (200, 60), 'Zener', '5.6 V')
    two(f, 'R', (300, 60), (300, 205), 'load', '0 to 20 mA')
    wire(f, (50, 205), (300, 205))
    flow(f, [(300, 205), (50, 205)], 1.1)
    dot(f, 200, 205)
    ground(f, 125, 205)
    text(f, 255, 50, 'V_out ≈ 5.6 V')
    plot = Plot(f, 460, 40, 360, 190, (0, 60), (0, 16))
    plot.axes('V', 'I, A', [(v, str(v)) for v in (0, 20, 40, 60)], [(i, str(i)) for i in (0, 4, 8, 12, 16)],
              grid=True)
    vbr, rd, s = 31.1, (45.4 - 31.1) / 13.2, 0.6

    def tvs(v):
        x = (v - vbr) / s
        return s * (x + math.log1p(math.exp(-x)) if x > 0 else math.log1p(math.exp(x))) / rd

    plot.curve(plot.points(tvs, 0, 60, 600))
    line(f, plot.X(28), plot.Y(0), plot.X(28), plot.Y(16), 'w thin dash')
    text(f, plot.X(28) - 4, plot.Y(14.5), 'V_WM', 'end', 't s')
    plot.mark(31.1, 0)
    text(f, plot.X(31.1), plot.Y(0) + 16, 'V_BR', 'middle', 't s')
    plot.mark(45.4, 13.2)
    text(f, plot.X(45.4) + 10, plot.Y(13.2) + 14, 'V_C at I_PP', 'start', 't s')
    plot.curve([(0, 500 / 42), (60, 440 / 42)], 'w thin dash')
    text(f, plot.X(1) + 4, plot.Y(500 / 42) - 8, '500 V surge, 42 Ω', 'start', 't s')
    plot.mark(42.9, 10.9)
    text(f, plot.X(40) - 2, plot.Y(10.9) + 18, 'clamped: 42.9 V, 10.9 A', 'end', 't s')
    return f


def bjt_kinds():
    f = Figure(900, 290, 'Bipolar transistors as a Darlington, as a pre-biased transistor and as a ballasted pair')
    q1, q2 = bjt(f, 120, 95), bjt(f, 180, 150)
    wire(f, q1['E'], (128, 150), q2['B'])
    wire(f, q1['C'], (128, 50), (188, 50), q2['C'])
    wire(f, (188, 50), (235, 50))
    terminal(f, 235, 50)
    text(f, 235, 38, 'C')
    wire(f, (57, 95), q1['B'])
    terminal(f, 57, 95)
    text(f, 57, 83, 'B')
    dot(f, 143, 150)
    two(f, 'R', (143, 150), (143, 215), 'R', side=-1)
    wire(f, q2['E'], (188, 215))
    wire(f, (143, 215), (188, 215), (188, 232))
    dot(f, 188, 215)
    terminal(f, 188, 235)
    text(f, 200, 239, 'E', 'start')
    wire(f, (330, 120), (350, 120))
    terminal(f, 330, 120)
    text(f, 330, 108, 'in')
    two(f, 'R', (350, 120), (420, 120), 'R1', '10 kΩ')
    q = bjt(f, 470, 120)
    wire(f, (420, 120), q['B'])
    dot(f, 434, 120)
    two(f, 'R', (434, 120), (434, 200), 'R2', '10 kΩ', side=-1)
    wire(f, (434, 200), (478, 200), q['E'])
    ground(f, 478, 200)
    wire(f, q['C'], (478, 60))
    terminal(f, 478, 57)
    text(f, 490, 61, 'to the load', 'start')
    begin(f, transform='translate(1320 0) scale(-1 1)')
    bjt(f, 660, 110)
    end(f)
    bjt(f, 800, 110)
    wire(f, (682, 110), (778, 110))
    dot(f, 730, 110)
    wire(f, (730, 110), (730, 150))
    terminal(f, 730, 153)
    text(f, 730, 172, 'drive')
    wire(f, (652, 86), (652, 56), (808, 56), (808, 86))
    dot(f, 730, 56)
    wire(f, (730, 56), (730, 40))
    terminal(f, 730, 37)
    text(f, 742, 41, 'to the load', 'start')
    two(f, 'R', (652, 134), (652, 205), 'R_E', '0.1 Ω', side=-1)
    two(f, 'R', (808, 134), (808, 205), 'R_E', '0.1 Ω', side=1)
    wire(f, (652, 205), (808, 205))
    dot(f, 730, 205)
    ground(f, 730, 205)
    for x, a, b in ((150, 'Darlington', 'gain about β_{1}β_{2}'), (420, 'pre-biased transistor', 'its resistors inside'),
                    (730, 'paralleled, with ballast', 'R_E evens out the currents')):
        text(f, x, 262, a)
        text(f, x, 278, b, 'middle', 't s')
    return f


def gate_charge():
    f = Figure(900, 320, 'Gate voltage against the charge put into the gate, with the drain voltage it controls')
    plot = Plot(f, 80, 40, 520, 210, (0, 45), (0, 12))
    plot.axes('Q_G, nC', 'V_GS, V', [(q, str(q)) for q in (0, 10, 20, 30, 40)],
              [(v, str(v)) for v in (0, 2, 4, 6, 8, 10, 12)], grid=True)
    plot.curve([(0, 0), (8, 4.5), (20, 4.7), (40, 10)])
    drain = [(0, 9.6), (8, 9.6)] + [(8 + 0.25 * k, 9.6 * (1 - k / 48) ** 2 + 0.1) for k in range(1, 49)] + [(40, 0.1)]
    plot.curve(drain, 'w dash')
    line(f, 600, plot.Y(0), 600, plot.Y(12), 'w thin')
    for volts in (20, 40, 60):
        y = plot.Y(volts / 5)
        line(f, 600, y, 604, y, 'w thin')
        text(f, 608, y + 4, str(volts), 'start', 't s')
    text(f, 600, 22, 'V_DS, V')
    text(f, plot.X(14), plot.Y(4.7) - 9, 'Miller plateau')
    text(f, plot.X(40) + 8, plot.Y(10) + 4, 'V_GS', 'start')
    text(f, plot.X(1), plot.Y(9.6) - 16, 'V_DS, from 48 V: right scale', 'start', 't s')
    for q, bottom in ((8, 290), (20, 290), (40, 312)):
        line(f, plot.X(q), plot.Y(0), plot.X(q), bottom, 'w thin dots')
    dimension(f, plot.X(0), 290, plot.X(8), 290, 'Q_gs')
    dimension(f, plot.X(8), 290, plot.X(20), 290, 'Q_gd')
    dimension(f, plot.X(0), 312, plot.X(40), 312, 'Q_g')
    for k, s in enumerate(('Q_gs 8 nC: up to the plateau', 'Q_gd 12 nC: while the drain swings', 'Q_g 40 nC: to 10 V',
                           '5 Ω from 10 V gives 1.1 A', 'on the plateau, so the drain', 'swings in about 11 ns')):
        text(f, 650, 80 + 20 * k + (10 if k > 2 else 0), s, 'start', 't s')
    return f


def deadtime():
    f = Figure(900, 290, 'A half bridge, and its gate signals with dead time between them')
    f.css.append(PARTS)
    pwm, hi_bits, lo_bits = halfbridge_bits()
    x0, w = 340, 10.5
    k = 0
    while k < 48:
        if hi_bits[k] == 0 and lo_bits[k] == 0:
            j = k
            while j < 48 and hi_bits[j] == 0 and lo_bits[j] == 0:
                j += 1
            rect(f, x0 + k * w, 40, (j - k) * w, 210, 'dk-shade')
            k = j
        else:
            k += 1
    rail(f, 150, 50, '+48 V')
    high = mosfet(f, 142, 80)
    low = mosfet(f, 142, 170)
    wire(f, (150, 50), high['D'])
    wire(f, high['S'], low['D'])
    dot(f, 150, 125)
    wire(f, (150, 125), (175, 125))
    two(f, 'L', (175, 125), (231, 125))
    terminal(f, 234, 125)
    text(f, 234, 112, 'load')
    wire(f, low['S'], (150, 205))
    ground(f, 150, 205)
    text(f, 114, 92, 'high', 'end')
    text(f, 114, 182, 'low', 'end')
    node = [18 if h else (-4 if not lo else 0) for h, lo in zip(hi_bits, lo_bits)]
    for name, levels, base in (('PWM', [18 * b for b in pwm], 70), ('high side', [18 * b for b in hi_bits], 125),
                               ('low side', [18 * b for b in lo_bits], 180), ('switch node', node, 235)):
        text(f, x0 - 8, base - 4, name, 'end', 't s')
        points = [(x0, base - levels[0])]
        for k in range(1, 48):
            if levels[k] != levels[k - 1]:
                x = x0 + k * w
                points += [(x, base - levels[k - 1]), (x, base - levels[k])]
        points.append((x0 + 48 * w, base - levels[-1]))
        wire(f, *points)
    dimension(f, x0 + 10 * w, 95, x0 + 13 * w, 95, 'dead time')
    sweep(f, 'sw', x0, x0 + 48 * w, 40, 250, 6)
    text(f, x0 + 25.5 * w, 262, 'body diode', 'middle', 't s')
    for clock, label in ((0, '0'), (24, '24'), (48, '48 clocks')):
        text(f, x0 + clock * w, 282, label, 'middle', 't s')
    return f


def compare():
    f = Figure(900, 290, 'Voltage drop against current for 650 V switches, hot: two MOSFETs and an IGBT')
    plot = Plot(f, 80, 40, 560, 210, (0, 50), (0, 4))
    plot.axes('I, A', 'drop, V', [(i, str(i)) for i in (0, 10, 20, 30, 40, 50)], [(v, str(v)) for v in (0, 1, 2, 3, 4)],
              grid=True)
    si, sic, v0, r = 0.099 * 2.2, 0.045 * 1.4, 0.8, 0.032
    plot.curve([(0, 0), (50, 50 * si)])
    plot.curve([(0, 0), (50, 50 * sic)])
    plot.curve([(0, v0), (50, v0 + 50 * r)], 'w curve dash')
    a, b = v0 / (si - r), v0 / (sic - r)
    plot.mark(a, a * si, f'{a:.1f} A', 'start', 8, 16)
    plot.mark(b, b * sic, f'{b:.1f} A', 'start', 6, 18)
    text(f, plot.X(4 / si) + 8, plot.Y(3.85), 'silicon superjunction MOSFET: 218 mΩ hot', 'start', 't s')
    text(f, plot.X(50) + 6, plot.Y(50 * sic) + 4, 'SiC MOSFET: 63 mΩ hot', 'start', 't s')
    text(f, plot.X(50) + 6, plot.Y(v0 + 50 * r) + 4, 'IGBT: 0.8 V + 32 mΩ', 'start', 't s')
    return f


def phase():
    f = Figure(900, 290, 'Phase control: a triac fired 72 degrees into each half cycle of the mains')
    f.css.append(PARTS)
    plot = Plot(f, 130, 30, 560, 150, (0, 20), (-1.2, 1.2))
    plot.axes('t, ms', None, [(t, str(t)) for t in (0, 5, 10, 15, 20)])
    line(f, plot.X(0), plot.Y(0), plot.X(20), plot.Y(0), 'w thin')
    plot.curve(lambda t: math.sin(2 * math.pi * t / 20), 'w dash')
    for start in (4, 14):
        part = [(start + 0.05 * k, math.sin(2 * math.pi * (start + 0.05 * k) / 20)) for k in range(121)]
        screen = [(plot.X(t), plot.Y(v)) for t, v in part]
        path(f, f'M {plot.X(start):.1f} {plot.Y(0):.1f} ' + ' '.join(f'L {x:.1f} {y:.1f}' for x, y in screen) + ' Z',
             'dk-shade')
        plot.curve([(start, 0)] + part)
    dimension(f, plot.X(0), plot.Y(1.12), plot.X(4), plot.Y(1.12), 'α = 72°, 4 ms')
    sweep(f, 'ac', plot.X(0), plot.X(20), 30, 270, 5)
    for name, base, times in (('zero crossings', 232, (0, 10, 20)), ('triac gate', 270, (4, 14))):
        text(f, plot.X(0) - 10, base - 2, name, 'end', 't s')
        points = [(plot.X(0), base)]
        for t in times:
            x1, x2 = plot.X(max(t - 0.15, 0)), plot.X(min(t + 0.15, 20))
            points += [(x1, base), (x1, base - 14), (x2, base - 14), (x2, base)]
        points.append((plot.X(20), base))
        wire(f, *points)
    for k, s in enumerate(('dashed: the mains', 'solid: the load', 'fired 4 ms after', 'each crossing,',
                           'a 1000 W heater', 'takes 694 W')):
        text(f, 745, 50 + 20 * k + (10 if k > 1 else 0), s, 'start', 't s')
    return f


def opto():
    f = Figure(900, 250, 'An optocoupler carrying a logic signal across an isolation barrier')
    two(f, 'R', (60, 90), (140, 90), None, '430 Ω')
    terminal(f, 60, 90)
    text(f, 60, 112, 'GPIO, 3.3 V')
    wire(f, (140, 90), (200, 90), (200, 110))
    flow(f, [(140, 90), (200, 90), (200, 110)], 1.0)
    two(f, 'LED', (200, 110), (200, 170))
    wire(f, (200, 170), (200, 200))
    ground(f, 200, 200)
    text(f, 178, 214, 'ground A', 'end', 't s')
    rect(f, 178, 70, 160, 120, 'w thin dash', 6)
    line(f, 258, 60, 258, 222, 'w dash')
    text(f, 258, 52, 'isolation barrier')
    q = bjt(f, 300, 140)
    wire(f, q['C'], (308, 96), (430, 96))
    rail(f, 430, 40, '+5 V')
    two(f, 'R', (430, 40), (430, 96), 'R_L', '3.6 kΩ')
    dot(f, 430, 96)
    wire(f, (430, 96), (500, 96))
    flow(f, [(430, 96), (500, 96)], 1.0)
    terminal(f, 500, 96)
    text(f, 512, 100, 'out, to 5 V logic', 'start')
    wire(f, q['E'], (308, 200))
    common(f, 308, 200)
    text(f, 330, 214, 'ground B', 'start', 't s')
    text(f, 258, 242, 'optocoupler', 'middle', 't s')
    for k, s in enumerate(('LED: (3.3 − 1.2) V / 430 Ω = 4.9 mA', 'CTR at least 50 %; 28 % when aged and hot',
                           'so at least 1.37 mA comes out', 'R_L ≥ 4.6 V / 1.37 mA = 3.4 kΩ: use 3.6 kΩ')):
        text(f, 560, 140 + 20 * k, s, 'start', 't s')
    return f


def thermal():
    f = Figure(900, 260, 'The path of heat from junction to air, and how a power rating falls as the case warms')
    arrow(f, 60, 40, 60, 104, 'w', 8)
    text(f, 72, 56, 'P = 10.5 W', 'start')
    nodes = ((60, 'junction', '110 °C'), (220, 'case', '94 °C'), (380, 'heatsink', '89 °C'), (540, 'air', '40 °C'))
    for (x1, _, _), (x2, _, _), name, value in zip(nodes, nodes[1:], ('θ_JC', 'θ_CS', 'θ_SA'),
                                                   ('1.5 °C/W', '0.5 °C/W', '4.67 °C/W')):
        two(f, 'R', (x1, 110), (x2, 110), name, value)
    for x, name, t in nodes:
        dot(f, x, 110)
        text(f, x, 140, name)
        text(f, x, 158, t, 'middle', 't s')
    text(f, 300, 205, 'T_J = 40 °C + 10.5 W × (1.5 + 0.5 + 4.67) °C/W = 110 °C', 'middle', 't s')
    plot = Plot(f, 650, 40, 175, 170, (0, 200), (0, 160))
    plot.axes('T_C, °C', 'P_max, W', [(t, str(t)) for t in (0, 50, 100, 150, 200)],
              [(w, str(w)) for w in (0, 50, 100, 150)], grid=True)
    plot.curve([(0, 150), (25, 150), (175, 0)])
    plot.mark(75, 100)
    plot.mark(125, 50)
    text(f, plot.X(25) + 4, plot.Y(150) - 8, '150 W at 25 °C', 'start', 't s')
    return f


def runaway():
    f = Figure(900, 290, 'Heat made and heat carried off against junction temperature, 10 A through a MOSFET')
    plot = Plot(f, 80, 40, 560, 210, (25, 250), (0, 6))
    plot.axes('T_J, °C', 'P, W', [(t, str(t)) for t in (50, 100, 150, 200, 250)], [(w, str(w)) for w in range(7)],
              grid=True)
    plot.curve([(50, 0), (250, 200 / 40)], 'w thin')
    plot.curve([(50, 0), (250, 200 / 70)], 'w thin dash')
    for r25 in (0.004, 0.010, 0.020):
        plot.curve([(25, 100 * r25), (250, 100 * r25 * (1 + 0.006 * 225))])
    plot.curve([(25, 2.5), (250, 2.5 * (1 + 0.006 * 225))], 'w curve dash')
    for tj, watts in ((70.35, 0.509), (110.5, 1.513), (226.9, 4.42)):
        plot.mark(tj, watts, f'{tj:.0f} °C', 'end', -6, -6)
    for s, at in (('25 mΩ: heat made', 5.875), ('carried off at 40 °C/W', 5.15), ('20 mΩ', 4.45),
                  ('carried off at 70 °C/W', 2.98), ('10 mΩ', 2.25), ('4 mΩ', 0.94)):
        text(f, plot.X(250) + 6, plot.Y(at) + 4, s, 'start', 't s')
    text(f, plot.X(30), plot.Y(5.7), 'thick: heat made, with R_{DS(on)} rising 0.6 % per °C', 'start', 't s')
    text(f, plot.X(30), plot.Y(5.7) + 16, 'thin: heat the heatsink carries off from 50 °C air', 'start', 't s')
    return f


def soa():
    f = Figure(900, 300, 'The safe operating area of a 100 V MOSFET with its case held at 25 °C')
    plot = Plot(f, 100, 30, 520, 240, (1, 200), (0.1, 300), xlog=True, ylog=True)
    plot.axes('V_DS, V', 'I_D, A', [(1, '1'), (10, '10'), (100, '100')], [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')],
              grid=True)
    for name, watts, imax in (('DC', 150.0, 80.0), ('10 ms', 150 / zth(1e-2), 240.0),
                              ('1 ms', 150 / zth(1e-3), 240.0), ('100 µs', 150 / zth(1e-4), 240.0)):
        volts = [10 ** (2 * k / 200) for k in range(201)]
        data = [(v, min(v / 0.02, imax, watts / v)) for v in volts] + [(100, 0.1)]
        plot.curve(data, 'w curve' if name == 'DC' else 'w')
        text(f, plot.X(100) + 6, plot.Y(watts / 100) + 4, name, 'start', 't s')
    plot.curve([(30 * (100 / 30) ** (k / 40), 5 * (30 / (30 * (100 / 30) ** (k / 40))) ** 2) for k in range(41)],
               'w thin dash')
    text(f, plot.X(50), plot.Y(0.75), 'bipolar: second breakdown', 'end', 't s')
    text(f, plot.X(100), 24, 'V_{DS(max)} 100 V')
    text(f, plot.X(1.15) + 2, plot.Y(180), 'R_{DS(on)}', 'start', 't s')
    text(f, 660, 90, 'every line assumes the case', 'start', 't s')
    text(f, 660, 108, 'held at 25 °C; a warmer case', 'start', 't s')
    text(f, 660, 126, 'shrinks the area', 'start', 't s')
    return f


def zth_plot():
    f = Figure(900, 270, 'Transient thermal impedance: how far a pulse heats the junction, per watt')
    plot = Plot(f, 100, 30, 520, 200, (1e-5, 10), (0.01, 2), xlog=True, ylog=True)
    plot.axes('t', 'Z, °C/W', [(1e-5, '10 µs'), (1e-4, '100 µs'), (1e-3, '1 ms'), (1e-2, '10 ms'), (1e-1, '0.1 s'),
                               (1, '1 s'), (10, '10 s')], [(0.01, '0.01'), (0.1, '0.1'), (1, '1')], grid=True)
    plot.curve(zth)
    plot.curve(lambda t: 0.1 + 0.9 * zth(t), 'w dash')
    plot.curve(lambda t: 0.5 + 0.5 * zth(t), 'w dots')
    plot.mark(1e-3, zth(1e-3))
    text(f, plot.X(1e-3) + 6, plot.Y(zth(1e-3)) + 20, 'single pulse: 0.26 °C/W at 1 ms', 'start', 't s')
    text(f, plot.X(1e-5) + 6, 120, 'duty 0.1', 'start', 't s')
    text(f, plot.X(1e-5) + 6, 70, 'duty 0.5', 'start', 't s')
    text(f, 660, 100, 'held steady: 1.0 °C/W', 'start', 't s')
    return f
