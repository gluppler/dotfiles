
from books import AOE, BOGATIN, OTT, sources
from page import code_set, eq, fig, link, ol, p, table

NAME = '15-capacitors'
TITLE = 'Capacitors'
LEDE = ('The part found beside every chip and in every power supply, in all its kinds: how capacitors are built, '
        'what ceramic, film, electrolytic and supercapacitors are each good for, the surprises of each, their '
        'behaviour at high frequency, decoupling, energy storage, capacitors across the mains, and how to read '
        'their markings.')

# Greys for the materials in the drawings.

# The DC bias curve of a 10 µF 6.3 V X5R 0603 part, as in the ceramic program: percent left against volts.


from capacitors_figs import construction, ceramic_curves, life_figure, model, antiresonance, mounting, mains_filter, reservoir, packages


def sections():
    out = [
        ('basics', 'What a capacitor is', [
            p('A capacitor is two conductors kept apart by an insulator, the <em>dielectric</em>. Put a voltage '
              'across it and charge gathers, +Q on one conductor and −Q on the other, in proportion to the voltage. '
              'The ratio is the capacitance, measured in farads: one farad holds one coulomb per volt. Practical '
              'parts run from a fraction of a picofarad to thousands of farads.'),
            eq(r'q = C\,v \qquad i = C\,\frac{dv}{dt} \qquad W = \tfrac{1}{2}\,C\,v^2'),
            p('No current passes through the dielectric, yet current flows in the wires whenever the voltage '
              'changes: charge leaves one plate as much arrives on the other, so a capacitor blocks a steady '
              'voltage and passes changes. The faster the change, the larger the current. The voltage across a '
              'capacitor cannot jump, because that would take an infinite current, and the energy put in is kept '
              'in the electric field between the conductors and given back on discharge, not turned into heat.'),
            p('For two flat plates of area A, a distance d apart, with a dielectric whose relative permittivity '
              'is ε<sub>r</sub>, the capacitance is $C = \\varepsilon_0 \\varepsilon_r A / d$, where ε₀ is '
              '8.854 pF/m. Large values need a large area, a thin gap and a dielectric with a high '
              'permittivity, and every kind of capacitor is a different way of getting those three.'),
            table(['Dielectric', 'ε<sub>r</sub>, roughly', 'Found in'],
                  ['vacuum, air', '1', 'variable and vacuum capacitors'],
                  ['PTFE', '2.1', 'precision and RF capacitors'],
                  ['polypropylene', '2.2', 'film capacitors'],
                  ['polyester (PET)', '3.3', 'film capacitors'],
                  ['FR-4 board laminate', '4.3', 'the capacitance between board planes'],
                  ['mica', '6 to 7', 'silver mica capacitors'],
                  ['aluminium oxide', '9 to 10', 'aluminium electrolytics'],
                  ['tantalum pentoxide', '27', 'tantalum capacitors'],
                  ['class 1 ceramic', '10 to 100 or so', 'C0G multilayer capacitors'],
                  ['class 2 ceramic (barium titanate)', '1000 to 15 000', 'X7R, X5R and Y5V capacitors']),
            p('In parallel, capacitances add, because the charges add at one voltage. In series, the same '
              'charge sits on each, so their reciprocals add, and the smallest takes the largest share of the '
              'voltage. With a steady voltage across a series string the leakage of each part decides the share '
              'instead, which is why stacked capacitors get a balancing resistor across each.'),
            eq(r'C_{par} = C_1 + C_2 + \cdots \qquad \frac{1}{C_{ser}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots '
               r'\qquad V_1 = V\,\frac{C_2}{C_1 + C_2}', 'Series and parallel capacitors',
               'V₁: the share of V across C₁ when two are in series'),
            p('Charging through a resistor, the time constant and the impedance $1/j\\omega C$ are worked through in '
              + link('03-ac', 'capacitors', 'AC circuits') + '. This chapter is about the parts themselves.'),
            code_set('charge', 'Three pairs of plates; the charge and energy in four capacitors; the current to '
                     'swing a load; and two capacitors in parallel and in series.'),
            table(['Job', 'What matters most', 'Usual choice'],
                  ['decoupling beside a chip', 'low inductance, low ESR', 'X7R or X5R multilayer ceramic'],
                  ['bulk storage on a supply', 'capacitance, ripple current, life', 'aluminium electrolytic or polymer'],
                  ['coupling a signal, blocking DC', 'stable value, low distortion', 'film, C0G, or electrolytic at low '
                   'frequency'],
                  ['timing, filters, oscillators', 'stable value with temperature and time', 'C0G or polypropylene'],
                  ['snubbers and pulses', 'pulse current, dV/dt', 'polypropylene film and foil'],
                  ['across the mains', 'safety approval', 'X and Y class parts'],
                  ['hold-up and backup', 'energy', 'electrolytic or supercapacitor'],
                  ['sample and hold, integrators', 'low dielectric absorption', 'polypropylene, PTFE or C0G']),
        ]),
        ('inside', 'How they are built', [
            fig(construction(), 'Left: a multilayer ceramic capacitor in section. Right: an aluminium electrolytic, '
                'its wound element and the layers of the roll.'),
            p('A <em>multilayer ceramic capacitor</em>, or MLCC, is made from thin sheets of ceramic powder in a '
              'binder. Each sheet is printed with an electrode of metal ink, nickel in most modern parts and '
              'palladium-silver in older and some high-reliability ones; the sheets are stacked with the '
              'electrodes offset left and right in turn, pressed, cut into chips and fired at about 1100 to '
              '1300 °C into one solid block. Copper or silver is put on the two ends, then a nickel barrier, then '
              'tin for soldering. Each end joins every other electrode, so n electrodes make n − 1 capacitors in '
              'parallel.'),
            eq(r'C = \varepsilon_0\,\varepsilon_r\,\frac{A\,(n - 1)}{d}', 'Multilayer capacitance',
               'A: the overlap of neighbouring electrodes; d: the thickness of one dielectric layer'),
            p('The large values come from many very thin layers: a 10 µF part in an 0603 body has hundreds of '
              'layers each about a micrometre thick. The voltage rating sets how thin a layer may be, so high '
              'capacitance and high voltage pull against each other in a given size, and a thin layer at its '
              'rating carries several volts per micrometre, a strong field. That field is what makes the high-'
              'permittivity ceramics lose value under DC, as the next sections show.'),
            p('<em>Film capacitors</em> wind or stack a plastic film between two electrodes. In film-and-foil '
              'parts the electrodes are separate metal foils, which carry large pulse currents. In metallised '
              'film parts the electrode is metal evaporated onto the film, only tens of nanometres thick, which '
              'makes them smaller and <em>self-healing</em>: a breakdown through a weak spot vaporises the thin '
              'metal around it and isolates it, costing a tiny piece of capacitance instead of a short. Their '
              'ends are sprayed with metal so every turn of the electrode joins the lead, which keeps the '
              'inductance low. On leaded film capacitors a band or dot often marks the lead joined to the '
              'outermost foil: connect that end to ground or the quieter side, so the outer foil shields the '
              'rest.'),
            p('An <em>aluminium electrolytic</em> starts from a foil of very pure aluminium, etched until its '
              'surface is tens of times its flat area. An oxide layer is grown on it electrochemically, '
              '<em>formed</em>, at a voltage above the part\'s rating; the oxide is the dielectric, and its '
              'thickness grows with the forming voltage, about 1.4 nm per volt. The other electrode is a liquid '
              'electrolyte soaked into a paper separator, reached through a second, cathode foil. The roll goes '
              'into a can, sealed with rubber, whose top is scored to split open safely if gas builds up '
              'inside.'),
            eq(r'd \approx 1.4\,\mathrm{nm/V} \times V_f \qquad C = \varepsilon_0\,\varepsilon_r\,\frac{A_{etched}}{d}',
               'Anodic oxide', 'V_f: the forming voltage; A_etched: the true area of the etched foil'),
            p('Low-voltage foils can be etched finer, and their oxide is thinner, so capacitance per volume falls '
              'steeply with the voltage rating. A <em>tantalum</em> capacitor uses a sintered pellet of tantalum '
              'powder, a sponge of enormous area, with tantalum pentoxide grown on it and either manganese '
              'dioxide or a conductive polymer filling the pores as the cathode, then graphite, silver and a '
              'moulded case. <em>Polymer aluminium</em> parts replace the liquid with a conductive polymer, and '
              '<em>hybrids</em> add a little liquid to a polymer part so the oxide can repair itself.'),
            p('A <em>supercapacitor</em>, or electric double-layer capacitor, has no dielectric layer in the usual '
              'sense. Two electrodes of activated carbon, with a surface of a thousand square metres or more per '
              'gram, sit in an electrolyte; charge is held in a layer of ions a few nanometres from the carbon '
              'surface. The tiny gap and huge area give farads in a small can, but the electrolyte breaks down '
              'above about 2.5 to 3 V, so one cell is a low-voltage part.'),
            code_set('mlcc', 'How many layers three ceramic parts need, the stack height and the field in each '
                     'layer at the rated voltage; then aluminium oxide for four forming voltages.'),
        ]),
        ('kinds', 'The kinds and where each belongs', [
            table(['Kind', 'Values', 'Voltage', 'Strengths', 'Weaknesses', 'Used for'],
                  ['C0G (NP0) ceramic', '0.1 pF to about 0.1 µF', '6.3 V to kV', 'stable, low loss, no ageing or '
                   'bias effect', 'small values', 'timing, filters, RF, oscillators'],
                  ['X7R, X5R ceramic', '100 pF to 100 µF and more', '4 V to kV', 'small, cheap, low ESR and ESL',
                   'value falls with bias, temperature and time; cracks; sings', 'decoupling, bulk on small supplies'],
                  ['Y5V, Z5U ceramic', 'to tens of µF', 'low', 'smallest', 'value swings by tens of percent',
                   'non-critical bypass, now rarely'],
                  ['polypropylene film', '100 pF to tens of µF', '63 V to kV', 'very low loss and absorption, pulse '
                   'strength', 'large', 'audio, snubbers, resonant converters, mains'],
                  ['polyester film', '1 nF to 10 µF', '50 V to 630 V', 'small for a film, cheap', 'more loss and '
                   'drift than polypropylene', 'general coupling and filtering'],
                  ['PPS, PEN film', '100 pF to a few µF', '16 V to 250 V', 'surface mount, stable (PPS)', 'cost',
                   'precision filters in SMD'],
                  ['silver mica', '1 pF to 10 nF', 'hundreds of V', 'stable, low loss', 'large, costly',
                   'RF tuned circuits'],
                  ['aluminium electrolytic', '0.1 µF to 1 F', '4 V to 600 V', 'most capacitance per cost',
                   'ESR, wears out, polarised', 'bulk supply storage, reservoirs'],
                  ['aluminium polymer', '1 µF to a few mF', '2 V to about 100 V', 'low ESR, long life', 'leakage, '
                   'voltage range', 'converter inputs and outputs'],
                  ['tantalum, MnO₂', '0.1 µF to 1 mF', '2 V to 50 V', 'compact, stable', 'fails short, can burn; '
                   'surge limits', 'older designs, military'],
                  ['tantalum, polymer', '1 µF to 1 mF', '2 V to 63 V', 'low ESR, benign failure', 'voltage derating, '
                   'cost', 'compact supply filtering'],
                  ['supercapacitor', '0.1 F to 3000 F', '2.5 V to 3 V a cell', 'huge capacitance, endless '
                   'cycles', 'low voltage, ESR, self-discharge', 'hold-up, backup, peak power'],
                  ['silicon (thin film on silicon)', '1 pF to a few µF', 'low', 'very stable, thin, low ESL',
                   'cost', 'RF, optical modules, inside packages'], wide=True),
            p('The rough rule: ceramic for anything small and fast, film where the value must be exact and the '
              'loss low, electrolytic where many microfarads are needed cheaply, and supercapacitors where energy '
              'matters more than voltage. No single kind is good across the whole frequency range, which is why '
              'supplies pair a large electrolytic with small ceramics beside the load.'),
        ]),
        ('ceramic', 'Ceramic capacitors and their surprises', [
            p('Ceramic dielectrics fall into two classes. <em>Class 1</em> ceramics are paraelectric: their '
              'permittivity is modest and changes in a straight line with temperature, by a stated amount. Their '
              'EIA code is a letter for the coefficient, a digit for its multiplier and a letter for the '
              'tolerance: C0G is 0 ± 30 ppm/°C, the steadiest and the commonest; U2J is −750 ± 120 ppm/°C, for '
              'compensating a circuit that drifts the other way. Class 1 parts do not age, keep their value '
              'under DC and lose almost nothing per cycle.'),
            p('<em>Class 2</em> ceramics are ferroelectric, mostly barium titanate, whose permittivity is in the '
              'thousands. That buys the large values, at the price of a value that moves with temperature, '
              'with the voltage across it and with time. Their EIA code gives the coldest and hottest working '
              'temperatures and how far the value may move between them, relative to its value at 25 °C.'),
            table(['First letter: low end', 'Digit: high end', 'Last letter: change allowed'],
                  ['X: −55 °C', '4: +65 °C, 5: +85 °C', 'P: ±10 %, R: ±15 %'],
                  ['Y: −30 °C', '6: +105 °C, 7: +125 °C', 'S: ±22 %, T: +22/−33 %'],
                  ['Z: +10 °C', '8: +150 °C, 9: +200 °C', 'U: +22/−56 %, V: +22/−82 %']),
            fig(ceramic_curves(), 'Left: the change with temperature, inside each code\'s limits. Right: the value '
                'left under DC bias for two parts of the same nominal 10 µF; C0G stays flat in both.'),
            p('X7R therefore works from −55 to 125 °C within ±15 %, X5R to 85 °C within ±15 %, and Y5V from −30 '
              'to 85 °C anywhere between +22 % and −82 %. The temperature code says nothing about the voltage '
              'effect, which is usually the larger one.'),
            p('<em>DC bias</em>: the permittivity of a ferroelectric ceramic falls as the field across it grows. A '
              'part in a small case with a low voltage rating has the thinnest layers and so the strongest field, '
              'and may keep only a third of its value at its rated voltage. The same nominal value in a larger '
              'case or a higher rating keeps much more. Read the maker\'s bias curve for the exact part; the '
              'rating on the reel tells nothing about it.'),
            p('<em>Ageing</em>: after a class 2 ceramic is heated above its Curie point, about 125 °C, and cools, '
              'its crystal domains slowly settle and its value falls by a fixed share for every tenfold of time. '
              'Soldering resets the clock. Makers state the value at a reference age, often 1000 hours, and give '
              'the rate per decade, typically 1 to 2 % for X7R and several percent for Y5V.'),
            eq(r'C(t) = C_{1\,h}\left(1 - \frac{k}{100}\,\log_{10}\frac{t}{1\,\mathrm{h}}\right)', 'Ceramic ageing',
               'k: the ageing rate in percent per decade of hours since the part was last heated'),
            p('<em>Sound</em>: class 2 ceramics are piezoelectric. A ripple at audio frequencies, from a converter '
              'skipping pulses or from an audio amplifier\'s supply, makes them flex and the board sing; and '
              'vibration makes them generate voltage, so they are microphonic in sensitive circuits. In audio '
              'signal paths use C0G or film; on supplies that sing, use smaller parts, parts with soft '
              'terminations, or a different kind.'),
            p('<em>Cracking</em>: ceramic is brittle, and an MLCC soldered to a board bends with it. Flexing when '
              'the board is broken out of its panel, screwed down, or has a connector pressed in cracks the '
              'ceramic, usually from the edge of a termination inwards. The part may still work, then fail short '
              'months later when damp and voltage find the crack, and a short across a battery can start a fire. '
              'Keep large MLCCs away from board edges, screws and press-fit parts, turn them parallel to any break '
              'line, use flexible-termination parts, or on battery rails use two in series or parts built to fail '
              'open. Thermal shock from a soldering iron cracks them too.'),
            code_set('ceramic', 'The class 2 codes decoded; ageing over 1000 hours and ten years; a 10 µF X5R part '
                     'under three bias voltages; and the worst case adding all of them.'),
        ]),
        ('electrolytic', 'Electrolytic capacitors', [
            p('The oxide of an electrolytic forms only on the anode, so the part is <em>polarised</em>. A reverse '
              'voltage of more than about a volt dissolves the oxide, a large current flows, the part heats, '
              'gas builds up and the vent splits or the can bursts. A non-polar electrolytic has two anode foils; '
              'two equal polarised parts in series, back to back, act as one non-polar part of half the '
              'capacitance and the voltage rating of one.'),
            p('The liquid electrolyte has resistance, so a wet aluminium part has a much larger ESR than a ceramic '
              'or polymer one, and the electrolyte thickens in the cold: ESR may rise ten to a hundred times at '
              '−40 °C. ESR, with the ripple current through it, heats the core.'),
            eq(r'\Delta T = I_{ripple}^2 \times ESR \times \theta', 'Ripple heating',
               'θ: the thermal resistance from the core to the air, in °C/W'),
            p('Ripple current ratings are given at 100 or 120 Hz, the ripple of a full-wave rectifier, and at '
              '100 kHz for switching supplies, with multipliers for other frequencies and temperatures. They '
              'usually allow a core rise of a few degrees.'),
            p('A wet electrolytic <em>wears out</em>: its electrolyte slowly escapes through the seal. Its life is '
              'rated in hours at its maximum temperature, from 1000 to over 10 000 hours at 85, 105 or 125 °C; at '
              'the end of it the capacitance has fallen by 20 to 30 %, the ESR has doubled or tripled, or the '
              'leakage has risen past its limit. The rate of loss roughly doubles for every 10 °C hotter, so a '
              'part run cooler lasts far longer. Polymer parts have no liquid to lose; their life follows a '
              'gentler rule, about ten times longer for every 20 °C cooler.'),
            eq(r'L = L_0 \times 2^{(T_0 - T)/10} \qquad L_{polymer} = L_0 \times 10^{(T_0 - T)/20}',
               'Electrolytic life', 'L₀: the rated life at the rated temperature T₀; T: the core temperature'),
            fig(life_figure(), 'Left: the same 2000 h, 105 °C rating, wet and polymer, against core temperature. '
                'Right: how ESR moves with temperature, relative to 25 °C.'),
            p('Electrolytics leak a small direct current, highest just after voltage is applied and falling over '
              'minutes as the oxide settles. A common specification is the larger of 0.01 C V microamps, with C '
              'in microfarads and V in volts, and 3 µA, after a few minutes. After long storage without voltage '
              'the oxide weakens and the first leakage is high; old parts are <em>reformed</em> by bringing them '
              'up slowly through a resistor.'),
            eq(r'I_{leak} \le \max(0.01\,C\,V,\ 3)\ \mu\mathrm{A}', 'Electrolytic leakage',
               'C in µF, V in volts: a typical limit after a few minutes at rated voltage'),
            p('Wet aluminium parts gain nothing from running far below their rating: 80 to 90 % of it is a sensible '
              'working voltage. <em>Solid tantalum</em> with manganese dioxide is different: it is more reliable '
              'the further it is derated, to 70 % or less, and to half its rating on low-impedance supply rails, '
              'because a surge of current through a weak spot heats it and the manganese dioxide gives up oxygen. '
              'It then fails short and can burn. Limit the surge at switch-on, or use polymer tantalum, which '
              'fails more gently and needs only a 10 to 20 % margin.'),
            table(['Kind', 'Wear-out', 'Overstress'],
                  ['wet aluminium', 'capacitance falls, ESR rises, as it dries', 'vents; reverse voltage or '
                   'overheating can burst it'],
                  ['aluminium polymer', 'very slow; leakage may rise', 'short, then often opens'],
                  ['tantalum, MnO₂', 'stable', 'short circuit, may ignite'],
                  ['tantalum, polymer', 'stable', 'short, usually without flame']),
            code_set('lifetime', 'Wet and polymer lives against core temperature; how ripple current eats into '
                     'the life of a part at 65 °C; and the leakage limit for three parts.'),
        ]),
        ('film', 'Film, mica and glass', [
            table(['Film', 'ε<sub>r</sub>', 'Loss, tan δ at 1 kHz', 'Tempco', 'Notes'],
                  ['polypropylene (PP)', '2.2', 'about 0.0002', 'about −200 ppm/°C', 'lowest loss and absorption; '
                   'pulses, audio, AC'],
                  ['polyester (PET)', '3.3', 'about 0.005', 'about +400 ppm/°C', 'compact, cheap, general use'],
                  ['polyphenylene sulfide (PPS)', '3.0', 'about 0.0015', 'very small', 'stable; survives reflow'],
                  ['polyethylene naphthalate (PEN)', '3.0', 'about 0.004', 'about +200 ppm/°C', 'SMD, hotter than PET'],
                  ['polystyrene, polycarbonate', '2.5, 2.8', 'very low', 'small', 'excellent, but no longer made '
                   'in quantity']),
            p('Film capacitors are the choice where the value must stay put and the loss must be small. Their '
              'value changes little with voltage and not at all with age, and polypropylene\'s tiny loss lets it '
              'carry large AC currents in snubbers, resonant converters and motor runs. A film part\'s pulse '
              'rating is given as a largest dV/dt; the current $C\\,dV/dt$ has to pass the contacts between the '
              'film\'s metal and the sprayed ends, and film-and-foil parts take the most.'),
            p('<em>Dielectric absorption</em>: discharge a capacitor briefly, open the short, and some voltage '
              'creeps back, as charge soaked into the dielectric returns. It is a small fraction for '
              'polypropylene, polystyrene, PTFE and C0G, more for polyester and X7R, and several percent for '
              'electrolytics. It spoils sample-and-hold circuits, integrators and precise timers, so those use '
              'the low-absorption kinds. It also lets a large high-voltage capacitor recharge itself to a '
              'dangerous voltage after being discharged, which is why such parts are stored with their '
              'terminals shorted.'),
            p('<em>Silver mica</em> capacitors are stable, low in loss and good to hundreds of volts, for RF tuned '
              'circuits and precision filters; <em>glass</em> and <em>porcelain</em> capacitors serve the same '
              'role at high power and frequency. Metallised films heal themselves, but each healing removes a '
              'little electrode, and damp corrodes the thin metal: a film capacitor across a damp mains supply '
              'can lose much of its value over years.'),
        ]),
        ('mains', 'Capacitors across the mains', [
            fig(mains_filter(), 'An input filter of the usual shape. The common-mode choke and the Y capacitors '
                'stop noise flowing out on line and neutral together; the X capacitors short noise between them.'),
            p('Capacitors connected to the mains must be <em>safety rated</em> under IEC 60384-14 and the '
              'approvals marked on them. <em>Class X</em> parts go across the line, from line to neutral, where '
              'a failure cannot give anyone a shock but could start a fire; X2 is rated for impulses up to '
              '2.5 kV and is the usual choice in mains equipment, X1 for up to 4 kV. <em>Class Y</em> parts go from '
              'the line to earth or to anything a person may touch, where a short would be dangerous; Y1 is for '
              'double or reinforced insulation and 8 kV impulses, Y2 for basic insulation and 5 kV. Never '
              'substitute an ordinary capacitor of the same value.'),
            p('An X capacitor keeps its charge when the plug is pulled, and the pins of the plug are then live. A '
              'bleeder resistor across it drains the charge. The older IEC 60950-1 asked for a time constant '
              'of one second at most where more than 0.1 µF sits across the line of plug-in equipment; its '
              'successor, IEC 62368-1, limits the voltage left at the pins a short time after unplugging. The '
              'bleeder wastes power all the time it is connected, so use the largest value that meets the rule, '
              'split it into two or more resistors in series for the voltage, or use a discharge chip that '
              'connects a bleeder only when the mains disappears.'),
            eq(r'V(t) = V_0\,e^{-t/RC} \qquad RC \le 1\ \mathrm{s}', 'Bleeder discharge',
               'V₀: the peak mains voltage, 325 V for 230 V mains'),
            p('A Y capacitor passes a small mains current into the earth wire all the time. If the earth is '
              'missing, that current flows through whoever touches the case, so the standards cap it: around '
              '3.5 mA for earthed plug-in equipment, a quarter of a milliamp for double-insulated equipment with '
              'no earth, and far less for medical equipment touching a patient. That limit caps the Y '
              'capacitance at a few nanofarads.'),
            eq(r'I = 2\pi f\,C_Y\,V', 'Earth leakage', 'f: the mains frequency; V: the mains voltage'),
            code_set('mains', 'A 470 nF X2 part with three bleeders against the one-second rule, and the earth '
                     'leakage through three Y2 values at 230 V, 50 Hz.'),
        ]),
        ('frequency', 'ESR, ESL and self-resonance', [
            fig(model(), 'The model, and |Z| against frequency for five parts: three ceramics, and 100 µF as a wet '
                'aluminium electrolytic (wet Al) and as a polymer part. Each dips to its ESR at its own resonance; '
                'above it, all rise together along their inductance.'),
            p('A real capacitor has inductance in series, the ESL, from the current path through its terminations '
              'and electrodes, and resistance in series, the ESR, from its electrodes, contacts and the losses of '
              'its dielectric. A large resistance across it stands for leakage. With frequency the reactance of '
              'the capacitance falls and that of the inductance rises; where they are equal they cancel.'),
            eq(r'Z = ESR + j\left(\omega\,ESL - \frac{1}{\omega C}\right)', 'Capacitor impedance',
               'ω = 2πf; the leakage resistance matters only at very low frequencies'),
            eq(r'f_0 = \frac{1}{2\pi\sqrt{ESL \times C}}', 'Self-resonance',
               '10 nF with 1 nH resonates at 50.3 MHz'),
            p('Below its self-resonant frequency a capacitor behaves as one. At resonance only the ESR is left, '
              'so its impedance there is lower than an ideal capacitor\'s would be. Above it the part is an '
              'inductor, and its value no longer matters: two parts of the same size and mounting have the same '
              'impedance there whatever their capacitance, and the only way to lower it is to lower the '
              'inductance. That is the first rule of decoupling.'),
            p('The inductance belongs to the current loop: the length of the part, its width and how it is '
              'mounted. A <em>reverse-geometry</em> part, such as 0306, carries the current across its short '
              'side and has about half the ESL of the usual shape; <em>interdigitated</em> parts with many '
              'terminals, and <em>three-terminal</em> parts that pass the supply through and offer two paths to '
              'ground, go lower still. A <em>feed-through</em> capacitor, mounted through a metal wall, puts its '
              'capacitance between its lead and its case: there is no lead to ground at all, and the lead\'s own '
              'inductance becomes part of a T-shaped low-pass filter, so it works far into the hundreds of '
              'megahertz.'),
            p('The loss per cycle is the dissipation factor, the ratio of ESR to the capacitor\'s reactance, the '
              'reciprocal of its Q. Datasheets give it at 120 Hz for electrolytics and at 1 kHz for ceramics and '
              'films: about 0.1 % for C0G, a few percent for X7R and X5R, and 0.02 % for polypropylene.'),
            eq(r'\tan\delta = \omega\,C\times ESR = \frac{1}{Q}', 'Dissipation factor',
               'the ratio of energy lost to energy stored, per radian of a cycle'),
            code_set('impedance', 'The resonant frequency and |Z| of six parts across five decades, with whether '
                     'each is still capacitive; and the dissipation factor of two 100 µF parts.'),
        ]),
        ('decoupling', 'Decoupling and bulk capacitance', [
            p('A digital chip draws its current in pulses each time its logic switches, far faster than a '
              'regulator can respond and faster than the supply\'s wiring inductance allows. Capacitors beside '
              'the chip supply those pulses, so the rail stays steady and the fast current flows round a small '
              'loop instead of through the whole board, where it would radiate and disturb other circuits. The '
              'placement on the board is in ' + link('10-pcb', 'decoupling', 'PCB design') + '; here is the '
              'sizing.'),
            p('First, enough charge: a current step ΔI lasting Δt, with the rail allowed to fall by ΔV, needs at '
              'least'),
            eq(r'C \ge \frac{\Delta I\,\Delta t}{\Delta V}', 'Decoupling charge',
               'for one edge, Δt is the switching time; for the bulk, the time the regulator takes to respond'),
            p('1 A for 1 ns with 50 mV allowed needs 20 nF; but holding a chip up for the microseconds a '
              'regulator needs takes hundreds of microfarads. The capacitance between a pair of power and ground '
              'planes is small by comparison, about 100 pF per square inch at a 0.25 mm spacing, enough for well '
              'under a nanosecond: planes help at the highest frequencies but cannot decouple a chip alone.'),
            p('Second, a low enough impedance across the frequencies the chip\'s current contains. The usual '
              'target is the allowed ripple divided by the current step; since about half the energy of an edge '
              'lies below the frequency $1/\\pi t_r$, the target may be relaxed by a factor k of about 2 and '
              'allowed to rise above that frequency. Equal capacitors in parallel multiply the capacitance and '
              'divide the inductance, so the number needed follows from the inductance of each as mounted.'),
            eq(r'Z_t = \frac{k\,\Delta V}{\Delta I} \qquad n \ge \frac{2\,L}{Z_t\,t_r}', 'Target impedance',
               'L: the inductance of one capacitor with its mounting; t_r: the rise time of the logic'),
            p('That works only if the capacitors share the current, which needs equal values, and if each has its '
              'own path to the chip: parts placed in a tight cluster couple magnetically and their inductances no '
              'longer divide.'),
            fig(antiresonance(), 'Left: two branches, each a capacitor with 1 nH and 10 mΩ. Right: 1 µF with 10 nF '
                'against two of 1 µF. The mixed pair dips twice but peaks at 2.4 Ω between.'),
            p('Mixing values, a large capacitor for low frequencies and a small one for high, is common and '
              'risky. Between the two resonances the large part has already turned inductive while the small '
              'one is still capacitive, and an inductor in parallel with a capacitor resonates: the impedance '
              'peaks, sometimes above the impedance of either part alone. The peak falls where the loop through '
              'both branches resonates.'),
            eq(r'f_{ar} = \frac{1}{2\pi\sqrt{(L_1 + L_2)\,\dfrac{C_1 C_2}{C_1 + C_2}}}', 'Anti-resonance',
               'its height is roughly the reactance of either branch there squared, over the sum of their ESRs'),
            p('With several values a decade apart there is a peak between each pair, and a clock harmonic that '
              'lands on one is amplified rather than suppressed. Many capacitors of one value avoid the peaks. '
              'Where values must be mixed, ESR damps the peaks, so a lossy bulk capacitor, or a part with a '
              'controlled ESR, helps; and the impedance should be checked across the band, not just at the '
              'dips.'),
            fig(mounting(), 'Four ways of mounting the same 0402 part, in section; the upper plane is power, the '
                'lower ground. The inductance follows the area enclosed between the part, its vias and the '
                'planes.'),
            p('Above resonance the inductance decides everything, and much of it is not in the part but in its '
              'mounting: the tracks to the vias, the vias, and the depth of the planes. The same part may show '
              'almost 3 nH on thin tracks to distant vias and under 0.5 nH with several vias at its pads. Hence: '
              'the smallest practical case, then the largest value made in that case, since a smaller value '
              'buys nothing at high frequency and loses at low; vias at or beside the pads, or in them; more '
              'than one via per pad on fast parts; and planes close beneath the surface layer.'),
            p('Use at least two capacitors on a small chip, at opposite sides, and one per side on a square '
              'package. Their two loops carry current in opposite senses and cancel each other\'s field, and '
              'between them the ground under the chip stays quiet. Processors and FPGAs need tens to hundreds, '
              'designed from their target impedance.'),
            p('Bulk capacitors, electrolytic or polymer, sit where power enters the board and near each regulator. '
              'Their ESR earns its keep: it damps the resonance of the board\'s capacitance with the inductance '
              'of the supply wiring. An input with only low-loss ceramics, plugged into a live supply through a '
              'long cable, rings and can overshoot to nearly twice the supply voltage; an electrolytic beside '
              'the ceramics damps it. Some older linear regulators need an output capacitor whose ESR lies in a '
              'stated window to be stable; check before fitting a ceramic.'),
            code_set('decoupling', 'Sizing for a 4 A step on a 1.0 V rail; what plane capacitance alone can do; '
                     'and the impedance of 1 µF with 10 nF against two of 1 µF across the band.'),
        ]),
        ('storage', 'Storing energy', [
            fig(reservoir(), 'Top: the rectified input (dotted) and the reservoir voltage. Bottom: the diode '
                'current, which flows only near each peak.'),
            p('After a rectifier, a <em>reservoir</em> capacitor holds the output up between the peaks of the '
              'input, sagging by about $\\Delta V \\approx I / 2fC$ for a full-wave rectifier, as '
              + link('04-semiconductors', 'rectifiers', 'Semiconductors') + ' derives. The diodes refill it only '
              'during the short time the input is above it, so the current comes in tall pulses, and the rms '
              'ripple current in the capacitor is often two or three times the load current: it, not the '
              'capacitance, often decides the part.'),
            p('A capacitor charged to $V_1$ and drawn down to $V_2$ gives up the difference of its energies, and '
              'a load can use only the part above the lowest voltage it works from. Drawn to half its voltage, a '
              'capacitor has given up three quarters of its energy.'),
            eq(r't = \frac{C\,(V_1^2 - V_2^2)}{2P} \qquad t = \frac{C\,(V_1 - V_2)}{I}', 'Hold-up time',
               'for a constant power P, as a switching converter draws; for a constant current I'),
            p('Energy grows with the square of the voltage, which is why mains power supplies keep their bulk '
              'capacitor at the full rectified voltage, around 400 V after power-factor correction: a modest '
              'part then carries the supply through a missing half-cycle or more.'),
            p('<em>Supercapacitors</em> store thousands of times more energy than electrolytics of the same size, '
              'though still far less than batteries; in return they charge and discharge in seconds, deliver '
              'very high peak currents and survive hundreds of thousands of cycles. Each cell stands only 2.5 to '
              '3 V, so higher voltages stack cells in series with balancing, resistors or a balancing circuit '
              'across each, because their capacitance and leakage differ and an unbalanced cell is overcharged. '
              'Their ESR, from milliohms to ohms, drops the voltage at once when a load starts; they discharge '
              'themselves over days to weeks; and they age faster when hot or charged to their limit. Lithium-ion '
              'capacitors, a hybrid, reach about 3.8 V a cell and more energy.'),
            p('A discharged supercapacitor looks like a short circuit to whatever charges it, so limit the '
              'charging current. And treat every large capacitor as live: a high-voltage reservoir can hold a '
              'lethal charge long after the supply is switched off. Discharge it through a resistor of suitable '
              'power, never with a screwdriver, and measure before touching.'),
            code_set('holdup', 'Reservoir ripple for three values; the bulk capacitance to carry 100 W through a '
                     '20 ms gap; a clock kept alive by 0.47 F; and a two-cell supercapacitor stack under load.'),
        ]),
        ('marking', 'Values, codes and polarity', [
            fig(packages(), 'Six common bodies. Note that the band on a tantalum chip marks the positive end, '
                'while every mark on an aluminium electrolytic points to the negative one.'),
            p('Capacitor values follow the E series (' + link('14-resistors', 'values', 'Resistors') + '), mostly '
              'E6 and E12; electrolytics mostly E3 and E6: 10, 22, 47. Small parts carry a three-character code '
              'in picofarads, two figures and a power of ten.'),
            eq(r'C = N \times 10^m\ \mathrm{pF}', 'Capacitor code',
               'N: the first two digits; m: the third, where 9 means × 0.1'),
            p('So 104 is 10 × 10⁴ pF, 100 nF; 472 is 4.7 nF; and 100 is only 10 pF, a classic trap. R marks the '
              'decimal point: 4R7 is 4.7 pF. Larger parts print the value in full, often with the unit as the '
              'decimal point: 4µ7 is 4.7 µF, n47 is 0.47 nF, 2p2 is 2.2 pF. A letter after the code gives the '
              'tolerance; small surface-mount ceramics carry no marking at all, so keep them on their reel.'),
            table(['Letter', 'B', 'C', 'D', 'F', 'G', 'J', 'K', 'M', 'Z'],
                  ['Tolerance', '±0.1 pF', '±0.25 pF', '±0.5 pF', '±1 %', '±2 %', '±5 %', '±10 %', '±20 %',
                   '+80/−20 %']),
            p('The picofarad tolerances are for values below about 10 pF, where a percentage would be too small to '
              'make. Surface-mount electrolytics and tantalums often give the voltage as a digit and a letter:'),
            table(['Code', '0G', '0J', '1A', '1C', '1E', '1V', '1H', '2A', '2E', '2W', '2J'],
                  ['Volts', '4', '6.3', '10', '16', '25', '35', '50', '100', '250', '450', '630']),
            p('Polarity marks differ between kinds. An aluminium electrolytic marks its <em>negative</em> lead: a '
              'stripe of minus signs on the sleeve, the shorter lead on a new radial part, the dark segment on '
              'the top of a surface-mount can, whose plastic base is cut away at the corners on the positive '
              'side. A tantalum chip marks its <em>positive</em> end with a band. A board\'s footprint should '
              'print a + by the positive pad, whatever shading it also uses, because the habits of the two kinds '
              'are opposite and a reversed tantalum fails short.'),
            code_set('marking', 'Thirteen codes decoded, the tolerance letters, the voltage codes, and three full '
                     'markings. In Verilog the decoder is hardware: three ASCII characters in, the value out in '
                     'tenths of a picofarad.'),
        ]),
        ('variable', 'Trimmers and tuning', [
            p('A <em>trimmer</em> capacitor turns a rotor plate over a fixed one, changing their overlap, across a '
              'range of a few picofarads to about a hundred, to set an oscillator\'s frequency or tune an RF '
              'filter once in production. Ceramic and film trimmers are the common kinds; air-spaced ones are '
              'for higher Q. Adjust them with an insulated tool, and connect the rotor, which the tool touches, '
              'to the grounded side so the tool itself does not shift the setting.'),
            p('Variable capacitors with many air-spaced plates tuned the old radios, and vacuum ones still tune '
              'high-power transmitters. Small circuits tune electronically instead: a <em>varactor</em> is a '
              'diode whose reverse-biased junction narrows as the voltage across it falls, so its capacitance '
              'follows the tuning voltage, roughly as $C_0 / (1 + V/\\varphi)^{\\gamma}$ with γ between ⅓ and 2 '
              'depending on the doping. Phones use arrays of small capacitors switched in and out, digitally '
              'tuned capacitors, to match their antennas.'),
        ]),
        ('choosing', 'Choosing a capacitor', [
            ol('<em>The job</em>: decoupling, bulk, timing, coupling, snubbing, safety or storage, which sets the '
               'kind (see the table under "What a capacitor is").',
               '<em>The value you will really have</em>: tolerance, then for class 2 ceramics the DC bias, '
               'temperature and ageing; for electrolytics the loss of value with life and cold.',
               '<em>Voltage</em>: with margin, including surges; derate tantalum hard; never reverse an electrolytic.',
               '<em>Ripple current and temperature</em>: the core rise, and the life this gives at the hottest '
               'the board will run.',
               '<em>Frequency</em>: ESR and ESL, the resonance, and the mounting.',
               '<em>Stability and loss</em>: C0G or film where the value sets a frequency or a gain, or a signal '
               'passes through.',
               '<em>Safety</em>: X and Y classes across the mains; bleeders; discharge of anything large.',
               '<em>Mechanics</em>: board flex near large MLCCs, height, vibration, damp; AEC-Q200 for vehicles.'),
            table(['Failure', 'Usual causes'],
                  ['short in an MLCC', 'a crack from board flex or thermal shock, found later by damp and voltage'],
                  ['electrolytic vented or bulged', 'overheating, too much ripple, reverse or excess voltage'],
                  ['ripple rising on a supply over the years', 'an electrolytic drying out: its value falls and ESR rises'],
                  ['tantalum short or fire', 'a surge at switch-on, too little derating, reverse voltage'],
                  ['film capacitor losing value', 'damp corroding metallised film; repeated self-healing'],
                  ['singing board', 'class 2 ceramics flexing under audio-frequency ripple']),
            p('These figures are typical, not limits. The datasheet of the series in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('basics', (f'{AOE} §1.4.1 (pp. 18–21), equations 1.13 to 1.18 and the note on dielectric constants',
                    f'{BOGATIN} ch. 5, §5.1 (pp. 128–129), §5.3 and §5.4 (pp. 131–135)')),
        ('inside', (f'{AOE} §1.4.1 (pp. 18–21)', f'{OTT} §5.1.1 to §5.1.3 (pp. 196–200)')),
        ('kinds', (f'{OTT} §5.1 and figure 5-3 (pp. 194–196)', f'{AOE} §1.4.1 (pp. 20–21)')),
        ('ceramic', (f'{OTT} §5.1.3 (pp. 198–200)',)),
        ('electrolytic', (f'{OTT} §5.1.1 (pp. 196–197) and table 5-1',)),
        ('film', (f'{OTT} §5.1.2 (pp. 197–198)',)),
        ('frequency', (f'{OTT} §5.1 with figures 5-1 and 5-2 (pp. 194–195), §5.1.4 (pp. 200–202) and §5.1.5 '
                       '(pp. 202–203)',)),
        ('decoupling', (f'{OTT} §11.4.2 to §11.4.5 (pp. 437–447), §11.5 to §11.8 (pp. 455–459)',
                        f'{BOGATIN} ch. 5, §5.5 (pp. 135–138)')),
        ('storage', (f'{AOE} §9.12.3 (pp. 688–689)',)),
    ), (f'{AOE}: §1.4.1, "Capacitors", and §9.12.3, "Energy storage in capacitors".',
        f'{OTT}: ch. 5, "Passive components", and ch. 11, "Digital circuit power distribution".',
        f'{BOGATIN}: ch. 5, "The physical basis of capacitance".'),
        'The sections on markings and on mains capacitors follow the published standards they name (IEC 60062 '
        'for codes, EIA-198 for the ceramic classes, IEC 60384-14 for X and Y classes) and common engineering '
        'practice.'))
    return out
