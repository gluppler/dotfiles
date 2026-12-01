import math

from books import AOE, BOGATIN, OTT, sources
from draw import Figure, Plot, arrow, circle, current, dimension, dot, head, line, path, rect, terminal, text, \
    transformer, two, wire
from page import code_set, eq, fig, link, ol, p, table

NAME = '16-inductors'
TITLE = 'Inductors, ferrites and transformers'
LEDE = ('The magnetic parts: what inductance is and how a coil stores energy, what a core adds and why it '
        'saturates, the kinds of inductor and how a real one behaves at high frequency, the inductor in a '
        'switching supply, ferrite beads, common-mode chokes, and transformers from the mains to signals, with '
        'their ratings and markings.')

# Greys for the materials in the drawings, fixed so they read the same in both themes.
MATERIALS = ('.in-core{fill:#8c8c8c;fill-rule:evenodd}.in-wind{fill:#c8c8c8;stroke:#666;stroke-width:1}'
             '.in-cu{fill:#d4d4d4}.in-idle{fill:#3c3c3c}.in-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}'
             '.in-light{fill:#dcdcdc;stroke:#888;stroke-width:1.3}.in-pad{fill:#a8a8a8}.t.in-print{fill:#ececec}')

# The three parts of the realcoil program: name, L, DC resistance, capacitance across the winding.
COILS = (('100 nH', 100e-9, 0.08, 0.05e-12), ('10 µH', 10e-6, 0.025, 4e-12), ('1 mH', 1e-3, 2.5, 8e-12))


def zcoil(fq, ell, r, c):
    """|Z| of a coil: L and R in series, C across both."""
    w = 2 * math.pi * fq
    return math.hypot(r, w * ell) / math.hypot(1 - w * w * ell * c, w * r * c)


def bead(fq, amps=0.0):
    """The bead of the bead program: L, R and C in parallel, in series with the conductor's resistance."""
    w = 2 * math.pi * fq
    ell = 1.5e-6 / (1 + amps / 0.3)
    g, b = 1 / 800.0, w * 0.25e-12 - 1 / (w * ell)
    mag = g * g + b * b
    return complex(0.15 + g / mag, -b / mag)


def fields():
    f = Figure(900, 295, 'The field of an open coil spreads out; a closed core keeps it in')
    f.css.append(MATERIALS)
    # The coil in section: current out of the page in the upper row of turns, into it in the lower.
    for y, apex in ((128, 34), (134, 70), (146, 210), (152, 246)):
        path(f, f'M 320 {y} C 410 {y} 410 {apex} 210 {apex} C 10 {apex} 10 {y} 100 {y}', 'w thin dim')
        f.add(head(204, apex, math.pi, 7))
    for y in (128, 134, 140, 146, 152):
        line(f, 100, y, 320, y, 'w thin dim')
    line(f, 28, 140, 100, 140, 'w thin dim')
    line(f, 320, 140, 392, 140, 'w thin dim')
    f.add(head(224, 140, 0, 8))
    for k in range(11):
        x = 110 + 20 * k
        circle(f, x, 112, 6, 'w thin hollow')
        dot(f, x, 112, 1.8)
        circle(f, x, 168, 6, 'w thin hollow')
        path(f, f'M {x - 3.5} 164.5 L {x + 3.5} 171.5 M {x + 3.5} 164.5 L {x - 3.5} 171.5', 'w thin')
    text(f, 210, 282, 'open: the field reaches everything near', 'middle', 't s')
    # A toroid: the winding on one side, the flux going round inside the ring.
    cx, cy = 680, 140
    circle(f, cx, cy, 95, 'in-core')
    circle(f, cx, cy, 55, 'hollow')
    circle(f, cx, cy, 75, 'w thin dash')
    for degrees in (270, 0, 90):
        a = math.radians(degrees)
        f.add(head(cx + 75 * math.cos(a), cy + 75 * math.sin(a), a + math.pi / 2, 8))
    for k in range(9):
        a = math.radians(130 + 12.5 * k)
        line(f, cx + 50 * math.cos(a), cy + 50 * math.sin(a), cx + 100 * math.cos(a), cy + 100 * math.sin(a))
    text(f, cx, 282, 'closed: the field stays in the core', 'middle', 't s')
    return f


def bh():
    f = Figure(900, 300, 'Flux density against field strength in a ferrite core, without a gap and with one')
    bs, h0, hc, gap = 0.35, 116.0, 40.0, 2653.0  # T; A/m; A/m (drawn wide); A/m per tesla for 0.2 mm in 60 mm
    plot = Plot(f, 80, 40, 480, 220, (-1400, 1400), (-0.45, 0.45))
    plot.axes('H, A/m', 'B, T', [(-1000, '−1000'), (-500, '−500'), (0, '0'), (500, '500'), (1000, '1000')],
              [(-0.4, '−0.4'), (-0.2, '−0.2'), (0, '0'), (0.2, '0.2'), (0.4, '0.4')], grid=True)
    for g, cls in ((0.0, 'w curve'), (gap, 'w thin')):
        for sign in (-1, 1):
            pts = [(-1400, -bs)]
            for i in range(201):
                b = bs * (-0.985 + 1.97 * i / 200)
                pts.append((h0 * math.atanh(b / bs) + sign * hc + g * b, b))
            pts.append((1400, bs))
            plot.curve(pts, cls)
    for b in (bs, -bs):
        line(f, plot.X(-1400), plot.Y(b), plot.X(1400), plot.Y(b), 'w thin dash')
    text(f, plot.X(-1370), plot.Y(bs) - 6, 'saturation, about 0.35 T', 'start', 't s')
    text(f, plot.X(-1370), plot.Y(0.16), 'no gap: μ about 2400', 'start', 't s')
    line(f, plot.X(-1370) + 158, plot.Y(0.16) - 4, plot.X(30), plot.Y(0.18), 'w thin dim')
    text(f, plot.X(430), plot.Y(-0.17), 'gap 0.2 mm: μ_{e} about 270', 'start', 't s')
    line(f, plot.X(440), plot.Y(-0.17) - 12, plot.X(245), plot.Y(0.08) + 2, 'w thin dim')
    text(f, 600, 70, 'The same 100 µH on this core:', 'start', 't s')
    for i, row in enumerate((('gap', 'turns', 'saturates at'), ('none', '8', '0.87 A'), ('0.2 mm', '22', '2.85 A'),
                             ('0.5 mm', '33', '4.43 A'), ('1.0 mm', '46', '6.21 A'))):
        y = 96 + 18 * i
        text(f, 600, y, row[0], 'start', 't s')
        text(f, 720, y, row[1], 'end', 't s')
        text(f, 860, y, row[2], 'end', 't s')
    text(f, 600, 206, 'The gap takes the field strength,', 'start', 't s')
    text(f, 600, 222, 'and holds most of the energy.', 'start', 't s')
    text(f, 600, 250, 'Loop width drawn wider than real.', 'start', 't s')
    return f


def cores():
    f = Figure(900, 255, 'Core shapes in section, from open to closed')
    f.css.append(MATERIALS)
    # A drum: a ferrite bobbin with the winding round its post.
    rect(f, 45, 62, 90, 14, 'in-core', 3)
    rect(f, 45, 174, 90, 14, 'in-core', 3)
    rect(f, 75, 76, 30, 98, 'in-core')
    for x0 in (52, 107):
        rect(f, x0, 80, 21, 90, 'in-wind', 2)
    # A toroid, with its winding on the left.
    circle(f, 260, 125, 62, 'in-core')
    circle(f, 260, 125, 34, 'hollow')
    for k in range(10):
        a = math.radians(112 + 15 * k)
        line(f, 260 + 30 * math.cos(a), 125 + 30 * math.sin(a), 260 + 66 * math.cos(a), 125 + 66 * math.sin(a))
    # A pot core: a shell round the winding, a centre post with a small gap.
    def shell(x0, y0, w, h, windows, post, slit):
        d = f'M {x0} {y0} h {w} v {h} h {-w} Z'
        for wx, wy, ww, wh in windows:
            d += f' M {wx} {wy} h {ww} v {wh} h {-ww} Z'
        if slit:
            d += f' M {post[0]} {slit} h {post[1]} v 4 h {-post[1]} Z'
        path(f, d, 'in-core')
    shell(370, 70, 120, 110, ((385, 82, 30, 86), (445, 82, 30, 86)), (415, 30), 123)
    for x0 in (388, 448):
        rect(f, x0, 86, 24, 78, 'in-wind', 2)
    # Two E cores, gapped in the centre leg.
    shell(540, 70, 140, 110, ((556, 84, 36, 82), (628, 84, 36, 82)), (592, 36), 123)
    line(f, 540, 125, 556, 125, 'w thin dim')
    line(f, 664, 125, 680, 125, 'w thin dim')
    for x0 in (559, 631):
        rect(f, x0, 88, 30, 74, 'in-wind', 2)
    # A planar core: a flat E pair, the windings layers of a board.
    shell(715, 97, 150, 56, ((733, 109, 42, 32), (805, 109, 42, 32)), (775, 30), None)
    for x0 in (735, 807):
        for k in range(4):
            rect(f, x0, 112 + 7 * k, 38, 3, 'in-cu')
    for x, a, b in ((90, 'drum or rod', 'open'), (260, 'toroid', 'closed'), (430, 'pot core', 'closed, shields'),
                    (610, 'E cores', 'gap in the centre leg'), (790, 'planar', 'board layers as turns')):
        text(f, x, 222, a, 'middle', 't s')
        text(f, x, 238, b, 'middle', 't s')
    return f


