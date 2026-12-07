"""Figures and geometric helpers for parts."""
import math
from draw import Figure, Plot, arrow, begin, chassis, circle, dot, end, flow, gate, ground, line, mosfet, path, phases, rail, rect, sweep, text, two, wire


PARTS = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-metal{fill:#b8b8b8;'
         'stroke:#666;stroke-width:1}.dk-board{fill:#3c5a3c;stroke:#6a8a6a;stroke-width:1}.dk-gold{fill:#c9b26b}'
         '.dk-shade{fill:#8c8c8c;opacity:.35}.dk-glass{fill:#a9bccb;stroke:#789;stroke-width:1}'
         '.dk-pale{fill:#d8d8d8;stroke:#888;stroke-width:1}.dk-dark{fill:#4a4a4a;stroke:#777;stroke-width:1}'
         '.dk-white{fill:#f0f0f0;stroke:#999;stroke-width:.8}.dk-black{fill:#1a1a1a;stroke:#999;stroke-width:.8}'
         '.dk-copper{fill:#b87333;stroke:#7a4a20;stroke-width:1}.t.dk-ink{fill:#1e1e1e}.t.dk-paper{fill:#ececec}')


def block(f, x, y, w, h, title, sub=None, cls='w'):
    rect(f, x, y, w, h, cls, 4)
    text(f, x + w / 2, y + h / 2 + (-3 if sub else 4), title)
    if sub:
        text(f, x + w / 2, y + h / 2 + 13, sub, 'middle', 't s')


def segments(points, low, high):
    """Split a sampled curve into runs that stay inside [low, high] and do not jump across a pole."""
    runs, run = [], []
    for k, (x, y) in enumerate(points):
        jump = k and (y > 0) != (points[k - 1][1] > 0) and abs(y - points[k - 1][1]) > (high - low) / 2
        if low <= y <= high and not jump:
            run.append((x, y))
        else:
            if len(run) > 1:
                runs.append(run)
            run = [(x, y)] if low <= y <= high else []
    if len(run) > 1:
        runs.append(run)
    return runs


def crystal_fig():
    f = Figure(900, 320, 'A quartz crystal: its electrical model, and its reactance near resonance')
    two(f, 'X', (60, 60), (60, 140), 'Y1', None, side=-1)
    text(f, 60, 170, 'symbol', 'middle', 't s')
    wire(f, (140, 50), (140, 70), (180, 70))
    two(f, 'L', (180, 70), (260, 70), 'L_m', None)
    two(f, 'C', (260, 70), (320, 70), 'C_m', None)
    two(f, 'R', (320, 70), (390, 70), 'R_m', None)
    wire(f, (390, 70), (430, 70), (430, 50))
    wire(f, (140, 70), (140, 130), (240, 130))
    two(f, 'C', (240, 130), (330, 130), 'C_0', None, side=-1)
    wire(f, (330, 130), (430, 130), (430, 70))
    for x, y in ((140, 70), (430, 70)):
        dot(f, x, y)
    for k, s in enumerate(('the motional branch is the', 'vibrating quartz: Lm tens of',
                           'mH, Cm a few fF, Rm the ESR;', 'C0 is the electrodes and holder,',
                           'a few pF')):
        text(f, 150, 182 + 17 * k, s, 'start', 't s')

    ws = 2 * math.pi * 16e6
    cm, c0 = 5e-15, 3e-12

    def reactance(ppm):
        w = ws * (1 + ppm * 1e-6)
        xs = w / (ws * ws * cm) - 1 / (w * cm)
        xc = -1 / (w * c0)
        return xs * xc / (xs + xc) / 1000

    plot = Plot(f, 500, 30, 330, 240, (-800, 2400), (-8, 8))
    plot.axes(None, 'kΩ', [(x, str(x)) for x in (-800, 0, 800, 1600, 2400)],
              [(y, str(y)) for y in (-8, -4, 0, 4, 8)], grid=True)
    points = [(x, reactance(x)) for x in range(-800, 2401)]
    for run in segments(points, -8, 8):
        plot.curve(run)
    fp = 1e6 * cm / (2 * c0)
    line(f, plot.X(fp), plot.Y(-8), plot.X(fp), plot.Y(8), 'w thin dash')
    plot.mark(0, 0)
    load = 1e6 * cm / (2 * (c0 + 18e-12))
    plot.mark(load, reactance(load))
    text(f, plot.X(0) - 6, plot.Y(0.6), 'fs', 'end', 't s')
    text(f, plot.X(fp) + 5, plot.Y(7.0), 'fp', 'start', 't s')
    text(f, plot.X(load) + 8, plot.Y(-1.4), 'runs here', 'start', 't s')
    text(f, plot.X(load) + 8, plot.Y(-2.6), 'at 18 pF', 'start', 't s')
    text(f, plot.X(420), plot.Y(6.4), 'inductive', 'end', 't s')
    text(f, plot.X(420), plot.Y(5.0), 'fs to fp', 'end', 't s')
    text(f, plot.X(-400), plot.Y(-3.4), 'capacitive', 'middle', 't s')
    text(f, plot.X(1600), plot.Y(-2.0), 'capacitive', 'middle', 't s')
    text(f, plot.X(1600), plot.Y(-3.4), 'above fp', 'middle', 't s')
    text(f, plot.X(800), plot.Y(-8) + 34, 'ppm above fs', 'middle', 't s')
    return f


