import math

from books import AOE, sources
from draw import Figure, Plot, arrow, begin, bjt, circle, common, dimension, dot, end, ground, line, mosfet, path, \
    rail, rect, terminal, text, two, wire
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '17-discretes'
TITLE = 'Diodes, transistors and power switches'
LEDE = ('The discrete semiconductors as parts: the kinds of diode and what each is for, Zener and TVS diodes, '
        'bipolar transistors, MOSFETs and how to drive their gates, IGBTs, silicon carbide and gallium nitride, '
        'thyristors, optocouplers and solid-state relays, and the heat, safe operating area, packages and '
        'markings that decide whether a part survives its job.')

# Greys for the packages and shading, fixed so they read the same in both themes.
PARTS = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-band{fill:#dcdcdc}'
         '.dk-shade{fill:#8c8c8c;opacity:.4}.t.dk-print{fill:#ececec}')

# The four power diodes of the diodes program: name, V0 in volts, r in ohms, and the knee's volts per e-fold.
DIODES = (('silicon', 0.75, 0.050, 0.045), ('ultrafast', 0.85, 0.060, 0.05), ('Schottky', 0.35, 0.040, 0.03),
          ('SiC Schottky', 0.90, 0.150, 0.03))

# The part of the transient program: thermal resistances in C/W and their time constants in seconds.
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
    # DO-41: an axial body with the band at the cathode.
    line(f, 34, cy, 146, cy, 'w bold')
    rect(f, 62, cy - 13, 56, 26, 'dk-body', 4)
    rect(f, 100, cy - 13, 8, 26, 'dk-band')
    # SOD-123: leads out of the ends, a band at the cathode.
    cx = 270
    rect(f, cx - 27, cy - 5, 12, 10, 'dk-lead')
    rect(f, cx + 15, cy - 5, 12, 10, 'dk-lead')
    rect(f, cx - 18, cy - 11, 36, 22, 'dk-body', 2)
    rect(f, cx + 7, cy - 11, 5, 22, 'dk-band')
    # SMA: J-leads folded under the ends.
    cx = 450
    rect(f, cx - 36, cy - 10, 14, 20, 'dk-lead')
    rect(f, cx + 22, cy - 10, 14, 20, 'dk-lead')
    rect(f, cx - 27, cy - 16, 54, 32, 'dk-body', 2)
    rect(f, cx + 13, cy - 16, 6, 32, 'dk-band')
    # SOT-23: two leads on one side, one on the other, and a short marking code.
    cx = 630
    for x0, y0 in ((cx - 13, cy + 8), (cx + 7, cy + 8), (cx - 3, cy - 18)):
        rect(f, x0, y0, 6, 10, 'dk-lead')
    rect(f, cx - 18, cy - 10, 36, 20, 'dk-body', 2)
    text(f, cx, cy + 4, '1AM', 'middle', 't s dk-print')
    # SOT-223: three leads and a wide tab.
    cx = 810
    rect(f, cx - 16, cy - 31, 32, 14, 'dk-lead')
    for dx in (-21, -4, 13):
        rect(f, cx + dx, cy + 16, 8, 13, 'dk-lead')
    rect(f, cx - 31, cy - 19, 62, 36, 'dk-body', 2)
    cy = 225
    # DPAK: two leads and a stub; the tab is soldered to the board.
    cx = 90
    rect(f, cx - 22, cy - 42, 44, 14, 'dk-lead')
    for dx in (-19, 12):
        rect(f, cx + dx, cy + 18, 7, 24, 'dk-lead')
    rect(f, cx - 3.5, cy + 18, 7, 5, 'dk-lead')
    rect(f, cx - 26, cy - 30, 52, 50, 'dk-body', 2)
    # D2PAK: the same, larger.
    cx = 270
    rect(f, cx - 30, cy - 52, 60, 14, 'dk-lead')
    for dx in (-24, 16):
        rect(f, cx + dx, cy + 24, 8, 26, 'dk-lead')
    rect(f, cx - 36, cy - 40, 72, 66, 'dk-body', 2)
    # Power SO-8 or QFN 5 x 6, from below: one large drain pad and four small pads.
    cx = 450
    rect(f, cx - 25, cy - 32, 50, 62, 'dk-body', 2)
    rect(f, cx - 19, cy - 26, 38, 34, 'dk-lead')
    for k in range(4):
        rect(f, cx - 19 + 10.5 * k, cy + 15, 7, 10, 'dk-lead')
    # TO-220: a metal tab with a hole for the screw, and three leads.
    cx = 630
    rect(f, cx - 28, cy - 62, 56, 28, 'dk-lead', 2)
    circle(f, cx, cy - 48, 7, 'w thin hollow')
    for dx in (-21, -3, 15):
        rect(f, cx + dx, cy + 8, 6, 40, 'dk-lead')
    rect(f, cx - 28, cy - 36, 56, 46, 'dk-body', 2)
    # TO-247: a larger body with the hole through the plastic.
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
    two(f, 'V', (50, 95), (50, 205), 'V_in', '9 to 15 V')
    two(f, 'R', (80, 60), (160, 60), 'R', '130 Ω')
    wire(f, (160, 60), (300, 60))
    dot(f, 200, 60)
    two(f, 'Z', (200, 205), (200, 60), 'Zener', '5.6 V')
    two(f, 'R', (300, 60), (300, 205), 'load', '0 to 20 mA')
    wire(f, (50, 205), (300, 205))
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
    # A Darlington, with the resistor that speeds its turn-off.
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
    # A pre-biased transistor: both resistors in the package.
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
    # Two transistors in parallel, each with an emitter resistor; the left one is drawn mirrored.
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


