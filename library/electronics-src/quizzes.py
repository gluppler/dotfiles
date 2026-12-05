from page import exam, p, quiz_choice, quiz_num
import quizzes_parts


def build_chapters():
    chapters = {
        '02-dc': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt (hints, worked answers, and verdicts stay hidden until you finish).'),
                exam(
                    'exam-dc',
                    'DC Circuits Timed Check',
                    10,
                    quiz_num(
                        'dc-q1',
                        'A voltage divider has $V_{in} = 12\\,\\mathrm{V}$, $R_1 = 2\\,\\mathrm{k\\Omega}$, and $R_2 = 4\\,\\mathrm{k\\Omega}$. What is the unloaded output voltage $V_{out}$?',
                        'Vin * R2 / (R1 + R2)',
                        {'Vin': 12.0, 'R1': 2000.0, 'R2': 4000.0},
                        unit='V',
                        hint='Use $V_{out} = V_{in} \\frac{R_2}{R_1 + R_2}$.',
                        solution='$V_{out} = 12 \\times \\frac{4\\,\\mathrm{k\\Omega}}{2\\,\\mathrm{k\\Omega} + 4\\,\\mathrm{k\\Omega}} = 8\\,\\mathrm{V}$.',
                    ),
                    quiz_num(
                        'dc-q2',
                        'What is the equivalent resistance of $6\\,\\mathrm{k\\Omega}$ in parallel with $3\\,\\mathrm{k\\Omega}$?',
                        'par(R1, R2)',
                        {'R1': 6000.0, 'R2': 3000.0},
                        unit='Ω',
                        hint='Compute $\\frac{R_1 R_2}{R_1 + R_2}$.',
                        solution='$R_p = \\frac{6 \\times 3}{6 + 3}\\,\\mathrm{k\\Omega} = 2\\,\\mathrm{k\\Omega}$.',
                    ),
                    quiz_choice(
                        'dc-q3',
                        'Which statement about superposition in linear DC circuits is true?',
                        [
                            'It applies to branch currents, node voltages, and power alike.',
                            'It applies to branch currents and node voltages, but not power.',
                            'It requires every resistor to have the same value.',
                        ],
                        [1],
                        why={'0': 'Power is quadratic ($v i$ or $i^2 R$), not linear.'},
                        hint='Think about whether $p = v^2 / R$ is linear in $v$.',
                        solution='Superposition holds for linear responses (voltages and currents), not power.',
                    ),
                ),
            ],
        ),
        '03-ac': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-ac',
                    'AC Circuits Timed Check',
                    10,
                    quiz_num(
                        'ac-q1',
                        'An RC low-pass filter uses $R = 10\\,\\mathrm{k\\Omega}$ and $C = 10\\,\\mathrm{nF}$. What is its $-3\\,\\mathrm{dB}$ cutoff frequency $f_c$?',
                        '1 / (2 * pi * R * C)',
                        {'R': 10000.0, 'C': 10e-9},
                        unit='Hz',
                        hint='Use $f_c = \\frac{1}{2\\pi R C}$.',
                        solution='$f_c = \\frac{1}{2\\pi (10\\,\\mathrm{k\\Omega})(10\\,\\mathrm{nF})} \\approx 1.59\\,\\mathrm{kHz}$.',
                    ),
                    quiz_num(
                        'ac-q2',
                        'What is the peak voltage $V_p$ of a $230\\,\\mathrm{V}$ RMS sine wave?',
                        'Vrms * sqrt(2)',
                        {'Vrms': 230.0},
                        unit='V',
                        hint='Multiply $V_{rms}$ by $\\sqrt{2}$.',
                        solution='$V_p = 230\\sqrt{2} \\approx 325.3\\,\\mathrm{V}$.',
                    ),
                    quiz_choice(
                        'ac-q3',
                        'In an ideal capacitor driven by a sinusoidal voltage, how does current relate to voltage in phase?',
                        [
                            'Current leads voltage by $90^\\circ$.',
                            'Current lags voltage by $90^\\circ$.',
                            'Current and voltage are in phase ($0^\\circ$).',
                        ],
                        [0],
                        why={'1': 'That describes an inductor, not a capacitor.'},
                        hint='Remember $i = C\\,dv/dt$: current peaks when voltage rises fastest.',
                        solution='Capacitor current leads capacitor voltage by $90^\\circ$.',
                    ),
                ),
            ],
        ),
        '04-semiconductors': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-semi',
                    'Semiconductors Timed Check',
                    10,
                    quiz_num(
                        'semi-q1',
                        'A $5\\,\\mathrm{V}$ source drives a silicon diode ($V_f \\approx 0.7\\,\\mathrm{V}$) in series with $R = 430\\,\\mathrm{\\Omega}$. What is the forward current?',
                        '(Vs - Vf) / R',
                        {'Vs': 5.0, 'Vf': 0.7, 'R': 430.0},
                        unit='A',
                        hint='Subtract $V_f$ from $V_s$, then divide by $R$.',
                        solution='$I = (5.0 - 0.7) / 430 = 10\\,\\mathrm{mA}$.',
                    ),
                    quiz_choice(
                        'semi-q2',
                        'When does an enhancement n-channel MOSFET enter saturation ($V_{GS} > V_{th}$)?',
                        [
                            'When $V_{DS} < V_{GS} - V_{th}$',
                            'When $V_{DS} \\ge V_{GS} - V_{th}$',
                            'Only when $V_{GS} = 0\\,\\mathrm{V}$',
                        ],
                        [1],
                        why={'0': 'That region is the linear (triode) region.'},
                        hint='Pinch-off at the drain occurs once $V_{GD} \\le V_{th}$.',
                        solution='Saturation occurs for $V_{GS} > V_{th}$ and $V_{DS} \\ge V_{GS} - V_{th}$.',
                    ),
                ),
            ],
        ),
        '05-opamps': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-opamps',
                    'Op-Amps Timed Check',
                    10,
                    quiz_num(
                        'op-q1',
                        'A non-inverting amplifier has $R_f = 90\\,\\mathrm{k\\Omega}$ and $R_g = 10\\,\\mathrm{k\\Omega}$. What is its closed-loop voltage gain $A_v$?',
                        '1 + Rf / Rg',
                        {'Rf': 90000.0, 'Rg': 10000.0},
                        unit='V/V',
                        hint='Use $A_v = 1 + R_f / R_g$.',
                        solution='$A_v = 1 + 90\\,\\mathrm{k\\Omega} / 10\\,\\mathrm{k\\Omega} = 10\\,\\mathrm{V/V}$.',
                    ),
                    quiz_num(
                        'op-q2',
                        'An op-amp with $1\\,\\mathrm{MHz}$ gain-bandwidth product is wired for a gain of $10$. What is its $-3\\,\\mathrm{dB}$ closed-loop bandwidth?',
                        'GBW / gain',
                        {'GBW': 1e6, 'gain': 10.0},
                        unit='Hz',
                        hint='Divide GBW by the noise/non-inverting gain.',
                        solution='$f_{-3\\mathrm{dB}} = 1\\,\\mathrm{MHz} / 10 = 100\\,\\mathrm{kHz}$.',
                    ),
                    quiz_choice(
                        'op-q3',
                        'Why is negative feedback used in linear op-amp stages?',
                        [
                            'It forces the output to rail at the supply limits.',
                            'It trades excess open-loop gain for accurate, stable closed-loop gain.',
                            'It eliminates the need for power supply decoupling.',
                        ],
                        [1],
                        hint='Think about what happens to $v_+ - v_-$ when open-loop gain is huge.',
                        solution='Negative feedback keeps $v_+ \\approx v_-$ and fixes gain by passive ratios.',
                    ),
                ),
            ],
        ),
        '06-digital': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-digital',
                    'Digital Logic Timed Check',
                    10,
                    quiz_num(
                        'dig-q1',
                        'A logic family guarantees $V_{OH,\\min} = 3.2\\,\\mathrm{V}$ and requires $V_{IH,\\min} = 2.0\\,\\mathrm{V}$. What is its high-level noise margin $N_{MH}$?',
                        'Voh - Vih',
                        {'Voh': 3.2, 'Vih': 2.0},
                        unit='V',
                        hint='Subtract $V_{IH,\\min}$ from $V_{OH,\\min}$.',
                        solution='$N_{MH} = 3.2\\,\\mathrm{V} - 2.0\\,\\mathrm{V} = 1.2\\,\\mathrm{V}$.',
                    ),
                    quiz_num(
                        'dig-q2',
                        'How many distinct output codes does a 12-bit ADC produce?',
                        '2**bits',
                        {'bits': 12.0},
                        unit='',
                        hint='Compute $2^{12}$.',
                        solution='$2^{12} = 4096$ codes.',
                    ),
                    quiz_choice(
                        'dig-q3',
                        'Which timing violation cannot be fixed simply by slowing down the clock frequency?',
                        [
                            'Setup time violation',
                            'Hold time violation',
                            'Maximum propagation delay violation',
                        ],
                        [1],
                        why={'0': 'Slowing the clock gives combinational logic more time before the next edge.'},
                        hint='Hold time depends on the same clock edge launching and capturing data.',
                        solution='Hold time violations occur around a single clock edge and are independent of clock period.',
                    ),
                ),
            ],
        ),
        '07-signals': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-signals',
                    'Signals & Sampling Timed Check',
                    10,
                    quiz_num(
                        'sig-q1',
                        'What is the theoretical minimum Nyquist sampling rate for a signal band-limited to $20\\,\\mathrm{kHz}$?',
                        '2 * fmax',
                        {'fmax': 20000.0},
                        unit='Hz',
                        hint='Sample strictly above $2 f_{max}$.',
                        solution='$f_s > 2 \\times 20\\,\\mathrm{kHz} = 40\\,\\mathrm{kHz}$.',
                    ),
                    quiz_num(
                        'sig-q2',
                        'Express a power ratio of $100$ in decibels.',
                        'db10(ratio)',
                        {'ratio': 100.0},
                        unit='dB',
                        hint='For power ratios, use $10 \\log_{10}(P_2 / P_1)$.',
                        solution='$10 \\log_{10}(100) = 20\\,\\mathrm{dB}$.',
                    ),
                ),
            ],
        ),
        '08-robotics': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-robotics',
                    'Control & Robotics Timed Check',
                    10,
                    quiz_num(
                        'rob-q1',
                        'A quadrature encoder produces $4000$ counts per revolution. At $80\\,\\mathrm{kHz}$ count rate, what is the shaft speed in $\\mathrm{rpm}$?',
                        'rate / cpr * 60',
                        {'rate': 80000.0, 'cpr': 4000.0},
                        unit='rpm',
                        hint='Divide counts/s by counts/rev to get rev/s, then multiply by $60$.',
                        solution='$(80000 / 4000) \\times 60 = 1200\\,\\mathrm{rpm}$.',
                    ),
                    quiz_choice(
                        'rob-q2',
                        'Why do practical PID controllers include integrator anti-windup?',
                        [
                            'To speed up derivative kick on setpoint steps',
                            'To prevent the integral state from accumulating huge error while the actuator is saturated',
                            'To replace the proportional term completely',
                        ],
                        [1],
                        hint='Think about what happens when the motor is already at 100% duty cycle.',
                        solution='Anti-windup stops integral accumulation during actuator saturation so recovery has minimal overshoot.',
                    ),
                ),
            ],
        ),
        '09-interfaces': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-interfaces',
                    'Buses & Interfaces Timed Check',
                    10,
                    quiz_num(
                        'if-q1',
                        'An $\\mathrm{I^2C}$ bus has $C_b = 100\\,\\mathrm{pF}$ total capacitance and requires rise time $t_r \\le 300\\,\\mathrm{ns}$ ($t_r \\approx 0.8473\\,R_p C_b$). What is the maximum pull-up resistance $R_p$?',
                        'tr / (0.8473 * Cb)',
                        {'tr': 300e-9, 'Cb': 100e-12},
                        unit='Ω',
                        hint='Solve $R_p = t_r / (0.8473\\,C_b)$.',
                        solution='$R_p \\approx 300\\,\\mathrm{ns} / (0.8473 \\times 100\\,\\mathrm{pF}) \\approx 3.54\\,\\mathrm{k\\Omega}$.',
                    ),
                    quiz_choice(
                        'if-q2',
                        'Why does $\\mathrm{I^2C}$ use open-drain drivers with pull-ups whereas SPI uses push-pull outputs?',
                        [
                            'Open-drain lets multiple devices share SDA/SCL safely without bus contention.',
                            'Push-pull cannot exceed 100 kHz.',
                            'Open-drain eliminates ground references.',
                        ],
                        [0],
                        hint='Consider multi-device clock stretching and bidirectional ACK on one wire.',
                        solution='Open-drain allows wired-AND signaling on shared bidirectional lines without shorting high to low.',
                    ),
                ),
            ],
        ),
        '10-pcb': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-pcb',
                    'PCB Layout Timed Check',
                    8,
                    quiz_choice(
                        'pcb-q1',
                        'For a fast digital signal on an outer microstrip layer over an unbroken ground plane, where does most of the return current flow?',
                        [
                            'Spread uniformly across the whole ground plane regardless of frequency',
                            'Directly underneath the signal trace on the adjacent reference plane',
                            'Through the nearest mounting hole',
                        ],
                        [1],
                        hint='High-frequency return current follows the path of lowest loop inductance.',
                        solution='At high frequencies, return current concentrates directly under the trace to minimize loop inductance.',
                    ),
                    quiz_choice(
                        'pcb-q2',
                        'What happens if a high-speed trace crosses a split in its adjacent reference plane?',
                        [
                            'Return current must detour around the split, enlarging the loop area, impedance discontinuity, and EMI.',
                            'Characteristic impedance drops to zero.',
                            'Trace DC resistance doubles.',
                        ],
                        [0],
                        hint='Follow the return path when the plane beneath the trace disappears.',
                        solution='Crossing a plane split forces a larger return loop, raising inductance, crosstalk, and radiated EMI.',
                    ),
                ),
            ],
        ),
        '13-transmission-lines': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-tlines',
                    'Transmission Lines Timed Check',
                    10,
                    quiz_num(
                        'tl-q1',
                        'A lossless transmission line has $L = 250\\,\\mathrm{nH/m}$ and $C = 100\\,\\mathrm{pF/m}$. What is its characteristic impedance $Z_0$?',
                        'sqrt(L / C)',
                        {'L': 250e-9, 'C': 100e-12},
                        unit='Ω',
                        hint='Use $Z_0 = \\sqrt{L / C}$.',
                        solution='$Z_0 = \\sqrt{250\\,\\mathrm{nH/m} / 100\\,\\mathrm{pF/m}} = 50\\,\\mathrm{\\Omega}$.',
                    ),
                    quiz_num(
                        'tl-q2',
                        'A $50\\,\\mathrm{\\Omega}$ line is terminated with $Z_L = 150\\,\\mathrm{\\Omega}$. What is the load reflection coefficient $\\Gamma$?',
                        '(ZL - Z0) / (ZL + Z0)',
                        {'ZL': 150.0, 'Z0': 50.0},
                        unit='',
                        hint='Use $\\Gamma = \\frac{Z_L - Z_0}{Z_L + Z_0}$.',
                        solution='$\\Gamma = (150 - 50) / (150 + 50) = 0.5$.',
                    ),
                ),
            ],
        ),
        '14-resistors': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-resistors',
                    'Resistors Timed Check',
                    8,
                    quiz_num(
                        'res-q1',
                        'How much power is dissipated in a $100\\,\\mathrm{\\Omega}$ resistor with $10\\,\\mathrm{V}$ across it?',
                        'V**2 / R',
                        {'V': 10.0, 'R': 100.0},
                        unit='W',
                        hint='Use $P = V^2 / R$.',
                        solution='$P = 10^2 / 100 = 1\\,\\mathrm{W}$.',
                    ),
                    quiz_num(
                        'res-q2',
                        'What is the equivalent resistance of two $10\\,\\mathrm{k\\Omega}$ resistors in parallel?',
                        'par(R1, R2)',
                        {'R1': 10000.0, 'R2': 10000.0},
                        unit='Ω',
                        hint='Two equal resistors in parallel halve the resistance.',
                        solution='$10\\,\\mathrm{k\\Omega} \\parallel 10\\,\\mathrm{k\\Omega} = 5\\,\\mathrm{k\\Omega}$.',
                    ),
                ),
            ],
        ),
        '15-capacitors': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-capacitors',
                    'Capacitors Timed Check',
                    8,
                    quiz_num(
                        'cap-q1',
                        'How much energy is stored in a $100\\,\\mathrm{\\mu F}$ capacitor charged to $12\\,\\mathrm{V}$?',
                        '0.5 * C * V**2',
                        {'C': 100e-6, 'V': 12.0},
                        unit='J',
                        hint='Use $E = \\frac{1}{2} C V^2$.',
                        solution='$E = 0.5 \\times 100\\,\\mathrm{\\mu F} \\times 12^2 = 7.2\\,\\mathrm{mJ}$.',
                    ),
                    quiz_choice(
                        'cap-q2',
                        'Why can a Class-2 (X5R/X7R) MLCC lose significant capacitance near its rated DC voltage?',
                        [
                            'Ferroelectric dielectric permittivity drops under strong DC electric fields.',
                            'The copper plates evaporate.',
                            'Series inductance cancels capacitance at DC.',
                        ],
                        [0],
                        hint='Compare Class-1 (C0G/NP0) vs Class-2 (BaTiO3) dielectrics.',
                        solution='Class-2 barium titanate dielectrics exhibit strong DC bias derating, especially in small packages.',
                    ),
                ),
            ],
        ),
        '16-inductors': (
            'practice',
            'Practice and timed exam',
            [
                p('Check individual questions immediately, or start a timed attempt.'),
                exam(
                    'exam-inductors',
                    'Inductors Timed Check',
                    8,
                    quiz_num(
                        'ind-q1',
                        'How much energy is stored in a $10\\,\\mathrm{mH}$ inductor carrying $2\\,\\mathrm{A}$?',
                        '0.5 * L * I**2',
                        {'L': 10e-3, 'I': 2.0},
                        unit='J',
                        hint='Use $E = \\frac{1}{2} L I^2$.',
                        solution='$E = 0.5 \\times 10\\,\\mathrm{mH} \\times 2^2 = 20\\,\\mathrm{mJ}$.',
                    ),
                    quiz_choice(
                        'ind-q2',
                        'Why is a flyback diode placed across an inductive DC coil switched by a transistor?',
                        [
                            'To provide a safe circulating path for inductor current when the switch turns off, clamping the voltage spike.',
                            'To double the coil magnetic field at steady state.',
                            'To convert DC into AC.',
                        ],
                        [0],
                        hint='Recall $v = L\\,di/dt$ when current is abruptly interrupted.',
                        solution='Without a clamp path, interrupting $i$ causes a huge $-L\\,di/dt$ spike that can destroy the switch.',
                    ),
                ),
            ],
        ),
    }
    chapters.update(quizzes_parts.build_extra_chapters())
    return chapters


CHAPTER_QUIZZES = build_chapters()


def for_chapter(name):
    entry = CHAPTER_QUIZZES.get(name)
    return [entry] if entry else []


def count_for(name):
    entry = CHAPTER_QUIZZES.get(name)
    if not entry:
        return 0
    return sum(part.count('data-quiz=') for part in entry[2])
