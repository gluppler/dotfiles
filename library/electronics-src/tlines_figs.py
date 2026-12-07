"""Figures and geometric helpers for tlines."""
import cmath
import math
import fields
from draw import Figure, Plot, arrow, begin, circle, dimension, dot, end, flow, ground, line, phases, poly, rail, rect, simplify, text, two, wire


C0 = 299792458.0


Z0 = 50.0


def gamma(z, z0=Z0):
    return (z - z0) / (z + z0)


def z_in(zl, z0, theta):
    t = math.tan(theta)
    return z0 * (zl + 1j * z0 * t) / (z0 + 1j * zl * t)


def microstrip(w, h, er):
    u = w / h
    e_eff = (er + 1) / 2 + (er - 1) / 2 / math.sqrt(1 + 12 / u)
    if u <= 1:
        return e_eff, 60 / math.sqrt(e_eff) * math.log(8 / u + u / 4)
    return e_eff, 120 * math.pi / (math.sqrt(e_eff) * (u + 1.393 + 0.667 * math.log(u + 1.444)))


def lattice(vs, rs, z0, rl, arrivals):
    """Each travelling wave in order, and the voltages at the load and the source after each arrival."""
    gs, gl = gamma(rs, z0), gamma(rl, z0)
    wave = vs * z0 / (rs + z0)
    v_load, v_src = 0.0, wave
    waves, loads, sources = [], [], [v_src]
    for _ in range(arrivals):
        waves.append(wave)
        v_load += wave * (1 + gl)
        loads.append(v_load)
        wave *= gl
        waves.append(wave)
        v_src += wave * (1 + gs)
        sources.append(v_src)
        wave *= gs
    return waves, loads, sources


def held(values, first, step, until):
    """Points of a waveform that jumps to each value in turn at first, first + step, ..."""
    points, level, t = [(0, 0.0)], 0.0, first
    for value in values:
        if t > until:
            break
        points += [(t, level), (t, value)]
        level, t = value, t + step
    return points + [(until, level)]


def ramp_reflection(tau, rise, sign, t):
    """Reflected fraction from a shunt C (sign -1) or series L (+1) hit by a linear edge."""
    if t <= 0:
        return 0.0
    if t <= rise:
        return sign * tau / rise * (1 - math.exp(-t / tau))
    return sign * tau / rise * (1 - math.exp(-rise / tau)) * math.exp(-(t - rise) / tau)


def edge_figure():
    f = Figure(900, 260, 'A 1 ns edge travelling along an outer-layer trace')
    delay = math.sqrt(3.0) / C0 * 1e-3
    length = 1e-9 / delay
    plot = Plot(f, 70, 60, 760, 110, (0, 400), (0, 1.3))
    plot.axes('x (mm)', 'v', [(k, str(k)) for k in range(0, 401, 100)], [(1, 'V_S')], grid=True)
    for cls, front in zip(phases(f, 4, 8), (110, 200, 290, 380)):
        begin(f, cls)
        back = front - length
        start = (0, 1.0) if back >= 0 else (0, front / length)
        points = [start] + ([(back, 1.0)] if back > 0 else []) + [(front, 0.0), (400, 0.0)]
        plot.curve(points)
        if back > 0:
            dimension(f, plot.X(back), plot.Y(1.15), plot.X(front), plot.Y(1.15), f'edge {length:.0f} mm')
        text(f, 830, 30, f'{front * delay * 1e12:.0f} ps after the driver switched', 'end', 't s')
        end(f)
    rect(f, plot.X(0), 215, plot.X(length / 6) - plot.X(0), 10, 'fill')
    text(f, plot.X(length / 6) + 8, 224, f'shorter than {length / 6:.0f} mm: lumped; every point sees the same '
         'voltage at once', 'start', 't s')
    return f


