"""Figures and geometric helpers for inductors."""
import math
from draw import Figure, Plot, arrow, circle, current, dimension, dot, flow, head, keyframes, line, path, rect, sweep, terminal, text, transformer, two, wire


MATERIALS = ('.in-core{fill:#8c8c8c;fill-rule:evenodd}.in-wind{fill:#c8c8c8;stroke:#666;stroke-width:1}'
             '.in-cu{fill:#d4d4d4}.in-idle{fill:#3c3c3c}.in-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}'
             '.in-light{fill:#dcdcdc;stroke:#888;stroke-width:1.3}.in-pad{fill:#a8a8a8}.t.in-print{fill:#ececec}')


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
    flux_cls = keyframes(f, 'flux', [(0, 'stroke-dashoffset:0'), (100, 'stroke-dashoffset:-20')], 1.4)
    for y, apex in ((128, 34), (134, 70), (146, 210), (152, 246)):
        path(f, f'M 320 {y} C 410 {y} 410 {apex} 210 {apex} C 10 {apex} 10 {y} 100 {y}', f'w thin dash {flux_cls}')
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
    cx, cy = 680, 140
    circle(f, cx, cy, 95, 'in-core')
    circle(f, cx, cy, 55, 'hollow')
    circle(f, cx, cy, 75, f'w thin dash {flux_cls}')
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
    bs, h0, hc, gap = 0.35, 116.0, 40.0, 2653.0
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
    rect(f, 45, 62, 90, 14, 'in-core', 3)
    rect(f, 45, 174, 90, 14, 'in-core', 3)
    rect(f, 75, 76, 30, 98, 'in-core')
    for x0 in (52, 107):
        rect(f, x0, 80, 21, 90, 'in-wind', 2)
    circle(f, 260, 125, 62, 'in-core')
    circle(f, 260, 125, 34, 'hollow')
    for k in range(10):
        a = math.radians(112 + 15 * k)
        line(f, 260 + 30 * math.cos(a), 125 + 30 * math.sin(a), 260 + 66 * math.cos(a), 125 + 66 * math.sin(a))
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
    shell(540, 70, 140, 110, ((556, 84, 36, 82), (628, 84, 36, 82)), (592, 36), 123)
    line(f, 540, 125, 556, 125, 'w thin dim')
    line(f, 664, 125, 680, 125, 'w thin dim')
    for x0 in (559, 631):
        rect(f, x0, 88, 30, 74, 'in-wind', 2)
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
    sweep(f, 't', plot.X(0), plot.X(6), 40, 240, 4)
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
    flow(f, [(200, 110), (320, 110)], 1.2)
    two(f, 'C', (240, 110), (240, 190), label='10 µF')
    two(f, 'R', (320, 110), (320, 190), label='load')
    wire(f, (60, 190), (320, 190))
    flow(f, [(320, 190), (60, 190)], 1.2)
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
        flow(f, [(ox + 30, 100), (ox + 85, 100)], 1.2)
        flow(f, [(ox + 175, 100), (ox + 230, 100)], 1.2)
        flow(f, [(ox + 30, 160), (ox + 85, 160)] if common else [(ox + 85, 160), (ox + 30, 160)], 1.2)
        flow(f, [(ox + 175, 160), (ox + 230, 160)] if common else [(ox + 230, 160), (ox + 175, 160)], 1.2)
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
    rect(f, 50, 100, 60, 28, 'in-light', 2)
    rect(f, 50, 100, 12, 28, 'in-pad')
    rect(f, 98, 100, 12, 28, 'in-pad')
    rect(f, 180, 96, 80, 36, 'in-light', 2)
    rect(f, 180, 96, 14, 36, 'in-pad')
    rect(f, 246, 96, 14, 36, 'in-pad')
    for k in range(9):
        line(f, 200 + 5.5 * k, 99, 204 + 5.5 * k, 129, 'w thin')
    rect(f, 335, 74, 80, 80, 'in-body', 8)
    text(f, 375, 119, '4R7', 'middle', 't in-print')
    circle(f, 520, 108, 42, 'in-core')
    circle(f, 520, 108, 18, 'hollow')
    for k in range(12):
        a = math.radians(95 + 14.5 * k)
        line(f, 520 + 15 * math.cos(a), 108 + 15 * math.sin(a), 520 + 46 * math.cos(a), 108 + 46 * math.sin(a), 'w thin')
    line(f, 505, 150, 505, 172)
    line(f, 535, 150, 535, 172)
    rect(f, 630, 82, 80, 60, 'in-body', 4)
    for x0, y0 in ((624, 86), (704, 86), (624, 126), (704, 126)):
        rect(f, x0, y0, 12, 12, 'in-pad')
    line(f, 760, 112, 880, 112, 'w heavy')
    rect(f, 780, 88, 80, 48, 'in-body', 10)
    line(f, 780, 112, 860, 112, 'w thin dim')
    for x, a, b in ((80, 'multilayer chip', 'nH, signal and RF'), (220, 'wirewound chip', 'high Q, RF'),
                    (375, 'shielded power', '4.7 µH, amps'), (520, 'toroid', 'chokes and filters'),
                    (670, 'common-mode choke', 'two windings'), (820, 'clamp-on ferrite', 'round a cable')):
        text(f, x, 204, a, 'middle', 't s')
        text(f, x, 220, b, 'middle', 't s')
    return f
