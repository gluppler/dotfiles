"""Figures and geometric helpers for memory."""
import math
from draw import Figure, Plot, arrow, begin, circle, dimension, dot, end, flow, gate, ground, line, mosfet, path, rail, rect, sweep, text, two, wire


MEM = ('.dk-body{fill:#2a2a2a;stroke:#888;stroke-width:1.3}.dk-lead{fill:#a8a8a8}.dk-ball{fill:#c8c8c8}'
       '.dk-die{fill:#b4b4b4;stroke:#666;stroke-width:1}.dk-board{fill:#3c5a3c;stroke:#6a8a6a;stroke-width:1}'
       '.dk-sub{fill:#787878;stroke:#999;stroke-width:1}.dk-gold{fill:#c9b26b}.dk-chip{fill:#222;stroke:#777;'
       'stroke-width:1}.dk-shade{fill:#8c8c8c;opacity:.35}.dk-si{fill:#6e6e6e}.dk-ox{fill:#d8d8d8}'
       '.dk-poly{fill:#9a9a9a;stroke:#555;stroke-width:1}.dk-n{fill:#4a4a4a}.dk-e{fill:#f0f0f0}.t.dk-ink{fill:#1e1e1e}')


def block(f, x, y, w, h, title, sub=None, cls='w'):
    rect(f, x, y, w, h, cls, 4)
    text(f, x + w / 2, y + h / 2 + (-3 if sub else 4), title)
    if sub:
        text(f, x + w / 2, y + h / 2 + 13, sub, 'middle', 't s')


def hmos(f, x, y):
    """An N-channel MOSFET turned on its side: channel along y + 8 from x - 24 to x + 24, gate lead upward."""
    begin(f, transform=f'rotate(90 {x} {y})')
    mosfet(f, x, y)
    end(f)
    return {'G': (x - 8, y - 22), 'L': (x - 24, y + 8), 'R': (x + 24, y + 8)}


def hierarchy_fig():
    f = Figure(900, 330, 'The memory hierarchy: each level is larger, slower and cheaper per byte than the one above')
    levels = (('registers', 'under 1 ns', 'hundreds of bytes'), ('L1 cache', 'about 1 ns', '32 to 64 KiB a core'),
              ('L2 cache', '3 to 5 ns', '0.25 to 2 MiB a core'), ('L3 cache', '10 to 20 ns', '8 to 64 MiB, shared'),
              ('DRAM', '60 to 100 ns', '8 to 512 GB'), ('flash SSD', '20 to 100 µs', '0.25 to 8 TB'),
              ('hard disk', '5 to 10 ms', '1 to 30 TB'))

    def half(y):
        return 52 + (y - 40) * 0.82

    for k, (name, time, size) in enumerate(levels):
        y0, y1 = 40 + 38 * k, 74 + 38 * k
        path(f, f'M {300 - half(y0):.1f} {y0} L {300 + half(y0):.1f} {y0} L {300 + half(y1):.1f} {y1} '
                f'L {300 - half(y1):.1f} {y1} Z')
        text(f, 300, y0 + 22, name)
        text(f, 600, y0 + 22, time, 'start', 't s')
        text(f, 730, y0 + 22, size, 'start', 't s')
    text(f, 600, 26, 'access time', 'start', 't s')
    text(f, 730, 26, 'typical size', 'start', 't s')
    return f


