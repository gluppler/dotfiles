import math

from books import AOE, BOGATIN, JOHNSON, LUDWIG, OTT, POZAR, sources
from draw import Figure, arrow, flow, line, num, path, rect, sampled, sweep, text, wire
from page import eq, fig, p, table


def box(f, x, y, w, h, label):
    rect(f, x, y, w, h)
    text(f, x + w / 2, y + h / 2 + 4, label, 'middle', 't s')

NAME = '22-rf-and-em'
TITLE = 'RF building blocks, signal integrity and electromagnetism'
LEDE = ('Practical electromagnetism for boards and radios: Maxwell return paths, skin effect, dBm link budgets, '
        'Friis noise cascade, S-parameters, high-speed rise-time bandwidth, crosstalk, differential pairs, '
        'decoupling PDNs, and ground bounce.')

SOURCES = (
    ('em', (f'{POZAR} ch. 1 (pp. 1–47)', f'{OTT} ch. 2–3')),
    ('si', (f'{JOHNSON} ch. 1, 4, 6', f'{BOGATIN} ch. 2, 7, 10, 11', f'{AOE} pp. 858–870')),
    ('rf', (f'{POZAR} ch. 4, 10, 12, 14', f'{LUDWIG} ch. 4, 8, 9, 10')),
)


def return_diagram():
    f = Figure(560, 180, 'High-speed return current hugs directly beneath the signal trace')
    rect(f, 40, 35, 480, 14)
    flow(f, [(50, 42), (510, 42)], period=1.4)
    text(f, 280, 25, 'signal trace (+I forward)', 'middle', 't s')
    rect(f, 40, 95, 480, 22)
    flow(f, [(50, 106), (510, 106)], period=1.4, reverse=True)
    text(f, 280, 138, 'continuous ground plane (-I returns directly underneath)', 'middle', 't s')
    box(f, 40, 148, 480, 22, 'Minimize loop area A: induced V = -dPhi/dt drops and crosstalk falls')
    return f


def wave_diagram():
    f = Figure(560, 175, 'Propagating TEM wave carrying energy flux S = E x H along +z')
    line(f, 40, 88, 520, 88, 'w thin faint')
    text(f, 526, 92, '+z', 'start', 't s')
    pts = [(40 + k * 4.5, 88 - 44 * math.sin(2 * math.pi * k / 32)) for k in range(100)]
    path(f, 'M ' + ' L '.join(f'{num(x)} {num(y)}' for x, y in pts), 'w curve')
    for k in range(0, 96, 8):
        xk, yk = pts[k]
        if abs(yk - 88) > 8:
            arrow(f, xk, 88, xk, yk, 'w thin', 5)
    sweep(f, 'wavefront', 40, 500, 36, 140, 4.0)
    text(f, 280, 158, 'Wavefront sweeps right: orthogonal E(z) and H(z) transport S = E x H', 'middle', 't s')
    return f


def rf_chain_diagram():
    f = Figure(560, 150, 'Receiver RF front-end: LNA dominates cascaded noise figure')
    box(f, 30, 50, 90, 40, 'Antenna')
    wire(f, (120, 70), (160, 70))
    box(f, 160, 50, 100, 40, 'LNA G1, F1')
    wire(f, (260, 70), (300, 70))
    box(f, 300, 50, 100, 40, 'Mixer F2')
    wire(f, (400, 70), (440, 70))
    box(f, 440, 50, 90, 40, 'IF / ADC')
    flow(f, [(120, 70), (160, 70)], period=1.2)
    flow(f, [(260, 70), (300, 70)], period=1.2)
    flow(f, [(400, 70), (440, 70)], period=1.2)
    text(f, 280, 115, 'High G1 suppresses mixer noise F2 in Friis formula', 'middle', 't s')
    return f


