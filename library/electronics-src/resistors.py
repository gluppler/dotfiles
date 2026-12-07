import math

from books import AOE, BOGATIN, OTT, sources
from draw import Figure, Plot, arrow, dot, flow, line, path, pot, rect, terminal, text, two, wire
from page import code_set, eq, fig, link, ol, p, table

NAME = '14-resistors'
TITLE = 'Resistors'
LEDE = ('The commonest part on a board and its many kinds: what resistors are made of, the standard values and '
        'how they are marked, chip sizes, the limits on power, voltage and temperature, noise, behaviour at high '
        'frequency, current-sense shunts, networks, potentiometers, and resistors that measure.')

# Greys for the materials in the drawings, and the real colours of the colour code.
MATERIALS = ('.rs-sub{fill:#3a3a3a}.rs-film{fill:#9a9a9a}.rs-glass{fill:#56606a}.rs-silver{fill:#e8e8e8}'
             '.rs-nickel{fill:#7a7a7a}.rs-tin{fill:#c4c4c4}.rs-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}'
             '.rs-cut{fill:none;stroke:#000;stroke-width:7;stroke-linecap:butt}.rs-groove{fill:none;stroke:#111;'
             'stroke-width:3}.rs-core{fill:#4a4a4a}')
COLOURS = {'black': '#050505', 'brown': '#8b4a1c', 'red': '#d32f2f', 'orange': '#f57c00', 'yellow': '#fbc02d',
           'green': '#2e9d48', 'blue': '#1e74d0', 'violet': '#8e3fc0', 'grey': '#9e9e9e', 'white': '#f4f4f4',
           'gold': '#c9a43a', 'silver': '#c4c8cc'}


def construction():
    f = Figure(900, 280, 'Inside a thick-film chip resistor, in section and from above')
    f.css.append(MATERIALS)
    # Section: the terminations first, so the substrate covers their middle.
    for x0 in (36, 384):
        rect(f, x0, 112, 100, 82, 'rs-tin', 4)
        rect(f, x0 + 4, 116, 92, 74, 'rs-nickel', 3)
        rect(f, x0 + 8, 120, 84, 66, 'rs-silver', 2)
    rect(f, 60, 128, 400, 52, 'rs-sub')
    rect(f, 60, 120, 76, 8, 'rs-silver')
    rect(f, 384, 120, 76, 8, 'rs-silver')
    rect(f, 112, 116, 296, 12, 'rs-film')
    rect(f, 130, 102, 260, 16, 'rs-glass', 6)
    labels = ((260, 110, 260, 40, 'glass and protective coat'), (230, 122, 150, 66, 'resistive film'),
              (100, 124, 70, 40, 'silver electrode'), (260, 160, 260, 236, 'alumina substrate'),
              (40, 186, 64, 236, 'nickel barrier'), (482, 150, 482, 236, 'tin plating'))
    for x1, y1, x2, y2, words in labels:
        line(f, x1, y1, x2, y2 + (6 if y2 < y1 else -14), 'w thin dim')
        text(f, x2, y2, words, 'middle', 't s')
    text(f, 260, 266, 'in section, not to scale', 'middle', 't s')
    # From above: the film between the end electrodes, with an L-shaped laser cut.
    rect(f, 570, 60, 290, 150, 'rs-sub')
    rect(f, 570, 60, 46, 150, 'rs-tin')
    rect(f, 814, 60, 46, 150, 'rs-tin')
    rect(f, 616, 84, 198, 102, 'rs-film')
    path(f, 'M 700 84 V 150 H 752', 'rs-cut')
    flow(f, [(616, 120), (660, 132), (690, 166), (760, 168), (790, 140), (814, 120)], 1.4)
    text(f, 700, 76, 'laser cut', 'middle', 't s')
    text(f, 715, 236, 'the current must go round the cut,', 'middle', 't s')
    text(f, 715, 250, 'so cutting deeper raises the value', 'middle', 't s')
    text(f, 715, 266, 'from above', 'middle', 't s')
    return f


def leaded():
    f = Figure(900, 230, 'Inside three kinds of leaded resistor')
    f.css.append(MATERIALS)
    for k, (title, note, more) in enumerate((('film', 'a helix cut through the film', 'sets the value'),
                                             ('wirewound', 'resistance wire wound', 'on a ceramic core'),
                                             ('composition', 'a solid slug of carbon', 'and binder'))):
        x = 150 + 300 * k
        line(f, x - 140, 100, x - 86, 100)
        line(f, x + 86, 100, x + 140, 100)
        if k == 0:
            rect(f, x - 86, 74, 172, 52, 'rs-core', 8)
            rect(f, x - 70, 78, 140, 44, 'rs-film')
            for i in range(9):
                line(f, x - 64 + 15 * i, 78, x - 56 + 15 * i, 122, 'rs-groove')
            rect(f, x - 92, 70, 22, 60, 'rs-tin', 4)
            rect(f, x + 70, 70, 22, 60, 'rs-tin', 4)
        elif k == 1:
            rect(f, x - 86, 78, 172, 44, 'rs-core', 6)
            for i in range(34):
                line(f, x - 76 + 4.5 * i, 80, x - 72 + 4.5 * i, 120, 'w thin')
            rect(f, x - 92, 72, 16, 56, 'rs-tin', 3)
            rect(f, x + 76, 72, 16, 56, 'rs-tin', 3)
        else:
            rect(f, x - 86, 76, 172, 48, 'rs-body', 22)
            seed = 7
            for i in range(70):
                seed = (seed * 1103515245 + 12345) % 2147483648
                dot(f, x - 72 + (seed >> 16) % 144, 84 + (seed >> 8) % 32, 1.6, 'rs-film')
        text(f, x, 160, title)
        text(f, x, 180, note, 'middle', 't s')
        text(f, x, 195, more, 'middle', 't s')
    return f


def band(f, x, y, h, colour):
    f.add(f'<rect class="rs-band-{colour}" x="{x - 7}" y="{y}" width="14" height="{h}"/>')