def ladder():
    f = Figure(900, 230, 'A transmission line as a ladder of short pieces')
    top, bottom = 70, 170
    two(f, 'V', (40, top), (40, bottom), label='v_S', side=-1)
    two(f, 'R', (40, top), (120, top), label='R_S')
    x = 120
    for k in range(4):
        labels = k == 0
        two(f, 'L', (x, top), (x + 60, top), label='L Δz' if labels else None)
        two(f, 'R', (x + 60, top), (x + 120, top), label='R Δz' if labels else None)
        node = x + 120
        dot(f, node, top)
        two(f, 'C', (node, top), (node, bottom), label='C Δz' if labels else None, side=-1)
        wire(f, (node, top), (node + 30, top))
        two(f, 'R', (node + 30, top), (node + 30, bottom), label='G Δz' if labels else None)
        dot(f, node, bottom)
        if k < 3:
            wire(f, (node + 30, top), (node + 50, top))
        x = node + 50
    wire(f, (x - 20, top), (850, top))
    for k in range(3):
        flow(f, [(240 + 170 * k, top), (290 + 170 * k, top)], 1.1)
    flow(f, [(750, top), (850, top)], 1.1)
    two(f, 'R', (850, top), (850, bottom), label='Z_L')
    wire(f, (40, bottom), (850, bottom))
    flow(f, [(850, bottom), (40, bottom)], 1.1)
    dimension(f, 120, 205, 290, 205, 'Δz')
    text(f, 600, 222, 'four pieces of the same line; the real line is the limit of infinitely many', 'middle', 't s')
    return f


def sections_figure():
    f = Figure(900, 230, 'Cross-sections of four common transmission lines')
    circle(f, 110, 100, 62, 'shade')
    circle(f, 110, 100, 62, 'w bold')
    circle(f, 110, 100, 12, 'fill')
    line(f, 118, 92, 186, 40, 'w faint')
    text(f, 190, 40, 'd', 'start', 't s')
    dimension(f, 48, 182, 172, 182, 'D')
    text(f, 110, 214, 'coax', 'middle', 't b')
    rect(f, 262, 92, 136, 16, 'shade', rx=8)
    circle(f, 280, 100, 10, 'fill')
    circle(f, 380, 100, 10, 'fill')
    dimension(f, 280, 130, 380, 130, 'D, centres')
    text(f, 330, 214, 'twin lead', 'middle', 't b')
    rect(f, 460, 110, 200, 44, 'shade')
    rect(f, 460, 154, 200, 8, 'fill')
    rect(f, 540, 101, 40, 9, 'fill')
    dimension(f, 540, 88, 580, 88, 'w')
    dimension(f, 676, 110, 676, 154, None)
    text(f, 684, 136, 'h', 'start', 't s')
    text(f, 560, 182, 'return plane', 'middle', 't s')
    text(f, 560, 214, 'microstrip', 'middle', 't b')
    rect(f, 720, 60, 160, 94, 'shade')
    rect(f, 720, 52, 160, 8, 'fill')
    rect(f, 720, 154, 160, 8, 'fill')
    rect(f, 780, 102, 40, 9, 'fill')
    dimension(f, 780, 126, 820, 126, 'w')
    dimension(f, 892, 60, 892, 154, None)
    text(f, 896, 110, 'b', 'start', 't s')
    text(f, 800, 214, 'stripline', 'middle', 't b')
    return f


def standing():
    f = Figure(900, 270, 'Voltage amplitude along a line for four loads')
    plot = Plot(f, 70, 50, 640, 170, (0, 1), (0, 2.2))
    plot.axes('d / λ', '|V| / |V^+|', [(k / 4, f'{k / 4:g}') for k in range(5)],
              [(0, '0'), (1, '1'), (2, '2')], grid=True)
    for cls, (g, words) in zip(phases(f, 4, 12), STANDING_CASES):
        begin(f, cls)
        plot.curve(plot.points(lambda d: abs(1 + g * cmath.exp(-4j * math.pi * d)), 0, 1, 400))
        text(f, 730, 120, words, 'start', 't s')
        end(f)
    text(f, plot.X(0), 250, 'load at d = 0', 'start', 't s')
    return f