def pierce_fig():
    f = Figure(900, 320, 'The Pierce oscillator inside most microcontrollers, with its outside parts')
    rect(f, 150, 14, 330, 136, 'w thin dash', 6)
    text(f, 160, 30, 'inside the chip', 'start', 't s')
    g = gate(f, 'NOT', 315, 100)
    wire(f, g['A'], (230, 100))
    wire(f, g['Y'], (400, 100))
    two(f, 'R', (230, 70), (400, 70), 'R_f', '1 MΩ')
    wire(f, (230, 70), (230, 100))
    wire(f, (400, 70), (400, 100))
    dot(f, 230, 100)
    dot(f, 400, 100)
    wire(f, (230, 100), (230, 215))
    text(f, 222, 166, 'XIN', 'end', 't s')
    wire(f, (400, 100), (400, 160))
    two(f, 'R', (400, 160), (400, 215), 'R_s', None)
    text(f, 392, 166, 'XOUT', 'end', 't s')
    two(f, 'X', (230, 215), (400, 215), 'Y1', None)
    two(f, 'C', (230, 215), (230, 275), 'C_1', None, side=-1)
    two(f, 'C', (400, 215), (400, 275), 'C_2', None)
    ground(f, 230, 275)
    ground(f, 400, 275)
    dot(f, 230, 215)
    dot(f, 400, 215)
    for k, s in enumerate(('The inverter, biased into its linear region by Rf,',
                           'gives gain and 180° of phase; the crystal with C1',
                           'and C2 is a π network giving another 180° at the one',
                           'frequency where the crystal looks inductive.', '',
                           'Rs, often omitted, limits the drive level.',
                           'Keep the loop small, over solid ground, with no',
                           'other signal running beside or under it.')):
        text(f, 520, 60 + 18 * k, s, 'start', 't s')
    return f


def tempco_fig():
    f = Figure(900, 300, 'Frequency against temperature: an AT-cut crystal and a 32.768 kHz tuning fork')
    plot = Plot(f, 110, 30, 480, 220, (-40, 85), (-160, 20))
    plot.axes('°C', 'ppm', [(t, str(t)) for t in (-40, -20, 0, 25, 50, 85)],
              [(y, str(y)) for y in (-160, -120, -80, -40, 0, 20)], grid=True)
    plot.curve(plot.points(lambda t: -0.2 * (t - 25) + 1e-4 * (t - 25) ** 3, -40, 85))
    plot.curve(plot.points(lambda t: -0.034 * (t - 25) ** 2, -40, 85), 'w curve dash')
    text(f, plot.X(-37), plot.Y(11), 'AT-cut: a cubic, within about ±15 ppm', 'start', 't s')
    text(f, plot.X(25), plot.Y(-60), 'tuning fork (dashed): −0.034 ppm/°C²', 'middle', 't s')
    text(f, plot.X(25), plot.Y(-74), 'about −144 ppm at −40 °C', 'middle', 't s')
    for k, s in enumerate(('An AT-cut crystal\'s cubic', 'turns about room', 'temperature; its exact',
                           'shape depends on the', 'cutting angle.', '', 'A tuning fork is a',
                           'parabola: best at 25 °C,', 'slower hot or cold.', '', 'TCXOs correct the',
                           'curve; OCXOs hold the', 'crystal at its turning', 'point in an oven.')):
        text(f, 650, 46 + 16 * k, s, 'start', 't s')
    return f


def xtal_packages_fig():
    f = Figure(900, 250, 'Crystals and oscillators as parts, not to one scale')
    f.css.append(PARTS)
    cy = 100
    cx = 65
    path(f, f'M {cx - 28} {cy - 22} H {cx + 28} A 18 18 0 0 1 {cx + 28} {cy + 22} H {cx - 28} '
            f'A 18 18 0 0 1 {cx - 28} {cy - 22} Z', 'dk-metal')
    rect(f, cx - 40, cy + 22, 80, 6, 'dk-dark')
    line(f, cx - 14, cy + 28, cx - 14, cy + 62, 'w')
    line(f, cx + 14, cy + 28, cx + 14, cy + 62, 'w')
    cx = 190
    rect(f, cx - 36, cy - 22, 72, 44, 'dk-pale', 4)
    for x0 in (cx - 32, cx + 8):
        for y0 in (cy - 18, cy + 4):
            rect(f, x0, y0, 24, 14, 'dk-gold', 2)
    text(f, cx - 20, cy - 6, '1', 'middle', 't s dk-ink')
    text(f, cx + 20, cy + 16, '3', 'middle', 't s dk-ink')
    cx = 315
    rect(f, cx - 30, cy - 15, 60, 30, 'dk-dark', 3)
    rect(f, cx - 34, cy - 10, 10, 20, 'dk-gold', 1)
    rect(f, cx + 24, cy - 10, 10, 20, 'dk-gold', 1)
    cx = 440
    rect(f, cx - 10, cy - 34, 20, 56, 'dk-metal', 9)
    line(f, cx - 4, cy + 22, cx - 4, cy + 56, 'w')
    line(f, cx + 4, cy + 22, cx + 4, cy + 56, 'w')
    cx = 565
    rect(f, cx - 36, cy - 26, 72, 52, 'dk-pale', 4)
    for x0, y0, n in ((cx - 32, cy - 22, 'OE'), (cx + 8, cy - 22, 'VDD'), (cx - 32, cy + 6, 'GND'),
                      (cx + 8, cy + 6, 'OUT')):
        rect(f, x0, y0, 24, 16, 'dk-gold', 2)
        text(f, x0 + 12, y0 + 12, n, 'middle', 't s dk-ink')
    cx = 690
    rect(f, cx - 30, cy - 24, 60, 40, 'dk-body', 6)
    for k in range(3):
        line(f, cx - 18 + 18 * k, cy + 16, cx - 18 + 18 * k, cy + 52, 'w')
    cx = 815
    rect(f, cx - 28, cy - 18, 56, 36, 'dk-dark', 3)
    rect(f, cx - 22, cy - 12, 44, 24, 'dk-pale', 2)
    text(f, cx, cy + 4, 'MEMS', 'middle', 't s dk-ink')
    for x, a, b, c in ((65, 'HC-49', 'through-hole', 'crystal'),
                       (190, '3.2 × 2.5 mm', 'crystal on 1, 3,', 'ground on 2, 4'),
                       (315, '3.2 × 1.5 mm', '32.768 kHz', 'tuning fork'),
                       (440, '2 × 6 mm can', '32.768 kHz', 'tuning fork'),
                       (565, 'oscillator', 'with amplifier,', 'logic output'),
                       (690, 'ceramic', 'resonator with', 'its capacitors'),
                       (815, 'MEMS', 'silicon, with', 'its own PLL')):
        text(f, x, 196, a, 'middle', 't')
        text(f, x, 214, b, 'middle', 't s')
        text(f, x, 230, c, 'middle', 't s')
    return f


