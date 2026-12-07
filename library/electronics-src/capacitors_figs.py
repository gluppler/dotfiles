"""Figures and geometric helpers for capacitors."""
import math
from draw import Figure, Plot, arrow, chassis, circle, dot, flow, keyframes, line, path, rect, sweep, terminal, text, two, wire


BIG, SMALL = (1e-6, 1e-9, 0.010), (10e-9, 1e-9, 0.010)


MATERIALS = ('.cp-ceramic{fill:#8c8c8c}.cp-metal{fill:#e6e6e6}.cp-tin{fill:#c4c4c4}.cp-nickel{fill:#6e6e6e}'
             '.cp-copper{fill:#a8a8a8}.cp-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}'
             '.cp-oxide{fill:none;stroke:#0d0d0d;stroke-width:3;stroke-linejoin:round}.cp-foil{fill:#d0d0d0}'
             '.cp-paper{fill:#5e5e5e}.cp-can{fill:#3a3a3a;stroke:#999;stroke-width:1.3}.cp-seal{fill:#161616}'
             '.cp-pad{fill:#9a9a9a}.cp-plane{fill:#b0b0b0}.cp-board{fill:#4e4e4e}.cp-via{fill:#d8d8d8}'
             '.cp-stripe{fill:#d6d6d6}.cp-dark{fill:#111}.cp-alu{fill:#cfcfcf;stroke:#888;stroke-width:1.3}'
             '.t.cp-print{fill:#ececec}.t.cp-ink{fill:#111}'
             '.cp-loop{fill:#fff;fill-opacity:.16;stroke:#fff;stroke-width:2;stroke-dasharray:6 4}')


BIAS = ((0.0, 100.0), (1.0, 92.0), (2.0, 78.0), (3.0, 62.0), (4.0, 49.0), (5.0, 39.0), (6.3, 30.0))


def bias(v):
    for (v1, c1), (v2, c2) in zip(BIAS, BIAS[1:]):
        if v <= v2:
            return c1 + (c2 - c1) * (v - v1) / (v2 - v1)
    return BIAS[-1][1]


def x7r(t):
    return 0.15 - 0.0015 * (t - 35) ** 2


def x5r(t):
    return 0.25 - 0.0025 * (t - 15) ** 2


def y5v(t):
    def g(u):
        return 0.15 + 0.85 * math.exp(-((u - 10) / 36) ** 2)
    return (g(t) / g(25) - 1) * 100


def pair(fq, a, b):
    """|Z| and Z of two branches, each C, L and R in series, in parallel."""
    w = 2 * math.pi * fq
    za = complex(a[2], w * a[1] - 1 / (w * a[0]))
    zb = complex(b[2], w * b[1] - 1 / (w * b[0]))
    return za * zb / (za + zb)


PARTS = (('100 nF', 100e-9, 0.4e-9, 0.030), ('1 µF', 1e-6, 0.6e-9, 0.010), ('10 µF', 10e-6, 0.8e-9, 0.005),
         ('aluminium', 100e-6, 4.0e-9, 0.150), ('polymer', 100e-6, 2.0e-9, 0.015))


