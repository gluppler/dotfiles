import math

from books import AOE, KANG, PATTERSON, sources
from draw import Figure, Plot, arrow, circle, dff, dimension, dot, ground, line, path, rect, text, two, wire
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '18-ics'
TITLE = 'Integrated circuits, microcontrollers and SoCs'
LEDE = ('Integrated circuits as parts: how chips are made, tested and priced, the kinds on offer, standard logic '
        'families and how to mix them, where a chip\'s power goes, microcontrollers, application processors and '
        'systems on chip, programmable logic, clocks and resets, what sits behind every pin, packages, '
        'reliability, and how to read the documents that come with a chip.')

# Fixed greys for package drawings, shading and the wafer, so they read the same in both themes.
ICS = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-ball{fill:#c8c8c8}'
       '.dk-die{fill:#b4b4b4;stroke:#666;stroke-width:1}.dk-board{fill:#4e4e4e}.dk-solder{fill:#d0d0d0}'
       '.dk-sub{fill:#787878;stroke:#999;stroke-width:1}.dk-lid{fill:#8f8f8f;stroke:#aaa;stroke-width:1}'
       '.dk-under{fill:#5c5c5c}.dk-tim{fill:#d8d8d8;opacity:.5}.dk-wire{fill:none;stroke:#e0e0e0;stroke-width:1.2}'
       '.dk-leg{fill:none;stroke:#a8a8a8;stroke-width:4;stroke-linejoin:round}'
       '.ic-good{fill:#9a9a9a;stroke:#555;stroke-width:.5}.ic-bad{fill:#333;stroke:#666;stroke-width:.5}'
       '.lv-out{fill:#bdbdbd}.lv-in{fill:#747474}.lv-gap{fill:none;stroke:#999;stroke-width:1;stroke-dasharray:3 2}'
       '.dk-shade{fill:#8c8c8c;opacity:.4}')

WAFER, D0 = 17000.0, 0.001   # dollars, defects per square millimetre: the wafer program's numbers


def dies_per_wafer(area, diameter=300.0):
    return int(math.pi * (diameter / 2) ** 2 / area - math.pi * diameter / math.sqrt(2 * area))


def die_yield(area, d0=D0):
    return (1 + d0 * area / 2) ** -2


def fmax(v):
    """The power program's core: clock rate from the alpha-power law, 2.8 GHz at 1.0 V."""
    return 2.8e9 * ((v - 0.35) ** 1.3 / v) / (1 - 0.35) ** 1.3


def leak(v):
    return 0.08 * math.exp((v - 1.0) / 0.3)


def block(f, x, y, w, h, title, sub=None):
    rect(f, x, y, w, h, 'w', 4)
    text(f, x + w / 2, y + h / 2 + (-3 if sub else 4), title)
    if sub:
        text(f, x + w / 2, y + h / 2 + 13, sub, 'middle', 't s')