def model():
    f = Figure(900, 290, 'The model of a real inductor and the impedance of three parts against frequency')
    terminal(f, 30, 110)
    wire(f, (30, 110), (60, 110))
    two(f, 'L', (60, 110), (160, 110), label='L')
    two(f, 'R', (160, 110), (260, 110), label='R_w')
    wire(f, (260, 110), (290, 110))
    terminal(f, 290, 110)
    wire(f, (60, 110), (60, 170), (130, 170))
    two(f, 'C', (130, 170), (190, 170), label='C_w', side=-1)
    wire(f, (190, 170), (260, 170), (260, 110))
    dot(f, 60, 110)
    dot(f, 260, 110)
    for y, words in ((236, 'L: the turns and the core'), (252, 'R_w: the wire, rising with frequency'),
                     (268, 'C_w: between turns and layers')):
        text(f, 160, y, words, 'middle', 't s')
    plot = Plot(f, 400, 36, 440, 210, (1e4, 1e10), (1e-2, 1e6), xlog=True, ylog=True)
    plot.axes('f', '|Z|, Ω', [(1e4, '10 kHz'), (1e5, ''), (1e6, '1 M'), (1e7, ''), (1e8, '100 M'), (1e9, ''),
                             (1e10, '10 GHz')],
              [(1e-2, '10 m'), (1, '1'), (100, '100'), (1e4, '10 k'), (1e6, '1 M')], grid=True)
    for name, ell, r, c in COILS:
        data = [(v, zcoil(v, ell, r, c)) for v in (10 ** (4 + 6 * k / 2400) for k in range(2401))]
        plot.curve(data, 'w curve' if name == '10 µH' else 'w thin')
    for name, ell, r, c in COILS:
        text(f, plot.X(1.1e4), plot.Y(zcoil(1.1e4, ell, r, c)) - 13, name, 'start', 't s')
    for words, x in (('1.8 MHz', 1.78e6), ('25 MHz', 25.2e6), ('2.3 GHz', 2.25e9)):
        text(f, plot.X(x), plot.Y(1e6) - 8, words, 'middle', 't s')
    return f


def skin():
    f = Figure(900, 220, 'Where the current flows in a 1 mm copper wire as frequency rises')
    f.css.append(MATERIALS)
    rows = (('10 kHz', 'δ 0.66 mm: all of it', 0.66), ('100 kHz', 'δ 0.21 mm: R ×1.5', 0.2087),
            ('1 MHz', 'δ 66 µm: R ×4.1', 0.0660), ('10 MHz', 'δ 21 µm: R ×12', 0.0209))
    for i, (freq, words, depth) in enumerate(rows):
        x = 120 + 220 * i
        circle(f, x, 92, 60, 'in-cu')
        inner = max(0.5 - depth, 0) / 0.5 * 60
        if inner:
            circle(f, x, 92, inner, 'in-idle')
        circle(f, x, 92, 60, 'w thin')
        text(f, x, 178, freq, 'middle', 't s')
        text(f, x, 194, words, 'middle', 't s')
    return f


def ripple():
    f = Figure(900, 290, 'The current in a buck converter inductor, and how inductance falls with current')
    plot = Plot(f, 70, 40, 330, 200, (0, 6), (0, 4.5))
    plot.axes('t, µs', 'i_L, A', [(k, str(k)) for k in range(7)], [(k, str(k)) for k in range(5)], grid=True)
    di = 0.704
    pts = []
    for k in range(3):
        pts += [(2 * k, 3 - di / 2), (2 * k + 0.55, 3 + di / 2)]
    pts.append((6, 3 - di / 2))
    plot.curve(pts, 'w curve')
    line(f, plot.X(0), plot.Y(3), plot.X(6), plot.Y(3), 'w thin dash')
    line(f, plot.X(0), plot.Y(4), plot.X(6), plot.Y(4), 'w thin dash')
    text(f, plot.X(3), plot.Y(4) - 6, 'I_sat of the part, with margin', 'middle', 't s')
    dimension(f, plot.X(0.55), plot.Y(3 - di / 2), plot.X(0.55), plot.Y(3 + di / 2))
    text(f, plot.X(0.55) + 6, plot.Y(3 + di / 2) - 8, 'peak 3.35 A', 'start', 't s')
    text(f, plot.X(0.25), plot.Y(3 - di / 2) + 16, 'ΔI 0.70 A', 'start', 't s')
    text(f, plot.X(3.4), plot.Y(1.9), 'average: the 3 A load', 'middle', 't s')
    text(f, plot.X(3.4), plot.Y(1.9) + 16, 'on 0.55 µs, off 1.45 µs', 'middle', 't s')
    right = Plot(f, 540, 40, 300, 200, (0, 8), (0, 110))
    right.axes('I, A', 'L, % of rated', [(k, str(k)) for k in range(0, 9, 2)],
               [(k, str(k)) for k in range(0, 101, 20)], grid=True)
    right.curve(lambda i: 100 / (1 + (i / 5.0) ** 10), 'w curve')
    right.curve(lambda i: 100 / (1 + (i / 6.0) ** 2), 'w thin')
    line(f, right.X(0), right.Y(70), right.X(8), right.Y(70), 'w thin dash')
    text(f, right.X(0.2), right.Y(70) + 15, 'I_sat: 30 % down', 'start', 't s')
    right.mark(5.0 * 0.4286 ** 0.1, 70)
    right.mark(6.0 * 0.4286 ** 0.5, 70)
    text(f, right.X(0.3), right.Y(100) - 6, 'ferrite: flat, then a cliff', 'start', 't s')
    text(f, right.X(6.2), right.Y(30), 'powder:', 'start', 't s')
    text(f, right.X(6.2), right.Y(30) + 14, 'gradual', 'start', 't s')
    return f


def bead_curves():
    f = Figure(900, 300, "A ferrite bead's resistance, reactance and impedance against frequency")
    plot = Plot(f, 80, 36, 540, 224, (1e6, 3e9), (-450, 900), xlog=True)
    plot.axes('f', 'Ω', [(1e6, '1 MHz'), (1e7, '10 M'), (1e8, '100 M'), (1e9, '1 GHz')],
              [(v, '−' + str(-v) if v < 0 else str(v)) for v in range(-400, 801, 200)], grid=True)
    span = [10 ** (6 + math.log10(3000) * k / 1200) for k in range(1201)]
    plot.curve([(v, bead(v).real) for v in span], 'w thin')
    plot.curve([(v, bead(v).imag) for v in span], 'w thin dash')
    plot.curve([(v, abs(bead(v, 0.5))) for v in span], 'w thin dots')
    plot.curve([(v, abs(bead(v))) for v in span], 'w curve')
    plot.mark(1e8, abs(bead(1e8)), '648 Ω at 100 MHz', 'end', -8, -8)
    text(f, plot.X(1.5e6), plot.Y(560), 'inductive:', 'start', 't s')
    text(f, plot.X(1.5e6), plot.Y(560) + 15, 'reflects', 'start', 't s')
    text(f, plot.X(4e8), plot.Y(880) + 4, 'resistive: absorbs', 'middle', 't s')
    for i, (cls, words) in enumerate((('w curve', '|Z|'), ('w thin', 'R, resistance'), ('w thin dash', 'X, reactance'),
                                      ('w thin dots', '|Z| with 0.5 A DC'))):
        y = 70 + 24 * i
        line(f, 690, y, 720, y, cls)
        text(f, 728, y + 4, words, 'start', 't s')
    return f