def construction():
    f = Figure(900, 300, 'Inside a multilayer ceramic capacitor and an aluminium electrolytic')
    f.css.append(MATERIALS)
    for x0 in (30, 352):
        rect(f, x0, 78, 48, 144, 'cp-tin', 6)
        rect(f, x0 + 4, 82, 40, 136, 'cp-nickel', 4)
        rect(f, x0 + 8, 86, 32, 128, 'cp-copper', 3)
    rect(f, 62, 90, 306, 120, 'cp-ceramic')
    for i in range(9):
        y = 100 + 12.5 * i
        rect(f, 62 if i % 2 == 0 else 112, y, 256, 3, 'cp-metal')
    labels = ((215, 101, 215, 40, 'electrodes, to each end in turn', 'middle'),
              (215, 207, 215, 262, 'ceramic between them', 'middle'), (50, 150, 30, 262, 'copper', 'start'),
              (32, 80, 22, 40, 'tin', 'start'), (378, 216, 380, 262, 'nickel barrier', 'middle'))
    for x1, y1, x2, y2, words, anchor in labels:
        line(f, x1, y1, x2 + (4 if anchor == 'start' else 0), y2 + (6 if y2 < y1 else -14), 'w thin dim')
        text(f, x2, y2, words, anchor, 't s')
    text(f, 215, 288, 'in section, not to scale', 'middle', 't s')
    rect(f, 450, 52, 130, 188, 'cp-can', 10)
    rect(f, 464, 70, 102, 138, 'cp-paper', 6)
    for i in range(12):
        line(f, 471 + 8 * i, 73, 471 + 8 * i, 205, 'w thin')
    rect(f, 456, 214, 118, 22, 'cp-seal', 4)
    path(f, 'M 485 52 l 15 10 l 15 -10 M 515 52 l 15 10 l 15 -10', 'w thin')
    line(f, 490, 236, 490, 278)
    line(f, 540, 236, 540, 278)
    text(f, 480, 274, '+', 'end')
    text(f, 550, 274, '−', 'start')
    text(f, 515, 40, 'scored to vent', 'middle', 't s')
    text(f, 592, 240, 'rubber seal', 'start', 't s')
    line(f, 566, 120, 620, 116, 'w thin dim dash')
    rect(f, 620, 100, 90, 52, 'cp-paper')
    teeth = ' '.join(f'L {710 - 7.5 * k} {110 if k % 2 else 100}' for k in range(13))
    path(f, f'M 620 72 H 710 V 100 {teeth} L 620 100 Z', 'cp-foil')
    path(f, f'M 710 100 {teeth} L 620 100', 'cp-oxide')
    rect(f, 620, 152, 90, 16, 'cp-foil')
    for y, words in ((88, 'anode foil, etched'), (108, 'oxide: the dielectric'), (132, 'paper and electrolyte'),
                     (164, 'cathode foil')):
        text(f, 720, y, words, 'start', 't s')
    text(f, 665, 60, 'unrolled', 'middle', 't s')
    text(f, 740, 198, 'the liquid is the real cathode;', 'middle', 't s')
    text(f, 740, 214, 'the cathode foil only reaches it', 'middle', 't s')
    return f


def ceramic_curves():
    f = Figure(900, 290, 'How the value of ceramic capacitors moves with temperature and with DC bias')
    plot = Plot(f, 80, 40, 330, 190, (-55, 150), (-90, 30))
    plot.axes('T, °C', 'ΔC / C', [(-55, '−55'), (-30, '−30'), (25, '25'), (85, '85'), (125, '125')],
              [(-80, '−80 %'), (-40, '−40 %'), (0, '0'), (20, '+20 %')], grid=True)
    plot.curve([(-55, 15), (125, 15)], 'w thin dots')
    plot.curve([(-55, -15), (125, -15)], 'w thin dots')
    plot.curve([(-55, 0), (125, 0)], 'w curve')
    plot.curve([(t, x7r(t)) for t in range(-55, 126, 5)], 'w curve')
    plot.curve([(t, x5r(t)) for t in range(-55, 86, 5)], 'w thin')
    plot.curve([(t, y5v(t)) for t in range(-30, 86, 1)], 'w curve')
    text(f, plot.X(125) + 6, plot.Y(0) + 4, 'C0G', 'start', 't s')
    text(f, plot.X(125) + 6, plot.Y(x7r(125)) + 8, 'X7R', 'start', 't s')
    text(f, plot.X(85) - 6, plot.Y(x5r(85)) + 16, 'X5R', 'middle', 't s')
    text(f, plot.X(85) + 6, plot.Y(y5v(85)) + 4, 'Y5V', 'start', 't s')
    text(f, plot.X(-55) + 4, plot.Y(15) - 5, '±15 %', 'start', 't s')
    plot = Plot(f, 540, 40, 320, 190, (0, 16), (0, 110))
    plot.axes('V_{DC}', 'C / C_0', [(0, '0'), (3.3, '3.3'), (6.3, '6.3'), (10, '10'), (16, '16 V')],
              [(0, '0'), (50, '50 %'), (100, '100 %')], grid=True)
    plot.curve([(0, 100), (16, 100)], 'w curve')
    plot.curve([(v / 10, bias(v / 10)) for v in range(64)], 'w curve')
    plot.curve([(v / 4, bias(v / 4 * 0.35)) for v in range(65)], 'w thin')
    plot.mark(3.3, bias(3.3))
    line(f, plot.X(3.3) - 3, plot.Y(bias(3.3)) + 4, plot.X(2.4), plot.Y(26) - 12, 'w thin dim')
    text(f, plot.X(0.3), plot.Y(26), f'{bias(3.3):.0f} % left', 'start', 't s')
    text(f, plot.X(0.3), plot.Y(26) + 14, 'at 3.3 V', 'start', 't s')
    text(f, plot.X(16) - 4, plot.Y(100) - 6, 'C0G', 'end', 't s')
    text(f, plot.X(6.3) + 6, plot.Y(30) + 4, '10 µF X5R 0603, 6.3 V', 'start', 't s')
    text(f, plot.X(16) - 4, plot.Y(bias(16 * 0.35)) - 58, '10 µF X7R 1206, 16 V', 'end', 't s')
    text(f, 245, 282, 'typical shapes; each series has its own', 'middle', 't s')
    text(f, 700, 282, 'typical; read the maker\'s curve for the part', 'middle', 't s')
    return f


