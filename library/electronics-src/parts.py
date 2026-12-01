import math

from books import AOE, OTT, POZAR, sources
from draw import (Figure, Plot, arrow, begin, chassis, circle, dot, end, gate, ground, line, mosfet, path, rail,
                  rect, text, two, wire)
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '20-parts'
TITLE = 'Other parts: crystals, protection, switches, relays, connectors, displays, antennas and batteries'
LEDE = ('The rest of the parts on a board: crystals and oscillators that keep time, the fuses, TVS diodes and '
        'other parts that protect a circuit, switches and relays, connectors and cables, indicators and displays, '
        'antennas, and batteries, each with its variants, ratings and the numbers that decide a choice.')

# Fixed greys, so the drawings read the same in both themes.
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


def sections():
    out = [
        ('crystals', 'Crystals, resonators and oscillators', [
            p('Every clocked circuit needs a reference frequency, and most take it from a <em>quartz crystal</em>: '
              'a thin slice of quartz with electrodes on both faces. Quartz is piezoelectric, so a voltage across '
              'it bends it and bending it makes a voltage; the slice vibrates mechanically at a frequency set by '
              'its size and cut, and electrically it behaves as a resonant circuit of extraordinary quality. Its '
              'Q is 10⁴ to 10⁶, against about a hundred for an inductor and capacitor, so an oscillator built '
              'around it can only run very close to the crystal\'s own frequency.'),
            fig(crystal_fig(), 'Left: the crystal and its model. Right: its reactance near 16 MHz, computed from '
                'the model with the crystal program\'s values. Below fs it is a capacitor; between fs and fp, a '
                'span of under 0.1 %, it is an inductor; above fp a capacitor again.'),
            p('The model has a <em>motional</em> branch, an inductance $L_m$, a tiny capacitance $C_m$ and a '
              'resistance $R_m$ (the ESR) in series, standing for the vibrating quartz, with the electrodes\' '
              'capacitance $C_0$ across it. The branch resonates in series at $f_s$, where the crystal is just '
              'its ESR; $C_0$ then makes a parallel resonance a little higher, at $f_p$. Between the two, the '
              'crystal looks like an inductor, and a <em>parallel-mode</em> oscillator runs there, where the '
              'crystal resonates with the capacitance around it, the <em>load capacitance</em> $C_L$:'),
            eq(r'f_L = f_s \left(1 + \frac{C_m}{2\,(C_0 + C_L)}\right)', 'Crystal frequency under load',
               'the maker calibrates at one stated $C_L$; any other load pulls the frequency'),
            p('So a crystal is ordered for a frequency <em>at</em> a load capacitance, 6 to 20 pF for most, and the '
              'board must give it that load. In the usual Pierce circuit the load is the two capacitors in series '
              'plus the stray capacitance of the pins and traces, 3 to 5 pF:'),
            eq(r'C_L = \frac{C_1\,C_2}{C_1 + C_2} + C_{stray} \qquad C_1 = C_2 = 2\,(C_L - C_{stray})',
               'Crystal load capacitance'),
            fig(pierce_fig(), 'The Pierce oscillator. The chip supplies the inverter and its bias resistor; the board '
                'supplies the crystal, C1 and C2.'),
            p('Getting the load wrong pulls the frequency by the slope of the curve, several ppm per picofarad for '
              'small crystals, more for those with a larger $C_m$. That is how a <em>VCXO</em> works on purpose, '
              'with a varactor as part of the load. The amplifier must also have enough gain to start and keep '
              'the oscillation going against the ESR. Its transconductance must exceed a critical value, and a '
              'margin of five covers the spread of parts and temperature; too little and some boards start late '
              'or not at all, especially cold:'),
            eq(r'g_{m,crit} = 4\,R_m\,(2 \pi f)^{2}\,(C_0 + C_L)^{2} \qquad \mathrm{margin} = \frac{g_m}{g_{m,crit}} '
               r'\ge 5', 'Oscillator critical transconductance',
               'a crystal with lower ESR or lower load capacitance is easier to drive'),
            p('The crystal also has a maximum <em>drive level</em>, the power it may dissipate in its ESR: a few '
              'hundred microwatts for small MHz crystals, under a microwatt for a tuning fork. Overdriving ages '
              'it faster, shifts its frequency and can crack it; a series resistor $R_s$ on the output lowers the '
              'drive:'),
            eq(r'P = I^{2} R_m \qquad I = 2 \pi f\,(C_0 + C_L)\,V_{rms}', 'Crystal drive level',
               '$V_{rms}$: the voltage across the crystal'),
            code_set('crystal', 'Load capacitors, frequency error, critical transconductance and drive level for '
                     'five crystals; pulling of the 16 MHz crystal; and three amplifiers\' margins.'),
            p('How the frequency changes with temperature depends on the angle at which the slice was cut. The '
              '<em>AT cut</em> used for MHz crystals follows a cubic that turns near room temperature, holding '
              'within ±10 to ±30 ppm from −40 to 85 °C. The 32.768 kHz <em>tuning fork</em> used for clocks, '
              'chosen because 2¹⁵ cycles make a second, follows a downward parabola from 25 °C and loses far '
              'more when hot or cold:'),
            eq(r'\frac{\Delta f}{f} = -k\,(T - T_0)^{2}', 'Tuning-fork temperature curve',
               '$k$ about 0.034 ppm/°C²; $T_0$ about 25 °C'),
            fig(tempco_fig(), 'The two cuts over the industrial range. The tuning fork is excellent on a desk and '
                'poor outdoors.'),
            p('A frequency error in parts per million is a time error in the same proportion:'),
            eq(r'\Delta t = \frac{e}{10^{6}}\,t', 'Clock error from frequency error',
               '$e$ in ppm: 20 ppm is 1.73 s a day, about 10.5 minutes a year'),
            p('Real-time clock chips and microcontroller RTCs correct this digitally. Over a window of $2^{n}$ '
              'cycles they add or skip a programmed number of cycles, a step of $1/2^{n}$; after measuring the '
              'error once at production, or tracking temperature, the clock keeps a few ppm:'),
            eq(r'\Delta = \frac{N}{2^{21}} \approx N \times 0.477\ \mathrm{ppm}', 'Digital clock trim',
               '$N$: cycles skipped or added in each 64-second window of a 32.768 kHz clock'),
            code_set('rtc', 'Time error by ppm, the tuning fork over temperature, trim settings for four errors, '
                     'and the trimmed divider in a scaled-down run. The Verilog <code>rtcdiv</code> is the '
                     'hardware.'),
            p('The other parts in the family:'),
            fig(xtal_packages_fig(), 'Timing parts as they appear on boards.'),
            ul('<em>Crystals</em> in metal cans (HC-49) for through-hole boards, and in ceramic SMD packages from '
               '7 × 5 mm down to 1.6 × 1.2 mm; the four-pad ones use two pads for the crystal and two for '
               'ground. Above about 50 MHz, crystals usually run on an <em>overtone</em>, most often the third, and need a '
               'circuit that rejects the fundamental. Tolerance (at 25 °C), stability (over temperature) and '
               '<em>aging</em> (a few ppm in the first year, less after) are separate specifications.',
               '<em>Ceramic resonators</em>: the same idea in a piezoelectric ceramic, with the load capacitors '
               'often built into a three-pin part; cheap and quick to start, but only about ±0.5 % accurate, '
               'enough for a UART but not for USB or a clock.',
               '<em>Crystal oscillators</em> (XO): crystal and amplifier in one package with a logic output and an '
               'enable pin. <em>TCXOs</em> measure temperature and correct the frequency to ±0.5 to ±2 ppm, as GPS '
               'receivers need; <em>VCXOs</em> tune by a control voltage for PLLs; <em>OCXOs</em> keep the crystal '
               'in a small oven at its turning point and reach parts per billion.',
               '<em>MEMS oscillators</em>: a silicon resonator with a PLL, very robust against shock, programmable '
               'to any frequency, with somewhat more jitter than a good crystal.',
               'The 32.768 kHz <em>RTC crystal</em> needs a low-power amplifier, so its gain margin is small: use '
               'the load capacitance the chip maker recommends, short traces, a ground guard, and no flux residue, '
               'which can leak enough to stop it.'),
            p('Most chips multiply the crystal\'s frequency with a PLL; see ' +
              link('18-ics', 'clocks', 'Integrated circuits') + '.'),
        ]),
        ('protection', 'Fuses, PTCs and input protection', [
            p('A <em>fuse</em> is a deliberately weak link: a wire or film that melts when too much current flows '
              'for too long, opening the circuit before a fault starts a fire. It is rated for its current, the '
              'voltage it can interrupt, and its <em>breaking capacity</em>, the largest fault current it can stop '
              'without an arc continuing across it; a mains fuse may need to break 1500 A. It is also '
              'characterized by its melting $I^2t$, the energy that blows it, and by a time–current curve.'),
            fig(fuse_fig(), 'Time to blow against current, as fuse datasheets draw it, on logarithmic scales.'),
            ul('<em>Fast-acting</em> fuses protect parts that fail quickly; <em>time-delay</em> (slow-blow) fuses '
               'tolerate the surge of a motor starting or capacitors charging.',
               'Glass and ceramic cartridges (5 × 20 mm, 6.3 × 32 mm) in holders; SMD fuses from 0402 up for '
               'boards; automotive blade fuses.',
               'A fuse carries its rating only in still air at 25 °C. Run it at no more than about 75 % of its '
               'rating, less when hot, and check its voltage rating covers the circuit.'),
            eq(r'I_{rating} \ge \frac{I_{load}}{0.75\,k_T}', 'Fuse rating with derating',
               '$k_T$: the maker\'s temperature factor, 1 at 25 °C and less above'),
            p('Switching on a capacitive load draws a large, short current, and the fuse must survive it many '
              'thousands of times. Its energy, as the fuse sees it, is:'),
            eq(r'I^{2}t = \frac{V^{2}\,C}{2\,R}', 'Inrush I2t of a capacitor',
               '$C$ charged to $V$ through $R$; for many repeated surges the fuse\'s melting $I^{2}t$ should be about '
               'five times larger'),
            p('A <em>PTC resettable fuse</em> (polyfuse) is a polymer loaded with carbon: when its own heating '
              'warms it past a switching temperature it expands, its resistance jumps a thousandfold, and it '
              'passes only a small current until the fault is removed and it cools. Its <em>hold current</em> is '
              'the most it carries indefinitely and its <em>trip current</em>, about twice that, the least that '
              'trips it; both fall as the surroundings warm, because less heating is needed:'),
            eq(r'I_{hold}(T) = I_{hold}(25\,°C)\,\sqrt{\frac{T_{sw} - T}{T_{sw} - 25\,°C}}', 'PTC fuse hold current',
               '$T_{sw}$: the switching temperature, about 125 °C'),
            p('A PTC trips in milliseconds to seconds, slower than a fuse, and its resistance after tripping is '
              'higher than before. It suits USB ports and battery packs, where faults are common and a '
              'replacement is not. An <em>eFuse</em> is an IC doing the same job with a MOSFET, a current sense '
              'and fast, precise limits; hot-swap controllers add a controlled start-up.'),
            code_set('fuse', 'Fuse ratings for four loads, the inrush I2t of four capacitors, and a PTC\'s hold and '
                     'trip current over temperature.'),
            p('A DC input usually needs more than a fuse:'),
            fig(input_fig(), 'A protected DC input. The order matters: the fuse first, so it opens if anything after '
                'it fails short.'),
            ul('<em>Reverse polarity</em>: a series diode is simple but loses 0.3 to 0.7 V; a P-channel MOSFET in '
               'the positive line, or an N-channel in the negative, loses only $I^2 R_{DS(on)}$; an ideal-diode '
               'controller IC does it with an N-channel MOSFET and also blocks reverse current.',
               '<em>Overvoltage</em>: a TVS clamps short surges; a <em>crowbar</em>, a thyristor fired by a Zener, '
               'shorts the supply on a sustained overvoltage and blows the fuse; an overvoltage-protection IC '
               'disconnects the load with a MOSFET instead.',
               '<em>Inrush</em>: an NTC thermistor in series limits the first surge and then warms to a low '
               'resistance; a MOSFET with a slowly rising gate does it without the loss and resets at once.'),
            p('See also ' + link('09-interfaces', 'protection', 'Interfaces') + ' for protecting single inputs and '
              + link('17-discretes', 'zeners', 'Discretes') + ' for Zener and TVS diodes as devices.'),
        ]),
        ('esd', 'ESD and surge protection', [
            p('A person walking across a carpet can charge to 10 or 15 kV, and the spark when they touch a '
              'connector delivers tens of amperes in a nanosecond. Chips are hurt by a few hundred volts. Their '
              'own small clamp diodes protect them while being handled in a factory with grounding straps, but a '
              'product in use needs protection on everything a user can touch: connectors, buttons, the metal '
              'of a case.'),
            p('The discharge is modelled as a charged capacitor in series with a resistor. Two models matter: the '
              '<em>human body model</em> (HBM, 100 pF and 1.5 kΩ) to which chips are rated, typically 2 kV, and '
              'the IEC 61000-4-2 test (150 pF and 330 Ω) which a product must pass, with test levels up to 8 kV by contact '
              'and 15 kV through the air. The charged-device model (CDM) covers a chip discharging '
              'itself when picked up.'),
            eq(r'I_{peak} \approx \frac{V}{R} \qquad W = \frac{C\,V^{2}}{2}', 'ESD discharge current and energy',
               'the IEC waveform\'s first peak is faster and higher, 3.75 A per kV'),
            fig(esd_wave_fig(), 'The two currents at 8 kV. The IEC curve is a common approximation passing through '
                'the standard\'s three specified points.'),
            p('The parts that protect against it and against slower, larger surges:'),
            ul('<em>TVS diodes</em>: avalanche diodes made to absorb pulses, unidirectional or bidirectional, '
               'rated by their stand-off voltage $V_{RWM}$ (below which they leak only microamperes), breakdown '
               'voltage, clamping voltage at a peak pulse current, and peak pulse power for a standard pulse '
               '(8/20 µs or 10/1000 µs). From 0201 ESD diodes to 5 kW parts for vehicle supplies.',
               '<em>ESD arrays</em> for data lines: steering diodes to the rails and one avalanche diode, with '
               'capacitance down to 0.1 to 0.5 pF so USB 3, HDMI and Ethernet signals pass. The capacitance '
               'loads the line, which matters above a few hundred megahertz.',
               '<em>Varistors</em> (MOVs): zinc-oxide ceramics across mains lines, absorbing large surges but '
               'wearing a little with each one and clamping less tightly than a TVS.',
               '<em>Gas discharge tubes</em>: two electrodes in gas that arc over at a set voltage and then carry '
               'kiloamperes at a few tens of volts; slow to fire, used on telecom and antenna lines with a TVS '
               'behind them. <em>Thyristor surge suppressors</em> crowbar similarly but faster.',
               '<em>Series resistors and ferrite beads</em>, and <em>common-mode chokes</em> on cables, which slow '
               'and limit the current reaching the chip (see ' + link('16-inductors', 'chokes', 'Inductors') +
               ').'),
            fig(tvs_fig(), 'The TVS of the esd program: 5 V stand-off, 6 V breakdown, 0.4 Ω dynamic resistance.'),
            eq(r'V_C = V_{BR} + I_{PP}\,R_{dyn}', 'TVS clamping voltage',
               'the line rises to $V_C$ during the pulse, so the chip must survive that or be behind a resistor'),
            fig(esd_place_fig(), 'Placement. The TVS takes the current to ground at the connector; the resistor '
                'limits what is left to a few milliamperes for the chip\'s clamps.'),
            p('The protection must not spoil the signal. A shunt capacitance $C$ on a 50 Ω line sees the source '
              'and load in parallel, 25 Ω, and a series resistor before a chip pin forms a low-pass filter with '
              'the pin\'s capacitance:'),
            eq(r'f_c = \frac{1}{2 \pi\,R\,C}', 'Shunt capacitance on a line',
               '$R$: 25 Ω for a shunt part on a 50 Ω line, or the series resistor before a chip pin'),
            p('The other immunity tests use the same parts: <em>EFT</em> bursts (IEC 61000-4-4, fast pulses coupled '
              'onto cables from switched inductive loads) and <em>surges</em> (IEC 61000-4-5, 1.2/50 µs voltage and '
              '8/20 µs current waveforms from lightning and switching, kiloamperes on mains). A metal enclosure '
              'bonded to the cable shields, so the discharge runs round the outside, protects best of all.'),
            code_set('esd', 'Peak current and energy for the two models at four voltages, the TVS clamp and the '
                     'current into a chip pin through four resistors, and the bandwidth each costs.'),
        ]),
        ('switches', 'Switches and buttons', [
            p('A mechanical switch is described by its <em>poles</em>, the separate circuits it switches together, '
              'and its <em>throws</em>, the positions each pole can connect to: SPST, SPDT, DPDT and so on. Each '
              'contact is <em>normally open</em> (NO, makes when operated) or <em>normally closed</em> (NC), and a '
              'switch is <em>momentary</em> (springs back) or <em>maintained</em> (stays). Multi-throw rotary '
              'switches are either <em>break-before-make</em>, never joining two positions, or '
              '<em>make-before-break</em>, never leaving the common open, as a meter\'s range switch needs.'),
            fig(switches_fig(), 'Switch symbols. The dashed line ties two poles so they move together.'),
            ul('<em>Tactile switches</em>: the 6 × 6 mm and smaller buttons on boards, a snap dome giving a click; '
               'tens of thousands to a million presses.',
               '<em>Toggle, rocker and slide switches</em> for power and modes; <em>DIP switches</em> for settings '
               'on a board; <em>rotary</em> and <em>thumbwheel</em> switches for selecting a number.',
               '<em>Snap-action microswitches</em> as limit switches in machines, with a lever or roller.',
               '<em>Reed switches</em>: two ferromagnetic reeds sealed in glass, closed by a magnet; fully sealed, '
               'tiny contact resistance, sensitive to shock. <em>Hall-effect switches</em> and optical '
               'interrupters do the same without contacts and never wear.',
               '<em>Membrane keypads</em> and <em>capacitive touch</em> (see ' +
               link('11-badges', 'touch', 'Badges') + '); <em>rotary encoders</em>, which give two quadrature '
               'signals rather than a position (see ' + link('08-robotics', 'encoders', 'Robotics') + ').'),
            p('A switch\'s ratings say what it can break, not just carry. Breaking DC is much harder than AC, '
              'because DC has no zero crossing to put out the arc, so a switch rated 10 A at 250 V AC may be '
              'rated only 1 A at 30 V DC, or less for inductive loads. Contacts made of silver alloys for power '
              'grow a film that only a <em>wetting current</em> of tens of milliamperes punches through; for '
              'logic-level signals, a <em>dry circuit</em>, choose gold-plated contacts. All mechanical contacts '
              '<em>bounce</em> for a millisecond or more, which logic must filter (see ' +
              link('09-interfaces', 'buttons', 'Interfaces') + '). Contact resistance, a few tens of milliohms new, '
              'heats the contact and grows as it wears:'),
            eq(r'P = I^{2} R_{contact}', 'Contact heating'),
            p('Inputs reachable by a finger need ESD protection, and a long cable to a panel switch picks up '
              'noise; a pull-up of a few kilohms rather than the chip\'s weak internal one and a small capacitor '
              'help.'),
        ]),
        ('relays', 'Relays', [
            p('A <em>relay</em> is a switch worked by an electromagnet. Current in its coil pulls an iron armature, '
              'which moves the contacts against a spring. The coil circuit and the contacts are fully isolated, '
              'the contacts have almost no resistance and no leakage, and one relay can switch AC or DC, '
              'microvolts or kilowatts.'),
            fig(relay_fig(), 'A clapper relay in section, and the specifications that matter.'),
            ul('<em>Signal relays</em> with gold contacts, often in DIP or SMD packages, and <em>reed relays</em> '
               '(a reed switch in a coil) for fast, clean, low-level switching in test equipment.',
               '<em>Power relays</em> for 5 to 30 A, and <em>contactors</em> beyond that.',
               '<em>Latching relays</em> stay in either position without power: a pulse on one coil, or a '
               'reversed pulse on a single coil, sets or resets them.',
               '<em>Solid-state relays</em> (SSRs): an LED driving photovoltaic cells that drive MOSFETs, for DC or '
               'AC, or driving a triac or thyristors with zero-cross switching for AC mains. No bounce, no wear and '
               'silent, but they have on-resistance or a voltage drop that heats them, they leak when off, and '
               'they fail short more often than open (see ' + link('17-discretes', 'thyristors', 'Discretes') +
               ').'),
            p('A coil is rated by its voltage and resistance. It must reach its <em>must-operate</em> voltage, '
              'about three quarters of the rating, to pull in, but once closed, the magnetic circuit has no air '
              'gap and the relay holds at far less. Driving the coil with PWM after pull-in saves power as the '
              'square of the duty cycle, because a coil\'s current follows the average voltage:'),
            eq(r'P_{hold} = D^{2}\,\frac{V^{2}}{R}', 'Relay hold power under PWM',
               '$D$: the duty cycle after pull-in; keep the coil above its must-release voltage with margin'),
            p('The coil is an inductor, so switching it off with a transistor needs a path for its current. A '
              'diode across it is the usual answer, but then the current decays slowly, as $L/R$, the armature '
              'lets go late and the contacts open slowly, which shortens their life. A Zener in series with the '
              'diode lets the voltage rise further and stops the current much sooner, at the cost of a higher '
              'voltage on the transistor:'),
            eq(r't = \frac{L}{R} \ln\left(1 + \frac{I\,R}{V_Z + V_D}\right)', 'Relay coil release time',
               'the switch sees the supply plus $V_Z + V_D$'),
            fig(coil_fig(), 'A low-side MOSFET driving a coil, and the coil\'s current after turn-off for three '
                'clamps.'),
            code_set('relay', 'Coil current and power for three relays, release time with four clamps, and the '
                     'pull-in-then-PWM driver. The Verilog <code>relaydrv</code> is the hardware.'),
            p('Contacts switching an inductive load suffer the same kick in reverse: as they part, the load\'s '
              'inductance drives its current across the gap, and an arc forms and erodes them. A capacitor across '
              'the contacts takes the current instead and must be large enough to absorb the load\'s energy; a '
              'resistor in series with it limits the discharge when the contacts close and must not itself make '
              'too large a step when they open:'),
            eq(r'C \ge \frac{L\,I^{2}}{V_{max}^{2}} \qquad \frac{V_{supply}}{I_{close}} \le R \le '
               r'\frac{V_{max}}{I}', 'Contact RC snubber',
               '$V_{max}$: below the gap\'s breakdown, about 300 V in air'),
            fig(snubber_fig(), 'An RC across a contact switching a solenoid, and the contact voltage after it opens.'),
            p('Better still, suppress the load at the load, with a diode across a DC solenoid or an RC or varistor '
              'across an AC one. Lamps draw ten times their running current while their filament is cold, and '
              'motors six or more while starting; choose contacts rated for that kind of load, or larger.'),
            code_set('contacts', 'Contact heating, an RC snubber for three inductive loads, and the surge of three '
                     'kinds of load against a resistive rating.'),
            p('To drive a coil from logic use a transistor or MOSFET with the clamp, or a Darlington array '
              '(ULN2003 style) with clamp diodes built in, or a relay driver IC. Mains wiring on a board needs '
              'creepage and clearance distances between the coil side and the contact side, slots in the board '
              'if necessary, and a relay certified for it.'),
        ]),
        ('connectors', 'Connectors and cables', [
            p('Connectors are where most field failures happen: they loosen, corrode, get plugged in wrongly and '
              'carry static in from outside. A connector is chosen for the job, then for its ratings: current per '
              'contact, voltage, contact resistance, mating cycles, retention, keying and the environment.'),
            fig(connectors_fig(), 'Some connectors found on boards.'),
            ul('<em>Board to wire</em>: crimped housings with latches (the JST- and Molex-style families, 1.25 to '
               '4.2 mm pitch), insulation-displacement (IDC) connectors on ribbon cable, screw and spring '
               'terminal blocks for field wiring.',
               '<em>Board to board</em>: pin headers and sockets at 2.54, 2.0 and 1.27 mm, and fine-pitch '
               'mezzanine connectors for stacking boards.',
               '<em>Flat flexible cable</em> (FFC and FPC) with ZIF connectors for displays and cameras.',
               '<em>Panel and cable connectors</em>: D-sub, circular (M8, M12 and military types), audio jacks '
               '(TRS), banana sockets and binding posts, barrel jacks for DC power.',
               '<em>USB</em>: USB-C has 24 contacts, works either way up, and its CC pins tell each end what the '
               'other is and how much current it may take; USB Power Delivery then negotiates the voltage.',
               '<em>RF connectors</em>, built as transmission lines of 50 Ω (or 75 Ω for video): SMA, BNC, N, and '
               'the tiny U.FL and MHF types inside products, rated for only tens of matings (see ' +
               link('13-transmission-lines', 'discontinuities', 'Transmission lines') + ').'),
            table(['USB-C pins', 'Row A', 'Row B (mirrored)'],
                  ['1 and 12', 'ground', 'ground'],
                  ['2 and 3', 'SuperSpeed TX1+ and TX1−', 'SuperSpeed TX2+ and TX2−'],
                  ['4 and 9', 'VBUS', 'VBUS'],
                  ['5', 'CC1: configuration channel', 'CC2'],
                  ['6 and 7', 'USB 2.0 D+ and D−', 'D+ and D− again, so either way up works'],
                  ['8', 'SBU1, sideband use', 'SBU2'],
                  ['10 and 11', 'SuperSpeed RX2− and RX2+', 'SuperSpeed RX1− and RX1+']),
            p('Ratings for a connector are for one contact in still air; with many contacts carrying current they '
              'warm each other, and the per-contact rating falls, often to 60 or 70 %. Use several pins in '
              'parallel for power, and as many ground pins as power pins. Contact <em>plating</em> matters: gold '
              'for low-level signals and many matings, tin for power and few matings, and never tin against gold, '
              'which corrodes by fretting. High-speed signals need the ground pins arranged between them and a '
              'connector specified for the impedance.'),
            p('Wire is sized by its gauge. In the AWG system each step of six gauges halves the diameter, and the '
              'resistance follows from copper\'s resistivity:'),
            eq(r'd = 0.127\ \mathrm{mm} \times 92^{(36 - n)/39} \qquad R = \frac{\rho\,l}{\pi d^{2}/4}',
               'Wire resistance by gauge', 'ρ = 1.72 × 10⁻⁸ Ω m for copper at 20 °C'),
            p('A supply loses voltage on the way out and back, through both wires and every contact:'),
            eq(r'\Delta V = I\,(2\,R_{wire} + n\,R_{contact})', 'Cable voltage drop',
               'this is why USB Power Delivery raises the voltage rather than the current for more power'),
            code_set('connector', 'Wire resistance by gauge, a USB cable\'s drop at four currents, the loss for six '
                     'Power Delivery contracts, and the pins needed for 10 A.'),
            p('Cables: twisted pairs for differential signals, shielded cable with the shield bonded to the '
              'connector shell all round (not by a pigtail) for anything leaving the enclosure, coax for RF, and '
              'strain relief everywhere. Mark pin 1 on the board, key connectors so they cannot be reversed, and '
              'do not use the same connector for two different things in one product.'),
        ]),
        ('displays', 'Indicators and displays', [
            p('An <em>indicator LED</em> needs a series resistor (or a current source) to set its current; a few '
              'milliamperes is plenty for modern LEDs, which are far brighter than older ones. Its forward voltage '
              'depends on the colour: about 1.2 to 1.5 V for infrared, 1.8 to 2.2 V for red, orange and yellow, '
              'and 2.8 to 3.4 V for green, blue and white made of indium gallium nitride. LEDs come in through-hole '
              'and SMD packages, as light pipes for panels, in bar graphs, and as RGB parts with three dies; '
              'addressable RGB LEDs carry their own driver (see ' +
              link('11-badges', 'addressable', 'Badges') + ').'),
            p('A <em>seven-segment display</em> is eight LEDs, segments a to g and a decimal point, with either '
              'their anodes or their cathodes joined. Several digits are driven by <em>multiplexing</em>: all '
              'digits share the segment lines, and each digit\'s common pin is switched on in turn, fast enough '
              'that the eye sees no flicker, 100 Hz or more for the whole display. Each digit is lit for only $1/N$ '
              'of the time, so the segment current must be $N$ times the average for the same brightness:'),
            eq(r'I_{peak} = N\,I_{avg} \qquad R = \frac{V_{supply} - V_F - V_{drivers}}{I_{peak}}',
               'Multiplexed LED peak current', 'a digit\'s common pin carries up to eight segments at once'),
            fig(sevenseg_fig(), 'A digit, and four digits sharing their segment lines.'),
            code_set('sevenseg', 'The decoder\'s table, the scanner showing 2026, and the currents and resistors for '
                     'one to eight digits. The Verilog <code>segdec</code> and <code>scan4</code> are the '
                     'hardware.'),
            p('For more than a few digits, use a driver chip (the MAX7219 kind), an LED matrix or charlieplexing '
              '(see ' + link('11-badges', 'charlieplexing', 'Badges') + ').'),
            p('Other displays:'),
            ul('<em>Segment LCDs</em> (as in meters and calculators): almost no power, but they must be driven with '
               'AC, never DC, which would destroy them by electrolysis; many microcontrollers have an LCD driver.',
               '<em>Character LCDs</em>, 16 × 2 and 20 × 4 with an HD44780-style controller on a 4- or 8-bit bus, '
               'and small <em>graphic</em> LCDs.',
               '<em>TFT LCDs</em>: colour panels with a thin-film transistor at each pixel and an LED backlight '
               'that needs its own constant-current driver. Small ones (up to about 3.5 in) include a controller '
               'with frame memory and take SPI or an 8- or 16-bit parallel bus; larger ones are streamed over '
               'parallel RGB, LVDS or MIPI DSI. IPS panels keep their colours at an angle; TN panels do not.',
               '<em>OLED</em>: each pixel emits its own light, so black is black and no backlight is needed; small '
               'monochrome OLEDs on I2C or SPI are common, and the emitters age, blue fastest.',
               '<em>E-paper</em>: keeps its image with no power and reads well in sunlight, but takes 0.3 to 2 s '
               'to change and suits labels, signs and readers.',
               '<em>VFDs</em>, glowing vacuum-fluorescent displays, are still found in appliances.'),
            fig(display_fig(), 'The three most common technologies in section.'),
            p('Sizing the interface comes down to bits per second: a frame of $w \\times h$ pixels of $b$ bits, '
              'redrawn $f$ times a second, plus blanking time for streamed panels:'),
            eq(r'R = w\,h\,b\,f', 'Display frame bandwidth',
               'a 320 × 240 panel at 16 bits needs 36.9 Mb/s for 30 frames a second'),
            code_set('display', 'Frame sizes and SPI rates for five small panels, and the pixel clock and DSI lanes '
                     'for five streamed resolutions.'),
        ]),
        ('antennas', 'Antennas', [
            p('An antenna turns a current on a line into a wave in space and back. Its size is set by the '
              'wavelength, $\\lambda = c/f$: 69 cm at 433 MHz, 12.3 cm at 2.44 GHz. The basic forms are the '
              '<em>half-wave dipole</em>, two quarter-wave arms fed in the middle, and the <em>quarter-wave '
              'monopole</em>, one arm over a ground plane that acts as a mirror and supplies the other half. A '
              'printed antenna on FR-4 is shorter than in air because part of its field is in the board:'),
            eq(r'l \approx \frac{\lambda}{4} = \frac{c}{4 f} \qquad l_{PCB} \approx \frac{c}{4 f '
               r'\sqrt{\varepsilon_{eff}}}', 'Quarter-wave antenna length',
               'end effects shorten a real antenna a few per cent more; trim it on the finished board'),
            fig(antennas_fig(), 'A dipole, a monopole and its image in the ground plane, an inverted-F antenna '
                'printed on a board\'s edge, and a chip antenna with its matching network.'),
            p('An antenna is described by its <em>impedance</em> at the feed (about 73 Ω for a dipole, 36 Ω for a '
              'monopole, adjusted to 50 Ω by its shape or a matching network), its <em>radiation pattern</em> and '
              '<em>gain</em> over an isotropic radiator (a dipole has 2.15 dBi, strongest broadside and nothing '
              'along its axis), its <em>efficiency</em>, its <em>bandwidth</em> and its <em>polarization</em>. The '
              'forms on boards:'),
            ul('<em>Printed antennas</em>: the inverted-F, meandered monopoles and loops, free with the board but '
               'needing a clear area with no copper on any layer, at the board\'s edge.',
               '<em>Chip antennas</em>: small ceramic parts that rely on the board\'s ground plane as much as '
               'themselves; follow the maker\'s layout exactly, including the ground clearance.',
               '<em>Modules</em> with a certified antenna, which save the work and the regulatory testing.',
               '<em>External antennas</em> on a U.FL or SMA connector: whips, flexible stick-on antennas, '
               '<em>patch</em> antennas for GPS (circularly polarized), and <em>helical</em> antennas.',
               '<em>Loop coils</em> for NFC at 13.56 MHz, which is magnetic coupling over centimetres, not '
               'radiation.'),
            p('A small antenna is detuned by everything near it: the enclosure, a battery, a hand, a metal table. '
              'Leave a <em>π matching network</em> of three parts' + "'" + ' pads between the radio and the antenna, '
              'measure the match with a network analyser in the finished product, and choose the values then (see '
              + link('13-transmission-lines', 'standing', 'Transmission lines') + ' for matching and VSWR). Keep '
              'the 50 Ω feed line short and controlled in impedance.'),
            p('How far a link reaches follows from a budget. In free space the received power falls with the '
              'square of the distance, as the Friis formula gives:'),
            eq(r'P_r = P_t + G_t + G_r - 20 \log_{10}\left(\frac{4 \pi d}{\lambda}\right)', 'Friis transmission',
               'powers in dBm, gains in dBi; the last term is the free-space path loss'),
            p('Setting the received power equal to the receiver\'s sensitivity plus a fade margin gives the range:'),
            eq(r'd = \frac{\lambda}{4 \pi}\,10^{(P_t + G_t + G_r - S - M)/20}', 'Radio range from a link budget',
               '$S$: the sensitivity; $M$: the margin, 10 dB or more for fading and bodies'),
            p('Ground, walls and bodies cost far more than free space suggests. Above all, the line between the '
              'antennas must be clear not just as a line but as the <em>first Fresnel zone</em>, a long ellipsoid '
              'around it; an obstacle filling it weakens the signal even when the antennas see each other:'),
            eq(r'r = \sqrt{\frac{\lambda\,d_1\,d_2}{d}}', 'Fresnel zone radius',
               '$d_1$ and $d_2$: the distances to each end; $d = d_1 + d_2$'),
            fig(fresnel_fig(), 'The first Fresnel zone, much exaggerated. A hill or roof cutting into it weakens the '
                'link though the line of sight is clear.'),
            code_set('antenna', 'Wavelengths and quarter-wave lengths for five bands, free-space loss, the range of '
                     'four radios, and the Fresnel radius for four links.'),
        ]),
        ('batteries', 'Batteries', [
            p('A <em>primary</em> cell is used once; a <em>secondary</em> cell is recharged. The chemistry sets the '
              'voltage, the energy for the weight, how much current it can deliver, how it behaves cold, how fast '
              'it loses charge on the shelf, and how carefully it must be charged.'),
            table(['Chemistry', 'Nominal V', 'Range', 'Notes'],
                  ['alkaline (AA, AAA)', '1.5', '1.6 to 0.9', 'cheap, high capacity at low current, poor at high; '
                   'can leak'],
                  ['lithium coin (CR2032)', '3.0', '3.2 to 2.0', '225 mAh, 10 to 30 Ω inside: microamperes for years, '
                   'not milliamperes'],
                  ['lithium thionyl chloride', '3.6', 'flat', 'meters and sensors for 10 to 20 years; passivates and '
                   'needs a capacitor for pulses'],
                  ['NiMH', '1.2', '1.4 to 1.0', 'replaces alkaline cells; self-discharges unless low-self-discharge '
                   'type'],
                  ['Li-ion (NMC, LCO)', '3.6 to 3.7', '4.2 to 3.0', 'most energy; needs a protection circuit and '
                   'CC/CV charging; no charging below 0 °C'],
                  ['LiFePO4', '3.2', '3.65 to 2.5', 'safer, longer life, less energy, very flat curve'],
                  ['lead-acid', '2.0 a cell', '2.1 to 1.75', 'heavy and cheap; float-charged for standby'],
                  wide=True),
            fig(discharge_fig(), 'Typical discharge curves. The flat ones need a charge-counting gauge to say what '
                'is left.'),
            p('A cell\'s energy is its capacity times its average voltage. Capacity is rated at a slow discharge, '
              'often over 20 hours (lead-acid) or 5 hours (lithium); at higher currents less of it is delivered, '
              'which Peukert\'s law models with an exponent $k$, about 1.05 for lithium cells and 1.2 to 1.3 for '
              'lead-acid:'),
            eq(r'E = C\,V_{avg}', 'Battery energy'),
            eq(r't = H \left(\frac{C}{I\,H}\right)^{k}', "Peukert's law",
               '$C$: the capacity rated over $H$ hours; $I$: the actual current'),
            p('Every cell has an internal resistance, which rises as it empties and as it gets cold. A pulse of '
              'current pulls the terminal voltage down at once, and a device may reset in the dip though the cell '
              'still holds most of its charge:'),
            eq(r'V = V_{open} - I\,R_{int}', 'Battery voltage sag'),
            p('So a coin cell powering a radio needs a capacitor beside it to supply the transmit burst, and a '
              'low-temperature design must use the cold resistance. Li-ion cells and packs need protection against '
              'overcharge, overdischarge, overcurrent and short circuit, usually a small protection IC and two '
              'MOSFETs in the pack, and a charger that charges at constant current and then constant voltage, '
              'with a thermistor to stop charging when too hot or too cold (see ' +
              link('11-badges', 'charging', 'Badges') + '). Cells come as coins, cylinders (AA, 18650, 21700) and '
              'flat pouches (LiPo), which swell when abused. Never short a cell, solder to it directly without '
              'tabs, or ship lithium cells without following the transport rules.'),
            code_set('cells', 'Energy and specific energy of six cells, Peukert\'s law for two, a coin cell\'s sag '
                     'under a radio burst, and the capacitor that carries it.'),
            p('For average current and battery life with sleep modes, see ' +
              link('09-interfaces', 'battery', 'Interfaces') + '; for supercapacitors, ' +
              link('15-capacitors', 'storage', 'Capacitors') + '.'),
        ]),
        ('choosing', 'Choosing, and common faults', [
            ol('<em>Clocks</em>: a crystal with the load capacitance and ESR the chip maker recommends, load '
               'capacitors calculated, a gain margin of five, and a TCXO where ppm over temperature matter.',
               '<em>Protection</em>: a fuse or PTC on every input from outside, reverse-polarity protection where '
               'a connector can be reversed, a TVS where surges are possible, and ESD protection on everything a '
               'user can touch.',
               '<em>Switches and relays</em>: rated for the load\'s kind, AC or DC, and its surge; gold contacts '
               'for signals; a clamp on every coil and inductive load.',
               '<em>Connectors</em>: current per contact derated, enough ground pins, keyed, with the right '
               'plating, and rated for the mating cycles the product will see.',
               '<em>Displays</em>: the interface bandwidth, the backlight driver, and readability where the '
               'product will be used.',
               '<em>Antennas</em>: a module or a proven layout, the clear area, a matching network, and a test in '
               'the finished enclosure.',
               '<em>Batteries</em>: the chemistry for the temperature range, pulse current and life, the '
               'protection and charging it needs, and the transport rules.'),
            table(['Fault', 'Usual causes'],
                  ['oscillator does not start, or only when touched', 'wrong load capacitors, too little gain for the '
                   'crystal\'s ESR, long traces, flux residue'],
                  ['clock drifts', 'load capacitance wrong, tuning fork used hot or cold, no trim'],
                  ['fuse blows at switch-on', 'inrush I2t too large: time-delay fuse or inrush limiting'],
                  ['chip fails after touching a connector', 'no ESD protection, TVS too far from the connector, long '
                   'ground path'],
                  ['relay contacts weld or wear quickly', 'lamp or capacitive inrush, inductive load without '
                   'suppression, DC beyond the contact\'s rating'],
                  ['relay releases slowly', 'plain diode across the coil: add a Zener'],
                  ['microcontroller resets when a relay or motor switches', 'no clamp, shared ground return, supply '
                   'dips: separate returns, decoupling'],
                  ['intermittent connection', 'connector not latched, tin and gold mated, cable without strain '
                   'relief, contacts overloaded'],
                  ['display flickers', 'multiplex rate too low; SPI too slow for the frame rate'],
                  ['short radio range', 'antenna detuned by the enclosure or ground, no clear area, poor match, '
                   'Fresnel zone blocked'],
                  ['device resets on battery', 'internal resistance in pulses, cold, coin cell overloaded']),
        ]),
    ]
    out.append(sources(out, (
        ('crystals', (f'{AOE} §7.1.6 and §7.1.7 (pp. 443–451)', f'{AOE} §7.1.10 (p. 457)')),
        ('protection', (f'{AOE} §1.6.7 (p. 38)', f'{AOE} §9.13.1 (p. 690)', f'{AOE} §12.4.4 (pp. 823–826)')),
        ('esd', (f'{OTT} §14.3 (pp. 557–571)', f'{OTT} chapter 15 (pp. 580–619)', f'{AOE} §12.1.5 (pp. 804–805)')),
        ('switches', (f'{AOE} §1.9.1 (pp. 56–59)', f'{OTT} §15.5.4 (p. 607)')),
        ('relays', (f'{AOE} §1.9.2 (p. 59)', f'{AOE} §12.7.5 and §12.7.6 (pp. 848–851)',
                    f'{OTT} chapter 7 (pp. 302–326)')),
        ('connectors', (f'{AOE} §1.9.3 (pp. 59–61)',)),
        ('displays', (f'{AOE} §1.9.4 (pp. 61–63)', f'{AOE} §12.5.1 (pp. 829–834)', f'{AOE} §12.5.3 (pp. 836–840)',
                      f'{AOE} §10.6.2 (p. 751)')),
        ('antennas', (f'{POZAR} §14.1 (pp. 658–671)', f'{POZAR} §14.2, "The Friis formula" and "Link budget and '
                                                       'link margin" (pp. 673–675)')),
        ('batteries', (f'{AOE} §9.12 (pp. 686–690)',)),
    ), (f'{AOE}: §1.9, "Other passive components"; §7.1.6 to §7.1.10 on crystal oscillators; §9.12, "Energy '
        'storage: batteries and capacitors"; §12.5 and §12.7 on LEDs, displays and solid-state relays.',
        f'{OTT}: chapter 7, "Contact protection"; §14.3, "Transient immunity"; chapter 15, "Electrostatic '
        'discharge".',
        f'{POZAR}: chapter 14, "Introduction to microwave systems", §14.1 and §14.2.'),
        'The sections also follow manufacturers\' common datasheet practice for crystals, fuses, TVS diodes, relays, '
        'connectors, displays and cells, the IEC 61000-4-2, 61000-4-4 and 61000-4-5 immunity standards, and the '
        'USB Type-C and Power Delivery specifications.'))
    return out