def cache_fig():
    f = Figure(900, 360, 'A 1 KiB two-way cache with 16-byte lines looking up an address')
    f.css.append(MEM)
    for x0, x1, label in ((80, 380, 'tag, 23 bits'), (380, 480, 'index, 5'), (480, 560, 'offset, 4')):
        rect(f, x0, 40, x1 - x0, 30)
        text(f, (x0 + x1) / 2, 60, label, 'middle', 't s')
    for x, bit in ((84, '31'), (376, '9'), (384, '8'), (476, '4'), (484, '3'), (556, '0')):
        text(f, x, 32, bit, 'start' if bit in ('31', '8', '3') else 'end', 't s')
    text(f, 600, 52, 'the address', 'start', 't s')
    text(f, 600, 68, 'offset: the byte within the line', 'start', 't s')
    for way, x0 in ((0, 80), (1, 340)):
        text(f, x0 + 110, 100, f'way {way}', 'middle', 't s')
        text(f, x0 + 10, 114, 'valid', 'middle', 't s')
        text(f, x0 + 60, 114, 'tag', 'middle', 't s')
        text(f, x0 + 160, 114, '16 bytes', 'middle', 't s')
        for k in range(8):
            y = 120 + 20 * k
            if k == 3:
                rect(f, x0, y, 220, 20, 'dk-shade')
            rect(f, x0, y, 20, 20, 'w thin')
            rect(f, x0 + 20, y, 80, 20, 'w thin')
            rect(f, x0 + 100, y, 120, 20, 'w thin')
        circle(f, x0 + 60, 318, 13)
        text(f, x0 + 60, 323, '=')
        arrow(f, x0 + 60, 280, x0 + 60, 304, 'w thin', 5)
        arrow(f, x0 + 60, 345, x0 + 60, 332, 'w thin', 5)
        wire(f, (x0 + 73, 318), (x0 + 120, 318))
        text(f, x0 + 124, 322, f'hit in way {way}?', 'start', 't s')
    for k in range(8):
        text(f, 72, 134 + 20 * k, str(k if k < 7 else 31), 'end', 't s')
    text(f, 72, 100, 'set', 'end', 't s')
    wire(f, (430, 70), (430, 88), (610, 88), (610, 190), (562, 190))
    arrow(f, 610, 190, 562, 190, 'w', 6)
    text(f, 618, 194, 'index 3 picks set 3', 'start', 't s')
    wire(f, (230, 70), (230, 84), (30, 84), (30, 345), (400, 345))
    dot(f, 140, 345)
    text(f, 650, 250, 'the address\'s tag', 'start', 't s')
    text(f, 650, 266, 'is compared with', 'start', 't s')
    text(f, 650, 282, 'both ways at once', 'start', 't s')
    return f


def sram_fig():
    f = Figure(900, 300, 'A six-transistor SRAM cell: two inverters holding each other, and two gates to the bit lines')
    line(f, 70, 50, 640, 50)
    text(f, 650, 54, 'word line', 'start', 't s')
    line(f, 110, 30, 110, 270)
    line(f, 600, 30, 600, 270)
    text(f, 110, 290, 'BL', 'middle', 't s')
    text(f, 600, 290, 'BLB', 'middle', 't s')
    one = gate(f, 'NOT', 355, 125)
    begin(f, transform='rotate(180 355 205)')
    gate(f, 'NOT', 355, 205)
    end(f)
    wire(f, one['A'], (285, 125), (285, 205), (325, 205))
    wire(f, one['Y'], (425, 125), (425, 205), (385, 205))
    left = hmos(f, 205, 157)
    right = hmos(f, 505, 157)
    wire(f, left['G'], (left['G'][0], 50))
    wire(f, right['G'], (right['G'][0], 50))
    dot(f, left['G'][0], 50)
    dot(f, right['G'][0], 50)
    wire(f, left['L'], (110, left['L'][1]))
    wire(f, left['R'], (285, left['R'][1]))
    wire(f, right['L'], (425, right['L'][1]))
    wire(f, right['R'], (600, right['R'][1]))
    flow(f, [(110, 165), (285, 165)], 1.2)
    flow(f, [(600, 165), (425, 165)], 1.2)
    for x, y in ((110, 165), (285, 165), (425, 165), (600, 165)):
        dot(f, x, y)
    text(f, 272, 150, 'Q', 'end', 't s')
    text(f, 438, 150, 'QB', 'start', 't s')
    text(f, 355, 248, 'each inverter is a P and an N transistor', 'middle', 't s')
    for k, s in enumerate(('to read: precharge both bit', 'lines high, raise the word', 'line; the side holding 0',
                           'pulls its bit line down a', 'little, and a sense amplifier', 'sees which side fell.', '',
                           'to write: drive the bit lines', 'hard to opposite levels and', 'overpower the inverters.')):
        text(f, 660, 96 + 17 * k, s, 'start', 't s')
    return f