def stubs():
    f = Figure(900, 270, 'Reactance looking into short- and open-circuited stubs')
    plot = Plot(f, 70, 30, 560, 200, (0, 0.5), (-4, 4))
    plot.axes('ℓ / λ', 'X / Z_0', [(0, '0'), (1 / 8, '1/8'), (1 / 4, '1/4'), (3 / 8, '3/8'), (1 / 2, '1/2')],
              [(k, str(k)) for k in (-4, -2, 0, 2, 4)], grid=True, yzero=0)
    beta = lambda length: 2 * math.pi * length
    plot.curve(plot.points(lambda l: math.tan(beta(l)), 0, 0.2475, 300))
    plot.curve(plot.points(lambda l: math.tan(beta(l)), 0.2525, 0.5, 300))
    plot.curve(plot.points(lambda l: -1 / math.tan(beta(l)), 0.0025, 0.4975, 600), 'w curve dash')
    for k, words in enumerate(('solid: short-circuited end, jZ_0 tan βℓ',
                               'dashed: open end, −jZ_0 cot βℓ',
                               'positive: inductive; negative: capacitive',
                               'every λ/4 the stub swaps short and open')):
        text(f, 670, 40 + 22 * k, words, 'start', 't s')
    return f


def quarter_wave():
    f = Figure(900, 260, 'Reflection off a quarter-wave transformer across frequency')
    plot = Plot(f, 70, 30, 560, 190, (0, 2), (0, 0.85))
    plot.axes('f / f_0', '|Γ|', [(k / 2, f'{k / 2:g}') for k in range(5)],
              [(0.1, '0.1'), (0.4, '0.4'), (0.8, '0.8')], grid=True)
    styles = ('w curve', 'w curve dash', 'w curve dots')
    for ratio, cls in zip((2, 4, 10), styles):
        z1 = Z0 * math.sqrt(ratio)
        plot.curve(plot.points(lambda x: abs(gamma(z_in(Z0 * ratio, z1, math.pi / 2 * x))), 0, 2, 400), cls)
    for k, words in enumerate(('solid: 100 Ω load', 'dashed: 200 Ω load', 'dotted: 500 Ω load',
                               'all on a 50 Ω line; thin line: |Γ| = 0.1')):
        text(f, 660, 80 + 22 * k, words, 'start', 't s')
    plot.curve([(0, 0.1), (2, 0.1)], 'w thin dash')
    return f


def lattice_figure():
    waves, loads, sources = lattice(3.3, 10.0, Z0, 1e9, 4)
    f = Figure(900, 330, 'Bounce diagram and waveforms for a 10 Ω driver on an open-ended 50 Ω line')
    xs, xl, y0, scale = 90, 330, 50, 30
    line(f, xs, y0, xs, y0 + 8.4 * scale, 'w')
    line(f, xl, y0, xl, y0 + 8.4 * scale, 'w')
    text(f, xs, 30, 'source', 'middle', 't s')
    text(f, xl, 30, 'load', 'middle', 't s')
    for t in range(0, 9, 2):
        text(f, xs - 12, y0 + t * scale + 4, f'{t} ns', 'end', 't s')
    for k, wave in enumerate(waves):
        a, b = (xs, xl) if k % 2 == 0 else (xl, xs)
        arrow(f, a, y0 + k * scale, b, y0 + (k + 1) * scale, 'w thin', 7)
        mx, my = (a + b) / 2, y0 + (k + 0.5) * scale
        text(f, mx + (10 if k % 2 == 0 else -10), my - 4, f'{wave:+.2f} V', 'start' if k % 2 == 0 else 'end', 't s')
    plot = Plot(f, 450, 60, 400, 220, (0, 9), (0, 6))
    plot.axes('t (ns)', 'v', [(k, str(k)) for k in range(0, 10)], [(3.3, '3.3'), (5.5, '5.5')], grid=True)
    plot.curve(held(loads, 1, 2, 9))
    plot.curve(held(sources, 0, 2, 9), 'w curve dash')
    text(f, 460, 312, 'solid: at the load; dashed: at the source; both settle to 3.3 V', 'start', 't s')
    return f