def life_figure():
    f = Figure(900, 290, 'Electrolytic life against core temperature, and ESR against temperature')
    plot = Plot(f, 90, 40, 320, 190, (40, 110), (300, 1e7), ylog=True)
    plot.axes('T_{core}, °C', 'life, hours', [(45, '45'), (65, '65'), (85, '85'), (105, '105')],
              [(1e3, '1000'), (1e4, '10⁴'), (1e5, '10⁵'), (1e6, '10⁶'), (1e7, '10⁷')], grid=True)
    for hours, words in ((8766, '1 year'), (87660, '10 years')):
        plot.curve([(40, hours), (110, hours)], 'w thin dots')
        text(f, plot.X(108), plot.Y(hours) - 5, words, 'end', 't s')
    plot.curve(lambda t: 2000 * 2 ** ((105 - t) / 10), 'w curve')
    plot.curve(lambda t: 2000 * 10 ** ((105 - t) / 20), 'w curve')
    plot.mark(105, 2000, 'rated 2000 h at 105 °C', 'end', -8, 18)
    text(f, plot.X(42), plot.Y(3000), 'wet, ×2 per 10 °C', 'start', 't s')
    text(f, plot.X(70), plot.Y(1e6), 'polymer, ×10 per 20 °C', 'start', 't s')
    plot = Plot(f, 560, 40, 280, 190, (-40, 105), (0.3, 30), ylog=True)
    plot.axes('T, °C', 'ESR / ESR_{25}', [(-40, '−40'), (0, '0'), (25, '25'), (65, '65'), (105, '105')],
              [(0.3, '0.3'), (1, '1'), (3, '3'), (10, '10'), (30, '30')], grid=True)

    def wet(t):
        return 10 ** ((25 - t) / 65) if t < 25 else 1 - 0.5 * (t - 25) / 80

    def polymer(t):
        return 1 + 0.15 * (25 - t) / 65 if t < 25 else 1 - 0.1 * (t - 25) / 80
    plot.curve(wet, 'w curve')
    plot.curve(polymer, 'w curve')
    text(f, plot.X(0), plot.Y(12), 'wet: ten times at −40 °C', 'start', 't s')
    text(f, plot.X(35), plot.Y(1.0) - 14, 'polymer: nearly flat', 'start', 't s')
    return f


def model():
    f = Figure(900, 290, 'The model of a real capacitor and the impedance of five parts against frequency')
    terminal(f, 30, 110)
    two(f, 'L', (30, 110), (110, 110), label='ESL')
    two(f, 'R', (110, 110), (190, 110), label='ESR')
    two(f, 'C', (190, 110), (250, 110), label='C')
    wire(f, (250, 110), (300, 110))
    terminal(f, 300, 110)
    wire(f, (190, 110), (190, 170))
    wire(f, (250, 110), (250, 170))
    two(f, 'R', (190, 170), (250, 170), label='R_{leak}', side=-1)
    dot(f, 190, 110)
    dot(f, 250, 110)
    for y, words in ((236, 'ESL: terminations, shape, mounting'), (252, 'ESR: electrodes, contacts, dielectric loss'),
                     (268, 'R_{leak}: leakage through the dielectric')):
        text(f, 165, y, words, 'middle', 't s')
    plot = Plot(f, 410, 30, 430, 210, (1e4, 1e9), (1e-3, 1e3), xlog=True, ylog=True)
    plot.axes('f', '|Z|, Ω', [(1e4, '10 kHz'), (1e5, '100 k'), (1e6, '1 M'), (1e7, '10 M'), (1e8, '100 M'),
                             (1e9, '1 GHz')], [(1e-3, '1 m'), (1e-2, '10 m'), (0.1, '0.1'), (1, '1'), (10, '10'),
                                              (100, '100'), (1e3, '1 k')], grid=True)
    spots = {'100 nF': (0, 16), '1 µF': (0, 16), '10 µF': (-4, 15), 'polymer': (-10, 15)}
    for name, c, esl, esr in PARTS:
        def z(fq, c=c, esl=esl, esr=esr):
            w = 2 * math.pi * fq
            return math.hypot(esr, w * esl - 1 / (w * c))
        plot.curve(z, 'w curve' if name in ('1 µF', 'aluminium') else 'w thin')
        if name in spots:
            f0 = 1 / (2 * math.pi * math.sqrt(esl * c))
            dx, dy = spots[name]
            text(f, plot.X(f0) + dx, plot.Y(esr) + dy, name, 'end' if dx < 0 else 'middle', 't s')
    text(f, plot.X(4e5), plot.Y(0.05), 'wet Al', 'start', 't s')
    return f