def dram_cell_fig():
    f = Figure(900, 300, 'A one-transistor DRAM cell, and its bit line during a read')
    line(f, 40, 60, 330, 60)
    text(f, 336, 64, 'word line', 'start', 't s')
    line(f, 100, 30, 100, 230)
    text(f, 92, 100, 'bit line', 'end', 't s')
    cell = hmos(f, 170, 122)
    wire(f, cell['G'], (cell['G'][0], 60))
    dot(f, cell['G'][0], 60)
    wire(f, cell['L'], (100, cell['L'][1]))
    dot(f, 100, cell['L'][1])
    wire(f, cell['R'], (240, cell['R'][1]))
    two(f, 'C', (240, 130), (240, 190), 'C_s', None)
    wire(f, (240, 190), (240, 205), (300, 205))
    text(f, 306, 209, 'plate', 'start', 't s')
    two(f, 'C', (100, 165), (100, 215), 'C_b', None, side=-1)
    ground(f, 100, 215)
    rect(f, 40, 245, 120, 30, 'w', 4)
    text(f, 100, 265, 'sense amplifier', 'middle', 't s')
    line(f, 100, 230, 100, 245, 'w thin dash')
    text(f, 170, 265, 'compares with a', 'start', 't s')
    text(f, 170, 281, 'bit line at V_{DD}/2', 'start', 't s')

    def bit_line(t, stored):
        sign = 1 if stored else -1
        if t < 10:
            return 0.6
        share = 0.6 + sign * 0.12 * (1 - math.exp(-(t - 10) / 1.5))
        if t < 22:
            return share
        target = 1.2 if stored else 0.0
        return share + (target - share) * (1 - math.exp(-(t - 22) / 2.5))

    plot = Plot(f, 470, 40, 380, 200, (0, 40), (0, 1.3))
    plot.axes('ns', 'V', [(t, str(t)) for t in (0, 10, 20, 30, 40)], [(v, f'{v:.1f}') for v in (0, 0.6, 1.2)],
              grid=True)
    plot.curve(plot.points(lambda t: bit_line(t, True), 0, 40, 400))
    plot.curve(plot.points(lambda t: bit_line(t, False), 0, 40, 400))
    plot.curve([(0, 1.2), (10, 1.2)] + [(t / 10, 1.2 - 0.48 * (1 - math.exp(-(t / 10 - 10) / 1.5)))
                                        for t in range(100, 220)] +
               [(t / 10, bit_line(t / 10, True)) for t in range(220, 400)], 'w dash')
    text(f, plot.X(10) + 4, plot.Y(1.27), 'word line on', 'start', 't s')
    text(f, plot.X(22) + 4, plot.Y(0.95), 'sense amplifier on', 'start', 't s')
    line(f, plot.X(10), plot.Y(0), plot.X(10), plot.Y(1.3), 'w thin dots')
    line(f, plot.X(22), plot.Y(0), plot.X(22), plot.Y(1.3), 'w thin dots')
    text(f, plot.X(16), plot.Y(0.86), '+120 mV', 'middle', 't s')
    text(f, plot.X(16), plot.Y(0.36), '−120 mV', 'middle', 't s')
    text(f, plot.X(39), plot.Y(1.12), 'a stored 1', 'end', 't s')
    text(f, plot.X(39), plot.Y(0.1), 'a stored 0', 'end', 't s')
    text(f, plot.X(0.5), plot.Y(1.1), 'cell, dashed', 'start', 't s')
    sweep(f, 'rd', plot.X(0), plot.X(40), 40, 240, 6)
    return f


def dram_array_fig():
    f = Figure(900, 330, 'Inside a DRAM bank, and the banks of a DDR4 chip')
    f.css.append(MEM)
    rect(f, 200, 40, 360, 170)
    for k in range(1, 17):
        line(f, 200, 40 + 10 * k, 560, 40 + 10 * k, 'w thin dots')
    for k in range(1, 36):
        line(f, 200 + 10 * k, 40, 200 + 10 * k, 210, 'w thin dots')
    rect(f, 200, 100, 360, 10, 'dk-shade')
    rect(f, 124, 40, 66, 170, 'w', 4)
    text(f, 157, 120, 'row', 'middle', 't s')
    text(f, 157, 136, 'decoder', 'middle', 't s')
    arrow(f, 40, 125, 122, 125, 'w', 6)
    text(f, 40, 115, 'row address', 'start', 't s')
    text(f, 40, 145, '16 bits', 'start', 't s')
    arrow(f, 190, 105, 198, 105, 'w thin', 5)
    text(f, 570, 109, 'the open row', 'start', 't s')
    block(f, 200, 218, 360, 26, 'sense amplifiers: the row buffer, 1 KiB', cls='w')
    block(f, 200, 254, 360, 26, 'column decoder and multiplexer', cls='w')
    arrow(f, 40, 267, 198, 267, 'w', 6)
    text(f, 40, 257, 'column address', 'start', 't s')
    arrow(f, 380, 280, 380, 312, 'w', 6)
    text(f, 390, 306, 'to the data pins: a burst of 8', 'start', 't s')
    text(f, 380, 32, '65536 rows of 8192 cells, one bit line pair per column', 'middle', 't s')
    for g in range(4):
        for b in range(4):
            x, y = 720 + 42 * b, 70 + 42 * g
            rect(f, x, y, 36, 36, 'dk-shade' if (g, b) == (1, 2) else 'w thin', 3)
        text(f, 712, 92 + 42 * g, f'group {g}', 'end', 't s')
    text(f, 785, 52, 'four bank groups of four banks', 'middle', 't s')
    text(f, 790, 256, 'shaded: the bank at the left', 'middle', 't s')
    return f


