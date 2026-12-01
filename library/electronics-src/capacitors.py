import math

from books import AOE, BOGATIN, OTT, sources
from draw import Figure, Plot, arrow, chassis, circle, dot, line, path, rect, terminal, text, two, wire
from page import code_set, eq, fig, link, ol, p, table

NAME = '15-capacitors'
TITLE = 'Capacitors'
LEDE = ('The part found beside every chip and in every power supply, in all its kinds: how capacitors are built, '
        'what ceramic, film, electrolytic and supercapacitors are each good for, the surprises of each, their '
        'behaviour at high frequency, decoupling, energy storage, capacitors across the mains, and how to read '
        'their markings.')

# Greys for the materials in the drawings.
MATERIALS = ('.cp-ceramic{fill:#8c8c8c}.cp-metal{fill:#e6e6e6}.cp-tin{fill:#c4c4c4}.cp-nickel{fill:#6e6e6e}'
             '.cp-copper{fill:#a8a8a8}.cp-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}'
             '.cp-oxide{fill:none;stroke:#0d0d0d;stroke-width:3;stroke-linejoin:round}.cp-foil{fill:#d0d0d0}'
             '.cp-paper{fill:#5e5e5e}.cp-can{fill:#3a3a3a;stroke:#999;stroke-width:1.3}.cp-seal{fill:#161616}'
             '.cp-pad{fill:#9a9a9a}.cp-plane{fill:#b0b0b0}.cp-board{fill:#4e4e4e}.cp-via{fill:#d8d8d8}'
             '.cp-stripe{fill:#d6d6d6}.cp-dark{fill:#111}.cp-alu{fill:#cfcfcf;stroke:#888;stroke-width:1.3}'
             '.t.cp-print{fill:#ececec}.t.cp-ink{fill:#111}'
             '.cp-loop{fill:#fff;fill-opacity:.16;stroke:#fff;stroke-width:2;stroke-dasharray:6 4}')

# The DC bias curve of a 10 µF 6.3 V X5R 0603 part, as in the ceramic program: percent left against volts.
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


BIG, SMALL = (1e-6, 1e-9, 0.010), (10e-9, 1e-9, 0.010)
PARTS = (('100 nF', 100e-9, 0.4e-9, 0.030), ('1 µF', 1e-6, 0.6e-9, 0.010), ('10 µF', 10e-6, 0.8e-9, 0.005),
         ('aluminium', 100e-6, 4.0e-9, 0.150), ('polymer', 100e-6, 2.0e-9, 0.015))


def construction():
    f = Figure(900, 300, 'Inside a multilayer ceramic capacitor and an aluminium electrolytic')
    f.css.append(MATERIALS)
    # The MLCC in section: the end terminations first, then the ceramic over their inner part.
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
    # The aluminium electrolytic: a wound element in a can, sealed with rubber, scored on top to vent.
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
    # Unrolled: the anode foil, etched rough and covered with oxide, the soaked paper, the cathode foil.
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
    panels = (('thin tracks to far vias', 78, 64, 84), ('a via at each pad end', 34, 64, 84),
              ('vias beside the pads', 14, 64, 84), ('the same, planes near the top', 14, 24, 36))
    for k, (title, half, power, ground) in enumerate(panels):
        cx, top = 115 + 222 * k, 84
        rect(f, cx - 104, top, 208, 120, 'cp-board')
        rect(f, cx - 104, top + power, 208, 5, 'cp-plane')
        rect(f, cx - 104, top + ground, 208, 5, 'cp-plane')
        rect(f, cx + half - 4, top + power - 1, 8, 7, 'cp-board')  # the gap round the ground via
        rect(f, cx - half - 3, top - 4, 6, power + 6, 'cp-via')
        rect(f, cx + half - 3, top - 4, 6, ground + 6, 'cp-via')
        path(f, f'M {cx - half} {top - 10} H {cx + half} V {top + ground + 2} H {cx - half} Z', 'cp-loop')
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
    cap, amps, v, drop = [], [], 0.9, 0.0009  # the sag in each 0.05 ms step, with a steady load
    for t, s in sine:
        if s >= v - drop:
            current = max(0.0, 1 + (s - v) / drop)  # the load, plus what recharges the capacitor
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
    # A ceramic chip: no marking and no polarity.
    rect(f, 30, 90, 90, 44, 'cp-ceramic', 3)
    rect(f, 30, 90, 16, 44, 'cp-tin', 3)
    rect(f, 104, 90, 16, 44, 'cp-tin', 3)
    # A moulded tantalum chip: the band is the positive end.
    rect(f, 165, 88, 100, 48, 'cp-body', 3)
    rect(f, 173, 88, 14, 48, 'cp-stripe')
    rect(f, 155, 104, 10, 16, 'cp-tin')
    rect(f, 265, 104, 10, 16, 'cp-tin')
    text(f, 180, 80, '+', 'middle')
    text(f, 225, 117, '107', 'middle', 't s cp-print')
    # An aluminium can from above: the dark segment is the negative side.
    circle(f, 365, 112, 34, 'cp-alu')
    path(f, 'M 345 84.5 A 34 34 0 0 0 345 139.5 Z', 'cp-dark')
    text(f, 325, 116, '−', 'end')
    path(f, 'M 325 158 h 72 l 8 8 v 10 l -8 8 h -72 Z', 'w thin')
    text(f, 413, 178, '+', 'start')
    # A radial can from the side: the stripe of minus signs and the shorter lead are negative.
    rect(f, 480, 60, 70, 110, 'cp-can', 8)
    rect(f, 530, 62, 16, 106, 'cp-stripe')
    for y in (80, 104, 128, 152):
        text(f, 538, y + 4, '−', 'middle', 't s cp-ink')
    line(f, 500, 170, 500, 200)
    line(f, 538, 170, 538, 190)
    text(f, 492, 192, '+', 'end')
    # A disc ceramic with a three-digit code.
    circle(f, 655, 100, 32, 'cp-body')
    text(f, 655, 105, '104', 'middle', 't s cp-print')
    line(f, 643, 130, 643, 196)
    line(f, 667, 130, 667, 196)
    # A boxed film capacitor: value, tolerance and voltage printed.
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


