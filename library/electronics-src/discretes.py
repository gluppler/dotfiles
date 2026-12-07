
from books import AOE, sources
from page import code_set, eq, fig, link, p, table, ul

NAME = '17-discretes'
TITLE = 'Diodes, transistors and power switches'
LEDE = ('The discrete semiconductors as parts: the kinds of diode and what each is for, Zener and TVS diodes, '
        'bipolar transistors, MOSFETs and how to drive their gates, IGBTs, silicon carbide and gallium nitride, '
        'thyristors, optocouplers and solid-state relays, and the heat, safe operating area, packages and '
        'markings that decide whether a part survives its job.')

# Greys for the packages and shading, fixed so they read the same in both themes.

# The four power diodes of the diodes program: name, V0 in volts, r in ohms, and the knee's volts per e-fold.

# The part of the transient program: thermal resistances in C/W and their time constants in seconds.


from discretes_figs import packages, forward, recovery, zener_tvs, bjt_kinds, gate_charge, deadtime, runaway
from discretes_tail import sections_tail


def sections():
    out = [
        ('parts', 'The discrete semiconductors', [
            p('A discrete semiconductor is one device in a package of its own: a diode, a transistor, a thyristor, '
              'or two or three of them sharing a case. Integrated circuits hold thousands to billions of small '
              'transistors, yet discretes remain everywhere, for two reasons. One part can block hundreds or '
              'thousands of volts, carry tens or hundreds of amperes and shed watts of heat, which no chip full of '
              'small transistors can. And a single diode or transistor is often the smallest, cheapest answer to a '
              'small problem: a reverse-polarity guard, a level shifter, a relay driver, a clamp on a connector.'),
            p('How each device works is explained in ' + link('04-semiconductors', 'diodes', 'Semiconductors') +
              '. This chapter is about them as parts: the kinds on offer, what their datasheets promise, how they '
              'are mounted and cooled, how they fail, and how to choose one.'),
            table(['Family', 'What it does', 'Typical ratings', 'Typical jobs'],
                  ['small-signal diode', 'one-way valve, fast', '75 to 100 V, 0.1 to 0.3 A, recovers in ns',
                   'clamps, logic, steering signals'],
                  ['rectifier', 'one-way valve, slow', '50 to 1000 V, 1 to 50 A, recovers in µs', 'mains rectifiers'],
                  ['fast and ultrafast rectifier', 'recovers in tens of ns', '200 to 1200 V, 1 to 60 A',
                   'switching supplies'],
                  ['Schottky diode', 'low drop, no stored charge, leaks', '20 to 200 V, 0.1 to 100 A',
                   'low-voltage rectifiers, freewheeling, power OR-ing'],
                  ['SiC Schottky diode', 'no recovery at high voltage', '600 to 1700 V, 2 to 50 A',
                   'power-factor correction, high-voltage converters'],
                  ['Zener diode', 'holds a voltage in breakdown', '2.4 to 200 V, 0.2 to 5 W',
                   'shunt regulators, clamps, rough references'],
                  ['TVS diode', 'absorbs surges', '5 to 500 V, pulses of 200 W to 30 kW', 'protection at connectors'],
                  ['LED, photodiode', 'light out, light in', 'mA to amperes', 'indicators, sensing, inside optocouplers'],
                  ['bipolar transistor', 'current-controlled switch and amplifier', '40 to 1500 V, 0.1 to 50 A',
                   'amplifiers, small switches'],
                  ['MOSFET', 'voltage-controlled switch', '20 to 1700 V, mA to hundreds of A',
                   'power switching, almost everything'],
                  ['IGBT', 'MOSFET-driven bipolar switch', '600 to 6500 V, 5 A to kA in modules',
                   'motor drives, inverters, induction heating'],
                  ['thyristor: SCR, triac', 'latching AC switch', '400 to 1600 V, 1 A to kA', 'mains dimmers, heaters, '
                   'crowbars'],
                  ['optocoupler, solid-state relay', 'a signal or switch across an isolation barrier',
                   '2.5 to 5 kV of isolation', 'mains interfaces, isolated feedback'], wide=True),
            p('A datasheet holds three kinds of number. <em>Absolute maximum ratings</em> are limits never to be '
              'passed, even for a moment; the part is not promised to work there, only not to be damaged. '
              '<em>Characteristics</em> are what to design with, each given at stated conditions as a typical value '
              'and a guaranteed minimum or maximum. Design to the guaranteed figure and treat the typical one as a '
              'hint. The conditions matter as much as the numbers: a current rating "at a case temperature of 25 °C" '
              'assumes something holds the case at room temperature however much heat flows, which nothing real '
              'does. Graphs show typical parts unless they say otherwise.'),
            fig(packages(), 'Ten common packages, not to one scale. Diodes carry a band at the cathode. Power '
                'packages have a metal tab or pad joined to the drain or collector (the cathode, for a diode), '
                'through which the heat leaves; the tiny SOT-23 carries only a short code, here 1AM, the mark of '
                'one maker\'s 2N3904-type transistor.'),
            p('The package decides how much heat the part can get rid of and how it is mounted; '
              '<a href="#heat">heat</a> and <a href="#marking">markings</a> are covered below.'),
        ]),
        ('diodes', 'The kinds of diode', [
            p('Every diode conducts one way and blocks the other. The kinds differ in four things that trade '
              'against each other: the voltage dropped while conducting, the current leaked while blocking, the '
              'reverse voltage withstood, and how quickly the diode stops conducting when the voltage reverses. Low '
              'drop comes with leakage; high voltage comes with drop or with stored charge.'),
            ul('<em>Small-signal diodes</em> (1N4148, and BAS16 in SOT-23): about 100 V and 200 mA, a few '
               'picofarads, and recovery in a few nanoseconds. For signals, clamps and logic.',
               '<em>Standard rectifiers</em> (1N4001 to 1N4007: 1 A at 50 to 1000 V). A thick, lightly doped '
               'layer lets them block high voltages but stores much charge, so they take microseconds to recover. '
               'At mains frequency that does not matter; in a switching supply it is ruinous.',
               '<em>Fast, ultrafast and soft-recovery rectifiers</em>: processed so the stored charge dies '
               'quickly, recovering in 25 to 500 ns. A soft-recovery diode lets its reverse current fade gently '
               'instead of snapping off, which rings less.',
               '<em>Schottky diodes</em>: a metal-to-semiconductor junction that conducts with majority carriers '
               'only, so it stores almost no charge and has no recovery, only a junction capacitance to charge. It '
               'drops 0.3 to 0.5 V instead of 0.7 to 1 V. The price is leakage hundreds or thousands of times a '
               'PN diode\'s, rising steeply with temperature, and silicon Schottky diodes seldom go above 100 to '
               '200 V.',
               '<em>Silicon carbide Schottky diodes</em>: a wide bandgap lets a Schottky block 600 to 1700 V, '
               'still with practically no recovery. They drop more, 1.3 to 1.8 V at rated current, and their '
               'resistance rises with temperature, which helps parallel parts share current.',
               '<em>Pairs in one package</em>: SOT-23 parts with two diodes in series, common cathode or common '
               'anode, such as a clamp to both rails in one part.',
               '<em>Bridge rectifiers</em>: four diodes in one package, from 1 A surface-mount parts to 50 A '
               'blocks bolted to a heatsink.',
               '<em>LEDs</em>: the forward voltage follows the colour, about 1.2 to 1.5 V for infrared, 1.8 to '
               '2.1 V for red, 2.7 to 3.3 V for blue, true green and white. They withstand only about 5 V in '
               'reverse, and their brightness follows the current, so a resistor or current driver sets it.',
               '<em>Photodiodes</em>: reverse biased, they pass a current proportional to the light. PIN '
               'photodiodes, with an undoped layer between P and N, have little capacitance and are fast.',
               '<em>Varactors</em>: reverse biased, their junction capacitance falls as the voltage rises, from '
               'tens of picofarads to a few. They tune oscillators and filters by voltage.',
               '<em>PIN diodes at RF</em>: the DC current through them sets their resistance at radio '
               'frequencies, so they make switches and attenuators from megahertz to gigahertz.'),
            p('Ideal-diode controllers, chips that drive a MOSFET so that it behaves as a diode dropping only '
              'millivolts, replace a Schottky diode where its drop wastes too much power, as in power OR-ing and '
              'battery inputs.'),
            p('Near its working current a conducting diode behaves like a fixed drop $V_0$ in series with a small '
              'resistance $r$: the straight line that best fits its forward curve there. The drop costs power in '
              'proportion to the average current, the resistance in proportion to the square of the rms current, '
              'so the same average current delivered in short pulses costs more:'),
            eq(r'P = V_0\,I_{avg} + r\,I_{rms}^2', 'Diode conduction loss',
               r'pulses of height $I_p$ for a fraction $D$ of the time: $I_{avg} = D\,I_p$, $I_{rms} = I_p\sqrt{D}$'),
            fig(forward(), 'The same four diodes as the program below. The Schottky conducts at the lowest voltage; '
                'the silicon carbide part starts late and climbs slowly, its resistance the largest. On the right, '
                'their losses for one load.'),
            p('The forward voltage of a silicon diode falls about 2 mV for each degree of warming at a fixed '
              'current. In two diodes in parallel the warmer one therefore takes more current, warms further and '
              'takes more still: it <em>hogs</em>. Avoid paralleling diodes unless they share a die, as in dual '
              'parts, or are silicon carbide, whose rising resistance evens the share at high current.'),
            p('A PN diode that has been conducting holds charge, carriers injected across the junction, and it '
              'cannot block until that charge is gone. Reverse its voltage and it conducts backwards for a while: '
              'the reverse current peaks at $I_{RRM}$ and then dies away. The charge removed is the '
              '<em>recovered charge</em> $Q_{rr}$ and the time it takes, the <em>recovery time</em> $t_{rr}$. The '
              'reverse current flows through whatever switch turned the diode off, so most of the energy is lost '
              'in that switch, at the moment it is carrying the full voltage. A diode that snaps off at the end of '
              'recovery also rings with the stray inductance and capacitance, a source of interference. Both '
              'figures grow with the forward current, the rate at which it falls, and temperature, so datasheets '
              'quote them at stated conditions.'),
            eq(r'Q_{rr} \approx \tfrac{1}{2}\,t_{rr}\,I_{RRM} \qquad P_{rr} \approx Q_{rr}\,V\,f', 'Reverse recovery',
               'treating the reverse current as a triangle; V is the voltage the diode then blocks, f the switching '
               'frequency'),
            fig(recovery(), 'Both diodes carry 4 A until 20 ns, when a switch forces the current down at '
                '100 A/µs. The Schottky stops at zero, apart from a small current charging its capacitance. The PN '
                'diode carries on into reverse to $I_{RRM}$ before it can block; the shaded charge is what it costs '
                'each time.'),
            p('A Schottky diode\'s leakage roughly doubles for every 10 °C, and it can be large: milliamperes in a '
              'power part when hot. Leakage at high reverse voltage is itself heat, and that heat raises the '
              'leakage, so a hot Schottky working near its voltage rating can run away. Choose the voltage rating '
              'with margin and check the leakage at the hottest junction temperature, not at 25 °C.'),
            eq(r'I_R(T) \approx I_{R,25}\,2^{(T - 25)/10}', 'Schottky leakage', 'T in °C; a rule of thumb, the '
               'datasheet\'s curve is better'),
            code_set('diodes', 'Four diodes carrying the same pulses; recovery losses of three PN diodes in a '
                     '48 V converter; and a Schottky\'s leakage and its heat as it warms. At 125 °C the leakage '
                     'alone costs 2 W.'),
        ]),
        ('zeners', 'Zener, reference and TVS diodes', [
            p('A Zener diode is a junction made to break down at a chosen reverse voltage, and to survive doing '
              'so. The values follow the E24 series from about 2.4 to 200 V, with power ratings from 0.2 W in '
              'SOT-23 through 0.5 to 1 W in glass or SOD-123 to 5 W and more, and tolerances of 1 to 20 %, '
              'usually 5 %. The voltage is specified at a test current, often 5 or 20 mA; special low-current '
              'series are specified at 50 µA.'),
            p('Two effects make the breakdown. Below about 5 V it is tunnelling, the Zener effect proper: a soft '
              'knee, and a voltage that falls as the diode warms. Above about 6 V it is avalanche: a sharp knee and '
              'a voltage that rises with temperature. Between them, near 5.6 to 6.2 V, the two cancel, and the '
              'diode is at its best: little temperature drift, a low dynamic resistance $r_z$ and little noise. '
              'Elsewhere the voltage moves with current, through $r_z$, from a few ohms near 6 to 8 V to tens or '
              'hundreds at low voltages and currents, and with temperature, about +0.1 % per °C for higher '
              'voltages; avalanche diodes are noisy enough to be used as noise sources. A 5.6 V Zener in series '
              'with a forward-biased diode, whose drift is opposite, once made temperature-compensated references; '
              'integrated references do far better and have replaced them.'),
            p('As a shunt regulator, a resistor from the supply feeds the Zener and the load in parallel. At the '
              'lowest input and the largest load the resistor must still pass the load current plus a little for '
              'the Zener to stay in breakdown; at the highest input with no load, all the current goes through the '
              'Zener, which must survive that:'),
            eq(r'R \le \frac{V_{in,min} - V_Z}{I_{L,max} + I_{Z,min}} \qquad P_Z = \frac{V_Z\,(V_{in,max} - V_Z)}{R}',
               'Zener shunt regulator', 'round R down to a standard value'),
            p('The output moves with the input and the load through the divider that $R$ and $r_z$ make:'),
            eq(r'\Delta V_{out} \approx \Delta V_{in}\,\frac{r_z}{R + r_z} \qquad \Delta V_{out} \approx '
               r'\Delta I_L\,\frac{R\,r_z}{R + r_z}', 'Zener regulation'),
            p('A Zener regulator wastes current and regulates loosely, so it suits references for comparators, '
              'bias for a transistor, and clamps. For a supply rail a linear or switching regulator is better; '
              'see ' + link('09-interfaces', 'power', 'Interfaces') + '.'),
            p('A <em>TVS</em> (transient voltage suppressor) diode is an avalanche diode with a large junction, '
              'built to absorb short pulses of great power. Its datasheet gives:'),
            ul('the <em>stand-off voltage</em> $V_{WM}$, the highest it may see continuously, where it leaks only '
               'microamperes;',
               'the <em>breakdown voltage</em> $V_{BR}$, a few percent higher, measured at 1 mA;',
               'the <em>clamping voltage</em> $V_C$ at the <em>peak pulse current</em> $I_{PP}$, for a standard '
               'pulse that rises in 10 µs and decays to half in 1000 µs;',
               'the <em>peak pulse power</em> $V_C I_{PP}$ for that pulse: 400 W for an SMA part, 600 W for SMB, '
               '1500 W for SMC, more for larger ones. Shorter pulses, such as the 8/20 µs pulse of surge tests, '
               'may be several times larger;',
               'whether it is unidirectional, clamping one polarity and conducting forward for the other, or '
               'bidirectional (often a CA suffix), for signals and AC that swing both ways;',
               'its capacitance: hundreds of picofarads to nanofarads for power parts, below 1 pF for the diode '
               'arrays that guard fast data lines against static.'),
            p('Choose $V_{WM}$ at or above the highest normal voltage, $V_C$ below what the protected circuit '
              'survives, and the pulse rating from the threat. Mount it at the connector, with a short, wide path '
              'to ground: a static discharge rises at amperes per nanosecond, and 10 nH of track then adds tens '
              'of volts to the clamp. Above $V_{BR}$ the diode behaves like a small resistance $R_d$, found from '
              'two datasheet points, and the surge\'s source resistance sets the current:'),
            eq(r'R_d = \frac{V_C - V_{BR}}{I_{PP}} \qquad I = \frac{V_S - V_{BR}}{R_S + R_d} \qquad '
               r'V = V_{BR} + R_d\,I', 'TVS clamp', 'V_S and R_S: the surge source\'s open-circuit voltage and '
               'resistance'),
            fig(zener_tvs(), 'Left: the shunt regulator of the program below. Right: a 600 W TVS for a 24 V line. '
                'It leaks nothing below its stand-off voltage, then clamps along a steep line. The dashed line is '
                'a 500 V surge through 42 Ω, the resistance surge tests use on signal lines; where it meets the '
                'diode\'s line is the clamp.'),
            p('The surge through 42 Ω gives 10.9 A and 467 W, inside the rating. The same 500 V through the 2 Ω '
              'of a surge test on a supply line drives about 150 A and 30 kW: far beyond a 600 W part, even for '
              'the shorter pulse. A supply line needs a larger TVS, a varistor, or series impedance ahead of it. '
              'Other protection parts and where each goes are in ' + link('09-interfaces', 'protection',
                                                                           'Interfaces') + '.'),
            code_set('zener', 'A 5.6 V shunt regulator: its resistor, its worst-case dissipation and how well it '
                     'regulates; and a TVS for a 24 V line facing three surges.'),
        ]),
        ('bipolar', 'Bipolar transistors as parts', [
            p('Bipolar transistors come in these kinds:'),
            ul('<em>Small-signal</em>: 2N3904 and 2N3906, BC547 and BC557, MMBT3904 in SOT-23. About 40 to 45 V '
               'and 100 to 200 mA, gains of 100 to 300 and more, working to 100 or 300 MHz.',
               '<em>High-voltage small-signal</em>, such as the 300 V MPSA42, for driving displays and for '
               'circuits on rectified mains.',
               '<em>Power transistors</em> in TO-220 and TO-247, carrying amperes to tens of amperes. Their gain '
               'falls to 10 to 50 at rated current.',
               '<em>Darlingtons</em>, two transistors joined so the first feeds the second\'s base (below), in one '
               'package with base-emitter resistors and often a reverse diode inside: the TIP120 carries 5 A at '
               '60 V with a gain of about 1000. The ULN2003 holds seven, each sinking 500 mA at up to 50 V, with '
               'diodes for inductive loads and inputs a logic pin can drive.',
               '<em>Pre-biased</em> or <em>digital transistors</em>, with the base resistor and a base-emitter '
               'resistor inside (10 kΩ and 10 kΩ, 4.7 kΩ and 10 kΩ, and so on): a logic pin drives them with '
               'nothing else on the board.',
               '<em>Matched pairs and arrays</em> on one die, for current mirrors, differential pairs and log '
               'amplifiers, where the transistors must match each other and share a temperature.',
               '<em>RF transistors</em>, small and fast, working to several gigahertz.'),
            p('The current gain $h_{FE}$ is the least dependable number on the sheet. It varies threefold or more '
              'within one type, which is why some types are sorted into grades: the BC547A has a gain of 110 to '
              '220, the B 200 to 450, the C 420 to 800. It falls at high currents and in the cold. Design with the '
              'minimum.'),
            p('As a switch a bipolar transistor is driven into saturation, with a base current of a tenth to a '
              'twentieth of the collector current, as in ' + link('04-semiconductors', 'bjt', 'Semiconductors') +
              '. Its saturation voltage is specified at a stated ratio of collector to base current, usually 10. '
              'Saturation costs time: the base fills with excess charge, and the transistor stays on after the '
              'drive is removed until that charge is gone. This <em>storage time</em> runs from about 100 ns in '
              'small parts to microseconds in power ones. To shorten it, avoid overdriving the base, pull it down '
              'firmly or below the emitter at turn-off, put a small speed-up capacitor across the base resistor, '
              'or keep the transistor out of deep saturation with a Schottky diode from base to collector.'),
            p('A Darlington multiplies the gains, but its base sits two diode drops above its emitter, and it '
              'cannot saturate below the first transistor\'s saturation voltage plus the second\'s base-emitter '
              'voltage, since the first must keep the second\'s base above its emitter. A resistor from the second '
              'base to the emitter, a few hundred ohms in power parts and a few kilohms in small ones, drains the '
              'first transistor\'s leakage and speeds the turn-off.'),
            eq(r'\beta \approx \beta_1\beta_2 + \beta_1 + \beta_2 \qquad V_{CE(sat)} \ge V_{BE2} + V_{CE(sat)1}',
               'Darlington'),
            fig(bjt_kinds(), 'Left: a Darlington with the resistor R that speeds its turn-off. Middle: a '
                'pre-biased transistor, both resistors in the package. Right: two transistors sharing a load, each '
                'with an emitter resistor that evens out their currents, as explained under '
                '<a href="#limits">safe operating area</a>.'),
            p('Bipolar transistors still win where they are cheap and simple: small switches turned on by 0.7 V '
              'and a resistor, amplifiers, current mirrors, references. Above an ampere or so a MOSFET switches '
              'with far less loss and no base current; at high voltage and current, an IGBT.'),
            code_set('bjtswitch', 'A relay driver from a 3.3 V pin; a 2 A solenoid switched by a transistor, a '
                     'Darlington and a MOSFET; and the gain of a Darlington pair.'),
        ]),
        ('mosfets', 'MOSFETs as parts', [
            p('The MOSFET is the switch of choice from a few volts to several hundred. The kinds:'),
            ul('<em>Small-signal</em>: 2N7002 and BSS138 (N-channel), BSS84 (P-channel). 50 to 60 V, 0.1 to '
               '0.3 A, ohms of resistance. Level shifters and small switches.',
               '<em>Logic-level power MOSFETs</em>, whose on-resistance is specified with 4.5 V on the gate, some '
               'at 2.5 or 1.8 V, so a logic pin can turn them on, though slowly.',
               '<em>Low-voltage trench MOSFETs</em>, 20 to 100 V, from a few milliohms to below one in power SO-8, '
               'LFPAK and QFN packages: synchronous rectifiers, motor drives, battery switches.',
               '<em>High-voltage MOSFETs</em>, 500 to 900 V, planar or <em>superjunction</em>; the superjunction '
               'parts\' columns of P-type silicon in the drift region cut the resistance several times. Off-line '
               'supplies and power-factor correction.',
               '<em>P-channel MOSFETs</em>: holes move more slowly than electrons, so a P-channel part has two to '
               'three times the resistance of an N-channel one of the same size. They are used where a simple '
               'high-side switch is worth that.',
               '<em>Depletion-mode MOSFETs</em>, on with the gate at the source and turned off by taking it '
               'negative: current sources and start-up circuits at high voltage.',
               '<em>Pairs</em>, two N-channel or an N and a P in one package; <em>load switches</em>, a MOSFET with '
               'its driver and a controlled turn-on in one small chip; and <em>protected</em> MOSFETs and high-side '
               'switches that sense their own current, voltage and temperature and shut down on a fault.',
               '<em>Silicon carbide and gallium nitride</em> parts, in <a href="#wide">their own section</a>.'),
            p('What the datasheet numbers mean:'),
            table(['Number', 'What it means', 'Watch for'],
                  ['$V_{DS}$', 'the drain-source breakdown', 'spikes from stray inductance; avalanche beyond it'],
                  ['$I_D$', 'continuous current, often calculated with the case at 25 °C', 'package leads may '
                   'limit it to well below; no heatsink holds a case at 25 °C'],
                  ['$R_{DS(on)}$', 'on-resistance at a stated gate voltage and temperature', 'rises 1.5 to 2 times '
                   'from 25 to 125 °C; use the maximum'],
                  ['$V_{GS(th)}$', 'the gate voltage at which a small current, often 250 µA, flows', 'where it starts '
                   'to turn on, not where it is fully on; falls when hot'],
                  ['$V_{GS}$ maximum', 'usually ±20 V, ±12 or ±8 V for low-threshold parts', 'the thin gate oxide '
                   'punctures; static can do it'],
                  ['$C_{iss}$, $C_{oss}$, $C_{rss}$', 'input, output and reverse transfer capacitance',
                   'they fall steeply as the drain voltage rises'],
                  ['$Q_g$, $Q_{gs}$, $Q_{gd}$', 'gate charges to turn it on', 'see <a href="#gates">driving the '
                   'gate</a>'],
                  ['$V_{SD}$, $t_{rr}$, $Q_{rr}$', 'the body diode\'s drop and recovery', 'slow; it matters in half '
                   'bridges'],
                  ['$E_{AS}$, $I_{AR}$', 'avalanche energy and current it survives', 'single pulse, from a stated '
                   'starting temperature'], wide=True),
            p('A MOSFET\'s on-resistance rises as it warms, so its loss heats it, which raises the loss. With '
              'enough cooling the two settle at a temperature where the heat carried away matches the heat made. '
              'With too little they never do: the heat made grows faster than the heatsink can carry it off, and '
              'the part runs away until it fails. Taking the resistance as rising by a fraction $a$ per degree '
              'from its value $R_{25}$ at 25 °C:'),
            eq(r'R(T_J) = R_{25}\,[1 + a\,(T_J - 25)] \qquad T_J = \frac{T_A + k\,(1 - 25\,a)}{1 - k\,a} \qquad '
               r'k = \theta_{JA}\,I^2 R_{25}', 'On-resistance and temperature',
               r'it settles only if $k\,a < 1$; otherwise it runs away'),
            fig(runaway(), 'Each thick line is the heat made at 10 A, rising with temperature; each thin line the '
                'heat carried off, rising from the air temperature. Where they cross, the part settles: 70 °C for '
                '4 mΩ, 110 °C for 10 mΩ, 227 °C for 20 mΩ, which is too hot. The dashed pair, 25 mΩ on a '
                '70 °C/W mount, never cross: that part runs away.'),
            p('When a MOSFET switches off an inductive load and nothing else carries the current, the drain voltage '
              'rises until something conducts, and that something is the MOSFET\'s own avalanche breakdown. Parts '
              'rated for avalanche survive a stated energy. The energy they take is more than the inductor held, '
              'because the supply keeps pushing current through the load while the clamp holds the drain above '
              'it:'),
            eq(r'E_{AS} = \tfrac{1}{2}\,L\,I^2\,\frac{V_{BR}}{V_{BR} - V_{DD}}', 'Avalanche energy'),
            p('Better not to rely on it. The ways to give the current somewhere to go, from slowest to fastest: a '
              'diode across the load, which lets the current decay slowly at one diode drop; a diode in series with '
              'a Zener, which decays it at the Zener voltage; or a Zener or TVS from drain to gate, which turns the '
              'MOSFET partly on to clamp its own drain. The faster the current dies, the higher the voltage the '
              'switch must stand. For relays and motors, see ' + link('04-semiconductors', 'hbridge',
                                                                     'Semiconductors') + '.'),
            p('Faults are the other danger. A switch feeding a shorted load carries the whole supply voltage at '
              'whatever current flows: with a 48 V supply and an 8 A current limit, 384 W, many times what it '
              'dissipates in normal work. A current limit that folds back to a lower current when the output '
              'collapses cuts this, and a timer that shuts the switch off after milliseconds cuts it further. '
              'Protected MOSFETs and high-side switch chips build all of this in.'),
            code_set('mosfet', 'Where four MOSFETs settle carrying 10 A, and the one that runs away; and the '
                     'avalanche energy of a 1 mH coil switched off with no clamp.'),
        ]),
        ('gates', 'Driving the gate', [
            p('A MOSFET\'s gate is a capacitor, but not a fixed one, so switching is best thought of as delivering '
              'charge. Fed from a current, the gate voltage goes through three stages. It rises as the '
              'gate-source capacitance charges, until it passes the threshold and reaches the voltage at which the '
              'transistor carries the full load current. Then it stops, on the <em>Miller plateau</em>, while the '
              'drain voltage falls: the gate-drain capacitance must be discharged as the drain swings, and it takes '
              'all the drive current. When the drain has fallen, the gate rises again to the drive voltage, '
              'lowering the on-resistance further. Datasheets give the three charges, $Q_{gs}$, $Q_{gd}$ and '
              '$Q_g$, at a stated drain voltage, current and gate voltage.'),
            fig(gate_charge(), 'Gate voltage as charge goes in. The drain voltage (dashed) falls only while the gate '
                'sits on the plateau, fast at first and slowly at the end, where the gate-drain capacitance is '
                'largest.'),
            p('The drive current on the plateau sets how long the drain takes to swing. Turning on, it is the '
              'drive voltage less the plateau voltage across the gate resistance; turning off, the plateau voltage '
              'itself, usually less, so turn-off is often the slower edge:'),
            eq(r'I_G = \frac{V_{DRV} - V_{plat}}{R_G} \qquad t_{sw} \approx \frac{Q_{gd}}{I_G}', 'Miller plateau',
               r'turning off: $I_G = V_{plat}/R_G$'),
            p('While the drain swings, the switch carries current and voltage together. Each edge loses about half '
              'their product times its duration, so a cycle with two such edges loses:'),
            eq(r'P_{sw} \approx V\,I\,t_{sw}\,f', 'Switching loss'),
            p('The driver delivers the whole gate charge each cycle and pulls it out again, losing this in itself '
              'and the gate resistor, whatever the resistor\'s value:'),
            eq(r'P_G = Q_g\,V_{DRV}\,f', 'Gate drive power'),
            p('A logic pin gives 10 or 20 mA. At 20 mA, 12 nC of $Q_{gd}$ takes 600 ns, fine for switching a '
              'heater now and then and hopeless at 100 kHz. Gate driver chips give 1 to 10 A. Practical points:'),
            ul('The gate resistor, a few ohms to a few tens, sets the edge speed. Faster edges lose less but ring '
               'more, overshoot more and radiate more. Each MOSFET in parallel needs its own.',
               'A resistor of 10 to 100 kΩ from gate to source keeps the MOSFET off while the driver is unpowered '
               'or its pin floats.',
               'A fast-rising drain pushes current through the gate-drain capacitance into the gate, which can turn '
               'an off MOSFET on. A stiff low-impedance drive while off, a clamp on the gate, or a negative off '
               'voltage prevents it.',
               'Keep the loop from driver to gate and back from the source small. Some packages have a separate '
               'source pin for the driver\'s return, so the load current\'s drop does not fight the drive.',
               'A high-side N-channel MOSFET needs its gate driven above the supply. A <em>bootstrap</em> diode '
               'charges a capacitor from the low rail while the low-side switch is on, and the capacitor rides up '
               'with the source to power the high-side driver. Otherwise, a charge pump or an isolated driver.'),
            p('In a half bridge, two switches in series across the supply drive the node between them up or down. '
              'If both are on at once, even briefly, they short the supply: <em>shoot-through</em>. So one switch '
              'is turned off and the other turned on only after a <em>dead time</em> longer than the slowest '
              'turn-off. During the dead time the load\'s inductance keeps the current flowing, through one '
              'switch\'s body diode, and the switch that then turns on must recover that diode, which costs the '
              'charge described <a href="#diodes">above</a>. The dead time should be no longer than needed:'),
            eq(r't_{dead} \ge t_{d(off)} + t_f - t_{d(on)}', 'Dead time', 'plus a margin for the spread between '
               'parts, drivers and temperatures'),
            fig(deadtime(), 'Left, the half bridge. Right, the gate signals of the program below: each switch turns '
                'on only once the PWM has held its new level for three clocks, so in the shaded clocks both are '
                'off. With current flowing out to the load, the switch node is then held just below ground by the '
                'low-side body diode.'),
            code_set('gate', 'Gate current, switching time, switching loss and driver power for a 40 nC MOSFET; the '
                     'dead time it needs; and the Verilog module <code>halfbridge</code>, which makes the two gate '
                     'signals from one PWM signal, simulated clock by clock. Every version prints the same '
                     'timeline.'),
        ]),
    ]
    out.extend(sections_tail())
    out.append(sources(out, (
        ('parts', (f'{AOE} §3.5.4 (pp. 196–200)',)),
        ('diodes', (f'{AOE} §1.6.1 (p. 31)',)),
        ('zeners', (f'{AOE} §9.10.1 (pp. 674–676)',)),
        ('bipolar', (f'{AOE} §2.4.2 (pp. 109–110) and §3.5.5 (pp. 201–202)',)),
        ('mosfets', (f'{AOE} §3.5.1 (pp. 187–192), §3.5.4 (pp. 196–200), §3.6.4 (pp. 214–216) and §12.4.4 '
                     '(pp. 823–826)',)),
        ('gates', (f'{AOE} §3.5.4 (pp. 196–200), the note on gate resistors in §3.6.3 (p. 212), and §12.7.3 '
                   '(pp. 846–847)',)),
        ('wide', (f'{AOE} §3.5.5 (pp. 201–202) and §3.5.7 (p. 207)',)),
        ('thyristors', (f'{AOE} §3.5.7 (p. 207) and §12.7.6 (pp. 849–851)',)),
        ('isolation', (f'{AOE} §12.7 to §12.7.6 (pp. 843–851)',)),
        ('heat', (f'{AOE} §9.4 and §9.4.1 (pp. 623–627)',)),
        ('limits', (f'{AOE} §9.4.2 (pp. 627–628), §2.4.4 (pp. 112–113), §3.6.3 (pp. 212–214), §3.6.4 '
                    '(pp. 214–216) and §12.4.4 (pp. 823–826)',)),
        ('marking', (f'{AOE} §1.10 (pp. 64–65) and §9.4.1 (pp. 624–625)',)),
    ), (f'{AOE}: §1.6, "Diodes and diode circuits"; §1.10, "A parting shot: confusing markings and itty-bitty '
        'components"; §2.4, "Some amplifier building blocks"; §3.5, "Power MOSFETs"; §3.6, "MOSFETs in linear '
        'applications"; §9.4, "Heat and power design"; §9.10, "Voltage references"; §12.4, "Driving external '
        'digital loads from logic levels"; and §12.7, "Optocouplers and relays".',),
        'The sections on the kinds of diode, TVS ratings, silicon carbide and gallium nitride, thyristor ratings, '
        'type numbers and packages follow manufacturers\' common datasheet practice, the JEDEC, Pro Electron and '
        'JIS numbering schemes, and IEC 61000-4-5 for surge tests.'))
    return out