def bands():
    f = Figure(900, 300, 'Reading colour bands and chip codes')
    f.css.append(MATERIALS + ''.join(f'.rs-band-{name}{{fill:{value};stroke:#666;stroke-width:.8}}'
                                     for name, value in COLOURS.items()) + '.rs-beige{fill:#d9c9a3}.rs-blue{fill:#7fa8c9}')
    sets = (('brown black orange gold', 'rs-beige', ('1', '0', '× 1 k', '± 5 %'), '10 kΩ ± 5 %'),
            ('orange orange black brown brown', 'rs-blue', ('3', '3', '0', '× 10', '± 1 %'), '3.30 kΩ ± 1 %'))
    for k, (names, body, meanings, value) in enumerate(sets):
        x0 = 70 + 430 * k
        line(f, x0 - 50, 80, x0, 80)
        line(f, x0 + 280, 80, x0 + 330, 80)
        rect(f, x0, 50, 280, 60, body, 26)
        colours = names.split()
        xs = [x0 + 50 + 32 * i for i in range(len(colours) - 1)] + [x0 + 236]
        for xb, colour, meaning in zip(xs, colours, meanings):
            band(f, xb, 50, 60, colour)
            line(f, xb, 112, xb, 128, 'w thin dim')
            text(f, xb, 144, meaning, 'middle', 't s')
        text(f, x0 + 140, 30, names, 'middle', 't s')
        text(f, x0 + 140, 172, value)
    for k, (code, value) in enumerate((('103', '10 × 10³ = 10 kΩ'), ('4R7', '4.7 Ω, R is the point'),
                                       ('1002', '100 × 10² = 10.0 kΩ'), ('01C', 'EIA-96: 100 × 100 = 10.0 kΩ'))):
        x = 120 + 220 * k
        rect(f, x - 40, 206, 80, 40, 'rs-sub', 2)
        rect(f, x - 52, 206, 12, 40, 'rs-tin')
        rect(f, x + 40, 206, 12, 40, 'rs-tin')
        text(f, x, 232, code, 'middle', 't')
        text(f, x, 270, value, 'middle', 't s')
    return f


SIZES = (('01005', '0402', 0.4, 0.2), ('0201', '0603', 0.6, 0.3), ('0402', '1005', 1.0, 0.5),
         ('0603', '1608', 1.6, 0.8), ('0805', '2012', 2.0, 1.25), ('1206', '3216', 3.2, 1.6),
         ('1210', '3225', 3.2, 2.5), ('2010', '5025', 5.0, 2.5), ('2512', '6332', 6.3, 3.2))


def sizes():
    f = Figure(900, 240, 'Chip resistor sizes, drawn to scale')
    f.css.append(MATERIALS)
    scale, x, base = 25, 30, 150
    for imperial, metric, length, width in SIZES:
        w, h = length * scale, width * scale
        end = max(2.0, w * 0.18)
        rect(f, x, base - h, w, h, 'rs-sub')
        rect(f, x, base - h, end, h, 'rs-tin')
        rect(f, x + w - end, base - h, end, h, 'rs-tin')
        text(f, x + w / 2, base + 22, imperial, 'middle', 't s')
        text(f, x + w / 2, base + 38, metric, 'middle', 't s')
        x += w + 34
    line(f, 30, 214, 30 + scale, 214, 'w')
    line(f, 30, 209, 30, 219, 'w thin')
    line(f, 30 + scale, 209, 30 + scale, 219, 'w thin')
    text(f, 64, 218, '1 mm', 'start', 't s')
    text(f, 870, 218, 'upper names: inches (hundredths); lower: metric (tenths of a millimetre)', 'end', 't s')
    return f


def derating():
    f = Figure(900, 270, 'Power derating with temperature, and the voltage limit')
    plot = Plot(f, 70, 40, 330, 170, (-55, 175), (0, 110))
    plot.axes('T, °C', 'P / P_{rated}', [(-55, '−55'), (0, '0'), (70, '70'), (155, '155'), (175, '')],
              [(0, '0'), (50, '50 %'), (100, '100 %')], grid=True)
    plot.curve([(-55, 100), (70, 100), (155, 0), (175, 0)], 'w curve')
    plot.mark(70, 100, 'full power to 70 °C', 'start', 6, -8)
    plot.mark(155, 0, 'none at 155 °C', 'end', -6, -8)
    plot = Plot(f, 520, 40, 330, 170, (1e3, 1e7), (1e-3, 0.3), xlog=True, ylog=True)
    plot.axes('R', 'P_{max}', [(1e3, '1 k'), (1e4, '10 k'), (1e5, '100 k'), (1e6, '1 M'), (1e7, '10 MΩ')],
              [(1e-3, '1 mW'), (1e-2, '10 mW'), (0.1, '0.1 W')], grid=True)
    plot.curve(lambda r: 75 * 75 / r, 'w thin dash')
    plot.curve([(1e3, 0.1), (1e7, 0.1)], 'w thin dots')
    plot.curve(lambda r: min(0.1, 75 * 75 / r), 'w curve')
    plot.mark(56250, 0.1, 'critical R, 56 kΩ', 'start', 6, -8)
    text(f, plot.X(2e6) + 4, plot.Y(75 * 75 / 2e6) - 10, 'V_{max}^2 / R', 'start', 't s')
    text(f, 685, 258, '0603: 0.1 W, 75 V', 'middle', 't s')
    return f


def noise_figure():
    f = Figure(900, 280, 'Noise density of a 100 kΩ resistor with 10 V across it')
    k, t, r, volts = 1.380649e-23, 300.0, 100e3, 10.0
    thermal = math.sqrt(4 * k * t * r)
    plot = Plot(f, 110, 30, 640, 200, (1, 1e5), (1e-8, 3e-6), xlog=True, ylog=True)
    plot.axes('f', 'e_n', [(1, '1 Hz'), (10, '10'), (100, '100'), (1e3, '1 k'), (1e4, '10 k'), (1e5, '100 kHz')],
              [(1e-8, '10 nV/√Hz'), (1e-7, '100 n'), (1e-6, '1 µ')], grid=True)
    for index, cls, words in ((-10, 'w curve', 'thick film, −10 dB'), (-30, 'w curve dash', 'thin film, −30 dB')):
        per = 10 ** (index / 20) * 1e-6 * volts
        drawn = plot.curve(lambda fq: math.sqrt(thermal * thermal + per * per / (math.log(10) * fq)), cls)
        corner = per * per / (math.log(10) * thermal * thermal)
        plot.mark(corner, thermal * math.sqrt(2), f'corner {corner:.0f} Hz', 'start', 6, -8)
        text(f, drawn[0][0] + 8, drawn[0][1] - 6, words, 'start', 't s')
    plot.curve([(1, thermal), (1e5, thermal)], 'w thin dots')
    text(f, plot.X(1e5) + 8, plot.Y(thermal) + 4, 'thermal, 40.7 nV/√Hz', 'start', 't s')
    return f