def sections():
    out = [
        ('basics', 'What a capacitor is', [
            p('A capacitor is two conductors kept apart by an insulator, the <em>dielectric</em>. Put a voltage '
              'across it and charge gathers, +Q on one conductor and −Q on the other, in proportion to the voltage. '
              'The ratio is the capacitance, measured in farads: one farad holds one coulomb per volt. Practical '
              'parts run from a fraction of a picofarad to thousands of farads.'),
            eq(r'q = C\,v \qquad i = C\,\frac{dv}{dt} \qquad W = \tfrac{1}{2}\,C\,v^2'),
            p('No current passes through the dielectric, yet current flows in the wires whenever the voltage '
              'changes: charge leaves one plate as much arrives on the other, so a capacitor blocks a steady '
              'voltage and passes changes. The faster the change, the larger the current. The voltage across a '
              'capacitor cannot jump, because that would take an infinite current, and the energy put in is kept '
              'in the electric field between the conductors and given back on discharge, not turned into heat.'),
            p('For two flat plates of area A, a distance d apart, with a dielectric whose relative permittivity '
              'is ε<sub>r</sub>, the capacitance is $C = \\varepsilon_0 \\varepsilon_r A / d$, where ε₀ is '
              '8.854 pF/m. Large values need a large area, a thin gap and a dielectric with a high '
              'permittivity, and every kind of capacitor is a different way of getting those three.'),
            table(['Dielectric', 'ε<sub>r</sub>, roughly', 'Found in'],
                  ['vacuum, air', '1', 'variable and vacuum capacitors'],
                  ['PTFE', '2.1', 'precision and RF capacitors'],
                  ['polypropylene', '2.2', 'film capacitors'],
                  ['polyester (PET)', '3.3', 'film capacitors'],
                  ['FR-4 board laminate', '4.3', 'the capacitance between board planes'],
                  ['mica', '6 to 7', 'silver mica capacitors'],
                  ['aluminium oxide', '9 to 10', 'aluminium electrolytics'],
                  ['tantalum pentoxide', '27', 'tantalum capacitors'],
                  ['class 1 ceramic', '10 to 100 or so', 'C0G multilayer capacitors'],
                  ['class 2 ceramic (barium titanate)', '1000 to 15 000', 'X7R, X5R and Y5V capacitors']),
            p('In parallel, capacitances add, because the charges add at one voltage. In series, the same '
              'charge sits on each, so their reciprocals add, and the smallest takes the largest share of the '
              'voltage. With a steady voltage across a series string the leakage of each part decides the share '
              'instead, which is why stacked capacitors get a balancing resistor across each.'),
            eq(r'C_{par} = C_1 + C_2 + \cdots \qquad \frac{1}{C_{ser}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots '
               r'\qquad V_1 = V\,\frac{C_2}{C_1 + C_2}', 'Series and parallel capacitors',
               'V₁: the share of V across C₁ when two are in series'),
            p('Charging through a resistor, the time constant and the impedance $1/j\\omega C$ are worked through in '
              + link('03-ac', 'capacitors', 'AC circuits') + '. This chapter is about the parts themselves.'),
            code_set('charge', 'Three pairs of plates; the charge and energy in four capacitors; the current to '
                     'swing a load; and two capacitors in parallel and in series.'),
            table(['Job', 'What matters most', 'Usual choice'],
                  ['decoupling beside a chip', 'low inductance, low ESR', 'X7R or X5R multilayer ceramic'],
                  ['bulk storage on a supply', 'capacitance, ripple current, life', 'aluminium electrolytic or polymer'],
                  ['coupling a signal, blocking DC', 'stable value, low distortion', 'film, C0G, or electrolytic at low '
                   'frequency'],
                  ['timing, filters, oscillators', 'stable value with temperature and time', 'C0G or polypropylene'],
                  ['snubbers and pulses', 'pulse current, dV/dt', 'polypropylene film and foil'],
                  ['across the mains', 'safety approval', 'X and Y class parts'],
                  ['hold-up and backup', 'energy', 'electrolytic or supercapacitor'],
                  ['sample and hold, integrators', 'low dielectric absorption', 'polypropylene, PTFE or C0G']),
        ]),
        ('inside', 'How they are built', [
            fig(construction(), 'Left: a multilayer ceramic capacitor in section. Right: an aluminium electrolytic, '
                'its wound element and the layers of the roll.'),
            p('A <em>multilayer ceramic capacitor</em>, or MLCC, is made from thin sheets of ceramic powder in a '
              'binder. Each sheet is printed with an electrode of metal ink, nickel in most modern parts and '
              'palladium-silver in older and some high-reliability ones; the sheets are stacked with the '
              'electrodes offset left and right in turn, pressed, cut into chips and fired at about 1100 to '
              '1300 °C into one solid block. Copper or silver is put on the two ends, then a nickel barrier, then '
              'tin for soldering. Each end joins every other electrode, so n electrodes make n − 1 capacitors in '
              'parallel.'),
            eq(r'C = \varepsilon_0\,\varepsilon_r\,\frac{A\,(n - 1)}{d}', 'Multilayer capacitance',
               'A: the overlap of neighbouring electrodes; d: the thickness of one dielectric layer'),
            p('The large values come from many very thin layers: a 10 µF part in an 0603 body has hundreds of '
              'layers each about a micrometre thick. The voltage rating sets how thin a layer may be, so high '
              'capacitance and high voltage pull against each other in a given size, and a thin layer at its '
              'rating carries several volts per micrometre, a strong field. That field is what makes the high-'
              'permittivity ceramics lose value under DC, as the next sections show.'),
            p('<em>Film capacitors</em> wind or stack a plastic film between two electrodes. In film-and-foil '
              'parts the electrodes are separate metal foils, which carry large pulse currents. In metallised '
              'film parts the electrode is metal evaporated onto the film, only tens of nanometres thick, which '
              'makes them smaller and <em>self-healing</em>: a breakdown through a weak spot vaporises the thin '
              'metal around it and isolates it, costing a tiny piece of capacitance instead of a short. Their '
              'ends are sprayed with metal so every turn of the electrode joins the lead, which keeps the '
              'inductance low. On leaded film capacitors a band or dot often marks the lead joined to the '
              'outermost foil: connect that end to ground or the quieter side, so the outer foil shields the '
              'rest.'),
            p('An <em>aluminium electrolytic</em> starts from a foil of very pure aluminium, etched until its '
              'surface is tens of times its flat area. An oxide layer is grown on it electrochemically, '
              '<em>formed</em>, at a voltage above the part\'s rating; the oxide is the dielectric, and its '
              'thickness grows with the forming voltage, about 1.4 nm per volt. The other electrode is a liquid '
              'electrolyte soaked into a paper separator, reached through a second, cathode foil. The roll goes '
              'into a can, sealed with rubber, whose top is scored to split open safely if gas builds up '
              'inside.'),
            eq(r'd \approx 1.4\,\mathrm{nm/V} \times V_f \qquad C = \varepsilon_0\,\varepsilon_r\,\frac{A_{etched}}{d}',
               'Anodic oxide', 'V_f: the forming voltage; A_etched: the true area of the etched foil'),
            p('Low-voltage foils can be etched finer, and their oxide is thinner, so capacitance per volume falls '
              'steeply with the voltage rating. A <em>tantalum</em> capacitor uses a sintered pellet of tantalum '
              'powder, a sponge of enormous area, with tantalum pentoxide grown on it and either manganese '
              'dioxide or a conductive polymer filling the pores as the cathode, then graphite, silver and a '
              'moulded case. <em>Polymer aluminium</em> parts replace the liquid with a conductive polymer, and '
              '<em>hybrids</em> add a little liquid to a polymer part so the oxide can repair itself.'),
            p('A <em>supercapacitor</em>, or electric double-layer capacitor, has no dielectric layer in the usual '
              'sense. Two electrodes of activated carbon, with a surface of a thousand square metres or more per '
              'gram, sit in an electrolyte; charge is held in a layer of ions a few nanometres from the carbon '
              'surface. The tiny gap and huge area give farads in a small can, but the electrolyte breaks down '
              'above about 2.5 to 3 V, so one cell is a low-voltage part.'),
            code_set('mlcc', 'How many layers three ceramic parts need, the stack height and the field in each '
                     'layer at the rated voltage; then aluminium oxide for four forming voltages.'),
        ]),
        ('kinds', 'The kinds and where each belongs', [
            table(['Kind', 'Values', 'Voltage', 'Strengths', 'Weaknesses', 'Used for'],
                  ['C0G (NP0) ceramic', '0.1 pF to about 0.1 µF', '6.3 V to kV', 'stable, low loss, no ageing or '
                   'bias effect', 'small values', 'timing, filters, RF, oscillators'],
                  ['X7R, X5R ceramic', '100 pF to 100 µF and more', '4 V to kV', 'small, cheap, low ESR and ESL',
                   'value falls with bias, temperature and time; cracks; sings', 'decoupling, bulk on small supplies'],
                  ['Y5V, Z5U ceramic', 'to tens of µF', 'low', 'smallest', 'value swings by tens of percent',
                   'non-critical bypass, now rarely'],
                  ['polypropylene film', '100 pF to tens of µF', '63 V to kV', 'very low loss and absorption, pulse '
                   'strength', 'large', 'audio, snubbers, resonant converters, mains'],
                  ['polyester film', '1 nF to 10 µF', '50 V to 630 V', 'small for a film, cheap', 'more loss and '
                   'drift than polypropylene', 'general coupling and filtering'],
                  ['PPS, PEN film', '100 pF to a few µF', '16 V to 250 V', 'surface mount, stable (PPS)', 'cost',
                   'precision filters in SMD'],
                  ['silver mica', '1 pF to 10 nF', 'hundreds of V', 'stable, low loss', 'large, costly',
                   'RF tuned circuits'],
                  ['aluminium electrolytic', '0.1 µF to 1 F', '4 V to 600 V', 'most capacitance per cost',
                   'ESR, wears out, polarised', 'bulk supply storage, reservoirs'],
                  ['aluminium polymer', '1 µF to a few mF', '2 V to about 100 V', 'low ESR, long life', 'leakage, '
                   'voltage range', 'converter inputs and outputs'],
                  ['tantalum, MnO₂', '0.1 µF to 1 mF', '2 V to 50 V', 'compact, stable', 'fails short, can burn; '
                   'surge limits', 'older designs, military'],
                  ['tantalum, polymer', '1 µF to 1 mF', '2 V to 63 V', 'low ESR, benign failure', 'voltage derating, '
                   'cost', 'compact supply filtering'],
                  ['supercapacitor', '0.1 F to 3000 F', '2.5 V to 3 V a cell', 'huge capacitance, endless '
                   'cycles', 'low voltage, ESR, self-discharge', 'hold-up, backup, peak power'],
                  ['silicon (thin film on silicon)', '1 pF to a few µF', 'low', 'very stable, thin, low ESL',
                   'cost', 'RF, optical modules, inside packages'], wide=True),
            p('The rough rule: ceramic for anything small and fast, film where the value must be exact and the '
              'loss low, electrolytic where many microfarads are needed cheaply, and supercapacitors where energy '
              'matters more than voltage. No single kind is good across the whole frequency range, which is why '
              'supplies pair a large electrolytic with small ceramics beside the load.'),
        ]),
        ('ceramic', 'Ceramic capacitors and their surprises', [
            p('Ceramic dielectrics fall into two classes. <em>Class 1</em> ceramics are paraelectric: their '
              'permittivity is modest and changes in a straight line with temperature, by a stated amount. Their '
              'EIA code is a letter for the coefficient, a digit for its multiplier and a letter for the '
              'tolerance: C0G is 0 ± 30 ppm/°C, the steadiest and the commonest; U2J is −750 ± 120 ppm/°C, for '
              'compensating a circuit that drifts the other way. Class 1 parts do not age, keep their value '
              'under DC and lose almost nothing per cycle.'),
            p('<em>Class 2</em> ceramics are ferroelectric, mostly barium titanate, whose permittivity is in the '
              'thousands. That buys the large values, at the price of a value that moves with temperature, '
              'with the voltage across it and with time. Their EIA code gives the coldest and hottest working '
              'temperatures and how far the value may move between them, relative to its value at 25 °C.'),
            table(['First letter: low end', 'Digit: high end', 'Last letter: change allowed'],
                  ['X: −55 °C', '4: +65 °C, 5: +85 °C', 'P: ±10 %, R: ±15 %'],
                  ['Y: −30 °C', '6: +105 °C, 7: +125 °C', 'S: ±22 %, T: +22/−33 %'],
                  ['Z: +10 °C', '8: +150 °C, 9: +200 °C', 'U: +22/−56 %, V: +22/−82 %']),
            fig(ceramic_curves(), 'Left: the change with temperature, inside each code\'s limits. Right: the value '
                'left under DC bias for two parts of the same nominal 10 µF; C0G stays flat in both.'),
            p('X7R therefore works from −55 to 125 °C within ±15 %, X5R to 85 °C within ±15 %, and Y5V from −30 '
              'to 85 °C anywhere between +22 % and −82 %. The temperature code says nothing about the voltage '
              'effect, which is usually the larger one.'),
            p('<em>DC bias</em>: the permittivity of a ferroelectric ceramic falls as the field across it grows. A '
              'part in a small case with a low voltage rating has the thinnest layers and so the strongest field, '
              'and may keep only a third of its value at its rated voltage. The same nominal value in a larger '
              'case or a higher rating keeps much more. Read the maker\'s bias curve for the exact part; the '
              'rating on the reel tells nothing about it.'),
            p('<em>Ageing</em>: after a class 2 ceramic is heated above its Curie point, about 125 °C, and cools, '
              'its crystal domains slowly settle and its value falls by a fixed share for every tenfold of time. '
              'Soldering resets the clock. Makers state the value at a reference age, often 1000 hours, and give '
              'the rate per decade, typically 1 to 2 % for X7R and several percent for Y5V.'),
            eq(r'C(t) = C_{1\,h}\left(1 - \frac{k}{100}\,\log_{10}\frac{t}{1\,\mathrm{h}}\right)', 'Ceramic ageing',
               'k: the ageing rate in percent per decade of hours since the part was last heated'),
            p('<em>Sound</em>: class 2 ceramics are piezoelectric. A ripple at audio frequencies, from a converter '
              'skipping pulses or from an audio amplifier\'s supply, makes them flex and the board sing; and '
              'vibration makes them generate voltage, so they are microphonic in sensitive circuits. In audio '
              'signal paths use C0G or film; on supplies that sing, use smaller parts, parts with soft '
              'terminations, or a different kind.'),
            p('<em>Cracking</em>: ceramic is brittle, and an MLCC soldered to a board bends with it. Flexing when '
              'the board is broken out of its panel, screwed down, or has a connector pressed in cracks the '
              'ceramic, usually from the edge of a termination inwards. The part may still work, then fail short '
              'months later when damp and voltage find the crack, and a short across a battery can start a fire. '
              'Keep large MLCCs away from board edges, screws and press-fit parts, turn them parallel to any break '
              'line, use flexible-termination parts, or on battery rails use two in series or parts built to fail '
              'open. Thermal shock from a soldering iron cracks them too.'),
            code_set('ceramic', 'The class 2 codes decoded; ageing over 1000 hours and ten years; a 10 µF X5R part '
                     'under three bias voltages; and the worst case adding all of them.'),
        ]),
        ('electrolytic', 'Electrolytic capacitors', [
            p('The oxide of an electrolytic forms only on the anode, so the part is <em>polarised</em>. A reverse '
              'voltage of more than about a volt dissolves the oxide, a large current flows, the part heats, '
              'gas builds up and the vent splits or the can bursts. A non-polar electrolytic has two anode foils; '
              'two equal polarised parts in series, back to back, act as one non-polar part of half the '
              'capacitance and the voltage rating of one.'),
            p('The liquid electrolyte has resistance, so a wet aluminium part has a much larger ESR than a ceramic '
              'or polymer one, and the electrolyte thickens in the cold: ESR may rise ten to a hundred times at '
              '−40 °C. ESR, with the ripple current through it, heats the core.'),
            eq(r'\Delta T = I_{ripple}^2 \times ESR \times \theta', 'Ripple heating',
               'θ: the thermal resistance from the core to the air, in °C/W'),
            p('Ripple current ratings are given at 100 or 120 Hz, the ripple of a full-wave rectifier, and at '
              '100 kHz for switching supplies, with multipliers for other frequencies and temperatures. They '
              'usually allow a core rise of a few degrees.'),
            p('A wet electrolytic <em>wears out</em>: its electrolyte slowly escapes through the seal. Its life is '
              'rated in hours at its maximum temperature, from 1000 to over 10 000 hours at 85, 105 or 125 °C; at '
              'the end of it the capacitance has fallen by 20 to 30 %, the ESR has doubled or tripled, or the '
              'leakage has risen past its limit. The rate of loss roughly doubles for every 10 °C hotter, so a '
              'part run cooler lasts far longer. Polymer parts have no liquid to lose; their life follows a '
              'gentler rule, about ten times longer for every 20 °C cooler.'),
            eq(r'L = L_0 \times 2^{(T_0 - T)/10} \qquad L_{polymer} = L_0 \times 10^{(T_0 - T)/20}',
               'Electrolytic life', 'L₀: the rated life at the rated temperature T₀; T: the core temperature'),
            fig(life_figure(), 'Left: the same 2000 h, 105 °C rating, wet and polymer, against core temperature. '
                'Right: how ESR moves with temperature, relative to 25 °C.'),
            p('Electrolytics leak a small direct current, highest just after voltage is applied and falling over '
              'minutes as the oxide settles. A common specification is the larger of 0.01 C V microamps, with C '
              'in microfarads and V in volts, and 3 µA, after a few minutes. After long storage without voltage '
              'the oxide weakens and the first leakage is high; old parts are <em>reformed</em> by bringing them '
              'up slowly through a resistor.'),
            eq(r'I_{leak} \le \max(0.01\,C\,V,\ 3)\ \mu\mathrm{A}', 'Electrolytic leakage',
               'C in µF, V in volts: a typical limit after a few minutes at rated voltage'),
            p('Wet aluminium parts gain nothing from running far below their rating: 80 to 90 % of it is a sensible '
              'working voltage. <em>Solid tantalum</em> with manganese dioxide is different: it is more reliable '
              'the further it is derated, to 70 % or less, and to half its rating on low-impedance supply rails, '
              'because a surge of current through a weak spot heats it and the manganese dioxide gives up oxygen. '
              'It then fails short and can burn. Limit the surge at switch-on, or use polymer tantalum, which '
              'fails more gently and needs only a 10 to 20 % margin.'),
            table(['Kind', 'Wear-out', 'Overstress'],
                  ['wet aluminium', 'capacitance falls, ESR rises, as it dries', 'vents; reverse voltage or '
                   'overheating can burst it'],
                  ['aluminium polymer', 'very slow; leakage may rise', 'short, then often opens'],
                  ['tantalum, MnO₂', 'stable', 'short circuit, may ignite'],
                  ['tantalum, polymer', 'stable', 'short, usually without flame']),
            code_set('lifetime', 'Wet and polymer lives against core temperature; how ripple current eats into '
                     'the life of a part at 65 °C; and the leakage limit for three parts.'),
        ]),
        ('film', 'Film, mica and glass', [
            table(['Film', 'ε<sub>r</sub>', 'Loss, tan δ at 1 kHz', 'Tempco', 'Notes'],
                  ['polypropylene (PP)', '2.2', 'about 0.0002', 'about −200 ppm/°C', 'lowest loss and absorption; '
                   'pulses, audio, AC'],
                  ['polyester (PET)', '3.3', 'about 0.005', 'about +400 ppm/°C', 'compact, cheap, general use'],
                  ['polyphenylene sulfide (PPS)', '3.0', 'about 0.0015', 'very small', 'stable; survives reflow'],
                  ['polyethylene naphthalate (PEN)', '3.0', 'about 0.004', 'about +200 ppm/°C', 'SMD, hotter than PET'],
                  ['polystyrene, polycarbonate', '2.5, 2.8', 'very low', 'small', 'excellent, but no longer made '
                   'in quantity']),
            p('Film capacitors are the choice where the value must stay put and the loss must be small. Their '
              'value changes little with voltage and not at all with age, and polypropylene\'s tiny loss lets it '
              'carry large AC currents in snubbers, resonant converters and motor runs. A film part\'s pulse '
              'rating is given as a largest dV/dt; the current $C\\,dV/dt$ has to pass the contacts between the '
              'film\'s metal and the sprayed ends, and film-and-foil parts take the most.'),
            p('<em>Dielectric absorption</em>: discharge a capacitor briefly, open the short, and some voltage '
              'creeps back, as charge soaked into the dielectric returns. It is a small fraction for '
              'polypropylene, polystyrene, PTFE and C0G, more for polyester and X7R, and several percent for '
              'electrolytics. It spoils sample-and-hold circuits, integrators and precise timers, so those use '
              'the low-absorption kinds. It also lets a large high-voltage capacitor recharge itself to a '
              'dangerous voltage after being discharged, which is why such parts are stored with their '
              'terminals shorted.'),
            p('<em>Silver mica</em> capacitors are stable, low in loss and good to hundreds of volts, for RF tuned '
              'circuits and precision filters; <em>glass</em> and <em>porcelain</em> capacitors serve the same '
              'role at high power and frequency. Metallised films heal themselves, but each healing removes a '
              'little electrode, and damp corrodes the thin metal: a film capacitor across a damp mains supply '
              'can lose much of its value over years.'),
        ]),
        ('mains', 'Capacitors across the mains', [
            fig(mains_filter(), 'An input filter of the usual shape. The common-mode choke and the Y capacitors '
                'stop noise flowing out on line and neutral together; the X capacitors short noise between them.'),
            p('Capacitors connected to the mains must be <em>safety rated</em> under IEC 60384-14 and the '
              'approvals marked on them. <em>Class X</em> parts go across the line, from line to neutral, where '
              'a failure cannot give anyone a shock but could start a fire; X2 is rated for impulses up to '
              '2.5 kV and is the usual choice in mains equipment, X1 for up to 4 kV. <em>Class Y</em> parts go from '
              'the line to earth or to anything a person may touch, where a short would be dangerous; Y1 is for '
              'double or reinforced insulation and 8 kV impulses, Y2 for basic insulation and 5 kV. Never '
              'substitute an ordinary capacitor of the same value.'),
            p('An X capacitor keeps its charge when the plug is pulled, and the pins of the plug are then live. A '
              'bleeder resistor across it drains the charge. The older IEC 60950-1 asked for a time constant '
              'of one second at most where more than 0.1 µF sits across the line of plug-in equipment; its '
              'successor, IEC 62368-1, limits the voltage left at the pins a short time after unplugging. The '
              'bleeder wastes power all the time it is connected, so use the largest value that meets the rule, '
              'split it into two or more resistors in series for the voltage, or use a discharge chip that '
              'connects a bleeder only when the mains disappears.'),
            eq(r'V(t) = V_0\,e^{-t/RC} \qquad RC \le 1\ \mathrm{s}', 'Bleeder discharge',
               'V₀: the peak mains voltage, 325 V for 230 V mains'),
            p('A Y capacitor passes a small mains current into the earth wire all the time. If the earth is '
              'missing, that current flows through whoever touches the case, so the standards cap it: around '
              '3.5 mA for earthed plug-in equipment, a quarter of a milliamp for double-insulated equipment with '
              'no earth, and far less for medical equipment touching a patient. That limit caps the Y '
              'capacitance at a few nanofarads.'),
            eq(r'I = 2\pi f\,C_Y\,V', 'Earth leakage', 'f: the mains frequency; V: the mains voltage'),
            code_set('mains', 'A 470 nF X2 part with three bleeders against the one-second rule, and the earth '
                     'leakage through three Y2 values at 230 V, 50 Hz.'),
        ]),
        ('frequency', 'ESR, ESL and self-resonance', [
            fig(model(), 'The model, and |Z| against frequency for five parts: three ceramics, and 100 µF as a wet '
                'aluminium electrolytic (wet Al) and as a polymer part. Each dips to its ESR at its own resonance; '
                'above it, all rise together along their inductance.'),
            p('A real capacitor has inductance in series, the ESL, from the current path through its terminations '
              'and electrodes, and resistance in series, the ESR, from its electrodes, contacts and the losses of '
              'its dielectric. A large resistance across it stands for leakage. With frequency the reactance of '
              'the capacitance falls and that of the inductance rises; where they are equal they cancel.'),
            eq(r'Z = ESR + j\left(\omega\,ESL - \frac{1}{\omega C}\right)', 'Capacitor impedance',
               'ω = 2πf; the leakage resistance matters only at very low frequencies'),
            eq(r'f_0 = \frac{1}{2\pi\sqrt{ESL \times C}}', 'Self-resonance',
               '10 nF with 1 nH resonates at 50.3 MHz'),
            p('Below its self-resonant frequency a capacitor behaves as one. At resonance only the ESR is left, '
              'so its impedance there is lower than an ideal capacitor\'s would be. Above it the part is an '
              'inductor, and its value no longer matters: two parts of the same size and mounting have the same '
              'impedance there whatever their capacitance, and the only way to lower it is to lower the '
              'inductance. That is the first rule of decoupling.'),
            p('The inductance belongs to the current loop: the length of the part, its width and how it is '
              'mounted. A <em>reverse-geometry</em> part, such as 0306, carries the current across its short '
              'side and has about half the ESL of the usual shape; <em>interdigitated</em> parts with many '
              'terminals, and <em>three-terminal</em> parts that pass the supply through and offer two paths to '
              'ground, go lower still. A <em>feed-through</em> capacitor, mounted through a metal wall, puts its '
              'capacitance between its lead and its case: there is no lead to ground at all, and the lead\'s own '
              'inductance becomes part of a T-shaped low-pass filter, so it works far into the hundreds of '
              'megahertz.'),
            p('The loss per cycle is the dissipation factor, the ratio of ESR to the capacitor\'s reactance, the '
              'reciprocal of its Q. Datasheets give it at 120 Hz for electrolytics and at 1 kHz for ceramics and '
              'films: about 0.1 % for C0G, a few percent for X7R and X5R, and 0.02 % for polypropylene.'),
            eq(r'\tan\delta = \omega\,C\times ESR = \frac{1}{Q}', 'Dissipation factor',
               'the ratio of energy lost to energy stored, per radian of a cycle'),
            code_set('impedance', 'The resonant frequency and |Z| of six parts across five decades, with whether '
                     'each is still capacitive; and the dissipation factor of two 100 µF parts.'),
        ]),
        ('decoupling', 'Decoupling and bulk capacitance', [
            p('A digital chip draws its current in pulses each time its logic switches, far faster than a '
              'regulator can respond and faster than the supply\'s wiring inductance allows. Capacitors beside '
              'the chip supply those pulses, so the rail stays steady and the fast current flows round a small '
              'loop instead of through the whole board, where it would radiate and disturb other circuits. The '
              'placement on the board is in ' + link('10-pcb', 'decoupling', 'PCB design') + '; here is the '
              'sizing.'),
            p('First, enough charge: a current step ΔI lasting Δt, with the rail allowed to fall by ΔV, needs at '
              'least'),
            eq(r'C \ge \frac{\Delta I\,\Delta t}{\Delta V}', 'Decoupling charge',
               'for one edge, Δt is the switching time; for the bulk, the time the regulator takes to respond'),
            p('1 A for 1 ns with 50 mV allowed needs 20 nF; but holding a chip up for the microseconds a '
              'regulator needs takes hundreds of microfarads. The capacitance between a pair of power and ground '
              'planes is small by comparison, about 100 pF per square inch at a 0.25 mm spacing, enough for well '
              'under a nanosecond: planes help at the highest frequencies but cannot decouple a chip alone.'),
            p('Second, a low enough impedance across the frequencies the chip\'s current contains. The usual '
              'target is the allowed ripple divided by the current step; since about half the energy of an edge '
              'lies below the frequency $1/\\pi t_r$, the target may be relaxed by a factor k of about 2 and '
              'allowed to rise above that frequency. Equal capacitors in parallel multiply the capacitance and '
              'divide the inductance, so the number needed follows from the inductance of each as mounted.'),
            eq(r'Z_t = \frac{k\,\Delta V}{\Delta I} \qquad n \ge \frac{2\,L}{Z_t\,t_r}', 'Target impedance',
               'L: the inductance of one capacitor with its mounting; t_r: the rise time of the logic'),
            p('That works only if the capacitors share the current, which needs equal values, and if each has its '
              'own path to the chip: parts placed in a tight cluster couple magnetically and their inductances no '
              'longer divide.'),
            fig(antiresonance(), 'Left: two branches, each a capacitor with 1 nH and 10 mΩ. Right: 1 µF with 10 nF '
                'against two of 1 µF. The mixed pair dips twice but peaks at 2.4 Ω between.'),
            p('Mixing values, a large capacitor for low frequencies and a small one for high, is common and '
              'risky. Between the two resonances the large part has already turned inductive while the small '
              'one is still capacitive, and an inductor in parallel with a capacitor resonates: the impedance '
              'peaks, sometimes above the impedance of either part alone. The peak falls where the loop through '
              'both branches resonates.'),
            eq(r'f_{ar} = \frac{1}{2\pi\sqrt{(L_1 + L_2)\,\dfrac{C_1 C_2}{C_1 + C_2}}}', 'Anti-resonance',
               'its height is roughly the reactance of either branch there squared, over the sum of their ESRs'),
            p('With several values a decade apart there is a peak between each pair, and a clock harmonic that '
              'lands on one is amplified rather than suppressed. Many capacitors of one value avoid the peaks. '
              'Where values must be mixed, ESR damps the peaks, so a lossy bulk capacitor, or a part with a '
              'controlled ESR, helps; and the impedance should be checked across the band, not just at the '
              'dips.'),
            fig(mounting(), 'Four ways of mounting the same 0402 part, in section; the upper plane is power, the '
                'lower ground. The inductance follows the area enclosed between the part, its vias and the '
                'planes.'),
            p('Above resonance the inductance decides everything, and much of it is not in the part but in its '
              'mounting: the tracks to the vias, the vias, and the depth of the planes. The same part may show '
              'almost 3 nH on thin tracks to distant vias and under 0.5 nH with several vias at its pads. Hence: '
              'the smallest practical case, then the largest value made in that case, since a smaller value '
              'buys nothing at high frequency and loses at low; vias at or beside the pads, or in them; more '
              'than one via per pad on fast parts; and planes close beneath the surface layer.'),
            p('Use at least two capacitors on a small chip, at opposite sides, and one per side on a square '
              'package. Their two loops carry current in opposite senses and cancel each other\'s field, and '
              'between them the ground under the chip stays quiet. Processors and FPGAs need tens to hundreds, '
              'designed from their target impedance.'),
            p('Bulk capacitors, electrolytic or polymer, sit where power enters the board and near each regulator. '
              'Their ESR earns its keep: it damps the resonance of the board\'s capacitance with the inductance '
              'of the supply wiring. An input with only low-loss ceramics, plugged into a live supply through a '
              'long cable, rings and can overshoot to nearly twice the supply voltage; an electrolytic beside '
              'the ceramics damps it. Some older linear regulators need an output capacitor whose ESR lies in a '
              'stated window to be stable; check before fitting a ceramic.'),
            code_set('decoupling', 'Sizing for a 4 A step on a 1.0 V rail; what plane capacitance alone can do; '
                     'and the impedance of 1 µF with 10 nF against two of 1 µF across the band.'),
        ]),
        ('storage', 'Storing energy', [
            fig(reservoir(), 'Top: the rectified input (dotted) and the reservoir voltage. Bottom: the diode '
                'current, which flows only near each peak.'),
            p('After a rectifier, a <em>reservoir</em> capacitor holds the output up between the peaks of the '
              'input, sagging by about $\\Delta V \\approx I / 2fC$ for a full-wave rectifier, as '
              + link('04-semiconductors', 'rectifiers', 'Semiconductors') + ' derives. The diodes refill it only '
              'during the short time the input is above it, so the current comes in tall pulses, and the rms '
              'ripple current in the capacitor is often two or three times the load current: it, not the '
              'capacitance, often decides the part.'),
            p('A capacitor charged to $V_1$ and drawn down to $V_2$ gives up the difference of its energies, and '
              'a load can use only the part above the lowest voltage it works from. Drawn to half its voltage, a '
              'capacitor has given up three quarters of its energy.'),
            eq(r't = \frac{C\,(V_1^2 - V_2^2)}{2P} \qquad t = \frac{C\,(V_1 - V_2)}{I}', 'Hold-up time',
               'for a constant power P, as a switching converter draws; for a constant current I'),
            p('Energy grows with the square of the voltage, which is why mains power supplies keep their bulk '
              'capacitor at the full rectified voltage, around 400 V after power-factor correction: a modest '
              'part then carries the supply through a missing half-cycle or more.'),
            p('<em>Supercapacitors</em> store thousands of times more energy than electrolytics of the same size, '
              'though still far less than batteries; in return they charge and discharge in seconds, deliver '
              'very high peak currents and survive hundreds of thousands of cycles. Each cell stands only 2.5 to '
              '3 V, so higher voltages stack cells in series with balancing, resistors or a balancing circuit '
              'across each, because their capacitance and leakage differ and an unbalanced cell is overcharged. '
              'Their ESR, from milliohms to ohms, drops the voltage at once when a load starts; they discharge '
              'themselves over days to weeks; and they age faster when hot or charged to their limit. Lithium-ion '
              'capacitors, a hybrid, reach about 3.8 V a cell and more energy.'),
            p('A discharged supercapacitor looks like a short circuit to whatever charges it, so limit the '
              'charging current. And treat every large capacitor as live: a high-voltage reservoir can hold a '
              'lethal charge long after the supply is switched off. Discharge it through a resistor of suitable '
              'power, never with a screwdriver, and measure before touching.'),
            code_set('holdup', 'Reservoir ripple for three values; the bulk capacitance to carry 100 W through a '
                     '20 ms gap; a clock kept alive by 0.47 F; and a two-cell supercapacitor stack under load.'),
        ]),
        ('marking', 'Values, codes and polarity', [
            fig(packages(), 'Six common bodies. Note that the band on a tantalum chip marks the positive end, '
                'while every mark on an aluminium electrolytic points to the negative one.'),
            p('Capacitor values follow the E series (' + link('14-resistors', 'values', 'Resistors') + '), mostly '
              'E6 and E12; electrolytics mostly E3 and E6: 10, 22, 47. Small parts carry a three-character code '
              'in picofarads, two figures and a power of ten.'),
            eq(r'C = N \times 10^m\ \mathrm{pF}', 'Capacitor code',
               'N: the first two digits; m: the third, where 9 means × 0.1'),
            p('So 104 is 10 × 10⁴ pF, 100 nF; 472 is 4.7 nF; and 100 is only 10 pF, a classic trap. R marks the '
              'decimal point: 4R7 is 4.7 pF. Larger parts print the value in full, often with the unit as the '
              'decimal point: 4µ7 is 4.7 µF, n47 is 0.47 nF, 2p2 is 2.2 pF. A letter after the code gives the '
              'tolerance; small surface-mount ceramics carry no marking at all, so keep them on their reel.'),
            table(['Letter', 'B', 'C', 'D', 'F', 'G', 'J', 'K', 'M', 'Z'],
                  ['Tolerance', '±0.1 pF', '±0.25 pF', '±0.5 pF', '±1 %', '±2 %', '±5 %', '±10 %', '±20 %',
                   '+80/−20 %']),
            p('The picofarad tolerances are for values below about 10 pF, where a percentage would be too small to '
              'make. Surface-mount electrolytics and tantalums often give the voltage as a digit and a letter:'),
            table(['Code', '0G', '0J', '1A', '1C', '1E', '1V', '1H', '2A', '2E', '2W', '2J'],
                  ['Volts', '4', '6.3', '10', '16', '25', '35', '50', '100', '250', '450', '630']),
            p('Polarity marks differ between kinds. An aluminium electrolytic marks its <em>negative</em> lead: a '
              'stripe of minus signs on the sleeve, the shorter lead on a new radial part, the dark segment on '
              'the top of a surface-mount can, whose plastic base is cut away at the corners on the positive '
              'side. A tantalum chip marks its <em>positive</em> end with a band. A board\'s footprint should '
              'print a + by the positive pad, whatever shading it also uses, because the habits of the two kinds '
              'are opposite and a reversed tantalum fails short.'),
            code_set('marking', 'Thirteen codes decoded, the tolerance letters, the voltage codes, and three full '
                     'markings. In Verilog the decoder is hardware: three ASCII characters in, the value out in '
                     'tenths of a picofarad.'),
        ]),
        ('variable', 'Trimmers and tuning', [
            p('A <em>trimmer</em> capacitor turns a rotor plate over a fixed one, changing their overlap, across a '
              'range of a few picofarads to about a hundred, to set an oscillator\'s frequency or tune an RF '
              'filter once in production. Ceramic and film trimmers are the common kinds; air-spaced ones are '
              'for higher Q. Adjust them with an insulated tool, and connect the rotor, which the tool touches, '
              'to the grounded side so the tool itself does not shift the setting.'),
            p('Variable capacitors with many air-spaced plates tuned the old radios, and vacuum ones still tune '
              'high-power transmitters. Small circuits tune electronically instead: a <em>varactor</em> is a '
              'diode whose reverse-biased junction narrows as the voltage across it falls, so its capacitance '
              'follows the tuning voltage, roughly as $C_0 / (1 + V/\\varphi)^{\\gamma}$ with γ between ⅓ and 2 '
              'depending on the doping. Phones use arrays of small capacitors switched in and out, digitally '
              'tuned capacitors, to match their antennas.'),
        ]),
        ('choosing', 'Choosing a capacitor', [
            ol('<em>The job</em>: decoupling, bulk, timing, coupling, snubbing, safety or storage, which sets the '
               'kind (see the table under "What a capacitor is").',
               '<em>The value you will really have</em>: tolerance, then for class 2 ceramics the DC bias, '
               'temperature and ageing; for electrolytics the loss of value with life and cold.',
               '<em>Voltage</em>: with margin, including surges; derate tantalum hard; never reverse an electrolytic.',
               '<em>Ripple current and temperature</em>: the core rise, and the life this gives at the hottest '
               'the board will run.',
               '<em>Frequency</em>: ESR and ESL, the resonance, and the mounting.',
               '<em>Stability and loss</em>: C0G or film where the value sets a frequency or a gain, or a signal '
               'passes through.',
               '<em>Safety</em>: X and Y classes across the mains; bleeders; discharge of anything large.',
               '<em>Mechanics</em>: board flex near large MLCCs, height, vibration, damp; AEC-Q200 for vehicles.'),
            table(['Failure', 'Usual causes'],
                  ['short in an MLCC', 'a crack from board flex or thermal shock, found later by damp and voltage'],
                  ['electrolytic vented or bulged', 'overheating, too much ripple, reverse or excess voltage'],
                  ['ripple rising on a supply over the years', 'an electrolytic drying out: its value falls and ESR rises'],
                  ['tantalum short or fire', 'a surge at switch-on, too little derating, reverse voltage'],
                  ['film capacitor losing value', 'damp corroding metallised film; repeated self-healing'],
                  ['singing board', 'class 2 ceramics flexing under audio-frequency ripple']),
            p('These figures are typical, not limits. The datasheet of the series in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('basics', (f'{AOE} §1.4.1 (pp. 18–21), equations 1.13 to 1.18 and the note on dielectric constants',
                    f'{BOGATIN} ch. 5, §5.1 (pp. 128–129), §5.3 and §5.4 (pp. 131–135)')),
        ('inside', (f'{AOE} §1.4.1 (pp. 18–21)', f'{OTT} §5.1.1 to §5.1.3 (pp. 196–200)')),
        ('kinds', (f'{OTT} §5.1 and figure 5-3 (pp. 194–196)', f'{AOE} §1.4.1 (pp. 20–21)')),
        ('ceramic', (f'{OTT} §5.1.3 (pp. 198–200)',)),
        ('electrolytic', (f'{OTT} §5.1.1 (pp. 196–197) and table 5-1',)),
        ('film', (f'{OTT} §5.1.2 (pp. 197–198)',)),
        ('frequency', (f'{OTT} §5.1 with figures 5-1 and 5-2 (pp. 194–195), §5.1.4 (pp. 200–202) and §5.1.5 '
                       '(pp. 202–203)',)),
        ('decoupling', (f'{OTT} §11.4.2 to §11.4.5 (pp. 437–447), §11.5 to §11.8 (pp. 455–459)',
                        f'{BOGATIN} ch. 5, §5.5 (pp. 135–138)')),
        ('storage', (f'{AOE} §9.12.3 (pp. 688–689)',)),
    ), (f'{AOE}: §1.4.1, "Capacitors", and §9.12.3, "Energy storage in capacitors".',
        f'{OTT}: ch. 5, "Passive components", and ch. 11, "Digital circuit power distribution".',
        f'{BOGATIN}: ch. 5, "The physical basis of capacitance".'),
        'The sections on markings and on mains capacitors follow the published standards they name (IEC 60062 '
        'for codes, EIA-198 for the ceramic classes, IEC 60384-14 for X and Y classes) and common engineering '
        'practice.'))
    return out
