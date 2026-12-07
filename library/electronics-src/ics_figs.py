"""Figures and geometric helpers for ics."""
import math
from draw import Figure, Plot, arrow, circle, dff, dot, flow, ground, line, path, rect, sweep, text, two, wire


WAFER, D0 = 17000.0, 0.001

ICS = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-ball{fill:#c8c8c8}'
       '.dk-die{fill:#b4b4b4;stroke:#666;stroke-width:1}.dk-board{fill:#4e4e4e}.dk-solder{fill:#d0d0d0}'
       '.dk-sub{fill:#787878;stroke:#999;stroke-width:1}.dk-lid{fill:#8f8f8f;stroke:#aaa;stroke-width:1}'
       '.dk-under{fill:#5c5c5c}.dk-tim{fill:#d8d8d8;opacity:.5}.dk-wire{fill:none;stroke:#e0e0e0;stroke-width:1.2}'
       '.dk-leg{fill:none;stroke:#a8a8a8;stroke-width:4;stroke-linejoin:round}'
       '.ic-good{fill:#9a9a9a;stroke:#555;stroke-width:.5}.ic-bad{fill:#333;stroke:#666;stroke-width:.5}'
       '.lv-out{fill:#bdbdbd}.lv-in{fill:#747474}.lv-gap{fill:none;stroke:#999;stroke-width:1;stroke-dasharray:3 2}'
       '.dk-shade{fill:#8c8c8c;opacity:.4}')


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
    cx = 65
    rect(f, cx - 20, cy - 56, 40, 112, 'dk-body', 2)
    path(f, f'M {cx - 7} {cy - 56} A 7 7 0 0 0 {cx + 7} {cy - 56}', 'w thin')
    for k in range(7):
        y = cy - 46 + 15.3 * k
        rect(f, cx - 28, y - 2.5, 8, 5, 'dk-lead')
        rect(f, cx + 20, y - 2.5, 8, 5, 'dk-lead')
    cx = 185
    rect(f, cx - 16, cy - 24, 32, 48, 'dk-body', 2)
    circle(f, cx - 9, cy - 17, 2.2, 'w thin')
    for k in range(4):
        y = cy - 18 + 12 * k
        rect(f, cx - 25, y - 2.5, 9, 5, 'dk-lead')
        rect(f, cx + 16, y - 2.5, 9, 5, 'dk-lead')
    cx = 300
    rect(f, cx - 12, cy - 41, 24, 82, 'dk-body', 2)
    for k in range(10):
        y = cy - 36 + 8 * k
        rect(f, cx - 19, y - 1.6, 7, 3.2, 'dk-lead')
        rect(f, cx + 12, y - 1.6, 7, 3.2, 'dk-lead')
    cx = 425
    rect(f, cx - 32, cy - 32, 64, 64, 'dk-body', 2)
    circle(f, cx - 24, cy - 24, 2.4, 'w thin')
    for k in range(12):
        o = -27.5 + 5 * k
        rect(f, cx - 41, cy + o - 1.2, 9, 2.4, 'dk-lead')
        rect(f, cx + 32, cy + o - 1.2, 9, 2.4, 'dk-lead')
        rect(f, cx + o - 1.2, cy - 41, 2.4, 9, 'dk-lead')
        rect(f, cx + o - 1.2, cy + 32, 2.4, 9, 'dk-lead')
    cx = 565
    rect(f, cx - 30, cy - 30, 60, 60, 'dk-body', 2)
    rect(f, cx - 17, cy - 17, 34, 34, 'dk-lead')
    for k in range(8):
        o = -21 + 6 * k
        rect(f, cx - 30, cy + o - 1.6, 8, 3.2, 'dk-lead')
        rect(f, cx + 22, cy + o - 1.6, 8, 3.2, 'dk-lead')
        rect(f, cx + o - 1.6, cy - 30, 3.2, 8, 'dk-lead')
        rect(f, cx + o - 1.6, cy + 22, 3.2, 8, 'dk-lead')
    cx = 705
    rect(f, cx - 42, cy - 42, 84, 84, 'dk-body', 2)
    for i in range(9):
        for j in range(9):
            circle(f, cx - 34 + 8.5 * i, cy - 34 + 8.5 * j, 2.9, 'dk-ball')
    cx = 840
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
    flow(f, [(260, 75), (285, 75), (285, 132)], 1.1)
    line(f, 260, 145, 270, 145)
    for x, w, a, b in ((300, 170, 'flash', 'program, 32 KB to 2 MB'), (485, 160, 'SRAM', 'data, 8 KB to 1 MB'),
                       (660, 100, 'DMA', 'moves data'), (775, 95, 'boot ROM', 'loaders')):
        block(f, x, 40, w, 60, a, b)
        line(f, x + w / 2, 100, x + w / 2, 132)
    rect(f, 290, 225, 580, 14, 'w', 3)
    text(f, 580, 236, 'peripheral bus', 'middle', 't s')
    wire(f, (278, 148), (278, 232), (290, 232))
    flow(f, [(278, 148), (278, 232), (290, 232)], 1.2)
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
    flow(f, [(140, pins['D'][1]), pins['D']], 1.1)
    flow(f, [pins['Q'], (330, pins['Q'][1])], 1.1)
    flow(f, [(350, 161), (405, 161)], 1.0)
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
    flow(f, [(690, 90), (690, 170), (515, 170)], 1.1)
    block(f, 385, 150, 130, 40, '÷ N')
    wire(f, (385, 170), (272, 170))
    flow(f, [(385, 170), (272, 170), (272, 118)], 1.1)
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
    sweep(f, 'clk', x0, x0 + 24 * w, 36, 232, 6)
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
    flow(f, [(560, 151), (760, 151)], 1.1)
    flow(f, [(350, 209), (470, 209)], 1.1)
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