def bead_filter():
    f = Figure(900, 290, 'A bead and a capacitor make a resonant low-pass filter')
    two(f, 'V', (60, 110), (60, 190), label='supply')
    two(f, 'FB', (60, 110), (200, 110), label='bead')
    wire(f, (200, 110), (320, 110))
    two(f, 'C', (240, 110), (240, 190), label='10 µF')
    two(f, 'R', (320, 110), (320, 190), label='load')
    wire(f, (60, 190), (320, 190))
    dot(f, 240, 110)
    dot(f, 240, 190)
    text(f, 190, 236, 'light load: nothing damps it', 'middle', 't s')
    text(f, 190, 252, 'but the bead and the ESR', 'middle', 't s')
    plot = Plot(f, 440, 36, 400, 214, (1e3, 1e8), (-60, 15), xlog=True)
    plot.axes('f', 'gain, dB', [(1e3, '1 kHz'), (1e4, '10 k'), (1e5, '100 k'), (1e6, '1 M'), (1e7, '10 M'),
                                (1e8, '100 M')], [(v, '−' + str(-v) if v < 0 else str(v)) for v in (-60, -40, -20, 0, 10)],
              grid=True)

    def gain(v, extra):
        w = 2 * math.pi * v
        zc = complex(0.010, -1 / (w * 10e-6))
        return 20 * math.log10(abs(zc / (bead(v) + extra + zc)))
    span = [10 ** (3 + 5 * k / 1000) for k in range(1001)]
    plot.curve([(v, gain(v, 0)) for v in span], 'w curve')
    plot.curve([(v, gain(v, 0.61)) for v in span], 'w thin dash')
    plot.mark(41.1e3, gain(41.1e3, 0), '+7.7 dB at 41 kHz', 'start', 10, -4)
    text(f, plot.X(1.3e5), plot.Y(-6), 'dashed: 0.61 Ω added', 'start', 't s')
    return f


def cm_choke():
    f = Figure(900, 260, 'A common-mode choke: the wanted current cancels in the core, common-mode current does not')
    for ox, common in ((20, False), (300, True)):
        cx = ox + 130
        two(f, 'L', (ox + 30, 100), (ox + 230, 100))
        two(f, 'L', (ox + 30, 160), (ox + 230, 160), flip=True)
        line(f, cx - 20, 124, cx + 20, 124, 'w thin')
        line(f, cx - 20, 136, cx + 20, 136, 'w thin')
        dot(f, cx - 26, 90, 2.6)
        dot(f, cx - 26, 170, 2.6)
        current(f, ox + 64, 100, 'r', 'i')
        current(f, ox + 64, 160, 'r' if common else 'l', 'i', side=-1)
        if common:
            arrow(f, cx - 18, 130, cx - 2, 130, 'w thin', 6)
            arrow(f, cx + 2, 130, cx + 18, 130, 'w thin', 6)
        else:
            arrow(f, cx - 18, 130, cx - 3, 130, 'w thin', 6)
            arrow(f, cx + 18, 130, cx + 3, 130, 'w thin', 6)
        words = (('common mode: the fluxes add', 'noise meets (L + M) / 2') if common else
                 ('differential: the fluxes cancel', 'the signal meets 2 (L − M)'))
        text(f, cx, 212, words[0], 'middle', 't s')
        text(f, cx, 228, words[1], 'middle', 't s')
    cm, dm, cw = 1.998e-3, 8e-6, 4e-12
    plot = Plot(f, 640, 36, 200, 180, (1e5, 1e8), (1, 1e6), xlog=True, ylog=True)
    plot.axes('f', '|Z|, Ω', [(1e5, '100 k'), (1e6, '1 M'), (1e7, '10 M'), (1e8, '100 M')],
              [(1, '1'), (100, '100'), (1e4, '10 k'), (1e6, '1 M')], grid=True)
    span = [10 ** (5 + 3 * k / 1200) for k in range(1201)]
    plot.curve([(v, 2 * math.pi * v * cm / abs(1 - (2 * math.pi * v) ** 2 * cm * 2 * cw)) for v in span], 'w curve')
    plot.curve([(v, 2 * math.pi * v * dm) for v in span], 'w thin')
    text(f, plot.X(1.2e5), plot.Y(3e5), 'common', 'start', 't s')
    text(f, plot.X(1.2e5), plot.Y(3e5) + 14, 'mode', 'start', 't s')
    text(f, plot.X(1.2e5), plot.Y(3), 'differential', 'start', 't s')
    return f


def transformer_model():
    f = Figure(900, 255, 'A real transformer: an ideal one with leakage, magnetising inductance, resistance and '
                         'capacitance')
    terminal(f, 40, 100)
    terminal(f, 40, 140)
    two(f, 'R', (40, 100), (130, 100), label='R_p')
    two(f, 'L', (130, 100), (230, 100), label='L_{lp}')
    leads = transformer(f, 470, 120)
    wire(f, (230, 100), leads['P1'])
    wire(f, (40, 140), leads['P2'])
    two(f, 'L', (300, 100), (300, 140), label='L_m', side=-1)
    two(f, 'R', (360, 100), (360, 140), label='R_c', side=1)
    for x in (300, 360):
        dot(f, x, 100)
        dot(f, x, 140)
    wire(f, leads['S1'], (520, 100))
    two(f, 'L', (520, 100), (620, 100), label='L_{ls}')
    two(f, 'R', (620, 100), (710, 100), label='R_s')
    terminal(f, 710, 100)
    wire(f, leads['S2'], (710, 140))
    terminal(f, 710, 140)
    wire(f, (412, 100), (412, 52), (440, 52), cls='w thin dash')
    two(f, 'C', (440, 52), (500, 52), label='C_{ps}')
    wire(f, (500, 52), (510, 52), (510, 100), cls='w thin dash')
    dot(f, 412, 100)
    dot(f, 510, 100)
    text(f, 470, 168, 'ideal, N_p : N_s', 'middle', 't s')
    for y, words in ((204, 'L_{lp}, L_{ls}: leakage, flux that misses the other winding'),
                     (220, 'L_m: magnetising inductance; R_c: core loss'),
                     (236, 'R_p, R_s: the windings; C_{ps}: capacitance between them')):
        text(f, 380, y, words, 'middle', 't s')
    return f


def shield():
    f = Figure(900, 280, "Noise through a transformer's winding capacitance, and a Faraday shield that returns it")
    for ox, shielded in ((0, False), (450, True)):
        leads = transformer(f, ox + 200, 110)
        two(f, 'AC', (ox + 80, 90), (ox + 80, 130), label='V_S', side=-1)
        wire(f, (ox + 80, 90), leads['P1'])
        wire(f, (ox + 80, 130), leads['P2'])
        two(f, 'R', (ox + 320, 90), (ox + 320, 130), label='Z_L')
        wire(f, leads['S1'], (ox + 320, 90))
        wire(f, leads['S2'], (ox + 320, 130))
        wire(f, (ox + 130, 130), (ox + 130, 200))
        wire(f, (ox + 270, 130), (ox + 270, 200))
        two(f, 'AC', (ox + 130, 200), (ox + 270, 200), label='V_G', side=-1)
        for x in (ox + 130, ox + 270):
            dot(f, x, 130)
        text(f, ox + 124, 216, 'A', 'end')
        text(f, ox + 276, 216, 'B', 'start')
        wire(f, (ox + 150, 90), (ox + 150, 48), (ox + 165, 48), cls='w thin dash')
        dot(f, ox + 150, 90)
        if shielded:
            line(f, ox + 206, 80, ox + 206, 142, 'w dash')
            wire(f, (ox + 206, 142), (ox + 206, 172), (ox + 270, 172))
            dot(f, ox + 270, 172)
            two(f, 'C', (ox + 165, 48), (ox + 195, 48), label='C_1')
            wire(f, (ox + 195, 48), (ox + 206, 48), (ox + 206, 80), cls='w thin dash')
            text(f, ox + 214, 60, 'shield', 'start', 't s')
            words = ('the shield, joined to B, takes the', 'current back without passing Z_L')
        else:
            two(f, 'C', (ox + 165, 48), (ox + 235, 48), label='C_{ps}')
            wire(f, (ox + 235, 48), (ox + 250, 48), (ox + 250, 90), cls='w thin dash')
            dot(f, ox + 250, 90)
            words = ('V_G drives a current through', 'C_{ps} and Z_L: noise on the load')
        text(f, ox + 200, 252, words[0], 'middle', 't s')
        text(f, ox + 200, 268, words[1], 'middle', 't s')
    return f