def dram_timing_fig():
    f = Figure(900, 300, 'Reading one burst from DDR4-3200 22-22-22, counted in clocks of 0.625 ns')
    f.css.append(MEM)

    def x(clock):
        return 190 + 9 * clock

    lanes = (('row open (hit)', 60, (('RD', 0),), 22, '16.25 ns'),
             ('bank idle', 140, (('ACT', 0), ('RD', 22)), 44, '30.00 ns'),
             ('another row open', 220, (('PRE', 0), ('ACT', 22), ('RD', 44)), 66, '43.75 ns'))
    for name, y, commands, data, total in lanes:
        text(f, 20, y + 4, name, 'start', 't s')
        for k, (cmd, at) in enumerate(commands):
            rect(f, x(at), y - 10, 34, 20, 'w', 3)
            text(f, x(at) + 17, y + 4, cmd, 'middle', 't s')
            nxt = commands[k + 1][1] if k + 1 < len(commands) else data
            gap = {'PRE': 't_{RP}', 'ACT': 't_{RCD}', 'RD': 'CL'}[cmd]
            dimension(f, x(at), y + 32, x(nxt), y + 32, gap, None)
        rect(f, x(data), y - 10, 36, 20, 'dk-shade', 3)
        rect(f, x(data), y - 10, 36, 20, 'w', 3)
        text(f, x(data) + 18, y + 4, 'data', 'middle', 't s')
        text(f, x(data) + 46, y + 4, total, 'start', 't s')
    for c in (0, 22, 44, 66):
        text(f, x(c), 285, str(c), 'middle', 't s')
    text(f, x(72), 285, 'clocks', 'middle', 't s')
    sweep(f, 'ddr', x(0), x(66) + 36, 42, 268, 6)
    return f


def ddr_fig():
    f = Figure(900, 304, 'Five DDR generations: the transfer rate climbed, the first word still takes about 14 ns')
    left = Plot(f, 110, 44, 420, 210, (100, 10000), (0, 5), xlog=True)
    left.axes('MT/s', None, [(r, str(r)) for r in (100, 300, 1000, 3000, 10000)], (), grid=True)
    for k, (name, lo, hi, volts, fetch) in enumerate((('DDR', 200, 400, '2.5 V', '2n'),
                                                      ('DDR2', 400, 1066, '1.8 V', '4n'),
                                                      ('DDR3', 800, 2133, '1.5 V', '8n'),
                                                      ('DDR4', 1600, 3200, '1.2 V', '8n, groups'),
                                                      ('DDR5', 4800, 8800, '1.1 V', '16n'))):
        y = left.Y(4.5 - k)
        rect(f, left.X(lo), y - 9, left.X(hi) - left.X(lo), 18, 'w', 3)
        text(f, left.X(lo) - 6, y + 4, name, 'end', 't s')
        text(f, left.X(hi) + 6, y + 4, f'{volts}, {fetch}', 'start', 't s')
    right = Plot(f, 620, 44, 230, 210, (300, 8000), (0, 20), xlog=True)
    right.axes('MT/s', 'ns to the first word', [(r, str(r)) for r in (400, 1600, 6400)],
               [(n, str(n)) for n in (0, 5, 10, 15, 20)], grid=True)
    for rate, ns in ((400, 15.0), (800, 12.5), (1600, 13.75), (2400, 14.17), (3200, 13.75), (4800, 16.67),
                     (6400, 16.25)):
        right.mark(rate, ns)
    return f