def ends_figure():
    f = Figure(900, 250, 'Far-end voltage for three ways of driving the same line')
    plot = Plot(f, 70, 40, 560, 170, (0, 10), (0, 6))
    plot.axes('t (ns)', 'v', [(k, str(k)) for k in range(0, 11, 2)], [(2.75, '2.75'), (3.3, '3.3'), (5.5, '5.5')],
              grid=True)
    cases = ((10.0, 1e9, 'w curve'), (50.0, 1e9, 'w curve dash'), (10.0, 50.0, 'w curve dots'))
    for rs, rl, cls in cases:
        _, loads, _ = lattice(3.3, rs, Z0, rl, 5)
        plot.curve(held(loads, 1, 2, 10), cls)
    for k, words in enumerate(('solid: unterminated, rings', 'dashed: series-terminated, clean 3.3 V',
                               'dotted: end-terminated, clean but 2.75 V', '(the 10 Ω driver sags under 50 Ω)')):
        text(f, 660, 80 + 22 * k, words, 'start', 't s')
    return f


def terminations_figure():
    f = Figure(900, 250, 'Four ways to terminate a line')
    for k, name in enumerate(('series', 'end', 'Thevenin', 'RC')):
        x = 20 + 225 * k
        rect(f, x, 58, 30, 34)
        text(f, x + 15, 80, 'D', 'middle', 't s')
        start = x + 30
        if name == 'series':
            two(f, 'R', (start, 75), (start + 50, 75), label='R_T')
            start += 50
        rect(f, start, 69, x + 150 - start, 12, 'w thin')
        text(f, (start + x + 150) / 2, 64, 'Z_0', 'middle', 't s')
        tap = x + 162
        wire(f, (x + 150, 75), (x + 180, 75))
        rect(f, x + 180, 63, 24, 24)
        text(f, x + 192, 80, 'R', 'middle', 't s')
        if name != 'series':
            dot(f, tap, 75)
        if name == 'end':
            two(f, 'R', (tap, 75), (tap, 145), label='Z_0', side=-1)
            ground(f, tap, 145)
        elif name == 'Thevenin':
            rail(f, tap, 20, 'V_CC')
            two(f, 'R', (tap, 30), (tap, 75), label='R_1', side=-1)
            two(f, 'R', (tap, 75), (tap, 145), label='R_2', side=-1)
            ground(f, tap, 145)
        elif name == 'RC':
            two(f, 'R', (tap, 75), (tap, 125), label='Z_0', side=-1)
            two(f, 'C', (tap, 125), (tap, 175), label='C', side=-1)
            ground(f, tap, 175)
        text(f, x + 100, 225, name, 'middle', 't b')
    return f