def antiresonance():
    f = Figure(900, 290, 'Two different capacitors in parallel, and the impedance peak between their resonances')
    wire(f, (40, 50), (260, 50))
    wire(f, (40, 230), (260, 230))
    text(f, 40, 40, 'supply', 'start', 't s')
    text(f, 40, 252, 'ground', 'start', 't s')
    for x, value, side in ((100, '1 µF', -1), (200, '10 nF', 1)):
        two(f, 'L', (x, 50), (x, 130), label='1 nH', side=side)
        two(f, 'C', (x, 130), (x, 190), label=value, side=side)
        wire(f, (x, 190), (x, 230))
        dot(f, x, 50)
        dot(f, x, 230)
    path(f, 'M 126 92 C 150 70 160 70 174 92 M 174 188 C 160 210 150 210 126 188', 'w thin dash')
    flow(f, [(100, 92), (126, 92), (155, 76), (174, 92), (200, 92)], 0.9)
    flow(f, [(200, 188), (174, 188), (155, 204), (126, 188), (100, 188)], 0.9)
    arrow(f, 172, 89, 175, 94, 'w thin', 6)
    arrow(f, 128, 191, 125, 186, 'w thin', 6)
    text(f, 150, 274, 'at the peak, current circulates', 'middle', 't s')
    plot = Plot(f, 380, 30, 460, 210, (1e6, 1e9), (1e-3, 10), xlog=True, ylog=True)
    plot.axes('f', '|Z|, Ω', [(1e6, '1 MHz'), (1e7, '10 M'), (1e8, '100 M'), (1e9, '1 GHz')],
              [(1e-3, '1 m'), (1e-2, '10 m'), (0.1, '0.1'), (1, '1'), (10, '10')], grid=True)
    plot.curve(lambda fq: abs(pair(fq, BIG, BIG)), 'w thin dash')
    data = [(10 ** (6 + 3 * k / 900), abs(pair(10 ** (6 + 3 * k / 900), BIG, SMALL))) for k in range(901)]
    plot.curve(data, 'w curve')
    peak = 1 / (2 * math.pi * math.sqrt(2e-9 * 1e-6 * 10e-9 / (1e-6 + 10e-9)))
    plot.mark(peak, abs(pair(peak, BIG, SMALL)), 'peak: 2.4 Ω at 35.8 MHz', 'start', 8, 4)
    text(f, plot.X(5.03e6), plot.Y(0.01) + 18, '1 µF resonates', 'middle', 't s')
    text(f, plot.X(50.3e6), plot.Y(0.0098) + 18, '10 nF resonates', 'middle', 't s')
    text(f, plot.X(1.1e6), plot.Y(0.6), 'dashed: two of 1 µF', 'start', 't s')
    return f