def modules_fig():
    f = Figure(900, 320, 'DRAM as it reaches a board: modules, a chip, and high-bandwidth memory stacked beside a '
                         'processor')
    f.css.append(MEM)
    rect(f, 20, 30, 400, 80, 'dk-board', 3)
    for k in range(8):
        rect(f, 36 + 46 * k + (14 if k > 3 else 0), 44, 34, 40, 'dk-chip', 2)
    for k in range(60):
        rect(f, 26 + 6.5 * k + (8 if k > 29 else 0), 98, 4, 12, 'dk-gold')
    rect(f, 218, 98, 8, 12, 'dk-board')
    text(f, 220, 128, 'DIMM: 133 mm, 288 pins, eight x8 chips a side', 'middle', 't s')
    rect(f, 20, 150, 220, 70, 'dk-board', 3)
    for k in range(4):
        rect(f, 34 + 48 * k, 162, 36, 40, 'dk-chip', 2)
    for k in range(34):
        rect(f, 26 + 6 * k + (6 if k > 16 else 0), 208, 3.5, 12, 'dk-gold')
    text(f, 130, 238, 'SO-DIMM: 68 mm, for laptops', 'middle', 't s')
    rect(f, 300, 150, 120, 70, 'w thin dash', 3)
    text(f, 360, 182, 'or soldered', 'middle', 't s')
    text(f, 360, 198, 'down: LPDDR', 'middle', 't s')
    cx, cy = 520, 130
    rect(f, cx - 40, cy - 70, 80, 140, 'dk-body', 3)
    for col in range(9):
        if col in (3, 4, 5):
            continue
        for row in range(16):
            circle(f, cx - 32 + 8 * col, cy - 60 + 8 * row, 2.6, 'dk-ball')
    text(f, cx, 228, 'x16 DDR4 chip,', 'middle', 't s')
    text(f, cx, 244, '96 balls, from below', 'middle', 't s')
    rect(f, 600, 260, 290, 14, 'dk-sub')
    rect(f, 615, 236, 260, 18, 'dk-si')
    text(f, 745, 290, 'package substrate', 'middle', 't s')
    text(f, 745, 250, 'silicon interposer', 'middle', 't s')
    rect(f, 630, 120, 110, 110, 'dk-die')
    text(f, 685, 176, 'processor', 'middle', 't s dk-ink')
    for k in range(9):
        rect(f, 770, 214 - 13 * k, 90, 11, 'dk-die' if k else 'dk-sub')
    for xx in (790, 815, 840):
        line(f, xx, 106, xx, 225, 'w thin dots')
    text(f, 805, 44, 'HBM stack: 8 DRAM dies', 'middle', 't s')
    text(f, 805, 60, 'on a base die, joined', 'middle', 't s')
    text(f, 805, 76, 'by through-silicon vias;', 'middle', 't s')
    text(f, 805, 92, '1024 data wires', 'middle', 't s')
    return f


def flyby_fig():
    f = Figure(900, 330, 'DDR3, DDR4 and DDR5 on a board: data point to point, address and clock in a fly-by chain')
    block(f, 30, 50, 120, 230, 'memory', 'controller')
    for k, xc in enumerate((240, 380, 520, 660)):
        block(f, xc - 50, 150, 100, 60, f'DRAM {k}', 'x8')
        y = 70 + 16 * k
        wire(f, (150, y), (xc - 20 + 8 * k, y), (xc - 20 + 8 * k, 150))
        text(f, xc - 14 + 8 * k, 140, 'DQ', 'start', 't s')
    for k, s in enumerate(('data and strobes:', 'one byte lane to', 'each chip, ended', 'inside it (on-die',
                           'termination)')):
        text(f, 745, 74 + 16 * k, s, 'start', 't s')
    wire(f, (150, 250), (840, 250))
    flow(f, [(150, 250), (840, 250)], 1.2)
    for xc in (240, 380, 520, 660):
        wire(f, (xc, 210), (xc, 250))
        dot(f, xc, 250)
    two(f, 'R', (840, 250), (840, 190), None, '39 Ω', side=-1)
    rail(f, 840, 190, 'V_{TT} = V_{DDQ}/2')
    text(f, 160, 270, 'address, command and clock pass each chip in turn', 'start', 't s')
    text(f, 160, 288, 'and end in a resistor to V_{TT}; each chip sees the clock a little later,', 'start', 't s')
    text(f, 160, 306, 'so the controller delays each byte lane\'s strobe to match (write leveling)', 'start', 't s')
    return f