def sections():
    out = [
        ('parts', 'The discrete semiconductors', [
            p('A discrete semiconductor is one device in a package of its own: a diode, a transistor, a thyristor, '
              'or two or three of them sharing a case. Integrated circuits hold thousands to billions of small '
              'transistors, yet discretes remain everywhere, for two reasons. One part can block hundreds or '
              'thousands of volts, carry tens or hundreds of amperes and shed watts of heat, which no chip full of '
              'small transistors can. And a single diode or transistor is often the smallest, cheapest answer to a '
              'small problem: a reverse-polarity guard, a level shifter, a relay driver, a clamp on a connector.'),
            p('How each device works is explained in ' + link('04-semiconductors', 'diodes', 'Semiconductors') +
              '. This chapter is about them as parts: the kinds on offer, what their datasheets promise, how they '
              'are mounted and cooled, how they fail, and how to choose one.'),
            table(['Family', 'What it does', 'Typical ratings', 'Typical jobs'],
                  ['small-signal diode', 'one-way valve, fast', '75 to 100 V, 0.1 to 0.3 A, recovers in ns',
                   'clamps, logic, steering signals'],
                  ['rectifier', 'one-way valve, slow', '50 to 1000 V, 1 to 50 A, recovers in µs', 'mains rectifiers'],
                  ['fast and ultrafast rectifier', 'recovers in tens of ns', '200 to 1200 V, 1 to 60 A',
                   'switching supplies'],
                  ['Schottky diode', 'low drop, no stored charge, leaks', '20 to 200 V, 0.1 to 100 A',
                   'low-voltage rectifiers, freewheeling, power OR-ing'],
                  ['SiC Schottky diode', 'no recovery at high voltage', '600 to 1700 V, 2 to 50 A',
                   'power-factor correction, high-voltage converters'],
                  ['Zener diode', 'holds a voltage in breakdown', '2.4 to 200 V, 0.2 to 5 W',
                   'shunt regulators, clamps, rough references'],
                  ['TVS diode', 'absorbs surges', '5 to 500 V, pulses of 200 W to 30 kW', 'protection at connectors'],
                  ['LED, photodiode', 'light out, light in', 'mA to amperes', 'indicators, sensing, inside optocouplers'],
                  ['bipolar transistor', 'current-controlled switch and amplifier', '40 to 1500 V, 0.1 to 50 A',
                   'amplifiers, small switches'],
                  ['MOSFET', 'voltage-controlled switch', '20 to 1700 V, mA to hundreds of A',
                   'power switching, almost everything'],
                  ['IGBT', 'MOSFET-driven bipolar switch', '600 to 6500 V, 5 A to kA in modules',
                   'motor drives, inverters, induction heating'],
                  ['thyristor: SCR, triac', 'latching AC switch', '400 to 1600 V, 1 A to kA', 'mains dimmers, heaters, '
                   'crowbars'],
                  ['optocoupler, solid-state relay', 'a signal or switch across an isolation barrier',
                   '2.5 to 5 kV of isolation', 'mains interfaces, isolated feedback'], wide=True),
            p('A datasheet holds three kinds of number. <em>Absolute maximum ratings</em> are limits never to be '
              'passed, even for a moment; the part is not promised to work there, only not to be damaged. '
              '<em>Characteristics</em> are what to design with, each given at stated conditions as a typical value '
              'and a guaranteed minimum or maximum. Design to the guaranteed figure and treat the typical one as a '
              'hint. The conditions matter as much as the numbers: a current rating "at a case temperature of 25 °C" '
              'assumes something holds the case at room temperature however much heat flows, which nothing real '
              'does. Graphs show typical parts unless they say otherwise.'),
            fig(packages(), 'Ten common packages, not to one scale. Diodes carry a band at the cathode. Power '
                'packages have a metal tab or pad joined to the drain or collector (the cathode, for a diode), '
                'through which the heat leaves; the tiny SOT-23 carries only a short code, here 1AM, the mark of '
                'one maker\'s 2N3904-type transistor.'),
            p('The package decides how much heat the part can get rid of and how it is mounted; '
              '<a href="#heat">heat</a> and <a href="#marking">markings</a> are covered below.'),
        ]),
        ('diodes', 'The kinds of diode', [
            p('Every diode conducts one way and blocks the other. The kinds differ in four things that trade '
              'against each other: the voltage dropped while conducting, the current leaked while blocking, the '
              'reverse voltage withstood, and how quickly the diode stops conducting when the voltage reverses. Low '
              'drop comes with leakage; high voltage comes with drop or with stored charge.'),
            ul('<em>Small-signal diodes</em> (1N4148, and BAS16 in SOT-23): about 100 V and 200 mA, a few '
               'picofarads, and recovery in a few nanoseconds. For signals, clamps and logic.',
               '<em>Standard rectifiers</em> (1N4001 to 1N4007: 1 A at 50 to 1000 V). A thick, lightly doped '
               'layer lets them block high voltages but stores much charge, so they take microseconds to recover. '
               'At mains frequency that does not matter; in a switching supply it is ruinous.',
               '<em>Fast, ultrafast and soft-recovery rectifiers</em>: processed so the stored charge dies '
               'quickly, recovering in 25 to 500 ns. A soft-recovery diode lets its reverse current fade gently '
               'instead of snapping off, which rings less.',
               '<em>Schottky diodes</em>: a metal-to-semiconductor junction that conducts with majority carriers '
               'only, so it stores almost no charge and has no recovery, only a junction capacitance to charge. It '
               'drops 0.3 to 0.5 V instead of 0.7 to 1 V. The price is leakage hundreds or thousands of times a '
               'PN diode\'s, rising steeply with temperature, and silicon Schottky diodes seldom go above 100 to '
               '200 V.',
               '<em>Silicon carbide Schottky diodes</em>: a wide bandgap lets a Schottky block 600 to 1700 V, '
               'still with practically no recovery. They drop more, 1.3 to 1.8 V at rated current, and their '
               'resistance rises with temperature, which helps parallel parts share current.',
               '<em>Pairs in one package</em>: SOT-23 parts with two diodes in series, common cathode or common '
               'anode, such as a clamp to both rails in one part.',
               '<em>Bridge rectifiers</em>: four diodes in one package, from 1 A surface-mount parts to 50 A '
               'blocks bolted to a heatsink.',
               '<em>LEDs</em>: the forward voltage follows the colour, about 1.2 to 1.5 V for infrared, 1.8 to '
               '2.1 V for red, 2.7 to 3.3 V for blue, true green and white. They withstand only about 5 V in '
               'reverse, and their brightness follows the current, so a resistor or current driver sets it.',
               '<em>Photodiodes</em>: reverse biased, they pass a current proportional to the light. PIN '
               'photodiodes, with an undoped layer between P and N, have little capacitance and are fast.',
               '<em>Varactors</em>: reverse biased, their junction capacitance falls as the voltage rises, from '
               'tens of picofarads to a few. They tune oscillators and filters by voltage.',
               '<em>PIN diodes at RF</em>: the DC current through them sets their resistance at radio '
               'frequencies, so they make switches and attenuators from megahertz to gigahertz.'),
            p('Ideal-diode controllers, chips that drive a MOSFET so that it behaves as a diode dropping only '
              'millivolts, replace a Schottky diode where its drop wastes too much power, as in power OR-ing and '
              'battery inputs.'),
            p('Near its working current a conducting diode behaves like a fixed drop $V_0$ in series with a small '
              'resistance $r$: the straight line that best fits its forward curve there. The drop costs power in '
              'proportion to the average current, the resistance in proportion to the square of the rms current, '
              'so the same average current delivered in short pulses costs more:'),
            eq(r'P = V_0\,I_{avg} + r\,I_{rms}^2', 'Diode conduction loss',
               r'pulses of height $I_p$ for a fraction $D$ of the time: $I_{avg} = D\,I_p$, $I_{rms} = I_p\sqrt{D}$'),
            fig(forward(), 'The same four diodes as the program below. The Schottky conducts at the lowest voltage; '
                'the silicon carbide part starts late and climbs slowly, its resistance the largest. On the right, '
                'their losses for one load.'),
            p('The forward voltage of a silicon diode falls about 2 mV for each degree of warming at a fixed '
              'current. In two diodes in parallel the warmer one therefore takes more current, warms further and '
              'takes more still: it <em>hogs</em>. Avoid paralleling diodes unless they share a die, as in dual '
              'parts, or are silicon carbide, whose rising resistance evens the share at high current.'),
            p('A PN diode that has been conducting holds charge, carriers injected across the junction, and it '
              'cannot block until that charge is gone. Reverse its voltage and it conducts backwards for a while: '
              'the reverse current peaks at $I_{RRM}$ and then dies away. The charge removed is the '
              '<em>recovered charge</em> $Q_{rr}$ and the time it takes, the <em>recovery time</em> $t_{rr}$. The '
              'reverse current flows through whatever switch turned the diode off, so most of the energy is lost '
              'in that switch, at the moment it is carrying the full voltage. A diode that snaps off at the end of '
              'recovery also rings with the stray inductance and capacitance, a source of interference. Both '
              'figures grow with the forward current, the rate at which it falls, and temperature, so datasheets '
              'quote them at stated conditions.'),
            eq(r'Q_{rr} \approx \tfrac{1}{2}\,t_{rr}\,I_{RRM} \qquad P_{rr} \approx Q_{rr}\,V\,f', 'Reverse recovery',
               'treating the reverse current as a triangle; V is the voltage the diode then blocks, f the switching '
               'frequency'),
            fig(recovery(), 'Both diodes carry 4 A until 20 ns, when a switch forces the current down at '
                '100 A/µs. The Schottky stops at zero, apart from a small current charging its capacitance. The PN '
                'diode carries on into reverse to $I_{RRM}$ before it can block; the shaded charge is what it costs '
                'each time.'),
            p('A Schottky diode\'s leakage roughly doubles for every 10 °C, and it can be large: milliamperes in a '
              'power part when hot. Leakage at high reverse voltage is itself heat, and that heat raises the '
              'leakage, so a hot Schottky working near its voltage rating can run away. Choose the voltage rating '
              'with margin and check the leakage at the hottest junction temperature, not at 25 °C.'),
            eq(r'I_R(T) \approx I_{R,25}\,2^{(T - 25)/10}', 'Schottky leakage', 'T in °C; a rule of thumb, the '
               'datasheet\'s curve is better'),
            code_set('diodes', 'Four diodes carrying the same pulses; recovery losses of three PN diodes in a '
                     '48 V converter; and a Schottky\'s leakage and its heat as it warms. At 125 °C the leakage '
                     'alone costs 2 W.'),
        ]),
        ('zeners', 'Zener, reference and TVS diodes', [
            p('A Zener diode is a junction made to break down at a chosen reverse voltage, and to survive doing '
              'so. The values follow the E24 series from about 2.4 to 200 V, with power ratings from 0.2 W in '
              'SOT-23 through 0.5 to 1 W in glass or SOD-123 to 5 W and more, and tolerances of 1 to 20 %, '
              'usually 5 %. The voltage is specified at a test current, often 5 or 20 mA; special low-current '
              'series are specified at 50 µA.'),
            p('Two effects make the breakdown. Below about 5 V it is tunnelling, the Zener effect proper: a soft '
              'knee, and a voltage that falls as the diode warms. Above about 6 V it is avalanche: a sharp knee and '
              'a voltage that rises with temperature. Between them, near 5.6 to 6.2 V, the two cancel, and the '
              'diode is at its best: little temperature drift, a low dynamic resistance $r_z$ and little noise. '
              'Elsewhere the voltage moves with current, through $r_z$, from a few ohms near 6 to 8 V to tens or '
              'hundreds at low voltages and currents, and with temperature, about +0.1 % per °C for higher '
              'voltages; avalanche diodes are noisy enough to be used as noise sources. A 5.6 V Zener in series '
              'with a forward-biased diode, whose drift is opposite, once made temperature-compensated references; '
              'integrated references do far better and have replaced them.'),
            p('As a shunt regulator, a resistor from the supply feeds the Zener and the load in parallel. At the '
              'lowest input and the largest load the resistor must still pass the load current plus a little for '
              'the Zener to stay in breakdown; at the highest input with no load, all the current goes through the '
              'Zener, which must survive that:'),
            eq(r'R \le \frac{V_{in,min} - V_Z}{I_{L,max} + I_{Z,min}} \qquad P_Z = \frac{V_Z\,(V_{in,max} - V_Z)}{R}',
               'Zener shunt regulator', 'round R down to a standard value'),
            p('The output moves with the input and the load through the divider that $R$ and $r_z$ make:'),
            eq(r'\Delta V_{out} \approx \Delta V_{in}\,\frac{r_z}{R + r_z} \qquad \Delta V_{out} \approx '
               r'\Delta I_L\,\frac{R\,r_z}{R + r_z}', 'Zener regulation'),
            p('A Zener regulator wastes current and regulates loosely, so it suits references for comparators, '
              'bias for a transistor, and clamps. For a supply rail a linear or switching regulator is better; '
              'see ' + link('09-interfaces', 'power', 'Interfaces') + '.'),
            p('A <em>TVS</em> (transient voltage suppressor) diode is an avalanche diode with a large junction, '
              'built to absorb short pulses of great power. Its datasheet gives:'),
            ul('the <em>stand-off voltage</em> $V_{WM}$, the highest it may see continuously, where it leaks only '
               'microamperes;',
               'the <em>breakdown voltage</em> $V_{BR}$, a few percent higher, measured at 1 mA;',
               'the <em>clamping voltage</em> $V_C$ at the <em>peak pulse current</em> $I_{PP}$, for a standard '
               'pulse that rises in 10 µs and decays to half in 1000 µs;',
               'the <em>peak pulse power</em> $V_C I_{PP}$ for that pulse: 400 W for an SMA part, 600 W for SMB, '
               '1500 W for SMC, more for larger ones. Shorter pulses, such as the 8/20 µs pulse of surge tests, '
               'may be several times larger;',
               'whether it is unidirectional, clamping one polarity and conducting forward for the other, or '
               'bidirectional (often a CA suffix), for signals and AC that swing both ways;',
               'its capacitance: hundreds of picofarads to nanofarads for power parts, below 1 pF for the diode '
               'arrays that guard fast data lines against static.'),
            p('Choose $V_{WM}$ at or above the highest normal voltage, $V_C$ below what the protected circuit '
              'survives, and the pulse rating from the threat. Mount it at the connector, with a short, wide path '
              'to ground: a static discharge rises at amperes per nanosecond, and 10 nH of track then adds tens '
              'of volts to the clamp. Above $V_{BR}$ the diode behaves like a small resistance $R_d$, found from '
              'two datasheet points, and the surge\'s source resistance sets the current:'),
            eq(r'R_d = \frac{V_C - V_{BR}}{I_{PP}} \qquad I = \frac{V_S - V_{BR}}{R_S + R_d} \qquad '
               r'V = V_{BR} + R_d\,I', 'TVS clamp', 'V_S and R_S: the surge source\'s open-circuit voltage and '
               'resistance'),
            fig(zener_tvs(), 'Left: the shunt regulator of the program below. Right: a 600 W TVS for a 24 V line. '
                'It leaks nothing below its stand-off voltage, then clamps along a steep line. The dashed line is '
                'a 500 V surge through 42 Ω, the resistance surge tests use on signal lines; where it meets the '
                'diode\'s line is the clamp.'),
            p('The surge through 42 Ω gives 10.9 A and 467 W, inside the rating. The same 500 V through the 2 Ω '
              'of a surge test on a supply line drives about 150 A and 30 kW: far beyond a 600 W part, even for '
              'the shorter pulse. A supply line needs a larger TVS, a varistor, or series impedance ahead of it. '
              'Other protection parts and where each goes are in ' + link('09-interfaces', 'protection',
                                                                           'Interfaces') + '.'),
            code_set('zener', 'A 5.6 V shunt regulator: its resistor, its worst-case dissipation and how well it '
                     'regulates; and a TVS for a 24 V line facing three surges.'),
        ]),
        ('bipolar', 'Bipolar transistors as parts', [
            p('Bipolar transistors come in these kinds:'),
            ul('<em>Small-signal</em>: 2N3904 and 2N3906, BC547 and BC557, MMBT3904 in SOT-23. About 40 to 45 V '
               'and 100 to 200 mA, gains of 100 to 300 and more, working to 100 or 300 MHz.',
               '<em>High-voltage small-signal</em>, such as the 300 V MPSA42, for driving displays and for '
               'circuits on rectified mains.',
               '<em>Power transistors</em> in TO-220 and TO-247, carrying amperes to tens of amperes. Their gain '
               'falls to 10 to 50 at rated current.',
               '<em>Darlingtons</em>, two transistors joined so the first feeds the second\'s base (below), in one '
               'package with base-emitter resistors and often a reverse diode inside: the TIP120 carries 5 A at '
               '60 V with a gain of about 1000. The ULN2003 holds seven, each sinking 500 mA at up to 50 V, with '
               'diodes for inductive loads and inputs a logic pin can drive.',
               '<em>Pre-biased</em> or <em>digital transistors</em>, with the base resistor and a base-emitter '
               'resistor inside (10 kΩ and 10 kΩ, 4.7 kΩ and 10 kΩ, and so on): a logic pin drives them with '
               'nothing else on the board.',
               '<em>Matched pairs and arrays</em> on one die, for current mirrors, differential pairs and log '
               'amplifiers, where the transistors must match each other and share a temperature.',
               '<em>RF transistors</em>, small and fast, working to several gigahertz.'),
            p('The current gain $h_{FE}$ is the least dependable number on the sheet. It varies threefold or more '
              'within one type, which is why some types are sorted into grades: the BC547A has a gain of 110 to '
              '220, the B 200 to 450, the C 420 to 800. It falls at high currents and in the cold. Design with the '
              'minimum.'),
            p('As a switch a bipolar transistor is driven into saturation, with a base current of a tenth to a '
              'twentieth of the collector current, as in ' + link('04-semiconductors', 'bjt', 'Semiconductors') +
              '. Its saturation voltage is specified at a stated ratio of collector to base current, usually 10. '
              'Saturation costs time: the base fills with excess charge, and the transistor stays on after the '
              'drive is removed until that charge is gone. This <em>storage time</em> runs from about 100 ns in '
              'small parts to microseconds in power ones. To shorten it, avoid overdriving the base, pull it down '
              'firmly or below the emitter at turn-off, put a small speed-up capacitor across the base resistor, '
              'or keep the transistor out of deep saturation with a Schottky diode from base to collector.'),
            p('A Darlington multiplies the gains, but its base sits two diode drops above its emitter, and it '
              'cannot saturate below the first transistor\'s saturation voltage plus the second\'s base-emitter '
              'voltage, since the first must keep the second\'s base above its emitter. A resistor from the second '
              'base to the emitter, a few hundred ohms in power parts and a few kilohms in small ones, drains the '
              'first transistor\'s leakage and speeds the turn-off.'),
            eq(r'\beta \approx \beta_1\beta_2 + \beta_1 + \beta_2 \qquad V_{CE(sat)} \ge V_{BE2} + V_{CE(sat)1}',
               'Darlington'),
            fig(bjt_kinds(), 'Left: a Darlington with the resistor R that speeds its turn-off. Middle: a '
                'pre-biased transistor, both resistors in the package. Right: two transistors sharing a load, each '
                'with an emitter resistor that evens out their currents, as explained under '
                '<a href="#limits">safe operating area</a>.'),
            p('Bipolar transistors still win where they are cheap and simple: small switches turned on by 0.7 V '
              'and a resistor, amplifiers, current mirrors, references. Above an ampere or so a MOSFET switches '
              'with far less loss and no base current; at high voltage and current, an IGBT.'),
            code_set('bjtswitch', 'A relay driver from a 3.3 V pin; a 2 A solenoid switched by a transistor, a '
                     'Darlington and a MOSFET; and the gain of a Darlington pair.'),
        ]),
        ('mosfets', 'MOSFETs as parts', [
            p('The MOSFET is the switch of choice from a few volts to several hundred. The kinds:'),
            ul('<em>Small-signal</em>: 2N7002 and BSS138 (N-channel), BSS84 (P-channel). 50 to 60 V, 0.1 to '
               '0.3 A, ohms of resistance. Level shifters and small switches.',
               '<em>Logic-level power MOSFETs</em>, whose on-resistance is specified with 4.5 V on the gate, some '
               'at 2.5 or 1.8 V, so a logic pin can turn them on, though slowly.',
               '<em>Low-voltage trench MOSFETs</em>, 20 to 100 V, from a few milliohms to below one in power SO-8, '
               'LFPAK and QFN packages: synchronous rectifiers, motor drives, battery switches.',
               '<em>High-voltage MOSFETs</em>, 500 to 900 V, planar or <em>superjunction</em>; the superjunction '
               'parts\' columns of P-type silicon in the drift region cut the resistance several times. Off-line '
               'supplies and power-factor correction.',
               '<em>P-channel MOSFETs</em>: holes move more slowly than electrons, so a P-channel part has two to '
               'three times the resistance of an N-channel one of the same size. They are used where a simple '
               'high-side switch is worth that.',
               '<em>Depletion-mode MOSFETs</em>, on with the gate at the source and turned off by taking it '
               'negative: current sources and start-up circuits at high voltage.',
               '<em>Pairs</em>, two N-channel or an N and a P in one package; <em>load switches</em>, a MOSFET with '
               'its driver and a controlled turn-on in one small chip; and <em>protected</em> MOSFETs and high-side '
               'switches that sense their own current, voltage and temperature and shut down on a fault.',
               '<em>Silicon carbide and gallium nitride</em> parts, in <a href="#wide">their own section</a>.'),
            p('What the datasheet numbers mean:'),
            table(['Number', 'What it means', 'Watch for'],
                  ['$V_{DS}$', 'the drain-source breakdown', 'spikes from stray inductance; avalanche beyond it'],
                  ['$I_D$', 'continuous current, often calculated with the case at 25 °C', 'package leads may '
                   'limit it to well below; no heatsink holds a case at 25 °C'],
                  ['$R_{DS(on)}$', 'on-resistance at a stated gate voltage and temperature', 'rises 1.5 to 2 times '
                   'from 25 to 125 °C; use the maximum'],
                  ['$V_{GS(th)}$', 'the gate voltage at which a small current, often 250 µA, flows', 'where it starts '
                   'to turn on, not where it is fully on; falls when hot'],
                  ['$V_{GS}$ maximum', 'usually ±20 V, ±12 or ±8 V for low-threshold parts', 'the thin gate oxide '
                   'punctures; static can do it'],
                  ['$C_{iss}$, $C_{oss}$, $C_{rss}$', 'input, output and reverse transfer capacitance',
                   'they fall steeply as the drain voltage rises'],
                  ['$Q_g$, $Q_{gs}$, $Q_{gd}$', 'gate charges to turn it on', 'see <a href="#gates">driving the '
                   'gate</a>'],
                  ['$V_{SD}$, $t_{rr}$, $Q_{rr}$', 'the body diode\'s drop and recovery', 'slow; it matters in half '
                   'bridges'],
                  ['$E_{AS}$, $I_{AR}$', 'avalanche energy and current it survives', 'single pulse, from a stated '
                   'starting temperature'], wide=True),
            p('A MOSFET\'s on-resistance rises as it warms, so its loss heats it, which raises the loss. With '
              'enough cooling the two settle at a temperature where the heat carried away matches the heat made. '
              'With too little they never do: the heat made grows faster than the heatsink can carry it off, and '
              'the part runs away until it fails. Taking the resistance as rising by a fraction $a$ per degree '
              'from its value $R_{25}$ at 25 °C:'),
            eq(r'R(T_J) = R_{25}\,[1 + a\,(T_J - 25)] \qquad T_J = \frac{T_A + k\,(1 - 25\,a)}{1 - k\,a} \qquad '
               r'k = \theta_{JA}\,I^2 R_{25}', 'On-resistance and temperature',
               r'it settles only if $k\,a < 1$; otherwise it runs away'),
            fig(runaway(), 'Each thick line is the heat made at 10 A, rising with temperature; each thin line the '
                'heat carried off, rising from the air temperature. Where they cross, the part settles: 70 °C for '
                '4 mΩ, 110 °C for 10 mΩ, 227 °C for 20 mΩ, which is too hot. The dashed pair, 25 mΩ on a '
                '70 °C/W mount, never cross: that part runs away.'),
            p('When a MOSFET switches off an inductive load and nothing else carries the current, the drain voltage '
              'rises until something conducts, and that something is the MOSFET\'s own avalanche breakdown. Parts '
              'rated for avalanche survive a stated energy. The energy they take is more than the inductor held, '
              'because the supply keeps pushing current through the load while the clamp holds the drain above '
              'it:'),
            eq(r'E_{AS} = \tfrac{1}{2}\,L\,I^2\,\frac{V_{BR}}{V_{BR} - V_{DD}}', 'Avalanche energy'),
            p('Better not to rely on it. The ways to give the current somewhere to go, from slowest to fastest: a '
              'diode across the load, which lets the current decay slowly at one diode drop; a diode in series with '
              'a Zener, which decays it at the Zener voltage; or a Zener or TVS from drain to gate, which turns the '
              'MOSFET partly on to clamp its own drain. The faster the current dies, the higher the voltage the '
              'switch must stand. For relays and motors, see ' + link('04-semiconductors', 'hbridge',
                                                                     'Semiconductors') + '.'),
            p('Faults are the other danger. A switch feeding a shorted load carries the whole supply voltage at '
              'whatever current flows: with a 48 V supply and an 8 A current limit, 384 W, many times what it '
              'dissipates in normal work. A current limit that folds back to a lower current when the output '
              'collapses cuts this, and a timer that shuts the switch off after milliseconds cuts it further. '
              'Protected MOSFETs and high-side switch chips build all of this in.'),
            code_set('mosfet', 'Where four MOSFETs settle carrying 10 A, and the one that runs away; and the '
                     'avalanche energy of a 1 mH coil switched off with no clamp.'),
        ]),
        ('gates', 'Driving the gate', [
            p('A MOSFET\'s gate is a capacitor, but not a fixed one, so switching is best thought of as delivering '
              'charge. Fed from a current, the gate voltage goes through three stages. It rises as the '
              'gate-source capacitance charges, until it passes the threshold and reaches the voltage at which the '
              'transistor carries the full load current. Then it stops, on the <em>Miller plateau</em>, while the '
              'drain voltage falls: the gate-drain capacitance must be discharged as the drain swings, and it takes '
              'all the drive current. When the drain has fallen, the gate rises again to the drive voltage, '
              'lowering the on-resistance further. Datasheets give the three charges, $Q_{gs}$, $Q_{gd}$ and '
              '$Q_g$, at a stated drain voltage, current and gate voltage.'),
            fig(gate_charge(), 'Gate voltage as charge goes in. The drain voltage (dashed) falls only while the gate '
                'sits on the plateau, fast at first and slowly at the end, where the gate-drain capacitance is '
                'largest.'),
            p('The drive current on the plateau sets how long the drain takes to swing. Turning on, it is the '
              'drive voltage less the plateau voltage across the gate resistance; turning off, the plateau voltage '
              'itself, usually less, so turn-off is often the slower edge:'),
            eq(r'I_G = \frac{V_{DRV} - V_{plat}}{R_G} \qquad t_{sw} \approx \frac{Q_{gd}}{I_G}', 'Miller plateau',
               r'turning off: $I_G = V_{plat}/R_G$'),
            p('While the drain swings, the switch carries current and voltage together. Each edge loses about half '
              'their product times its duration, so a cycle with two such edges loses:'),
            eq(r'P_{sw} \approx V\,I\,t_{sw}\,f', 'Switching loss'),
            p('The driver delivers the whole gate charge each cycle and pulls it out again, losing this in itself '
              'and the gate resistor, whatever the resistor\'s value:'),
            eq(r'P_G = Q_g\,V_{DRV}\,f', 'Gate drive power'),
            p('A logic pin gives 10 or 20 mA. At 20 mA, 12 nC of $Q_{gd}$ takes 600 ns, fine for switching a '
              'heater now and then and hopeless at 100 kHz. Gate driver chips give 1 to 10 A. Practical points:'),
            ul('The gate resistor, a few ohms to a few tens, sets the edge speed. Faster edges lose less but ring '
               'more, overshoot more and radiate more. Each MOSFET in parallel needs its own.',
               'A resistor of 10 to 100 kΩ from gate to source keeps the MOSFET off while the driver is unpowered '
               'or its pin floats.',
               'A fast-rising drain pushes current through the gate-drain capacitance into the gate, which can turn '
               'an off MOSFET on. A stiff low-impedance drive while off, a clamp on the gate, or a negative off '
               'voltage prevents it.',
               'Keep the loop from driver to gate and back from the source small. Some packages have a separate '
               'source pin for the driver\'s return, so the load current\'s drop does not fight the drive.',
               'A high-side N-channel MOSFET needs its gate driven above the supply. A <em>bootstrap</em> diode '
               'charges a capacitor from the low rail while the low-side switch is on, and the capacitor rides up '
               'with the source to power the high-side driver. Otherwise, a charge pump or an isolated driver.'),
            p('In a half bridge, two switches in series across the supply drive the node between them up or down. '
              'If both are on at once, even briefly, they short the supply: <em>shoot-through</em>. So one switch '
              'is turned off and the other turned on only after a <em>dead time</em> longer than the slowest '
              'turn-off. During the dead time the load\'s inductance keeps the current flowing, through one '
              'switch\'s body diode, and the switch that then turns on must recover that diode, which costs the '
              'charge described <a href="#diodes">above</a>. The dead time should be no longer than needed:'),
            eq(r't_{dead} \ge t_{d(off)} + t_f - t_{d(on)}', 'Dead time', 'plus a margin for the spread between '
               'parts, drivers and temperatures'),
            fig(deadtime(), 'Left, the half bridge. Right, the gate signals of the program below: each switch turns '
                'on only once the PWM has held its new level for three clocks, so in the shaded clocks both are '
                'off. With current flowing out to the load, the switch node is then held just below ground by the '
                'low-side body diode.'),
            code_set('gate', 'Gate current, switching time, switching loss and driver power for a 40 nC MOSFET; the '
                     'dead time it needs; and the Verilog module <code>halfbridge</code>, which makes the two gate '
                     'signals from one PWM signal, simulated clock by clock. Every version prints the same '
                     'timeline.'),
        ]),
        ('wide', 'IGBTs, silicon carbide and gallium nitride', [
            p('At a few hundred volts silicon MOSFETs grow expensive. The thick, lightly doped layer that blocks '
              'the voltage is also the resistance in the current\'s path, and for a given area of silicon the '
              'on-resistance grows roughly as the square of the voltage rating; superjunction parts escape this '
              'only partly. There are three ways out.'),
            ul('<em>IGBTs</em> (insulated-gate bipolar transistors): a MOS gate controls a bipolar transistor whose '
               'injected carriers flood the blocking layer and make it conduct well. The drop behaves like a diode\'s, '
               'a fixed voltage plus a small resistance, 1.5 to 2.5 V at rated current, and hardly depends on the '
               'voltage rating. The cost comes at turn-off: the stored carriers leave a tail current lasting a '
               'tenth of a microsecond to a microsecond, which wastes energy and keeps hard-switched IGBTs to tens '
               'of kilohertz. There is no body diode, so one is packed alongside where needed. The gate is driven '
               'like a MOSFET\'s, about +15 V on and 0 or −5 to −15 V off. Many IGBTs survive a short circuit for '
               '5 to 10 µs, long enough for the driver to see the collector voltage rise and turn off. Discrete '
               'parts are rated 600 to 1700 V; modules reach 6.5 kV and thousands of amperes.',
               '<em>Silicon carbide MOSFETs</em>: silicon carbide withstands about ten times the electric field, '
               'so a far thinner blocking layer serves, giving 650 to 1700 V parts with tens of milliohms. Their '
               'resistance rises less with temperature than silicon\'s, they switch fast, and their body diode '
               'recovers with little charge but drops 3 to 4 V. They want 15 to 20 V on the gate, often a few volts '
               'negative to turn off, and the gate oxide tolerates less than silicon\'s: respect its limits.',
               '<em>Gallium nitride transistors</em> (HEMTs): lateral devices on a silicon substrate, rated 40 to '
               '650 V, with tiny gate charge and no reverse recovery, which allows switching at megahertz. There is '
               'no body diode, but the transistor conducts backwards when its drain falls 2 to 3 V below its '
               'source, so dead times must be short. Enhancement-mode parts turn on at about 1.5 V and their gates '
               'fail above 6 or 7 V, so they need drivers made for them, and a layout with the least possible '
               'inductance.'),
            p('For conduction alone, a MOSFET\'s drop rises in proportion to the current while an IGBT\'s starts at a '
              'fixed voltage and rises slowly. The two are equal at one current; below it the MOSFET loses less, '
              'above it the IGBT:'),
            eq(r'V_{MOS} = I\,R_{DS(on)} \qquad V_{IGBT} = V_0 + r\,I \qquad I_{eq} = \frac{V_0}{R_{DS(on)} - r}',
               'IGBT or MOSFET'),
            fig(compare(), 'Three 650 V switches at about 125 °C. Against the silicon MOSFET the IGBT wins above '
                '4.3 A; against silicon carbide only above 25.8 A.'),
            p('Conduction is half the story. Switching loss favours the fast parts: an IGBT\'s tail and a silicon '
              'MOSFET\'s slow body diode cost energy every cycle, silicon carbide and gallium nitride very little. '
              'So silicon carbide and gallium nitride win at high frequencies even where the IGBT conducts better, '
              'and IGBTs win at high currents and low frequencies: motor drives switching at 4 to 20 kHz, welders, '
              'trains.'),
            table(['Switch', 'Voltages', 'Switching frequency', 'Notes'],
                  ['silicon trench MOSFET', '12 to 250 V', 'to about 1 MHz', 'lowest resistance at low voltage'],
                  ['silicon superjunction MOSFET', '500 to 900 V', '50 to 300 kHz', 'slow body diode'],
                  ['IGBT', '600 to 6500 V', '2 to 50 kHz', 'tail current, no body diode, survives short circuits'],
                  ['silicon carbide MOSFET', '650 to 3300 V', '50 to 500 kHz', '15 to 20 V gate drive, 3 to 4 V body '
                   'diode drop'],
                  ['gallium nitride HEMT', '40 to 650 V', '0.1 to several MHz', '6 V gate limit, layout critical'],
                  wide=True),
            code_set('compare', 'Conduction drops and losses of the three 650 V switches from 3 to 50 A, and the '
                     'currents where the IGBT overtakes each MOSFET.'),
        ]),
        ('thyristors', 'Thyristors: SCRs, triacs and diacs', [
            p('A thyristor is a stack of four layers, P-N-P-N, which acts like an NPN and a PNP transistor each '
              'feeding the other\'s base. A small gate current starts the feedback, and from then on the device '
              'keeps itself on: it <em>latches</em>. It stays on, dropping 1 to 2 V, until its current falls below '
              'the <em>holding current</em>; the gate cannot turn it off. On AC that happens by itself at every '
              'zero crossing, which is why thyristors switch mains loads.'),
            ul('The <em>SCR</em> (silicon-controlled rectifier) conducts one way, anode to cathode.',
               'The <em>triac</em> is two SCRs back to back with one gate, conducting either way, triggered by gate '
               'current of either polarity. Its four combinations of terminal and gate polarity are called '
               'quadrants; three trigger well, and the fourth, with the main terminal positive and the gate '
               'negative, poorly. Three-quadrant (often sold as snubberless) triacs leave out the fourth in '
               'return for tolerating faster voltage changes.',
               'The <em>diac</em> is a two-terminal trigger that breaks over at about 30 V either way, used with a '
               'resistor and capacitor to fire a triac in simple dimmers.'),
            p('The ratings that matter:'),
            table(['Rating', 'Meaning'],
                  ['$V_{DRM}$, $V_{RRM}$', 'repetitive peak voltage it blocks, off'],
                  ['$I_{T(RMS)}$', 'continuous rms current'],
                  ['$I_{TSM}$', 'the surge it survives for one mains cycle, ten or more times the rms rating'],
                  ['$I^2 t$', 'its surge capacity in the units fuses use, to choose a fuse that blows first'],
                  ['$I_{GT}$, $V_{GT}$', 'gate current and voltage that trigger it: milliamperes, microamperes for '
                   'sensitive-gate types'],
                  ['$I_L$, $I_H$', 'latching current, which must be reached before the gate pulse ends, and holding '
                   'current, below which it turns off'],
                  ['$dV/dt$', 'how fast the off-state voltage may rise before the internal capacitance triggers it '
                   'without any gate current'],
                  ['$dI/dt$', 'how fast the current may rise at turn-on, before it spreads across the die'],
                  ['commutating $dV/dt$', 'for a triac with an inductive load: the voltage jumps as it turns off at '
                   'zero current and can turn it straight back on']),
            p('An inductive load slows the rise of current, so a short gate pulse may end before the latching '
              'current is reached: use a longer pulse or a train of them. A resistor and capacitor across the '
              'thyristor, a <em>snubber</em> (around 100 Ω and 100 nF, the capacitor rated for the mains), slows the '
              'voltage steps that would trigger it falsely.'),
            p('Thyristors control power in two ways. <em>Phase control</em> fires the triac part way into each half '
              'cycle, so the load gets the remainder: lamp dimmers, heater controls, speed control of universal '
              'motors. <em>Zero-cross</em> or burst switching fires only at zero crossings and passes whole half '
              'cycles, which suits heaters and makes far less interference. SCRs also make <em>crowbars</em>, which '
              'short a supply rail if its voltage climbs too high, blowing a fuse to save the load. Fired at the '
              'angle $\\alpha$ into each half cycle, a resistive load gets:'),
            eq(r'\frac{P}{P_{full}} = 1 - \frac{\alpha}{\pi} + \frac{\sin 2\alpha}{2\pi} \qquad V_{rms} = '
               r'V\sqrt{\frac{P}{P_{full}}} \qquad t = \frac{\alpha}{2\pi f}', 'Phase control',
               r'$\alpha$ in radians from the zero crossing; $t$ is the delay after the crossing'),
            fig(phase(), 'The mains (dashed) and what reaches the load (solid, shaded): nothing until the gate pulse '
                '4 ms after each crossing, then the rest of the half cycle. The lower traces are the pulses from a '
                'zero-crossing detector and the triac\'s gate pulses.'),
            p('Cutting into the current mid-cycle makes harmonics and radio interference, so phase controllers need '
              'a filter, usually a series inductor. A triac is fired from logic through an optotriac: the MOC3021 '
              'fires at any phase, the MOC3041 only near zero crossings. Everything on the mains side is at mains '
              'potential.'),
            code_set('phase', 'Power and rms voltage against firing angle; the angle for a quarter, half and three '
                     'quarters of the power, found by halving the interval; and the Verilog module '
                     '<code>triacfire</code>, which counts clocks from each zero-crossing pulse and fires the gate. '
                     'Its pulses come one clock after the set delay, the time its output register takes.'),
        ]),
        ('isolation', 'Optocouplers and solid-state relays', [
            p('An optocoupler puts an LED and a light detector in one package, facing each other across a '
              'transparent insulating gap. Signals cross as light; current cannot. The two sides may sit kilovolts '
              'apart, and their grounds need not meet: <em>galvanic isolation</em>. That is what lets a '
              'microcontroller drive a mains heater, an off-line supply send its output voltage back to its '
              'primary side, and a measurement escape a ground loop. Typical parts are tested at a few kilovolts '
              'rms for a minute, insulate at around a teraohm, and couple well under a picofarad across the gap.'),
            ul('<em>Phototransistor output</em> (PC817, 4N35): the cheapest. The current transfer ratio, output '
               'current over LED current, ranges from about 20 % to several hundred percent, and the switching '
               'takes microseconds. Darlington outputs have larger ratios and are slower still. Where the base pin '
               'is brought out, a resistor from base to emitter speeds it up but adds a threshold.',
               '<em>Logic output</em> (6N137 and kin): a photodiode, amplifier and logic output, 1 to 50 Mbit/s. '
               'They need a few milliamperes into the LED and a supply on the output side.',
               '<em>Gate driver optocouplers</em>, whose push-pull output sources and sinks an ampere or more to '
               'drive IGBTs and MOSFETs, and which tolerate their output side leaping kilovolts in microseconds.',
               '<em>Linear optocouplers</em>, with matched photodiodes so feedback can cancel the LED\'s '
               'nonlinearity; and phototransistor types with a shunt reference, carrying the feedback of off-line '
               'supplies.',
               '<em>Photovoltaic drivers and MOSFET solid-state relays</em>: the LED lights a stack of photodiodes '
               'that make 5 to 10 V at microamperes, enough to charge the gates of a pair of MOSFETs. They switch '
               'DC or AC, with no contact bounce or wear, in 0.1 to 5 ms, with on-resistances from tens of '
               'milliohms in large parts to tens of ohms in small ones.',
               '<em>Triac and SCR outputs</em>: optotriacs that fire a power triac, and complete solid-state relays '
               'for mains loads, some switching only near zero crossings. They work only on AC, and their 1 to '
               '1.7 V drop is heat: 25 A through 1.2 V is 30 W, which needs a heatsink.',
               '<em>AC-input optocouplers</em>, with two LEDs back to back, to sense whether the mains is present.'),
            p('Digital isolators do the same job without light, coupling through a tiny on-chip capacitor or '
              'transformer across a layer of insulation. They are faster, use less power and do not age the way an '
              'LED does. But they send changes or a carrier, not a steady light, so check what their output does '
              'at power-up and after a supply dip.'),
            p('A phototransistor optocoupler\'s output current is its LED current times its <em>current transfer '
              'ratio</em> (CTR), at a stated LED current and output voltage. The CTR varies widely from part to '
              'part (the PC817 is sold in ranks between 50 and 600 %), changes with temperature, and falls as the '
              'LED ages, faster when it runs hot or at high current. Design to the minimum, derated for age and '
              'heat. The pull-up must be large enough that this smallest output current still pulls the output '
              'low:'),
            eq(r'I_C = \mathrm{CTR}\,I_F \qquad R_L \ge \frac{V_{CC} - V_{OL}}{\mathrm{CTR}_{min}\,I_F}',
               'Optocoupler pull-up'),
            fig(opto(), 'A 3.3 V pin drives the LED through 430 Ω. Across the barrier the phototransistor pulls a '
                '5 V logic input low against a 3.6 kΩ pull-up. The two grounds are different symbols because they '
                'are different circuits.'),
            p('A large pull-up is also a slow one: the phototransistor\'s collector-base capacitance must charge '
              'through it, and the datasheet\'s switching times hold only at its test load. For faster signals use '
              'a logic-output part.'),
            p('Isolation is rated two ways: a test voltage held for a minute, and a lower working voltage for the '
              'life of the part. <em>Creepage</em>, the distance along surfaces between input and output pins, '
              'and <em>clearance</em>, the distance through air, decide what a design may claim, and wide-body '
              'packages give 8 mm or more. Safety standards distinguish basic from reinforced insulation. The board '
              'must keep the same gap: no copper, vias or traces crossing beneath the part, and a slot cut where '
              'the creepage would otherwise be too short.'),
            code_set('opto', 'An optocoupler from a 3.3 V pin to 5 V logic: the LED resistor, the worst-case CTR, '
                     'the pull-up, and the speed that leaves.'),
        ]),
        ('heat', 'Heat, heatsinks and the board', [
            p('Every switch loses some power, and the junction must stay below its limit: 150 °C for most silicon '
              'in plastic, 175 °C for many modern power parts, 200 °C in metal cans. Lifetimes improve markedly '
              'below that, so run cooler where possible.'),
            p('Heat flows like current, temperature difference plays the part of voltage, and the opposition to '
              'the flow is a <em>thermal resistance</em> in degrees per watt. The path from junction to air runs '
              'through three in series: junction to case, $\\theta_{JC}$, through the die, its solder and the metal '
              'tab, 0.2 to 3 °C/W in power packages; case to heatsink, $\\theta_{CS}$, through whatever sits between '
              'them; and heatsink to air, $\\theta_{SA}$.'),
            eq(r'T_J = T_A + P\,(\theta_{JC} + \theta_{CS} + \theta_{SA})', 'Thermal resistance'),
            p('A datasheet\'s power rating is the power that brings the junction to its limit with the case held at '
              '25 °C. A warmer case leaves less:'),
            eq(r'P_{max} = \frac{T_{J,max} - T_C}{\theta_{JC}}', 'Transistor power derating'),
            fig(thermal(), 'Left: a linear regulator losing 10.5 W, kept at 110 °C in 40 °C air, through 1.5 °C/W '
                'inside the part, 0.5 °C/W of mica washer and a 4.67 °C/W heatsink. Right: a part sold as 150 W '
                'gives 100 W with its case at 75 °C and 50 W at 125 °C.'),
            p('Heatsinks range from clip-ons of 20 to 50 °C/W to large extrusions of 1 to 2 °C/W in still air; '
              'a fan brings big ones down to 0.1 to 0.5 °C/W, and liquid-cooled plates further. Fins work best '
              'vertical, with air free to rise through them; other orientations cost tens of percent. Ratings are '
              'quoted for a stated temperature rise, and a heatsink works a little better when hotter.'),
            p('The tab of a power package is joined to the drain, collector or cathode, so a bare heatsink is live. '
              'Either keep the heatsink at that potential or insulate the part:'),
            table(['Between case and heatsink', 'Adds roughly, TO-220'],
                  ['bare metal with a thin film of grease', '0.1 to 0.2 °C/W'],
                  ['mica, polyimide film, or anodised aluminium, with grease', '0.3 to 0.6 °C/W'],
                  ['alumina or beryllia ceramic with grease', '0.2 to 0.4 °C/W; beryllia dust is toxic, never '
                   'grind or break it'],
                  ['silicone insulating pad, no grease', '1 to 4 °C/W'],
                  ['fully insulated package (TO-220F and the like)', 'no washer, but a higher $\\theta_{JC}$']),
            p('An insulated part also needs an insulating bush for its screw; check with a meter after mounting. '
              'Too much torque bends the tab and lifts it off the heatsink.'),
            p('Surface-mount parts shed heat into the board\'s copper, and their junction-to-ambient figure is '
              'measured on a standard test board that yours will not match. Roughly: an SOT-23 on minimal pads, '
              '250 to 350 °C/W; an SOT-223, DPAK or D2PAK with a few square centimetres of copper can shed '
              'about 3 W; smaller packages about 0.5 W. Exposed-pad packages with thermal vias into inner planes '
              'reach 20 to 40 °C/W. Fill or cover the vias so solder does not drain away from the pad. For copper '
              'and track widths see ' + link('10-pcb', 'tracks', 'PCB design') + '.'),
            p('Check the result. Measure the tab with a thermocouple and add $P\\,\\theta_{JC}$, or use a diode as '
              'its own thermometer: a MOSFET\'s body diode carrying a small fixed current drops about 2 mV less for '
              'every degree, once calibrated. A thermal camera reads shiny metal wrongly unless it is painted or '
              'taped.'),
            code_set('thermal', 'The heatsink a linear regulator needs with three kinds of mounting; how a 150 W '
                     'rating falls as the case warms; and five packages losing 0.8 W on a small board.'),
        ]),
        ('limits', 'Safe operating area, pulses and faults', [
            p('The <em>safe operating area</em> (SOA) chart shows the current and voltage a transistor survives '
              'together, on logarithmic scales. Its edges: on-resistance, which limits the current at low voltage; '
              'the maximum current of the die and its bond wires; lines of constant power, $I = P/V$, for steady '
              'operation and for single pulses of several lengths; and the maximum voltage. Bipolar transistors '
              'add a steeper edge at high voltage, <em>second breakdown</em>: the current crowds into the hottest '
              'spot, which then conducts more, so a part that handles its full power at 20 V may handle a small '
              'fraction of it at its rated voltage.'),
            p('MOSFETs used as switches avoid second breakdown, which is one of their great advantages. Used as '
              'linear devices, at high voltage and modest current, they are not immune: there their current rises '
              'with temperature at a fixed gate voltage, and dense modern trench parts can form hot spots the same '
              'way. Their steady-state SOA lines then bend down. SOA charts are drawn for a case held at 25 °C and '
              'are often calculated rather than measured: shrink them for the real case temperature.'),
            fig(soa(), 'A 100 V MOSFET with $\\theta_{JC}$ of 1 °C/W and a 175 °C limit. The shorter the pulse, the '
                'more power it survives. The dashed line shows how second breakdown would cut into a bipolar part '
                'of the same steady rating.'),
            p('A short pulse heats the junction less than the same power held steady, because the die and its '
              'package store heat before passing it on. Datasheets plot the <em>transient thermal impedance</em> '
              'against pulse length, and often give it as a sum of resistances with time constants. A single pulse '
              'of power $P$ lasting $t_p$ raises the junction by:'),
            eq(r'Z_\theta(t) = \sum_i R_i\left(1 - e^{-t/\tau_i}\right) \qquad \Delta T_J = P\,Z_\theta(t_p)',
               'Transient thermal impedance'),
            p('A train of such pulses at a duty cycle $D$ heats it by about:'),
            eq(r'Z_\theta \approx D\,\theta_{JC} + (1 - D)\,Z_\theta(t_p)', 'Repeated pulses'),
            fig(zth_plot(), 'The part of the program below. A 1 ms pulse sees only 0.26 °C/W, a quarter of the '
                'steady figure, so it may carry nearly four times the power. Repeated pulses add the average '
                'heating (dashed and dotted).'),
            p('This is what lets a transistor survive inrush current, a motor\'s start, or a hot-swap controller '
              'charging a large capacitor: each is a pulse, and the question is its length and power, not the '
              'steady rating.'),
            code_set('transient', 'Transient thermal impedance from 10 µs to 1 s, the largest single pulses, and '
                     'repeated 100 W pulses at three duty cycles.'),
            p('Parts in parallel must share the load, and some do not do it by themselves:'),
            ul('<em>Bipolar transistors</em> hog: the base-emitter voltage falls about 2 mV per degree at a fixed '
               'current, so the warmest takes more. A small emitter resistor in each, dropping a few tenths of a '
               'volt at full current, evens them out.',
               '<em>MOSFETs as switches</em> share by themselves, because the warmer one\'s on-resistance is '
               'higher. Give each its own gate resistor.',
               '<em>MOSFETs in linear use</em> (linear regulators, electronic loads, audio amplifiers, hot-swap) '
               'hog like bipolar transistors. Source resistors dropping a volt or so at full current share them '
               'safely; matched parts let the drop be smaller; an active circuit can balance them with tiny '
               'resistors.',
               '<em>Diodes</em> hog unless they share a die or are silicon carbide.',
               '<em>Parts in series</em> for a higher voltage need a resistor across each to share the steady '
               'voltage, since their leakages differ, and a capacitor across each to share fast edges.'),
            eq(r'\Delta I \approx \frac{\Delta V_{BE}}{R_E}', None, 'the current difference left by a '
               'base-emitter mismatch $\\Delta V_{BE}$ with emitter resistors $R_E$'),
            p('Semiconductors fail faster than fuses blow: a fuse protects the wiring, and the transistor needs '
              'protection that acts in microseconds. MOSFETs usually fail short, drain, gate and source joined, '
              'which can take the driver with them; a gate resistor and a Zener clamp on the gate limit the '
              'damage.'),
        ]),
        ('marking', 'Packages, numbers and markings', [
            table(['Package', 'Size, mm', 'Thermal resistance', 'Power, roughly', 'Notes'],
                  ['SOD-323, SOD-123', '1.7 × 1.25, 2.7 × 1.6', '400 to 600 °C/W', '0.2 to 0.5 W', 'signal and Zener '
                   'diodes'],
                  ['SMA, SMB, SMC', 'about 4.3 × 2.6, 4.6 × 3.6, 7 × 6 body', '30 to 100 °C/W on pads',
                   '1 to 5 A diodes; 400, 600, 1500 W TVS', 'band at the cathode'],
                  ['DO-41', '5.2 long, 2.7 across', 'depends on lead length', '1 A rectifiers', 'through-hole'],
                  ['SOT-23', '2.9 × 1.3', '250 to 350 °C/W', '0.2 to 0.35 W', 'also 5 and 6 pin versions'],
                  ['SOT-223', '6.5 × 3.5 and a tab', '60 to 110 °C/W on copper', '1 to 2 W', 'tab joined to the middle '
                   'pin'],
                  ['DPAK (TO-252)', '6.6 × 6.1', 'junction to case 1 to 3 °C/W', '2 to 3 W on copper', 'tab is the '
                   'drain'],
                  ['D2PAK (TO-263)', '10 × 9', 'junction to case 0.5 to 1.5 °C/W', '3 to 5 W on copper',
                   'tab is the drain'],
                  ['power SO-8, LFPAK, QFN 5 × 6', '5 × 6', 'junction to pad 0.5 to 2 °C/W', '2 to 5 W on a '
                   'multilayer board', 'little lead inductance'],
                  ['TO-220', '10 × 15 with the tab', 'junction to case 0.5 to 3 °C/W, about 60 °C/W in free air',
                   '1 to 2 W bare, tens of watts on a heatsink', 'tab is the drain or collector'],
                  ['TO-247', '16 × 21', 'junction to case 0.2 to 1 °C/W', 'hundreds of watts on a good heatsink',
                   'wider pin spacing for high voltage; four-pin versions'],
                  ['modules', 'tens of mm and more', 'per switch, on an insulated baseplate', 'kilowatts',
                   'several switches and diodes in one block'], wide=True),
            p('Type numbers come from three registration schemes and from the makers themselves:'),
            ul('<em>JEDEC</em>, from the USA: 1N for diodes, 2N for transistors (including FETs and SCRs), 3N '
               'for four-lead parts such as dual-gate MOSFETs. The numbers carry no meaning beyond their order.',
               '<em>Pro Electron</em>, from Europe: the first letter is the material (A germanium, B silicon), the '
               'second the kind: A small-signal diode, B variable-capacitance diode, C small-signal transistor for '
               'audio frequencies, D power transistor for audio frequencies, F small-signal transistor for radio '
               'frequencies, L power transistor for radio frequencies, P light detector, S switching transistor, T '
               'thyristor, U power switching transistor, Y rectifier, Z Zener diode. So BC547 is a small-signal '
               'silicon transistor, BZX84 a Zener family, BT136 a triac. A third letter marks industrial parts.',
               '<em>JIS</em>, from Japan: 2S followed by A for high-frequency PNP, B audio PNP, C high-frequency '
               'NPN, D audio NPN, J P-channel FET and K N-channel FET. The 2S is often left off the part, so C1815 '
               'is a 2SC1815.',
               '<em>Makers\' own numbers</em> (IRF, IPP, STP and many more), with suffixes for gain grade, package, '
               'temperature range, lead-free finish and tape. The same core number from two makers may differ in '
               'package, pin order or gain.'),
            p('Small packages carry a code of two to four characters instead of the type number: an MMBT3904 is '
              'marked 1AM, an MMBT3906 2A. The codes are not unique between makers, so identify a part by package, '
              'code and maker\'s logo together, from the marking tables in the makers\' datasheets. A date code, '
              'often year and week, may sit beside it, and can look like a part number. Diodes mark the cathode '
              'with a band; other parts mark pin 1 with a dot, notch or bevel.'),
            p('Pin orders differ even between equivalent parts. Looking at the flat face of a TO-92 with its leads '
              'down, a 2N3904 reads E, B, C and a BC547 reads C, B, E: the same job, reversed. Most SOT-23 '
              'transistors put the base or gate at pin 1, emitter or source at pin 2 and collector or drain at '
              'pin 3, but not all. MOSFETs in TO-220 usually read G, D, S with the tab on the drain, bipolar ones '
              'B, C, E with the tab on the collector. Check the datasheet every time, and see '
              + link('10-pcb', 'footprints', 'PCB design') + ' for footprints.'),
            p('Popular power parts are counterfeited and remarked. Buy from authorised distributors; a part that '
              'arrives from elsewhere can be checked by measuring its on-resistance, gate charge or gain against '
              'the datasheet.'),
            table(['Part', 'Kind', 'Ratings', 'Typical use'],
                  ['1N4148', 'small-signal diode', '100 V, 200 mA, 4 ns', 'signals, clamps'],
                  ['1N4007', 'rectifier', '1000 V, 1 A, slow', 'mains rectifiers, reverse-polarity guard'],
                  ['1N5819, SS34', 'Schottky', '40 V; 1 A axial, 3 A in SMA or SMC', 'low-voltage supplies, '
                   'freewheeling'],
                  ['BAT54', 'small Schottky', '30 V, 200 mA, SOT-23', 'clamps, OR-ing small supplies'],
                  ['BZX84C5V1, 1N4733A', 'Zener', '5.1 V; 0.3 W in SOT-23, 1 W axial', 'references, clamps'],
                  ['SMBJ28A', 'TVS', '28 V stand-off, 600 W', 'a 24 V line at the connector'],
                  ['2N3904, 2N3906', 'NPN and PNP', '40 V, 200 mA', 'small switches and amplifiers'],
                  ['BC547, BC557', 'NPN and PNP', '45 V, 100 mA, gain graded A, B, C', 'small switches and '
                   'amplifiers'],
                  ['TIP120', 'NPN Darlington', '60 V, 5 A, TO-220', 'solenoids, small motors'],
                  ['ULN2003', 'seven Darlingtons', '50 V, 500 mA each, diodes inside', 'relays, steppers, lamps'],
                  ['2N7002, BSS138', 'small N-MOSFET', '60 V and 50 V, a few hundred mA', 'level shifting, small '
                   'loads'],
                  ['AO3400', 'N-MOSFET', '30 V, 5.7 A, SOT-23', 'LED strips, small motors'],
                  ['IRLZ44N', 'logic-level N-MOSFET', '55 V, tens of A, TO-220', 'motors, heaters'],
                  ['PC817', 'phototransistor optocoupler', 'CTR 50 to 600 %, 5 kV', 'isolated logic, supply '
                   'feedback'],
                  ['6N137', 'logic optocoupler', '10 Mbit/s', 'isolated serial links'],
                  ['MOC3021, MOC3041', 'optotriac', 'random phase; zero crossing', 'firing a mains triac'],
                  ['BT136', 'triac', '600 V, 4 A', 'small mains loads'],
                  ['BT151', 'SCR', '12 A rms', 'crowbars, controlled rectifiers'],
                  ['DB3', 'diac', 'about 32 V', 'triggering a triac in a dimmer'], wide=True),
        ]),
        ('choosing', 'Choosing a part', [
            ol('<em>The job</em>: carry a signal, rectify, clamp, switch, amplify or isolate. That picks the '
               'family.',
               '<em>Voltage</em>: the highest the part will see, spikes and ringing included, with margin, often '
               '20 to 50 % and more on the mains.',
               '<em>Current</em>: the rms for heating, the peak for pulses and the safe operating area, the surge '
               'at start-up and in faults.',
               '<em>Losses</em>: conduction, switching, recovery, leakage and gate drive, at the hot junction '
               'temperature.',
               '<em>Heat</em>: from the losses through the thermal resistances to the hottest air; that picks the '
               'package and heatsink.',
               '<em>Speed</em>: recovery and switching times, gate charge against the driver, dead time.',
               '<em>Drive</em>: the gate voltage available, the base current, the LED current, and isolation where '
               'the driver floats.',
               '<em>Protection</em>: clamps, snubbers, current limits, and what happens when the load is shorted.',
               '<em>Isolation and safety</em>: creepage, clearance, ratings and approvals for anything touching '
               'the mains.',
               '<em>Supply</em>: second sources, availability, counterfeits, and AEC-Q101 qualification for '
               'vehicles.'),
            table(['Fault', 'Usual causes'],
                  ['MOSFET runs hot though it should not', 'slow gate drive from a logic pin; gate voltage too low for '
                   'its rating; on-resistance taken at 25 °C instead of hot'],
                  ['MOSFET dies the first time a solenoid or motor turns off', 'no clamp: avalanche energy beyond '
                   'its rating'],
                  ['both switches of a half bridge fail together', 'shoot-through: too little dead time, or a fast '
                   'drain turning the off switch on'],
                  ['ringing and interference at every edge', 'diode recovery, very fast edges, a large loop; add gate '
                   'resistance, a snubber, or a soft-recovery, Schottky or SiC diode'],
                  ['Schottky diode fails when hot', 'leakage running away at high reverse voltage and temperature'],
                  ['triac turns on by itself, or will not turn off with a motor', 'static or commutating dV/dt; '
                   'needs a snubber or a three-quadrant triac'],
                  ['an isolated link fails after a few years', 'the optocoupler\'s CTR fell as its LED aged; designed '
                   'to the typical CTR'],
                  ['one of several paralleled transistors dies', 'current hogging: no ballast for bipolar parts or '
                   'linear MOSFETs'],
                  ['Zener regulator drifts', 'dynamic resistance and temperature drift; a voltage far from 6 V'],
                  ['TVS fails short', 'a surge beyond its rating; it protected the circuit once, so fuse it'],
                  ['the marking matches but the part does not behave', 'a counterfeit, or another maker\'s part with '
                   'the same code']),
            p('These figures are typical, not limits. The datasheet of the part in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('parts', (f'{AOE} §3.5.4 (pp. 196–200)',)),
        ('diodes', (f'{AOE} §1.6.1 (p. 31)',)),
        ('zeners', (f'{AOE} §9.10.1 (pp. 674–676)',)),
        ('bipolar', (f'{AOE} §2.4.2 (pp. 109–110) and §3.5.5 (pp. 201–202)',)),
        ('mosfets', (f'{AOE} §3.5.1 (pp. 187–192), §3.5.4 (pp. 196–200), §3.6.4 (pp. 214–216) and §12.4.4 '
                     '(pp. 823–826)',)),
        ('gates', (f'{AOE} §3.5.4 (pp. 196–200), the note on gate resistors in §3.6.3 (p. 212), and §12.7.3 '
                   '(pp. 846–847)',)),
        ('wide', (f'{AOE} §3.5.5 (pp. 201–202) and §3.5.7 (p. 207)',)),
        ('thyristors', (f'{AOE} §3.5.7 (p. 207) and §12.7.6 (pp. 849–851)',)),
        ('isolation', (f'{AOE} §12.7 to §12.7.6 (pp. 843–851)',)),
        ('heat', (f'{AOE} §9.4 and §9.4.1 (pp. 623–627)',)),
        ('limits', (f'{AOE} §9.4.2 (pp. 627–628), §2.4.4 (pp. 112–113), §3.6.3 (pp. 212–214), §3.6.4 '
                    '(pp. 214–216) and §12.4.4 (pp. 823–826)',)),
        ('marking', (f'{AOE} §1.10 (pp. 64–65) and §9.4.1 (pp. 624–625)',)),
    ), (f'{AOE}: §1.6, "Diodes and diode circuits"; §1.10, "A parting shot: confusing markings and itty-bitty '
        'components"; §2.4, "Some amplifier building blocks"; §3.5, "Power MOSFETs"; §3.6, "MOSFETs in linear '
        'applications"; §9.4, "Heat and power design"; §9.10, "Voltage references"; §12.4, "Driving external '
        'digital loads from logic levels"; and §12.7, "Optocouplers and relays".',),
        'The sections on the kinds of diode, TVS ratings, silicon carbide and gallium nitride, thyristor ratings, '
        'type numbers and packages follow manufacturers\' common datasheet practice, the JEDEC, Pro Electron and '
        'JIS numbering schemes, and IEC 61000-4-5 for surge tests.'))
    return out