def fuse_fig():
    f = Figure(900, 300, 'Time to blow against current: the shapes typical of a fast-acting and a time-delay fuse')
    plot = Plot(f, 110, 30, 480, 220, (1, 20), (0.001, 10000), xlog=True, ylog=True)
    plot.axes('× rating', 'seconds', [(x, str(x)) for x in (1, 2, 5, 10, 20)],
              [(t, s) for t, s in ((0.001, '1 m'), (0.01, '10 m'), (0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'),
                                   (1000, '1 k'), (10000, '10 k'))], grid=True)
    plot.curve(plot.points(lambda m: 1.5 / (m - 1) ** 2.4, 1.05, 20, 200))
    plot.curve(plot.points(lambda m: 60 / (m - 1) ** 2.4, 1.13, 20, 200), 'w curve dash')
    text(f, plot.X(1.12), plot.Y(0.08), 'fast-acting', 'start', 't s')
    text(f, plot.X(5.5), plot.Y(4), 'time-delay (dashed)', 'start', 't s')
    for k, s in enumerate(('Near its rating a fuse may', 'carry the current for hours;', 'only well above it does it',
                           'blow quickly. A time-delay', 'fuse rides through a short', 'surge, such as a capacitor',
                           'charging, that would blow a', 'fast one; a fast fuse guards', 'parts that fail quickly.',
                           '', 'Shapes only: read the', 'real curve in the datasheet.')):
        text(f, 660, 46 + 17 * k, s, 'start', 't s')
    return f


def pfet_side(f, x, y):
    """A P-channel MOSFET on its side: drain at (x - 24, y - 8), source at (x + 24, y - 8), gate down at (x + 8, y + 22)."""
    begin(f, transform=f'translate(0 {2 * y}) scale(1 -1) rotate(90 {x} {y})')
    mosfet(f, x, y, p=True)
    end(f)
    return {'D': (x - 24, y - 8), 'S': (x + 24, y - 8), 'G': (x + 8, y + 22)}


def input_fig():
    f = Figure(900, 310, 'A protected DC input: fuse, reverse-polarity MOSFET, TVS and bulk capacitor')
    rect(f, 20, 70, 50, 140, 'w', 4)
    text(f, 45, 64, 'input', 'middle', 't s')
    text(f, 58, 104, '+', 'end', 't s')
    text(f, 58, 194, '−', 'end', 't s')
    dot(f, 70, 100)
    dot(f, 70, 190)
    wire(f, (70, 100), (85, 100))
    two(f, 'F', (85, 100), (175, 100), 'F1', 'PTC or fuse')
    q = pfet_side(f, 230, 108)
    text(f, 230, 80, 'Q1', 'middle', 't s')
    wire(f, (175, 100), q['D'])
    wire(f, q['S'], (610, 100))
    wire(f, q['G'], (238, 145))
    two(f, 'R', (238, 145), (238, 190), 'R1', None, side=-1)
    wire(f, (238, 145), (300, 145))
    two(f, 'Z', (300, 145), (300, 100), 'D2', None)
    wire(f, (70, 190), (610, 190))
    two(f, 'Z', (420, 190), (420, 100), 'D1', 'TVS', side=-1)
    two(f, 'Cpol', (510, 100), (510, 190), 'C1', None)
    block(f, 610, 70, 110, 150, 'regulator', 'and load')
    for x, y in ((238, 145), (300, 100), (420, 100), (510, 100), (238, 190), (420, 190), (510, 190), (560, 190)):
        dot(f, x, y)
    ground(f, 560, 190)
    for k, s in enumerate(('The P-channel MOSFET conducts through its body diode at first; then R1 pulls its gate low',
                           'and it turns fully on. Connected backwards, its gate never goes below its source, so it',
                           'stays off. D2 keeps its gate within its rating. The TVS clamps surges, and the fuse opens',
                           'if the TVS ever fails short.')):
        text(f, 20, 240 + 16 * k, s, 'start', 't s')
    return f


def tvs_fig():
    f = Figure(900, 280, 'A unidirectional TVS diode: current against reverse voltage, for the esd program\'s part')
    plot = Plot(f, 110, 30, 440, 210, (0, 22), (0, 35))
    plot.axes('V', 'A', [(v, str(v)) for v in (0, 5, 6, 10, 15, 18, 20)],
              [(i, str(i)) for i in (0, 10, 20, 30)], grid=True)
    plot.curve([(0, 0), (6.0, 0)] + [(v / 10, (v / 10 - 6.0) / 0.4) for v in range(60, 201)])
    for v, label, y in ((5.0, 'V_{RWM}: 5 V, leaks a few µA', 29), (6.0, 'V_{BR}: 6 V at 1 mA', 21)):
        line(f, plot.X(v), plot.Y(0), plot.X(v), plot.Y(y), 'w thin dash')
        text(f, plot.X(v) + 3, plot.Y(y) - 5, label, 'start', 't s')
    plot.mark(18, 30)
    text(f, plot.X(18) + 8, plot.Y(30) + 16, 'V_C: 18 V', 'start', 't s')
    text(f, plot.X(18) + 8, plot.Y(30) + 30, 'at 30 A', 'start', 't s')
    text(f, plot.X(11), plot.Y(0) + 34, 'reverse voltage', 'middle', 't s')
    for k, s in enumerate(('Below its stand-off voltage', 'the TVS is a small capacitor', 'and a tiny leakage.',
                           'Above breakdown it conducts', 'hard, and the line sits at', 'the breakdown voltage plus',
                           'the current through its', 'dynamic resistance, 0.4 Ω', 'here: the clamping voltage.')):
        text(f, 640, 50 + 17 * k, s, 'start', 't s')
    return f


def esd_wave_fig():
    f = Figure(900, 280, 'Discharge currents at 8 kV: the human body model and the IEC 61000-4-2 test')

    def h(t, tau):
        x = (t / tau) ** 1.8
        return x / (1 + x)

    def iec(t):
        return 96.0 * h(t, 1.1) * math.exp(-t / 2.0) + 42.9 * h(t, 12.0) * math.exp(-t / 37.0)

    plot = Plot(f, 110, 30, 520, 210, (0, 150), (0, 35))
    plot.axes('ns', 'A', [(t, str(t)) for t in (0, 30, 60, 90, 120, 150)], [(i, str(i)) for i in (0, 10, 20, 30)],
              grid=True)
    plot.curve([(t / 20, iec(t / 20)) for t in range(1, 3001)])
    plot.curve([(t / 10, 5.333 * (1 - math.exp(-t / 10 / 2.5)) * math.exp(-t / 10 / 150)) for t in range(0, 1501)],
               'w curve dash')
    for t, i in ((1.0, 30), (30, 16), (60, 8)):
        plot.mark(t, i)
    text(f, plot.X(4), plot.Y(30.5), 'IEC: 30 A first peak in under 1 ns', 'start', 't s')
    text(f, plot.X(33), plot.Y(17.5), '16 A at 30 ns', 'start', 't s')
    text(f, plot.X(63), plot.Y(9.5), '8 A at 60 ns', 'start', 't s')
    text(f, plot.X(150), plot.Y(6.0), 'HBM (dashed): 5.3 A, τ = 150 ns', 'end', 't s')
    arrow(f, plot.X(122), plot.Y(5.0), plot.X(122), plot.Y(2.9), 'w thin', 5)
    for k, s in enumerate(('The IEC test is the one', 'a product must pass: its', 'fast edge couples into',
                           'everything nearby. The', 'human body model rates', 'chips for handling during', 'assembly.')):
        text(f, 660, 50 + 17 * k, s, 'start', 't s')
    return f


def esd_place_fig():
    f = Figure(900, 260, 'Where ESD protection goes: at the connector, with a resistor before the chip')
    rect(f, 20, 60, 50, 80, 'w', 4)
    text(f, 45, 54, 'connector', 'middle', 't s')
    dot(f, 70, 100)
    wire(f, (70, 100), (300, 100))
    flow(f, [(70, 100), (160, 100), (160, 190)], 0.7)
    flow(f, [(160, 100), (300, 100)], 1.6)
    two(f, 'Z', (160, 190), (160, 100), 'D1', 'TVS', side=-1)
    chassis(f, 160, 190)
    arrow(f, 200, 118, 200, 178, 'w', 6)
    text(f, 208, 152, 'amperes', 'start', 't s')
    two(f, 'R', (300, 100), (420, 100), 'R1', '100 Ω')
    rect(f, 460, 30, 200, 190, 'w thin dash', 6)
    text(f, 650, 48, 'the chip', 'end', 't s')
    wire(f, (420, 100), (560, 100))
    two(f, 'D', (520, 100), (520, 50), None, None)
    rail(f, 520, 50, 'V_{DD}')
    two(f, 'D', (520, 160), (520, 100), None, None)
    ground(f, 520, 160)
    dot(f, 520, 100)
    dot(f, 160, 100)
    block(f, 560, 85, 80, 30, 'input')
    arrow(f, 470, 112, 505, 140, 'w thin', 5)
    text(f, 470, 200, 'only milliamperes reach', 'start', 't s')
    text(f, 470, 214, 'the small clamp diodes', 'start', 't s')
    for k, s in enumerate(('Put the TVS where the cable', 'enters, with the shortest path', 'to ground or chassis, so the',
                           'current turns round before', 'it reaches the board.')):
        text(f, 680, 60 + 17 * k, s, 'start', 't s')
    return f


def contact(f, x, y, closed=False, label=None):
    """A switch contact pair between (x, y) and (x + 50, y), drawn open with the blade lifted."""
    dot(f, x, y)
    dot(f, x + 50, y)
    if closed:
        line(f, x, y, x + 50, y - 2)
    else:
        line(f, x, y, x + 46, y - 18)
    if label:
        text(f, x + 25, y + 18, label, 'middle', 't s')


def switches_fig():
    f = Figure(900, 270, 'Poles and throws: the names for how many circuits a switch makes and where')
    contact(f, 60, 120)
    dot(f, 200, 120)
    line(f, 200, 120, 246, 95)
    dot(f, 250, 95)
    dot(f, 250, 145)
    for y0 in (80, 150):
        dot(f, 340, y0)
        line(f, 340, y0, 386, y0 - 25)
        dot(f, 390, y0 - 25)
        dot(f, 390, y0 + 25)
    line(f, 360, 70, 360, 140, 'w thin dash')
    for x0, closed in ((480, False), (640, True)):
        dot(f, x0, 140)
        dot(f, x0 + 60, 140)
        if closed:
            line(f, x0 - 6, 140, x0 + 66, 140)
        else:
            line(f, x0 - 6, 122, x0 + 66, 122)
        line(f, x0 + 30, 122 if not closed else 140, x0 + 30, 96)
        line(f, x0 + 18, 96, x0 + 42, 96)
    for x, name in ((85, 'SPST'), (225, 'SPDT'), (365, 'DPDT'), (510, 'push to make (NO)'),
                    (670, 'push to break (NC)')):
        text(f, x, 205, name, 'middle', 't s')
    text(f, 450, 238, 'A pole is a moving contact; a throw is a place it can go. A relay\'s Form A is SPST NO,',
         'middle', 't s')
    text(f, 450, 255, 'Form B is SPST NC, and Form C is SPDT.', 'middle', 't s')
    return f


def relay_fig():
    f = Figure(900, 300, 'Inside a small relay, and the contacts it switches')
    f.css.append(PARTS)
    rect(f, 180, 120, 40, 130, 'dk-metal')
    for k in range(9):
        rect(f, 160, 128 + 13 * k, 80, 9, 'dk-copper', 2)
    path(f, 'M 100 104 H 108 V 250 H 220 V 258 H 100 Z', 'dk-metal')
    path(f, 'M 104 96 L 330 74 L 331 82 L 105 104 Z', 'dk-metal')
    circle(f, 336, 78, 6, 'dk-pale')
    rect(f, 316, 42, 44, 10, 'dk-pale')
    rect(f, 316, 104, 44, 10, 'dk-pale')
    path(f, 'M 150 92 l 8 -6 l -16 -6 l 16 -6 l -16 -6 l 16 -6 l -16 -6 l 8 -4 V 36', 'w thin')
    line(f, 136, 36, 164, 36, 'w')
    text(f, 172, 48, 'return spring', 'start', 't s')
    text(f, 368, 50, 'NC contact', 'start', 't s')
    text(f, 368, 112, 'NO contact', 'start', 't s')
    text(f, 348, 82, 'common', 'start', 't s')
    text(f, 92, 180, 'yoke', 'end', 't s')
    text(f, 252, 138, 'armature: the', 'start', 't s')
    text(f, 252, 154, 'coil pulls it', 'start', 't s')
    text(f, 252, 170, 'down to the core', 'start', 't s')
    text(f, 200, 280, 'coil on an iron core', 'middle', 't s')
    for k, s in enumerate(('Coil: rated voltage, resistance, must-operate', '(about 75 % of rated) and must-release',
                           '(about 10 %) voltages, operate and release', 'times of a few ms.', '',
                           'Contacts: form (A, B, C), current and voltage', 'ratings for resistive, inductive and lamp',
                           'loads, AC and DC; contact material; life,', 'mechanical (10⁷ operations) and electrical',
                           '(10⁵ at full load).')):
        text(f, 470, 46 + 18 * k, s, 'start', 't s')
    return f


def coil_fig():
    f = Figure(900, 300, 'Driving a relay coil, and how fast its current dies with each clamp: the relay program')
    rail(f, 140, 40, '+12 V')
    wire(f, (140, 40), (140, 60))
    two(f, 'L', (140, 60), (140, 150), 'K1', '400 Ω, 0.5 H', side=-1)
    q = mosfet(f, 132, 190)
    wire(f, (140, 150), q['D'])
    ground(f, q['S'][0], q['S'][1])
    wire(f, q['G'], (60, q['G'][1]))
    text(f, 60, q['G'][1] - 8, 'logic', 'start', 't s')
    two(f, 'D', (230, 150), (230, 100), 'D1', None, side=1)
    two(f, 'Z', (230, 100), (230, 60), 'D2', None, side=1)
    wire(f, (230, 60), (140, 60))
    wire(f, (230, 150), (140, 150))
    flow(f, [(140, 150), (230, 150), (230, 60), (140, 60)], 1.0)
    dot(f, 140, 60)
    dot(f, 140, 150)
    text(f, 230, 200, 'D2 short for a plain', 'start', 't s')
    text(f, 230, 216, 'diode clamp', 'start', 't s')
    tau = 1.25

    def decay(t, clamp):
        i0, r = 30.0, 400.0
        a = clamp / r * 1000
        return max(0.0, (i0 + a) * math.exp(-t / tau) - a)

    plot = Plot(f, 440, 30, 400, 220, (0, 4), (0, 32))
    plot.axes('ms', 'mA', [(t, str(t)) for t in range(5)], [(i, str(i)) for i in (0, 10, 20, 30)],
              grid=True)
    for clamp, cls in ((0.7, 'w curve'), (12.7, 'w curve dash'), (33.7, 'w curve dots')):
        plot.curve(plot.points(lambda t, c=clamp: decay(t, c), 0, 4, 200), cls)
    text(f, plot.X(1.9), plot.Y(11), 'diode: 3.62 ms', 'start', 't s')
    text(f, plot.X(0.9), plot.Y(20), '12 V Zener (dashed): 0.83 ms', 'start', 't s')
    text(f, plot.X(0.5), plot.Y(26.5), '33 V Zener (dotted): 0.38 ms', 'start', 't s')
    text(f, plot.X(2), plot.Y(0) + 34, 'after turn-off', 'middle', 't s')
    sweep(f, 'off', plot.X(0), plot.X(4), 30, 250, 5)
    return f


def snubber_fig():
    f = Figure(900, 260, 'Protecting a contact that switches an inductive load')
    rail(f, 60, 40, '+24 V')
    wire(f, (60, 40), (60, 70))
    contact(f, 60, 70)
    wire(f, (110, 70), (200, 70))
    two(f, 'L', (200, 70), (200, 170), 'solenoid', '50 mH')
    ground(f, 200, 170)
    wire(f, (60, 70), (60, 130))
    two(f, 'R', (60, 130), (110, 130), None, '100 Ω', side=-1)
    two(f, 'C', (110, 130), (150, 130), None, '0.22 µF')
    wire(f, (150, 130), (150, 70))
    dot(f, 60, 70)
    dot(f, 150, 70)
    plot = Plot(f, 380, 30, 440, 190, (0, 600), (-150, 300))
    plot.axes('µs', 'contact V', [(t, str(t)) for t in (0, 150, 300, 450, 600)],
              [(v, str(v)) for v in (-150, 0, 150, 300)], grid=True)
    sweep(f, 'snb', plot.X(0), plot.X(600), 30, 220, 5)
    c, inductance, r, i0, supply = 0.22e-6, 0.05, 100.0, 0.5, 24.0
    alpha = r / (2 * inductance)
    wd = math.sqrt(1 / (inductance * c) - alpha * alpha)
    k1 = -supply
    k2 = (i0 / c + alpha * k1) / wd

    def volts(t):
        """Series RLC from the moment the contact opens: the capacitor's voltage plus the drop in R."""
        t = t * 1e-6
        e = math.exp(-alpha * t)
        vc = supply + e * (k1 * math.cos(wd * t) + k2 * math.sin(wd * t))
        slope = -alpha * (k1 * math.cos(wd * t) + k2 * math.sin(wd * t)) + wd * (k2 * math.cos(wd * t) -
                                                                                 k1 * math.sin(wd * t))
        return vc + r * c * e * slope

    plot.curve([(0, 0)] + plot.points(volts, 0, 600, 300))
    plot.curve([(0, 24), (2, 300)], 'w curve dash')
    plot.mark(143, volts(143))
    text(f, plot.X(8), plot.Y(285), 'without: an arc (dashed)', 'start', 't s')
    text(f, plot.X(320), plot.Y(270), 'with 100 Ω and 0.22 µF the coil\'s', 'start', 't s')
    text(f, plot.X(320), plot.Y(270) + 16, 'energy rings into C: 230 V at 143 µs', 'start', 't s')
    text(f, plot.X(300), plot.Y(-150) + 34, 'after the contact opens', 'middle', 't s')
    return f


def connectors_fig():
    f = Figure(900, 270, 'Some common connectors, not to one scale')
    f.css.append(PARTS)
    cy = 100
    cx = 65
    rect(f, cx - 40, cy - 10, 80, 20, 'dk-body', 2)
    for k in range(6):
        rect(f, cx - 34 + 13 * k, cy - 40, 3, 60, 'dk-gold')
    cx = 190
    rect(f, cx - 42, cy - 22, 84, 36, 'dk-pale', 3)
    for k in range(4):
        rect(f, cx - 34 + 18 * k, cy - 12, 12, 14, 'dk-dark', 1)
        line(f, cx - 28 + 18 * k, cy + 14, cx - 28 + 18 * k, cy + 50, 'w')
    rect(f, cx - 12, cy - 30, 24, 8, 'dk-pale')
    cx = 315
    rect(f, cx - 45, cy - 20, 90, 26, 'dk-dark', 2)
    rect(f, cx - 45, cy - 28, 90, 8, 'dk-pale', 1)
    rect(f, cx - 35, cy + 6, 70, 40, 'dk-copper', 0)
    for k in range(8):
        rect(f, cx - 31 + 8.5 * k, cy + 10, 4, 30, 'dk-gold')
    cx = 440
    rect(f, cx - 48, cy - 26, 96, 52, 'dk-body', 3)
    for k in range(3):
        circle(f, cx - 32 + 32 * k, cy - 8, 9, 'dk-metal')
        line(f, cx - 38 + 32 * k, cy - 8, cx - 26 + 32 * k, cy - 8, 'w')
        rect(f, cx - 40 + 32 * k, cy + 6, 16, 12, 'dk-dark', 2)
    cx = 565
    rect(f, cx - 44, cy - 14, 88, 28, 'dk-metal', 14)
    rect(f, cx - 34, cy - 7, 68, 14, 'dk-black', 7)
    rect(f, cx - 22, cy - 2, 44, 4, 'dk-gold')
    cx = 690
    circle(f, cx, cy, 30, 'dk-metal')
    circle(f, cx, cy, 20, 'dk-pale')
    circle(f, cx, cy, 4, 'dk-gold')
    for a in range(6):
        ang = a * math.pi / 3
        line(f, cx + 30 * math.cos(ang), cy + 30 * math.sin(ang), cx + 34 * math.cos(ang), cy + 34 * math.sin(ang),
             'w')
    cx = 815
    rect(f, cx - 14, cy - 14, 28, 28, 'dk-pale', 2)
    circle(f, cx, cy, 8, 'dk-metal')
    circle(f, cx, cy, 2.5, 'dk-gold')
    for x, a, b, c in ((65, 'pin header', '2.54 mm pitch', 'wire or board'),
                       (190, 'crimp housing', 'wire to board,', '1.25 to 2.5 mm'),
                       (315, 'FFC and ZIF', 'flat cable,', '0.5 or 1 mm'),
                       (440, 'terminal block', 'screw or spring,', '3.5 to 5.08 mm'),
                       (565, 'USB-C', '24 contacts,', 'reversible'),
                       (690, 'SMA', '50 Ω, threaded,', 'to 18 GHz'),
                       (815, 'U.FL', '50 Ω, snap-on,', '30 matings')):
        text(f, x, 200, a, 'middle', 't')
        text(f, x, 218, b, 'middle', 't s')
        text(f, x, 234, c, 'middle', 't s')
    return f


def sevenseg_fig():
    f = Figure(900, 300, 'A seven-segment digit, and four of them multiplexed')
    segs = {'a': ((84, 40), (136, 40)), 'b': ((142, 46), (142, 98)), 'c': ((142, 110), (142, 162)),
            'd': ((84, 168), (136, 168)), 'e': ((78, 110), (78, 162)), 'f': ((78, 46), (78, 98)),
            'g': ((84, 104), (136, 104))}
    lit = 'abdeg'
    mux = phases(f, 4, 4)
    for name, ((x1, y1), (x2, y2)) in segs.items():
        line(f, x1, y1, x2, y2, 'w' if name in lit else 'w thin dash')
        lx = (x1 + x2) / 2 + (0 if y1 == y2 else (12 if x1 > 110 else -12))
        ly = (y1 + y2) / 2 + (-6 if y1 == y2 and name != 'd' else 16 if name == 'd' else 4)
        text(f, lx, ly + (14 if name == 'g' else 0), name, 'middle', 't s')
    circle(f, 154, 168, 3)
    text(f, 164, 172, 'dp', 'start', 't s')
    text(f, 110, 210, 'showing 2: a, b, d, e, g', 'middle', 't s')
    for d in range(4):
        x0 = 330 + 110 * d
        rect(f, x0, 60, 70, 90, 'w', 4)
        begin(f, mux[d])
        rect(f, x0 - 4, 56, 78, 98, 'w heavy', 6)
        end(f)
        text(f, x0 + 35, 112, str('2026'[d]), 'middle', 't')
        wire(f, (x0 + 35, 150), (x0 + 35, 190))
        text(f, x0 + 43, 180, f'common {d}', 'start', 't s')
        for k in range(7):
            dot(f, x0 + 8 + 9 * k, 60, 2)
            line(f, x0 + 8 + 9 * k, 60, x0 + 8 + 9 * k, 40 - 2 * k, 'w thin')
    for k in range(7):
        line(f, 280, 40 - 2 * k, 830, 40 - 2 * k, 'w thin')
    text(f, 272, 36, 'a–g', 'end', 't s')
    for k, s in enumerate(('The segment lines are shared. Each common pin is switched on in turn,',
                           'through a transistor, since it carries up to eight segments\' current.')):
        text(f, 565, 228 + 17 * k, s, 'middle', 't s')
    return f


def display_fig():
    f = Figure(900, 290, 'How three display technologies are built, in section, not to scale')
    f.css.append(PARTS)
    layers = (('LCD', (('polarizer', 'dk-pale'), ('colour filter glass', 'dk-glass'), ('liquid crystal', 'dk-shade'),
                       ('TFT glass', 'dk-glass'), ('polarizer', 'dk-pale'), ('LED backlight', 'dk-white'))),
              ('OLED', (('cover glass', 'dk-glass'), ('circular polarizer', 'dk-pale'), ('encapsulation', 'dk-dark'),
                        ('organic emitters', 'dk-shade'), ('TFT glass', 'dk-glass'))),
              ('e-paper', (('front film and electrode', 'dk-glass'), ('microcapsules', 'dk-white'),
                           ('backplane electrodes', 'dk-dark'))))
    for k, (name, stack) in enumerate(layers):
        x0 = 40 + 290 * k
        text(f, x0 + 90, 30, name, 'middle', 't')
        y = 44
        for label, cls in stack:
            h = 50 if label == 'microcapsules' else 26
            rect(f, x0, y, 180, h, cls)
            if label == 'microcapsules':
                for j in range(6):
                    cx = x0 + 16 + 30 * j
                    circle(f, cx, y + 25, 13, 'dk-pale')
                    for q in range(3):
                        circle(f, cx - 6 + 6 * q, y + 18 if j % 2 else y + 32, 2.5, 'dk-black')
                        circle(f, cx - 6 + 6 * q, y + 32 if j % 2 else y + 18, 2.5, 'dk-white')
            else:
                ink = {'dk-pale': ' dk-ink', 'dk-white': ' dk-ink', 'dk-glass': ' dk-ink', 'dk-dark': ' dk-paper'}
                text(f, x0 + 90, y + h / 2 + 4, label, 'middle', 't s' + ink.get(cls, ''))
            y += h
    for k, s in enumerate(('LCD: liquid crystal turns the light\'s', 'polarization; needs a backlight,',
                           'readable in sun with a strong one.')):
        text(f, 40, 230 + 16 * k, s, 'start', 't s')
    for k, s in enumerate(('OLED: each pixel makes its own light;', 'true black, thin, but emitters age',
                           'and fixed images burn in.')):
        text(f, 330, 230 + 16 * k, s, 'start', 't s')
    for k, s in enumerate(('e-paper: charged black and white', 'particles move; the image stays with',
                           'no power, but changes slowly.')):
        text(f, 620, 230 + 16 * k, s, 'start', 't s')
    return f


def antennas_fig():
    f = Figure(900, 300, 'Antennas: a dipole, a monopole over its ground plane, and two printed antennas')
    f.css.append(PARTS)
    line(f, 70, 40, 70, 128, 'w')
    line(f, 70, 142, 70, 230, 'w')
    circle(f, 70, 135, 5)
    text(f, 84, 90, 'λ/4', 'start', 't s')
    text(f, 84, 190, 'λ/4', 'start', 't s')
    text(f, 70, 256, 'half-wave dipole', 'middle', 't s')
    text(f, 70, 272, 'about 73 Ω', 'middle', 't s')
    rect(f, 170, 180, 140, 8, 'dk-metal')
    line(f, 240, 70, 240, 176, 'w')
    circle(f, 240, 182, 4)
    line(f, 240, 196, 240, 240, 'w thin dash')
    text(f, 252, 120, 'λ/4', 'start', 't s')
    text(f, 252, 226, 'its image', 'start', 't s')
    text(f, 240, 272, 'monopole, about 36 Ω', 'middle', 't s')
    rect(f, 370, 120, 200, 140, 'dk-board', 2)
    rect(f, 370, 170, 200, 90, 'dk-copper', 0)
    path(f, 'M 420 170 V 132 H 550 V 140 H 428 V 170 Z', 'dk-copper')
    rect(f, 446, 140, 6, 30, 'dk-copper')
    text(f, 424, 188, 'short', 'middle', 't s dk-ink')
    text(f, 449, 204, 'feed', 'middle', 't s dk-ink')
    text(f, 470, 110, 'inverted-F on the board edge', 'middle', 't s')
    text(f, 500, 240, 'ground plane', 'middle', 't s dk-ink')
    text(f, 470, 280, 'no copper beyond the edge, on any layer', 'middle', 't s')
    rect(f, 630, 120, 220, 140, 'dk-board', 2)
    rect(f, 630, 170, 220, 90, 'dk-copper', 0)
    rect(f, 780, 128, 50, 20, 'dk-body', 2)
    for x in (690, 720, 750):
        rect(f, x, 150, 14, 8, 'dk-pale', 1)
    line(f, 650, 154, 690, 154)
    line(f, 704, 154, 720, 154)
    line(f, 734, 154, 750, 154)
    line(f, 764, 154, 780, 140)
    text(f, 805, 112, 'chip antenna', 'middle', 't s')
    text(f, 715, 194, 'π matching network', 'middle', 't s dk-ink')
    text(f, 740, 280, 'tuned on the finished board', 'middle', 't s')
    return f


def fresnel_fig():
    f = Figure(900, 260, 'The first Fresnel zone between two antennas should be mostly clear')
    f.css.append(PARTS)
    line(f, 80, 60, 80, 220, 'w')
    line(f, 820, 60, 820, 220, 'w')
    line(f, 60, 220, 840, 220, 'w thin')
    line(f, 80, 70, 820, 70, 'w thin dash')
    flow(f, [(80, 70), (820, 70)], 1.4)
    path(f, 'M 80 70 C 260 -10, 640 -10, 820 70 C 640 150, 260 150, 80 70 Z', 'w')
    path(f, 'M 560 220 L 600 120 L 650 160 L 700 220 Z', 'dk-dark')
    text(f, 625, 205, 'hill', 'middle', 't s dk-paper')
    line(f, 450, 70, 450, 130, 'w thin')
    text(f, 458, 108, 'r', 'start', 't s')
    text(f, 80, 240, 'antenna', 'middle', 't s')
    text(f, 820, 240, 'antenna', 'middle', 't s')
    text(f, 320, 180, 'r = √(λ d₁ d₂ / d)', 'middle', 't s')
    text(f, 320, 197, '5.5 m at the middle of a 1 km link at 2.44 GHz', 'middle', 't s')
    return f


def discharge_fig():
    f = Figure(900, 290, 'Discharge curves at a moderate load, cell voltage against the share of capacity used')
    plot = Plot(f, 110, 30, 500, 220, (0, 100), (0.8, 4.3))
    plot.axes('% used', 'V', [(x, str(x)) for x in (0, 25, 50, 75, 100)],
              [(v, f'{v:.1f}') for v in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0)], grid=True)

    def knee(x, start, plateau, slope, end, fall):
        """A sketch, not data: a quick early drop to a sloping plateau, then a knee to the end voltage."""
        v = plateau - slope * (x - 50) / 50
        v += (start - plateau - slope) * math.exp(-x / 6)
        v -= (plateau - slope - end) * math.exp((x - 100) / fall)
        return v

    plot.curve(plot.points(lambda x: knee(x, 4.2, 3.7, 0.15, 3.0, 4.0), 0, 100))
    plot.curve(plot.points(lambda x: knee(x, 3.45, 3.28, 0.03, 2.5, 2.5), 0, 100), 'w curve dash')
    plot.curve(plot.points(lambda x: knee(x, 1.4, 1.22, 0.04, 1.0, 4.0), 0, 100), 'w curve dots')
    plot.curve(plot.points(lambda x: 1.55 - 0.55 * x / 100 - 0.08 * math.exp((x - 100) / 8), 0, 100))
    text(f, plot.X(30), plot.Y(3.95), 'Li-ion: 4.2 V full, 3.0 V empty', 'start', 't s')
    text(f, plot.X(30), plot.Y(3.42), 'LiFePO4 (dashed): very flat, 3.3 V', 'start', 't s')
    text(f, plot.X(4), plot.Y(1.62), 'alkaline: falls steadily', 'start', 't s')
    text(f, plot.X(40), plot.Y(0.98), 'NiMH (dotted): flat, 1.2 V', 'start', 't s')
    for k, s in enumerate(('A flat curve is easy to', 'power from but hard to', 'read: the voltage hardly',
                           'tells how much is left,', 'so packs count charge', 'with a fuel gauge.', '',
                           'A sloping curve gives', 'a rough gauge for free.')):
        text(f, 650, 50 + 17 * k, s, 'start', 't s')
    return f