def equivalent():
    f = Figure(900, 280, 'The model of a real resistor and its impedance against frequency')
    terminal(f, 40, 120)
    two(f, 'L', (40, 120), (130, 120), label='L', value='0.5 nH')
    two(f, 'R', (130, 120), (220, 120), label='R')
    terminal(f, 260, 120)
    wire(f, (220, 120), (260, 120))
    wire(f, (40, 120), (40, 190), (115, 190))
    wire(f, (185, 190), (260, 190), (260, 120))
    two(f, 'C', (115, 190), (185, 190), label='C', value='0.05 pF', side=-1)
    dot(f, 40, 120)
    dot(f, 260, 120)
    text(f, 150, 250, 'an 0603 chip, roughly', 'middle', 't s')
    plot = Plot(f, 380, 30, 400, 200, (1e6, 1e10), (0.01, 30), xlog=True, ylog=True)
    plot.axes('f', '|Z| / R', [(1e6, '1 MHz'), (1e7, '10 M'), (1e8, '100 M'), (1e9, '1 G'), (1e10, '10 GHz')],
              [(0.01, '0.01'), (0.1, '0.1'), (1, '1'), (10, '10')], grid=True)
    ell, cap = 0.5e-9, 0.05e-12
    for r in (1.0, 10.0, 100.0, 1e3, 10e3):
        def ratio(fq, r=r):
            w = 2 * math.pi * fq
            return abs(complex(r, w * ell) / complex(1 - w * w * ell * cap, w * r * cap)) / r
        drawn = plot.curve(ratio, 'w curve' if r == 100.0 else 'w thin')
        x, y = drawn[-1]
        names = {1.0: '1 Ω', 10.0: '10 Ω', 100.0: '100 Ω', 1e3: '1 kΩ', 10e3: '10 kΩ'}
        text(f, x + 8, y + 4, names[r], 'start', 't s')
    return f


def kelvin():
    f = Figure(900, 270, 'A four-terminal current-sense connection')
    f.css.append(MATERIALS)
    rect(f, 250, 90, 116, 60, 'rs-tin')
    rect(f, 534, 90, 116, 60, 'rs-tin')
    rect(f, 366, 104, 168, 32, 'rs-film')
    line(f, 60, 120, 250, 120, 'w heavy')
    line(f, 650, 120, 840, 120, 'w heavy')
    flow(f, [(60, 120), (250, 120), (450, 120), (650, 120), (840, 120)], 1.2)
    text(f, 60, 100, 'current in', 'start', 't s')
    text(f, 840, 100, 'current out', 'end', 't s')
    text(f, 308, 82, 'pad and solder', 'middle', 't s')
    text(f, 592, 82, 'pad and solder', 'middle', 't s')
    text(f, 450, 96, 'element', 'middle', 't s')
    wire(f, (366, 150), (366, 200), (420, 200), (420, 214))
    wire(f, (534, 150), (534, 200), (480, 200), (480, 214))
    dot(f, 366, 150)
    dot(f, 534, 150)
    rect(f, 400, 214, 100, 34, 'w thin', 4)
    text(f, 450, 236, 'amplifier', 'middle', 't s')
    text(f, 360, 176, 'sense', 'end', 't s')
    text(f, 540, 176, 'sense', 'start', 't s')
    for k, words in enumerate(('the sense tracks leave the element', 'where it meets the pads, so the pads',
                               'and solder are outside what is measured')):
        text(f, 40, 200 + 16 * k, words, 'start', 't s')
    return f


def pots():
    f = Figure(900, 280, 'A potentiometer and its tapers')
    wiper = pot(f, (100, 60), (100, 200), label='10 kΩ', side=1)
    text(f, 100, 50, 'A', 'middle', 't')
    text(f, 100, 220, 'B', 'middle', 't')
    terminal(f, 100, 60)
    terminal(f, 100, 200)
    terminal(f, wiper[0], wiper[1])
    text(f, wiper[0] + 12, wiper[1] + 4, 'W, the wiper', 'start', 't')
    plot = Plot(f, 360, 30, 300, 200, (0, 1), (0, 1))
    plot.axes('travel', 'V_W / V_A', [(0, '0'), (0.5, '0.5'), (1, '1')], [(0, '0'), (0.5, '0.5'), (1, '1')], grid=True)
    curves = (('linear, B taper', lambda x: x, 'w curve'),
              ('audio, A taper', lambda x: (81 ** x - 1) / 80, 'w curve dash'),
              ('reverse, C taper', lambda x: 1 - (81 ** (1 - x) - 1) / 80, 'w thin dots'),
              ('linear into 10 kΩ', lambda x: x / (1 + x * (1 - x)), 'w thin'))
    for k, (words, fn, cls) in enumerate(curves):
        plot.curve(fn, cls)
        y = 60 + 22 * k
        line(f, 700, y, 740, y, cls)
        text(f, 750, y + 4, words, 'start', 't s')
    return f


def bridge():
    f = Figure(900, 290, 'A strain gauge in a quarter bridge')
    top, left, right, bottom = (450, 40), (340, 140), (560, 140), (450, 240)
    two(f, 'R', top, left, label='R', side=-1)
    two(f, 'R', top, right, label='R', side=1)
    two(f, 'R', left, bottom, label='R', side=-1)
    two(f, 'Rvar', right, bottom, label='gauge', value='R + ΔR', side=-1)
    for x, y in (top, left, right, bottom):
        dot(f, x, y)
    wire(f, top, (220, 40), (220, 110))
    two(f, 'B', (220, 110), (220, 170), label='V', side=-1)
    wire(f, (220, 170), (220, 240), bottom)
    flow(f, [(220, 110), (220, 40), (450, 40)], 1.2)
    flow(f, [(450, 240), (220, 240), (220, 170)], 1.2)
    two(f, 'Vm', left, right, label='V_{out}', side=-1)
    # The gauge itself: a zig-zag foil grid on a backing.
    rect(f, 690, 70, 170, 120, 'w thin', 6)
    grid = 'M 712 210 V 90' + ''.join(f' H {712 + 12 * i} V {172 if i % 2 else 90}' for i in range(1, 12)) + ' V 210'
    path(f, grid, 'w thin')
    arrow(f, 684, 130, 652, 130, 'w thin')
    arrow(f, 866, 130, 896, 130, 'w thin')
    text(f, 775, 236, 'stretched along the grid, the foil', 'middle', 't s')
    text(f, 775, 252, 'grows longer and thinner: R rises', 'middle', 't s')
    return f