def mounting():
    f = Figure(900, 270, 'The loop a decoupling capacitor closes through its vias to the planes, in section')
    f.css.append(MATERIALS)
    loop_cls = keyframes(f, 'loop', [(0, 'stroke-dashoffset:0'), (100, 'stroke-dashoffset:-20')], 1.1)
    panels = (('thin tracks to far vias', 78, 64, 84), ('a via at each pad end', 34, 64, 84),
              ('vias beside the pads', 14, 64, 84), ('the same, planes near the top', 14, 24, 36))
    for k, (title, half, power, ground) in enumerate(panels):
        cx, top = 115 + 222 * k, 84
        rect(f, cx - 104, top, 208, 120, 'cp-board')
        rect(f, cx - 104, top + power, 208, 5, 'cp-plane')
        rect(f, cx - 104, top + ground, 208, 5, 'cp-plane')
        rect(f, cx + half - 4, top + power - 1, 8, 7, 'cp-board')
        rect(f, cx - half - 3, top - 4, 6, power + 6, 'cp-via')
        rect(f, cx + half - 3, top - 4, 6, ground + 6, 'cp-via')
        path(f, f'M {cx - half} {top - 10} H {cx + half} V {top + ground + 2} H {cx - half} Z', f'cp-loop {loop_cls}')
        if half > 30:
            rect(f, cx - half - 3, top - 4, half - 13, 4, 'cp-pad')
            rect(f, cx + 16, top - 4, half - 13, 4, 'cp-pad')
        rect(f, cx - 22, top - 4, 12, 4, 'cp-pad')
        rect(f, cx + 10, top - 4, 12, 4, 'cp-pad')
        rect(f, cx - 20, top - 16, 40, 12, 'cp-ceramic', 2)
        rect(f, cx - 20, top - 16, 7, 12, 'cp-tin', 2)
        rect(f, cx + 13, top - 16, 7, 12, 'cp-tin', 2)
        text(f, cx, 228, title, 'middle', 't s')
    text(f, 450, 36, 'the outlined loop sets the inductance: narrower and shallower is better', 'middle', 't s')
    text(f, 450, 256, 'from left to right the mounted inductance falls several times', 'middle', 't s')
    return f


def mains_filter():
    f = Figure(900, 270, 'A mains input filter: X capacitors across the line, Y capacitors to earth')
    for y, name in ((60, 'L'), (200, 'N')):
        terminal(f, 40, y)
        text(f, 28, y + 4, name, 'end')
    two(f, 'F', (40, 60), (120, 60), label='fuse')
    wire(f, (120, 60), (300, 60))
    wire(f, (40, 200), (300, 200))
    flow(f, [(120, 60), (300, 60)], 1.0)
    flow(f, [(400, 60), (680, 60)], 1.0)
    flow(f, [(680, 200), (400, 200)], 1.0)
    flow(f, [(300, 200), (40, 200)], 1.0)
    two(f, 'C', (180, 60), (180, 200), label='X2', value='470 nF', side=-1)
    two(f, 'R', (230, 60), (230, 200), label='bleeder', value='2 × 1 MΩ', side=1)
    for x in (180, 230):
        dot(f, x, 60)
        dot(f, x, 200)
    two(f, 'Lcore', (300, 60), (400, 60))
    two(f, 'Lcore', (300, 200), (400, 200), label=None)
    dot(f, 318, 44)
    dot(f, 318, 184)
    text(f, 364, 132, 'common-mode', 'middle', 't s')
    text(f, 364, 146, 'choke', 'middle', 't s')
    wire(f, (400, 60), (680, 60))
    wire(f, (400, 200), (680, 200))
    two(f, 'C', (460, 60), (460, 200), label='X2', side=-1)
    two(f, 'C', (560, 60), (560, 130), label='Y2', value='2.2 nF', side=1)
    two(f, 'C', (560, 130), (560, 200), label='Y2', side=1)
    wire(f, (560, 130), (620, 130))
    chassis(f, 620, 130, 12)
    text(f, 640, 156, 'earth', 'start', 't s')
    for x in (460, 560):
        dot(f, x, 60)
        dot(f, x, 200)
    dot(f, 560, 130)
    terminal(f, 680, 60)
    terminal(f, 680, 200)
    text(f, 700, 134, 'to the rectifier', 'start', 't s')
    text(f, 700, 150, 'and converter', 'start', 't s')
    text(f, 450, 250, 'X: line to line, a failure cannot shock anyone. Y: line to earth, must never fail short.',
         'middle', 't s')
    return f


