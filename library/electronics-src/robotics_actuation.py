import math

from books import AOE, sources
from draw import Figure, arrow, circle, dot, flow, line, num, path, rect, sampled, sweep, text, wire
from page import eq, fig, p, table

MOHAN = '<em>Electric Drives: An Integrative Approach</em> (Mohan)'
SICILIANO = '<em>Robotics: Modelling, Planning and Control</em> (Siciliano et al.)'

NAME = '26-robotics-actuation-realtime'
TITLE = 'Robotics actuation, BLDC FOC and real-time systems'
LEDE = ('Three-phase inverters and PMSM/BLDC Field-Oriented Control (Clarke/Park, SVPWM), gearbox reflected inertia '
        'and thermal limits, CAN-FD/EtherCAT fieldbuses, Zephyr rate-monotonic scheduling, and hardware E-stop safety.')

SOURCES = (
    ('bldc', (f'{MOHAN} ch. 1–4', f'{AOE} pp. 180–196')),
    ('foc', (f'{MOHAN} ch. 9–11',)),
    ('sizing', (f'{SICILIANO} ch. 5', f'{MOHAN} ch. 6')),
    ('realtime', (f'{AOE} pp. 940–965',)),
)


def box(f, x, y, w, h, label):
    rect(f, x, y, w, h)
    text(f, x + w / 2, y + h / 2 + 4, label, 'middle', 't s')


def foc_diagram():
    f = Figure(560, 160, 'Field-Oriented Control transforms 3-phase currents ia, ib into decoupled d-q PI loops')
    box(f, 20, 50, 90, 42, 'id*, iq* PI')
    wire(f, (110, 71), (150, 71))
    box(f, 150, 50, 95, 42, 'Inv Park')
    wire(f, (245, 71), (285, 71))
    box(f, 285, 50, 95, 42, 'SVPWM Inv')
    wire(f, (380, 71), (420, 71))
    box(f, 420, 50, 110, 42, 'PMSM + Enc')
    flow(f, [(110, 71), (150, 71)], period=1.2)
    flow(f, [(245, 71), (285, 71)], period=1.2)
    flow(f, [(380, 71), (420, 71)], period=1.2)
    line(f, 475, 92, 475, 130)
    line(f, 475, 130, 65, 130)
    arrow(f, 65, 130, 65, 92)
    flow(f, [(475, 92), (475, 130), (65, 130), (65, 92)], period=1.5)
    text(f, 270, 144, 'Clarke + Park feedback (theta_e, ia, ib)', 'middle', 't s')
    return f


def stator_flux_diagram():
    f = Figure(560, 185, 'Rotating stator flux vector synchronized with balanced 3-phase currents ia, ib, ic')
    cx, cy, r = 105, 92, 54
    circle(f, cx, cy, r, 'w thin faint')
    line(f, cx - r - 8, cy, cx + r + 8, cy, 'w thin faint')
    line(f, cx, cy - r - 8, cx, cy + r + 8, 'w thin faint')
    spin = sampled(
        f, 'fluxSpin',
        lambda t: f'transform:rotate({num(-360 * t / 4.0)}deg)',
        4.0, samples=48, base='transform:rotate(0deg)',
    )
    f.add(f'<g class="{spin}" style="transform-origin:{num(cx)}px {num(cy)}px">')
    arrow(f, cx, cy, cx + r - 3, cy, 'w bold', 7)
    dot(f, cx + r, cy, 4)
    f.add('</g>')
    text(f, cx, 168, 'alpha-beta stator vector', 'middle', 't s')
    x0, y0, span = 215, 92, 310
    line(f, x0, y0, x0 + span, y0, 'w thin faint')
    for shift, cls in ((0.0, 'w curve'), (2 * math.pi / 3, 'w thin dash'), (4 * math.pi / 3, 'w thin faint')):
        pts = [(x0 + k * span / 48.0, y0 - 46 * math.sin(2 * math.pi * k / 48.0 - shift)) for k in range(49)]
        path(f, 'M ' + ' L '.join(f'{num(x)} {num(y)}' for x, y in pts), cls)
    sweep(f, 'phaseSweep', x0, x0 + span, 36, 148, 4.0)
    text(f, x0 + span / 2, 168, 'Balanced 3-phase currents ia, ib, ic over one electrical cycle', 'middle', 't s')
    return f


def safety_diagram():
    f = Figure(540, 150, 'Deterministic 1 kHz MCU/RTOS control loop paired with hardware STO E-stop path')
    box(f, 25, 45, 115, 42, 'CAN-FD / EtherCAT')
    wire(f, (140, 66), (180, 66))
    box(f, 180, 45, 125, 42, 'RTOS 1 kHz Loop')
    wire(f, (305, 66), (345, 66))
    box(f, 345, 45, 160, 42, 'Gate Driver + STO Pin')
    arrow(f, 425, 118, 425, 87)
    text(f, 425, 134, 'Hardwired E-Stop cuts gate power (no SW dependency)', 'middle', 't s')
    return f


