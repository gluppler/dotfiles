"""Transmission lines: when a wire stops being a wire, and what to do about it."""
import cmath
import math

try:
    from math import fma
except ImportError:
    from fractions import Fraction

    def fma(a, b, c):
        return float(Fraction(a) * Fraction(b) + Fraction(c))

from books import AOE, BOGATIN, JOHNSON, LUDWIG, POZAR, sources
from page import code_set, eq, fig, p, table, ul, views
from solid import Model

NAME = '13-transmission-lines'
TITLE = 'Transmission lines'
LEDE = ('When a trace or cable is long compared with the edges it carries, it stops behaving as a wire: signals '
        'travel along it at a finite speed, see an impedance set by its shape, and reflect wherever that impedance '
        'changes. The line model, impedance from geometry, reflections, standing waves, input impedance, losses, '
        'steps and bounce diagrams, terminations and discontinuities, with every calculation in C, Rust, Go, '
        'Python and Verilog.')


# Where each section comes from, by chapter, section and page: shown together at the end of the page.
SOURCES = (
    ('when', (f'{JOHNSON} §1.1–1.3 (knee frequency, time and distance, lumped and distributed) and §4.1',
        f'{BOGATIN} §2.10 (p. 62) and §7.5 (p. 215)', f'{LUDWIG} §2.1',)),
    ('model', (f'{POZAR} §2.1–2.2 (pp. 48–56) and §2.7 (p. 78)', f'{BOGATIN} §7.3–7.15 (pp. 212–257)',
        f'{JOHNSON} §4.2 (the infinite uniform line)', f'{LUDWIG} §2.3–2.7',)),
    ('geometry', (f'{POZAR} §3.5 (coax, p. 130), §3.7 (stripline, p. 141) and §3.8 (microstrip, p. 147)',
        f'{BOGATIN} §7.9–7.10 (pp. 227–233) and §7.16–7.19 (pp. 262–279)',
        f'{JOHNSON} §4.5 (line impedance and propagation delay)', f'{LUDWIG} §2.2, §2.5–2.6 and §2.8',)),
    ('reflections', (f'{BOGATIN} §8.1–8.3 (pp. 282–290)', f'{POZAR} §2.3 (p. 56)', f'{JOHNSON} §4.4 and §6.5',
        f'{LUDWIG} §2.9',)),
    ('standing', (f'{POZAR} §2.3 (p. 56) and the slotted line in §2.4 (p. 63)', f'{LUDWIG} §2.9.3 and §2.11.4',)),
    ('input', (f'{POZAR} §2.3, "Special cases of lossless terminated lines" (p. 59), and §2.7 (p. 81)',
        f'{LUDWIG} §2.10', f'{JOHNSON} §4.4 (special transmission-line cases)',)),
    ('quarter-wave', (f'{POZAR} §2.5 (p. 72) and §5.4 (p. 246)', f'{LUDWIG} §2.10.4',)),
    ('power', (f'{POZAR} §2.6 (p. 76)', f'{LUDWIG} §2.11',)),
    ('losses', (f'{POZAR} §2.7 (p. 78) and §3.8 (p. 147)', f'{BOGATIN} ch. 9 (pp. 337–404), especially §9.2, '
        '§9.11 and §9.14–9.16', f'{JOHNSON} §4.3', f'{BOGATIN} §4 for resistance and the skin effect',)),
    ('transients', (f'{POZAR} §2.8 (p. 85)', f'{BOGATIN} §7.11–7.12 (pp. 233–243) and §8.4–8.7 (pp. 290–299)',
        f'{JOHNSON} §4.3 (effects of source and load impedance)', f'{LUDWIG} §2.11',)),
    ('terminations', (f'{JOHNSON} ch. 6 §6.1–6.6 (end, source and middle terminators, AC biasing, resistor selection, '
        'crosstalk in terminators)', f'{BOGATIN} §8.9–8.10 (pp. 300–306)',)),
    ('discontinuities', (f'{BOGATIN} §8.8–8.18 (pp. 299–333)', f'{JOHNSON} §4.4 (capacitive loads)',)),
)


# Calculations shared by the figures and the prose; the code samples repeat them in five languages.


# Figures.


def edge_board():
    """The same edge seen on the board at four instants: voltage on the trace, current in the trace and the plane."""
    m = Model('The edge on a microstrip, in three dimensions', 900, 380, azimuth=-14, elevation=24, fit=0.78)
    L, scale = 10.0, 10.0 / 400                 # model units along the line, per millimetre
    h, t, w, side = 0.7, 0.08, 0.5, 1.3
    cut = -w / 2 - 0.12                         # the board is cut away just in front of the trace
    face = cut - 0.03                           # arrows drawn on the cut face sit just in front of it
    length = 1e-9 * C0 / math.sqrt(3.0) * 1e3
    m.box(0, cut, -0.12, L, side, 0, 'metal')
    m.box(0, cut, 0, L, side, h, 'board')
    m.box(0, -w / 2, h, L, w / 2, h + t, 'metal')
    top, lift = h + t, 1.4                      # lift: height of the drawn voltage above the trace, for V_S
    m.label((L, cut, -0.06), 'return plane', 12, 14, 'start')
    m.label((L, cut, h / 2), 'board, cut away', 12, -4, 'start')
    m.label((L, 0, top), 'trace', 12, -10, 'start')
    for front in (110, 200, 290, 380):
        back = front - length

        def volts(x_mm):
            return 1.0 if x_mm <= back else max(0.0, (front - x_mm) / length)

        m.frame(f'{front * math.sqrt(3.0) / C0 * 1e9:.0f} ps')
        for x in range(0, 401, 20):
            if volts(x) > 0.02:
                m.line([(x * scale, 0, top), (x * scale, 0, top + lift * volts(x))], 'w faint')
        m.line([(x * scale, 0, top + lift * volts(x)) for x in range(0, 401, 5)], 'w curve')
        middle = max(back, 0) + (front - max(back, 0)) / 2
        a, b = middle - 40, middle + 40
        m.arrow((a * scale, 0, top + 0.12), (b * scale, 0, top + 0.12), 'w')
        m.arrow((b * scale, face, -0.06), (a * scale, face, -0.06), 'w')
        for x in (front - length * 0.75, front - length * 0.45, front - length * 0.15):
            if x > 5:
                m.arrow((x * scale, face, h - 0.06), (x * scale, face, 0.08), 'w thin')
    return m


