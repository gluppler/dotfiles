"""Trailing sections for ics."""
from page import code_set, eq, fig, link, ol, p, table, ul
from ics_figs import ic_packages, cross_section, lut_fig, pll_fig, divider_fig, io_fig, bathtub_fig


def sections_tail():
    return [
        ('fpga', 'Programmable logic', [
            p('Programmable logic is hardware whose circuit is set after manufacture. The first parts were arrays '
              'of gates with fuses, blown to leave the wanted connections. Then came:'),
            ul('<em>PALs and GALs</em>: a programmable AND array feeding fixed OR gates and an output cell that can '
               'be a flip-flop, such as the 22V10 with 10 outputs. Small, fast, and mostly replaced.',
               '<em>CPLDs</em> (complex PLDs): several PAL-like blocks joined by a switch matrix, tens to a few '
               'thousand flip-flops, with the configuration in on-chip flash so they work the instant power '
               'arrives, and with highly predictable timing.',
               '<em>FPGAs</em> (field-programmable gate arrays): a large fabric of small logic elements and wiring, '
               'from a thousand to millions of elements.'),
            p('An FPGA\'s logic element is a <em>lookup table</em> (LUT) of 4 to 6 inputs, a flip-flop, and fast '
              'carry logic for adders. A LUT is a tiny memory: its inputs choose one of its stored bits, so it '
              'makes any function of its inputs, the stored bits being the function\'s truth table.'),
            eq(r'\mathrm{bits} = 2^{k} \qquad L = \left\lceil \frac{n - 1}{k - 1} \right\rceil', 'Lookup table',
               'k: the inputs of one LUT; L: the LUTs an AND (or OR, or XOR) of n inputs needs, since each LUT '
               'merges k signals into one'),
            fig(lut_fig(), 'Left: a 4-input LUT holding 16\'he8e8, the majority of a0, a1 and a2, feeding a '
                'flip-flop, with one more configuration bit choosing the registered or direct output. Right: an '
                'FPGA fabric, columns of logic elements with columns of block RAM and DSP blocks, ringed by I/O.'),
            p('Around the logic sit hard blocks that would be wasteful to build from LUTs: <em>block RAM</em> of '
              'tens of kilobits each; <em>DSP blocks</em> that multiply and accumulate; PLLs and clock networks; '
              'I/O banks, each with its own supply, that speak LVCMOS, LVDS or the SSTL and POD levels of DDR '
              'memory; and in larger parts multi-gigabit transceivers, PCI Express and Ethernet controllers, memory '
              'controllers, and even complete processor systems (<em>SoC FPGAs</em>, with Arm or RISC-V cores).'),
            p('The configuration is held three ways. Most FPGAs keep it in SRAM cells, lost at power-off and '
              'loaded at each start, in milliseconds to a second, from a serial flash chip or a processor; the '
              'bitstream can be encrypted. Flash-based FPGAs keep it on chip and start at once, with less power '
              'and better tolerance of radiation. Antifuse parts are programmed once and used mainly in space.'),
            p('A design is written in a hardware description language, Verilog, SystemVerilog or VHDL (the '
              'Verilog throughout this guide is this kind of code), simulated, then <em>synthesised</em> into LUTs '
              'and flip-flops, <em>placed</em> and <em>routed</em> onto the fabric, and checked by <em>static timing '
              'analysis</em> against the clock rates in a constraints file, which also assigns pins and their '
              'I/O standards. Makers supply the tools; some smaller families also have open-source tool chains.'),
            p('Compared with a custom chip, an FPGA costs more per unit, uses several times the power and runs '
              'slower for the same function, because the programmable wiring is large and slow, but it needs no '
              'masks and can be changed in the field. Compared with a microcontroller, it does many things truly at '
              'once and to the nanosecond. On a board it asks for several supplies (core near 1 V, auxiliary and '
              'I/O rails), often in a set order, a configuration flash, a JTAG connector and clean clocks.'),
            code_set('lut', 'The INIT bits of four functions, the truth table read back through four LUTs, and the '
                     'LUT4s an AND of many inputs needs. The Verilog <code>lut4</code> is the hardware: a 16-to-1 '
                     'multiplexer reading configuration bits.'),
        ]),
        ('clocks', 'Clocks, resets and starting up', [
            p('Every synchronous chip needs a clock. The sources, from least to most accurate:'),
            ul('<em>Internal RC oscillators</em>: free, start in microseconds, trimmed at the factory to about 1 %, '
               'but drifting with temperature and supply. Fine for most work and marginal for UARTs, whose two ends '
               'must agree to within a few percent between them.',
               '<em>Crystals</em>: 10 to 50 ppm, with load capacitors chosen for the crystal (' +
               link('09-interfaces', 'decoupling', 'Interfaces') + '). Needed for USB, CAN, Ethernet and radio. A '
               '32.768 kHz watch crystal keeps the real-time clock.',
               '<em>Oscillator modules</em>, crystal or MEMS, that output a clean square wave; temperature-'
               'compensated (TCXO) and oven-controlled (OCXO) modules reach below 1 ppm.'),
            p('Chips run faster than any crystal, so a <em>phase-locked loop</em> multiplies the reference. The '
              'reference is divided by M, and a phase-frequency detector compares it with the voltage-controlled '
              'oscillator\'s output divided by N. Any difference pushes charge into a loop filter, whose voltage '
              'tunes the VCO until the two divided signals match in frequency and phase; then the VCO runs at '
              'exactly N/M times the reference. A last divider P brings it to the wanted range:'),
            eq(r'f_{out} = f_{in}\,\frac{N}{M\,P} \qquad f_{VCO} = f_{in}\,\frac{N}{M}', 'PLL output frequency',
               r'$f_{in}/M$ and $f_{VCO}$ must each stay inside the ranges the datasheet gives'),
            fig(pll_fig(), 'The PLL of the program below making 168 MHz from 25 MHz: a 1 MHz comparison frequency, '
                'the VCO at 336 MHz, and an output divider of 2.'),
            p('An integer PLL can only make multiples of its comparison frequency; <em>fractional-N</em> PLLs '
              'change N cycle by cycle so its average is a fraction, reaching almost any frequency. A loop locks in '
              'microseconds to milliseconds, so software waits for a lock flag before switching to it. A PLL adds '
              'some jitter, the more so with a low comparison frequency. Some PLLs deliberately sweep their '
              'frequency by a percent or so (<em>spread spectrum</em>), which spreads the clock\'s energy and '
              'lowers the peaks seen in emission tests.'),
            p('Smaller clocks are made by counting. Dividing by an even number gives a square wave directly; an '
              'odd number needs a trick to keep the duty cycle at 50 %, shown below. Inside a chip, clocks travel '
              'in balanced trees of buffers so they arrive everywhere at nearly the same moment; the difference is '
              '<em>skew</em>, and the wobble of each edge is <em>jitter</em>.'),
            eq(r'f_{out} = \frac{f_{in}}{N} \qquad t_{high} = \frac{N}{2}\,T_{in}', 'Clock divider',
               'for odd N: a counter output high for (N + 1)/2 input cycles, ANDed with itself delayed half a cycle'),
            fig(divider_fig(), 'A divide-by-3: a is high for two clocks of three, b copies it on falling edges, and '
                'their AND is high for one and a half.'),
            p('A signal passing between two unrelated clocks may change just as the receiving flip-flop samples it '
              'and leave it undecided, <em>metastable</em>, for a while. One bit is passed through two flip-flops '
              'in a row on the new clock, a <em>synchroniser</em>, which gives the first time to settle; a word is '
              'passed through a FIFO whose pointers are Gray-coded so only one bit changes at a time. See ' +
              link('06-digital', 'memory', 'Digital logic') + '.'),
            p('Reset holds a chip in a known state until its supplies and clock are good. A power-on reset circuit '
              'releases it once the supply has risen; a <em>brown-out detector</em> asserts it again if the supply '
              'sags below a threshold, so the chip never runs on too little voltage; supervisor chips do the same '
              'with tighter thresholds and a delay. Inside, reset is applied asynchronously but released '
              'synchronously, on a clock edge, so every flip-flop leaves reset in the same cycle. A watchdog resets '
              'the chip when software stops refreshing it.'),
            p('Chips with several supplies may require them in a set order and within set ramp times; the '
              'datasheet says which. Breaking the order can draw large currents through internal diodes, or start '
              'the chip in an undefined state. A chip with no supply must also not receive signals from powered '
              'neighbours: the current flows through its input clamp diodes into its supply and partly powers it '
              '(<em>back-powering</em>). Parts marked with I<sub>off</sub> or fail-safe inputs tolerate it.'),
            code_set('pll', 'Every M, N and P a 25 MHz crystal allows, searched for six output frequencies; the one '
                     'that cannot be made exactly shows its error.'),
            code_set('divider', 'Dividing by 2, 3 and 5 with a 50 % duty cycle. The Verilog module <code>oddiv</code> '
                     'is the hardware, and its testbench prints the same waveforms half a clock at a time.'),
        ]),
        ('io', 'Behind every pin: I/O cells, ESD and latch-up', [
            p('Between a chip\'s core logic and each of its pads sits an I/O cell:'),
            ul('an <em>output driver</em> of large transistors, push-pull or open-drain, whose strength (from about '
               '2 to 20 mA) and edge rate are often set by registers;',
               'an <em>input buffer</em>, often with a Schmitt trigger, sometimes switched off to save power when '
               'the pin is analog;',
               'switchable <em>pull-up</em> and <em>pull-down</em> resistors, typically 20 to 50 kΩ;',
               '<em>ESD clamps</em>: diodes from the pad to each rail, a small series resistor, and a clamp across '
               'the rails that turns on during a discharge.'),
            fig(io_fig(), 'An I/O cell, simplified. The clamp diodes conduct when the pad goes beyond the rails, '
                'which is why the limit on any pin is about 0.3 V outside them. The inductance below is the bond '
                'wire and lead that every return current must pass.'),
            p('The clamp diodes set the input\'s absolute limits: a pin may go only about 0.3 V above its supply '
              'or below ground, the point where the diodes start to conduct. Beyond that, current flows into the '
              'supply through the upper diode, and datasheets limit this <em>injection current</em>, typically to '
              'a few milliamperes; a series resistor keeps it there. Pins marked 5 V tolerant have no diode to '
              'their own supply and accept higher voltages.'),
            p('<em>Electrostatic discharge</em>: a person walking across a carpet can charge to several kilovolts, '
              'and touching a pin discharges that through it. The <em>human body model</em> represents the person '
              'as 100 pF in series with 1.5 kΩ. Chips are rated by the voltage they survive, typically ±2 kV; the '
              '<em>charged device model</em> covers the faster discharge of a chip that has itself become charged '
              'and touches something grounded. On-chip protection is meant for handling during manufacture, not '
              'for the field: connectors need external protection to the system standard, IEC 61000-4-2, ±8 kV '
              'through 330 Ω from 150 pF; see ' + link('09-interfaces', 'protection', 'Interfaces') + ' and ' +
              link('17-discretes', 'zeners', 'Discretes') + '.'),
            eq(r'I_{peak} = \frac{V}{R_H + r} \qquad \tau = (R_H + r)\,C_H \qquad E_{clamp} \approx '
               r'\tfrac{1}{2} I_{peak}^2\,r\,\tau', 'Human body model',
               r'$R_H$ = 1.5 kΩ, $C_H$ = 100 pF; r: the clamp\'s resistance'),
            p('<em>Latch-up</em>: the wells and substrate of a CMOS chip form a parasitic PNPN structure, a '
              'thyristor (' + link('17-discretes', 'thyristors', 'Discretes') + ') between the supply and ground. A '
              'current injected into a pin beyond the rails, or a spike on the supply, can trigger it, and it then '
              'shorts the supply until power is removed, usually destroying the chip. Layout rules (guard rings, '
              'well contacts) make it hard to trigger, and chips are tested to withstand about 100 mA of injected '
              'current. Keep pins inside the rails, limit injection current, and bring supplies up in the order '
              'the datasheet asks.'),
            p('<em>Ground bounce</em>: an output switching its load capacitance draws a sharp pulse of current '
              'through the package\'s ground pins, and their inductance turns the rate of change of that current '
              'into a voltage that lifts the chip\'s ground. When many outputs switch together the lift can exceed '
              'the noise margin, and a quiet output or an input appears to change. The current\'s peak slope is at '
              'least:'),
            eq(r'\frac{di}{dt} \ge \frac{4\,C\,V}{t_r^2} \qquad \Delta V = L_{gnd}\,N\,\frac{di}{dt}', 'Ground bounce',
               r'N outputs switching together; $L_{gnd}$: the ground path\'s inductance, the pins\' in parallel'),
            p('The remedies follow from the formula: more ground and supply pins, packages with less inductance '
              '(BGA rather than leaded packages), slower edges where speed allows, by register settings or series '
              'resistors, fewer outputs switching at once, and decoupling close to the pins.'),
            code_set('io', 'The human body model at 2, 4 and 8 kV into two clamps; and ground bounce for three '
                     'packages and slowed edges, as more outputs switch together.'),
        ]),
        ('packages', 'Packages', [
            p('A package protects the die, joins its pads to the board, and carries its heat away. Inside, the '
              'die is joined either by <em>wire bonds</em>, gold or copper wires of 15 to 50 µm from pads round its '
              'edge to a lead frame or substrate, or face down by <em>flip-chip</em> bumps spread over its whole '
              'area, which allows more connections with far less inductance. The die sits on a metal lead frame in '
              'cheap leaded packages, and on a <em>substrate</em>, a small multilayer circuit board, in BGAs.'),
            fig(cross_section(), 'Left: a leaded package, its die wire-bonded to the lead frame and moulded in '
                'plastic. Right: a flip-chip BGA, the die face down on bumps with underfill between, a lid '
                'spreading its heat, and balls joining the substrate to the board.'),
            fig(ic_packages(), 'Seven common packages. Pitch, the spacing of the leads, balls or pads, decides how '
                'fine the board must be.'),
            table(['Package', 'Pitch', 'Notes'],
                  ['DIP', '2.54 mm', 'through-hole; breadboards and sockets; few new parts'],
                  ['SOIC, SOP', '1.27 mm', 'gull-wing leads on two sides; easy to solder and inspect'],
                  ['SSOP, TSSOP, MSOP', '0.5 to 0.65 mm', 'thinner, finer versions'],
                  ['QFP, LQFP, TQFP', '0.4 to 0.8 mm', 'leads on four sides, up to a few hundred pins'],
                  ['QFN, DFN', '0.4 to 0.65 mm', 'no leads, pads under the edges and a large exposed pad for heat and '
                   'ground; small and good at high frequencies; joints hidden'],
                  ['BGA', '0.4 to 1.27 mm', 'balls under the whole body, hundreds to thousands; needs X-ray to '
                   'inspect'],
                  ['WLCSP', '0.35 to 0.5 mm', 'the die itself with solder bumps, the smallest possible package'],
                  ['PoP', 'two BGAs', 'package on package: DRAM soldered on top of the processor'],
                  ['SiP, modules', 'varies', 'several dies and passive parts in one package'],
                  ['2.5D and 3D', 'microbumps', 'dies side by side on a silicon interposer (high-bandwidth memory '
                   'beside a GPU), or stacked with through-silicon vias'], wide=True),
            p('The package decides what the board must be. A 1.27 mm SOIC routes on two layers; a 0.8 mm BGA needs '
              'four or more and vias between the pads; a 0.5 mm BGA or a WLCSP needs microvias and fine lines. QFN '
              'exposed pads need a stencil divided into windows so the solder does not float the part, and vias '
              'under them to carry heat into the planes. See ' + link('10-pcb', 'footprints', 'PCB design') + '.'),
            p('The number of pins a design needs grows with its logic roughly as a power between one half and '
              'three quarters of the gate count (<em>Rent\'s rule</em>), which is why large chips moved from '
              'leads round the edge to balls over the area.'),
            p('Plastic absorbs moisture from the air, and in a reflow oven the water turns to steam, which can '
              'crack the package or lift the die (<em>popcorning</em>). Each part has a <em>moisture sensitivity '
              'level</em> from MSL 1 (unlimited time in the open) to MSL 6; an MSL 3 part may sit on the factory '
              'floor for 168 hours after its sealed bag is opened, and longer exposure means baking it dry before '
              'soldering (JEDEC J-STD-020 and J-STD-033).'),
            p('Datasheets give several thermal numbers, measured on standard test boards:'),
            ul('$\\theta_{JA}$, junction to ambient air, on a JEDEC test board in still air: useful for comparing '
               'packages, and only an estimate for any real board;',
               '$\\theta_{JC}$, junction to case, through the top or the exposed pad: what matters when a heatsink '
               'or the board takes almost all the heat through that face;',
               '$\\Psi_{JT}$ and $\\Psi_{JB}$, characterisation parameters: the rise from the top of the package or '
               'from the board under it to the junction, per watt of the chip\'s total power. They are for '
               'working out the junction temperature from a measurement, not for designing a heat path.'),
            eq(r'T_J = T_A + \theta_{JA}\,P \qquad T_J = T_T + \Psi_{JT}\,P', 'Package junction temperature',
               'T_T: the temperature measured on top of the package'),
            p('For heatsinks, thermal interface materials and the rest of the heat path, see ' +
              link('17-discretes', 'heat', 'Discretes') + '.'),
            code_set('thermal', 'The junction temperature of six packages at 0.5 and 1.5 W and the most each can '
                     'shed; a junction worked out from the package top; and a processor with a heatsink.'),
        ]),
        ('reliability', 'Reliability, grades and qualification', [
            p('Chips are sold in temperature grades:'),
            table(['Grade', 'Ambient range', 'Where'],
                  ['commercial', '0 to 70 °C', 'consumer goods, offices'],
                  ['industrial', '−40 to 85 °C, some to 105 °C', 'outdoors, factories'],
                  ['automotive, AEC-Q100', 'grade 3: −40 to 85; 2: to 105; 1: to 125; 0: to 150 °C',
                   'vehicles, qualified by the Automotive Electronics Council\'s tests'],
                  ['military', '−55 to 125 °C', 'military and aerospace']),
            p('A chip fails over time through a handful of mechanisms, all faster when hot:'),
            ul('<em>Electromigration</em>: electrons push metal atoms along a wire at high current density, '
               'eventually opening a gap or growing a whisker to a neighbour.',
               '<em>Gate oxide breakdown</em> (time-dependent dielectric breakdown): the thin insulator under the '
               'gate wears out under field and finally conducts.',
               '<em>Hot carriers</em> and <em>bias temperature instability</em>: charge trapped in the oxide '
               'shifts the thresholds, so transistors slow down over years; designs keep margin for it.',
               '<em>Thermal cycling</em>: the die, package and board expand differently, fatiguing solder joints '
               'and bond wires with every warm-up and cool-down.',
               '<em>Moisture and corrosion</em>, in plastic packages, and wear-out of flash memory with each erase '
               '(chapter 19).'),
            p('Some failures are not damage at all. An alpha particle from traces of radioactive elements in the '
              'package, or a neutron from cosmic rays, can flip a bit in an SRAM cell or a flip-flop: a <em>soft '
              'error</em>, corrected by writing the bit again. Memories at scale see them often enough to need '
              'error-correcting codes and periodic scrubbing.'),
            p('Over a population\'s life the failure rate follows a <em>bathtub curve</em>: high at first, as weak '
              'parts with manufacturing flaws fail (<em>infant mortality</em>, which burn-in screens out), then low '
              'and nearly constant for most of the life, then rising as wear-out mechanisms arrive. The constant '
              'middle rate is quoted in <em>FIT</em>, failures in a billion device-hours.'),
            p('Qualification tests stress parts harder than use to see years of wear in weeks: high-temperature '
              'operating life (HTOL, typically 1000 hours at a 125 °C junction under bias), temperature cycling, '
              'humidity tests, and ESD and latch-up tests, following JEDEC JESD47 or AEC-Q100. How much faster '
              'the stress ages a part follows the Arrhenius law for chemical reactions:'),
            eq(r'AF = \exp\!\left[\frac{E_a}{k}\left(\frac{1}{T_{use}} - \frac{1}{T_{test}}\right)\right]',
               'Arrhenius acceleration', r'temperatures in kelvin; $k$ = 8.617 × 10⁻⁵ eV/K; $E_a$ typically 0.5 '
               'to 1 eV, depending on the mechanism'),
            p('A test of $n$ parts for $t$ hours, accelerated by $AF$, bounds the failure rate at a chosen '
              'confidence even when nothing fails:'),
            eq(r'\mathrm{FIT} = \frac{\chi^2}{2\,n\,t\,AF} \times 10^9 \qquad \chi^2_{0\ \mathrm{failures}} = '
               r'-2\ln(1 - \mathrm{confidence}) \qquad \mathrm{MTTF} = \frac{10^9}{\mathrm{FIT}}\ \mathrm{h}',
               'Failure rate from a life test'),
            fig(bathtub_fig(), 'Left: the bathtub curve. Right: how much faster parts age than at a 55 °C junction, '
                'for three activation energies; at 125 °C a 0.7 eV mechanism runs 78 times faster.'),
            p('An MTTF of millions of hours does not mean a part lasts centuries: it is a statement about the '
              'constant middle of the curve across a large population, and wear-out ends it far sooner. What it '
              'does give is the expected number of failures among many parts over a time. Keep junctions cool, '
              'stay inside the ratings, and the middle of the curve is long.'),
            code_set('reliability', 'Acceleration factors and FIT bounds from a 231-part life test at four use '
                     'temperatures, the effect of 10 °C, and a board of 20 chips.'),
        ]),
        ('datasheets', 'The documents that come with a chip', [
            p('A complex chip comes with a set of documents, and the answers are spread among them:'),
            ul('the <em>datasheet</em>: pins, electrical characteristics, timing, packages and ordering codes;',
               'the <em>reference manual</em> (for microcontrollers and processors, often thousands of pages): '
               'every peripheral and register;',
               'the <em>errata</em> sheet: known faults in the silicon and their workarounds, which must be read '
               'before the design, not after;',
               '<em>application notes</em> on layout, power, clocks and particular uses;',
               'the <em>evaluation board</em>\'s schematic and layout, the best starting point for a design;',
               'simulation models: IBIS for signal integrity, thermal models, and SPICE models for analog parts.'),
            p('A datasheet is laid out in a standard order. <em>Absolute maximum ratings</em> are limits that must '
              'never be exceeded, even briefly. <em>Recommended operating conditions</em> are where the design '
              'should sit. <em>Electrical characteristics</em> give minimum, typical and maximum values at stated '
              'conditions: design to the minimum and maximum. <em>Switching characteristics</em> and timing '
              'diagrams give delays, setup and hold times. Then come typical performance graphs, pin descriptions, '
              'power-up requirements, layout advice, package drawings with the recommended land pattern, the '
              'top marking, ordering information and a revision history.'),
            p('The top of a chip carries a shortened part number or a code, a date code, often year and week, and '
              'a lot code, with a dot or bevel at pin 1. Small packages carry only a few characters, decoded from '
              'the marking table in the datasheet.'),
            p('Parts have a life. A maker marks a part <em>NRND</em> (not recommended for new designs), announces '
              'its end of life with a <em>last-time buy</em> date, and then stops. Changes to a part are announced '
              'in a <em>product change notification</em>. Industrial microcontrollers often come with a promise of '
              '10 to 15 years of supply. For anything that must be built for years, choose parts with second '
              'sources or pin-compatible alternatives, and buy from authorised distributors: counterfeit and '
              'remarked chips are common in the open market.'),
        ]),
        ('choosing', 'Choosing an integrated circuit', [
            ol('<em>Function</em>: the job, and whether standard logic, a microcontroller, an FPGA or an '
               'application-specific part does it best.',
               '<em>Supplies and levels</em>: the rails the board has, the logic levels of everything it talks to, '
               'and any power sequencing.',
               '<em>Performance</em>: speed, memory, peripherals, accuracy, with margin for what will be added.',
               '<em>Power</em>: active and sleep currents, and the heat they make in the package chosen.',
               '<em>Package</em>: what the board and the assembly process can handle, and how the part will be '
               'inspected and reworked.',
               '<em>Environment</em>: temperature grade, ESD exposure, vibration, and qualification such as '
               'AEC-Q100.',
               '<em>Tools and support</em>: compilers, debuggers, design tools, libraries, evaluation boards, '
               'documentation and errata.',
               '<em>Supply</em>: availability, price at volume, lifetime, second sources.'),
            table(['Fault', 'Usual causes'],
                  ['microcontroller resets at random', 'supply dips tripping the brown-out detector; missing '
                   'decoupling; a floating boot or reset pin; the watchdog not refreshed'],
                  ['a chip runs warm doing nothing', 'floating CMOS inputs; two outputs fighting; current injected '
                   'through a clamp diode; latch-up beginning'],
                  ['works on the bench, fails in the cold or heat', 'timing margins; a crystal that starts slowly; '
                   'an RC oscillator drifting beyond a UART\'s tolerance'],
                  ['the board stays half alive with its supply off', 'back-powering through I/O pins from a powered '
                   'neighbour'],
                  ['errors when many outputs switch', 'ground bounce: too few ground pins, fast edges, poor '
                   'decoupling'],
                  ['a 3.3 V part reads a 5 V signal wrongly or dies', 'no 5 V tolerance; injection current through '
                   'the clamp diode'],
                  ['USB or CAN unreliable', 'clock not accurate enough: an internal oscillator instead of a crystal'],
                  ['FPGA will not configure', 'supplies in the wrong order; mode pins wrong; the configuration '
                   'flash\'s interface or contents'],
                  ['QFN or BGA joints open or bridged', 'stencil and pad design; a part not baked after exceeding '
                   'its floor life'],
                  ['silicon behaves unlike the datasheet', 'an erratum; read the errata sheet']),
        ]),
    ]