def sections():
    out = [
        ('inside', 'What a resistor is made of', [
            p('A resistor is a piece of material that conducts badly on purpose, with metal terminals at its ends. '
              'Its value comes from what the material is and from its shape: a longer path gives more resistance, '
              'a wider or thicker one less.'),
            eq(r'R = \frac{\rho\,L}{w\,t} = R_s\,\frac{L}{w}', None,
               'ρ: resistivity, Ω·m; L: length; w: width; t: thickness; R_s = ρ / t, the sheet resistance'),
            p('In a film the thickness is set by the process, so makers work with the sheet resistance $R_s$, in '
              'ohms per square: a square of the film has that resistance whatever its size, because doubling its '
              'side doubles the length and the width together. A resistor\'s value is $R_s$ times the number of '
              'squares along its current path. A long, narrow path folded back and forth gives many squares and a '
              'high value; a short, wide one gives few. ' + link('10-pcb', 'tracks', 'PCB design') +
              ' counts squares the same way to size copper tracks.'),
            fig(construction(), 'Left: the film is printed across a ceramic slab and overlaps an electrode at each '
                'end; the ends are wrapped in silver, then nickel, then tin. Right: the laser cut that sets the '
                'value. The moving dots are the current, crowding round the cut.'),
            p('A chip resistor starts as a small slab of alumina, a hard white ceramic that conducts heat well and '
              'electricity not at all. The resistive film is laid across its top so that it overlaps an electrode '
              'at each end. A layer of glass and a coat of resin seal the film, and the value is often printed on '
              'that coat. Each end is then wrapped in three metals. Silver, or silver with palladium, makes the '
              'contact with the electrode. Nickel covers it as a barrier: molten solder dissolves silver, and '
              'without the nickel the end would be eaten away while soldering. Tin goes on last because solder '
              'wets it readily.'),
            p('Films cannot be printed to an exact value, so they are made slightly low and then trimmed. A laser '
              'cuts a slot into the film while the resistance is measured; the current has to go round the slot, '
              'so the value rises as the cut lengthens, and the laser stops at the target. An L-shaped cut, a '
              'plunge across the film and then a run along it, gives a coarse step and then a fine one. This is '
              'how parts of 0.1 % are made by a process whose raw spread is far wider. The tip of the cut is a '
              'weak point: current crowds there, and a surge heats it first.'),
            table(['', 'Thick film', 'Thin film'],
                  ['film', 'a paste of metal oxide (often ruthenium oxide) and glass, screen-printed about 10 µm '
                   'thick and fired', 'nickel-chromium or tantalum nitride, sputtered a fraction of a micrometre '
                   'thick'],
                  ['structure', 'grains of conductor in glass', 'a continuous layer of metal'],
                  ['tolerance', '1 % to 5 %', '0.05 % to 1 %'],
                  ['temperature coefficient', '100 to 200 ppm/°C', '5 to 50 ppm/°C'],
                  ['current noise', 'noticeable', 'very low'],
                  ['surges and ESD', 'robust', 'the thin film is easily damaged'],
                  ['cost', 'a fraction of a cent', 'several times more']),
        ]),
        ('kinds', 'Kinds of resistor', [
            p('Each construction trades cost against precision, stability, noise and the ability to survive heat '
              'and surges. The common kinds:'),
            table(['Kind', 'Made of', 'Good at', 'Weak at'],
                  ['thick-film chip', 'metal-oxide and glass paste fired on alumina', 'cheap, every value from '
                   '1 Ω to beyond 10 MΩ, robust', 'tolerance, tempco, current noise'],
                  ['thin-film chip', 'a metal layer sputtered on alumina', 'tolerance to 0.05 %, tempco to '
                   '5 ppm/°C, quiet', 'surges and ESD; cost'],
                  ['metal film, leaded', 'a nickel-chromium film on a ceramic rod, cut in a helix', '1 % or better, '
                   'quiet, easy to handle', 'the helix adds inductance'],
                  ['carbon film, leaded', 'a carbon film on a ceramic rod', 'the cheapest leaded part',
                   '5 %; a negative tempco of a few hundred ppm/°C; noisier'],
                  ['carbon composition', 'carbon powder and binder pressed into a solid slug', 'single large '
                   'pulses: the whole body soaks up the energy', 'drift, wide tolerance, noise, moisture'],
                  ['metal oxide film', 'a tin-oxide film', 'heat, high voltage; flame-proof', 'tolerance, 2 % to 5 %'],
                  ['wirewound', 'resistance wire on a ceramic or glass-fibre core', 'high power, precision, low '
                   'noise', 'inductance, unless wound in opposing halves'],
                  ['metal foil', 'a rolled alloy foil bonded to ceramic and etched to a pattern', 'tolerance to '
                   '0.005 %, tempco near 0.2 ppm/°C, stable for years', 'price'],
                  ['metal element', 'a strip of low-tempco alloy such as manganin', 'below 1 mΩ to about 1 Ω at '
                   'many amps: current sensing', 'only low values'],
                  ['MELF', 'a film on a ceramic cylinder with metal caps, for surface mounting', 'pulses, '
                   'stability, precision', 'round parts can roll off their pads'],
                  ['high voltage, high value', 'a long film path, often glazed', 'kilovolts, gigaohms',
                   'leakage across a dirty surface'],
                  ['fusible', 'a film designed to open cleanly', 'failing safely under overload', 'not a precise fuse'],
                  ['network or array', 'several resistors on one substrate', 'matched ratios and tempcos, fewer parts',
                   'fixed layout'],
                  ['zero-ohm link', 'a conductor in a resistor\'s body', 'a jumper placed like any other part',
                   'a few tens of mΩ and a current limit']),
            fig(leaded(), 'A film resistor is a coated rod with a helical groove cut through the film: the longer '
                'the helix, the higher the value. A wirewound part winds resistance wire on a core. A composition '
                'resistor is resistive all the way through.'),
            p('Some variants exist for one hazard. <em>Anti-surge</em> thick-film parts use a larger element and '
              'shallow trimming, and take many times the pulse energy of ordinary ones. <em>Anti-sulfur</em> parts '
              'protect the silver inside their terminations: in air carrying sulfur, from rubber, some industrial '
              'sites or volcanic regions, silver turns to silver sulfide, which does not conduct, and an ordinary '
              'part slowly goes open. <em>AEC-Q200</em> parts have passed the automotive stress tests.'),
        ]),
        ('values', 'Standard values', [
            p('Resistors are not made in every value. They come in the E-series of IEC 60063, named for the number '
              'of values in each decade: E6 has 6, E12 has 12, up to E192. Each value is about $10^{1/n}$ times '
              'the one before, so the values are evenly spaced on a logarithmic scale, and each decade repeats the '
              'same numbers scaled by ten.'),
            eq(r'R_k \approx 10^{k/n} \times 10^m, \qquad k = 0, 1, \ldots, n-1', 'E-series value',
               'rounded to two significant figures in E3 to E24, three in E48 to E192'),
            p('The series goes with the tolerance: E6 with 20 %, E12 with 10 %, E24 with 5 %, E48 with 2 %, E96 '
              'with 1 %, and E192 with 0.5 % and tighter. E3, E6 and E12 are every eighth, fourth and second value '
              'of E24. Eight E24 values differ from the rule, because they were in use before it was written down '
              'and were kept: 27, 30, 33, 36, 39, 43 and 47 sit one above the computed value and 82 one below.'),
            table(['Series', 'Values per decade, from 10'],
                  ['E6', '10 15 22 33 47 68'],
                  ['E12', '10 12 15 18 22 27 33 39 47 56 68 82'],
                  ['E24', '10 11 12 13 15 16 18 20 22 24 27 30 33 36 39 43 47 51 56 62 68 75 82 91']),
            p('In E6, E12 and E24 the tolerance band of each value reaches the next one, so a part of any '
              'resistance could leave the factory marked with one of them. In E48, E96 and E192 the bands leave '
              'gaps: those series exist to offer precise values, not to cover the spread. E96 follows the rule '
              'with no exceptions, and the program below prints the whole of it.'),
            code_set('eseries', 'E96 from the rule; the eight places where E24 departs from it; whether each '
                     'series with its usual tolerance covers every value; and the nearest E24 and E96 values to '
                     'four targets, chosen by ratio, not difference.'),
            p('Choose the nearest value, or when a ratio matters, the pair from the series whose ratio is closest. '
              'Two parts in series or in parallel reach values between the steps.'),
        ]),
        ('marking', 'Reading the markings', [
            fig(bands(), 'Top: four bands for a 5 % part, five for a 1 % part; the tolerance band stands apart. '
                'Bottom: chip codes, three digits, R for the decimal point, four digits, and EIA-96.'),
            table(['Colour', 'Digit', 'Multiplier', 'Tolerance', 'Tempco, 6th band'],
                  ['black', '0', '×1', '', ''],
                  ['brown', '1', '×10', '±1 %', '100 ppm/°C'],
                  ['red', '2', '×100', '±2 %', '50 ppm/°C'],
                  ['orange', '3', '×1 k', '', '15 ppm/°C'],
                  ['yellow', '4', '×10 k', '', '25 ppm/°C'],
                  ['green', '5', '×100 k', '±0.5 %', ''],
                  ['blue', '6', '×1 M', '±0.25 %', '10 ppm/°C'],
                  ['violet', '7', '×10 M', '±0.1 %', '5 ppm/°C'],
                  ['grey', '8', '', '±0.05 %', ''],
                  ['white', '9', '', '', ''],
                  ['gold', '', '×0.1', '±5 %', ''],
                  ['silver', '', '×0.01', '±10 %', ''],
                  ['none', '', '', '±20 %', '']),
            p('Leaded resistors carry the colour code of IEC 60062. With four bands the first two are digits, the '
              'third a power of ten and the fourth the tolerance; with five, three digits come first, for the '
              'three-figure values of E48 and above; a sixth band gives the temperature coefficient. Read from the '
              'end the bands crowd towards; the tolerance band is set apart, and gold or silver is never first. A '
              'single black band marks a zero-ohm link.'),
            eq(r'R = N \times 10^m', 'Marked value', 'N: the digits as a whole number; m: the multiplier, the last '
               'digit or band'),
            p('Chip resistors print a code instead. Three digits are two figures and a power of ten, for E24 parts: '
              '103 is 10 × 10³, 10 kΩ, and 000 is a zero-ohm link. Four digits are three figures and a power, for '
              '1 % parts: 1002 is 10.0 kΩ. R stands for the decimal point: 4R7 is 4.7 Ω and R010 is 10 mΩ. Small 1 % '
              'parts use EIA-96: two digits give the position of the value in E96, from 01 for 100 to 96 for 976, '
              'and a letter gives the multiplier.'),
            table(['Letter', 'Z', 'Y or R', 'X or S', 'A', 'B or H', 'C', 'D', 'E', 'F'],
                  ['Multiplier', '0.001', '0.01', '0.1', '1', '10', '100', '1 k', '10 k', '100 k']),
            p('Parts of size 0402 and smaller usually carry no marking at all: keep them on their reel or in a '
              'labelled box, or measure them.'),
            code_set('marking', 'Five sets of bands and ten chip codes decoded. In Verilog each code is a register '
                     'read one byte at a time, as a decoder in hardware would see it.'),
        ]),
        ('sizes', 'Chip sizes', [
            fig(sizes(), 'The common chip sizes at one scale. The grey ends are the terminations.'),
            table(['Inch code', 'Metric code', 'Length × width', 'Typical power', 'Typical working voltage'],
                  ['01005', '0402', '0.4 × 0.2 mm', '1/32 W', '15 V'],
                  ['0201', '0603', '0.6 × 0.3 mm', '1/20 W', '25 V'],
                  ['0402', '1005', '1.0 × 0.5 mm', '1/16 W', '50 V'],
                  ['0603', '1608', '1.6 × 0.8 mm', '1/10 W', '75 V'],
                  ['0805', '2012', '2.0 × 1.25 mm', '1/8 W', '150 V'],
                  ['1206', '3216', '3.2 × 1.6 mm', '1/4 W', '200 V'],
                  ['1210', '3225', '3.2 × 2.5 mm', '1/2 W', '200 V'],
                  ['2010', '5025', '5.0 × 2.5 mm', '3/4 W', '200 V'],
                  ['2512', '6332', '6.3 × 3.2 mm', '1 W', '200 V']),
            p('The size code gives length and width: in the inch code each pair of digits counts hundredths of an '
              'inch, so 0805 is 0.08 × 0.05 inch; in the metric code each pair counts tenths of a millimetre, so the '
              'same part is 2012. The two codes overlap: a metric 0603 is an inch 0201. A parts list should say '
              'which it uses. The power and voltage figures above are typical of general-purpose thick film; '
              'high-power ranges of the same sizes take about twice the power, and the series datasheet decides.'),
            p('<em>Wide-terminal</em> chips put the terminations on the long sides, as 0612 or 1225 for example. '
              'The heat has a shorter, wider path to the copper, so they take more power for their size, and the '
              'short current path has less inductance. Leaded parts are sized by power: a 1/4 W metal-film body is '
              'about 6 mm long and 2.3 mm across, usually fitted with its leads 10.16 mm (0.4 inch) apart.'),
            p('Below 0402, parts are hard to place and inspect by hand; 0603 and 0805 are the comfortable sizes for '
              'hand soldering.'),
        ]),
        ('power', 'Power, voltage and pulses', [
            p('A resistor turns $P = I^2 R = V^2/R$ into heat, and its power rating is what it can take '
              'continuously while the air around it is no warmer than a stated temperature, usually 70 °C for chip '
              'parts. Above that, the allowed power falls in a straight line to nothing at the hottest the element '
              'may reach, often 155 °C.'),
            eq(r'P_{max}(T) = P_{rated}\,\frac{T_{max} - T}{T_{max} - T_{knee}} \qquad T_{knee} < T < T_{max}',
               'Power derating', 'T: the ambient temperature around the part; P_rated holds up to T_knee'),
            fig(derating(), 'Left: the derating line. Right: for an 0603 part, the power allowed against the value. '
                'Up to the critical resistance the power rating limits it; above, the voltage rating does.'),
            p('Most of the heat of a chip resistor leaves through its terminations into the copper, and the rating '
              'assumes the pads and copper of the maker\'s test board. Small pads on thin tracks make the part '
              'hotter. A safe habit is to use no more than half the derated power: hot resistors drift and age '
              'faster, and they warm everything near them.'),
            p('Each size also has a maximum working voltage, set by the film and the gap between its terminals, '
              'and a higher overload voltage allowed for short tests. Where the two limits meet is the critical '
              'resistance.'),
            eq(r'R_{crit} = \frac{V_{max}^2}{P_{rated}}', 'Critical resistance',
               'below it the power rating limits a part; above it, the voltage rating'),
            p('A high value across a high voltage, such as a bleeder across a mains capacitor, may dissipate little '
              'and still break down: use several in series, so each sees a share of the voltage within its rating, '
              'or a part made for high voltage, and keep the clearance across the board between them.'),
            p('A power rating is about steady heat. A short pulse is limited instead by the energy the element can '
              'absorb before it overheats in one spot, and a thin film, or a thick film with a deep trim cut, has '
              'very little mass. A surge from switching on into a capacitor, from a discharge or from ESD can open '
              'such a part even when its average power is tiny. Datasheets give curves of the peak power allowed '
              'against pulse width; anti-surge thick film, MELF, carbon composition and ceramic composition parts '
              'take far more, and wirewound parts take a lot of energy but bring their inductance.'),
            code_set('power', 'For five sizes: the rating, the voltage limit, the critical resistance and the power '
                     'allowed at 85 °C and 125 °C; then the smallest size for each of six loads at 85 °C, using at '
                     'most half the derated power. The last needs no size of its own: its voltage is the problem.'),
        ]),
        ('temperature', 'Temperature, voltage and time', [
            p('Resistance changes with temperature. The temperature coefficient, or tempco, says by how much, in '
              'parts per million of the value per degree.'),
            eq(r'R(T) = R_{25}\,\left[1 + \alpha\,(T - 25\,°\mathrm{C})\right]', 'Temperature coefficient',
               'α in ppm/°C: 100 ppm/°C is 0.01 % per degree'),
            p('Thick film is typically 100 to 200 ppm/°C, thin film 5 to 50, metal foil below 1, and carbon film '
              'negative. The change is not quite a straight line, so datasheets often give the worst slope over '
              'two ranges, from −55 to 25 °C and from 25 to 125 °C.'),
            p('In a divider or a gain-setting pair only the ratio matters. Resistors made together on one '
              'substrate, as a network, share their process and their temperature, so their tempcos differ far '
              'less than their absolute values: a thin-film network may be 25 ppm/°C absolute but track within '
              '2 ppm/°C. For a divider of ratio $k$:'),
            eq(r'\frac{\Delta k}{k} \approx (1 - k)\,(\alpha_2 - \alpha_1)\,(T - 25\,°\mathrm{C}) \qquad k = '
               r'\frac{R_2}{R_1 + R_2}', 'Ratio drift', 'α₁, α₂: the tempcos of the upper and lower resistor'),
            p('A part that dissipates more than its partner runs warmer and drifts on its own, so in a precise '
              'divider keep the power in both small or equal. Some resistors also change with the voltage across '
              'them, mostly high-value thick film: a voltage coefficient of 5 ppm/V is 0.1 % at 200 V. And all of '
              'them drift with time: a datasheet gives the change after 1000 hours at rated power and 70 °C, after '
              'damp heat, after soldering and after thermal cycling. Thin film drifts a fraction as much as thick.'),
            code_set('drift', 'A 100 ppm/°C part across temperature; a 1:1 divider built three ways; the voltage '
                     'coefficient; and a worst-case budget adding tolerance, temperature and life drift over '
                     '−40 to 85 °C.'),
        ]),
        ('noise', 'Noise', [
            p('Every resistor makes thermal noise, from the random motion of electrons in it: Johnson noise. Its '
              'size depends only on the resistance, the temperature and the bandwidth, not on what the resistor is '
              'made of. It can be drawn as a voltage source in series or a current source in parallel.'),
            eq(r'v_n = \sqrt{4kTRB} \qquad i_n = \sqrt{\frac{4kTB}{R}}', 'Thermal noise',
               'k = 1.380649 × 10⁻²³ J/K; T in kelvin; B: the noise bandwidth in hertz'),
            p('At room temperature 1 kΩ makes about 4 nV/√Hz, and the density grows with the square root of the '
              'resistance. The only ways to reduce it are a lower resistance, a narrower bandwidth or a colder '
              'part.'),
            p('<em>Current noise</em>, also called excess noise, comes on top, and only while a direct current '
              'flows. In granular films, thick film and carbon composition, the current squeezes through contacts '
              'between grains whose resistance flickers. Its power is spread as $1/f$: the same amount in every '
              'decade of frequency, so it dominates at low frequencies. It is rated as a <em>noise index</em> in '
              'decibels relative to 1 µV of noise per volt of DC, in one decade.'),
            eq(r'V_{ex} = 10^{NI/20}\ \mu\mathrm{V/V} \times V_{DC} \times \sqrt{\log_{10}\frac{f_2}{f_1}}',
               'Current noise', 'NI: the noise index in dB; V_DC: the direct voltage across the part'),
            fig(noise_figure(), 'With 10 V across 100 kΩ, a thick film\'s current noise rises above the thermal '
                'floor below a few kilohertz; a thin film\'s only below a few tens of hertz. With no voltage across '
                'it, both make the thermal noise alone.'),
            p('So where a resistor with DC across it sits in a sensitive path, the feedback of a DC-coupled amplifier, '
              'a bridge or a reference divider, use thin film, metal film or wirewound. A larger part is quieter '
              'than a smaller one of the same kind at the same power, and a potentiometer adds the noise of its '
              'wiper.'),
            code_set('noise', 'Thermal noise for five values; then current noise for three kinds of part with 10 V '
                     'across 100 kΩ over three decades, and the total of the two, which add as squares.'),
        ]),
        ('frequency', 'At high frequency', [
            p('A real resistor has inductance in series, from its terminations and its current path, and '
              'capacitance across it, between its ends. A small chip has a few tenths of a nanohenry and a few '
              'hundredths of a picofarad; a leaded part has nanohenries from its leads and a few tenths of a '
              'picofarad, and a wirewound part far more inductance.'),
            eq(r'Z = \frac{R + j\omega L}{1 - \omega^2 LC + j\omega RC}', 'Resistor impedance',
               'R with L in series and C across both'),
            fig(equivalent(), 'The model, and |Z| / R for five values of one 0603 part. Low values rise as the '
                'inductance takes over; high values fall as the capacitance shorts them; 100 Ω stays flat longest.'),
            p('Low values, for terminations, current sensing and damping, turn inductive first, from $R/2\\pi L$. '
              'High values, for feedback around fast amplifiers or bias in radio circuits, turn capacitive from '
              '$1/2\\pi RC$. In between, the first-order effects of L and C cancel at one value:'),
            eq(r'R = \sqrt{\frac{L}{C}}', 'Flattest value', 'for a small chip this lands near 50 to 100 Ω'),
            p('That is why small chip resistors make good 50 Ω terminations into the gigahertz. For radio work use '
              'small thin-film parts; avoid wirewound unless it is wound in two opposing halves to cancel its '
              'field; and remember the capacitance across a high value: 0.5 pF across 22 MΩ is a tenth of the '
              'resistance by 145 kHz.'),
            code_set('impedance', 'The magnitude and phase of six values across five frequencies, which corner '
                     'each reaches first, and the capacitance across a leaded 22 MΩ part.'),
        ]),
        ('sense', 'Current-sense resistors', [
            p('To measure a current, pass it through a small known resistance and measure the voltage. The choice '
              'is a trade: a bigger drop gives a cleaner signal against amplifier offset and noise, but wastes '
              'power and takes voltage from the load. 50 to 100 mV at full scale is common; power stages carrying '
              'tens of amps use 10 to 20 mV.'),
            eq(r'R = \frac{V_{fs}}{I_{fs}} \qquad P = I_{fs}^2\,R', 'Shunt resistor',
               'V_fs: the drop wanted at the full-scale current I_fs'),
            fig(kelvin(), 'The current passes through the outer pads; the sense tracks start where the element '
                'meets the pads and run together to the amplifier.'),
            p('At a few milliohms the solder and the copper of the pads are a sizeable part of the total. A '
              'four-terminal, or Kelvin, connection keeps them out of the measurement: separate sense tracks take '
              'the voltage from the ends of the element itself, where no load current flows in them. Some shunts '
              'have four terminals; with two-terminal parts the footprint splits each pad, or the sense tracks '
              'leave from the inner edge of each pad. Route the two sense tracks side by side, so that magnetic '
              'fields induce the same voltage in both.'),
            p('The element is an alloy such as manganin, copper with manganese and nickel, whose tempco is tens of '
              'ppm/°C and whose thermocouple voltage against copper is about 1 µV/°C, so a few degrees between '
              'the ends adds only microvolts. Constantan, at about 40 µV/°C against copper, is a poor choice for '
              'DC. A copper track can serve as a rough shunt, but copper changes by 0.39 %/°C. On fast edges in a '
              'switching converter the shunt\'s inductance adds $L\\,di/dt$ to the signal: use wide, short shunts '
              'and filter the sense lines.'),
            code_set('shunt', 'A 5 mΩ shunt for 10 A: its power, the error of measuring across its pads, the '
                     'effect of warming on two materials, and how the thermocouple voltage matters more as the '
                     'current falls.'),
        ]),
        ('networks', 'Networks, arrays and jumpers', [
            p('Arrays put two, four or eight resistors in one chip, with terminations along the long sides. In an '
              'isolated array each resistor has its own two pins; in a bussed one, one end of each is joined to a '
              'common pin, as for a row of pull-ups. Through-hole boards use single and dual in-line networks the '
              'same way. Arrays save placements and board space for pull-ups and the series terminations of a '
              'bus.'),
            p('Precision networks are made for ratios: the ratio tolerance may be 0.01 % and the tracking 1 or '
              '2 ppm/°C, far better than separate parts. They set the gain and the common-mode rejection of a '
              'difference amplifier, which depends on how well two ratios match (' +
              link('05-opamps', 'arithmetic', 'Op-amps') + '), and build the R-2R ladders of digital-to-analogue '
              'converters.'),
            p('A zero-ohm link is a resistor body with a conductor inside: a jumper that the assembly machine places '
              'like any other part. It is not zero: typically below 50 mΩ, with a current rating of an amp or two '
              'for small sizes. Use it to select options, to cross a track on a one-layer board, or as a point '
              'where two grounds or supplies can be joined or kept apart.'),
        ]),
        ('variable', 'Potentiometers and trimmers', [
            fig(pots(), 'A potentiometer: a resistive track between A and B, and a wiper W that slides along it. '
                'Right: the output for four tapers and loads as the wiper travels from B to A.'),
            p('A potentiometer has three terminals: the two ends of a resistive track and a wiper that slides along '
              'it. Used as a divider, the wiper gives a fraction of the voltage across the ends; with the wiper '
              'joined to one end it is a variable resistor, a rheostat. The track may be carbon, cheap but noisy and '
              'worn by use; cermet, stable and the usual choice for trimmers; conductive plastic, smooth and '
              'long-lived; or wire, for power, in small steps.'),
            p('Panel potentiometers and sliders are for the user. Trimmers are set once, for calibration: '
              'single-turn ones turn by screwdriver, multi-turn ones move the wiper by a lead screw through 15 to '
              '25 turns for fine setting.'),
            p('A load on the wiper bends a linear pot\'s line downwards, most at mid-travel:'),
            eq(r'\frac{V_W}{V_A} = \frac{x}{1 + x\,(1 - x)\,R_{pot}/R_L}', 'Loaded potentiometer',
               'x: the wiper position from 0 to 1; R_L: the load on the wiper'),
            p('An audio, or log, taper changes slowly at first and fast at the end, to suit the ear\'s response to '
              'loudness: a tenth of the output at half travel. Its curve is close to'),
            eq(r'r(x) = \frac{81^x - 1}{80}', 'Audio taper', 'r(0) = 0, r(0.5) = 0.1, r(1) = 1'),
            p('Tapers are marked with letters, but not consistently: in most current catalogues A is audio and B '
              'linear, while older American parts used A for linear. Check the datasheet. Keep the current through '
              'the wiper small: DC through it wears the track and adds noise. A rheostat may carry only the current '
              'that the full track\'s rating allows.'),
            p('A digital potentiometer is a chain of resistors with an electronic switch at each joint, chosen by a '
              'counter or register set over up/down pins, I²C or SPI. Each step adds $R_{AB}/N$ to the wiper '
              'resistance:'),
            eq(r'R_{WB} = \frac{n}{N}\,R_{AB} + R_W', 'Digital potentiometer',
               'n: the code; N: the number of steps; R_W: the switch resistance in the wiper'),
            p('Its end-to-end value may be ±20 % though its ratios are accurate; its wiper resistance is tens to '
              'hundreds of ohms and changes with voltage; every terminal must stay between its supply rails; and '
              'the wiper current is limited to milliamps. Non-volatile versions keep their setting without power.'),
            code_set('pot', 'A linear pot into two loads; the audio taper at five positions; and an 8-bit digital '
                     'pot with an up/down interface. In Verilog the interface is hardware, a counter that steps on '
                     'each falling edge of INC while CS is low and stops at its ends.'),
        ]),
        ('sensors', 'Resistors that measure', [
            p('Some resistors are made to change. Thermistors change strongly with temperature: an NTC part falls '
              'as it warms, following the beta equation in ' + link('09-interfaces', 'sensors', 'Interfaces') + '; a '
              'silicon PTC sensor rises nearly in a straight line; and a ceramic switching PTC jumps sharply at a '
              'set temperature, which makes it useful as a resettable current limiter.'),
            p('A platinum resistance thermometer, or RTD, is a coil or film of platinum, stable and nearly linear '
              'from −200 to 850 °C. A Pt100 is 100 Ω at 0 °C and a Pt1000 is 1000 Ω. IEC 60751 gives its '
              'resistance and its tolerance classes: class A is ±(0.15 + 0.002|T|) °C and class B '
              '±(0.3 + 0.005|T|) °C.'),
            eq(r'R(T) = R_0\left(1 + A\,T + B\,T^2\right) \qquad A = 3.9083 \times 10^{-3},\ B = -5.775 \times '
               r'10^{-7}', 'Platinum RTD', 'for T ≥ 0 °C; below 0 °C add C (T − 100) T³ with C = −4.183 × 10⁻¹²'),
            p('Lead resistance adds to the reading, about 2.6 °C per ohm for a Pt100, so long leads use three or '
              'four wires, the Kelvin idea again. The measuring current heats the sensor, so keep it near 1 mA for '
              'a Pt100 and 0.1 mA for a Pt1000.'),
            p('A strain gauge is a fine foil grid on a thin backing, glued to a part. Stretched along the grid, the '
              'foil grows longer and thinner and its resistance rises in proportion to the strain, the fractional '
              'change in length; the gauge factor, about 2 for metal foil, is the ratio. The change is tiny, a '
              'fraction of an ohm, so the gauge sits in a Wheatstone bridge, which is balanced at zero strain and '
              'gives an output only when the gauge changes.'),
            eq(r'\frac{\Delta R}{R} = GF\,\varepsilon \qquad V_{out} = V\,\frac{x}{4\,(1 + x/2)} \quad x = GF\,'
               r'\varepsilon', 'Strain-gauge bridge', 'a quarter bridge; a half bridge gives V x / 2 and a full '
               'bridge V x'),
            fig(bridge(), 'Three fixed resistors and the gauge. At zero strain the two midpoints sit at the same '
                'voltage; strain unbalances them.'),
            p('Two gauges on opposite faces of a bending beam, one stretched and one squeezed, in adjacent arms '
              'double the output and cancel the change both see with temperature; four make a full bridge.'),
            p('Photoresistors, or light-dependent resistors, are cadmium sulfide films whose resistance falls from '
              'megohms in the dark to about a kilohm in daylight. They are slow, taking tens of milliseconds, and '
              'their cadmium restricts them under RoHS. Force-sensing resistors are polymer films whose resistance '
              'falls under pressure: good for detecting a touch, poor for measuring a force.'),
            code_set('sensing', 'A Pt100 across six temperatures against a straight line, resistance turned back '
                     'into temperature, the error from self-heating, and a 350 Ω gauge in quarter, half and full '
                     'bridges.'),
        ]),
        ('choosing', 'Choosing a resistor', [
            ol('<em>Value and tolerance</em>: the nearest series value, and E96 1 % parts unless there is a reason.',
               '<em>Power</em>: at the hottest the air around it will be, derated, with margin; check pulses '
               'separately.',
               '<em>Voltage</em>: below the working voltage of the size, or several in series.',
               '<em>Stability</em>: tempco, and tracking for ratios; thin film or a network for precision.',
               '<em>Noise</em>: thin film or metal film where DC flows through a sensitive path.',
               '<em>Frequency</em>: small parts for fast signals, no wirewound.',
               '<em>Size</em>: what the board, the assembly and the heat allow.',
               '<em>Environment</em>: anti-sulfur parts in polluted air, AEC-Q200 for vehicles, high-voltage parts '
               'near mains.'),
            table(['Failure', 'Usual causes'],
                  ['open circuit', 'overload, a surge through a thin or trimmed film, a crack from the board flexing '
                   'near an edge or a screw, sulfur attacking the silver'],
                  ['drift', 'running hot for a long time, damp, repeated temperature cycling'],
                  ['value shifted at assembly', 'too much heat while soldering or reworking'],
                  ['short or arcing', 'rare; contamination or too high a voltage across a small part']),
            p('These figures are typical, not limits. The datasheet of the series in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('inside', (f'{AOE} §1.2.2A (pp. 3–5) and appendix C §C.4 (p. 1105)',
                    f'{BOGATIN} ch. 4, §4.2–4.5 (pp. 115–124), resistivity, resistance per length and sheet resistance')),
        ('kinds', (f'{AOE} appendix C §C.1 and §C.4 with table C.1 (pp. 1104–1106)', f'{OTT} §5.4 (pp. 206–207)')),
        ('values', (f'{AOE} §1.2.2 (p. 5) and appendix C §C.2 (p. 1104)',)),
        ('marking', (f'{AOE} appendix C §C.3 and figure C.1 (p. 1105)',)),
        ('sizes', (f'{AOE} §1.2.2, the note on size codes (p. 4), and appendix C §C.1 (p. 1104)',)),
        ('temperature', (f'{AOE} appendix C, table C.1 and its notes (p. 1106)',)),
        ('noise', (f'{OTT} §5.4.1 (pp. 207–208), §8.1 (pp. 328–332) and §8.5 (pp. 338–339)',)),
        ('frequency', (f'{OTT} §5.4, figure 5-14 and table 5-3 (pp. 206–207)',)),
    ), (f'{AOE}: §1.2.2 on resistors and appendix C, "Resistor types".',
        f'{OTT}: ch. 5, "Passive components", and ch. 8, "Intrinsic noise sources".',
        f'{BOGATIN}: ch. 4, "The physical basis of resistance".'),
        'The other sections follow the published standards they name (IEC 60062 for markings, IEC 60063 for '
        'values, IEC 60751 for platinum sensors) and common engineering practice.'))
    return out
