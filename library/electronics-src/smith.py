from books import AOE, LUDWIG, POZAR, sources
from draw import Figure, circle, dot, line, text
from page import eq, fig, p, table

NAME = '21-smith-chart'
TITLE = 'The Smith chart and impedance matching'
LEDE = ('The Smith chart maps every passive complex impedance onto the unit reflection-coefficient disk. '
        'Reading normalized resistance and reactance, moving toward the generator, swapping to admittance, '
        'and designing L-networks, quarter-wave transformers, and single-stub matches.')

SOURCES = (
    ('plane', (f'{POZAR} §2.4 (pp. 61–67)', f'{LUDWIG} §3.1–3.2', f'{AOE} p. 1121')),
    ('rotate', (f'{POZAR} §2.4 (p. 64)', f'{LUDWIG} §3.3')),
    ('lmatch', (f'{POZAR} §5.1 (pp. 228–234)', f'{LUDWIG} §8.2')),
    ('quarter', (f'{POZAR} §2.5 (p. 72) and §5.4 (p. 246)', f'{LUDWIG} §2.10.4')),
    ('stub', (f'{POZAR} §5.2 (pp. 234–241)', f'{LUDWIG} §8.3')),
)


def smith_diagram():
    f = Figure(480, 320, 'Smith chart plane: constant-r circles, constant-x arcs, and L-match path')
    cx, cy, r = 175, 160, 125
    circle(f, cx, cy, r)
    circle(f, cx + r * 0.5, cy, r * 0.5)
    circle(f, cx + r * 0.333, cy, r * 0.667)
    line(f, cx - r, cy, cx + r, cy)
    dot(f, cx, cy)
    text(f, cx, cy - 10, 'match (1+j0)', 'middle', 't s')
    dot(f, cx + 42, cy - 35)
    text(f, cx + 50, cy - 42, 'load z_L', 'start', 't s')
    line(f, cx + 42, cy - 35, cx + 42, cy)
    line(f, cx + 42, cy, cx, cy)
    text(f, 330, 85, 'center: Gamma = 0, Z = Z0', 'start', 't s')
    text(f, 330, 115, 'rim: |Gamma| = 1 (pure jX)', 'start', 't s')
    text(f, 330, 145, 'upper half: +jX inductive', 'start', 't s')
    text(f, 330, 175, 'lower half: -jX capacitive', 'start', 't s')
    text(f, 330, 205, '180 deg flip: y = 1 / z', 'start', 't s')
    text(f, 330, 235, 'clockwise: toward generator', 'start', 't s')
    return f