def hamming_fig():
    f = Figure(900, 270, 'Which positions each check bit covers in the 13-bit SEC-DED code of the ecc program')
    f.css.append(MEM)
    names = ('d7', 'd6', 'd5', 'd4', 'p8', 'd3', 'd2', 'd1', 'p4', 'd0', 'p2', 'p1', 'p0')
    word = '1010001001110'
    x0, w = 160, 52
    for k, name in enumerate(names):
        pos = 12 - k
        text(f, x0 + w * k + w / 2, 30, str(pos), 'middle', 't s')
        text(f, x0 + w * k + w / 2, 50, name, 'middle', 't s')
    for r, (check, mask) in enumerate((('p1', 1), ('p2', 2), ('p4', 4), ('p8', 8), ('p0', None))):
        y = 62 + 26 * r
        text(f, x0 - 12, y + 17, f'{check} covers' if mask else 'p0: all', 'end', 't s')
        for k in range(13):
            pos = 12 - k
            covered = (pos & mask) if mask else True
            if covered and (mask is None or pos):
                rect(f, x0 + w * k + 2, y + 2, w - 4, 22, 'dk-shade', 3)
            rect(f, x0 + w * k, y, w, 26, 'w thin')
    y = 62 + 26 * 5 + 12
    text(f, x0 - 12, y + 17, 'a5 stored as', 'end', 't s')
    for k, bit in enumerate(word):
        rect(f, x0 + w * k, y, w, 26, 'w thin')
        text(f, x0 + w * k + w / 2, y + 18, bit, 'middle', 't')
    text(f, 450, y + 48, 'each check bit makes even the parity of its shaded positions; p0 makes all 13 even',
         'middle', 't s')
    return f


def floating_gate_fig():
    f = Figure(900, 300, 'A floating-gate flash cell, and how stored charge moves its threshold')
    f.css.append(MEM)
    rect(f, 40, 170, 380, 90, 'dk-si')
    text(f, 230, 248, 'p-type silicon', 'middle', 't s')
    rect(f, 60, 170, 90, 34, 'dk-n', 4)
    rect(f, 310, 170, 90, 34, 'dk-n', 4)
    text(f, 105, 192, 'source', 'middle', 't s')
    text(f, 355, 192, 'drain', 'middle', 't s')
    rect(f, 140, 160, 180, 10, 'dk-ox')
    rect(f, 140, 120, 180, 40, 'dk-poly')
    rect(f, 140, 110, 180, 10, 'dk-ox')
    rect(f, 140, 70, 180, 40, 'dk-poly')
    for k in range(7):
        circle(f, 160 + 24 * k, 140, 5, 'dk-e')
    text(f, 230, 62, 'control gate: the word line', 'middle', 't s')
    text(f, 330, 144, 'floating gate', 'start', 't s')
    text(f, 330, 168, 'tunnel oxide, about 8 nm', 'start', 't s')
    text(f, 330, 118, 'insulator', 'start', 't s')
    text(f, 230, 30, 'electrons trapped on the floating gate raise the threshold', 'middle', 't s')
    plot = Plot(f, 520, 40, 330, 200, (0, 7), (0, 1))
    plot.axes('V_{GS}', 'drain current', [(v, str(v)) for v in range(8)], (), grid=False)
    for vt, label in ((1.0, 'erased: V_T ≈ 1 V'), (5.0, 'programmed: V_T ≈ 5 V')):
        plot.curve(plot.points(lambda v, t=vt: max(0.0, min(1.0, 0.28 * (v - t) ** 2)) if v > t else 0.0, 0, 7))
    text(f, plot.X(0.15), plot.Y(0.62), 'erased:', 'start', 't s')
    text(f, plot.X(0.15), plot.Y(0.52), 'V_T ≈ 1 V', 'start', 't s')
    text(f, plot.X(4.9), plot.Y(0.72), 'programmed:', 'end', 't s')
    text(f, plot.X(4.9), plot.Y(0.62), 'V_T ≈ 5 V', 'end', 't s')
    line(f, plot.X(3), plot.Y(0), plot.X(3), plot.Y(1), 'w thin dash')
    text(f, plot.X(3) + 4, plot.Y(0.25), 'read at 3 V:', 'start', 't s')
    text(f, plot.X(3) + 4, plot.Y(0.15), 'current means 1', 'start', 't s')
    return f