def reservoir():
    f = Figure(900, 330, 'A reservoir capacitor after a full-wave rectifier, and the current through the diodes')
    top = Plot(f, 70, 40, 520, 160, (0, 40), (0, 1.15))
    top.axes('t, ms', 'V', [(0, '0'), (10, '10'), (20, '20'), (30, '30'), (40, '40')], [(0, '0'), (1, 'V_{peak}')])
    sine = [(k / 20, abs(math.sin(2 * math.pi * 50 * k / 20000))) for k in range(801)]
    top.curve(sine, 'w thin dots')
    cap, amps, v, drop = [], [], 0.9, 0.0009
    for t, s in sine:
        if s >= v - drop:
            current = max(0.0, 1 + (s - v) / drop)
            v = s
        else:
            current = 0.0
            v -= drop
        cap.append((t, v))
        amps.append((t, current))
    top.curve(cap, 'w curve')
    low = min(vv for t, vv in cap if 15 < t < 26)
    line(f, top.X(15), top.Y(1), top.X(24), top.Y(1), 'w thin dim')
    line(f, top.X(21), top.Y(low), top.X(24.5), top.Y(low), 'w thin dim')
    arrow(f, top.X(23.2), top.Y(1) - 16, top.X(23.2), top.Y(1), 'w thin', 6)
    arrow(f, top.X(23.2), top.Y(low) + 16, top.X(23.2), top.Y(low), 'w thin', 6)
    text(f, top.X(22.4), top.Y(1) - 8, 'ΔV ≈ I / 2fC', 'end', 't s')
    bottom = Plot(f, 70, 250, 520, 50, (0, 40), (0, 12))
    bottom.axes('t, ms', 'i_{diode}', [(0, ''), (10, ''), (20, ''), (30, ''), (40, '')], [])
    bottom.curve(amps, 'w curve')
    sweep(f, 'sw', top.X(0), top.X(40), 40, 300, 6)
    for y, words in ((70, 'The capacitor holds the output'), (86, 'near the peak and sags while'),
                     (102, 'the load draws on it.'), (140, 'The diodes conduct only while'),
                     (156, 'the input is above it, so the'), (172, 'current comes in tall pulses.'),
                     (208, 'Their rms value, the ripple'), (224, 'current the capacitor carries,'),
                     (240, 'is several times the load.')):
        text(f, 660, y, words, 'start', 't s')
    return f


def packages():
    f = Figure(900, 256, 'Common capacitor bodies and their polarity marks')
    f.css.append(MATERIALS)
    rect(f, 30, 90, 90, 44, 'cp-ceramic', 3)
    rect(f, 30, 90, 16, 44, 'cp-tin', 3)
    rect(f, 104, 90, 16, 44, 'cp-tin', 3)
    rect(f, 165, 88, 100, 48, 'cp-body', 3)
    rect(f, 173, 88, 14, 48, 'cp-stripe')
    rect(f, 155, 104, 10, 16, 'cp-tin')
    rect(f, 265, 104, 10, 16, 'cp-tin')
    text(f, 180, 80, '+', 'middle')
    text(f, 225, 117, '107', 'middle', 't s cp-print')
    circle(f, 365, 112, 34, 'cp-alu')
    path(f, 'M 345 84.5 A 34 34 0 0 0 345 139.5 Z', 'cp-dark')
    text(f, 325, 116, '−', 'end')
    path(f, 'M 325 158 h 72 l 8 8 v 10 l -8 8 h -72 Z', 'w thin')
    text(f, 413, 178, '+', 'start')
    rect(f, 480, 60, 70, 110, 'cp-can', 8)
    rect(f, 530, 62, 16, 106, 'cp-stripe')
    for y in (80, 104, 128, 152):
        text(f, 538, y + 4, '−', 'middle', 't s cp-ink')
    line(f, 500, 170, 500, 200)
    line(f, 538, 170, 538, 190)
    text(f, 492, 192, '+', 'end')
    circle(f, 655, 100, 32, 'cp-body')
    text(f, 655, 105, '104', 'middle', 't s cp-print')
    line(f, 643, 130, 643, 196)
    line(f, 667, 130, 667, 196)
    rect(f, 740, 70, 120, 70, 'cp-body', 4)
    text(f, 800, 98, '473J', 'middle', 't s cp-print')
    text(f, 800, 118, '250 V', 'middle', 't s cp-print')
    line(f, 770, 140, 770, 196)
    line(f, 830, 140, 830, 196)
    for x, lines in ((75, ('ceramic chip:', 'unmarked, either', 'way round')),
                     (215, ('tantalum chip:', 'the band is +')),
                     (365, ('aluminium can:', 'dark segment −,', 'base cut at +')),
                     (515, ('radial can:', 'stripe is −,', 'long lead +')),
                     (655, ('disc ceramic,', 'code 104:', '100 nF')),
                     (800, ('film: 473J is', '47 nF ±5 %,', 'rated 250 V'))):
        for i, words in enumerate(lines):
            text(f, x, 218 + 14 * i, words, 'middle', 't s')
    return f