def packages():
    f = Figure(900, 240, 'What the magnetic parts look like')
    f.css.append(MATERIALS)
    # A multilayer chip inductor.
    rect(f, 50, 100, 60, 28, 'in-light', 2)
    rect(f, 50, 100, 12, 28, 'in-pad')
    rect(f, 98, 100, 12, 28, 'in-pad')
    # A wirewound chip: wire turns on a ceramic former.
    rect(f, 180, 96, 80, 36, 'in-light', 2)
    rect(f, 180, 96, 14, 36, 'in-pad')
    rect(f, 246, 96, 14, 36, 'in-pad')
    for k in range(9):
        line(f, 200 + 5.5 * k, 99, 204 + 5.5 * k, 129, 'w thin')
    # A shielded power inductor, marked 4R7.
    rect(f, 335, 74, 80, 80, 'in-body', 8)
    text(f, 375, 119, '4R7', 'middle', 't in-print')
    # A toroid with its leads.
    circle(f, 520, 108, 42, 'in-core')
    circle(f, 520, 108, 18, 'hollow')
    for k in range(12):
        a = math.radians(95 + 14.5 * k)
        line(f, 520 + 15 * math.cos(a), 108 + 15 * math.sin(a), 520 + 46 * math.cos(a), 108 + 46 * math.sin(a), 'w thin')
    line(f, 505, 150, 505, 172)
    line(f, 535, 150, 535, 172)
    # A common-mode choke with four pads.
    rect(f, 630, 82, 80, 60, 'in-body', 4)
    for x0, y0 in ((624, 86), (704, 86), (624, 126), (704, 126)):
        rect(f, x0, y0, 12, 12, 'in-pad')
    # A clamp-on ferrite on a cable.
    line(f, 760, 112, 880, 112, 'w heavy')
    rect(f, 780, 88, 80, 48, 'in-body', 10)
    line(f, 780, 112, 860, 112, 'w thin dim')
    for x, a, b in ((80, 'multilayer chip', 'nH, signal and RF'), (220, 'wirewound chip', 'high Q, RF'),
                    (375, 'shielded power', '4.7 µH, amps'), (520, 'toroid', 'chokes and filters'),
                    (670, 'common-mode choke', 'two windings'), (820, 'clamp-on ferrite', 'round a cable')):
        text(f, x, 204, a, 'middle', 't s')
        text(f, x, 220, b, 'middle', 't s')
    return f