def wafer_fig():
    f = Figure(900, 320, 'The same defects on two wafers: small dies lose few, large dies lose many')
    f.css.append(ICS)
    seed, defects = 20261202, []
    while len(defects) < 60:
        seed = (seed * 1103515245 + 12345) % 2147483648
        u = seed / 2147483648
        seed = (seed * 1103515245 + 12345) % 2147483648
        v = seed / 2147483648
        x, y = 300 * u - 150, 300 * v - 150
        if x * x + y * y < 145 * 145:
            defects.append((x, y))
    scale, cy = 0.9, 150
    for cx, size in ((150, 10.0), (450, 20.0)):
        circle(f, cx, cy, 150 * scale, 'w')
        good = total = 0
        k = int(150 // size) + 1
        for i in range(-k, k):
            for j in range(-k, k):
                x0, y0 = i * size, j * size
                corners = ((x0, y0), (x0 + size, y0), (x0, y0 + size), (x0 + size, y0 + size))
                if any(a * a + b * b > 147 * 147 for a, b in corners):
                    continue
                total += 1
                bad = any(x0 <= a < x0 + size and y0 <= b < y0 + size for a, b in defects)
                good += 0 if bad else 1
                rect(f, cx + x0 * scale, cy + y0 * scale, size * scale, size * scale, 'ic-bad' if bad else 'ic-good')
        for a, b in defects:
            dot(f, cx + a * scale, cy + b * scale, 1.7)
        text(f, cx, 302, f'{size * size:.0f} mm² dies: {good} of {total} good, {100 * good / total:.0f} %', 'middle', 't s')
    for k, s in enumerate(('300 mm wafers, the same', '60 random defects on each', '(the dots). A die holding a',
                           'defect fails: dark squares.', 'Large dies lose a bigger', 'share to the same defects,',
                           'and more of the edge.')):
        text(f, 640, 80 + 20 * k, s, 'start', 't s')
    return f


def yield_fig():
    f = Figure(900, 290, 'Yield and the cost of a good die against die area, on a 300 mm wafer costing 17000 dollars')
    left = Plot(f, 80, 40, 330, 210, (0, 800), (0, 100))
    left.axes('mm²', 'yield, %', [(a, str(a)) for a in (0, 200, 400, 600, 800)],
              [(y, str(y)) for y in (0, 25, 50, 75, 100)], grid=True)
    for d0 in (0.05, 0.1, 0.2):
        left.curve(left.points(lambda a, d=d0: 100 * die_yield(a, d / 100), 0, 800))
        text(f, left.X(800) + 6, left.Y(100 * die_yield(800, d0 / 100)) + 4, f'{d0:g}/cm²', 'start', 't s')
    left.curve(left.points(lambda a: 100 * math.exp(-D0 * a), 0, 800), 'w dash')
    text(f, left.X(30), left.Y(10), 'dashed: Poisson, 0.1/cm²', 'start', 't s')
    right = Plot(f, 560, 40, 280, 210, (10, 800), (1, 1000), ylog=True)
    right.axes('mm²', 'dollars per good die', [(a, str(a)) for a in (200, 400, 600, 800)],
               [(1, '1'), (10, '10'), (100, '100'), (1000, '1000')], grid=True)
    right.curve(right.points(lambda a: WAFER / (dies_per_wafer(a) * die_yield(a)), 10, 800))
    right.curve(right.points(lambda a: WAFER / dies_per_wafer(a), 10, 800), 'w dash')
    right.mark(400, WAFER / (dies_per_wafer(400) * die_yield(400)), '171 at 400 mm²', 'end', -8, -8)
    text(f, right.X(420), right.Y(60), 'dashed: if every', 'start', 't s')
    text(f, right.X(420), right.Y(60) + 15, 'die were good', 'start', 't s')
    return f


def ic_packages():
    f = Figure(900, 260, 'Integrated circuit packages, not to one scale; the last three are seen from below')
    f.css.append(ICS)
    cy = 100
    cx = 65   # DIP-14
    rect(f, cx - 20, cy - 56, 40, 112, 'dk-body', 2)
    path(f, f'M {cx - 7} {cy - 56} A 7 7 0 0 0 {cx + 7} {cy - 56}', 'w thin')
    for k in range(7):
        y = cy - 46 + 15.3 * k
        rect(f, cx - 28, y - 2.5, 8, 5, 'dk-lead')
        rect(f, cx + 20, y - 2.5, 8, 5, 'dk-lead')
    cx = 185  # SOIC-8
    rect(f, cx - 16, cy - 24, 32, 48, 'dk-body', 2)
    circle(f, cx - 9, cy - 17, 2.2, 'w thin')
    for k in range(4):
        y = cy - 18 + 12 * k
        rect(f, cx - 25, y - 2.5, 9, 5, 'dk-lead')
        rect(f, cx + 16, y - 2.5, 9, 5, 'dk-lead')
    cx = 300  # TSSOP-20
    rect(f, cx - 12, cy - 41, 24, 82, 'dk-body', 2)
    for k in range(10):
        y = cy - 36 + 8 * k
        rect(f, cx - 19, y - 1.6, 7, 3.2, 'dk-lead')
        rect(f, cx + 12, y - 1.6, 7, 3.2, 'dk-lead')
    cx = 425  # LQFP-48
    rect(f, cx - 32, cy - 32, 64, 64, 'dk-body', 2)
    circle(f, cx - 24, cy - 24, 2.4, 'w thin')
    for k in range(12):
        o = -27.5 + 5 * k
        rect(f, cx - 41, cy + o - 1.2, 9, 2.4, 'dk-lead')
        rect(f, cx + 32, cy + o - 1.2, 9, 2.4, 'dk-lead')
        rect(f, cx + o - 1.2, cy - 41, 2.4, 9, 'dk-lead')
        rect(f, cx + o - 1.2, cy + 32, 2.4, 9, 'dk-lead')
    cx = 565  # QFN-32, from below
    rect(f, cx - 30, cy - 30, 60, 60, 'dk-body', 2)
    rect(f, cx - 17, cy - 17, 34, 34, 'dk-lead')
    for k in range(8):
        o = -21 + 6 * k
        rect(f, cx - 30, cy + o - 1.6, 8, 3.2, 'dk-lead')
        rect(f, cx + 22, cy + o - 1.6, 8, 3.2, 'dk-lead')
        rect(f, cx + o - 1.6, cy - 30, 3.2, 8, 'dk-lead')
        rect(f, cx + o - 1.6, cy + 22, 3.2, 8, 'dk-lead')
    cx = 705  # BGA, from below
    rect(f, cx - 42, cy - 42, 84, 84, 'dk-body', 2)
    for i in range(9):
        for j in range(9):
            circle(f, cx - 34 + 8.5 * i, cy - 34 + 8.5 * j, 2.9, 'dk-ball')
    cx = 840  # WLCSP, from below
    rect(f, cx - 17, cy - 17, 34, 34, 'dk-die')
    for i in range(5):
        for j in range(5):
            circle(f, cx - 13 + 6.5 * i, cy - 13 + 6.5 * j, 2.2, 'dk-ball')
    for x, a, b, c in ((65, 'DIP-14', '2.54 mm pitch', 'through-hole'), (185, 'SOIC-8', '1.27 mm', 'gull-wing'),
                       (300, 'TSSOP-20', '0.65 mm', 'fine pitch'), (425, 'LQFP-48', '0.5 mm', 'four sides'),
                       (565, 'QFN-32', '0.5 mm', 'pad beneath'), (705, 'BGA', '0.4 to 1.27 mm', 'balls beneath'),
                       (840, 'WLCSP', '0.35 to 0.5 mm', 'bumped bare die')):
        text(f, x, 196, a, 'middle', 't')
        text(f, x, 214, b, 'middle', 't s')
        text(f, x, 230, c, 'middle', 't s')
    return f


def cross_section():
    f = Figure(900, 300, 'Two packages cut through: a wire-bonded leaded package and a flip-chip BGA under a lid')
    f.css.append(ICS)
    # Leaded package: die on a paddle, wires to the lead frame, all moulded in plastic.
    rect(f, 40, 230, 380, 16, 'dk-board')
    rect(f, 110, 150, 240, 48, 'dk-body', 3)
    rect(f, 185, 178, 90, 6, 'dk-lead')
    rect(f, 195, 167, 70, 11, 'dk-die')
    path(f, 'M 150 178 H 105 L 92 226 H 68', 'dk-leg')
    path(f, 'M 310 178 H 355 L 368 226 H 392', 'dk-leg')
    rect(f, 62, 224, 26, 6, 'dk-solder', 2)
    rect(f, 372, 224, 26, 6, 'dk-solder', 2)
    path(f, 'M 200 167 C 190 138 165 146 150 176', 'dk-wire')
    path(f, 'M 260 167 C 270 138 295 146 310 176', 'dk-wire')
    for label, x, y, tx, ty in (('bond wire', 160, 62, 172, 150), ('mould compound', 330, 62, 330, 154),
                                ('die', 230, 92, 230, 165), ('lead frame', 70, 132, 100, 178)):
        text(f, x, y, label, 'middle', 't s')
        arrow(f, x, y + 6, tx, ty, 'w thin', 5)
    text(f, 30, 212, 'solder', 'start', 't s')
    arrow(f, 52, 216, 66, 225, 'w thin', 5)
    text(f, 230, 268, 'board', 'middle', 't s')
    # Flip-chip BGA: die face down on bumps, underfill, a lid over it, balls to the board.
    rect(f, 480, 250, 390, 16, 'dk-board')
    for k in range(10):
        circle(f, 517 + 35.5 * k, 238, 10, 'dk-solder')
    rect(f, 500, 205, 350, 20, 'dk-sub')
    path(f, 'M 580 205 L 590 194 H 760 L 770 205 Z', 'dk-under')
    for k in range(17):
        circle(f, 596 + 10 * k, 199.5, 3.6, 'dk-solder')
    rect(f, 590, 178, 170, 16, 'dk-die')
    path(f, 'M 510 205 V 148 H 840 V 205 H 828 V 160 H 522 V 205 Z', 'dk-lid')
    rect(f, 590, 160, 170, 18, 'dk-tim')
    for label, x, y, tx, ty in (('lid, or heat spreader', 540, 62, 540, 148), ('die, face down', 840, 62, 754, 186),
                                ('thermal interface', 620, 92, 620, 166), ('bumps, underfill', 700, 122, 690, 198)):
        text(f, x, y, label, 'middle', 't s')
        arrow(f, x, y + 6, tx, ty, 'w thin', 5)
    text(f, 494, 219, 'substrate', 'end', 't s')
    text(f, 494, 242, 'balls', 'end', 't s')
    text(f, 675, 286, 'board', 'middle', 't s')
    return f


def mcu_fig():
    f = Figure(900, 330, 'Inside a microcontroller')
    block(f, 30, 40, 230, 70, 'CPU core', 'Cortex-M or RISC-V')
    block(f, 30, 125, 230, 40, 'debug: SWD or JTAG')
    block(f, 30, 180, 230, 55, 'clocks', 'RC oscillators, crystal, PLL')
    block(f, 30, 250, 230, 55, 'power and reset', 'regulator, brown-out, sleep')
    rect(f, 270, 132, 600, 16, 'w', 3)
    text(f, 570, 144, 'bus matrix', 'middle', 't s')
    wire(f, (260, 75), (285, 75), (285, 132))
    line(f, 260, 145, 270, 145)
    for x, w, a, b in ((300, 170, 'flash', 'program, 32 KB to 2 MB'), (485, 160, 'SRAM', 'data, 8 KB to 1 MB'),
                       (660, 100, 'DMA', 'moves data'), (775, 95, 'boot ROM', 'loaders')):
        block(f, x, 40, w, 60, a, b)
        line(f, x + w / 2, 100, x + w / 2, 132)
    rect(f, 290, 225, 580, 14, 'w', 3)
    text(f, 580, 236, 'peripheral bus', 'middle', 't s')
    wire(f, (278, 148), (278, 232), (290, 232))
    for k, name in enumerate(('GPIO, pin mux', 'timers, PWM', 'ADC, DAC', 'watchdog, RTC')):
        x = 290 + 148 * k
        block(f, x, 180, 136, 35, name)
        line(f, x + 68, 215, x + 68, 225)
    for k, name in enumerate(('UART', 'SPI, I2C, I2S', 'USB, CAN', 'crypto, RNG')):
        x = 290 + 148 * k
        block(f, x, 249, 136, 35, name)
        line(f, x + 68, 239, x + 68, 249)
    text(f, 580, 310, 'every peripheral reaches the pins through the pin multiplexer', 'middle', 't s')
    return f


def soc_fig():
    f = Figure(900, 370, 'Inside an application processor, a system on chip')
    rect(f, 30, 30, 840, 255, 'w thin dash', 8)
    rect(f, 40, 40, 260, 110, 'w', 4)
    text(f, 170, 58, 'CPU cluster')
    for x in (52, 112):
        rect(f, x, 66, 54, 34, 'w thin', 3)
    text(f, 109, 116, '2 big', 'middle', 't s')
    for k in range(4):
        rect(f, 175 + 29 * k, 66, 24, 34, 'w thin', 3)
    text(f, 233, 116, '4 little', 'middle', 't s')
    rect(f, 52, 124, 236, 20, 'w thin', 3)
    text(f, 170, 138, 'shared L3 cache', 'middle', 't s')
    for x, w, a, b in ((315, 120, 'GPU', '3D, compute'), (450, 110, 'NPU', 'neural nets'), (575, 95, 'DSP', 'audio')):
        block(f, x, 40, w, 110, a, b)
        line(f, x + w / 2, 150, x + w / 2, 165)
    block(f, 685, 40, 175, 50, 'ISP', 'camera images')
    block(f, 685, 100, 175, 50, 'video', 'encode, decode')
    line(f, 772, 150, 772, 165)
    line(f, 170, 150, 170, 165)
    rect(f, 40, 165, 820, 18, 'w', 3)
    text(f, 450, 178, 'on-chip interconnect: a coherent network on chip', 'middle', 't s')
    for x, w, a, b in ((40, 160, 'memory controller', 'LPDDR4X, LPDDR5'), (216, 115, 'display', 'MIPI DSI, HDMI'),
                       (347, 145, 'fast I/O', 'PCIe, USB, Ethernet'), (508, 105, 'storage', 'UFS, eMMC, SD'),
                       (629, 110, 'slow I/O', 'UART, SPI, I2C'), (755, 105, 'security', 'boot ROM, keys')):
        block(f, x, 200, w, 70, a, b)
        line(f, x + w / 2, 183, x + w / 2, 200)
    block(f, 40, 310, 210, 45, 'LPDDR DRAM', 'beside it, or stacked on it')
    line(f, 120, 270, 120, 310)
    line(f, 130, 270, 130, 310)
    block(f, 640, 310, 220, 45, 'PMIC', 'a dozen rails, sequenced')
    arrow(f, 750, 310, 750, 288, 'w', 6)
    text(f, 760, 300, 'rails', 'start', 't s')
    text(f, 425, 334, 'everything inside the dashed line is one die', 'middle', 't s')
    return f


def power_fig():
    f = Figure(900, 290, 'One core\'s power against supply voltage, and its energy for each clock cycle')
    left = Plot(f, 80, 40, 330, 210, (0.35, 1.1), (0.001, 3), ylog=True)
    left.axes('V', 'W', [(v / 10, f'{v / 10:.1f}') for v in range(4, 12)],
              [(0.001, '0.001'), (0.01, '0.01'), (0.1, '0.1'), (1, '1')], grid=True)
    left.curve(left.points(lambda v: 0.5e-9 * v * v * fmax(v), 0.36, 1.1))
    left.curve(left.points(lambda v: v * leak(v), 0.36, 1.1), 'w dash')
    text(f, left.X(0.62), left.Y(0.4), 'switching', 'end', 't s')
    text(f, left.X(0.75), left.Y(0.012), 'leakage (dashed)', 'start', 't s')
    right = Plot(f, 540, 40, 300, 210, (0.35, 1.1), (0, 700))
    right.axes('V', 'pJ per cycle', [(v / 10, f'{v / 10:.1f}') for v in range(4, 12)],
               [(e, str(e)) for e in (0, 200, 400, 600)], grid=True)
    right.curve(right.points(lambda v: (0.5e-9 * v * v + v * leak(v) / fmax(v)) * 1e12, 0.36, 1.1))
    right.mark(0.40, 97.4)
    line(f, right.X(0.40), right.Y(345), right.X(0.40), right.Y(115), 'w thin')
    text(f, right.X(0.37), right.Y(430), 'least energy: 97.4 pJ', 'start', 't s')
    text(f, right.X(0.37), right.Y(430) + 15, 'at 0.40 V and 0.25 GHz', 'start', 't s')
    right.mark(1.0, 528.6, '1.0 V, 2.8 GHz', 'end', -8, -8)
    return f


def amdahl_fig():
    f = Figure(900, 290, 'Speed-up against the number of cores, for four parallel fractions')
    plot = Plot(f, 90, 30, 560, 220, (1, 1024), (1, 100), xlog=True, ylog=True)
    plot.axes('cores', 'speed-up', [(n, str(n)) for n in (1, 4, 16, 64, 256, 1024)],
              [(s, str(s)) for s in (1, 2, 5, 10, 20, 50, 100)], grid=True)
    plot.curve([(1, 1), (100, 100)], 'w thin dots')
    text(f, plot.X(40), plot.Y(55), 'every part parallel', 'end', 't s')
    for frac in (0.5, 0.9, 0.95, 0.99):
        plot.curve(plot.points(lambda n, q=frac: 1 / ((1 - q) + q / n), 1, 1024))
        limit = 1 / (1 - frac)
        plot.curve([(1, limit), (1024, limit)], 'w thin dash')
        text(f, plot.X(1024) + 8, plot.Y(1 / ((1 - frac) + frac / 1024)) + 4,
             f'p = {frac:g}: at most {limit:.0f}', 'start', 't s')
    return f


def levels_fig():
    f = Figure(900, 300, 'Guaranteed output levels and accepted input levels of six logic families')
    f.css.append(ICS)

    def y(v):
        return 250 - 40 * v

    line(f, 60, y(0), 60, y(5.2), 'w thin')
    for v in range(6):
        line(f, 56, y(v), 60, y(v), 'w thin')
        text(f, 52, y(v) + 4, f'{v} V', 'end', 't s')
    for k, (name, vol, voh, top, vil, vih, vcc) in enumerate((
            ('74LS, 5 V', 0.5, 2.7, 3.5, 0.8, 2.0, 5.0), ('74HC, 5 V', 0.33, 4.4, 5.0, 1.5, 3.5, 5.0),
            ('74HCT, 5 V', 0.33, 4.4, 5.0, 0.8, 2.0, 5.0), ('74LVC, 3.3 V', 0.4, 2.4, 3.3, 0.8, 2.0, 3.3),
            ('MCU, 3.3 V', 0.4, 2.9, 3.3, 0.99, 2.31, 3.3), ('74LVC, 1.8 V', 0.45, 1.35, 1.8, 0.63, 1.17, 1.8))):
        x = 110 + 128 * k
        rect(f, x, y(vol), 24, y(0) - y(vol), 'lv-out')
        rect(f, x, y(top), 24, y(voh) - y(top), 'lv-out')
        rect(f, x + 34, y(vil), 24, y(0) - y(vil), 'lv-in')
        rect(f, x + 34, y(vcc), 24, y(vih) - y(vcc), 'lv-in')
        rect(f, x + 34, y(vih), 24, y(vil) - y(vih), 'lv-gap')
        text(f, x + 12, 270, 'out', 'middle', 't s')
        text(f, x + 46, 270, 'in', 'middle', 't s')
        text(f, x + 29, 288, name, 'middle', 't s')
    return f


def lut_fig():
    f = Figure(900, 320, 'A logic element of an FPGA, and the fabric it repeats across')
    f.css.append(ICS)
    init = 0xE8E8
    for k in range(16):
        yk = 36 + 14 * k
        rect(f, 40, yk, 12, 12, 'w thin')
        text(f, 34, yk + 10, str(init >> k & 1), 'end', 't s')
        line(f, 52, yk + 6, 90, yk + 6, 'w thin')
    text(f, 40, 24, '16 bits', 'start', 't s')
    path(f, 'M 90 30 L 140 78 L 140 218 L 90 266 Z')
    text(f, 146, 74, 'multiplexer', 'start', 't s')
    for k in range(4):
        x = 100 + 10 * k
        line(f, x, 266 - (x - 90) * 48 / 50, x, 290, 'w thin')
    text(f, 115, 306, 'inputs a0 to a3', 'middle', 't s')
    pins = dff(f, 250, 160, 'flip-flop')
    wire(f, (140, pins['D'][1]), pins['D'])
    dot(f, 180, pins['D'][1])
    wire(f, (180, pins['D'][1]), (180, 100), (330, 100))
    wire(f, (150, pins['CLK'][1]), pins['CLK'])
    text(f, 150, pins['CLK'][1] + 20, 'clock', 'start', 't s')
    path(f, 'M 330 88 L 350 100 L 350 222 L 330 234 Z')
    wire(f, pins['Q'], (330, pins['Q'][1]))
    line(f, 340, 228, 340, 262, 'w thin')
    text(f, 340, 276, 'one more bit', 'middle', 't s')
    wire(f, (350, 161), (405, 161))
    arrow(f, 395, 161, 410, 161, 'w', 6)
    text(f, 414, 165, 'out', 'start', 't s')
    rect(f, 470, 30, 410, 260, 'w thin', 4)
    for i in range(11):
        for j in range(7):
            x, yy = 488 + 35 * i, 46 + 33 * j
            if i == 4:
                if j % 2 == 0 and j < 6:
                    rect(f, x, yy, 22, 55, 'dk-lead', 2)
            elif i == 8:
                rect(f, x, yy, 22, 22, 'dk-body', 2)
            else:
                rect(f, x, yy, 22, 22, 'w thin', 2)
    for i in range(20):
        rect(f, 482 + 20 * i, 33, 10, 5, 'dk-lead')
        rect(f, 482 + 20 * i, 282, 10, 5, 'dk-lead')
    for x, label in ((540, 'logic elements'), (639, 'block RAM'), (779, 'DSP'), (850, 'I/O ring')):
        text(f, x, 306, label, 'middle', 't s')
    return f


def pll_fig():
    f = Figure(900, 230, 'A PLL multiplying a 25 MHz crystal to 168 MHz')
    two(f, 'X', (30, 90), (80, 90), None, None)
    text(f, 55, 70, '25 MHz', 'middle', 't s')
    block(f, 100, 70, 60, 40, '÷ M')
    block(f, 200, 62, 145, 56, 'phase and', 'frequency detector')
    block(f, 385, 62, 130, 56, 'charge pump', 'and loop filter')
    block(f, 555, 62, 110, 56, 'VCO', '100 to 432 MHz')
    block(f, 720, 70, 60, 40, '÷ P')
    for x1, x2, label in ((80, 100, None), (160, 200, '1 MHz'), (345, 385, None), (515, 555, None),
                          (665, 720, '336 MHz'), (780, 840, '168 MHz')):
        arrow(f, x1, 90, x2, 90, 'w', 6)
        if label:
            text(f, (x1 + x2) / 2, 82, label, 'middle', 't s')
    text(f, 848, 94, 'out', 'start', 't s')
    dot(f, 690, 90)
    wire(f, (690, 90), (690, 170), (515, 170))
    block(f, 385, 150, 130, 40, '÷ N')
    wire(f, (385, 170), (272, 170))
    arrow(f, 272, 170, 272, 118, 'w', 6)
    text(f, 600, 145, 'M = 25, N = 336, P = 2', 'middle', 't s')
    text(f, 265, 140, '1 MHz', 'end', 't s')
    text(f, 437, 216, 'the loop holds the divided VCO in step with the divided crystal', 'middle', 't s')
    return f


def divider_fig():
    f = Figure(900, 250, 'Dividing a clock by 3 with a 50 % duty cycle, as the divider program and its hardware do')
    f.css.append(ICS)
    count, a, b = 0, 1, 0
    rows = {'clock': [], 'a': [], 'b': [], 'out': []}
    counts = []
    for h in range(24):
        if h % 2 == 0:
            count = 0 if count == 2 else count + 1
            a = 1 if count < 2 else 0
            counts.append(count)
        else:
            b = a
        for name, v in (('clock', 1 - h % 2), ('a', a), ('b', b), ('out', a & b)):
            rows[name].append(v)
    x0, w = 110, 22
    for h, v in enumerate(rows['out']):
        if v:
            rect(f, x0 + h * w, 36, w, 196, 'dk-shade')
    for name, base in (('clock', 60), ('a', 120), ('b', 170), ('out', 220)):
        levels = [18 * v for v in rows[name]]
        text(f, x0 - 10, base - 4, name, 'end', 't s')
        points = [(x0, base - levels[0])]
        for k in range(1, 24):
            if levels[k] != levels[k - 1]:
                points += [(x0 + k * w, base - levels[k - 1]), (x0 + k * w, base - levels[k])]
        points.append((x0 + 24 * w, base - levels[-1]))
        wire(f, *points)
    text(f, x0 - 10, 86, 'count', 'end', 't s')
    for k, c in enumerate(counts):
        text(f, x0 + 2 * k * w + w, 86, str(c), 'middle', 't s')
    for k, s in enumerate(('divide by 3:', 'a: high 2 of 3 clocks', 'b: a, half a clock later', 'out = a AND b:',
                           'high 1.5 of 3 clocks (shaded)')):
        text(f, 660, 80 + 22 * k, s, 'start', 't s')
    return f


def io_fig():
    f = Figure(900, 320, 'An I/O cell: what stands between a chip\'s logic and its pad')
    line(f, 300, 60, 720, 60)
    text(f, 292, 64, 'VDD', 'end', 't s')
    line(f, 300, 240, 740, 240)
    text(f, 292, 244, 'VSS', 'end', 't s')
    line(f, 340, 40, 340, 262, 'w thin dash')
    text(f, 330, 155, 'to the core', 'end', 't s')
    text(f, 330, 209, 'from the core', 'end', 't s')
    rect(f, 760, 140, 22, 22)
    text(f, 771, 132, 'pad')
    wire(f, (560, 151), (760, 151))
    dot(f, 560, 151)
    dot(f, 620, 151)
    dot(f, 680, 151)
    two(f, 'D', (680, 151), (680, 60))
    two(f, 'D', (680, 240), (680, 151))
    dot(f, 680, 60)
    dot(f, 680, 240)
    text(f, 694, 108, 'ESD clamp', 'start', 't s')
    text(f, 694, 202, 'ESD clamp', 'start', 't s')
    two(f, 'R', (620, 151), (620, 60), None, 'pull-up', side=-1)
    dot(f, 620, 60)
    two(f, 'R', (560, 151), (480, 151), None, None)
    path(f, 'M 470 137 L 440 151 L 470 165 Z')
    wire(f, (480, 151), (470, 151))
    arrow(f, 440, 151, 350, 151, 'w', 6)
    text(f, 455, 128, 'input buffer', 'middle', 't s')
    wire(f, (350, 209), (470, 209))
    path(f, 'M 470 195 L 500 209 L 470 223 Z')
    wire(f, (500, 209), (560, 209), (560, 151))
    text(f, 485, 186, 'driver', 'middle', 't s')
    wire(f, (720, 240), (740, 240))
    two(f, 'L', (740, 240), (740, 290))
    ground(f, 740, 290)
    text(f, 728, 272, 'bond wire and lead, a few nH', 'end', 't s')
    text(f, 756, 312, 'board', 'start', 't s')
    return f


def bathtub_fig():
    f = Figure(900, 280, 'The failure rate over a part\'s life, and how temperature speeds up failure')
    left = Plot(f, 70, 40, 330, 190, (0, 10), (0, 1))
    left.axes('time', 'failure rate')
    left.curve(left.points(lambda t: 0.55 * math.exp(-t / 0.6) + 0.12 + 0.04 * math.exp((t - 7) / 0.9), 0, 10))
    text(f, left.X(0.5) + 4, left.Y(0.62), 'infant mortality', 'start', 't s')
    text(f, left.X(5), left.Y(0.3), 'random failures: the FIT rate', 'middle', 't s')
    text(f, left.X(9.1), left.Y(0.82), 'wear-out', 'end', 't s')
    right = Plot(f, 520, 40, 300, 190, (25, 150), (0.01, 10000), ylog=True)
    right.axes('T_J, °C', 'acceleration from 55 °C', [(t, str(t)) for t in (25, 50, 75, 100, 125, 150)],
               [(0.01, '0.01'), (1, '1'), (100, '100'), (10000, '10⁴')], grid=True)
    k = 8.617333e-5
    for ea in (0.5, 0.7, 1.0):
        right.curve(right.points(lambda t, e=ea: math.exp(e / k * (1 / 328.15 - 1 / (t + 273.15))), 25, 150))
        text(f, right.X(150) + 6, right.Y(math.exp(ea / k * (1 / 328.15 - 1 / 423.15))) + 4, f'{ea:g} eV', 'start', 't s')
    right.mark(125, 77.6)
    line(f, right.X(125) - 2, right.Y(77.6) - 4, right.X(125) - 10, right.Y(77.6) - 26, 'w thin')
    text(f, right.X(125) - 12, right.Y(77.6) - 30, '78 at 125 °C', 'end', 't s')
    return f


def sections():
    out = [
        ('what', 'What an integrated circuit is', [
            p('An integrated circuit is a complete circuit made at once on one piece of silicon, the <em>die</em> '
              'or <em>chip</em>. The transistors are built into the surface of the crystal; above them, layers of '
              'metal wiring, separated by insulating glass, connect them. Simple chips have two to four layers of '
              'wiring, processors more than a dozen. Every transistor and wire is made by the same sequence of '
              'steps, so a million transistors cost little more to make than one, and wires a few tens of '
              'nanometres long are fast and use little energy. That is the whole economic case for integration.'),
            p('The count of transistors has grown from a few dozen in the first logic chips of the early 1960s to '
              'tens of billions now. The old names for the steps along the way are still met: SSI (small-scale '
              'integration, a few gates), MSI (counters and decoders, hundreds of transistors), LSI (thousands, '
              'the first microprocessors) and VLSI (from hundreds of thousands up). In 1965 Gordon Moore noticed '
              'that the number of components on the most economical chip was doubling every year, and in 1975 '
              'revised the pace to every two years, roughly what happened for the next forty:'),
            eq(r'N(t) = N_0 \cdot 2^{(t - t_0)/T} \qquad T \approx 2\ \mathrm{years}', "Moore's law",
               'an observation about economics and engineering effort, not physics; the pace has slowed since '
               'about 2010'),
            p('Shrinking the transistors once improved everything together. Scaling every dimension and the supply '
              'voltage by the same factor made each transistor smaller, faster and lower in power, with the power '
              'per square millimetre unchanged: <em>Dennard scaling</em>. In the mid-2000s the voltage stopped '
              'falling, at around 1 V, because transistors with lower thresholds leak too much when off. Since then '
              'each shrink brings more transistors but not proportionally less power each, so clock rates have '
              'stayed at 3 to 5 GHz and the extra transistors have gone into more cores, larger caches and '
              'specialised blocks instead. <a href="#power">Power</a> is now the limit on what a chip can do.'),
            p('Processes are named by a <em>node</em>: 180 nm, 28 nm, 7 nm, 3 nm. The name once matched the '
              'length of the transistor\'s gate; below about 28 nm it is a label for a generation, and the '
              'smallest metal pitches of a "3 nm" process are over 20 nm. The transistor itself changed shape '
              'along the way: flat (<em>planar</em>) transistors gave way at about 22 to 16 nm to the '
              '<em>FinFET</em>, whose channel is a thin vertical fin wrapped by the gate on three sides, and at '
              'about 3 to 2 nm to <em>gate-all-around</em> transistors, stacks of thin sheets surrounded by the '
              'gate. Wrapping the gate round the channel gives it better control, so the transistor turns off more '
              'completely. Not every chip wants the newest node: analog, power and high-voltage chips and most '
              'microcontrollers are made on 40 to 180 nm processes, which are cheaper, mature and better at '
              'withstanding volts.'),
            p('For a board designer an integrated circuit replaces hundreds or thousands of discrete parts with one, '
              'and changes the job: supplying it with clean power, a clock, a reset, signals at the right levels '
              'and a way to get its heat out. The rest of this chapter is about that job.'),
        ]),
        ('making', 'Making, testing and pricing chips', [
            p('Silicon is purified to better than one impurity atom in a billion, melted, and drawn from the melt '
              'as a single crystal, an ingot 300 mm across and a metre or two long. It is sliced into wafers '
              'under a millimetre thick and polished flat. Then the wafer goes through the fab:'),
            ol('<em>Front end of line</em>: the transistors. Hundreds of steps repeat a cycle: lay down or grow a '
               'film, coat it with light-sensitive resist, expose a pattern from a mask, develop, and etch the film '
               'or implant atoms where the resist is open. Patterns are printed with deep-ultraviolet light of '
               '193 nm, several exposures per layer for fine features, and at the leading edge with extreme '
               'ultraviolet of 13.5 nm.',
               '<em>Back end of line</em>: the wiring. Layers of copper in trenches cut into insulating glass, '
               'joined by vias, from narrow local wires at the bottom to thick power and clock wires at the top, '
               'finished with bond pads or bumps.',
               '<em>Wafer test</em>: a probe card touches every die\'s pads, and a tester runs each through '
               'functional and parametric tests, recording which dies are good in a wafer map.',
               '<em>Dicing and assembly</em>: the wafer is sawn apart, the good dies are attached to package '
               'substrates or lead frames, connected, and sealed (see <a href="#packages">packages</a>).',
               '<em>Final test</em>: each packaged part is tested again, often hot and cold, sometimes burned in '
               'at high temperature and voltage to weed out weak parts, and sorted by speed or leakage into '
               'grades. That sorting is <em>binning</em>: the same die may sell as several products.'),
            p('From bare wafer to packaged chip takes two to four months. A leading-edge fab costs over 20 billion '
              'dollars and a set of masks for one design millions of dollars at advanced nodes, which is why custom '
              'chips only pay off in large volumes and why most products use standard chips.'),
            p('A round wafer holds rectangular dies, and the partial dies round the edge are wasted. For dies of '
              'area $A$ on a wafer of diameter $d$:'),
            eq(r'N \approx \frac{\pi (d/2)^2}{A} - \frac{\pi d}{\sqrt{2A}}', 'Dies per wafer',
               'the second term counts the dies lost round the edge'),
            p('Defects, a speck of dust or a flaw in one of the hundreds of steps, spoil the dies they land on. '
              'With $D_0$ defects per unit area scattered at random, the chance a die escapes them all falls '
              'exponentially with its area. Real defects cluster, which leaves more dies untouched, and a model '
              'with clustering is used instead:'),
            eq(r'Y = \left(1 + \frac{D_0 A}{\alpha}\right)^{-\alpha} \qquad \alpha \approx 2 \qquad '
               r'Y_{Poisson} = e^{-D_0 A}', 'Die yield',
               r'mature processes reach $D_0$ of 0.05 to 0.2 defects per cm²; new ones start far higher'),
            p('The wafer costs the same whatever is on it, so each good die costs:'),
            eq(r'C_{die} = \frac{C_{wafer}}{N\,Y}', 'Cost per die',
               'add test and package costs, and divide by the yield of those steps too'),
            fig(wafer_fig(), 'The same 60 defects on wafers of 100 mm² and 400 mm² dies. Each defect kills '
                'whichever die it lands on; the larger dies lose a bigger share.'),
            fig(yield_fig(), 'Left: yield falls with area, faster at higher defect densities. Right: so the cost of '
                'a good die rises faster than its area: four times the area costs nearly six times as much.'),
            p('That steep cost of large dies drives several practices. Memories carry spare rows and columns, '
              'switched in by fuses at test to repair defects. Processors are sold with a faulty core or a slice of '
              'cache disabled. And large designs are split into <em>chiplets</em>: several smaller dies, each '
              'tested before assembly, joined in one package through a silicon interposer or a fine-pitch '
              'substrate. Chiplets also let each part use the best process for it, logic on the newest node and '
              'I/O on an older, cheaper one.'),
            p('Defects are not the only loss. Every step varies a little from wafer to wafer and across a wafer, '
              'so transistors come out slightly faster or slower, leakier or tighter. Designers check that a chip '
              'works at the <em>corners</em>: slow transistors at the lowest voltage and highest temperature, fast '
              'ones at the highest voltage, and so on. A chip that fails only at a corner is a <em>parametric</em> '
              'yield loss, and the sorting into speed grades is the other side of the same spread.'),
            code_set('wafer', 'Dies per wafer, yield by both models and the cost of a good die for five die sizes; '
                     'one large die against four chiplets; and Moore\'s law, doubling every two years.'),
        ]),
        ('kinds', 'The kinds of integrated circuit', [
            table(['Kind', 'What it does', 'Examples'],
                  ['standard logic', 'gates, flip-flops, buffers, shift registers, level translators',
                   '74HC00, 74LVC1G08, 74HC595, 74LVC8T245'],
                  ['analog', 'amplify, compare, filter, reference', 'op-amps, comparators, voltage references, '
                   'instrumentation amplifiers; see ' + link('05-opamps', 'real', 'Op-amps')],
                  ['data converters', 'between analog and digital', 'ADCs and DACs from 8 to 32 bits; see ' +
                   link('07-signals', 'adc', 'Signals')],
                  ['power management', 'make and control supply rails', 'linear and switching regulators, PMICs, '
                   'battery chargers, supervisors, load switches, gate drivers'],
                  ['interface', 'drive and receive signals between boards and systems', 'RS-485, CAN and USB '
                   'transceivers, Ethernet PHYs, ESD arrays, digital isolators'],
                  ['clocks and timing', 'make and distribute clocks', 'oscillators, PLL clock generators, clock '
                   'buffers, real-time clocks'],
                  ['memory', 'store data', 'SRAM, DRAM, flash, EEPROM; chapter 19'],
                  ['programmable logic', 'digital circuits defined after manufacture', 'CPLDs, FPGAs; see '
                   '<a href="#fpga">below</a>'],
                  ['microcontrollers', 'a small computer on one chip', 'AVR, PIC, Arm Cortex-M, RISC-V parts'],
                  ['processors and SoCs', 'run an operating system with external memory', 'application processors '
                   'in phones, single-board computers, routers, PCs'],
                  ['ASICs and ASSPs', 'custom chips; standard products for one job', 'a USB-to-serial bridge, a '
                   'Wi-Fi chip, a motor controller, a display driver'],
                  ['RF and wireless', 'transmit and receive radio', 'transceivers, low-noise and power amplifiers, '
                   'Bluetooth and Wi-Fi radios, GNSS receivers'],
                  ['sensors', 'turn the world into signals', 'MEMS accelerometers and gyroscopes, pressure, '
                   'temperature and image sensors'], wide=True),
            p('An <em>ASIC</em> (application-specific integrated circuit) is designed for one customer\'s product. '
              'An <em>ASSP</em> (application-specific standard product) is designed for one job but sold to '
              'everyone, which is most of the chips on a typical board. The line between a microcontroller and a '
              'processor is the operating system: a microcontroller runs one program from its own flash, with no '
              'or a small real-time operating system; a processor has a memory management unit and external DRAM '
              'and runs Linux, Android, Windows or similar.'),
            p('For digital work the choice is between standard logic, programmable logic, a microcontroller and a '
              'custom chip. Standard logic is right for glue: a level shift, an inverter, a buffer. Programmable '
              'logic suits fast parallel work, odd interfaces and many pins at once. A microcontroller suits '
              'anything sequential, slow by hardware standards, or likely to change. A custom chip only pays when '
              'millions will be made.'),
        ]),
        ('logic', 'Standard logic families', [
            p('The 74-series numbering began with bipolar TTL (transistor-transistor logic) in the 1960s and '
              'outlived it: the same function numbers are still made in modern CMOS families. A short history '
              'explains the levels met today:'),
            ul('<em>TTL</em> (7400, then 74LS, 74ALS, 74F): bipolar, 5 V. An input reads LOW below 0.8 V and HIGH '
               'above 2.0 V; the output\'s HIGH is only about 3.5 V, guaranteed 2.7 V. Inputs draw current when LOW, '
               'so an output can drive only so many of them (its <em>fan-out</em>, about 10).',
               '<em>ECL</em> (emitter-coupled logic): bipolar and very fast, with a swing under 1 V and high '
               'power; its descendants survive as the differential clock and data standards PECL and LVPECL.',
               '<em>4000-series CMOS</em>: 3 to 15 V and nearly no static current, but slow, a few MHz.',
               '<em>74HC</em> (high-speed CMOS): TTL speed and pinouts with CMOS power, 2 to 6 V. Its input '
               'thresholds are fractions of the supply, 30 % and 70 %, so at 5 V it needs 3.5 V for a HIGH, more '
               'than TTL or a 3.3 V part guarantees. <em>74HCT</em> is the same with TTL thresholds, for mixing.',
               '<em>74AC/ACT</em>: faster and stronger than HC, with sharper edges and more ground bounce.',
               '<em>Low-voltage CMOS</em>: <em>74LVC</em> (1.65 to 3.6 V, outputs of 24 mA, inputs that tolerate '
               '5.5 V at any supply), <em>74AHC</em>, <em>74ALVC</em>, <em>74AUC</em> (down to 0.8 V), and '
               '<em>74AUP</em> for the least power. Most new designs use these.',
               '<em>Differential</em> signalling, <em>LVDS</em> and its relatives, for speeds above a few hundred '
               'megabits per second: a 350 mV swing across a 100 Ω pair.'),
            p('A part number spells out what it is. In SN74LVC1G08DBVR: SN is the maker\'s prefix; 74 the '
              'commercial temperature range (54 meant military); LVC the family; 1G a single gate (2G two, 3G '
              'three); 08 the function; DBV the package code, here SOT-23-5; and R tape and reel. The function '
              'numbers are shared across families and makers:'),
            table(['Number', 'Function', 'Number', 'Function'],
                  ['00', 'quad 2-input NAND', '125', 'quad buffer with three-state outputs'],
                  ['02', 'quad 2-input NOR', '138', '3-to-8 decoder'],
                  ['04', 'hex inverter', '164, 595', 'serial-in, parallel-out shift registers'],
                  ['08', 'quad 2-input AND', '165', 'parallel-in, serial-out shift register'],
                  ['14', 'hex Schmitt-trigger inverter', '244, 245', 'octal buffer, octal bus transceiver'],
                  ['32', 'quad 2-input OR', '573, 574', 'octal latch, octal register'],
                  ['74', 'dual D flip-flop', '4053, 4066', 'analog multiplexers and switches'],
                  ['86', 'quad 2-input XOR', '1G, 2G, 3G', 'one, two or three gates in a tiny package']),
            p('Single-gate parts in SOT-23 and SC-70 packages, sometimes called <em>little logic</em>, put one gate '
              'exactly where it is needed instead of routing to a shared quad package.'),
            p('Two families can be joined directly when every guaranteed output level falls inside the input '
              'range the receiver promises to read correctly, and when the driver cannot push the receiver\'s pin '
              'beyond what it tolerates:'),
            eq(r'V_{OH,min} \ge V_{IH,min} \qquad V_{OL,max} \le V_{IL,max} \qquad V_{out,max} \le V_{in,abs\,max}',
               'Logic family compatibility', 'the margins left over are the noise margins; see ' +
               link('06-digital', 'levels', 'Digital logic')),
            fig(levels_fig(), 'For each family, light bars are the output levels it guarantees and dark bars the input '
                'levels it promises to read; between the dark bars, dashed, an input may read either way. A 3.3 V '
                'output never reaches 74HC\'s HIGH band at 5 V, but reaches 74HCT\'s easily.'),
            p('The usual fixes: drive 5 V CMOS from 3.3 V through an HCT part, which has TTL thresholds; feed '
              '5 V signals into 3.3 V logic through a part with 5 V tolerant inputs, such as LVC, powered at '
              '3.3 V; and join 1.8 V to 3.3 V through a level translator with two supplies. Translators come with '
              'a direction pin (the 74LVC8T245 kind), with automatic direction for push-pull signals, or built for '
              'open-drain buses such as I2C; a single MOSFET also works for I2C. See ' +
              link('09-interfaces', 'levels', 'Interfaces') + '.'),
            p('Three habits avoid most trouble with CMOS logic. Tie every unused input high or low: a floating '
              'input drifts to mid-supply, where both its transistors conduct, drawing current and sometimes '
              'oscillating. Never connect two push-pull outputs together, and never let two three-state drivers '
              'drive a bus at once (<em>contention</em>). And feed slow or noisy edges only into Schmitt-trigger '
              'inputs: an ordinary input lingering near its threshold can switch many times and draw current while '
              'it does.'),
            code_set('levels', 'Which of seven families can drive which, checked level by level, and the margins '
                     'left in four pairs.'),
        ]),
        ('power', 'Where a chip\'s power goes', [
            p('A CMOS gate draws almost no current while it sits still. Its power goes in three ways:'),
            ul('<em>Switching</em>. Each time a node rises, the supply charges its capacitance $C$, the gates it '
               'drives, its wiring and its own drains, through the pull-up transistors, which dissipate half the '
               'energy $CV^2$ drawn. When it falls, the pull-down transistors dissipate the stored half. The energy '
               'depends only on the capacitance and voltage, not on how strong the transistors are. Since only some '
               'nodes switch each cycle, an <em>activity factor</em> $\\alpha$ takes the average.',
               '<em>Short circuit</em>. While an input passes through mid-supply both transistors are briefly on '
               'and current flows straight through. It grows with slow input edges and is usually a tenth or so of '
               'the switching power in a well-designed chip.',
               '<em>Leakage</em>. Off transistors are not quite off: current creeps under the gate below threshold, '
               'tunnels through the thin gate oxide, and leaks across reverse-biased junctions. Subthreshold '
               'leakage rises about tenfold for every 60 to 100 mV the threshold is lowered, and it rises steeply '
               'with temperature, so a hot chip leaks more, which heats it more. In a fast chip on a modern process '
               'it can be a third or more of the total.'),
            eq(r'P = \alpha\,C\,V^2 f + V\,I_{leak} + P_{sc}', 'Chip power',
               r'$\alpha C$: the capacitance switched each clock cycle, on average'),
            p('Lowering the voltage cuts switching power with its square, but slows the transistors, because '
              'they deliver less current with less gate drive above their threshold $V_T$. A good fit for modern '
              'short-channel transistors is the alpha-power law:'),
            eq(r'f_{max} \propto \frac{(V - V_T)^{a}}{V} \qquad a \approx 1.2\ \mathrm{to}\ 1.5', 'Alpha-power law',
               'a = 2 for the long-channel square law; velocity saturation lowers it'),
            p('Divide power by frequency and the energy each clock cycle costs appears:'),
            eq(r'E = \frac{P}{f} = \alpha C V^2 + \frac{V\,I_{leak}}{f}', 'Energy per operation',
               'switching energy falls with the voltage squared; leakage energy grows as the cycles get slower'),
            fig(power_fig(), 'The power program\'s core. Left: switching power falls steeply with voltage, leakage '
                'more gently. Right: energy per cycle falls with voltage too, until near threshold the slow cycles '
                'let leakage take over, leaving a voltage of least energy, here 0.40 V.'),
            p('Chips use this in several ways:'),
            ul('<em>Dynamic voltage and frequency scaling</em> (DVFS): the operating system picks among pairs of '
               'voltage and clock rate, <em>operating points</em>, to match the load. Going faster, it raises the '
               'voltage first and then the clock; going slower, the clock first and then the voltage.',
               '<em>Clock gating</em>: stopping the clock to idle blocks, which removes their switching power.',
               '<em>Power gating</em>: switching a block\'s supply off with large transistors, which removes its '
               'leakage too but loses its state unless special retention flip-flops keep it.',
               '<em>Voltage domains</em>: separate rails for blocks that need different speeds, with level '
               'shifters and isolation cells where signals cross between them.',
               '<em>Body bias</em>, on processes that allow it, shifting the threshold: lower for speed, higher for '
               'less leakage when idle.'),
            p('Whether to finish a job fast and then sleep (<em>race to idle</em>) or run slowly at a lower voltage '
              'depends on what sleeping saves. Run slowly, the switching energy per cycle falls with $V^2$. Run '
              'fast, the job finishes sooner, but the energy only drops if the chip can then cut its leakage and '
              'the rest of the system\'s power by sleeping deeply. On a single core with a deep sleep, slowing down '
              'usually wins; on a system with displays, memory and radios that stay powered, racing often does.'),
            p('Power density is the hard limit. A modern processor cannot run all of its transistors flat out at '
              'once without overheating, so parts of it must be idle or slowed at any moment, a constraint '
              'sometimes called <em>dark silicon</em>. It is one reason chips carry specialised blocks for video, '
              'graphics and neural networks, which do their one job for far less energy than a general core.'),
            code_set('power', 'A core\'s switching and leakage power from 0.37 to 1.1 V, its voltage of least energy, '
                     'and three ways to run the same job: slowed down, raced then power-gated, or raced then left '
                     'leaking.'),
        ]),
        ('mcu', 'Microcontrollers', [
            p('A microcontroller is a computer on one chip: a processor core, flash memory for the program, SRAM '
              'for data, peripherals that deal with the outside world, clock sources and a supply regulator. It '
              'runs from one supply, 1.8 to 3.6 V for most and 5 V for some, needs a handful of capacitors to '
              'start, and costs from a few tens of cents to a few tens of dollars. The program runs directly on '
              'the hardware or under a small real-time operating system.'),
            fig(mcu_fig(), 'The parts of a typical 32-bit microcontroller. The core, the DMA controller and the '
                'debug port are masters on the bus matrix; memories and peripherals answer them, the peripherals '
                'through a bridge to a slower bus.'),
            p('The cores:'),
            ul('<em>8-bit</em>: AVR, PIC and the 8051 family. Simple, often 5 V capable, with predictable timing; '
               'still made in huge numbers for small jobs.',
               '<em>Arm Cortex-M</em>, 32-bit: the M0 and M0+ for the smallest and cheapest, the M3, the M4 with '
               'signal-processing instructions and a floating-point unit, the M7 with caches at several hundred '
               'MHz, and the M23, M33, M55 and M85 with TrustZone security, the last two with vector '
               'instructions for signal processing and machine learning.',
               '<em>RISC-V</em>, an open instruction set used by many makers, from tiny cores to multicore parts.',
               '<em>Others</em>: Tensilica Xtensa in the ESP32 family, and makers\' own cores such as Renesas RX.'),
            p('Everything is reached through one flat address space. A typical 32-bit layout puts flash near '
              'address 0 or 0x0800_0000, SRAM at 0x2000_0000 and the peripherals\' control registers from '
              '0x4000_0000: a peripheral is configured by writing to its registers like memory. Flash is slower '
              'than the core at high clock rates, so it is read through wait states, prefetch buffers or a cache.'),
            p('The usual peripherals: GPIO pins, each of which can be handed to one of several peripherals through '
              'a <em>pin multiplexer</em>; timers for PWM, input capture and quadrature encoders; ADCs, typically '
              '12-bit at 1 to 5 million samples a second, DACs and comparators; UART, SPI, I2C and I2S; USB, CAN and '
              'Ethernet on larger parts; a DMA controller that moves data between peripherals and memory without '
              'the core; watchdog timers that reset the chip if the program stops refreshing them; a real-time '
              'clock with a backup supply; and on many parts cryptographic accelerators, a random number generator '
              'and a CRC unit. How each bus works is in ' + link('09-interfaces', 'uart', 'Interfaces') + '.'),
            p('An interrupt controller lets peripherals stop the core and run a handler: on a Cortex-M the '
              'hardware saves registers itself and enters the handler in about a dozen cycles, with priorities and '
              'nesting. Low-power modes trade wake-up time for current: <em>sleep</em> stops the core clock; '
              '<em>stop</em> stops most clocks but keeps SRAM, drawing microamperes; <em>standby</em> or '
              '<em>shutdown</em> turns off nearly everything, drawing under a microampere, and wakes only on a pin, '
              'the real-time clock or a reset, usually losing SRAM.'),
            p('Programs are loaded and debugged through <em>SWD</em> (Serial Wire Debug, two signals, SWDIO and '
              'SWCLK, plus ground and usually reset) on Arm parts, or <em>JTAG</em> (four or five signals). Most '
              'parts also have a bootloader in ROM, chosen by a pin or option bits at reset, that loads a program '
              'over UART, USB or another bus. Read-out protection and secure boot keep a product\'s firmware from '
              'being copied or replaced.'),
            p('What the board must provide, whatever the part:'),
            ul('a 100 nF capacitor at every supply pin, plus bulk capacitance; the analog supply filtered from the '
               'digital one; see ' + link('09-interfaces', 'decoupling', 'Interfaces') + ';',
               'any capacitor the internal core regulator asks for, on its own pin;',
               'the boot-mode pins pulled to the right levels, never left floating;',
               'the reset pin with its pull-up and, often, a small capacitor;',
               'a crystal with the right load capacitors if the internal oscillator is not accurate enough, as for '
               'USB or CAN;',
               'the debug connector, which makes the first bring-up possible; see ' +
               link('10-pcb', 'bringup', 'PCB design') + '.'),
            p('Ordering codes pack the choices into the name. In STM32F103C8T6, STM32 is the family, F a '
              'mainstream line, 103 the series and line, C the pin count (48), 8 the flash size (64 KB), T the '
              'package (LQFP) and 6 the temperature range (−40 to 85 °C). Other makers do the same, and decoding '
              'the code is how to be sure two similar parts have the pins, memory and package wanted.'),
        ]),
        ('soc', 'Processors and systems on chip', [
            p('An application processor runs a full operating system. Its cores have a memory management unit, '
              'which gives each program its own virtual address space, and caches: per core, 32 to 64 KB each for '
              'instructions and data (L1) and a few hundred KB to a few MB (L2), and a shared L3 of several MB. '
              'Memory is external DRAM, reached through an on-chip memory controller. Because it has all of this '
              'and much more on one die, the chip is a <em>system on chip</em>, an SoC.'),
            fig(soc_fig(), 'The blocks of a typical phone or single-board-computer SoC. Everything shares the '
                'interconnect and the external DRAM; a separate power-management chip makes its supplies.'),
            ul('<em>Heterogeneous cores</em>: large fast cores for bursts and small efficient cores for background '
               'work, in one cluster, with the operating system moving tasks between them.',
               '<em>Accelerators</em>: a GPU for graphics and parallel computing, an NPU for neural networks, DSPs '
               'for audio and sensors, an image signal processor for cameras, and video encoders and decoders, each '
               'far more efficient at its job than the CPU.',
               '<em>Interconnect</em>: a network on chip carrying traffic among dozens of blocks, keeping the caches '
               'coherent, and an IOMMU restricting which memory each device may touch.',
               '<em>Interfaces</em>: LPDDR memory, PCI Express, USB, Ethernet, MIPI CSI-2 for cameras and DSI for '
               'displays, HDMI, SD and eMMC or UFS storage, plus the slow buses.',
               '<em>Security</em>: a boot ROM, one-time fuses holding keys, a secure enclave or a trusted execution '
               'environment such as Arm TrustZone, and cryptographic engines.',
               '<em>Always-on domain</em>: a small part that stays powered to handle wake-up, timers and power '
               'sequencing while the rest sleeps.'),
            p('An SoC starts in stages, because nothing but its own ROM exists at first. The <em>boot ROM</em>, '
              'fixed in the silicon, reads straps or fuses to find the boot device (SPI flash, eMMC, UFS, SD, USB), '
              'loads a small first-stage loader into on-chip SRAM and runs it. That loader trains and starts the '
              'DRAM, then loads the main bootloader (U-Boot or a UEFI firmware), which loads the operating system '
              'kernel. With <em>secure boot</em>, each stage checks the next stage\'s signature against a key whose '
              'hash is burned into fuses before running it.'),
            p('An SoC is fed by a <em>PMIC</em>, a power-management chip with a dozen or more regulators, which '
              'brings the rails up in the order the SoC requires and changes the core voltages on command for '
              'DVFS. The board around an SoC is high-speed design throughout: DRAM at several gigabits per second '
              'per pin, BGA packages with hundreds of balls, boards of eight or more layers with controlled '
              'impedance (' + link('13-transmission-lines', 'terminations', 'Transmission lines') + '). Most products '
              'therefore buy the SoC, its memory and PMIC already mounted on a small <em>system-on-module</em> '
              'and design only the carrier board.'),
            p('How fast a processor runs a program depends on three things: how many instructions the program '
              'executes, how many clock cycles each instruction takes on average (<em>CPI</em>, cycles per '
              'instruction, or its inverse IPC), and the clock rate:'),
            eq(r't = \frac{N_{instr} \cdot \mathrm{CPI}}{f} \qquad \mathrm{CPI} = \sum_i F_i\,\mathrm{CPI}_i',
               'Processor performance equation', r'$F_i$: the fraction of instructions in class $i$'),
            p('The clock rate alone says little: a core with a lower clock but fewer cycles per instruction can '
              'be faster. Modern cores issue several instructions each cycle, so their CPI is below 1 when the '
              'caches hit and far above it when they wait for DRAM. Adding cores helps only the part of the work '
              'that can be split among them:'),
            eq(r'S = \frac{1}{(1 - p) + p/n} \qquad S_{max} = \frac{1}{1 - p}', "Amdahl's law",
               'p: the fraction of the time that can run in parallel; n: the cores, or the speed-up of that part'),
            fig(amdahl_fig(), 'Speed-up against cores for four parallel fractions. With 95 % parallel, 16 cores give '
                'about 9 times and no number of cores gives more than 20.'),
            code_set('perf', 'The CPI of an instruction mix and where its cycles go; three cores compared on the '
                     'same program; and Amdahl\'s law for four parallel fractions.'),
        ]),
        ('fpga', 'Programmable logic', [
            p('Programmable logic is hardware whose circuit is set after manufacture. The first parts were arrays '
              'of gates with fuses, blown to leave the wanted connections. Then came:'),
            ul('<em>PALs and GALs</em>: a programmable AND array feeding fixed OR gates and an output cell that can '
               'be a flip-flop, such as the 22V10 with 10 outputs. Small, fast, and mostly replaced.',
               '<em>CPLDs</em> (complex PLDs): several PAL-like blocks joined by a switch matrix, tens to a few '
               'thousand flip-flops, with the configuration in on-chip flash so they work the instant power '
               'arrives, and with highly predictable timing.',
               '<em>FPGAs</em> (field-programmable gate arrays): a large fabric of small logic elements and wiring, '
               'from a thousand to millions of elements.'),
            p('An FPGA\'s logic element is a <em>lookup table</em> (LUT) of 4 to 6 inputs, a flip-flop, and fast '
              'carry logic for adders. A LUT is a tiny memory: its inputs choose one of its stored bits, so it '
              'makes any function of its inputs, the stored bits being the function\'s truth table.'),
            eq(r'\mathrm{bits} = 2^{k} \qquad L = \left\lceil \frac{n - 1}{k - 1} \right\rceil', 'Lookup table',
               'k: the inputs of one LUT; L: the LUTs an AND (or OR, or XOR) of n inputs needs, since each LUT '
               'merges k signals into one'),
            fig(lut_fig(), 'Left: a 4-input LUT holding 16\'he8e8, the majority of a0, a1 and a2, feeding a '
                'flip-flop, with one more configuration bit choosing the registered or direct output. Right: an '
                'FPGA fabric, columns of logic elements with columns of block RAM and DSP blocks, ringed by I/O.'),
            p('Around the logic sit hard blocks that would be wasteful to build from LUTs: <em>block RAM</em> of '
              'tens of kilobits each; <em>DSP blocks</em> that multiply and accumulate; PLLs and clock networks; '
              'I/O banks, each with its own supply, that speak LVCMOS, LVDS or the SSTL and POD levels of DDR '
              'memory; and in larger parts multi-gigabit transceivers, PCI Express and Ethernet controllers, memory '
              'controllers, and even complete processor systems (<em>SoC FPGAs</em>, with Arm or RISC-V cores).'),
            p('The configuration is held three ways. Most FPGAs keep it in SRAM cells, lost at power-off and '
              'loaded at each start, in milliseconds to a second, from a serial flash chip or a processor; the '
              'bitstream can be encrypted. Flash-based FPGAs keep it on chip and start at once, with less power '
              'and better tolerance of radiation. Antifuse parts are programmed once and used mainly in space.'),
            p('A design is written in a hardware description language, Verilog, SystemVerilog or VHDL (the '
              'Verilog throughout this guide is this kind of code), simulated, then <em>synthesised</em> into LUTs '
              'and flip-flops, <em>placed</em> and <em>routed</em> onto the fabric, and checked by <em>static timing '
              'analysis</em> against the clock rates in a constraints file, which also assigns pins and their '
              'I/O standards. Makers supply the tools; some smaller families also have open-source tool chains.'),
            p('Compared with a custom chip, an FPGA costs more per unit, uses several times the power and runs '
              'slower for the same function, because the programmable wiring is large and slow, but it needs no '
              'masks and can be changed in the field. Compared with a microcontroller, it does many things truly at '
              'once and to the nanosecond. On a board it asks for several supplies (core near 1 V, auxiliary and '
              'I/O rails), often in a set order, a configuration flash, a JTAG connector and clean clocks.'),
            code_set('lut', 'The INIT bits of four functions, the truth table read back through four LUTs, and the '
                     'LUT4s an AND of many inputs needs. The Verilog <code>lut4</code> is the hardware: a 16-to-1 '
                     'multiplexer reading configuration bits.'),
        ]),
        ('clocks', 'Clocks, resets and starting up', [
            p('Every synchronous chip needs a clock. The sources, from least to most accurate:'),
            ul('<em>Internal RC oscillators</em>: free, start in microseconds, trimmed at the factory to about 1 %, '
               'but drifting with temperature and supply. Fine for most work and marginal for UARTs, whose two ends '
               'must agree to within a few percent between them.',
               '<em>Crystals</em>: 10 to 50 ppm, with load capacitors chosen for the crystal (' +
               link('09-interfaces', 'decoupling', 'Interfaces') + '). Needed for USB, CAN, Ethernet and radio. A '
               '32.768 kHz watch crystal keeps the real-time clock.',
               '<em>Oscillator modules</em>, crystal or MEMS, that output a clean square wave; temperature-'
               'compensated (TCXO) and oven-controlled (OCXO) modules reach below 1 ppm.'),
            p('Chips run faster than any crystal, so a <em>phase-locked loop</em> multiplies the reference. The '
              'reference is divided by M, and a phase-frequency detector compares it with the voltage-controlled '
              'oscillator\'s output divided by N. Any difference pushes charge into a loop filter, whose voltage '
              'tunes the VCO until the two divided signals match in frequency and phase; then the VCO runs at '
              'exactly N/M times the reference. A last divider P brings it to the wanted range:'),
            eq(r'f_{out} = f_{in}\,\frac{N}{M\,P} \qquad f_{VCO} = f_{in}\,\frac{N}{M}', 'PLL output frequency',
               r'$f_{in}/M$ and $f_{VCO}$ must each stay inside the ranges the datasheet gives'),
            fig(pll_fig(), 'The PLL of the program below making 168 MHz from 25 MHz: a 1 MHz comparison frequency, '
                'the VCO at 336 MHz, and an output divider of 2.'),
            p('An integer PLL can only make multiples of its comparison frequency; <em>fractional-N</em> PLLs '
              'change N cycle by cycle so its average is a fraction, reaching almost any frequency. A loop locks in '
              'microseconds to milliseconds, so software waits for a lock flag before switching to it. A PLL adds '
              'some jitter, the more so with a low comparison frequency. Some PLLs deliberately sweep their '
              'frequency by a percent or so (<em>spread spectrum</em>), which spreads the clock\'s energy and '
              'lowers the peaks seen in emission tests.'),
            p('Smaller clocks are made by counting. Dividing by an even number gives a square wave directly; an '
              'odd number needs a trick to keep the duty cycle at 50 %, shown below. Inside a chip, clocks travel '
              'in balanced trees of buffers so they arrive everywhere at nearly the same moment; the difference is '
              '<em>skew</em>, and the wobble of each edge is <em>jitter</em>.'),
            eq(r'f_{out} = \frac{f_{in}}{N} \qquad t_{high} = \frac{N}{2}\,T_{in}', 'Clock divider',
               'for odd N: a counter output high for (N + 1)/2 input cycles, ANDed with itself delayed half a cycle'),
            fig(divider_fig(), 'A divide-by-3: a is high for two clocks of three, b copies it on falling edges, and '
                'their AND is high for one and a half.'),
            p('A signal passing between two unrelated clocks may change just as the receiving flip-flop samples it '
              'and leave it undecided, <em>metastable</em>, for a while. One bit is passed through two flip-flops '
              'in a row on the new clock, a <em>synchroniser</em>, which gives the first time to settle; a word is '
              'passed through a FIFO whose pointers are Gray-coded so only one bit changes at a time. See ' +
              link('06-digital', 'memory', 'Digital logic') + '.'),
            p('Reset holds a chip in a known state until its supplies and clock are good. A power-on reset circuit '
              'releases it once the supply has risen; a <em>brown-out detector</em> asserts it again if the supply '
              'sags below a threshold, so the chip never runs on too little voltage; supervisor chips do the same '
              'with tighter thresholds and a delay. Inside, reset is applied asynchronously but released '
              'synchronously, on a clock edge, so every flip-flop leaves reset in the same cycle. A watchdog resets '
              'the chip when software stops refreshing it.'),
            p('Chips with several supplies may require them in a set order and within set ramp times; the '
              'datasheet says which. Breaking the order can draw large currents through internal diodes, or start '
              'the chip in an undefined state. A chip with no supply must also not receive signals from powered '
              'neighbours: the current flows through its input clamp diodes into its supply and partly powers it '
              '(<em>back-powering</em>). Parts marked with I<sub>off</sub> or fail-safe inputs tolerate it.'),
            code_set('pll', 'Every M, N and P a 25 MHz crystal allows, searched for six output frequencies; the one '
                     'that cannot be made exactly shows its error.'),
            code_set('divider', 'Dividing by 2, 3 and 5 with a 50 % duty cycle. The Verilog module <code>oddiv</code> '
                     'is the hardware, and its testbench prints the same waveforms half a clock at a time.'),
        ]),
        ('io', 'Behind every pin: I/O cells, ESD and latch-up', [
            p('Between a chip\'s core logic and each of its pads sits an I/O cell:'),
            ul('an <em>output driver</em> of large transistors, push-pull or open-drain, whose strength (from about '
               '2 to 20 mA) and edge rate are often set by registers;',
               'an <em>input buffer</em>, often with a Schmitt trigger, sometimes switched off to save power when '
               'the pin is analog;',
               'switchable <em>pull-up</em> and <em>pull-down</em> resistors, typically 20 to 50 kΩ;',
               '<em>ESD clamps</em>: diodes from the pad to each rail, a small series resistor, and a clamp across '
               'the rails that turns on during a discharge.'),
            fig(io_fig(), 'An I/O cell, simplified. The clamp diodes conduct when the pad goes beyond the rails, '
                'which is why the limit on any pin is about 0.3 V outside them. The inductance below is the bond '
                'wire and lead that every return current must pass.'),
            p('The clamp diodes set the input\'s absolute limits: a pin may go only about 0.3 V above its supply '
              'or below ground, the point where the diodes start to conduct. Beyond that, current flows into the '
              'supply through the upper diode, and datasheets limit this <em>injection current</em>, typically to '
              'a few milliamperes; a series resistor keeps it there. Pins marked 5 V tolerant have no diode to '
              'their own supply and accept higher voltages.'),
            p('<em>Electrostatic discharge</em>: a person walking across a carpet can charge to several kilovolts, '
              'and touching a pin discharges that through it. The <em>human body model</em> represents the person '
              'as 100 pF in series with 1.5 kΩ. Chips are rated by the voltage they survive, typically ±2 kV; the '
              '<em>charged device model</em> covers the faster discharge of a chip that has itself become charged '
              'and touches something grounded. On-chip protection is meant for handling during manufacture, not '
              'for the field: connectors need external protection to the system standard, IEC 61000-4-2, ±8 kV '
              'through 330 Ω from 150 pF; see ' + link('09-interfaces', 'protection', 'Interfaces') + ' and ' +
              link('17-discretes', 'zeners', 'Discretes') + '.'),
            eq(r'I_{peak} = \frac{V}{R_H + r} \qquad \tau = (R_H + r)\,C_H \qquad E_{clamp} \approx '
               r'\tfrac{1}{2} I_{peak}^2\,r\,\tau', 'Human body model',
               r'$R_H$ = 1.5 kΩ, $C_H$ = 100 pF; r: the clamp\'s resistance'),
            p('<em>Latch-up</em>: the wells and substrate of a CMOS chip form a parasitic PNPN structure, a '
              'thyristor (' + link('17-discretes', 'thyristors', 'Discretes') + ') between the supply and ground. A '
              'current injected into a pin beyond the rails, or a spike on the supply, can trigger it, and it then '
              'shorts the supply until power is removed, usually destroying the chip. Layout rules (guard rings, '
              'well contacts) make it hard to trigger, and chips are tested to withstand about 100 mA of injected '
              'current. Keep pins inside the rails, limit injection current, and bring supplies up in the order '
              'the datasheet asks.'),
            p('<em>Ground bounce</em>: an output switching its load capacitance draws a sharp pulse of current '
              'through the package\'s ground pins, and their inductance turns the rate of change of that current '
              'into a voltage that lifts the chip\'s ground. When many outputs switch together the lift can exceed '
              'the noise margin, and a quiet output or an input appears to change. The current\'s peak slope is at '
              'least:'),
            eq(r'\frac{di}{dt} \ge \frac{4\,C\,V}{t_r^2} \qquad \Delta V = L_{gnd}\,N\,\frac{di}{dt}', 'Ground bounce',
               r'N outputs switching together; $L_{gnd}$: the ground path\'s inductance, the pins\' in parallel'),
            p('The remedies follow from the formula: more ground and supply pins, packages with less inductance '
              '(BGA rather than leaded packages), slower edges where speed allows, by register settings or series '
              'resistors, fewer outputs switching at once, and decoupling close to the pins.'),
            code_set('io', 'The human body model at 2, 4 and 8 kV into two clamps; and ground bounce for three '
                     'packages and slowed edges, as more outputs switch together.'),
        ]),
        ('packages', 'Packages', [
            p('A package protects the die, joins its pads to the board, and carries its heat away. Inside, the '
              'die is joined either by <em>wire bonds</em>, gold or copper wires of 15 to 50 µm from pads round its '
              'edge to a lead frame or substrate, or face down by <em>flip-chip</em> bumps spread over its whole '
              'area, which allows more connections with far less inductance. The die sits on a metal lead frame in '
              'cheap leaded packages, and on a <em>substrate</em>, a small multilayer circuit board, in BGAs.'),
            fig(cross_section(), 'Left: a leaded package, its die wire-bonded to the lead frame and moulded in '
                'plastic. Right: a flip-chip BGA, the die face down on bumps with underfill between, a lid '
                'spreading its heat, and balls joining the substrate to the board.'),
            fig(ic_packages(), 'Seven common packages. Pitch, the spacing of the leads, balls or pads, decides how '
                'fine the board must be.'),
            table(['Package', 'Pitch', 'Notes'],
                  ['DIP', '2.54 mm', 'through-hole; breadboards and sockets; few new parts'],
                  ['SOIC, SOP', '1.27 mm', 'gull-wing leads on two sides; easy to solder and inspect'],
                  ['SSOP, TSSOP, MSOP', '0.5 to 0.65 mm', 'thinner, finer versions'],
                  ['QFP, LQFP, TQFP', '0.4 to 0.8 mm', 'leads on four sides, up to a few hundred pins'],
                  ['QFN, DFN', '0.4 to 0.65 mm', 'no leads, pads under the edges and a large exposed pad for heat and '
                   'ground; small and good at high frequencies; joints hidden'],
                  ['BGA', '0.4 to 1.27 mm', 'balls under the whole body, hundreds to thousands; needs X-ray to '
                   'inspect'],
                  ['WLCSP', '0.35 to 0.5 mm', 'the die itself with solder bumps, the smallest possible package'],
                  ['PoP', 'two BGAs', 'package on package: DRAM soldered on top of the processor'],
                  ['SiP, modules', 'varies', 'several dies and passive parts in one package'],
                  ['2.5D and 3D', 'microbumps', 'dies side by side on a silicon interposer (high-bandwidth memory '
                   'beside a GPU), or stacked with through-silicon vias'], wide=True),
            p('The package decides what the board must be. A 1.27 mm SOIC routes on two layers; a 0.8 mm BGA needs '
              'four or more and vias between the pads; a 0.5 mm BGA or a WLCSP needs microvias and fine lines. QFN '
              'exposed pads need a stencil divided into windows so the solder does not float the part, and vias '
              'under them to carry heat into the planes. See ' + link('10-pcb', 'footprints', 'PCB design') + '.'),
            p('The number of pins a design needs grows with its logic roughly as a power between one half and '
              'three quarters of the gate count (<em>Rent\'s rule</em>), which is why large chips moved from '
              'leads round the edge to balls over the area.'),
            p('Plastic absorbs moisture from the air, and in a reflow oven the water turns to steam, which can '
              'crack the package or lift the die (<em>popcorning</em>). Each part has a <em>moisture sensitivity '
              'level</em> from MSL 1 (unlimited time in the open) to MSL 6; an MSL 3 part may sit on the factory '
              'floor for 168 hours after its sealed bag is opened, and longer exposure means baking it dry before '
              'soldering (JEDEC J-STD-020 and J-STD-033).'),
            p('Datasheets give several thermal numbers, measured on standard test boards:'),
            ul('$\\theta_{JA}$, junction to ambient air, on a JEDEC test board in still air: useful for comparing '
               'packages, and only an estimate for any real board;',
               '$\\theta_{JC}$, junction to case, through the top or the exposed pad: what matters when a heatsink '
               'or the board takes almost all the heat through that face;',
               '$\\Psi_{JT}$ and $\\Psi_{JB}$, characterisation parameters: the rise from the top of the package or '
               'from the board under it to the junction, per watt of the chip\'s total power. They are for '
               'working out the junction temperature from a measurement, not for designing a heat path.'),
            eq(r'T_J = T_A + \theta_{JA}\,P \qquad T_J = T_T + \Psi_{JT}\,P', 'Package junction temperature',
               'T_T: the temperature measured on top of the package'),
            p('For heatsinks, thermal interface materials and the rest of the heat path, see ' +
              link('17-discretes', 'heat', 'Discretes') + '.'),
            code_set('thermal', 'The junction temperature of six packages at 0.5 and 1.5 W and the most each can '
                     'shed; a junction worked out from the package top; and a processor with a heatsink.'),
        ]),
        ('reliability', 'Reliability, grades and qualification', [
            p('Chips are sold in temperature grades:'),
            table(['Grade', 'Ambient range', 'Where'],
                  ['commercial', '0 to 70 °C', 'consumer goods, offices'],
                  ['industrial', '−40 to 85 °C, some to 105 °C', 'outdoors, factories'],
                  ['automotive, AEC-Q100', 'grade 3: −40 to 85; 2: to 105; 1: to 125; 0: to 150 °C',
                   'vehicles, qualified by the Automotive Electronics Council\'s tests'],
                  ['military', '−55 to 125 °C', 'military and aerospace']),
            p('A chip fails over time through a handful of mechanisms, all faster when hot:'),
            ul('<em>Electromigration</em>: electrons push metal atoms along a wire at high current density, '
               'eventually opening a gap or growing a whisker to a neighbour.',
               '<em>Gate oxide breakdown</em> (time-dependent dielectric breakdown): the thin insulator under the '
               'gate wears out under field and finally conducts.',
               '<em>Hot carriers</em> and <em>bias temperature instability</em>: charge trapped in the oxide '
               'shifts the thresholds, so transistors slow down over years; designs keep margin for it.',
               '<em>Thermal cycling</em>: the die, package and board expand differently, fatiguing solder joints '
               'and bond wires with every warm-up and cool-down.',
               '<em>Moisture and corrosion</em>, in plastic packages, and wear-out of flash memory with each erase '
               '(chapter 19).'),
            p('Some failures are not damage at all. An alpha particle from traces of radioactive elements in the '
              'package, or a neutron from cosmic rays, can flip a bit in an SRAM cell or a flip-flop: a <em>soft '
              'error</em>, corrected by writing the bit again. Memories at scale see them often enough to need '
              'error-correcting codes and periodic scrubbing.'),
            p('Over a population\'s life the failure rate follows a <em>bathtub curve</em>: high at first, as weak '
              'parts with manufacturing flaws fail (<em>infant mortality</em>, which burn-in screens out), then low '
              'and nearly constant for most of the life, then rising as wear-out mechanisms arrive. The constant '
              'middle rate is quoted in <em>FIT</em>, failures in a billion device-hours.'),
            p('Qualification tests stress parts harder than use to see years of wear in weeks: high-temperature '
              'operating life (HTOL, typically 1000 hours at a 125 °C junction under bias), temperature cycling, '
              'humidity tests, and ESD and latch-up tests, following JEDEC JESD47 or AEC-Q100. How much faster '
              'the stress ages a part follows the Arrhenius law for chemical reactions:'),
            eq(r'AF = \exp\!\left[\frac{E_a}{k}\left(\frac{1}{T_{use}} - \frac{1}{T_{test}}\right)\right]',
               'Arrhenius acceleration', r'temperatures in kelvin; $k$ = 8.617 × 10⁻⁵ eV/K; $E_a$ typically 0.5 '
               'to 1 eV, depending on the mechanism'),
            p('A test of $n$ parts for $t$ hours, accelerated by $AF$, bounds the failure rate at a chosen '
              'confidence even when nothing fails:'),
            eq(r'\mathrm{FIT} = \frac{\chi^2}{2\,n\,t\,AF} \times 10^9 \qquad \chi^2_{0\ \mathrm{failures}} = '
               r'-2\ln(1 - \mathrm{confidence}) \qquad \mathrm{MTTF} = \frac{10^9}{\mathrm{FIT}}\ \mathrm{h}',
               'Failure rate from a life test'),
            fig(bathtub_fig(), 'Left: the bathtub curve. Right: how much faster parts age than at a 55 °C junction, '
                'for three activation energies; at 125 °C a 0.7 eV mechanism runs 78 times faster.'),
            p('An MTTF of millions of hours does not mean a part lasts centuries: it is a statement about the '
              'constant middle of the curve across a large population, and wear-out ends it far sooner. What it '
              'does give is the expected number of failures among many parts over a time. Keep junctions cool, '
              'stay inside the ratings, and the middle of the curve is long.'),
            code_set('reliability', 'Acceleration factors and FIT bounds from a 231-part life test at four use '
                     'temperatures, the effect of 10 °C, and a board of 20 chips.'),
        ]),
        ('datasheets', 'The documents that come with a chip', [
            p('A complex chip comes with a set of documents, and the answers are spread among them:'),
            ul('the <em>datasheet</em>: pins, electrical characteristics, timing, packages and ordering codes;',
               'the <em>reference manual</em> (for microcontrollers and processors, often thousands of pages): '
               'every peripheral and register;',
               'the <em>errata</em> sheet: known faults in the silicon and their workarounds, which must be read '
               'before the design, not after;',
               '<em>application notes</em> on layout, power, clocks and particular uses;',
               'the <em>evaluation board</em>\'s schematic and layout, the best starting point for a design;',
               'simulation models: IBIS for signal integrity, thermal models, and SPICE models for analog parts.'),
            p('A datasheet is laid out in a standard order. <em>Absolute maximum ratings</em> are limits that must '
              'never be exceeded, even briefly. <em>Recommended operating conditions</em> are where the design '
              'should sit. <em>Electrical characteristics</em> give minimum, typical and maximum values at stated '
              'conditions: design to the minimum and maximum. <em>Switching characteristics</em> and timing '
              'diagrams give delays, setup and hold times. Then come typical performance graphs, pin descriptions, '
              'power-up requirements, layout advice, package drawings with the recommended land pattern, the '
              'top marking, ordering information and a revision history.'),
            p('The top of a chip carries a shortened part number or a code, a date code, often year and week, and '
              'a lot code, with a dot or bevel at pin 1. Small packages carry only a few characters, decoded from '
              'the marking table in the datasheet.'),
            p('Parts have a life. A maker marks a part <em>NRND</em> (not recommended for new designs), announces '
              'its end of life with a <em>last-time buy</em> date, and then stops. Changes to a part are announced '
              'in a <em>product change notification</em>. Industrial microcontrollers often come with a promise of '
              '10 to 15 years of supply. For anything that must be built for years, choose parts with second '
              'sources or pin-compatible alternatives, and buy from authorised distributors: counterfeit and '
              'remarked chips are common in the open market.'),
        ]),
        ('choosing', 'Choosing an integrated circuit', [
            ol('<em>Function</em>: the job, and whether standard logic, a microcontroller, an FPGA or an '
               'application-specific part does it best.',
               '<em>Supplies and levels</em>: the rails the board has, the logic levels of everything it talks to, '
               'and any power sequencing.',
               '<em>Performance</em>: speed, memory, peripherals, accuracy, with margin for what will be added.',
               '<em>Power</em>: active and sleep currents, and the heat they make in the package chosen.',
               '<em>Package</em>: what the board and the assembly process can handle, and how the part will be '
               'inspected and reworked.',
               '<em>Environment</em>: temperature grade, ESD exposure, vibration, and qualification such as '
               'AEC-Q100.',
               '<em>Tools and support</em>: compilers, debuggers, design tools, libraries, evaluation boards, '
               'documentation and errata.',
               '<em>Supply</em>: availability, price at volume, lifetime, second sources.'),
            table(['Fault', 'Usual causes'],
                  ['microcontroller resets at random', 'supply dips tripping the brown-out detector; missing '
                   'decoupling; a floating boot or reset pin; the watchdog not refreshed'],
                  ['a chip runs warm doing nothing', 'floating CMOS inputs; two outputs fighting; current injected '
                   'through a clamp diode; latch-up beginning'],
                  ['works on the bench, fails in the cold or heat', 'timing margins; a crystal that starts slowly; '
                   'an RC oscillator drifting beyond a UART\'s tolerance'],
                  ['the board stays half alive with its supply off', 'back-powering through I/O pins from a powered '
                   'neighbour'],
                  ['errors when many outputs switch', 'ground bounce: too few ground pins, fast edges, poor '
                   'decoupling'],
                  ['a 3.3 V part reads a 5 V signal wrongly or dies', 'no 5 V tolerance; injection current through '
                   'the clamp diode'],
                  ['USB or CAN unreliable', 'clock not accurate enough: an internal oscillator instead of a crystal'],
                  ['FPGA will not configure', 'supplies in the wrong order; mode pins wrong; the configuration '
                   'flash\'s interface or contents'],
                  ['QFN or BGA joints open or bridged', 'stencil and pad design; a part not baked after exceeding '
                   'its floor life'],
                  ['silicon behaves unlike the datasheet', 'an erratum; read the errata sheet']),
        ]),
    ]
    out.append(sources(out, (
        ('what', (f'{PATTERSON} §1.3, "Technologies for building processors and memory" (pp. 25–27), and §1.5 '
                  '(pp. 39–41)', f'{KANG} §1.1 (pp. 1–5)')),
        ('making', (f'{PATTERSON} §1.7 (pp. 44–48)',)),
        ('kinds', (f'{AOE} §11.4.1 (pp. 782–783)',)),
        ('logic', (f'{AOE} §12.1.1 to §12.1.3 (pp. 790–801)',)),
        ('power', (f'{PATTERSON} §1.5 (pp. 39–41)', f'{KANG} §11.2 and §11.3 (pp. 452–470)')),
        ('mcu', (f'{AOE} §15.3 and §15.3.1 (pp. 1059–1062)',)),
        ('soc', (f'{PATTERSON} §1.3 (pp. 25–27), §1.4 (pp. 26–38), §1.6 (pp. 41–44) and §1.8 (pp. 51–52)',)),
        ('fpga', (f'{AOE} §11.1 to §11.2.6 (pp. 764–770)',)),
        ('clocks', (f'{AOE} §13.13.1 and §13.13.2 (pp. 955–960)', f'{KANG} §13.5 (pp. 549–555)')),
        ('io', (f'{KANG} §13.2 (pp. 535–538), §13.4 (pp. 543–549) and §13.6 (pp. 555–558)',
                f'{AOE} §12.1.5 (pp. 804–806)')),
        ('packages', (f'{KANG} §14.7 (pp. 589–592)',)),
    ), (f'{PATTERSON}: chapter 1, "Computer abstractions and technology".',
        f'{KANG}: §1.1, "Historical perspective"; chapter 11, "Low-power CMOS logic circuits"; chapter 13, "Chip '
        'input and output (I/O) circuits"; §14.7, "Packaging technology".',
        f'{AOE}: chapter 11, "Programmable logic devices"; §12.1, "CMOS and TTL logic interfacing"; §13.13, '
        '"Phase-locked loops"; §15.3, "Overview of popular microcontroller families".'),
        'The sections on process nodes, chiplets, logic part numbers, microcontroller and SoC architecture, '
        'boot sequences, FPGA configuration, I/O cells, moisture sensitivity, thermal parameters, temperature '
        'grades, failure mechanisms and qualification follow manufacturers\' common datasheet practice and the '
        'JEDEC standards J-STD-020, J-STD-033, JESD47, JESD51 and JESD78, AEC-Q100 and IEC 61000-4-2.'))
    return out
