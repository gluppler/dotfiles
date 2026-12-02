import math

from books import AOE, BRYANT, KANG, MANO, PATTERSON, sources
from draw import (Figure, Plot, arrow, begin, circle, dimension, dot, end, gate, ground, line, mosfet, path, rail,
                  rect, text, two, wire)
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '19-memory'
TITLE = 'Memory: SRAM, DRAM, flash and the rest'
LEDE = ('Memory as parts: the hierarchy from registers to disks and the caches that make it work, static and dynamic '
        'RAM from the cell up, the DDR generations, modules and how a board carries them, error correction, ROM and '
        'EEPROM, flash and the controllers that hide its habits in SD cards, eMMC, UFS and SSDs, the newer '
        'non-volatile memories, and how to choose among them.')

# Fixed greys, so the drawings read the same in both themes.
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
    cx = 60    # SOIC-8
    rect(f, cx - 18, cy - 26, 36, 52, 'dk-body', 2)
    circle(f, cx - 10, cy - 18, 2.3, 'w thin')
    for k in range(4):
        rect(f, cx - 27, cy - 19 + 12.5 * k, 9, 5, 'dk-lead')
        rect(f, cx + 18, cy - 19 + 12.5 * k, 9, 5, 'dk-lead')
    cx = 165   # WSON-8 from below
    rect(f, cx - 26, cy - 30, 52, 60, 'dk-body', 2)
    rect(f, cx - 12, cy - 20, 24, 40, 'dk-lead')
    for k in range(4):
        rect(f, cx - 26, cy - 22 + 13 * k, 8, 6, 'dk-lead')
        rect(f, cx + 18, cy - 22 + 13 * k, 8, 6, 'dk-lead')
    cx = 280   # TSOP-48
    rect(f, cx - 30, cy - 55, 60, 110, 'dk-body', 2)
    for k in range(24):
        rect(f, cx - 38, cy - 53 + 4.5 * k, 8, 2.4, 'dk-lead')
        rect(f, cx + 30, cy - 53 + 4.5 * k, 8, 2.4, 'dk-lead')
    cx = 410   # eMMC BGA-153 from below
    rect(f, cx - 46, cy - 52, 92, 104, 'dk-body', 3)
    for i in range(14):
        for j in range(14):
            if 3 < i < 10 and 3 < j < 10:
                continue
            circle(f, cx - 39 + 6 * i, cy - 39 + 6 * j, 2, 'dk-ball')
    cx = 540   # microSD
    path(f, f'M {cx - 28} {cy - 45} H {cx + 28} V {cy + 45} H {cx - 28} V {cy - 2} L {cx - 32} {cy - 8} '
            f'V {cy - 22} L {cx - 28} {cy - 26} Z', 'dk-body')
    for k in range(8):
        rect(f, cx - 24 + 6.2 * k, cy - 41, 4, 14, 'dk-gold')
    cx = 760   # M.2 2280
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


