"""Trailing sections for discretes."""
from page import code_set, eq, fig, link, ol, p, table, ul
from discretes_figs import compare, phase, opto, thermal, soa, zth_plot


def sections_tail():
    return [
        ('wide', 'IGBTs, silicon carbide and gallium nitride', [
            p('At a few hundred volts silicon MOSFETs grow expensive. The thick, lightly doped layer that blocks '
              'the voltage is also the resistance in the current\'s path, and for a given area of silicon the '
              'on-resistance grows roughly as the square of the voltage rating; superjunction parts escape this '
              'only partly. There are three ways out.'),
            ul('<em>IGBTs</em> (insulated-gate bipolar transistors): a MOS gate controls a bipolar transistor whose '
               'injected carriers flood the blocking layer and make it conduct well. The drop behaves like a diode\'s, '
               'a fixed voltage plus a small resistance, 1.5 to 2.5 V at rated current, and hardly depends on the '
               'voltage rating. The cost comes at turn-off: the stored carriers leave a tail current lasting a '
               'tenth of a microsecond to a microsecond, which wastes energy and keeps hard-switched IGBTs to tens '
               'of kilohertz. There is no body diode, so one is packed alongside where needed. The gate is driven '
               'like a MOSFET\'s, about +15 V on and 0 or −5 to −15 V off. Many IGBTs survive a short circuit for '
               '5 to 10 µs, long enough for the driver to see the collector voltage rise and turn off. Discrete '
               'parts are rated 600 to 1700 V; modules reach 6.5 kV and thousands of amperes.',
               '<em>Silicon carbide MOSFETs</em>: silicon carbide withstands about ten times the electric field, '
               'so a far thinner blocking layer serves, giving 650 to 1700 V parts with tens of milliohms. Their '
               'resistance rises less with temperature than silicon\'s, they switch fast, and their body diode '
               'recovers with little charge but drops 3 to 4 V. They want 15 to 20 V on the gate, often a few volts '
               'negative to turn off, and the gate oxide tolerates less than silicon\'s: respect its limits.',
               '<em>Gallium nitride transistors</em> (HEMTs): lateral devices on a silicon substrate, rated 40 to '
               '650 V, with tiny gate charge and no reverse recovery, which allows switching at megahertz. There is '
               'no body diode, but the transistor conducts backwards when its drain falls 2 to 3 V below its '
               'source, so dead times must be short. Enhancement-mode parts turn on at about 1.5 V and their gates '
               'fail above 6 or 7 V, so they need drivers made for them, and a layout with the least possible '
               'inductance.'),
            p('For conduction alone, a MOSFET\'s drop rises in proportion to the current while an IGBT\'s starts at a '
              'fixed voltage and rises slowly. The two are equal at one current; below it the MOSFET loses less, '
              'above it the IGBT:'),
            eq(r'V_{MOS} = I\,R_{DS(on)} \qquad V_{IGBT} = V_0 + r\,I \qquad I_{eq} = \frac{V_0}{R_{DS(on)} - r}',
               'IGBT or MOSFET'),
            fig(compare(), 'Three 650 V switches at about 125 °C. Against the silicon MOSFET the IGBT wins above '
                '4.3 A; against silicon carbide only above 25.8 A.'),
            p('Conduction is half the story. Switching loss favours the fast parts: an IGBT\'s tail and a silicon '
              'MOSFET\'s slow body diode cost energy every cycle, silicon carbide and gallium nitride very little. '
              'So silicon carbide and gallium nitride win at high frequencies even where the IGBT conducts better, '
              'and IGBTs win at high currents and low frequencies: motor drives switching at 4 to 20 kHz, welders, '
              'trains.'),
            table(['Switch', 'Voltages', 'Switching frequency', 'Notes'],
                  ['silicon trench MOSFET', '12 to 250 V', 'to about 1 MHz', 'lowest resistance at low voltage'],
                  ['silicon superjunction MOSFET', '500 to 900 V', '50 to 300 kHz', 'slow body diode'],
                  ['IGBT', '600 to 6500 V', '2 to 50 kHz', 'tail current, no body diode, survives short circuits'],
                  ['silicon carbide MOSFET', '650 to 3300 V', '50 to 500 kHz', '15 to 20 V gate drive, 3 to 4 V body '
                   'diode drop'],
                  ['gallium nitride HEMT', '40 to 650 V', '0.1 to several MHz', '6 V gate limit, layout critical'],
                  wide=True),
            code_set('compare', 'Conduction drops and losses of the three 650 V switches from 3 to 50 A, and the '
                     'currents where the IGBT overtakes each MOSFET.'),
        ]),
        ('thyristors', 'Thyristors: SCRs, triacs and diacs', [
            p('A thyristor is a stack of four layers, P-N-P-N, which acts like an NPN and a PNP transistor each '
              'feeding the other\'s base. A small gate current starts the feedback, and from then on the device '
              'keeps itself on: it <em>latches</em>. It stays on, dropping 1 to 2 V, until its current falls below '
              'the <em>holding current</em>; the gate cannot turn it off. On AC that happens by itself at every '
              'zero crossing, which is why thyristors switch mains loads.'),
            ul('The <em>SCR</em> (silicon-controlled rectifier) conducts one way, anode to cathode.',
               'The <em>triac</em> is two SCRs back to back with one gate, conducting either way, triggered by gate '
               'current of either polarity. Its four combinations of terminal and gate polarity are called '
               'quadrants; three trigger well, and the fourth, with the main terminal positive and the gate '
               'negative, poorly. Three-quadrant (often sold as snubberless) triacs leave out the fourth in '
               'return for tolerating faster voltage changes.',
               'The <em>diac</em> is a two-terminal trigger that breaks over at about 30 V either way, used with a '
               'resistor and capacitor to fire a triac in simple dimmers.'),
            p('The ratings that matter:'),
            table(['Rating', 'Meaning'],
                  ['$V_{DRM}$, $V_{RRM}$', 'repetitive peak voltage it blocks, off'],
                  ['$I_{T(RMS)}$', 'continuous rms current'],
                  ['$I_{TSM}$', 'the surge it survives for one mains cycle, ten or more times the rms rating'],
                  ['$I^2 t$', 'its surge capacity in the units fuses use, to choose a fuse that blows first'],
                  ['$I_{GT}$, $V_{GT}$', 'gate current and voltage that trigger it: milliamperes, microamperes for '
                   'sensitive-gate types'],
                  ['$I_L$, $I_H$', 'latching current, which must be reached before the gate pulse ends, and holding '
                   'current, below which it turns off'],
                  ['$dV/dt$', 'how fast the off-state voltage may rise before the internal capacitance triggers it '
                   'without any gate current'],
                  ['$dI/dt$', 'how fast the current may rise at turn-on, before it spreads across the die'],
                  ['commutating $dV/dt$', 'for a triac with an inductive load: the voltage jumps as it turns off at '
                   'zero current and can turn it straight back on']),
            p('An inductive load slows the rise of current, so a short gate pulse may end before the latching '
              'current is reached: use a longer pulse or a train of them. A resistor and capacitor across the '
              'thyristor, a <em>snubber</em> (around 100 Ω and 100 nF, the capacitor rated for the mains), slows the '
              'voltage steps that would trigger it falsely.'),
            p('Thyristors control power in two ways. <em>Phase control</em> fires the triac part way into each half '
              'cycle, so the load gets the remainder: lamp dimmers, heater controls, speed control of universal '
              'motors. <em>Zero-cross</em> or burst switching fires only at zero crossings and passes whole half '
              'cycles, which suits heaters and makes far less interference. SCRs also make <em>crowbars</em>, which '
              'short a supply rail if its voltage climbs too high, blowing a fuse to save the load. Fired at the '
              'angle $\\alpha$ into each half cycle, a resistive load gets:'),
            eq(r'\frac{P}{P_{full}} = 1 - \frac{\alpha}{\pi} + \frac{\sin 2\alpha}{2\pi} \qquad V_{rms} = '
               r'V\sqrt{\frac{P}{P_{full}}} \qquad t = \frac{\alpha}{2\pi f}', 'Phase control',
               r'$\alpha$ in radians from the zero crossing; $t$ is the delay after the crossing'),
            fig(phase(), 'The mains (dashed) and what reaches the load (solid, shaded): nothing until the gate pulse '
                '4 ms after each crossing, then the rest of the half cycle. The lower traces are the pulses from a '
                'zero-crossing detector and the triac\'s gate pulses.'),
            p('Cutting into the current mid-cycle makes harmonics and radio interference, so phase controllers need '
              'a filter, usually a series inductor. A triac is fired from logic through an optotriac: the MOC3021 '
              'fires at any phase, the MOC3041 only near zero crossings. Everything on the mains side is at mains '
              'potential.'),
            code_set('phase', 'Power and rms voltage against firing angle; the angle for a quarter, half and three '
                     'quarters of the power, found by halving the interval; and the Verilog module '
                     '<code>triacfire</code>, which counts clocks from each zero-crossing pulse and fires the gate. '
                     'Its pulses come one clock after the set delay, the time its output register takes.'),
        ]),
        ('isolation', 'Optocouplers and solid-state relays', [
            p('An optocoupler puts an LED and a light detector in one package, facing each other across a '
              'transparent insulating gap. Signals cross as light; current cannot. The two sides may sit kilovolts '
              'apart, and their grounds need not meet: <em>galvanic isolation</em>. That is what lets a '
              'microcontroller drive a mains heater, an off-line supply send its output voltage back to its '
              'primary side, and a measurement escape a ground loop. Typical parts are tested at a few kilovolts '
              'rms for a minute, insulate at around a teraohm, and couple well under a picofarad across the gap.'),
            ul('<em>Phototransistor output</em> (PC817, 4N35): the cheapest. The current transfer ratio, output '
               'current over LED current, ranges from about 20 % to several hundred percent, and the switching '
               'takes microseconds. Darlington outputs have larger ratios and are slower still. Where the base pin '
               'is brought out, a resistor from base to emitter speeds it up but adds a threshold.',
               '<em>Logic output</em> (6N137 and kin): a photodiode, amplifier and logic output, 1 to 50 Mbit/s. '
               'They need a few milliamperes into the LED and a supply on the output side.',
               '<em>Gate driver optocouplers</em>, whose push-pull output sources and sinks an ampere or more to '
               'drive IGBTs and MOSFETs, and which tolerate their output side leaping kilovolts in microseconds.',
               '<em>Linear optocouplers</em>, with matched photodiodes so feedback can cancel the LED\'s '
               'nonlinearity; and phototransistor types with a shunt reference, carrying the feedback of off-line '
               'supplies.',
               '<em>Photovoltaic drivers and MOSFET solid-state relays</em>: the LED lights a stack of photodiodes '
               'that make 5 to 10 V at microamperes, enough to charge the gates of a pair of MOSFETs. They switch '
               'DC or AC, with no contact bounce or wear, in 0.1 to 5 ms, with on-resistances from tens of '
               'milliohms in large parts to tens of ohms in small ones.',
               '<em>Triac and SCR outputs</em>: optotriacs that fire a power triac, and complete solid-state relays '
               'for mains loads, some switching only near zero crossings. They work only on AC, and their 1 to '
               '1.7 V drop is heat: 25 A through 1.2 V is 30 W, which needs a heatsink.',
               '<em>AC-input optocouplers</em>, with two LEDs back to back, to sense whether the mains is present.'),
            p('Digital isolators do the same job without light, coupling through a tiny on-chip capacitor or '
              'transformer across a layer of insulation. They are faster, use less power and do not age the way an '
              'LED does. But they send changes or a carrier, not a steady light, so check what their output does '
              'at power-up and after a supply dip.'),
            p('A phototransistor optocoupler\'s output current is its LED current times its <em>current transfer '
              'ratio</em> (CTR), at a stated LED current and output voltage. The CTR varies widely from part to '
              'part (the PC817 is sold in ranks between 50 and 600 %), changes with temperature, and falls as the '
              'LED ages, faster when it runs hot or at high current. Design to the minimum, derated for age and '
              'heat. The pull-up must be large enough that this smallest output current still pulls the output '
              'low:'),
            eq(r'I_C = \mathrm{CTR}\,I_F \qquad R_L \ge \frac{V_{CC} - V_{OL}}{\mathrm{CTR}_{min}\,I_F}',
               'Optocoupler pull-up'),
            fig(opto(), 'A 3.3 V pin drives the LED through 430 Ω. Across the barrier the phototransistor pulls a '
                '5 V logic input low against a 3.6 kΩ pull-up. The two grounds are different symbols because they '
                'are different circuits.'),
            p('A large pull-up is also a slow one: the phototransistor\'s collector-base capacitance must charge '
              'through it, and the datasheet\'s switching times hold only at its test load. For faster signals use '
              'a logic-output part.'),
            p('Isolation is rated two ways: a test voltage held for a minute, and a lower working voltage for the '
              'life of the part. <em>Creepage</em>, the distance along surfaces between input and output pins, '
              'and <em>clearance</em>, the distance through air, decide what a design may claim, and wide-body '
              'packages give 8 mm or more. Safety standards distinguish basic from reinforced insulation. The board '
              'must keep the same gap: no copper, vias or traces crossing beneath the part, and a slot cut where '
              'the creepage would otherwise be too short.'),
            code_set('opto', 'An optocoupler from a 3.3 V pin to 5 V logic: the LED resistor, the worst-case CTR, '
                     'the pull-up, and the speed that leaves.'),
        ]),
        ('heat', 'Heat, heatsinks and the board', [
            p('Every switch loses some power, and the junction must stay below its limit: 150 °C for most silicon '
              'in plastic, 175 °C for many modern power parts, 200 °C in metal cans. Lifetimes improve markedly '
              'below that, so run cooler where possible.'),
            p('Heat flows like current, temperature difference plays the part of voltage, and the opposition to '
              'the flow is a <em>thermal resistance</em> in degrees per watt. The path from junction to air runs '
              'through three in series: junction to case, $\\theta_{JC}$, through the die, its solder and the metal '
              'tab, 0.2 to 3 °C/W in power packages; case to heatsink, $\\theta_{CS}$, through whatever sits between '
              'them; and heatsink to air, $\\theta_{SA}$.'),
            eq(r'T_J = T_A + P\,(\theta_{JC} + \theta_{CS} + \theta_{SA})', 'Thermal resistance'),
            p('A datasheet\'s power rating is the power that brings the junction to its limit with the case held at '
              '25 °C. A warmer case leaves less:'),
            eq(r'P_{max} = \frac{T_{J,max} - T_C}{\theta_{JC}}', 'Transistor power derating'),
            fig(thermal(), 'Left: a linear regulator losing 10.5 W, kept at 110 °C in 40 °C air, through 1.5 °C/W '
                'inside the part, 0.5 °C/W of mica washer and a 4.67 °C/W heatsink. Right: a part sold as 150 W '
                'gives 100 W with its case at 75 °C and 50 W at 125 °C.'),
            p('Heatsinks range from clip-ons of 20 to 50 °C/W to large extrusions of 1 to 2 °C/W in still air; '
              'a fan brings big ones down to 0.1 to 0.5 °C/W, and liquid-cooled plates further. Fins work best '
              'vertical, with air free to rise through them; other orientations cost tens of percent. Ratings are '
              'quoted for a stated temperature rise, and a heatsink works a little better when hotter.'),
            p('The tab of a power package is joined to the drain, collector or cathode, so a bare heatsink is live. '
              'Either keep the heatsink at that potential or insulate the part:'),
            table(['Between case and heatsink', 'Adds roughly, TO-220'],
                  ['bare metal with a thin film of grease', '0.1 to 0.2 °C/W'],
                  ['mica, polyimide film, or anodised aluminium, with grease', '0.3 to 0.6 °C/W'],
                  ['alumina or beryllia ceramic with grease', '0.2 to 0.4 °C/W; beryllia dust is toxic, never '
                   'grind or break it'],
                  ['silicone insulating pad, no grease', '1 to 4 °C/W'],
                  ['fully insulated package (TO-220F and the like)', 'no washer, but a higher $\\theta_{JC}$']),
            p('An insulated part also needs an insulating bush for its screw; check with a meter after mounting. '
              'Too much torque bends the tab and lifts it off the heatsink.'),
            p('Surface-mount parts shed heat into the board\'s copper, and their junction-to-ambient figure is '
              'measured on a standard test board that yours will not match. Roughly: an SOT-23 on minimal pads, '
              '250 to 350 °C/W; an SOT-223, DPAK or D2PAK with a few square centimetres of copper can shed '
              'about 3 W; smaller packages about 0.5 W. Exposed-pad packages with thermal vias into inner planes '
              'reach 20 to 40 °C/W. Fill or cover the vias so solder does not drain away from the pad. For copper '
              'and track widths see ' + link('10-pcb', 'tracks', 'PCB design') + '.'),
            p('Check the result. Measure the tab with a thermocouple and add $P\\,\\theta_{JC}$, or use a diode as '
              'its own thermometer: a MOSFET\'s body diode carrying a small fixed current drops about 2 mV less for '
              'every degree, once calibrated. A thermal camera reads shiny metal wrongly unless it is painted or '
              'taped.'),
            code_set('thermal', 'The heatsink a linear regulator needs with three kinds of mounting; how a 150 W '
                     'rating falls as the case warms; and five packages losing 0.8 W on a small board.'),
        ]),
        ('limits', 'Safe operating area, pulses and faults', [
            p('The <em>safe operating area</em> (SOA) chart shows the current and voltage a transistor survives '
              'together, on logarithmic scales. Its edges: on-resistance, which limits the current at low voltage; '
              'the maximum current of the die and its bond wires; lines of constant power, $I = P/V$, for steady '
              'operation and for single pulses of several lengths; and the maximum voltage. Bipolar transistors '
              'add a steeper edge at high voltage, <em>second breakdown</em>: the current crowds into the hottest '
              'spot, which then conducts more, so a part that handles its full power at 20 V may handle a small '
              'fraction of it at its rated voltage.'),
            p('MOSFETs used as switches avoid second breakdown, which is one of their great advantages. Used as '
              'linear devices, at high voltage and modest current, they are not immune: there their current rises '
              'with temperature at a fixed gate voltage, and dense modern trench parts can form hot spots the same '
              'way. Their steady-state SOA lines then bend down. SOA charts are drawn for a case held at 25 °C and '
              'are often calculated rather than measured: shrink them for the real case temperature.'),
            fig(soa(), 'A 100 V MOSFET with $\\theta_{JC}$ of 1 °C/W and a 175 °C limit. The shorter the pulse, the '
                'more power it survives. The dashed line shows how second breakdown would cut into a bipolar part '
                'of the same steady rating.'),
            p('A short pulse heats the junction less than the same power held steady, because the die and its '
              'package store heat before passing it on. Datasheets plot the <em>transient thermal impedance</em> '
              'against pulse length, and often give it as a sum of resistances with time constants. A single pulse '
              'of power $P$ lasting $t_p$ raises the junction by:'),
            eq(r'Z_\theta(t) = \sum_i R_i\left(1 - e^{-t/\tau_i}\right) \qquad \Delta T_J = P\,Z_\theta(t_p)',
               'Transient thermal impedance'),
            p('A train of such pulses at a duty cycle $D$ heats it by about:'),
            eq(r'Z_\theta \approx D\,\theta_{JC} + (1 - D)\,Z_\theta(t_p)', 'Repeated pulses'),
            fig(zth_plot(), 'The part of the program below. A 1 ms pulse sees only 0.26 °C/W, a quarter of the '
                'steady figure, so it may carry nearly four times the power. Repeated pulses add the average '
                'heating (dashed and dotted).'),
            p('This is what lets a transistor survive inrush current, a motor\'s start, or a hot-swap controller '
              'charging a large capacitor: each is a pulse, and the question is its length and power, not the '
              'steady rating.'),
            code_set('transient', 'Transient thermal impedance from 10 µs to 1 s, the largest single pulses, and '
                     'repeated 100 W pulses at three duty cycles.'),
            p('Parts in parallel must share the load, and some do not do it by themselves:'),
            ul('<em>Bipolar transistors</em> hog: the base-emitter voltage falls about 2 mV per degree at a fixed '
               'current, so the warmest takes more. A small emitter resistor in each, dropping a few tenths of a '
               'volt at full current, evens them out.',
               '<em>MOSFETs as switches</em> share by themselves, because the warmer one\'s on-resistance is '
               'higher. Give each its own gate resistor.',
               '<em>MOSFETs in linear use</em> (linear regulators, electronic loads, audio amplifiers, hot-swap) '
               'hog like bipolar transistors. Source resistors dropping a volt or so at full current share them '
               'safely; matched parts let the drop be smaller; an active circuit can balance them with tiny '
               'resistors.',
               '<em>Diodes</em> hog unless they share a die or are silicon carbide.',
               '<em>Parts in series</em> for a higher voltage need a resistor across each to share the steady '
               'voltage, since their leakages differ, and a capacitor across each to share fast edges.'),
            eq(r'\Delta I \approx \frac{\Delta V_{BE}}{R_E}', None, 'the current difference left by a '
               'base-emitter mismatch $\\Delta V_{BE}$ with emitter resistors $R_E$'),
            p('Semiconductors fail faster than fuses blow: a fuse protects the wiring, and the transistor needs '
              'protection that acts in microseconds. MOSFETs usually fail short, drain, gate and source joined, '
              'which can take the driver with them; a gate resistor and a Zener clamp on the gate limit the '
              'damage.'),
        ]),
        ('marking', 'Packages, numbers and markings', [
            table(['Package', 'Size, mm', 'Thermal resistance', 'Power, roughly', 'Notes'],
                  ['SOD-323, SOD-123', '1.7 × 1.25, 2.7 × 1.6', '400 to 600 °C/W', '0.2 to 0.5 W', 'signal and Zener '
                   'diodes'],
                  ['SMA, SMB, SMC', 'about 4.3 × 2.6, 4.6 × 3.6, 7 × 6 body', '30 to 100 °C/W on pads',
                   '1 to 5 A diodes; 400, 600, 1500 W TVS', 'band at the cathode'],
                  ['DO-41', '5.2 long, 2.7 across', 'depends on lead length', '1 A rectifiers', 'through-hole'],
                  ['SOT-23', '2.9 × 1.3', '250 to 350 °C/W', '0.2 to 0.35 W', 'also 5 and 6 pin versions'],
                  ['SOT-223', '6.5 × 3.5 and a tab', '60 to 110 °C/W on copper', '1 to 2 W', 'tab joined to the middle '
                   'pin'],
                  ['DPAK (TO-252)', '6.6 × 6.1', 'junction to case 1 to 3 °C/W', '2 to 3 W on copper', 'tab is the '
                   'drain'],
                  ['D2PAK (TO-263)', '10 × 9', 'junction to case 0.5 to 1.5 °C/W', '3 to 5 W on copper',
                   'tab is the drain'],
                  ['power SO-8, LFPAK, QFN 5 × 6', '5 × 6', 'junction to pad 0.5 to 2 °C/W', '2 to 5 W on a '
                   'multilayer board', 'little lead inductance'],
                  ['TO-220', '10 × 15 with the tab', 'junction to case 0.5 to 3 °C/W, about 60 °C/W in free air',
                   '1 to 2 W bare, tens of watts on a heatsink', 'tab is the drain or collector'],
                  ['TO-247', '16 × 21', 'junction to case 0.2 to 1 °C/W', 'hundreds of watts on a good heatsink',
                   'wider pin spacing for high voltage; four-pin versions'],
                  ['modules', 'tens of mm and more', 'per switch, on an insulated baseplate', 'kilowatts',
                   'several switches and diodes in one block'], wide=True),
            p('Type numbers come from three registration schemes and from the makers themselves:'),
            ul('<em>JEDEC</em>, from the USA: 1N for diodes, 2N for transistors (including FETs and SCRs), 3N '
               'for four-lead parts such as dual-gate MOSFETs. The numbers carry no meaning beyond their order.',
               '<em>Pro Electron</em>, from Europe: the first letter is the material (A germanium, B silicon), the '
               'second the kind: A small-signal diode, B variable-capacitance diode, C small-signal transistor for '
               'audio frequencies, D power transistor for audio frequencies, F small-signal transistor for radio '
               'frequencies, L power transistor for radio frequencies, P light detector, S switching transistor, T '
               'thyristor, U power switching transistor, Y rectifier, Z Zener diode. So BC547 is a small-signal '
               'silicon transistor, BZX84 a Zener family, BT136 a triac. A third letter marks industrial parts.',
               '<em>JIS</em>, from Japan: 2S followed by A for high-frequency PNP, B audio PNP, C high-frequency '
               'NPN, D audio NPN, J P-channel FET and K N-channel FET. The 2S is often left off the part, so C1815 '
               'is a 2SC1815.',
               '<em>Makers\' own numbers</em> (IRF, IPP, STP and many more), with suffixes for gain grade, package, '
               'temperature range, lead-free finish and tape. The same core number from two makers may differ in '
               'package, pin order or gain.'),
            p('Small packages carry a code of two to four characters instead of the type number: an MMBT3904 is '
              'marked 1AM, an MMBT3906 2A. The codes are not unique between makers, so identify a part by package, '
              'code and maker\'s logo together, from the marking tables in the makers\' datasheets. A date code, '
              'often year and week, may sit beside it, and can look like a part number. Diodes mark the cathode '
              'with a band; other parts mark pin 1 with a dot, notch or bevel.'),
            p('Pin orders differ even between equivalent parts. Looking at the flat face of a TO-92 with its leads '
              'down, a 2N3904 reads E, B, C and a BC547 reads C, B, E: the same job, reversed. Most SOT-23 '
              'transistors put the base or gate at pin 1, emitter or source at pin 2 and collector or drain at '
              'pin 3, but not all. MOSFETs in TO-220 usually read G, D, S with the tab on the drain, bipolar ones '
              'B, C, E with the tab on the collector. Check the datasheet every time, and see '
              + link('10-pcb', 'footprints', 'PCB design') + ' for footprints.'),
            p('Popular power parts are counterfeited and remarked. Buy from authorised distributors; a part that '
              'arrives from elsewhere can be checked by measuring its on-resistance, gate charge or gain against '
              'the datasheet.'),
            table(['Part', 'Kind', 'Ratings', 'Typical use'],
                  ['1N4148', 'small-signal diode', '100 V, 200 mA, 4 ns', 'signals, clamps'],
                  ['1N4007', 'rectifier', '1000 V, 1 A, slow', 'mains rectifiers, reverse-polarity guard'],
                  ['1N5819, SS34', 'Schottky', '40 V; 1 A axial, 3 A in SMA or SMC', 'low-voltage supplies, '
                   'freewheeling'],
                  ['BAT54', 'small Schottky', '30 V, 200 mA, SOT-23', 'clamps, OR-ing small supplies'],
                  ['BZX84C5V1, 1N4733A', 'Zener', '5.1 V; 0.3 W in SOT-23, 1 W axial', 'references, clamps'],
                  ['SMBJ28A', 'TVS', '28 V stand-off, 600 W', 'a 24 V line at the connector'],
                  ['2N3904, 2N3906', 'NPN and PNP', '40 V, 200 mA', 'small switches and amplifiers'],
                  ['BC547, BC557', 'NPN and PNP', '45 V, 100 mA, gain graded A, B, C', 'small switches and '
                   'amplifiers'],
                  ['TIP120', 'NPN Darlington', '60 V, 5 A, TO-220', 'solenoids, small motors'],
                  ['ULN2003', 'seven Darlingtons', '50 V, 500 mA each, diodes inside', 'relays, steppers, lamps'],
                  ['2N7002, BSS138', 'small N-MOSFET', '60 V and 50 V, a few hundred mA', 'level shifting, small '
                   'loads'],
                  ['AO3400', 'N-MOSFET', '30 V, 5.7 A, SOT-23', 'LED strips, small motors'],
                  ['IRLZ44N', 'logic-level N-MOSFET', '55 V, tens of A, TO-220', 'motors, heaters'],
                  ['PC817', 'phototransistor optocoupler', 'CTR 50 to 600 %, 5 kV', 'isolated logic, supply '
                   'feedback'],
                  ['6N137', 'logic optocoupler', '10 Mbit/s', 'isolated serial links'],
                  ['MOC3021, MOC3041', 'optotriac', 'random phase; zero crossing', 'firing a mains triac'],
                  ['BT136', 'triac', '600 V, 4 A', 'small mains loads'],
                  ['BT151', 'SCR', '12 A rms', 'crowbars, controlled rectifiers'],
                  ['DB3', 'diac', 'about 32 V', 'triggering a triac in a dimmer'], wide=True),
        ]),
        ('choosing', 'Choosing a part', [
            ol('<em>The job</em>: carry a signal, rectify, clamp, switch, amplify or isolate. That picks the '
               'family.',
               '<em>Voltage</em>: the highest the part will see, spikes and ringing included, with margin, often '
               '20 to 50 % and more on the mains.',
               '<em>Current</em>: the rms for heating, the peak for pulses and the safe operating area, the surge '
               'at start-up and in faults.',
               '<em>Losses</em>: conduction, switching, recovery, leakage and gate drive, at the hot junction '
               'temperature.',
               '<em>Heat</em>: from the losses through the thermal resistances to the hottest air; that picks the '
               'package and heatsink.',
               '<em>Speed</em>: recovery and switching times, gate charge against the driver, dead time.',
               '<em>Drive</em>: the gate voltage available, the base current, the LED current, and isolation where '
               'the driver floats.',
               '<em>Protection</em>: clamps, snubbers, current limits, and what happens when the load is shorted.',
               '<em>Isolation and safety</em>: creepage, clearance, ratings and approvals for anything touching '
               'the mains.',
               '<em>Supply</em>: second sources, availability, counterfeits, and AEC-Q101 qualification for '
               'vehicles.'),
            table(['Fault', 'Usual causes'],
                  ['MOSFET runs hot though it should not', 'slow gate drive from a logic pin; gate voltage too low for '
                   'its rating; on-resistance taken at 25 °C instead of hot'],
                  ['MOSFET dies the first time a solenoid or motor turns off', 'no clamp: avalanche energy beyond '
                   'its rating'],
                  ['both switches of a half bridge fail together', 'shoot-through: too little dead time, or a fast '
                   'drain turning the off switch on'],
                  ['ringing and interference at every edge', 'diode recovery, very fast edges, a large loop; add gate '
                   'resistance, a snubber, or a soft-recovery, Schottky or SiC diode'],
                  ['Schottky diode fails when hot', 'leakage running away at high reverse voltage and temperature'],
                  ['triac turns on by itself, or will not turn off with a motor', 'static or commutating dV/dt; '
                   'needs a snubber or a three-quadrant triac'],
                  ['an isolated link fails after a few years', 'the optocoupler\'s CTR fell as its LED aged; designed '
                   'to the typical CTR'],
                  ['one of several paralleled transistors dies', 'current hogging: no ballast for bipolar parts or '
                   'linear MOSFETs'],
                  ['Zener regulator drifts', 'dynamic resistance and temperature drift; a voltage far from 6 V'],
                  ['TVS fails short', 'a surge beyond its rating; it protected the circuit once, so fuse it'],
                  ['the marking matches but the part does not behave', 'a counterfeit, or another maker\'s part with '
                   'the same code']),
            p('These figures are typical, not limits. The datasheet of the part in hand is the final word.'),
        ]),
    ]