def lines_3d():
    """Cutaway models of the four lines, one per frame."""
    m = Model('Four transmission lines, cut away', 900, 400, azimuth=-28, elevation=24)
    m.frame('coax')                             # jacket, braided shield, dielectric and centre conductor
    m.cylinder(0, 3.2, 0, 0, 1.3, 'jacket')
    m.cylinder(3.2, 4.1, 0, 0, 1.08, 'braid')
    m.cylinder(4.1, 5.1, 0, 0, 1.0, 'foam')
    m.cylinder(5.1, 6.2, 0, 0, 0.3, 'metal')
    m.label((1.6, 0, 1.3), 'jacket', 0, -26)
    m.label((3.65, 0, 1.08), 'shield, the return', 10, -40, 'start')
    m.label((4.6, -0.6, -0.7), 'dielectric', 0, 40)
    m.label((5.9, 0, 0.3), 'centre conductor', 20, -30, 'start')
    m.frame('twin lead')                        # two insulated wires joined by a web, bared at the end
    m.cylinder(0, 5.0, 1.0, 0, 0.35, 'jacket')
    m.box(0, -0.66, -0.08, 5.0, 0.66, 0.08, 'jacket')
    m.cylinder(0, 5.0, -1.0, 0, 0.35, 'jacket')
    m.cylinder(5.0, 6.2, 1.0, 0, 0.14, 'metal')
    m.cylinder(5.0, 6.2, -1.0, 0, 0.14, 'metal')
    m.label((2.4, 0, 0.08), 'web holds the spacing', 0, -44)
    m.label((6.1, -1.0, 0.14), 'two equal conductors', 16, 12, 'start')
    m.frame('microstrip')                       # a trace on a board over a plane
    m.box(0, -1.6, -0.12, 6.2, 1.6, 0, 'metal')
    m.box(0, -1.6, 0, 6.2, 1.6, 1.0, 'board')
    m.box(0, -0.55, 1.0, 6.2, 0.55, 1.1, 'metal')
    m.label((3.0, 0, 1.1), 'trace', 0, -34)
    m.label((6.2, -1.6, 0.5), 'board', 12, 6, 'start')
    m.label((6.2, -1.6, -0.06), 'plane, the return', 12, 22, 'start')
    m.frame('stripline')                        # the trace buried between two planes, upper layers cut back
    m.box(0, -1.6, -0.12, 6.2, 1.6, 0, 'metal')
    m.box(0, -1.6, 0, 6.2, 1.6, 0.9, 'board')
    m.box(3.6, -0.45, 0.9, 6.2, 0.45, 0.98, 'metal')  # only where it shows: parts must not overlap
    m.box(0, -1.6, 0.9, 3.6, 1.6, 1.8, 'board')
    m.box(0, -1.6, 1.8, 2.6, 1.6, 1.92, 'metal')
    m.label((5.4, 0, 0.98), 'trace, inside the board', 14, -40, 'start')
    m.label((0.6, -1.0, 1.92), 'upper plane', -6, -40)
    m.label((6.2, -1.6, -0.06), 'lower plane', 12, 22, 'start')
    return m


def _voltage_phasor(distance, reflection):
    incident = cmath.exp(2j * math.pi * distance)
    ratio = 1 + reflection * cmath.exp(-4j * math.pi * distance)
    return complex(fma(incident.real, ratio.real, -incident.imag * ratio.imag),
                   fma(incident.real, ratio.imag, incident.imag * ratio.real))


def standing_3d():
    """The voltage along the line at ten instants through one cycle, stacked in depth, for four loads."""
    m = Model('Voltage along a line through one cycle, for four loads', 900, 400, azimuth=-8, elevation=28)
    length, depth, gain, slices = 9.0, 4.4, 0.62, 10
    floor = -2.1 * gain
    for (g, _), label in zip(STANDING_CASES, ('matched, Γ = 0', '2Z₀ load, Γ = 1/3', 'short, Γ = −1', 'open, Γ = +1')):
        m.frame(label)
        voltages = [_voltage_phasor(i / 64, g) for i in range(65)]
        for n in range(slices):
            y, wt = depth * n / slices, 2 * math.pi * n / slices
            phase = cmath.exp(1j * wt)
            m.line([(0, y, 0), (length, y, 0)], 'w faint')
            m.line([(length * i / 64, y, gain * fma(v.real, phase.real, -v.imag * phase.imag))
                    for i, v in enumerate(voltages)], 'w curve' if n == 0 else 'w')
    m.shared()
    m.line([(0, -0.25, floor), (length, -0.25, floor)], 'w thin')
    for k in range(5):
        x = length * k / 4
        m.line([(x, -0.25, floor), (x, -0.45, floor)], 'w thin')
        m.label((x, -0.7, floor), f'{k / 4:g}')
    m.label((length + 0.4, -0.25, floor), 'd / λ, load at 0', 0, 0, 'start')
    m.arrow((-0.3, 0, floor), (-0.3, depth + 0.4, floor))
    m.label((-0.5, depth + 0.4, floor), 'time, one cycle', 0, 0, 'end')
    return m


def line_voltage(waves, x, t, rise=0.15):
    """Voltage at x (0 at the source, 1 at the load) and time t (in line delays), from the lattice waves."""
    total = 0.0
    for j, amplitude in enumerate(waves):
        arrival = j + (x if j % 2 == 0 else 1 - x)
        total += amplitude * min(max((t - arrival) / rise, 0.0), 1.0)
    return total


def lattice_3d():
    """The voltage along the whole line at eight instants, each with a wavefront halfway along, stacked in time."""
    waves, _, _ = lattice(3.3, 10.0, Z0, 1e9, 6)
    m = Model('Voltage along an open-ended line over time, in three dimensions', 900, 380, azimuth=-10, elevation=28)
    length, gain, spacing = 8.0, 0.2, 1.15
    for n, t in enumerate(k + 0.5 for k in range(8)):
        y = spacing * n
        m.line([(0, y, 0), (length, y, 0)], 'w faint')
        m.line([(length * i / 80, y, gain * line_voltage(waves, i / 80, t, 0.04)) for i in range(81)], 'w curve')
        m.label((-0.35, y, 0), f'{t:g} ns', 0, 0, 'end')
    m.arrow((-1.9, 0, 0), (-1.9, spacing * 7.6, 0))
    m.label((-2.0, spacing * 7.6, 0), 'time', 0, -8, 'end')
    for x, words in ((0, 'source'), (length, 'load')):
        m.label((x, -0.6, 0), words)
    for volts in (3.3, 5.5):
        m.line([(length, spacing * 7, gain * volts), (length + 0.5, spacing * 7, gain * volts)], 'w thin')
        m.label((length + 0.6, spacing * 7, gain * volts), f'{volts} V', 0, 0, 'start')
    return m


# The chapter.

from tlines_figs import C0, Z0, microstrip, lattice, ramp_reflection, edge_figure, ladder, sections_figure, standing, stubs, quarter_wave, lattice_figure, ends_figure, terminations_figure, losses_figure, tdr_figure, fields_figure, STANDING_CASES