def nand_nor_fig():
    f = Figure(900, 400, 'NOR flash puts its cells side by side on the bit line; NAND flash strings them in series')
    line(f, 300, 30, 300, 330)
    text(f, 300, 22, 'bit line', 'middle', 't s')
    for k, y in enumerate((90, 180, 270)):
        pins = mosfet(f, 200, y)
        wire(f, pins['D'], (pins['D'][0], y - 34), (300, y - 34))
        dot(f, 300, y - 34)
        ground(f, pins['S'][0], pins['S'][1])
        wire(f, pins['G'], (110, pins['G'][1]))
        text(f, 104, pins['G'][1] + 4, f'WL{k}', 'end', 't s')
    text(f, 200, 360, 'NOR: any cell reads alone, fast and at random', 'middle', 't s')
    text(f, 200, 378, 'one contact per cell; code runs straight from it', 'middle', 't s')
    x = 612
    line(f, x + 8, 22, x + 8, 34)
    text(f, x + 16, 28, 'bit line', 'start', 't s')
    names = ('select', 'WL0', 'WL1', '...', 'WL63', 'select')
    for k, name in enumerate(names):
        y = 58 + 52 * k
        if name == '...':
            text(f, x + 8, y + 4, '⋮', 'middle', 't')
            line(f, x + 8, y - 26, x + 8, y - 14)
            line(f, x + 8, y + 14, x + 8, y + 26)
            continue
        pins = mosfet(f, x, y)
        wire(f, pins['G'], (520, pins['G'][1]))
        text(f, 514, pins['G'][1] + 4, name, 'end', 't s')
    line(f, x + 8, 58 + 52 * 5 + 24, x + 8, 350)
    line(f, x - 30, 350, x + 60, 350)
    text(f, x + 66, 354, 'source line', 'start', 't s')
    for k, s in enumerate(('64 cells in series:', 'one contact per string,', 'so the array packs', 'tightly. To read a cell,',
                           'all the others are driven', 'fully on and only the', 'chosen one decides.')):
        text(f, 700, 110 + 18 * k, s, 'start', 't s')
    return f


def vt_fig():
    f = Figure(900, 330, 'Threshold voltages of many cells: one, two and three bits per cell in the same window')

    def bump(x, centre, sigma):
        return math.exp(-0.5 * ((x - centre) / sigma) ** 2)

    rows = (('SLC', ((-2.0, 0.45, '1'), (3.0, 0.45, '0'))),
            ('MLC', ((-2.0, 0.4, '11'), (1.0, 0.22, '01'), (2.5, 0.22, '00'), (4.0, 0.22, '10'))),
            ('TLC', tuple((c, 0.1 if c > -2 else 0.35, '') for c in (-2.0, 0.0, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5))))
    for k, (name, states) in enumerate(rows):
        plot = Plot(f, 110, 24 + 98 * k, 700, 70, (-3.5, 5.5), (0, 1.15))
        line(f, plot.X(-3.5), plot.Y(0), plot.X(5.5), plot.Y(0), 'w thin')
        text(f, 96, plot.Y(0.45), name, 'end')
        for centre, sigma, label in states:
            plot.curve(plot.points(lambda v, c=centre, s=sigma: bump(v, c, s), centre - 4 * sigma, centre + 4 * sigma,
                                   120))
            if label:
                text(f, plot.X(centre), plot.Y(1.08), label, 'middle', 't s')
        for a, b in zip(states, states[1:]):
            ref = (a[0] + a[1] * 2 + b[0] - b[1] * 2) / 2 if name == 'SLC' else (a[0] + b[0]) / 2
            line(f, plot.X(ref), plot.Y(0), plot.X(ref), plot.Y(1.0), 'w thin dash')
    text(f, 460, 318, 'threshold voltage, from −3 to 5 V; dashed lines are the read references', 'middle', 't s')
    return f


def flash_org_fig():
    f = Figure(900, 300, 'How a NAND die is divided: planes, blocks and pages')
    f.css.append(MEM)
    rect(f, 30, 40, 380, 230, 'w', 6)
    text(f, 220, 32, 'one die', 'middle', 't s')
    for plane, x0 in ((0, 45), (1, 230)):
        rect(f, x0, 55, 170, 200, 'w thin', 4)
        text(f, x0 + 85, 270 - 4, f'plane {plane}', 'middle', 't s')
        for b in range(8):
            rect(f, x0 + 10 + 19 * b, 65, 16, 170, 'dk-shade' if (plane, b) == (1, 7) else 'w thin', 2)
    wire(f, (389, 150), (470, 150))
    rect(f, 470, 40, 120, 230, 'w', 4)
    text(f, 530, 32, 'one block', 'middle', 't s')
    for k in range(10):
        rect(f, 478, 48 + 21 * k, 104, 17, 'dk-shade' if k == 3 else 'w thin', 2)
    text(f, 530, 286, 'erased as a whole', 'middle', 't s')
    wire(f, (582, 120), (640, 120))
    rect(f, 640, 100, 190, 40, 'w', 4)
    rect(f, 780, 100, 50, 40, 'dk-shade', 0)
    text(f, 710, 124, '16 KiB data', 'middle', 't s')
    text(f, 805, 124, 'spare', 'middle', 't s')
    text(f, 735, 92, 'one page', 'middle', 't s')
    for k, s in enumerate(('read a page: 50 to 100 µs', 'program a page: 0.3 to 2 ms', 'erase a block: 3 to 10 ms',
                           'a block: hundreds of pages,', 'several MiB', 'spare bytes hold the ECC')):
        text(f, 640, 170 + 18 * k, s, 'start', 't s')
    return f