def losses_figure():
    f = Figure(900, 270, 'Attenuation of a 50 Ω microstrip on FR-4 against frequency')
    plot = Plot(f, 80, 30, 560, 200, (1e7, 2e10), (0.1, 100), xlog=True, ylog=True)
    plot.axes('f', 'dB/m', [(1e7, '10 MHz'), (1e8, '100 MHz'), (1e9, '1 GHz'), (1e10, '10 GHz')],
              [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')], grid=True)
    mu0, sigma, db = 4e-7 * math.pi, 5.8e7, 20 / math.log(10)
    w, z0, er, e_eff, tan_d = 0.389e-3, 50.2, 4.3, 3.266, 0.02
    cond = lambda f_: db * math.sqrt(math.pi * f_ * mu0 / sigma) / (z0 * w)
    diel = lambda f_: db * 2 * math.pi * f_ / C0 * er * (e_eff - 1) * tan_d / (2 * math.sqrt(e_eff) * (er - 1))
    plot.curve(plot.points(cond, samples=200), 'w curve dash')
    plot.curve(plot.points(diel, samples=200), 'w curve dots')
    plot.curve(plot.points(lambda f_: cond(f_) + diel(f_), samples=200))
    for k, words in enumerate(('dashed: conductor, rises as √f', 'dotted: dielectric, rises as f',
                               'solid: total', 'w 0.389 mm, h 0.2 mm, tan δ 0.02')):
        text(f, 670, 80 + 22 * k, words, 'start', 't s')
    return f


def tdr_figure():
    f = Figure(900, 270, 'What a small capacitor and a small inductor reflect')
    plot = Plot(f, 80, 30, 560, 200, (0, 600), (-0.5, 0.5))
    plot.axes('t (ps)', 'v_r / v_i', [(k, str(k)) for k in range(0, 601, 100)],
              [(-0.4, '−0.4'), (0, '0'), (0.4, '0.4')], grid=True, yzero=0)
    plot.curve(plot.points(lambda t: ramp_reflection(50, 100, -1, t), 0, 600, 300))
    plot.curve(plot.points(lambda t: ramp_reflection(50, 500, -1, t), 0, 600, 300), 'w curve dash')
    plot.curve(plot.points(lambda t: ramp_reflection(30, 100, +1, t), 0, 600, 300), 'w curve dots')
    for k, words in enumerate(('solid: 2 pF mid-line, 100 ps edge', 'dashed: 2 pF, 500 ps edge',
                               'dotted: 3 nH in series, 100 ps edge', 'on a 50 Ω line')):
        text(f, 670, 40 + 22 * k, words, 'start', 't s')
    return f


def clipped(points, x0, y0, x1, y1):
    """The runs of a polyline that lie inside a rectangle."""
    runs, run = [], []
    for x, y in points:
        if x0 <= x <= x1 and y0 <= y <= y1:
            run.append((x, y))
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return [r for r in runs if len(r) > 1]


def level_above(grid, level, x, y0, y1):
    """Where the potential falls through level going up the line x from y0 to y1 (bisection)."""
    for _ in range(40):
        middle = (y0 + y1) / 2
        if grid.potential(x, middle) > level:
            y0 = middle
        else:
            y1 = middle
    return x, (y0 + y1) / 2


def fields_figure():
    """Field lines in the four cross-sections; returns the figure and the solved microstrip numbers."""
    f = Figure(900, 270, 'Electric and magnetic field lines in four transmission lines')

    def draw(runs, ox, oy, scale, cls, box):
        x0, y0, x1, y1 = box
        for points in runs:
            for run in clipped(points, x0, y0, x1, y1):
                screen = simplify([(ox + x * scale, oy - y * scale) for x, y in run])
                f.add(f'<path class="{cls}" d="{poly(screen)}"/>')

    ox, oy, a, b, s = 110, 120, 0.3, 1.0, 80
    circle(f, ox, oy, b * s, 'shade')
    for k in range(16):
        angle = 2 * math.pi * (k + 0.5) / 16
        line(f, ox + a * s * math.cos(angle), oy + a * s * math.sin(angle), ox + b * s * math.cos(angle),
             oy + b * s * math.sin(angle), 'w thin')
    for k in range(1, 5):
        circle(f, ox, oy, a * (b / a) ** (k / 5) * s, 'w thin dash')
    circle(f, ox, oy, b * s, 'w bold')
    circle(f, ox, oy, a * s, 'fill')
    text(f, ox, 250, 'coax', 'middle', 't b')
    ox, oy, s, r = 330, 120, 50, 0.3
    a = math.sqrt(1 - r * r)
    box = (-1.95, -1.9, 1.95, 1.9)
    curves = []
    for k in range(1, 8):
        psi = math.pi * k / 8
        cy, radius = a / math.tan(psi), a / math.sin(psi)
        for sign in (1, -1):
            ring = [(radius * math.cos(2 * math.pi * n / 360), sign * (cy + radius * math.sin(2 * math.pi * n / 360)))
                    for n in range(361)]
            outside = [(x, y) if math.hypot(x - 1, y) > r and math.hypot(x + 1, y) > r else (9, 9) for x, y in ring]
            curves.append(outside)
    curves.append([(-1 + r, 0), (1 - r, 0)])
    draw(curves, ox, oy, s, 'w thin', box)
    loops = []
    k0 = math.atanh(a)
    for frac in (0.75, 0.55, 0.38):
        k = k0 * frac
        for sign in (1, -1):
            cx, radius = sign * a / math.tanh(k), a / math.sinh(k)
            loops.append([(cx + radius * math.cos(2 * math.pi * n / 240), radius * math.sin(2 * math.pi * n / 240))
                          for n in range(241)])
    draw(loops, ox, oy, s, 'w thin dash', box)
    circle(f, ox - s, oy, r * s, 'fill')
    circle(f, ox + s, oy, r * s, 'fill')
    text(f, ox, 250, 'twin lead', 'middle', 't b')
    board, air = fields.microstrip(2.0, 1.0, 0.0, 4.3, 0.1)
    z_grid, e_grid = fields.impedance(board, air, (-1.15, 0.85, 1.15, 1.15))
    ox, oy, s = 560, 190, 34
    box = (-3.2, -0.12, 3.2, 4.2)
    rect(f, ox - 3.2 * s, oy - 1.0 * s, 6.4 * s, 1.0 * s, 'shade')
    draw(board.field_lines((-1.15, 0.85, 1.15, 1.15), 26), ox, oy, s, 'w thin', box)
    starts = [level_above(air, level, 0, 1.01, 6.5) for level in (0.7, 0.45, 0.28, 0.16)]
    draw([air.contour(level, start) for level, start in zip((0.7, 0.45, 0.28, 0.16), starts)], ox, oy, s,
         'w thin dash', box)
    rect(f, ox - 3.2 * s, oy, 6.4 * s, 5, 'fill')
    rect(f, ox - 1.0 * s, oy - 1.0 * s - 2.5, 2.0 * s, 5, 'fill')
    text(f, ox, 250, 'microstrip', 'middle', 't b')
    grid = fields.stripline(1.0, 2.0, 0.0, 4.3, 1 / 16)
    ox, oy, s = 795, 175, 52
    box = (-1.85, 0.0, 1.85, 2.0)
    rect(f, ox - 1.85 * s, oy - 2.0 * s, 3.7 * s, 2.0 * s, 'shade')
    draw(grid.field_lines((-0.6, 0.9, 0.6, 1.1), 22), ox, oy, s, 'w thin', box)
    starts = [level_above(grid, level, 0, 1.01, 1.99) for level in (0.75, 0.5, 0.28)]
    draw([grid.contour(level, start) for level, start in zip((0.75, 0.5, 0.28), starts)], ox, oy, s,
         'w thin dash', box)
    rect(f, ox - 1.85 * s, oy - 2.0 * s - 5, 3.7 * s, 5, 'fill')
    rect(f, ox - 1.85 * s, oy, 3.7 * s, 5, 'fill')
    rect(f, ox - 0.5 * s, oy - 1.0 * s - 2.5, 1.0 * s, 5, 'fill')
    text(f, ox, 250, 'stripline', 'middle', 't b')
    _, z_formula = microstrip(2.0, 1.0, 4.3)
    return f, z_grid, e_grid, z_formula


STANDING_CASES = ((0.0, 'matched, Γ = 0: flat'), (1 / 3, 'Z_L = 2Z_0, Γ = 1/3: VSWR 2'),
                  (-1.0, 'short, Γ = −1: zero at the load'), (1.0, 'open, Γ = +1: maximum at the load'))