def sections():
    out = [
        ('plane', 'Normalized impedance and the Gamma plane', [
            fig(smith_diagram(), 'Passive loads (r &gt;= 0) live inside the unit reflection circle |Gamma| &lt;= 1.'),
            p('Normalize every load impedance to the line characteristic impedance $Z_0$ (typically $50\\,\\Omega$) '
              'so one chart serves every system: $z = Z_L / Z_0 = r + jx$.'),
            eq('z = Z_L / Z_0',
               'Normalized impedance',
               'Normalize load impedance before plotting on the Smith chart.'),
            p('<strong>Worked example:</strong> $Z_L = 75 + j50\\,\\Omega$ on $Z_0 = 50\\,\\Omega$ gives $z = 1.5 + j1.0$. '
              '<strong>Try:</strong> Normalize $Z_L = 25 - j25\\,\\Omega$ on a $50\\,\\Omega$ system.'),
            eq('\\Gamma = \\frac{z - 1}{z + 1}',
               'Reflection coefficient (Smith)',
               'Complex reflection coefficient mapped onto the unit disk.'),
            p('<strong>Worked example:</strong> $Z_L = 100\\,\\Omega$ on $50\\,\\Omega$ ($z = 2$) gives $\\Gamma = 1/3 \\approx 0.333$. '
              '<strong>Try:</strong> Find return loss $\\mathrm{RL} = -20\\log_{10}|\\Gamma|$ for $Z_L = 150\\,\\Omega$.'),
            eq('\\mathrm{VSWR} = \\frac{1 + |\\Gamma|}{1 - |\\Gamma|}',
               'VSWR (Smith)',
               'Standing-wave ratio stays constant on every circle centered at the origin.'),
            p('<strong>Worked example:</strong> For $|\\Gamma| = 0.333$, $\\mathrm{VSWR} = 1.333 / 0.667 = 2.00$. '
              '<strong>Try:</strong> Find $|\\Gamma|$ when $\\mathrm{VSWR} = 1.5$.'),
        ]),
        ('rotate', 'Rotation, wavelength, and admittance', [
            p('Moving a distance $d$ along a lossless line toward the generator rotates $\\Gamma$ clockwise by '
              '$2\\beta d = 4\\pi (d/\\lambda)$ radians at constant $|\\Gamma|$. One half-wavelength ($0.5\\lambda$) '
              'completes a full $360^\\circ$ revolution; one quarter-wavelength ($0.25\\lambda$) rotates $180^\\circ$ '
              'through the origin, inverting normalized impedance into normalized admittance $y = 1/z = g + jb$.'),
            table(['Chart move', 'Physical operation', 'Effect on z or y'],
                  ['Rotate clockwise $2\\beta d$', 'Add transmission line toward generator', 'Constant $|\\Gamma|$ and VSWR'],
                  ['Flip $180^\\circ$ through center', 'Invert $z \\leftrightarrow y = 1/z$', 'Swaps series and shunt plane'],
                  ['Follow constant-$r$ arc', 'Add series reactance $\\pm jX$', 'Shifts $x$ at fixed $r$'],
                  ['Follow constant-$g$ arc', 'Add shunt susceptance $\\pm jB$', 'Shifts $b$ at fixed $g$']),
        ]),
        ('lmatch', 'Two-element L-network matching', [
            p('For narrowband matching between real $R_S$ and $R_L$ (assume $R_L > R_S$), step down from $R_L$ in '
              'shunt and step up from $R_S$ in series using quality factor $Q = \\sqrt{R_L / R_S - 1}$.'),
            eq('Q = \\sqrt{\\frac{R_L}{R_S} - 1},\\quad X_s = Q R_S,\\quad X_p = \\frac{R_L}{Q}',
               'L-network match',
               'L-network component reactances when $R_L > R_S$.'),
            p('<strong>Worked example:</strong> Match $R_S = 50\\,\\Omega$ to $R_L = 200\\,\\Omega$: $Q = \\sqrt{3} \\approx 1.732$, '
              '$X_s = 86.6\\,\\Omega$, $X_p = 115.5\\,\\Omega$. At $433\\,\\mathrm{MHz}$, low-pass topology uses series '
              '$L = X_s / (2\\pi f) = 31.8\\,\\mathrm{nH}$ and shunt $C = 1 / (2\\pi f X_p) = 3.18\\,\\mathrm{pF}$. '
              '<strong>Try:</strong> Swap $L$ and $C$ for a high-pass DC-blocking match at the same frequency.'),
            table(['VSWR', '|Gamma|', 'Return Loss (dB)', 'Mismatch Loss (dB)'],
                  ['1.2 : 1', '0.091', '20.8 dB', '0.036 dB'],
                  ['1.5 : 1', '0.200', '14.0 dB', '0.177 dB'],
                  ['2.0 : 1', '0.333', '9.54 dB', '0.512 dB'],
                  ['3.0 : 1', '0.500', '6.02 dB', '1.249 dB']),
        ]),
        ('quarter', 'Quarter-wave transformer', [
            p('A $\\lambda/4$ section of impedance $Z_q$ transforms a real load $R_L$ to $Z_{in} = Z_q^2 / R_L$. '
              'Setting $Z_{in} = Z_0$ gives the geometric mean.'),
            eq('Z_q = \\sqrt{Z_0 R_L}',
               'Quarter-wave transformer (Smith)',
               'Match a real load $R_L$ to $Z_0$ at center frequency $f_0$.'),
            p('<strong>Worked example:</strong> Match $50\\,\\Omega$ to $100\\,\\Omega$: $Z_q = \\sqrt{5000} \\approx 70.7\\,\\Omega$. '
              '<strong>Try:</strong> Check the bandwidth trade-off if $R_L / Z_0 = 4$.'),
        ]),
        ('stub', 'Single-stub tuning', [
            p('Move from the load along the $Z_0$ line until normalized conductance $g = 1$ (real part of $y$ equals '
              '$1/Z_0$), then attach a shunt open- or short-circuited stub whose susceptance cancels $-jb$. '
              'Stub matching requires zero lumped inductors or capacitors at microwave frequencies.'),
            p('<strong>Worked example:</strong> At $2.4\\,\\mathrm{GHz}$ on FR4 ($\\varepsilon_{eff} \\approx 3.4$, '
              '$\\lambda_g = c / (f \\sqrt{\\varepsilon_{eff}}) \\approx 67.8\\,\\mathrm{mm}$), if $g = 1$ is reached at '
              '$d = 0.14\\lambda_g = 9.5\\,\\mathrm{mm}$ with $y = 1 + j0.8$, an open stub of length '
              '$l = \\arctan(-0.8) / (2\\pi) + 0.5\\lambda_g \\approx 0.39\\lambda_g = 26.4\\,\\mathrm{mm}$ presents $-j0.8$ '
              'and completes the match.'),
        ]),
    ]
    books = [POZAR, LUDWIG, AOE]
    out.append(sources(out, SOURCES, books))
    return out