def sections():
    out = [
        ('basics', 'What inductance is', [
            p('A current is always circled by a magnetic field. Inductance measures how much: it is the magnetic '
              'flux that a current threads through its own circuit, per ampere. Its unit, the henry, is one weber '
              'per ampere. Every conductor has some, because every current makes a field; an inductor is a part '
              'shaped to have a lot of it, usually a coil of wire.'),
            p('When the current changes, the flux it makes changes, and a changing flux through a circuit '
              'induces a voltage around that circuit. The induced voltage always pushes against the change: it '
              'opposes a rising current and tries to keep a falling one going. That is why the current through an '
              'inductor cannot jump, why the energy put into the field comes back out, and why stopping an '
              'inductor\'s current suddenly makes a large voltage.'),
            eq(r'L = \frac{N\,\Phi}{I} \qquad v = L\,\frac{di}{dt} \qquad W = \tfrac{1}{2}\,L\,i^2'),
            p('Here Φ is the flux through one turn and N the number of turns. Winding a wire into N turns '
              'multiplies the inductance by about N², not N: each turn\'s field passes through all the turns, so '
              'the flux grows N times, and it is linked N times over. Halve the turns and a quarter of the '
              'inductance remains. For a single layer of turns on a former in air, Wheeler\'s formula gives the '
              'inductance from the coil\'s radius and length.'),
            eq(r'L \approx \frac{0.394\,r^2 N^2}{9\,r + 10\,\ell}\ \mu H', 'Air-core coil',
               'r and ℓ in centimetres; good to about 1 % when the coil is longer than 0.8 r'),
            fig(fields(), 'Left, a coil in section: the current comes out of the page in the upper turns and goes '
                'back in the lower. Inside, the field runs straight along the axis; outside it spreads round in '
                'wide loops through everything nearby. Right, the same winding on a ring of magnetic material: '
                'nearly all the field stays inside the ring.'),
            p('An air coil\'s field spreads into its surroundings and picks up their fields in turn: two such '
              'coils near each other are a weak transformer. A closed core, a ring or a shell, keeps the field '
              'inside it, so the part neither disturbs its neighbours nor listens to them. Open cores such as '
              'rods are the worst: a ferrite rod is exactly what a radio uses as its antenna. Where a part must '
              'be screened as well, copper or aluminium round it stops electric fields and, through the eddy '
              'currents a high-frequency field drives in it, high-frequency magnetic fields; at low frequencies '
              'only a high-permeability metal such as mumetal can steer the field away.'),
            p('Two circuits that share flux have a <em>mutual inductance</em> M: a changing current in one '
              'induces a voltage in the other. The coupling factor k says what share of the flux is common, from '
              '0 for parts far apart to almost 1 for two windings on one closed core. Inductors in series and in '
              'parallel combine like resistors when they are uncoupled, and with M when they are not:'),
            eq(r'M = k\sqrt{L_1 L_2} \qquad L_{ser} = L_1 + L_2 + 2M \qquad L_{par} = \frac{L_1 L_2 - M^2}'
               r'{L_1 + L_2 - 2M}', None, 'M is negative when the two fields oppose'),
            p('The time constant L/R, the flyback diode across a switched coil and the ideal transformer are '
              'worked through in ' + link('03-ac', 'inductors', 'AC circuits') + '. This chapter is about the '
              'parts themselves.'),
            code_set('coil', 'Wheeler\'s formula for five coils; what doubling the turns does; the energy in '
                     'three parts; the voltage from breaking a coil\'s current; and how fast a voltage ramps a '
                     'current.'),
            table(['Job', 'What matters most', 'Usual choice'],
                  ['storing energy in a switching supply', 'saturation current, resistance, core loss',
                   'shielded ferrite or moulded metal-powder power inductor'],
                  ['filtering a supply', 'current, resistance, damping', 'power inductor, or a ferrite bead with a '
                   'lossy capacitor'],
                  ['tuning, matching and oscillators at RF', 'Q, tolerance, self-resonance far above use',
                   'air coil, wirewound or thin-film chip'],
                  ['absorbing high-frequency noise', 'resistance at the noise frequency', 'ferrite bead'],
                  ['noise flowing out on cables', 'common-mode impedance, little effect on the signal',
                   'common-mode choke, clamp-on ferrite'],
                  ['isolating, changing voltage', 'insulation, turns ratio, power', 'transformer'],
                  ['measuring current', 'ratio, bandwidth', 'current transformer']),
        ]),
        ('cores', 'Cores, saturation and gaps', [
            p('A core of magnetic material multiplies the flux a winding makes by its relative permeability '
              'μ<sub>r</sub>, from about ten for iron powder to tens of thousands for some alloys. A core works '
              'like a circuit for flux. The winding\'s ampere-turns NI drive the flux, as a voltage drives a '
              'current; the core opposes it with its <em>reluctance</em>, which grows with the length of the '
              'path ℓ<sub>e</sub> and falls with its area A<sub>e</sub> and its permeability. The inductance is '
              'N² divided by the reluctance, and makers give it for each core as the <em>inductance factor</em> '
              'A<sub>L</sub>, in nanohenries for one turn.'),
            eq(r'R_m = \frac{\ell_e}{\mu_0 \mu_r A_e} \qquad L = \frac{N^2}{R_m} = A_L N^2 \qquad '
               r'B = \frac{L\,I}{N A_e}', 'Magnetic circuit', 'B: the flux density the current I makes in the core'),
            p('The flux density B cannot rise for ever. Every magnetic material <em>saturates</em>: once its '
              'magnetic domains are all lined up, its permeability falls towards that of air. A ferrite saturates '
              'at about 0.3 to 0.5 T, less when hot; iron powder and silicon steel go to 1 to 2 T. In a saturated '
              'core the inductance collapses, so the current, held back until then, rises steeply. In a '
              'switching supply that means a current spike, a hot switch and often a dead one. For an inductor '
              'carrying current, saturation is set by the peak current, the DC plus half the ripple.'),
            fig(bh(), 'B against H for a ferrite core. With no gap (heavy) the core magnetises steeply and '
                'saturates at a few hundred amperes per metre. With a 0.2 mm gap (thin) the loop leans over: the '
                'same flux needs about nine times the field strength, so nine times the ampere-turns. The table '
                'is the core program\'s design of 100 µH on this core.'),
            p('Taking a core round its loop costs energy, because the domains resist turning: the area inside '
              'the B–H loop is the <em>hysteresis loss</em> per cycle and per unit volume. The B left when the '
              'field returns to zero is the remanence, and the field needed to bring B back to zero the '
              'coercivity. Cores are made of soft magnetic materials, whose loops are narrow.'),
            p('A small <em>air gap</em> in the path changes a core completely. Air has a permeability of 1, so a '
              'gap of a fraction of a millimetre can have more reluctance than the whole core. Most of the '
              'ampere-turns then go to driving the flux across the gap, the effective permeability falls, and '
              'the inductance becomes set mainly by the gap, which is stable, rather than by the material, whose '
              'μ<sub>r</sub> varies by ±25 % from part to part and with temperature. A gapped core needs more '
              'turns for the same inductance, but it carries far more current before it saturates, and it stores '
              'far more energy: the energy density in a field is B²/2μ, so at the same B the air holds μ<sub>r</sub> '
              'times as much as the core, and most of the energy sits in the gap. Near the gap the field bulges '
              'out (<em>fringing</em>), heating any winding close to it.'),
            eq(r'\mu_e = \frac{\mu_r}{1 + \mu_r\,\ell_g / \ell_e} \qquad I_{sat} = \frac{B_{sat}\,N A_e}{L} '
               r'\qquad W = \tfrac{1}{2}\,L\,I_{sat}^2', 'Gapped core', 'ℓ_g: the gap; μ_e: the permeability '
               'of the core and gap together'),
            p('Powder cores spread the gap through the whole core: iron, or alloys such as MPP, sendust and '
              'high flux, ground into particles, insulated from each other and pressed. The countless tiny gaps '
              'give a permeability of 10 to 200 and a saturation that comes on gradually rather than all at '
              'once.'),
            p('A core that conducts is itself a shorted turn: the changing flux drives <em>eddy currents</em> '
              'round inside it, which waste power and push the flux out. Silicon steel for mains transformers '
              'is therefore made of thin insulated laminations; powder cores are insulated grain by grain; '
              'ferrites are ceramics with a very high resistivity, which is why they work to megahertz and '
              'beyond. Hysteresis and eddy losses together are the <em>core loss</em>, which makers give as '
              'curves of power per volume against frequency and flux swing, often fitted by the Steinmetz '
              'equation. The B there is the peak of the AC swing, half the peak-to-peak, not the DC flux.'),
            eq(r'P_v = k\,f^{\alpha}\,\hat{B}^{\beta}', 'Core loss',
               'k, α (about 1 to 2) and β (about 2 to 3) fitted to the maker\'s curves for one material'),
            code_set('core', 'A ferrite core with four gaps: the effective permeability, A_L, the turns for 100 '
                     'µH, the saturation current and the energy stored; then core loss at four operating '
                     'points.'),
            table(['Material', 'μ<sub>r</sub>, roughly', 'Saturates at', 'Frequencies', 'Used for'],
                  ['air', '1', 'never', 'any', 'RF coils; anything that must not saturate'],
                  ['silicon steel laminations', 'thousands', '1.5 to 2 T', '50 Hz to a few kHz',
                   'mains transformers and chokes'],
                  ['amorphous and nanocrystalline ribbon', '10 000 to 100 000', '1.2 to 1.6 T', 'to about '
                   '100 kHz', 'common-mode chokes, current sensors, large transformers'],
                  ['iron powder', '10 to 100', 'about 1 to 1.5 T, gradually', 'to tens of MHz',
                   'chokes, RF toroids, low-cost power inductors'],
                  ['MPP, sendust, high flux powder', '14 to 200', '0.7 to 1.5 T, gradually', 'to about 1 MHz',
                   'power inductors carrying DC'],
                  ['manganese–zinc ferrite', '1000 to 15 000', '0.35 to 0.5 T', 'to 1 or 2 MHz',
                   'switching transformers, chokes'],
                  ['nickel–zinc ferrite', '10 to 1500', '0.25 to 0.4 T', '1 MHz to GHz',
                   'beads, RF transformers, suppression'],
                  wide=True),
            fig(cores(), 'Core shapes cut through the middle (grey: core; light: winding). A drum leaves the '
                'field to close through the air; a toroid, a pot core and a pair of E cores give it a path of '
                'core all the way round. The gap of an E pair is ground into its centre leg, under the winding, '
                'where its fringing field does least harm; a planar core uses the copper layers of a board as '
                'its turns.'),
            p('Rods and drums are cheap and easy to wind but leak field. A toroid has almost no leakage and '
              'carries the most for its size, but must be wound through its hole. Pot cores and RM cores '
              'enclose their winding, screening it, and were often adjusted with a threaded slug. E and EI cores '
              'take a winding on a separate bobbin and are the usual choice for transformers; planar E cores '
              'stand only a few millimetres high. Shielded drums put a ferrite sleeve round the drum, and '
              'moulded inductors press the winding into metal powder, which closes the path, keeps them quiet '
              'and makes them saturate softly.'),
        ]),
        ('real', 'The real inductor', [
            p('A real inductor is more than its inductance. Its wire has resistance in series, and its turns, '
              'lying side by side and layer on layer, have capacitance between them, which together act as one '
              'capacitance across the whole winding. With these, the part is a parallel resonant circuit. Below '
              'its <em>self-resonant frequency</em> it behaves as an inductor; at it, the impedance peaks, '
              'limited only by the losses; above it, the capacitance wins and the part behaves as a capacitor. '
              'The quality factor Q, the reactance divided by the resistance at the working frequency, says how '
              'little it loses: a high Q matters in tuned circuits and oscillators, while a filter for noise may '
              'want losses.'),
            eq(r'Z = \frac{R + j\omega L}{1 - \omega^2 L C + j\omega R C} \qquad f_0 = \frac{1}{2\pi\sqrt{L C}} '
               r'\qquad Q = \frac{\omega L}{R}', 'Inductor self-resonance'),
            fig(model(), 'Left, the model. Right, |Z| of the three parts of the realcoil program: each rises with '
                'frequency as an inductor should, peaks at its self-resonance, and then falls as a capacitor. '
                'The peaks are cut off at the top: with only the wire\'s resistance to limit them they reach '
                'megohms, and in a real part core and skin losses keep them lower.'),
            p('The resistance that sets Q is not the DC resistance on the datasheet. At high frequency the '
              'current in a wire crowds into a thin layer at its surface, the <em>skin depth</em> δ, because the '
              'changing field inside the wire induces an opposing voltage there. In copper δ is 66 µm at 1 MHz '
              'and falls as the square root of frequency, so a thick wire is mostly idle copper. The derivation, '
              'and its effect on the loss of lines, is in ' + link('13-transmission-lines', 'losses',
                                                                    'Transmission lines') + '.'),
            eq(r'\delta = \sqrt{\frac{\rho}{\pi f \mu_0 \mu_r}}'),
            fig(skin(), 'Shaded light: the outer skin depth that carries most of the current in a 1 mm copper '
                'wire. At 10 kHz all of it carries current; by 10 MHz only a ring 21 µm deep, and the resistance '
                'is twelve times the DC value.'),
            p('Turns side by side make it worse: the field of each pushes the current in its neighbours to one '
              'side (<em>proximity effect</em>), and in a winding of several layers the inner layers can carry '
              'far more loss than their DC resistance suggests. The cures are wire divided into many fine '
              'insulated strands twisted so that each takes every position in turn (<em>litz wire</em>), copper '
              'foil one skin depth thick, flat wide traces on a board, and fewer layers.'),
            p('Ferromagnetic metals have a much thinner skin: nickel, with μ<sub>r</sub> about 100 and a '
              'higher resistivity, has a skin depth near 13 µm at 1 MHz, so the high-frequency resistance of '
              'leads of Kovar or Alloy 42 is many times that of copper ones. The nickel under the gold on a board '
              'finish hardly matters, though: the current flows on the side of the copper facing its return, '
              'not through the plating on top.'),
            p('Metal near an inductor changes it too. A changing field passing into a nearby plane or case '
              'drives eddy currents in it, whose own field acts like a mirror image of the coil\'s current '
              'flowing the other way: the inductance falls a little and the eddy currents take some loss. A '
              'shielded part keeps its field to itself and hardly cares; an open drum over a plane loses a few '
              'per cent of its inductance and warms the copper.'),
            code_set('realcoil', 'The self-resonance, Q and impedance of three parts across four decades, '
                     'inductive or capacitive; the skin depth in copper from 50 Hz to 100 MHz, and what it does '
                     'to the resistance of a 1 mm wire.'),
        ]),
        ('kinds', 'Kinds of inductor', [
            table(['Kind', 'Values', 'Current', 'Notes'],
                  ['multilayer chip, 0201 to 0805', '1 nH to 10 µH', 'mA to about 1 A', 'cheap and tiny; low Q; '
                   'signal filters, RF'],
                  ['thin-film chip', '0.1 to 100 nH', 'hundreds of mA', 'tolerance to ±0.1 nH; matching at GHz'],
                  ['wirewound ceramic chip', '1 nH to 10 µH', 'to about 1 A', 'highest Q of the chips; tuned '
                   'circuits, matching'],
                  ['air coil, spring wound', '2 to 500 nH', 'amps', 'high Q; tuned by stretching the turns'],
                  ['unshielded drum', '1 µH to 10 mH', 'to several A', 'cheap; leaks field; can be noisy'],
                  ['shielded or semi-shielded drum', '0.1 µH to 1 mH', 'to about 10 A', 'the everyday DC–DC part; '
                   'semi-shielded: a magnetic resin coating'],
                  ['moulded metal powder', '0.1 to 100 µH', 'to 50 A and more', 'soft saturation, quiet, sturdy; '
                   'more core loss at large ripple'],
                  ['flat-wire high-current', '0.1 to 10 µH', '10 to 100 A', 'processor supplies'],
                  ['toroid', 'µH to H', 'to tens of A', 'little leakage; filters, chokes, power factor '
                   'correction'],
                  ['coupled inductors', 'two windings', 'as power parts', 'SEPIC and Ćuk converters, multiphase '
                   'supplies'],
                  ['variable', 'set by a slug', 'small', 'a threaded ferrite slug moves in the former; IF '
                   'transformers, older radios'],
                  ['iron-cored choke', 'mH to H', 'amps', 'mains filters, smoothing in older supplies'],
                  wide=True),
            fig(packages(), 'Six magnetic parts as they come. A chip inductor looks like a chip capacitor or '
                'resistor; only the marking or the reel tells them apart. A shielded power inductor carries a '
                'code for its value, here 4R7 for 4.7 µH.'),
        ]),
        ('power', 'Inductors in switching supplies', [
            p('In a buck converter the inductor sits between the switch and the output. While the switch joins '
              'it to the input its current rises, and while the switch joins it to ground the current falls, so '
              'it carries the load current with a triangle of ripple on top. The converter and its equations '
              'are in ' + link('09-interfaces', 'power', 'Interfaces') + '; here is how to pick the part. The '
              'ripple, peak to peak, is'),
            eq(r'\Delta I_L = \frac{(V_{in} - V_{out})\,D}{f_s\,L} \qquad D = \frac{V_{out}}{V_{in}}'),
            p('Choose L for a ripple of 20 to 40 % of the full load current. More inductance means less ripple, '
              'less ripple current in the capacitors and lower core loss, but a bigger part with more resistance '
              'and a slower response to a step in load. Less inductance means the reverse, and a higher peak. '
              'With the inductance chosen, two currents decide the part: the peak, which must stay below '
              'saturation, and the rms, which heats the winding.'),
            eq(r'L \ge \frac{(V_{in} - V_{out})\,D}{f_s\,r\,I_{out}} \qquad I_{pk} = I_{out} + \frac{\Delta I_L}{2} '
               r'\qquad I_{rms} = \sqrt{I_{out}^2 + \frac{\Delta I_L^2}{12}}', 'Choosing a buck inductor',
               'r: the ripple as a fraction of the load current'),
            fig(ripple(), 'Left, the inductor current of the buck program\'s 3.3 V case: 12 V in, 6.8 µH, '
                '500 kHz. Right, inductance against DC current for two kinds of part of the same rating. A '
                'ferrite drum keeps its inductance and then loses it quickly; a moulded powder part loses it '
                'gradually and gives warning.'),
            p('Datasheets give two current ratings, and they are not the same thing. The <em>saturation '
              'current</em> I<sub>sat</sub> is where the inductance has fallen by a stated amount, 10, 20 or '
              '30 % according to the maker, so compare with care. The <em>rated</em> or <em>heating current</em> '
              'I<sub>rms</sub> is the DC that warms the part by 20 or 40 °C. The peak current in the worst case, '
              'at the highest load, the lowest inductance in tolerance and at the converter\'s current limit, '
              'must stay below I<sub>sat</sub> at the hottest the part will run, since a ferrite saturates '
              'earlier when hot. The rms current must stay below I<sub>rms</sub>, keeping in mind that the '
              'rating covers only the DC copper loss; ripple adds core loss and AC copper loss on top.'),
            p('Some practical points. Shielded parts keep the switching field off nearby traces and cables. '
              'Many inductors mark the start of the winding, the inner end; joining that end to the switch node '
              'leaves the outer turns at the quiet output voltage, where they screen the rest. Windings and '
              'cores can sing at audio frequencies, through magnetostriction or loose turns, when a converter '
              'skips pulses at light load. A boost converter\'s inductor carries the input current, larger than '
              'the output current, and the same rules apply.'),
            p('The program ends by building the inductor current from whole numbers, one clock at a time: '
              '+145 units a clock with the switch on and −55 with it off, for 55 and 145 clocks. The Verilog '
              'version of that part is hardware, a PWM counter driving an accumulator.'),
            code_set('buck', 'Inductor values from the E6 series for three outputs, with ripple, peak, rms and '
                     'winding loss; then the stepped model of one converter, cycle by cycle.'),
        ]),
        ('ferrites', 'Ferrite beads', [
            p('A ferrite is a ceramic: iron oxide fired with oxides of other metals, nickel and zinc or '
              'manganese and zinc in most beads. It is magnetic but a poor conductor, so eddy currents stay '
              'small and its losses come from the material itself, rising with frequency. A bead is a tube of '
              'ferrite on a wire, or a small block with a conductor through it: an inductor of one turn whose '
              'core becomes lossy at high frequency. Below a few megahertz it is a small inductance, perhaps a '
              'microhenry. Higher up its resistance takes over, and a resistance does not reflect noise back to '
              'where it came from but turns it into heat. Different ferrites put that resistive region anywhere '
              'from about 1 MHz to 2 GHz.'),
            eq(r'Z_b(f) = R(f) + jX(f) \qquad |Z_b| = \sqrt{R^2 + X^2}', 'Bead impedance'),
            fig(bead_curves(), 'The bead of the bead program: L, R and C in parallel with the conductor\'s '
                'resistance in series. Below about 80 MHz the reactance is larger and the bead mostly '
                'reflects; above it the resistance is, and the bead absorbs. Its impedance peaks at 800 Ω near '
                '260 MHz, where the reactance passes through zero, and above that the capacitance takes over. Dotted: the impedance with 0.5 A of DC through it.'),
            p('Beads are sold by their impedance at 100 MHz, as in "600 Ω at 100 MHz", with curves of R, X and '
              '|Z| against frequency. The number alone says nothing about how much a bead will help: a bead '
              'adds its impedance to a circuit, so what counts is how it compares with the impedances on either '
              'side. Between a low source impedance and a low load impedance, such as a supply and the '
              'decoupling capacitors of a chip, a few hundred ohms is a great deal. In a 50 Ω system it gives '
              'something under 20 dB, and between high impedances very little.'),
            eq(r'IL = 20\log_{10}\left|\frac{Z_s + Z_b + Z_l}{Z_s + Z_l}\right|', 'Insertion loss',
               'Z_s and Z_l: the source and load impedances on either side of the bead'),
            p('Current through a bead magnetises its ferrite towards saturation, and its impedance falls, often '
              'to half or less at its rated current; the curve at the working current is the one to read. More '
              'impedance comes from a longer bead, or from passing the wire through more than once, since the '
              'impedance grows as the square of the turns, but each turn adds capacitance, so two or three turns '
              'are the most worth taking.'),
            p('Beads go on supply pins to keep a chip\'s high-frequency current off the board\'s supply, in '
              'series with the base or gate of a transistor to stop it oscillating at very high frequencies, '
              'on the leads of a motor with feed-through capacitors, and clamped round cables against noise '
              'flowing out along them. On a signal line a bead also slows the signal\'s edges, so it is used only '
              'where the signal itself lies below the bead\'s resistive region.'),
            p('A bead followed by a capacitor is a low-pass filter with a resonance. At the resonant frequency, '
              'with little resistance in the loop, it does not filter but amplifies: noise near that frequency, '
              'or a load step that excites it, comes out larger than it went in. The cure is damping: a '
              'capacitor with some ESR, such as an electrolytic or polymer part, alongside the ceramic, a small '
              'resistor in series, or a bead whose resistance is high at the resonance.'),
            eq(r'f_0 = \frac{1}{2\pi\sqrt{L C}} \qquad Q = \frac{1}{R}\sqrt{\frac{L}{C}}', 'Filter peaking',
               'R: all the resistance in the loop; Q above 0.5 means a peak'),
            fig(bead_filter(), 'A bead before 10 µF of ceramic, with a light load. The bead\'s 1.5 µH and the '
                'capacitor resonate at 41 kHz, where the bead is all inductance, and there the filter gains '
                '7.7 dB. Adding 0.61 Ω brings Q down to 0.5 and the peak disappears; higher up the bead\'s own '
                'resistance helps the filter along.'),
            code_set('bead', 'R, X and |Z| of a bead from 1 MHz to 1 GHz, with and without DC, and its insertion '
                     'loss in a 50 Ω system and on a supply; then the resonance with a capacitor, and the '
                     'resistance that damps it.'),
        ]),
        ('chokes', 'Common-mode chokes', [
            p('A pair of wires carries two kinds of current. The <em>differential</em> current goes out on one '
              'wire and back on the other: that is the signal, or the supply current. The <em>common-mode</em> '
              'current flows the same way on both, out along the pair and back by some other path, through the '
              'ground or through stray capacitance to the surroundings. It is usually noise, and on a cable it is '
              'the main cause of radiated emissions, because the pair\'s two fields no longer cancel.'),
            p('A common-mode choke winds both wires onto one core in the same sense. The differential current '
              'drives equal and opposite fluxes, which cancel, so the choke barely notices it, and the load '
              'current, however large, does not saturate the core. Common-mode current drives the same flux '
              'in both windings, which add, and meets the full inductance. Using the rules for coupled '
              'inductors: common-mode current, shared by the windings in parallel, meets (L + M)/2, and the '
              'signal, through both in series, meets only 2(L − M), the leakage inductance.'),
            eq(r'Z_{cm} = j\omega\,\frac{L + M}{2} \qquad Z_{dm} = j\omega\,2\,(L - M) \qquad M = k\,L',
               'Common-mode choke', 'L: each winding; k: the coupling between them'),
            fig(cm_choke(), 'Left, the wanted current: out on one wire, back on the other; the fluxes in the core '
                'oppose and cancel. Middle, common-mode current, the same way on both; the fluxes add. Right, '
                'the two impedances of the cmchoke program\'s 2 mH choke. The common-mode impedance peaks at '
                'the self-resonance and falls above it as the winding capacitance takes over.'),
            p('A choke can also break a ground loop at low frequency. With two circuits joined by a pair of '
              'wires and both grounded, a voltage between the grounds drives current round the loop through the '
              'return wire. Wound through a choke, the return wire\'s inductance makes the return current prefer '
              'its own wire, because the coupling makes that path the one of least inductance, and the noise '
              'voltage across the load becomes a low-pass function of frequency. The signal is unaffected as '
              'long as its frequency is above about five times R<sub>c</sub>/L, and the noise is small when '
              'the choke\'s reactance at the noise frequency is much larger than the resistance R<sub>c</sub> of '
              'the return wire:'),
            eq(r'\frac{V_N}{V_G} = \frac{R_c / L}{j\omega + R_c / L} \qquad \omega L \gg R_c'),
            p('Chokes for mains filters wind the two halves on opposite sides of a toroid, which leaves a lot of '
              'leakage. That leakage is useful there: with the X capacitors it filters differential noise as '
              'well, as in the mains filter of ' + link('15-capacitors', 'mains', 'Capacitors') + '. Chokes for '
              'USB, Ethernet, HDMI and CAN are wound with the two wires together, bifilar, for tight coupling '
              'and small leakage, and are specified by their common-mode rejection and by how little they '
              'disturb the differential signal at its data rate. A clamp-on ferrite round a cable is a choke of '
              'one turn; looping the cable through it twice gives four times the impedance. Any imbalance, DC '
              'flowing in only one wire, does magnetise the core and can saturate a small choke.'),
            code_set('cmchoke', 'The common-mode and differential impedance of a 2 mH choke from 150 kHz to '
                     '30 MHz, the attenuation it gives in a conducted-emission test, and why the load current '
                     'cannot saturate it.'),
        ]),
        ('transformers', 'Transformers', [
            p('Two or more windings on one core make a transformer. The ideal one, with all the flux shared, '
              'scales voltage by the turns ratio, current by its inverse, and impedance by its square '
              '(' + link('03-ac', 'inductors', 'AC circuits') + '). It passes only changing voltages, it can '
              'isolate one circuit from another completely, since the windings need share nothing but flux, '
              'and it does both with little loss.'),
            eq(r'\frac{V_s}{V_p} = \frac{N_s}{N_p} = \frac{I_p}{I_s} \qquad Z_{in} = '
               r'\left(\frac{N_p}{N_s}\right)^2 Z_L'),
            p('The flux in the core is set by the voltage across the winding, not by the load: by Faraday\'s '
              'law each turn sees a voltage equal to the rate of change of flux through it. The load current\'s '
              'ampere-turns in the secondary are matched by extra ampere-turns in the primary, and the two '
              'cancel; only the small <em>magnetising current</em>, which flows even with no load, magnetises '
              'the core. So the limit on a transformer\'s core is volts per turn at a given frequency. At 50 Hz '
              'a steel core needs a few turns per volt over a large area; at 100 kHz a small ferrite core '
              'carries volts per turn. Run a 60 Hz design at 50 Hz, or above its rated voltage, and it '
              'saturates.'),
            eq(r'V_{rms} = 4.44\,f\,N A_e \hat{B} \qquad V = 4\,f\,N A_e \hat{B}', 'Transformer volts per turn',
               'the first for a sine of RMS V; the second for a square wave of amplitude V'),
            fig(transformer_model(), 'A real transformer drawn round an ideal one. Leakage inductance is flux '
                'that links one winding but not the other; it sits in series and makes the voltage sag under '
                'load and spike when current is switched off. The magnetising inductance draws a current with '
                'no load at all, and R_c stands for the core loss.'),
            p('The winding resistance makes the output voltage fall with load: a small mains transformer may '
              'give 10 to 20 % more than its rating with no load, and it is rated at full load. The leakage '
              'inductance of a switching transformer stores energy that the secondary never receives; when the '
              'switch opens, that energy appears as a voltage spike which a snubber or clamp must absorb.'),
            p('The capacitance between the windings is the transformer\'s weakness as an isolator. A voltage '
              'between the grounds of the two circuits drives a current through it and through the load, so '
              'part of that voltage appears across the load:'),
            eq(r'V_{noise} = \frac{Z_L}{Z_L + Z_C}\,V_G'),
            fig(shield(), 'Left, two circuits with grounds A and B and a noise voltage V_G between them. V_G '
                'pushes current across the winding capacitance and through Z_L. Right, an electrostatic shield '
                'between the windings, joined to B: the current from the primary reaches the shield and goes '
                'back to B without passing through the load.'),
            p('The fix is an <em>electrostatic</em> or <em>Faraday shield</em>, a layer of copper foil between '
              'the windings, overlapped but insulated where its ends meet so that it does not form a shorted '
              'turn. It does not touch the magnetic coupling. It must go to the far end of the noise source, '
              'point B: joined to A instead, it sits at V<sub>G</sub> and couples the noise to the secondary '
              'through its own capacitance. Placing the transformer near the load keeps that connection short. '
              'Two unshielded transformers in series, with the link between them grounded, do a similar job, '
              'less well.'),
            table(['Kind', 'Core', 'Frequency', 'Notes'],
                  ['mains, EI', 'silicon steel laminations', '50 or 60 Hz', 'cheap; leaks field; often two '
                   'primaries for 115 or 230 V'],
                  ['mains, toroidal', 'wound steel strip', '50 or 60 Hz', 'smaller, quieter, less field; large '
                   'switch-on surge'],
                  ['forward, push-pull, bridge', 'ferrite, ungapped', '20 kHz to 1 MHz', 'passes energy straight '
                   'through; the core needs resetting each cycle'],
                  ['flyback', 'ferrite, gapped', '20 kHz to 1 MHz', 'really coupled inductors: stores energy in '
                   'the gap, then releases it'],
                  ['gate drive and pulse', 'ferrite toroid', 'kHz to MHz', 'isolated switching of MOSFETs and '
                   'IGBTs'],
                  ['audio and line', 'high-permeability alloy', '20 Hz to 20 kHz', 'balanced lines and isolation; '
                   'screened in mumetal'],
                  ['Ethernet magnetics', 'tiny ferrite toroids', '1 to 100 MHz', 'isolation to 1500 V, with a '
                   'choke and centre taps'],
                  ['RF and transmission-line, baluns', 'ferrite or air', 'MHz to GHz', 'windings behave as '
                   'transmission lines'],
                  ['current transformer', 'toroid; the conductor is the primary', '50 Hz to MHz', 'secondary into '
                   'a burden resistor'],
                  wide=True),
            p('A transformer built for low frequencies has the inductance for them but too much leakage and '
              'capacitance for high ones; one built for high frequencies has too few turns for low ones. They are '
              'not interchangeable. Never power an instrument from the mains without an isolating transformer '
              'in its supply: a transformerless circuit sits at mains potential, and a grounded oscilloscope '
              'probe clipped to it is a short circuit.'),
            p('A <em>current transformer</em> threads the conductor to be measured through a toroid: one turn of '
              'primary. Its secondary of N turns delivers the primary current divided by N into a small burden '
              'resistor. The secondary must never be left open while current flows: with no burden the core '
              'saturates and the secondary voltage rises to dangerous levels.'),
            eq(r'I_s = \frac{I_p}{N} \qquad V_{out} = \frac{I_p\,R_b}{N}', 'Current transformer'),
            p('A flyback transformer does not pass energy straight through. With the switch on, the primary '
              'current ramps up and the energy builds in the gap; with it off, the secondary delivers it to the '
              'output. Each cycle hands over ½ L I², so the power it can pass is set by the primary inductance, '
              'the peak current and the switching frequency.'),
            eq(r'W = \tfrac{1}{2}\,L_p\,I_{pk}^2 \qquad P = \tfrac{1}{2}\,L_p\,I_{pk}^2\,f', 'Flyback energy'),
            code_set('transformer', 'A turns ratio and a reflected load; a mains transformer\'s turns from the '
                     'volts-per-turn limit, with regulation; volts per turn on ferrite; a current transformer '
                     'into two burdens; and the power a flyback can pass.'),
        ]),
        ('ratings', 'Datasheets and markings', [
            table(['Parameter', 'What it means'],
                  ['L', 'inductance at a stated test frequency and level, usually 100 kHz or 1 MHz and no DC'],
                  ['tolerance', '±20 or ±30 % for power parts; ±2 to ±5 % or ±0.1 nH for RF parts'],
                  ['DCR', 'DC resistance at 20 °C, typical and maximum; copper rises 0.4 % per °C'],
                  ['I<sub>sat</sub>', 'the DC at which L has fallen by 10, 20 or 30 %, as the maker states'],
                  ['I<sub>rms</sub>, I<sub>r</sub>', 'the DC that heats the part by 20 or 40 °C'],
                  ['SRF', 'self-resonant frequency; use the part well below it'],
                  ['Q', 'at a stated frequency, for RF parts'],
                  ['Z at 100 MHz', 'for beads, with the curve of R, X and |Z|; and the rated current'],
                  ['common-mode Z, leakage', 'for common-mode chokes'],
                  ['turns ratio, L<sub>m</sub>, leakage, hipot', 'for transformers; hipot is the insulation '
                   'test voltage']),
            p('Small inductors are marked like resistors, in microhenries: three figures give two digits and a '
              'power of ten, so 100 is 10 µH and 101 is 100 µH, and R marks the decimal point, so 4R7 is '
              '4.7 µH and R47 is 0.47 µH. Values below 1 µH are often given in nanohenries with N, as in 47N or '
              '2N2. Axial chokes that look like resistors carry colour bands read the same way, in microhenries. '
              'A letter for tolerance follows, J for ±5 %, K for ±10 %, M for ±20 %, as for capacitors in '
              + link('15-capacitors', 'marking', 'Capacitors') + '. Most chip inductors and beads carry no '
              'marking at all.'),
        ]),
        ('choosing', 'Choosing a part', [
            ol('<em>The job</em>: energy storage, filtering, tuning, noise absorption, common-mode suppression '
               'or isolation, which sets the kind.',
               '<em>Inductance</em>: from the ripple, the filter corner or the tuned frequency, with its '
               'tolerance and its fall with DC current.',
               '<em>Currents</em>: the peak below I<sub>sat</sub> at the highest temperature and the current '
               'limit; the rms below the heating rating.',
               '<em>Losses</em>: DCR and AC resistance, core loss from the ripple, and the temperature rise.',
               '<em>Frequency</em>: self-resonance well above use; for beads, the resistive region over the '
               'noise; Q for tuned circuits.',
               '<em>Field</em>: shielded parts near sensitive circuits; closed cores where coupling would hurt.',
               '<em>Safety</em>: insulation, creepage and hipot rating for anything across an isolation '
               'barrier.',
               '<em>Mechanics</em>: height, footprint, weight on the board, and AEC-Q200 for vehicles.'),
            table(['Fault', 'Usual causes'],
                  ['switch current spikes; converter trips its limit', 'inductor saturating: peak too high, part '
                   'too small or too hot'],
                  ['inductor too hot', 'DCR too high for the rms current; large ripple adding core and AC loss'],
                  ['whine at light load', 'magnetostriction or loose turns as the converter skips pulses'],
                  ['a filter makes noise worse at one frequency', 'an undamped LC resonance, bead and '
                   'capacitor'],
                  ['emissions from a cable', 'common-mode current: no choke, or a choke saturated by imbalance'],
                  ['transformer hums and runs hot', 'saturation: low frequency, high voltage, or DC in a '
                   'winding'],
                  ['current transformer damaged', 'its secondary was left open with current flowing'],
                  ['bead does nothing', 'wrong frequency range, high impedances around it, or DC bias']),
            p('These figures are typical, not limits. The datasheet of the series in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('basics', (f'{AOE} §1.5.1 (pp. 28–30)', f'{BOGATIN} ch. 6, §6.1 to §6.5 (pp. 151–160) and §6.14 '
                    '(pp. 189–191)', f'{OTT} §5.2 and figure 5-10 (pp. 202–204)')),
        ('cores', (f'{AOE} §1.5.1 (pp. 28–30)', f'{BOGATIN} §6.17 and §6.18 (pp. 202–205)')),
        ('real', (f'{OTT} §5.2 and figure 5-9 (pp. 202–203)', f'{BOGATIN} §6.16 to §6.18 (pp. 192–205)')),
        ('power', (f'{AOE} §9.6.4 and §9.6.5 (pp. 641–647)',)),
        ('ferrites', (f'{OTT} §5.7 (pp. 225–232)',)),
        ('chokes', (f'{OTT} §3.5 and §3.6 (pp. 147–154)',)),
        ('transformers', (f'{AOE} §1.5.2 (pp. 30–31) and §9.5.2 (p. 632)', f'{OTT} §5.3 and figures 5-11 to '
                          '5-13 (pp. 204–206)')),
    ), (f'{AOE}: §1.5, "Inductors and transformers", §9.5.2, "Transformer", and §9.6, "Switching regulators '
        'and dc–dc converters".',
        f'{OTT}: ch. 3, "Grounding", for the common-mode choke, and ch. 5, "Passive components".',
        f'{BOGATIN}: ch. 6, "The physical basis of inductance".'),
        'The sections on kinds of inductor, datasheets and markings, and choosing follow manufacturers\' '
        'common datasheet practice and IEC 60062 for value codes.'))
    return out