def sections():
    e_eff, z_nominal = microstrip(0.389e-3, 0.2e-3, 4.3)
    _, z_wide = microstrip(0.389e-3 * 1.1, 0.2e-3, 4.3)
    _, z_narrow = microstrip(0.389e-3 * 0.9, 0.2e-3, 4.3)
    _, z_thick = microstrip(0.389e-3, 0.2e-3 * 1.1, 4.3)
    waves, loads, _ = lattice(3.3, 10.0, Z0, 1e9, 4)
    field_view, z_grid, e_grid, z_formula = fields_figure()
    vswr_rows = []
    for vswr in (1.1, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0):
        g = (vswr - 1) / (vswr + 1)
        vswr_rows.append([f'{vswr:g}', f'{g:.3f}', f'{-20 * math.log10(g):.1f} dB', f'{100 * g * g:.1f}%',
                          f'{-10 * math.log10(1 - g * g):.2f} dB'])
    dip_fast = ramp_reflection(50, 100, -1, 100)
    dip_slow = ramp_reflection(50, 500, -1, 500)
    out = [
        ('when', 'When a wire becomes a line', [
            p('Nothing travels faster than light: about 300 mm per nanosecond in vacuum, and slower in the '
              'insulation around a conductor, by the square root of its relative permittivity. Every circuit-board '
              'trace therefore has a delay per unit length:'),
            eq(r'v = \frac{c}{\sqrt{\varepsilon_{eff}}} \qquad t_d^{\prime} = \frac{\sqrt{\varepsilon_{eff}}}{c}',
               'Signal speed', 'about 3.3 ps/mm in air, 5.8 ps/mm on an outer layer of FR-4, 6.9 ps/mm inside it'),
            p('An inner-layer trace (stripline) is wrapped entirely in laminate, $\\varepsilon_r \\approx 4.3$ for '
              'FR-4. An outer-layer trace (microstrip) has part of its field in the air above, so its effective '
              'permittivity is lower, around 3, and it is always faster than an inner trace of the same length.'),
            p('What matters is not the clock frequency but how fast the edges are. The spectrum of a digital edge '
              'falls at 20 dB per decade up to a knee and much faster beyond it; the circuit\'s behaviour near the '
              'knee decides what it does to the edge, and above the knee it hardly matters. Two widely used '
              'estimates:'),
            eq(r'F_{knee} = \frac{0.5}{t_r} \qquad \mathrm{BW} \approx \frac{0.35}{t_r}', 'Knee frequency and bandwidth',
               'with $t_r$ the 10–90% rise time; the 0.35 comes from a single RC pole'),
            p('An edge with rise time $t_r$ occupies a length of line while it travels: the edge length. A circuit '
              'much smaller than that is lumped, meaning every point on it sees the same voltage at once and '
              'Kirchhoff\'s laws hold as usual. A longer one is distributed, and must be treated as a transmission '
              'line:'),
            eq(r'\ell_{edge} = \frac{t_r}{t_d^{\prime}} \qquad \text{lumped if } \ell < \frac{\ell_{edge}}{6}',
               'Lumped or distributed'),
            views('edge', [('Graph', edge_figure()), ('On the board, 3D', edge_board())],
                  'A 1 ns edge on an outer-layer trace is 173 mm long. Any trace much shorter than that, below '
                  'about 29 mm, charges and discharges as one node; any longer trace holds a visible slope of '
                  'voltage along its length. The 3D view shows the same moment on the board: current flows only '
                  'where the voltage is changing, out along the trace and back in the plane right underneath, and '
                  'the loop closes through the board as displacement current at the edge.'),
            p('Other rules give nearly the same answer. In inches and nanoseconds, a line longer than the rise '
              'time needs a termination to prevent excessive ringing: about 25 mm per nanosecond of rise time. '
              'For sine waves the test uses the wavelength $\\lambda = v/f$ instead: lines longer than about a '
              'tenth of a wavelength need transmission-line treatment.'),
            p('A transmission line is two conductors, never one. The signal current goes out on one and returns '
              'on the other, as a loop that travels with the edge. For a trace, the return conductor is the '
              'plane underneath, and the return current flows in the plane directly below the trace. So think '
              '"return path", not "ground". Anything that interrupts the return path, such as a slot in the '
              'plane or a change of reference plane, raises the impedance the signal sees and creates noise. '
              'Large current loops also radiate, which is why wiring should be pressed close to its plane '
              'rather than bundled above it.'),
            p('Distributed circuits always ring unless they are terminated. Lumped circuits can ring too, if '
              'their quality factor is high: a long point-to-point wire has a lot of inductance, and driving a '
              'heavy capacitive load through it makes a resonant circuit.'),
            code_set('edge'),
        ]),
        ('model', 'The line as a ladder', [
            p('Cut a uniform line into short pieces $\\Delta z$ long. Each piece has series inductance '
              '$L\\,\\Delta z$ from the magnetic field around the current loop and series resistance '
              '$R\\,\\Delta z$ from the conductors, plus shunt capacitance $C\\,\\Delta z$ between the conductors '
              'and shunt conductance $G\\,\\Delta z$ through the imperfect insulation. $R$, $L$, $G$ and $C$ are '
              'per unit length and the same all along a uniform line.'),
            fig(ladder(), 'Each piece is a small low-pass section. Letting the pieces shrink to nothing gives the '
                'exact line.'),
            p('Kirchhoff\'s voltage and current laws on one piece, with $\\Delta z \\to 0$, give the '
              'telegrapher equations:'),
            eq(r'\frac{\partial v}{\partial z} = -R\,i - L \frac{\partial i}{\partial t} \qquad '
               r'\frac{\partial i}{\partial z} = -G\,v - C \frac{\partial v}{\partial t}', 'Telegrapher equations'),
            p('For a sine wave of angular frequency $\\omega$, the solutions are two waves, one travelling each '
              'way, $V(z) = V^+ e^{-\\gamma z} + V^- e^{\\gamma z}$, with the current in each wave equal to its '
              'voltage divided by the characteristic impedance $Z_0$:'),
            eq(r'\gamma = \alpha + j\beta = \sqrt{(R + j\omega L)(G + j\omega C)} \qquad '
               r'Z_0 = \sqrt{\frac{R + j\omega L}{G + j\omega C}}', 'Propagation constant and characteristic impedance'),
            p('$\\alpha$ is the attenuation in nepers per metre and $\\beta$ the phase constant in radians per '
              'metre. $Z_0$ is not a resistance an ohmmeter can measure: it is the ratio of voltage to current '
              'in one travelling wave. With no losses ($R = G = 0$), which is close to true for circuit-board '
              'traces above a few megahertz, everything follows from $L$ and $C$:'),
            eq(r'Z_0 = \sqrt{\frac{L}{C}} \qquad v = \frac{1}{\sqrt{LC}} \qquad \beta = \omega\sqrt{LC} = '
               r'\frac{2\pi}{\lambda} \qquad t_d = \ell\sqrt{LC}', 'Lossless line'),
            p('The same relations turned round give the line constants from two easy measurements, the delay '
              'per length $t_d^{\\prime}$ and the impedance:'),
            eq(r'L = Z_0\,t_d^{\prime} \qquad C = \frac{t_d^{\prime}}{Z_0}', 'Line constants from Z0 and delay'),
            p('Why a step sees a resistance: as the edge advances by $v\\,dt$ it must charge $C\\,v\\,dt$ of new '
              'line to the step voltage $V$, which takes a steady current $I = CvV$. The instantaneous impedance '
              'is therefore $V/I = 1/(Cv) = \\sqrt{L/C}$. The input of a long line looks resistive, not '
              'capacitive. A driver sees $Z_0$ for the whole round trip $2t_d$, whatever is connected at the far '
              'end, and only after the first reflection returns does the far end make a difference. $Z_0$ does '
              'not depend on the length of the line.'),
            p('A uniform line is an exact circuit element of its own, valid at any length and any rise time; '
              'simulators such as SPICE have one. A chain of $n$ LC sections only approximates it, up to a '
              'bandwidth that grows with $n$. For an accurate waveform, use at least 3.5 sections along the '
              'length of the edge, that is $n \\ge 3.5\\,t_d/t_r$.'),
            p('With losses, the waves shrink and different frequencies travel at slightly different speeds, which '
              'smears edges. A line is distortionless only if its losses are balanced:'),
            eq(r'\frac{R}{L} = \frac{G}{C} \;\Rightarrow\; \alpha = \sqrt{RG} \qquad \beta = \omega\sqrt{LC}',
               'Distortionless line', 'attenuation and speed independent of frequency; real lines rarely meet it'),
            p('For lines whose fields are purely transverse (TEM), the four constants follow from the cross-section, '
              'with $\\mu$ the permeability, $\\varepsilon = \\varepsilon^{\\prime} - j\\varepsilon^{\\prime\\prime}$ '
              'the permittivity and $R_s$ the surface resistance of the conductors (see Losses):'),
            table(['Line', '$L$', '$C$', '$R$', '$G$'],
                  ['Coax, radii $a < b$', '$\\frac{\\mu}{2\\pi}\\ln\\frac{b}{a}$',
                   '$\\frac{2\\pi\\varepsilon^{\\prime}}{\\ln(b/a)}$',
                   '$\\frac{R_s}{2\\pi}\\left(\\frac{1}{a} + \\frac{1}{b}\\right)$',
                   '$\\frac{2\\pi\\omega\\varepsilon^{\\prime\\prime}}{\\ln(b/a)}$'],
                  ['Two wires, radius $a$, centres $D$ apart', '$\\frac{\\mu}{\\pi}\\cosh^{-1}\\frac{D}{2a}$',
                   '$\\frac{\\pi\\varepsilon^{\\prime}}{\\cosh^{-1}(D/2a)}$', '$\\frac{R_s}{\\pi a}$',
                   '$\\frac{\\pi\\omega\\varepsilon^{\\prime\\prime}}{\\cosh^{-1}(D/2a)}$'],
                  ['Parallel plates, width $w$, gap $d$', '$\\frac{\\mu d}{w}$',
                   '$\\frac{\\varepsilon^{\\prime} w}{d}$', '$\\frac{2R_s}{w}$',
                   '$\\frac{\\omega\\varepsilon^{\\prime\\prime} w}{d}$'], wide=True),
        ]),
        ('geometry', 'Impedance from shape', [
            p('More capacitance per length lowers $Z_0$: a wider trace, a thinner dielectric or a higher '
              'permittivity. The speed depends only on the material the field passes through. Four shapes cover '
              'most lines:'),
            views('lines', [('3D', lines_3d()), ('Cross-section', sections_figure()), ('Fields', field_view)],
                  f'Three views of the same four lines. Shaded: insulation. In the field view, solid lines are the '
                  f'electric field, drawn at equal steps of flux so that closer lines mean a stronger field, and '
                  f'dashed lines the magnetic field. Coax and twin lead are exact solutions; microstrip and '
                  f'stripline were solved on a grid when this page was built. The solved microstrip ($w = 2h$ on '
                  f'FR-4) comes out at {z_grid:.1f} Ω against {z_formula:.1f} Ω from the formula below, with '
                  f'$\\varepsilon_{{eff}}$ = {e_grid:.2f}: most of its field is inside the board, but some is in the '
                  f'air above it, which is why the effective permittivity lies between 1 and $\\varepsilon_r$.'),
            eq(r'Z_0 = \frac{\eta_0}{2\pi\sqrt{\varepsilon_r}} \ln\frac{D}{d} \approx '
               r'\frac{60}{\sqrt{\varepsilon_r}} \ln\frac{D}{d}', 'Coax impedance',
               '$D$ inside diameter of the shield, $d$ diameter of the centre conductor'),
            eq(r'Z_0 = \frac{\eta_0}{\pi\sqrt{\varepsilon_r}} \cosh^{-1}\frac{D}{d} \approx '
               r'\frac{120}{\sqrt{\varepsilon_r}} \ln\frac{2D}{d}', 'Twin-lead impedance',
               '$D$ between centres, $d$ wire diameter; the approximation holds for $D \\gg d$'),
            p('Microstrip has no exact closed form, but the Hammerstad and Wheeler formulas are within about 1% '
              'for a thin strip of width $w$ on a substrate of thickness $h$:'),
            eq(r'\varepsilon_{eff} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\,'
               r'\frac{1}{\sqrt{1 + 12h/w}}', 'Microstrip effective permittivity'),
            eq(r'Z_0 = \begin{cases} \dfrac{60}{\sqrt{\varepsilon_{eff}}} \ln\left(\dfrac{8h}{w} + '
               r'\dfrac{w}{4h}\right) & w/h \le 1 \\ \dfrac{120\pi}{\sqrt{\varepsilon_{eff}}\left[w/h + 1.393 + '
               r'0.667\ln(w/h + 1.444)\right]} & w/h \ge 1 \end{cases}', 'Microstrip impedance'),
            p('The simpler IPC-2141 approximation includes the copper thickness $t$, but is only good to about '
              '10%, and should not be used where better accuracy is needed:'),
            eq(r'Z_0 \approx \frac{87}{\sqrt{\varepsilon_r + 1.41}} \ln\frac{5.98\,h}{0.8\,w + t}',
               'IPC-2141 microstrip'),
            p('A thin strip centred between two planes $b$ apart, the stripline, is a true TEM line, so its speed '
              'is set by $\\varepsilon_r$ alone:'),
            eq(r'Z_0 = \frac{30\pi}{\sqrt{\varepsilon_r}} \frac{b}{W_e + 0.441\,b} \qquad '
               r'\frac{W_e}{b} = \frac{w}{b} - \max\left(0,\ 0.35 - \frac{w}{b}\right)^2', 'Stripline impedance'),
            p(f'Because $Z_0$ depends on the logarithm of the dimensions, large manufacturing variations make '
              f'small changes in impedance, and the ratio $w/h$ matters most. For the 50 Ω microstrip in the code '
              f'below, a trace 10% wider gives {z_wide:.1f} Ω, 10% narrower {z_narrow:.1f} Ω, and a dielectric '
              f'10% thicker {z_thick:.1f} Ω. On a log–log plot the slope of $Z_0$ against a dimension is its '
              f'sensitivity to that dimension.'),
            p('Smaller effects: going from very thin to 2-ounce copper raises the capacitance by only about 3%; '
              'a solder-mask coating as thick as the trace is wide can raise it by as much as 20%. A 2D field '
              'solver, once checked against a measurement, gets within 1%. At low frequency, current spreads '
              'through the whole conductor, its internal inductance raises $Z_0$, and the impedance falls by '
              'several ohms between about 1 and 50 MHz; above roughly 50 MHz it is constant, and that '
              'high-frequency value is the one used for signal integrity.'),
            p('A controlled-impedance board is one whose fabricator adjusts trace widths so that every critical '
              'trace has the specified $Z_0$, typically to ±10%. It is the foundation of good signal integrity. '
              'Standard impedances:'),
            table(['Impedance', 'Where'],
                  ['50 Ω', 'RF coax and test equipment; most single-ended circuit-board traces. In air-filled coax, '
                   'power handling peaks near 30 Ω and loss is lowest near 77 Ω; 50 Ω is the compromise'],
                  ['75 Ω', 'video and cable-television coax, chosen for low loss'],
                  ['100 Ω differential', 'Ethernet twisted pair, LVDS, HDMI and most board pairs'],
                  ['90 Ω differential', 'USB'],
                  ['85 Ω differential', 'PCI Express'],
                  ['120 Ω', 'CAN and RS-485 twisted pair'],
                  ['300 Ω', 'twin-lead antenna feeder'],
                  ['377 Ω', 'free space, $\\eta_0 = \\sqrt{\\mu_0/\\varepsilon_0}$']),
            code_set('geometry'),
            p(f'The program designs a 50 Ω microstrip on 0.2 mm of FR-4 and checks it both ways. The IPC formula '
              f'disagrees by about 10%, as expected. The line constants it prints, '
              f'{e_eff:.2f} for $\\varepsilon_{{eff}}$ and about 120 pF and 300 nH per metre, are typical of '
              f'any 50 Ω trace on FR-4.'),
        ]),
        ('reflections', 'Reflections', [
            p('Wherever the impedance a travelling signal sees changes, part of it reflects. The reason is two '
              'conditions at the boundary: the voltage on both sides is the same (it is one node) and so is the '
              'current (it has nowhere else to go). The arriving wave has $V/I = Z_1$, but the region ahead '
              'demands $V/I = Z_2$. A reflected wave, launched back the way the signal came, makes both '
              'conditions hold:'),
            eq(r'\Gamma = \frac{Z_2 - Z_1}{Z_2 + Z_1} \qquad \tau = 1 + \Gamma = \frac{2Z_2}{Z_2 + Z_1}',
               'Reflection and transmission coefficients', '$\\Gamma$: reflected voltage over incident; '
               '$\\tau$: transmitted voltage over incident'),
            ul('An open end, $Z_2 \\to \\infty$: $\\Gamma = +1$. The voltage at the end doubles; the current is zero.',
               'A short, $Z_2 = 0$: $\\Gamma = -1$. The voltage at the end stays zero; the current doubles.',
               'A matched load, $Z_2 = Z_1$: $\\Gamma = 0$. Everything is absorbed, as if the line went on forever.',
               'Into a higher impedance the reflection is positive; into a lower one, negative.'),
            p('$\\tau$ can exceed 1 without breaking energy conservation: the transmitted power is '
              '$\\tau^2 Z_1/Z_2$ of the incident power, and the reflected power $\\Gamma^2$; they add to 1. '
              'At a junction between two lines, the loss of the forward signal is the insertion loss, '
              '$-20\\log_{10}|\\tau|$ dB.'),
            p('For a small mismatch the reflection is half the fractional impedance change:'),
            eq(r'\Gamma \approx \frac{\Delta Z}{2 Z_0}', 'Small mismatch',
               'a 10% impedance step reflects about 5%'),
            p('So keeping impedance variations within 10% keeps reflection noise under 5%. Turned round: to find '
              'the mismatch allowed by a reflection budget, double the budget. A termination resistor and a '
              'line each have a tolerance; add the two and divide by 2 for the worst-case reflection. The line is '
              'usually the less certain, typically ±10%, so 1% resistors are the norm.'),
        ]),
        ('standing', 'Standing waves, VSWR and return loss', [
            p('With a steady sine wave on the line, the incident and reflected waves add. At a distance $d$ back '
              'from a load with reflection coefficient $\\Gamma_L$:'),
            eq(r'V(d) = V^+ e^{j\beta d}\left(1 + \Gamma_L e^{-2j\beta d}\right) \qquad '
               r'\Gamma(d) = \Gamma_L e^{-2j\beta d}', 'Voltage along a line'),
            p('The two waves drift in and out of step along the line, so the amplitude swings between '
              '$|V^+|(1 + |\\Gamma|)$ and $|V^+|(1 - |\\Gamma|)$. Maxima and minima alternate every quarter '
              'wavelength and repeat every half wavelength. Their ratio is the voltage standing-wave ratio:'),
            eq(r'\mathrm{VSWR} = \frac{V_{max}}{V_{min}} = \frac{1 + |\Gamma|}{1 - |\Gamma|} \qquad '
               r'|\Gamma| = \frac{\mathrm{VSWR} - 1}{\mathrm{VSWR} + 1}', 'VSWR'),
            views('standing', [('Envelope', standing()), ('Over one cycle, 3D', standing_3d())],
                  'A matched line has the same amplitude everywhere. A short or open has true zeros a quarter '
                  'wavelength apart from its maxima: an infinite VSWR. A partial mismatch lies between. The 3D view '
                  'stacks the voltage along the line at ten instants through one cycle: on a matched line the '
                  'wave visibly travels; with a short or open it only swings up and down in place, a standing wave, '
                  'and the envelope is the outline of that surface.'),
            p('Instruments state the same thing in decibels. Return loss is how far below the incident wave the '
              'reflection is, so bigger is better; mismatch loss is how much less power reaches the load than '
              'with a perfect match:'),
            eq(r'\mathrm{RL} = -20\log_{10}|\Gamma|\ \mathrm{dB} \qquad '
               r'\mathrm{ML} = -10\log_{10}\left(1 - |\Gamma|^2\right)\ \mathrm{dB}', 'Return loss and mismatch loss',
               'a network analyser shows $|S_{11}|$ in dB, which is $-\\mathrm{RL}$'),
            table(['VSWR', '$|\\Gamma|$', 'Return loss', 'Power reflected', 'Mismatch loss'], *vswr_rows),
            p('The standing wave also locates the load\'s reflection. The VSWR gives $|\\Gamma_L|$; the distance '
              '$d_{min}$ from the load to the first voltage minimum gives its angle, because the reflected wave '
              'is exactly opposite the incident one there:'),
            eq(r'\theta_\Gamma = 2\beta d_{min} - \pi', 'Reflection angle from a minimum'),
            code_set('reflect'),
        ]),
        ('input', 'Input impedance', [
            p('A length $\\ell$ of line between you and a load changes what you see. Looking into a lossless line '
              'of impedance $Z_0$ ending in $Z_L$:'),
            eq(r'Z_{in} = Z_0 \frac{Z_L + jZ_0 \tan\beta\ell}{Z_0 + jZ_L \tan\beta\ell} = '
               r'Z_0 \frac{1 + \Gamma_L e^{-2j\beta\ell}}{1 - \Gamma_L e^{-2j\beta\ell}}',
               'Input impedance of a lossless line'),
            p('Some lengths are special:'),
            ul('A short-circuited stub, $Z_{in} = jZ_0\\tan\\beta\\ell$: an inductor below a quarter wavelength, '
               'an open circuit at exactly $\\lambda/4$, a capacitor between $\\lambda/4$ and $\\lambda/2$.',
               'An open-circuited stub, $Z_{in} = -jZ_0\\cot\\beta\\ell$: a capacitor below $\\lambda/4$, a short '
               'at $\\lambda/4$.',
               'Half a wavelength repeats the load exactly, $Z_{in} = Z_L$, at that one frequency.',
               'A quarter wavelength inverts it, $Z_{in} = Z_0^2/Z_L$: a short becomes an open, a small resistance '
               'a large one.',
               'An electrically short piece, $\\beta\\ell \\ll 1$, is a lumped part: shorted, it is an inductance '
               '$L\\ell$; open, a capacitance $C\\ell$. Lines built from such pieces make filters.'),
            eq(r'Z_{short} = jZ_0\tan\beta\ell \qquad Z_{open} = -jZ_0\cot\beta\ell \qquad '
               r'Z_{\lambda/4} = \frac{Z_0^2}{Z_L}', 'Stubs and quarter-wave lines'),
            fig(stubs(), 'A stub can be any reactance, positive or negative, by choosing its length; that is how '
                'microwave circuits make inductors and capacitors from copper alone.'),
            p('With losses, the tangent becomes a hyperbolic tangent of the complex propagation constant:'),
            eq(r'Z_{in} = Z_0 \frac{Z_L + Z_0 \tanh\gamma\ell}{Z_0 + Z_L \tanh\gamma\ell}',
               'Input impedance of a lossy line'),
            p('A long, lossy line looks like $Z_0$ whatever its load, because the reflection is attenuated '
              'twice before it returns. The Smith chart does all of this graphically.'),
        ]),
        ('quarter-wave', 'The quarter-wave transformer', [
            p('Inverting impedances makes a matching network out of one piece of line. A quarter-wave section '
              'of impedance $Z_1$ makes a resistive load $R_L$ look like $Z_1^2/R_L$, which equals $Z_0$ when:'),
            eq(r'Z_1 = \sqrt{Z_0 R_L}', 'Quarter-wave transformer'),
            p('There are two ways to see why it works. As impedance: the section inverts $R_L$ to exactly '
              '$Z_0$. As reflections: the step from $Z_0$ to $Z_1$ and the step from $Z_1$ to $R_L$ reflect '
              'equal amounts, and the second reflection travels an extra half wavelength there and back, so it '
              'arrives opposite the first. Adding up every multiple bounce inside the section gives exactly '
              'zero.'),
            p('A complex load must first be made real: add a length of line that turns it to a real '
              'impedance, or a stub that cancels its reactance. The match is perfect at one frequency only. '
              'For a largest acceptable reflection $\\Gamma_m$, the fractional bandwidth of a TEM '
              'transformer is:'),
            eq(r'\frac{\Delta f}{f_0} = 2 - \frac{4}{\pi} \arccos\left[\frac{\Gamma_m}{\sqrt{1 - \Gamma_m^2}}\,'
               r'\frac{2\sqrt{Z_0 R_L}}{|R_L - Z_0|}\right]', 'Quarter-wave bandwidth'),
            fig(quarter_wave(), 'The larger the impedance ratio, the narrower the match. Several sections with '
                'smaller steps, binomial or Chebyshev, widen it.'),
            code_set('input'),
        ]),
        ('power', 'Source, line and load', [
            p('A generator $V_g$ with internal impedance $Z_g$ drives a line ending in $Z_L$. The line turns '
              '$Z_L$ into $Z_{in}$ at its input, so the generator sees a plain voltage divider, and on a lossless '
              'line all the power that enters reaches the load:'),
            eq(r'V_{in} = V_g \frac{Z_{in}}{Z_{in} + Z_g} \qquad '
               r'P_L = \frac{1}{2}|V_g|^2 \frac{\mathrm{Re}(Z_{in})}{|Z_{in} + Z_g|^2}', 'Power delivered through a line'),
            ul('Load matched to the line, $Z_L = Z_0$: no reflection on the line, $Z_{in} = Z_0$; the generator '
               'may still be mismatched to it.',
               'Generator matched to the loaded line, $Z_{in} = Z_g$: the generator is happy, but standing waves '
               'may remain on the line.',
               'Conjugate match, $Z_{in} = Z_g^*$: the most power the generator can deliver, '
               '$|V_g|^2/(8R_g)$. Even then the line may carry standing waves, and half the power is lost '
               'inside the generator, so it is not the most efficient arrangement.'),
            p('Digital design has a different aim: not the most power, but no reflections, so that each edge '
              'arrives once. That means matching at least one end of the line to $Z_0$.'),
        ]),
        ('losses', 'Losses', [
            p('Resistance $R$ and leakage $G$ make a wave shrink as $e^{-\\alpha z}$. When the losses are small '
              'compared with the reactances, as on almost every useful line:'),
            eq(r'\alpha \approx \frac{1}{2}\left(\frac{R}{Z_0} + G Z_0\right) \qquad Z_0 \approx \sqrt{\frac{L}{C}} '
               r'\qquad \beta \approx \omega\sqrt{LC}', 'Low-loss line',
               '$\\alpha$ in nepers per metre; one neper is 8.686 dB'),
            p('Conductor loss comes from the skin effect: at high frequency, current crowds into a thin layer at '
              'the surface of a conductor, the skin depth, so the resistance rises as $\\sqrt{f}$:'),
            eq(r'\delta = \frac{1}{\sqrt{\pi f \mu_0 \sigma}} \qquad R_s = \frac{1}{\sigma\delta} = '
               r'\sqrt{\frac{\pi f \mu_0}{\sigma}}', 'Skin depth',
               'copper: 66 µm at 1 MHz, 2.1 µm at 1 GHz; $R_s$ is the resistance of one square of surface'),
            p('For 1-ounce copper (35 µm thick), the resistance starts to rise above about 20 MHz. Signal and '
              'return currents also crowd towards each other, the proximity effect, which adds a little more. '
              'For a microstrip of width $w$, a rough estimate of the conductor loss is:'),
            eq(r'\alpha_c \approx \frac{R_s}{Z_0\,w}', 'Microstrip conductor loss',
               'nepers per metre; counts the strip and its return path. Estimates that count only the strip '
               'give half'),
            p('Dielectric loss comes from the insulation\'s loss tangent, $\\tan\\delta$, also called the '
              'dissipation factor $D_f$, which makes $G = \\omega C \\tan\\delta$. For a line entirely in the '
              'dielectric, and for a microstrip whose field is partly in lossless air:'),
            eq(r'\alpha_d = \frac{\pi f \sqrt{\varepsilon_r}}{c}\tan\delta \qquad '
               r'\alpha_d = \frac{k_0\,\varepsilon_r(\varepsilon_{eff} - 1)\tan\delta}'
               r'{2\sqrt{\varepsilon_{eff}}\,(\varepsilon_r - 1)}', 'Dielectric loss',
               '$k_0 = 2\\pi f/c$; the second form includes the microstrip\'s filling factor'),
            p('Quick estimates in circuit-board units: dielectric loss is about $2.3\\,f\\,D_f\\sqrt{D_k}$ dB '
              'per inch with $f$ in GHz, and conductor loss about $36\\sqrt{f}/(w Z_0)$ dB per inch with $w$ in '
              'mils, counting the strip only.'),
            fig(losses_figure(), 'Conductor loss grows as $\\sqrt{f}$ and dielectric loss as $f$, so dielectric '
                'loss always wins in the end. For traces around 0.2 mm wide on FR-4 the two are equal near 1 GHz.'),
            p('So below about 1 GHz the skin effect dominates and the attenuation in decibels rises as '
              '$\\sqrt{f}$; above it, dielectric loss dominates and the laminate\'s dissipation factor is what '
              'counts. FR-4, with $D_f \\approx 0.02$, is the lossiest common board material; low-loss laminates '
              'reach 0.002 to 0.005. Losses hardly change $Z_0$ or the speed above a few megahertz.'),
            p('What losses do to signals: high frequencies fade more than low ones, so edges slow as they travel. '
              'On FR-4 the rise time grows by roughly 10 ps per inch, about 0.4 ps per millimetre, so after 250 mm '
              'it is around 100 ps. Slow edges make each bit\'s level depend on the bits before it, '
              'intersymbol interference, which closes the eye of a fast serial link. Via stubs add to it; '
              'removing a via\'s unused stub makes the via almost disappear. The cures are a better laminate, '
              'shorter and wider traces, equalization in the receiver (a filter that cuts low frequencies to '
              'match the faded high ones, or boosts the high ones with gain) and pre-emphasis in the transmitter '
              '(extra high frequencies at the start, so that they arrive in balance). A model with $R$ rising as '
              '$\\sqrt{f}$ and $G$ as $f$ predicts all of this accurately.'),
            p('Two general methods compute attenuation for any line. The perturbation method takes the fields '
              'of the lossless line, works out the power $P_\\ell$ lost per unit length in its conductors and '
              'dielectric, and divides by twice the power $P_0$ it carries. Wheeler\'s incremental inductance '
              'rule gets conductor loss from how much $Z_0$ would change if every conductor wall receded by '
              '$dl$, half a skin depth:'),
            eq(r'\alpha = \frac{P_\ell}{2P_0} \qquad \alpha_c = \frac{R_s}{2 Z_0 \eta} \frac{dZ_0}{dl}',
               'Perturbation method and incremental inductance rule',
               '$\\eta$ is the wave impedance of the dielectric'),
            code_set('loss'),
        ]),
        ('transients', 'Steps on a line', [
            p('When a driver switches, the line in front of it looks like $Z_0$, so the step launched onto it '
              'comes from a divider of the driver\'s output resistance and the line:'),
            eq(r'V_{launch} = V_S \frac{Z_0}{R_S + Z_0}', 'Launched voltage'),
            p('The step reaches the far end after $t_d$ and reflects with $\\Gamma_L$. The reflection returns to '
              'the driver at $2t_d$ and reflects again, with the source\'s own coefficient, and so on. The voltage '
              'anywhere is the sum of every wave that has passed so far. However long it takes, the line '
              'settles to the plain DC divider, as if it were not there:'),
            eq(r'\Gamma_S = \frac{R_S - Z_0}{R_S + Z_0} \qquad V_\infty = V_S \frac{R_L}{R_S + R_L}',
               'Source reflection and final value'),
            views('lattice', [('Bounce diagram', lattice_figure()), ('Along the line, 3D', lattice_3d())],
                  f'Time runs down the bounce diagram. A 3.3 V step through 10 Ω launches '
                f'{waves[0]:.2f} V; the open end doubles it to {loads[0]:.2f} V; the driver, below $Z_0$, '
                f'reflects it negatively, and the far end rings around 3.3 V, settling a little more each round '
                f'trip. The 3D view shows the whole line at eight moments, each with a wave halfway along it: '
                f'the step crosses, doubles at the open end, comes back, and is reflected again, smaller each time.'),
            p('Overshoot and ringing appear only when the round-trip delay exceeds the rise time. On a shorter '
              'line the reflections overlap the edge itself and merely round it off. A low-impedance CMOS driver '
              'into an open-ended line is the classic case: overshoot close to double, then undershoot. The '
              'undershoot eats into the noise margin and can cause false triggering; the overshoot forces '
              'current through the input protection diodes.'),
            fig(ends_figure(), 'The same 10 Ω driver and 50 Ω line, 1 ns long. A series resistor or a load '
                'resistor stops the ringing; the waveforms are those printed by the program below.'),
            code_set('bounce'),
            p('A time-domain reflectometer (TDR) uses the same physics to measure a line. It sends a fast step '
              'and records what comes back: each reflection reveals the impedance at a place on the line, and its '
              'delay tells you where, at half the round-trip time:'),
            eq(r'Z = Z_0 \frac{1 + \rho}{1 - \rho} \qquad x = \frac{v\,t}{2}', 'TDR',
               '$\\rho$ the reflected voltage over the incident, $t$ the round-trip time'),
            p('For anything more than one or two bounces, simulate: SPICE\'s ideal transmission-line element '
              'handles any number of reflections, and so does the Verilog version of the program above, which '
              'lets the simulator\'s event queue do the bouncing.'),
        ]),
        ('terminations', 'Terminations', [
            p('There are three ways to stop the reflections: absorb them at the far end (end termination), '
              'absorb the returning one at the source (series termination), or keep the line shorter than the '
              'edge.'),
            fig(terminations_figure(), 'D is the driver and R the receiver. Each termination matches one end of '
                'the line to $Z_0$. In the series case $R_T = Z_0 - R_{out}$: the line impedance less the '
                'driver\'s own output resistance.'),
            ul('<strong>Series (source) termination.</strong> A resistor at the driver brings the total to $Z_0$; '
               'subtract the driver\'s own output resistance from $Z_0$ to choose it. Only half the voltage is '
               'launched; the open receiver doubles it to full swing, and the reflection is absorbed when it '
               'returns to the source. Once the line has settled no current flows, so it costs little power at '
               'low repetition rates, and it is the most common choice for point-to-point links. Do not hang '
               'receivers along the way: points in the middle sit at half voltage until the reflection passes. '
               'Into a capacitive load its edge is slower, with time constant $Z_0 C$, and its residual '
               'reflections are usually smaller.',
               '<strong>End (parallel) termination.</strong> A resistor equal to $Z_0$ at the far end absorbs the '
               'wave on arrival, and the full swing arrives in one trip, so receivers can be daisy-chained along '
               'the line. Into a capacitive load its edge is twice as fast as series termination\'s, time '
               'constant $Z_0 C/2$. But it draws $V/Z_0$ whenever the line is high, more than most TTL or CMOS '
               'outputs can supply.',
               '<strong>Thevenin (split) termination.</strong> A pull-up $R_1$ and pull-down $R_2$ whose parallel '
               'value is $Z_0$ and whose divider sets a mid-level voltage. It halves the drive current, but '
               'current flows through it all the time, and while driven one resistor or the other has the full '
               'swing across it: $\\Delta V^2/(2Z_0)$.',
               '<strong>Termination to a supply.</strong> One resistor $Z_0$ to a termination rail at mid-swing, '
               'as memory buses do. It dissipates $\\Delta V^2/(4Z_0)$ but needs a rail that can both source and '
               'sink current.',
               '<strong>RC (AC) termination.</strong> $Z_0$ in series with a capacitor whose time constant is '
               'very long compared with the clock period, so the capacitor sits at the signal\'s average. For '
               'DC-balanced data, half the time high and half low, it costs $\\Delta V^2/(4Z_0)$, half the '
               'Thevenin pair, and no current flows at rest. If the line stays in one state too long, the '
               'capacitor charges and the next transition needs double the current. A deliberately small '
               'capacitor (a short time constant) damps reflections and keeps edges monotonic, which suits '
               'clocks and interrupt lines, without meeting full logic levels at once.',
               '<strong>Differential pairs.</strong> One resistor across the pair, equal to the differential '
               'impedance (typically 100 Ω), or two resistors of $Z_0$ to a shared capacitor, which is then '
               'always at the right voltage.',
               '<strong>Diode clamps.</strong> Schottky diodes to the rails clip overshoot and undershoot and '
               'draw no static power, but they do nothing for ringing inside the rails.',
               '<strong>Both ends.</strong> Terminating source and load halves the received swing but squares '
               'the effective reflection, since anything reflected must bounce off both ends; tolerances relax '
               'a great deal. Microwave circuits do it routinely; digital ones only with receivers sensitive '
               'enough for the smaller signal.'),
            p('Networks with branches have no single far end. A series terminator at every driver is well '
              'defined, cheap in power and shortens settling. End terminators at every receiver work well in a '
              'star, with a separate wire from each circuit to one central point, but take a lot of drive '
              'power. A shunt terminator in the middle only lowers an impedance that is already too low there: '
              'middle terminations improve the step response only by attenuating the signal. Series resistors '
              'at every junction damp reflections quickly, at the cost of halving the signal at each junction.'),
            p('Choosing the resistors: specify both tolerance and power rating, and work out the worst-case '
              'dissipation without assuming a 50% duty cycle. A resistor\'s own inductance causes reflections, '
              'so use small surface-mount parts with short connections; where they sit on the board also '
              'affects crosstalk between neighbouring signals.'),
            table(['Termination', 'Value', 'Static power', 'Receivers along the line', 'Notes'],
                  ['Series', '$Z_0 - R_{out}$', 'none', 'no: half-voltage step mid-line', 'most common, point to '
                   'point'],
                  ['End', '$Z_0$ to ground or a rail', 'high', 'yes', 'needs a strong driver'],
                  ['Thevenin', '$R_1 \\parallel R_2 = Z_0$', 'always some', 'yes', 'no extra rail needed'],
                  ['RC', '$Z_0$ and $C$, $RC \\gg$ clock period', 'none for balanced data', 'yes',
                   'data must be DC-balanced'],
                  ['Diode', 'Schottky clamps', 'none', 'yes', 'limits overshoot only'], wide=True),
            code_set('terminate'),
        ]),
        ('discontinuities', 'Discontinuities, stubs and loads', [
            p('Every change in the impedance a signal sees reflects some of it: connectors, vias, branches, '
              'packages, test pads, a narrowed trace. The aim is to keep the impedance constant along the '
              'whole path, which is why designers prefer controlled impedance, daisy chains over branches, and '
              'point-to-point links. Rules of thumb for what can be ignored, in mixed units because that is '
              'how they are easiest to remember:'),
            ul('A short uniform discontinuity, such as a trace narrowed to pass between pins, probably does no '
               'harm if its length in inches is less than the rise time in nanoseconds (about 25 mm per ns). '
               'Electrically short, a narrow section acts as an inductor and a wide one as a capacitor.',
               'A short stub, a branch off the line, likewise: shorter in inches than the rise time in '
               'nanoseconds.',
               'A capacitive load at the far end, such as a receiver\'s input, causes no ringing of its own but '
               'delays the edge: it charges with time constant $Z_0 C$, a 10–90% rise of $2.2\\,Z_0 C$.',
               'A capacitor partway along the line, such as a via, pad or test point, reflects a negative dip '
               'with time constant $Z_0 C/2$. It causes too much noise if its capacitance in picofarads exceeds '
               'four times the rise time in nanoseconds. It also delays the signal by about $Z_0 C/2$: 25 ps for '
               'every picofarad on a 50 Ω line.',
               'A corner adds only about 2 fF per mil of trace width (0.08 fF per µm): negligible below many '
               'gigahertz.',
               'Many equal loads spread along a line, as on a memory bus, lower its effective impedance and slow '
               'it down.',
               'A series inductance, such as a connector pin or a bond wire, reflects a positive bump with '
               'time constant $L/(2Z_0)$. It is acceptable if its inductance in nanohenries is below ten times '
               'the rise time in nanoseconds. Adding a little capacitance on each side turns it into a short '
               'section of line with impedance $\\sqrt{L/C}$, nearly invisible; vias can be engineered this way.'),
            eq(r'\tau_C = \frac{Z_0 C}{2} \qquad \tau_L = \frac{L}{2 Z_0} \qquad '
               r'Z_{loaded} = \frac{Z_0}{\sqrt{1 + C_L/(C^{\prime} s)}}', 'Discontinuities',
               '$C_L$ each load, $s$ their spacing, $C^{\\prime}$ the line\'s capacitance per length; the delay '
               'grows by the same square root'),
            fig(tdr_figure(), f'The reflection from a small capacitor depends on the edge: with a 100 ps edge, '
                f'2 pF dips {abs(dip_fast) * 100:.0f}%; with a 500 ps edge, only {abs(dip_slow) * 100:.0f}%, '
                f'which is where the four-times rule draws the line. A series inductor bumps upwards instead.'),
            code_set('discontinuity'),
        ]),
    ]
    out.append(sources(out, SOURCES, (
        f'{POZAR}: ch. 2, "Transmission line theory" (pp. 48–95); ch. 3 for coax, stripline and microstrip; '
        'ch. 5 for matching.',
        f'{BOGATIN}: ch. 7–9 (pp. 209–404), transmission lines, reflections and lossy lines.',
        f'{JOHNSON}: ch. 1 (fundamentals), ch. 4 (transmission lines) and ch. 6 (terminations).',
        f'{LUDWIG}: ch. 2, "Transmission line analysis".',
        f'{AOE}: appendix H, transmission lines, pp. 1116–1128.')))
    return out