def sections():
    out = [
        ('em', 'Maxwell equations in board layout and skin depth', [
            fig(return_diagram(), 'At frequencies above ~100 kHz return current takes the path of lowest inductance, not lowest DC resistance.'),
            fig(wave_diagram(), 'Energy propagates alongside traces as guided E and H fields carrying Poynting flux S = E x H.'),
            p('Faraday’s law ($\\nabla \\times \\mathbf{E} = -\\partial \\mathbf{B}/\\partial t$) explains ground bounce and '
              'inductive crosstalk: any slot in a reference plane forces return current to detour, expanding loop area $A$ '
              'and raising radiated emissions.'),
            eq('\\mathbf{S} = \\mathbf{E} \\times \\mathbf{H}',
               'Poynting vector',
               'Instantaneous electromagnetic power flux density perpendicular to E and H.'),
            p('<strong>Worked example:</strong> In free space ($\\eta_0 = 377\\,\\Omega$), an electric field peak of '
              '$E_0 = 10\\,\\mathrm{V/m}$ pairs with $H_0 = E_0 / \\eta_0 = 26.5\\,\\mathrm{mA/m}$, yielding peak flux '
              '$S_0 = 0.265\\,\\mathrm{W/m^2}$ (average $0.133\\,\\mathrm{W/m^2}$). '
              '<strong>Try:</strong> Show why a continuous ground plane keeps E and H tightly bound beneath the trace.'),
            eq('\\delta = \\sqrt{\\frac{2}{\\omega \\mu \\sigma}}',
               'Skin depth',
               'Current crowds near the copper surface as frequency rises.'),
            p('<strong>Worked example:</strong> In copper at $100\\,\\mathrm{MHz}$, $\\delta \\approx 6.6\\,\\mu\\mathrm{m}$. '
              'At $2.4\\,\\mathrm{GHz}$, $\\delta \\approx 1.35\\,\\mu\\mathrm{m}$ — thinner than standard PCB surface roughness, '
              'increasing conductor attenuation. <strong>Try:</strong> Verify how $\\delta$ scales by $1/\\sqrt{f}$ from $10\\,\\mathrm{MHz}$ ($20.9\\,\\mu\\mathrm{m}$) to $1\\,\\mathrm{GHz}$ ($2.09\\,\\mu\\mathrm{m}$).'),
            table(['Frequency', 'Copper skin depth', 'Design implication'],
                  ['10 MHz', '20.9 um', 'Comparable to 1 oz (35 um) copper foil'],
                  ['100 MHz', '6.61 um', 'Return current hugs trace footprint'],
                  ['1 GHz', '2.09 um', 'ENIG nickel layer loss starts to matter'],
                  ['2.4 GHz', '1.35 um', 'Copper surface roughness raises insertion loss']),
        ]),
        ('si', 'High-speed signal integrity and ground bounce', [
            p('Digital edge rate, not clock rate, sets required bandwidth and transmission-line behaviour.'),
            eq('f_{knee} \\approx \\frac{0.5}{t_r}',
               'Knee frequency',
               'Effective bandwidth of a step edge with 10%–90% rise time $t_r$.'),
            p('<strong>Worked example:</strong> A $t_r = 0.5\\,\\mathrm{ns}$ CMOS edge carries energy up to $1.0\\,\\mathrm{GHz}$. '
              '<strong>Try:</strong> Find $f_{knee}$ for a $1\\,\\mathrm{ns}$ SPI clock edge.'),
            eq('V_{gb} = L_{gnd} \\frac{di}{dt}',
               'Ground bounce',
               'Induced voltage from simultaneous switching across shared package/via inductance.'),
            p('<strong>Worked example:</strong> Four drivers switching $50\\,\\mathrm{mA/ns}$ across $2\\,\\mathrm{nH}$ induce $0.4\\,\\mathrm{V}$. '
              '<strong>Try:</strong> Explain why short wide vias to a solid ground plane minimize $L_{gnd}$.'),
            table(['SI impairment', 'Root cause', 'Fix'],
                  ['Ringing / overshoot', 'Unterminated $Z_0$ mismatch', 'Series source resistor $R_s = Z_0 - Z_{drv}$'],
                  ['Crosstalk (NEXT/FEXT)', 'Mutual $C_m$ and $L_m$ between traces', '3W spacing rule + solid reference plane'],
                  ['PDN droop', 'High via/capacitor loop inductance', 'Low-ESL ceramics close to power pins + plane pair']),
        ]),
        ('rf', 'RF link budgets, S-parameters, and Friis noise cascade', [
            fig(rf_chain_diagram(), 'Place a low-noise, high-gain LNA before lossy filters and mixers.'),
            eq('P_{\\mathrm{dBm}} = 10\\log_{10}\\!\\left(\\frac{P}{1\\,\\mathrm{mW}}\\right)',
               'Power in dBm',
               'Logarithmic power referenced to $1\\,\\mathrm{mW}$ ($0\\,\\mathrm{dBm} = 1\\,\\mathrm{mW}$).'),
            p('<strong>Worked example:</strong> $100\\,\\mathrm{mW}$ equals $+20\\,\\mathrm{dBm}$. '
              '<strong>Try:</strong> Convert $-30\\,\\mathrm{dBm}$ to milliwatts.'),
            eq('F_{tot} = F_1 + \\frac{F_2 - 1}{G_1} + \\frac{F_3 - 1}{G_1 G_2}',
               'Friis noise factor',
               'Cascaded noise factor of linear RF stages.'),
            p('<strong>Worked example:</strong> With $F_1 = 1.5$, $G_1 = 20$, and mixer $F_2 = 6$, $F_{tot} = 1.75$. '
              '<strong>Try:</strong> Convert $F_{tot}$ to noise figure $\\mathrm{NF} = 10\\log_{10}(F_{tot})$ in dB.'),
            eq('P_r = P_t + G_t + G_r - 20\\log_{10}\\!\\left(\\frac{4\\pi d}{\\lambda}\\right)',
               'Friis path-loss budget',
               'Free-space received power in dBm.'),
            p('<strong>Worked example:</strong> At $2.4\\,\\mathrm{GHz}$ and $d = 10\\,\\mathrm{m}$, path loss is $60.0\\,\\mathrm{dB}$. '
              '<strong>Try:</strong> Compute $P_r$ for $P_t = 0\\,\\mathrm{dBm}$ and $0\\,\\mathrm{dBi}$ antennas.'),
        ]),
    ]
    books = [POZAR, BOGATIN, JOHNSON, OTT, LUDWIG, AOE]
    out.append(sources(out, SOURCES, books))
    return out