def sections():
    out = [
        ('bldc', 'Three-phase inverters and PMSM fundamentals', [
            p('Brushless DC and permanent-magnet synchronous motors (PMSM) replace mechanical commutators with a '
              'three-phase MOSFET bridge driven by complementary PWM with hardware dead-time to prevent shoot-through.'),
            eq('\\tau = K_t i_q,\\qquad e = K_e \\omega_m',
               'Motor torque and back-EMF',
               'Electromagnetic torque scales with quadrature current and back-EMF scales with speed.'),
            p('<strong>Worked example:</strong> A gimbal/actuator PMSM with $K_t = 0.095\\,\\mathrm{N\\cdot m/A}$ '
              '($K_e \\approx 0.095\\,\\mathrm{V\\cdot s/rad}$) running at $\\omega_m = 100\\,\\mathrm{rad/s}$ and '
              '$i_q = 6.0\\,\\mathrm{A}$ outputs $\\tau = 0.57\\,\\mathrm{N\\cdot m}$ ($57\\,\\mathrm{W}$ shaft power) '
              'against $9.5\\,\\mathrm{V}$ back-EMF. <strong>Try:</strong> Compute minimum DC bus voltage if $R_\\phi = 0.25\\,\\Omega$.'),
        ]),
        ('foc', 'Field-Oriented Control (Clarke and Park transforms)', [
            fig(foc_diagram(), 'Rotating d-q frame turns sinusoidal AC phase currents into DC quantities for zero-lag PI control.'),
            fig(stator_flux_diagram(), 'Balanced 3-phase currents generate a constant-magnitude rotating stator flux vector in alpha-beta coordinates.'),
            p('Clarke projection maps balanced three-phase currents ($i_a + i_b + i_c = 0$) to stationary orthogonal '
              '$(\\alpha, \\beta)$ axes; Park rotation aligns with rotor electrical angle $\\theta_e = p\\theta_m$.'),
            eq('\\begin{bmatrix}i_d\\\\ i_q\\end{bmatrix} = \\begin{bmatrix}\\cos\\theta_e & \\sin\\theta_e\\\\ -\\sin\\theta_e & \\cos\\theta_e\\end{bmatrix} \\begin{bmatrix}i_\\alpha\\\\ i_\\beta\\end{bmatrix}',
               'Park rotating-frame transform',
               'Decouples flux-producing current (d) from torque-producing current (q).'),
            p('<strong>Worked example:</strong> For a surface-mounted PMSM, holding $i_d^* = 0$ achieves Maximum Torque '
              'Per Ampere (MTPA), minimizing $I^2 R$ winding heat. Space-Vector PWM (SVPWM) utilizes $15.5\\%$ higher '
              'line-to-line voltage than pure sinusoidal PWM ($V_{LL,max} = V_{dc}/\\sqrt{2}$ vs $0.612\\,V_{dc}$). '
              '<strong>Try:</strong> Why must current-loop bandwidth ($1–3\\,\\mathrm{kHz}$) stay at least $5–10\\times$ slower than PWM frequency ($20–40\\,\\mathrm{kHz}$)?'),
        ]),
        ('sizing', 'Gear ratios, reflected inertia, and thermal limits', [
            p('A transmission of ratio $N$ multiplies torque by $\\eta N$ while scaling load inertia back to the motor '
              'shaft by $1/N^2$.'),
            eq('J_{eq} = J_m + \\frac{J_L}{N^2}',
               'Reflected inertia',
               'Optimal acceleration matching occurs when reflected load inertia approaches motor rotor inertia.'),
            p('<strong>Worked example:</strong> A load of $J_L = 0.04\\,\\mathrm{kg\\cdot m^2}$ driven through a '
              '$N = 10$ planetary gearbox reflects as $0.04 / 100 = 4.0 \\times 10^{-4}\\,\\mathrm{kg\\cdot m^2}$. '
              '<strong>Try:</strong> Compute winding copper loss $P_{cu} = \\frac{3}{2} i_q^2 R_\\phi$ at $10\\,\\mathrm{A}$ and $R_\\phi = 0.12\\,\\Omega$.'),
        ]),
        ('realtime', 'Fieldbuses, deterministic RTOS loops, and E-stop safety', [
            fig(safety_diagram(), 'Safe Torque Off (STO) hardware interlocks isolate actuator power independently of software faults.'),
            eq('U = \\sum_{i=1}^n \\frac{C_i}{T_i} \\le n\\left(2^{1/n} - 1\\right)',
               'Rate-Monotonic Schedulability Bound',
               'Liu-Layland utilization bound guaranteeing hard real-time deadlines for n periodic tasks.'),
            p('<strong>Worked example:</strong> Three periodic tasks ($n=3$) have bound $3(2^{1/3}-1) = 77.98\\%$. '
              'A $20\\,\\mathrm{kHz}$ FOC ISR ($8\\,\\mu\\mathrm{s} \\Rightarrow 16\\%$), $1\\,\\mathrm{kHz}$ trajectory loop '
              '($180\\,\\mu\\mathrm{s} \\Rightarrow 18\\%$), and $200\\,\\mathrm{Hz}$ CAN-FD telemetry ($400\\,\\mu\\mathrm{s} \\Rightarrow 8\\%$) '
              'total $42\\% < 77.98\\%$, guaranteeing schedulability. <strong>Try:</strong> Explain why E-stop must cut gate-drive Safe Torque Off (STO) in hardware rather than sending a CAN frame.'),
            table(['Bus / Mechanism', 'Cycle / Bitrate', 'Determinism', 'Primary Robotics Use'],
                  ['CAN-FD', '1 Mbps arb / 5–8 Mbps data', 'Priority arbitration', 'Actuator nodes, BMS, IMUs'],
                  ['EtherCAT', '100 Mbps, &lt;1 us jitter', 'Distributed Clocks', 'Multi-axis industrial/humanoid arms'],
                  ['SPI + DMA', '10–40 MHz', 'Hardware timer trigger', '14–16 bit magnetic encoders'],
                  ['Hardware STO + WDT', 'Sub-microsecond', 'Fail-safe relay / gate disable', 'SIL-2 / PL-d emergency stop']),
        ]),
    ]
    books = [MOHAN, SICILIANO, AOE]
    out.append(sources(out, SOURCES, books))
    return out