def sections():
    out = [
        ('kinds', 'Kinds of memory', [
            p('Every digital system keeps data in memories that trade speed, density, cost, endurance and whether '
              'they forget when the power goes. <em>Volatile</em> memories, static and dynamic RAM, lose their '
              'contents without power; <em>non-volatile</em> ones, ROM, EEPROM, flash and the newer magnetic and '
              'ferroelectric memories, keep them for years. <em>Random access</em> means any word can be reached in '
              'the same time, whatever was read before; block devices such as NAND flash and disks are read and '
              'written a page or a sector at a time.'),
            p('A memory chip is an array of cells with a decoder for each address. With $a$ address lines it holds '
              '$2^a$ words, each as wide as its data bus:'),
            eq(r'C = 2^{a} \times w', 'Memory capacity',
               'a: address lines; w: bits per word. A 32K × 8 SRAM has 15 address lines and 8 data lines'),
            p('Decoding 15 lines to 32768 word lines in one step would need a 32768-output decoder and a very long, '
              'thin array. Instead the cells are arranged nearly square and the address is split: the upper bits '
              'choose a row through a row decoder, the lower bits choose a column through a column multiplexer. '
              'This <em>two-dimensional</em> or coincident decoding is used in every memory, and DRAM goes further '
              'by sending the row and column halves of the address over the same pins one after the other.'),
            table(['Memory', 'Cell', 'Keeps data', 'Read', 'Write', 'Wears out after', 'Typical use'],
                  ['SRAM', 'six transistors', 'while powered', 'ns', 'ns', 'never', 'caches, registers, MCU RAM'],
                  ['DRAM', 'transistor and capacitor', 'tens of ms, so refreshed', 'tens of ns', 'tens of ns',
                   'never', 'main memory'],
                  ['mask ROM, OTP', 'transistor or fuse', 'for good', 'ns', 'once, at the factory or by the user',
                   'one write', 'boot code, keys, trimming'],
                  ['EEPROM', 'floating-gate cell and select transistor', 'decades', 'µs (serial)',
                   'ms per byte or page', 'about 10⁶ writes', 'settings, calibration'],
                  ['NOR flash', 'floating-gate cell', 'decades', 'tens of ns', 'µs per word, erase by sector',
                   '10⁴ to 10⁵ erases', 'program code, firmware'],
                  ['NAND flash', 'cells in series strings', 'years', 'tens of µs per page', 'hundreds of µs per page',
                   '10³ to 10⁵ erases', 'files, SSDs, cards'],
                  ['FRAM', 'ferroelectric capacitor', 'decades', 'tens of ns', 'tens of ns', '10¹² to 10¹⁴',
                   'logging, metering'],
                  ['MRAM', 'magnetic tunnel junction', 'decades', 'tens of ns', 'tens of ns', 'about unlimited',
                   'industrial, embedded code'], wide=True),
        ]),
        ('hierarchy', 'The memory hierarchy and caches', [
            p('No single memory is fast, large and cheap at once. Fast memory is built close to the processor in '
              'small amounts, and cheap memory is slow and far away. Programs make the arrangement work because '
              'their accesses have <em>locality</em>: an address used now is likely to be used again soon (temporal '
              'locality), and so are its neighbours (spatial locality), as when a loop walks an array. So each level '
              'keeps copies of what was used recently from the level below, and most accesses are served from '
              'the fast levels.'),
            fig(hierarchy_fig(), 'The hierarchy in a desktop or server computer. From one level to the next the '
                'access time grows by roughly ten times and the size by more.'),
            p('A <em>cache</em> holds copies of memory in fixed-size <em>lines</em> (or blocks), 32 to 128 bytes, '
              '64 in most processors. Each address is split into three fields. The <em>offset</em> picks a byte in '
              'the line; the <em>index</em> picks the set where the line may live; the <em>tag</em>, the rest, is '
              'stored with the line to say which part of memory it came from, together with a <em>valid</em> bit:'),
            eq(r'b_{offset} = \log_2 B \qquad b_{index} = \log_2 \frac{C}{B\,W} \qquad b_{tag} = b_{address} - '
               r'b_{index} - b_{offset}', 'Cache address fields', 'C: capacity; B: line size; W: ways'),
            ul('<em>Direct-mapped</em> (one way): each line has exactly one place. Simple and fast, but two lines '
               'that share an index throw each other out.',
               '<em>Set-associative</em> (W ways): a line may sit in any of W places in its set, all compared at '
               'once. Two to sixteen ways are common.',
               '<em>Fully associative</em>: any line anywhere. Used for small structures such as the translation '
               'buffer of the memory management unit.'),
            fig(cache_fig(), 'A lookup in a two-way cache of 1 KiB with 16-byte lines: 32 sets, so a 5-bit index and '
                'a 4-bit offset. The index picks a set, both ways\' tags are compared with the address\'s tag at '
                'once, and a match with the valid bit set is a hit.'),
            p('On a miss the cache fetches the whole line from the next level and, if the set is full, evicts one: '
              'usually the least recently used (LRU), or an approximation of it. Misses come in three kinds: '
              '<em>compulsory</em> (the first touch of a line), <em>capacity</em> (the working set is larger than the '
              'cache) and <em>conflict</em> (too many lines share a set, though the cache has room). Larger lines '
              'catch more spatial locality but take longer to fetch and leave fewer lines in the cache. More ways '
              'cut conflict misses at the cost of comparators and a little time.'),
            p('Writes are handled by one of two policies. <em>Write-through</em> sends every write on to the next '
              'level as well, usually through a small write buffer so the processor need not wait. '
              '<em>Write-back</em> only marks the line <em>dirty</em> and writes it out when it is evicted, which '
              'saves traffic when a line is written many times. Where devices also read and write memory, by DMA, '
              'the caches must be kept coherent: larger processors snoop the bus in hardware; on microcontrollers '
              'such as a Cortex-M7, software cleans the cache before a DMA transfer out of memory and invalidates it '
              'after one into memory.'),
            p('The average time per access combines the levels:'),
            eq(r't_{avg} = t_{hit} + m\,t_{miss} \qquad t_{miss,L1} = t_{L2} + m_{L2}\,t_{DRAM}',
               'Average memory access time', 'm: the miss rate of a level; each level\'s miss time is the average '
                                             'access time of the level below'),
            p('With an L1 of 1 ns missing 5 % of the time and DRAM at 80 ns the average is 5 ns, five times the L1; '
              'an L2 of 4 ns that catches 80 % of those misses brings it to 2 ns. Because DRAM is so much slower '
              'than the core, the order in which a program walks its data matters as much as the number of '
              'operations: walking a matrix along its rows uses every byte of each line fetched; walking down its '
              'columns uses one number per line and, when the stride is a power of two, crowds a few sets.'),
            p('Main memory is built to feed the caches. A wider bus between cache and memory moves a whole line in '
              'fewer transfers; <em>interleaving</em> spreads consecutive lines across banks so their access times '
              'overlap; and DRAM\'s burst transfers deliver a line in one request. All three ideas reappear in the '
              'DDR interface below.'),
            code_set('cache', 'Four caches of 1 KiB against four ways of walking memory, and the average access time '
                     'with and without an L2.'),
        ]),
        ('sram', 'Static RAM', [
            p('A static RAM cell is a latch: two inverters, each driving the other\'s input, hold a bit for as long as '
              'power lasts with no refresh. Two access transistors, switched by the <em>word line</em>, connect the '
              'latch\'s two nodes to a pair of <em>bit lines</em> that carry the bit and its complement. Six '
              'transistors in all; older parts replaced the two P-channel loads with high-value resistors to save '
              'area, at the cost of standby current.'),
            fig(sram_fig(), 'The 6T cell. BL and BLB are the bit line and its complement, shared by every cell in the '
                'column; the word line is shared by every cell in the row.'),
            p('Reading must not upset the cell. Both bit lines are first precharged high; when the word line rises, '
              'the node holding 0 pulls its bit line down through the access transistor and the pull-down '
              'transistor in series. If the access transistor were stronger than the pull-down, the node would rise '
              'far enough to flip the latch, so the pull-down transistors are made about twice as strong (the '
              '<em>cell ratio</em>). Writing must succeed: the write drivers pull one bit line hard to 0, and the '
              'access transistor must overpower the P-channel pull-up on that side, so the pull-ups are the weakest '
              'of the six. Between them, these ratios set the transistor sizes and the cell\'s area, roughly 100 to '
              '150 F² (F being the process\'s feature size), against 6 to 8 F² for a DRAM cell.'),
            p('A bit line has hundreds of cells on it and a large capacitance, and a cell\'s small transistors '
              'discharge it slowly. Rather than wait for a full swing, a <em>sense amplifier</em> detects the first '
              'tenth of a volt of difference between the two bit lines and amplifies it: a differential amplifier, or '
              'a cross-coupled latch that is released once the difference has formed and then snaps to full levels. '
              'The column multiplexer, the row decoder (a NOR or NAND of the address bits for each word line, '
              'usually predecoded in groups), the precharge circuits and the write drivers complete the array.'),
            p('As parts, SRAMs come in several forms:'),
            ul('<em>Asynchronous SRAM</em>: address in, data out after the access time, 10 to 70 ns; control by chip '
               'enable (/CE), output enable (/OE) and write enable (/WE). The 62256 (32K × 8) and its larger '
               'relatives up to a few megabytes; still used beside FPGAs and older processors, and with a battery '
               'as non-volatile storage, since a CMOS SRAM idles at microamperes.',
               '<em>Synchronous SRAM</em>: registered inputs and outputs on a clock, burst counters, pipelined; and '
               '<em>QDR</em> SRAM with separate read and write ports at double data rate, for network equipment.',
               '<em>Pseudo-static RAM</em> (PSRAM): DRAM cells behind an SRAM-like or serial interface that refreshes '
               'itself, giving megabytes cheaply; the 8 MB QSPI or OPI PSRAM beside many Wi-Fi microcontrollers is '
               'this.',
               '<em>Embedded SRAM</em>: the RAM of every microcontroller, the caches and register files of every '
               'processor, the block RAM of FPGAs. Most SRAM in the world is on the same die as the logic it serves.'),
            p('An SRAM is the simplest memory to use: put the address on the pins, assert /CE and /OE, and read the '
              'data once the access time has passed. Its cost per bit is many times DRAM\'s, which limits it to '
              'small and fast memories.'),
        ]),
        ('dram', 'Dynamic RAM', [
            p('A DRAM cell is one transistor and one capacitor: the bit is the presence or absence of charge on a '
              'capacitor of 10 to 30 fF, built as a deep trench in the silicon or a tall cylinder above it. The '
              'transistor connects the capacitor to a bit line when the word line rises. With a single small '
              'transistor and a capacitor stacked over it, a cell is a fraction of an SRAM cell\'s size, which is '
              'why main memory is DRAM.'),
            fig(dram_cell_fig(), 'Left: the cell and its bit line. Right: a read, as in the refresh program. The bit '
                'line rests at half the supply; when the word line rises it moves 120 mV towards the stored level; '
                'then the sense amplifier drives it fully, writing the cell back (dashed).'),
            p('Reading is delicate because the bit line\'s capacitance $C_b$ is several times the cell\'s $C_s$. The '
              'bit line is precharged to $V_{DD}/2$; when the cell is connected, the two capacitances share their '
              'charge, and the bit line moves only by:'),
            eq(r'\Delta V = \left(V_{cell} - \frac{V_{DD}}{2}\right) \frac{C_s}{C_s + C_b}', 'Charge sharing',
               'a 25 fF cell on a 100 fF bit line at 1.2 V gives ±120 mV'),
            p('A sense amplifier, a cross-coupled latch between this bit line and a neighbouring one left at '
              '$V_{DD}/2$ as the reference, sees the difference and drives both lines to full levels. Reading has '
              'drained the cell, but since the word line is still on, the restored bit line charges it back: every '
              'read rewrites the row. The three phases, precharge, charge sharing and sensing with write-back, are '
              'the rhythm of every DRAM access.'),
            p('The charge leaks away, through the transistor\'s junction and subthreshold current, faster when hot. '
              'The cell keeps its data only until its voltage falls to where the sense amplifier can no longer '
              'tell it from the reference:'),
            eq(r't_{ret} = \frac{C_s\,\Delta V_{allowed}}{I_{leak}}', 'Cell retention time',
               'most cells hold for seconds; the specification is set by the weakest cells in the chip'),
            p('So every row must be read and rewritten periodically: <em>refresh</em>. A DDR4 chip guarantees its '
              'data for 64 ms at up to 85 °C and must receive 8192 refresh commands in that window, one every '
              '7.8 µs. Each refreshes a few rows of every bank and keeps the chip busy for the refresh cycle time '
              '$t_{RFC}$, a few hundred nanoseconds, during which it serves nothing else. Leakage roughly doubles '
              'for each 10 °C, so above 85 °C the rate doubles. As chips grow, each refresh has more rows to do and '
              '$t_{RFC}$ lengthens:'),
            eq(r't_{REFI} = \frac{t_{window}}{8192} \qquad \mathrm{busy} = \frac{t_{RFC}}{t_{REFI}}',
               'DRAM refresh overhead'),
            p('In <em>self-refresh</em>, a low-power state, the chip times its own refreshes while the controller '
              'and clock are off; that is how a sleeping phone or laptop keeps its memory. Refresh is the reason '
              'DRAM draws power even when idle.'),
            fig(dram_array_fig(), 'A bank is a large array: a row address opens one row into the sense amplifiers, '
                'the row buffer; column addresses then read and write within it. A DDR4 chip has sixteen banks in '
                'four groups, each able to hold a different row open.'),
            p('A chip has several independent <em>banks</em>, each an array with its own row buffer. Access is in '
              'two steps, which is why DRAM addresses are multiplexed. <em>Activate</em> (ACT, once called RAS, the '
              'row address strobe) sends a bank and row address and copies that row, 1 to 2 KiB, into the bank\'s '
              'sense amplifiers. <em>Read</em> or <em>write</em> (RD, WR; once CAS, the column address strobe) then '
              'transfers a burst of data from a column of the open row. <em>Precharge</em> (PRE) writes the row back '
              'and readies the bank for another. The timing parameters name the waits between them:'),
            ul('$t_{RCD}$: from activate to the first read or write;',
               'CL, the CAS latency: from a read command to the first data, in clock cycles;',
               '$t_{RP}$: from precharge to the next activate in the same bank;',
               '$t_{RAS}$: the least time a row must stay open, and $t_{RC} = t_{RAS} + t_{RP}$, the least time '
               'between activates of one bank;',
               '$t_{RRD}$ and $t_{FAW}$: how closely activates to different banks may follow each other, limited '
               'by the current each draws;',
               'the burst: 8 transfers (DDR3, DDR4) or 16 (DDR5, LPDDR4 and 5), half as many clock cycles.'),
            eq(r't_{hit} = (CL + BL/2)\,t_{CK} \qquad t_{empty} = t_{RCD} + t_{hit} \qquad t_{miss} = t_{RP} + '
               r't_{RCD} + t_{hit}', 'DRAM access time',
               'hit: the row is open; empty: the bank is idle; miss: another row is open'),
            fig(dram_timing_fig(), 'The three cases for one read in the timing program: the row already open, the '
                'bank idle, and another row open that must first be closed.'),
            p('The controller keeps rows open when the next access is likely to hit them (an <em>open-page</em> '
              'policy) or closes them at once when accesses are scattered, and reorders requests to collect hits '
              'and spread work across banks. Random lines from one bank arrive no faster than one per $t_{RC}$, '
              'about 46 ns, a few percent of the bus\'s capacity, so bandwidth comes from many banks working at '
              'once.'),
            p('Hammering one row with activations thousands of times within a refresh window disturbs the cells of '
              'its neighbours and can flip their bits: <em>row hammer</em>. It became a security problem when '
              'programs used it to change memory they could not write. Chips and controllers count activations and '
              'refresh the neighbours of busy rows (target row refresh, and in DDR5 refresh management), and ECC '
              'catches most of the rest.'),
            code_set('refresh', 'The signal a cell gives its bit line, how long cells hold their charge, and the '
                     'share of time refresh takes in five chips.'),
        ]),
        ('ddr', 'SDRAM generations, modules and other DRAMs', [
            p('The DRAMs of the 1990s became <em>synchronous</em> (SDRAM): commands registered on a clock edge, '
              'internal banks and bursts, and programmable latency set in mode registers. <em>DDR</em> SDRAM then '
              'moved data on both edges of the clock, and each generation since has fetched more bits from the '
              'array at once (the <em>prefetch</em>) and serialised them faster on the pins, because the array '
              'itself has not become much faster: the rate divided by the prefetch, the array\'s own clock, has stayed '
              'between 100 and 400 MHz from DDR-200 to DDR5-6400.'),
            fig(ddr_fig(), 'Left: the transfer rates of each generation, with its supply voltage and prefetch. '
                'Right: the latency to the first word, from the timing program, has hardly changed in twenty years.'),
            table(['Generation', 'Transfers, MT/s', 'Supply', 'Prefetch', 'What changed'],
                  ['SDR SDRAM', '66 to 133', '3.3 V', '1n', 'clocked interface, banks, bursts'],
                  ['DDR', '200 to 400', '2.5 V', '2n', 'both clock edges; a data strobe, DQS, per byte'],
                  ['DDR2', '400 to 1066', '1.8 V', '4n', 'on-die termination; posted CAS'],
                  ['DDR3', '800 to 2133', '1.5 V; 1.35 V for DDR3L', '8n', 'fly-by routing and write leveling; '
                   'ZQ calibration'],
                  ['DDR4', '1600 to 3200', '1.2 V, with 2.5 V V<sub>PP</sub>', '8n', 'bank groups; data bus inversion; '
                   'pseudo-open-drain I/O'],
                  ['DDR5', '4800 to 8800', '1.1 V, from a regulator on the module', '16n', 'two 32-bit subchannels per '
                   'module; on-die ECC; same-bank refresh; burst of 16'], wide=True),
            p('The transfer rate counts transfers per second on each pin; the clock is half of it. CAS latency is '
              'given in clock cycles, so a larger CL at a faster clock can mean the same time:'),
            eq(r't_{CL} = CL \times \frac{2000}{R}\ \mathrm{ns}', 'CAS latency in time',
               'R in MT/s: DDR4-3200 CL22 and DDR3-1600 CL11 are both 13.75 ns'),
            eq(r'B_{peak} = R \times \frac{w}{8}', 'Peak memory bandwidth',
               'R: transfers per second; w: data bus width in bits. A 64-bit DDR4-3200 channel gives 25.6 GB/s'),
            p('A chip is described by its density and its width: an 8 Gb ×8 DDR4 chip has eight data pins, and '
              'inside, four bank groups of four banks, each of 65536 rows of 1024 columns of 8 bits:'),
            eq(r'C_{chip} = G \times K \times 2^{r} \times 2^{c} \times w', 'DRAM chip capacity',
               'G bank groups of K banks; r row and c column address bits; w data pins'),
            p('A <em>rank</em> is a set of chips side by side filling the 64-bit bus: eight ×8 chips, sixteen ×4 or '
              'four ×16. A module may carry one or two ranks (or four), selected by chip-select lines, and an ECC '
              'module adds 8 bits, one more ×8 chip per rank, for a 72-bit bus. On a DDR5 module the 64 bits are two '
              'independent 32-bit subchannels, each with its own ECC bits on ECC modules (40 bits each).'),
            fig(modules_fig(), 'Left: a DIMM and a SO-DIMM; laptops and phones increasingly solder LPDDR to the board '
                'instead. Middle: a DDR4 chip from below. Right: high-bandwidth memory, a stack of DRAM dies on a '
                'silicon interposer beside the processor that uses it.'),
            ul('<em>UDIMM</em> and <em>SO-DIMM</em>: unbuffered modules for desktops and laptops. DDR4 DIMMs have 288 '
               'pins and SO-DIMMs 260; DDR5 keeps 288 and 262 with different keys, so generations cannot be mixed.',
               '<em>RDIMM</em>: a registering clock driver buffers address and command, so a server channel can drive '
               'more ranks; <em>LRDIMM</em> buffers the data too.',
               '<em>CAMM2</em>: a flat compression-mounted module for thin laptops, with LPDDR or DDR.',
               'Every module carries a small EEPROM, the <em>SPD</em> (serial presence detect), read over I2C, that '
               'describes its chips, ranks and timings; the firmware reads it at boot to set up the controller. '
               'Overclocking profiles are extra tables in the same EEPROM.',
               'DDR5 modules carry their own power-management chip, making the 1.1 V rails from 5 V (client) or '
               '12 V (server).'),
            p('Other DRAMs trade the same cells for different interfaces:'),
            ul('<em>LPDDR</em> (4, 4X, 5, 5X): for phones and laptops, soldered beside or stacked on the processor, '
               'with narrow 16-bit channels, low-swing I/O (0.6 V or less on LPDDR4X and later), deep power-down and '
               'partial-array self-refresh. Rates up to 8533 MT/s and beyond.',
               '<em>GDDR</em> (5, 6, 6X, 7): for graphics, 32 bits per chip at 14 to 32 Gb/s per pin, each chip '
               'point to point with the processor; GDDR6X and GDDR7 use multilevel signalling.',
               '<em>HBM</em>: four to sixteen DRAM dies stacked on a logic die and joined by through-silicon vias, '
               'with a 1024-bit interface at modest speed per pin, placed beside the processor on a silicon '
               'interposer; hundreds of GB/s to over a TB/s per stack, for accelerators.',
               '<em>Embedded DRAM</em>: DRAM cells on a logic die, now rare.'),
            code_set('geometry', 'Five DRAM chips\' organisation and capacity, five DDR4 modules, and how a memory '
                     'controller splits a physical address. The Verilog <code>addrmap</code> is the hardware: wires '
                     'that slice the address.'),
            code_set('timing', 'Seven DDR generations\' latency and bandwidth, four other kinds of DRAM, and the '
                     'three cases of a DDR4 read.'),
        ]),
        ('board', 'DRAM on a board', [
            p('DDR interfaces are among the fastest buses on an ordinary board, and their layout follows rules that '
              'come from the chips\' datasheets and the processor maker\'s design guide. The signals divide into '
              'groups:'),
            ul('<em>Data</em> (DQ), with a data mask or inversion line, and a differential <em>strobe</em> (DQS) per '
               'byte lane: bidirectional, point to point between the controller and each chip, and captured by the '
               'strobe, not the clock.',
               '<em>Address, command and control</em> (and the differential clock): one-way from the controller to '
               'every chip, shared by all of them.',
               'Supplies: V<sub>DD</sub> and V<sub>DDQ</sub>, V<sub>PP</sub> for the word lines on DDR4, a '
               'reference voltage V<sub>REF</sub>, and V<sub>TT</sub> = V<sub>DDQ</sub>/2 for the address '
               'terminations.'),
            fig(flyby_fig(), 'The fly-by topology. Data lanes run to each chip separately; the address, command and '
                'clock bus passes each chip in turn with short stubs and ends in resistors to V<sub>TT</sub>.'),
            p('Since DDR3, the shared address, command and clock lines are routed as a <em>fly-by</em> chain past '
              'each chip, ending in a termination to V<sub>TT</sub>, instead of a tree with equal branches. The '
              'chain is a clean transmission line with small stubs (' +
              link('13-transmission-lines', 'terminations', 'Transmission lines') + '), but each chip receives the '
              'clock a little later than the one before. The controller compensates with <em>write leveling</em>: '
              'at start-up it moves each byte lane\'s strobe until it lines up with the clock as that chip sees it. '
              'Data lines are terminated inside the chips by <em>on-die termination</em>, switched on only for the '
              'chip being written; output drivers and terminations are calibrated against a precise 240 Ω resistor '
              'on each chip\'s ZQ pin.'),
            p('At start-up the controller also <em>trains</em> the interface: it finds when read data arrives, '
              'centres each strobe in its data eye, and on DDR4 and later sets each chip\'s internal input '
              'reference. Training is why a new DDR board can fail to boot with no visible fault, and why '
              'processor makers supply tools that report the eye margins of each lane.'),
            p('Within a byte lane, the bits must arrive together, because one strobe captures them all. A bit '
              'lasts one unit interval, $1/R$; a fraction of it is left for differences in trace length, and the '
              'trace delay $t_{pd}$ turns it into millimetres:'),
            eq(r'\Delta L_{max} = \frac{k\,UI}{t_{pd}} \qquad UI = \frac{1}{R} \qquad t_{pd} = '
               r'\frac{\sqrt{\varepsilon_{eff}}}{c}', 'Length matching',
               'k: the share of the UI allowed; about 6.7 ps/mm in FR-4 stripline and 5.8 ps/mm in microstrip'),
            p('Typical rules, to be replaced by the design guide\'s own: match each byte lane and its strobe within '
              'a few millimetres at DDR4 speeds; keep the lane on one layer with one reference plane; route the '
              'strobe and clock pairs as differential pairs with matched halves; match the address bus to the '
              'clock; keep 40 Ω or 50 Ω impedance; leave three trace widths between lanes; and place the decoupling '
              'and the V<sub>TT</sub> regulator close. Count the delay of vias and of the package, which the '
              'processor maker lists per pin. See ' + link('10-pcb', 'impedance', 'PCB design') + '.'),
            code_set('skew', 'The unit interval, a 10 % budget and the length mismatch it allows, for six DDR speeds '
                     'on stripline and microstrip.'),
        ]),
        ('ecc', 'Errors and error correction', [
            p('Memories make errors. <em>Soft errors</em> are bits flipped without damage: an alpha particle from '
              'trace radioactivity in the package, a neutron from cosmic rays, a weak cell, row hammer, noise. '
              '<em>Hard errors</em> are cells, wires or whole chips that have failed. A large server sees many soft '
              'errors a year, and the rate rises with altitude. The defence is to store extra bits from which '
              'errors can be found and corrected.'),
            p('A single parity bit detects any one flipped bit but cannot say which. A Hamming code adds several '
              'check bits, each the parity of a different subset of positions, chosen so that the pattern of '
              'failing checks, the <em>syndrome</em>, is the binary number of the flipped position. With $r$ check '
              'bits for $k$ data bits, the syndrome must name every one of the $k + r$ positions or none:'),
            eq(r'2^{r} \ge k + r + 1 \qquad n = k + r + 1', 'Hamming check bits',
               'n: the codeword with one more parity bit, for SEC-DED; 64 data bits need 8 bits, the 72-bit ECC bus'),
            fig(hamming_fig(), 'Positions 1 to 12 hold the eight data bits and the check bits at the powers of two. '
                'Each check bit covers the positions whose number has its bit set; p0 covers all. The ecc program\'s '
                'byte a5 is stored as the bottom row.'),
            p('Adding one more parity bit over the whole word makes the code <em>SEC-DED</em>: single error '
              'correcting, double error detecting. One flipped bit makes the overall parity wrong and the syndrome '
              'names it; two flipped bits leave the parity right but the syndrome non-zero, which is reported as '
              'uncorrectable rather than "corrected" wrongly. Codes over longer words cost relatively less: 5 check '
              'bits for 8 data bits, 8 for 64, 9 for 128.'),
            p('Practical memory systems build on this:'),
            ul('<em>ECC modules</em>: 72-bit DDR4 with SEC-DED over each 64-bit word, corrected by the controller.',
               '<em>Chipkill</em> and similar symbol codes on servers: the check bits are arranged so that the '
               'failure of an entire chip is corrected.',
               '<em>On-die ECC</em> in DDR5 and LPDDR: each chip corrects single-bit errors inside itself, invisibly, '
               'to cope with weaker cells. It does not replace module ECC, because it cannot see errors on the bus '
               'or report what it corrected.',
               '<em>Scrubbing</em>: the controller reads all memory in the background and writes back corrected '
               'words, so that single errors are fixed before a second one joins them.',
               'Flash uses much stronger codes, BCH and LDPC, correcting tens of bits per kilobyte (see below).'),
            code_set('ecc', 'A SEC-DED code for a byte: the codeword, the effect of single and double errors, a check '
                     'of every one of them, and the cost for longer words. The Verilog <code>secded_enc</code> and '
                     '<code>secded_dec</code> are the hardware: XOR trees.'),
        ]),
        ('rom', 'ROM, OTP, EPROM and EEPROM', [
            p('A <em>read-only memory</em> stores a fixed table: give it an address and it returns the word stored '
              'there. Since any truth table is such a table, a ROM can also implement any combinational function of '
              'its address inputs, as a lookup table does in an FPGA.'),
            p('In a <em>mask ROM</em> the data is set by one of the chip\'s masks during manufacture, by the presence '
              'or absence of a transistor (or its contact) at each crossing of a word line and a bit line. In a '
              '<em>NOR ROM</em> the transistors of a column are in parallel from the bit line to ground: raising a '
              'word line pulls down every bit line with a transistor in that row, reading 0 there. In a <em>NAND '
              'ROM</em> the transistors of a column are in series; all word lines are held high except the selected '
              'one, which is lowered, so the column conducts unless the selected position has a transistor. NAND is '
              'denser but slower. Mask ROM is the cheapest memory in volume and is used for boot code and fixed '
              'tables inside chips.'),
            ul('<em>OTP</em> (one-time programmable): fuses or antifuses blown once, by the maker or the user, for '
               'serial numbers, calibration trims, keys and secure-boot settings.',
               '<em>EPROM</em>: floating-gate cells (below) programmed electrically and erased by ultraviolet light '
               'through a quartz window. Plastic versions without the window were sold as OTP. Now obsolete.',
               '<em>EEPROM</em> (electrically erasable): each byte can be erased and rewritten in the circuit. A '
               'thin tunnel oxide lets electrons tunnel onto or off the floating gate under a high field '
               '(Fowler-Nordheim tunnelling); a select transistor beside each cell lets bytes be changed '
               'individually, which makes the cell large.'),
            p('Serial EEPROMs are the common part: the 24-series on I2C (a 24C02 holds 2 Kbit), the 25-series on '
              'SPI and the 93-series on Microwire, from 128 bits to a few megabits in SOT-23, SOIC-8 and tiny '
              'packages. A write sends the address and up to a page of bytes (8 to 256), then the chip spends about '
              '5 ms erasing and programming them, generating its own high voltage with a charge pump, during which '
              'it ignores further commands; on I2C the controller polls until the chip acknowledges again. Writes '
              'to bytes outside the current page wrap round within it. Endurance is about a million writes per '
              'byte, and retention a century or more at room temperature. Many microcontrollers emulate EEPROM in a '
              'reserved part of their flash, which is erased a page at a time and lasts fewer cycles.'),
            p('Wear sets the design. A value rewritten in the same place every 10 seconds wears out a million-cycle '
              'byte in four months. Spreading writes over a ring of slots divides the wear by the number of slots:'),
            eq(r'N_{slots} = \left\lceil \frac{N_{writes}}{E} \right\rceil', 'Wear spreading',
               'E: the endurance of one slot; store a sequence number in each record rather than a pointer, which '
               'would itself wear out'),
            p('A write must also finish once started. If the supply can fail during the 5 ms, the board must hold it '
              'up long enough, or the record must carry a checksum so a torn write is recognised and discarded:'),
            eq(r'C = \frac{I\,t}{\Delta V}', 'Write hold-up capacitance',
               'I: the current while writing; t: the write time; ΔV: how far the supply may fall'),
        ]),
        ('flash', 'Flash memory', [
            p('Flash is EEPROM without the per-cell select transistor: cells are erased together in large blocks, '
              'which makes each cell little larger than one transistor. The cell is a MOSFET with an extra gate, '
              'the <em>floating gate</em>, surrounded by insulator between the channel and the control gate. '
              'Electrons placed on it stay for years and raise the threshold voltage, so at a read voltage between '
              'the two thresholds an erased cell conducts and a programmed one does not. Most modern NAND stores '
              'the charge in a layer of silicon nitride instead of a conducting gate, a <em>charge trap</em>, which '
              'works the same way and tolerates defects in the oxide better.'),
            fig(floating_gate_fig(), 'Left: the cell. Right: its drain current against gate voltage when erased and '
                'when programmed; reading at a voltage between the two thresholds tells them apart.'),
            p('Programming pushes electrons onto the gate, by Fowler-Nordheim tunnelling with about 20 V on the '
              'control gate (NAND) or by hot electrons from a strong drain current (NOR). Erasing pulls them off '
              'by tunnelling, a whole block at once. Each cycle damages the tunnel oxide a little, trapping charge '
              'in it, until cells no longer program or hold reliably: the <em>endurance</em> limit. Charge also '
              'slowly leaks, faster when hot and when the cell is worn, which limits <em>retention</em>. Reading '
              'a cell many times, or programming its neighbours, disturbs it slightly.'),
            fig(nand_nor_fig(), 'Left: NOR, each cell between the bit line and ground. Right: a NAND string of 64 '
                'cells between two select transistors.'),
            ul('<em>NOR flash</em>: random access reads in tens of nanoseconds, so code can execute in place; '
               'program by word in microseconds, erase by sector (4 to 64 KiB) in tens to hundreds of '
               'milliseconds; 10⁴ to 10⁵ cycles. Today mostly <em>serial NOR</em>: 25-series SPI flash with 1, 2, '
               '4 or 8 data lines (quad and octal SPI), 1 Mbit to 2 Gbit, read at 50 to 200 MB/s, holding the '
               'firmware of PCs, routers, FPGAs and microcontrollers; many processors map it into their address '
               'space and run code from it through a cache.',
               '<em>NAND flash</em>: reads, programs and erases in pages and blocks, but is far denser and cheaper per '
               'bit. Raw NAND speaks the ONFI or Toggle interface: commands, addresses and data over an 8-bit bus. '
               'Most NAND reaches products behind a controller.'),
            fig(flash_org_fig(), 'A NAND die: planes of blocks of pages. A page, with spare bytes for ECC, is the unit '
                'of reading and programming; a block of hundreds of pages is the unit of erasing.'),
            p('Modern NAND is built in three dimensions: strings of cells run vertically through stacks of more than '
              'a hundred, and now several hundred, word-line layers, with the control logic built underneath. '
              'Several bits are stored per cell by placing the threshold at one of many levels:'),
            eq(r'N = 2^{n} \qquad \Delta V_T = \frac{V_{window}}{2^{n} - 1}', 'Flash threshold states',
               'n: bits per cell; the levels crowd together as n grows'),
            fig(vt_fig(), 'Thresholds across many cells. SLC needs one read reference, MLC three, TLC seven; with each '
                'bit the distributions must be placed more tightly, which needs slower programming and stronger '
                'ECC, and they spread faster as cells wear.'),
            p('Every page carries spare bytes for an error-correcting code, BCH for simpler NAND and LDPC for TLC '
              'and QLC, and new chips arrive with some bad blocks, marked at the factory, while more fail in use. '
              'NAND is therefore never used without ECC and bad-block management, and almost never without wear '
              'levelling. A drive\'s endurance follows from its capacity, its cells\' erase cycles and how many '
              'flash writes each host write causes:'),
            eq(r'TBW = \frac{C \times N_{PE}}{WAF}', 'Flash endurance',
               'C: capacity; $N_{PE}$: program and erase cycles; WAF: write amplification'),
            code_set('flash', 'Threshold states for one to four bits per cell, the endurance of a 1 TB drive of each '
                     'kind, the life of an SD card under small writes, and the spare space hidden by counting in '
                     'GiB.'),
        ]),
        ('managed', 'Managed flash: SD cards, eMMC, UFS and SSDs', [
            p('Most flash is sold with a controller in front of it that makes it look like a disk of sectors that '
              'can be rewritten freely. The controller\'s firmware, the <em>flash translation layer</em> (FTL), '
              'keeps a map from logical sectors to physical pages and does several jobs:'),
            ul('<em>Out-of-place writes</em>: a rewritten sector goes to a fresh page and the old copy is marked '
               'stale, since flash cannot overwrite in place.',
               '<em>Garbage collection</em>: when free blocks run short, it chooses blocks with few valid pages, '
               'copies those forward, and erases the blocks.',
               '<em>Wear levelling</em>: it spreads erases across all blocks, moving rarely changed data now and '
               'then so its blocks share the wear.',
               '<em>ECC and bad blocks</em>: it corrects every page read, refreshes pages whose error count grows, '
               'and retires failing blocks into spares.',
               '<em>Caching</em>: TLC and QLC drives write first into part of the flash run as SLC, which is fast, '
               'and fold it into the denser form later; a burst that fills the SLC cache slows to the native speed.'),
            p('The copies made by garbage collection are extra writes. Their ratio to the host\'s writes is the '
              '<em>write amplification</em>, and it falls steeply with the spare space the controller keeps beyond '
              'the advertised capacity, the <em>over-provisioning</em> OP:'),
            eq(r'WAF = \frac{W_{flash}}{W_{host}} \qquad WAF \approx \frac{1 + OP}{2\,OP}', 'Write amplification',
               'the estimate is for uniformly random writes; sequential writes amplify little, small random ones '
               'most'),
            fig(wa_fig(), 'The ftl program\'s drive of 64 blocks under random overwrites. The simulation runs above '
                'the estimate at small spare space because the drive keeps two blocks free for itself.'),
            p('The host can help. <em>TRIM</em> (or discard, or UNMAP) tells the drive which sectors the file system '
              'no longer uses, so it need not copy them; leaving part of a drive unpartitioned adds spare space. '
              'Enterprise drives guard against power loss with capacitors that let them write out their mapping '
              'tables and buffered data; consumer cards and many cheap drives do not, and a power cut during a '
              'write can corrupt more than the sector being written. Systems that log to an SD card, or write '
              'small files often, wear it out far sooner than its capacity suggests.'),
            p('The forms:'),
            ul('<em>SD</em> and <em>microSD</em> cards: SD, SDHC (to 32 GB) and SDXC (to 2 TB) by capacity; speed '
               'classes for sequential video writing and <em>A1</em> and <em>A2</em> classes for the small random '
               'access that running software needs. The bus has a clock, a command line and 1 or 4 data lines; '
               'UHS-I reaches 104 MB/s.',
               '<em>eMMC</em>: an MMC card\'s controller and flash in a BGA (153 or 169 balls) soldered to the board, '
               'with an 8-bit bus up to 400 MB/s (HS400), separate boot partitions read straight after reset, and a '
               'replay-protected area for secure storage. Common in embedded boards and cheap tablets.',
               '<em>UFS</em>: the phone successor of eMMC, a serial interface (MIPI M-PHY lanes) with command '
               'queueing and full-duplex transfers.',
               '<em>SSDs</em>: SATA drives at up to 600 MB/s, and NVMe drives on PCI Express, in the M.2 form '
               '(22 mm wide, 30 to 110 mm long, keyed for PCIe or SATA) or the larger U.2 and EDSFF forms. NVMe '
               'allows many deep command queues. Drives without their own DRAM for the map borrow a little of the '
               'host\'s (the host memory buffer).'),
            fig(storage_fig(), 'Non-volatile memory parts: serial flash and EEPROM in SOIC-8 and WSON-8, raw NAND in '
                'TSOP-48, eMMC in BGA, a microSD card and an M.2 SSD.'),
            p('A link\'s payload rate is its line rate less the coding overhead. Parallel buses carry no coding; '
              'serial links use 8b/10b (20 % overhead) or 128b/130b (1.5 %) to keep enough transitions for the '
              'receiver\'s clock recovery:'),
            eq(r'R_{payload} = n_{lanes}\,R_{line}\,\frac{k}{n}', 'Link payload rate',
               'k/n: the coding\'s data bits per line bits'),
            p('Whether a drive reaches that rate depends on how many requests are outstanding. By Little\'s law, '
              'the operations completed per second equal the operations in flight divided by the time each takes:'),
            eq(r'\mathrm{IOPS} = \frac{Q}{t_{lat}}', "Little's law",
               'Q: requests in flight (the queue depth); $t_{lat}$: the latency of each'),
            p('An NVMe drive with 80 µs reads serves 12500 reads a second to a program that waits for each before '
              'asking for the next, 51 MB/s of 4 KiB blocks; only with 64 requests queued does it reach its '
              'rated 800000. Datasheet figures for random IOPS are measured at queue depths of 32 or more.'),
            code_set('ftl', 'A small flash translation layer: out-of-place writes, greedy garbage collection, and the '
                     'write amplification it produces at five amounts of spare space.'),
            code_set('links', 'Payload rates of eight storage links, and a drive\'s throughput as more reads are '
                     'queued.'),
        ]),
        ('newer', 'FRAM, MRAM and other newer memories', [
            p('Several technologies aim at a memory that is fast like SRAM, keeps data like flash and does not wear '
              'out. Each has found a niche:'),
            ul('<em>FRAM</em> (ferroelectric RAM): a capacitor with a ferroelectric dielectric, lead zirconate '
               'titanate, whose polarisation stays in one of two directions without power. Reading applies a field '
               'and senses whether the polarisation switched, which destroys the data, so the chip writes it back, '
               'as DRAM does. Writes take as long as reads, tens of nanoseconds, at low energy, and endure 10¹² to '
               '10¹⁴ cycles. Sizes are small, up to a few megabits, in SPI and I2C parts pin-compatible with serial '
               'EEPROMs, and in some microcontrollers as their main memory. Used for meters, loggers and anything '
               'that saves state often or at power failure.',
               '<em>MRAM</em> (magnetoresistive RAM): a magnetic tunnel junction, two magnetic layers separated by a '
               'thin insulator, whose resistance is lower when the layers are magnetised in parallel. Toggle MRAM '
               'switches the free layer with fields from currents in nearby lines and endures without limit; '
               'spin-transfer-torque MRAM switches it with current through the junction itself, is smaller, and is '
               'now offered as embedded non-volatile memory on 22 and 28 nm processes, replacing embedded flash.',
               '<em>ReRAM</em> (resistive RAM): a filament formed and broken in an oxide; used in some '
               'microcontrollers and as embedded memory.',
               '<em>Phase-change memory</em>: a chalcogenide glass switched between amorphous (high resistance) and '
               'crystalline (low) by heating pulses. Sold for some years as a storage-class memory between DRAM and '
               'flash, and discontinued.',
               '<em>nvSRAM</em>: SRAM with a flash or SONOS copy of every cell; on power loss, energy stored in a '
               'small capacitor copies the SRAM into the non-volatile cells, and on power-up it is copied back.'),
            p('For a system that saves small records often, the choice is among EEPROM, flash emulating EEPROM and '
              'FRAM. The logger program compares them for a record every 10 seconds for 10 years: the EEPROM needs '
              'its writes spread over a ring, the flash needs 25 pages, and FRAM writes 16 bytes in under 8 µs '
              'with no wait and no wear to speak of, needing a hold-up capacitor of tens of nanofarads instead of '
              'tens of microfarads.'),
            code_set('logger', 'A logger\'s record every 10 seconds for 10 years on EEPROM, microcontroller flash and '
                     'FRAM: wear, write time, hold-up capacitance and energy per record.'),
        ]),
        ('choosing', 'Choosing memory', [
            ol('<em>Volatile or not</em>: what must survive power loss, and whether writes can be lost at the moment '
               'power fails.',
               '<em>Size and speed</em>: the working set against SRAM\'s cost, the bandwidth against the DRAM '
               'interface\'s width and rate, and the random access rate, not only the sequential one.',
               '<em>Write pattern</em>: how often, how large and where. Small frequent writes favour FRAM or MRAM, '
               'or a ring buffer in EEPROM; files favour managed flash with spare space; code favours NOR.',
               '<em>Endurance and retention</em> at the operating temperature, with margin, and the write '
               'amplification of the storage stack in front of the flash.',
               '<em>Integrity</em>: ECC for DRAM in anything that must not silently corrupt data; checksums on '
               'records; power-loss protection.',
               '<em>Interface and board</em>: pin count, the layers and rules a DDR interface needs, supply '
               'sequencing, and whether the processor supports the part.',
               '<em>Supply</em>: DRAM and flash prices swing widely and parts are discontinued quickly; prefer '
               'standard packages and densities with several makers.'),
            table(['Fault', 'Usual causes'],
                  ['board will not boot with new DRAM', 'training fails: length or impedance errors, wrong '
                   'V<sub>REF</sub> or V<sub>TT</sub>, a missing ZQ resistor, wrong timings for the part'],
                  ['random crashes under load or heat', 'marginal DRAM timing, refresh not doubled above 85 °C, '
                   'overclocked modules, supply noise; test with a memory tester'],
                  ['single-bit errors logged by ECC', 'normal at a low rate; a rising rate on one module means a '
                   'failing chip'],
                  ['SD card corrupt after power cut', 'no power-loss protection; write fewer, larger files; mount '
                   'read-only where possible'],
                  ['SD card or eMMC worn out', 'logs or swap written constantly: small writes amplified many times'],
                  ['I2C EEPROM reads back old data', 'the write was not allowed 5 ms, or crossed a page boundary and '
                   'wrapped; write protection pin set'],
                  ['flash program verify fails', 'the sector was not erased first; erase cycles exhausted'],
                  ['SPI flash slow', 'single-line mode where quad was possible; quad-enable bit not set'],
                  ['SSD slows during long writes', 'SLC cache full; drive nearly full, little spare space; no TRIM'],
                  ['execute-in-place code slow', 'flash wait states; cache disabled or thrashing']),
        ]),
    ]
    out.append(sources(out, (
        ('kinds', (f'{KANG} §10.1 (pp. 402–404)', f'{MANO} §7.1 to §7.3 (pp. 394–407)',
                   f'{AOE} §14.4.1 (pp. 1014–1015)')),
        ('hierarchy', (f'{PATTERSON} §5.1 to §5.3 (pp. 452–492)', f'{BRYANT} §6.2 to §6.4 (pp. 640–669)')),
        ('sram', (f'{KANG} §10.3 (pp. 417–434)', f'{AOE} §14.4.2 and §14.4.3 (pp. 1015–1018)',
                  f'{BRYANT} §6.1.1, "Static RAM" (p. 617)')),
        ('dram', (f'{KANG} §10.4 (pp. 435–447)', f'{AOE} §14.4.4 (pp. 1018–1021)',
                  f'{BRYANT} §6.1.1, "Dynamic RAM" and "Conventional DRAMs" (pp. 618–620)',
                  f'{MANO} §7.3 (pp. 402–407)')),
        ('ddr', (f'{BRYANT} §6.1.1, "Memory modules" and "Enhanced DRAMs" (pp. 620–622)',
                 f'{PATTERSON} §5.2, "Designing the memory system to support caches" (pp. 471–474)',
                 f'{AOE} §14.4.4 (pp. 1018–1021)')),
        ('ecc', (f'{MANO} §7.4 (pp. 407–410)',)),
        ('rom', (f'{KANG} §10.2 (pp. 405–416)', f'{MANO} §7.5 (pp. 410–416)', f'{AOE} §14.4.5 (pp. 1021–1026)',
                 f'{BRYANT} §6.1.1, "Nonvolatile memory" (pp. 622–623)')),
        ('flash', (f'{AOE} §14.4.5 (pp. 1021–1026)', f'{PATTERSON} §6.4 (pp. 580–582)',
                   f'{BRYANT} §6.1.3 (pp. 636–638)')),
        ('managed', (f'{PATTERSON} §6.4 (pp. 580–582)', f'{BRYANT} §6.1.3 (pp. 636–638)')),
        ('newer', (f'{AOE} §14.4.5 and §14.4.6 (pp. 1021–1027)',)),
    ), (f'{KANG}: chapter 10, "Semiconductor memories".',
        f'{MANO}: chapter 7, "Memory and programmable logic", §7.1 to §7.5.',
        f'{AOE}: §14.4, "Memory types".',
        f'{PATTERSON}: chapter 5, "Large and fast: exploiting memory hierarchy", and §6.4, "Flash storage".',
        f'{BRYANT}: chapter 6, "The memory hierarchy", §6.1 to §6.4.'),
        'The sections on DDR generations, modules, board layout, on-die ECC, managed flash, storage interfaces and '
        'the newer memories follow manufacturers\' common datasheet practice and the JEDEC standards for DDR4 '
        '(JESD79-4), DDR5 (JESD79-5), LPDDR, SPD, eMMC (JESD84) and UFS, with the SD Association\'s and NVM '
        'Express specifications.'))
    return out