def wa_fig():
    f = Figure(900, 290, 'Write amplification against spare space: the ftl program\'s simulation and the estimate')
    plot = Plot(f, 110, 30, 560, 210, (0, 110), (0, 10))
    plot.axes('spare, %', 'write amplification',
              [(x, str(x)) for x in (0, 20, 40, 60, 80, 100)], [(y, str(y)) for y in (0, 2, 4, 6, 8, 10)], grid=True)
    plot.curve(plot.points(lambda x: (1 + x / 100) / (2 * x / 100), 5.6, 110))
    simulated = ((7.8, 9.12), (13.8, 4.88), (28.0, 2.56), (50.0, 1.75), (100.0, 1.00))
    plot.curve(list(simulated), 'w dash')
    for x, y in simulated:
        plot.mark(x, y)
    text(f, plot.X(30), plot.Y(5.6), 'simulated, greedy collection (dashed, dots)', 'start', 't s')
    text(f, plot.X(12), plot.Y(0.6), 'estimate (1 + OP) / (2 OP)', 'start', 't s')
    return f


def storage_fig():
    f = Figure(900, 270, 'Non-volatile memory parts, not to one scale; WSON and BGA are seen from below')
    f.css.append(MEM)
    cy = 105
    cx = 60
    rect(f, cx - 18, cy - 26, 36, 52, 'dk-body', 2)
    circle(f, cx - 10, cy - 18, 2.3, 'w thin')
    for k in range(4):
        rect(f, cx - 27, cy - 19 + 12.5 * k, 9, 5, 'dk-lead')
        rect(f, cx + 18, cy - 19 + 12.5 * k, 9, 5, 'dk-lead')
    cx = 165
    rect(f, cx - 26, cy - 30, 52, 60, 'dk-body', 2)
    rect(f, cx - 12, cy - 20, 24, 40, 'dk-lead')
    for k in range(4):
        rect(f, cx - 26, cy - 22 + 13 * k, 8, 6, 'dk-lead')
        rect(f, cx + 18, cy - 22 + 13 * k, 8, 6, 'dk-lead')
    cx = 280
    rect(f, cx - 30, cy - 55, 60, 110, 'dk-body', 2)
    for k in range(24):
        rect(f, cx - 38, cy - 53 + 4.5 * k, 8, 2.4, 'dk-lead')
        rect(f, cx + 30, cy - 53 + 4.5 * k, 8, 2.4, 'dk-lead')
    cx = 410
    rect(f, cx - 46, cy - 52, 92, 104, 'dk-body', 3)
    for i in range(14):
        for j in range(14):
            if 3 < i < 10 and 3 < j < 10:
                continue
            circle(f, cx - 39 + 6 * i, cy - 39 + 6 * j, 2, 'dk-ball')
    cx = 540
    path(f, f'M {cx - 28} {cy - 45} H {cx + 28} V {cy + 45} H {cx - 28} V {cy - 2} L {cx - 32} {cy - 8} '
            f'V {cy - 22} L {cx - 28} {cy - 26} Z', 'dk-body')
    for k in range(8):
        rect(f, cx - 24 + 6.2 * k, cy - 41, 4, 14, 'dk-gold')
    cx = 760
    rect(f, cx - 120, cy - 22, 240, 44, 'dk-board', 2)
    rect(f, cx - 110, cy - 14, 34, 28, 'dk-chip', 2)
    for k in range(4):
        rect(f, cx - 66 + 42 * k, cy - 16, 36, 32, 'dk-chip', 2)
    for k in range(12):
        rect(f, cx + 121, cy - 20 + 3.4 * k, 6, 2, 'dk-gold')
    for x, a, b, c in ((60, 'SOIC-8', 'SPI flash,', 'EEPROM'), (165, 'WSON-8', 'SPI flash,', 'pad beneath'),
                       (280, 'TSOP-48', 'raw NAND', '(older parts)'), (410, 'BGA-153', 'eMMC: flash with', 'its controller'),
                       (540, 'microSD', '11 × 15 mm,', '8 contacts'), (760, 'M.2 2280 SSD', '22 × 80 mm: controller,',
                                                                          'NAND, PCIe x4')):
        text(f, x, 196, a, 'middle', 't')
        text(f, x, 214, b, 'middle', 't s')
        text(f, x, 230, c, 'middle', 't s')
    return f
