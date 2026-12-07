
from books import AOE, BOGATIN, OTT, sources
from page import code_set, eq, fig, link, ol, p, table

NAME = '16-inductors'
TITLE = 'Inductors, ferrites and transformers'
LEDE = ('The magnetic parts: what inductance is and how a coil stores energy, what a core adds and why it '
        'saturates, the kinds of inductor and how a real one behaves at high frequency, the inductor in a '
        'switching supply, ferrite beads, common-mode chokes, and transformers from the mains to signals, with '
        'their ratings and markings.')

# Greys for the materials in the drawings, fixed so they read the same in both themes.

# The three parts of the realcoil program: name, L, DC resistance, capacitance across the winding.


from inductors_figs import fields, bh, cores, model, skin, ripple, bead_curves, bead_filter, cm_choke, transformer_model, shield, packages


def sections():
    out = [
        ('basics', 'What inductance is', [
            p('A current is always circled by a magnetic field. Inductance measures how much: it is the magnetic '
              'flux that a current threads through its own circuit, per ampere. Its unit, the henry, is one weber '
              'per ampere. Every conductor has some, because every current makes a field; an inductor is a part '
              'shaped to have a lot of it, usually a coil of wire.'),
            p('When the current changes, the flux it makes changes, and a changing flux through a circuit '
              'induces a voltage around that circuit. The induced voltage always pushes against the change: it '
              'opposes a rising current and tries to keep a falling one going. That is why the current through an '
              'inductor cannot jump, why the energy put into the field comes back out, and why stopping an '
              'inductor\'s current suddenly makes a large voltage.'),
            eq(r'L = \frac{N\,\Phi}{I} \qquad v = L\,\frac{di}{dt} \qquad W = \tfrac{1}{2}\,L\,i^2'),
            p('Here Φ is the flux through one turn and N the number of turns. Winding a wire into N turns '
              'multiplies the inductance by about N², not N: each turn\'s field passes through all the turns, so '
              'the flux grows N times, and it is linked N times over. Halve the turns and a quarter of the '
              'inductance remains. For a single layer of turns on a former in air, Wheeler\'s formula gives the '
              'inductance from the coil\'s radius and length.'),
            eq(r'L \approx \frac{0.394\,r^2 N^2}{9\,r + 10\,\ell}\ \mu H', 'Air-core coil',
               'r and ℓ in centimetres; good to about 1 % when the coil is longer than 0.8 r'),
            fig(fields(), 'Left, a coil in section: the current comes out of the page in the upper turns and goes '
                'back in the lower. Inside, the field runs straight along the axis; outside it spreads round in '
                'wide loops through everything nearby. Right, the same winding on a ring of magnetic material: '
                'nearly all the field stays inside the ring.'),
            p('An air coil\'s field spreads into its surroundings and picks up their fields in turn: two such '
              'coils near each other are a weak transformer. A closed core, a ring or a shell, keeps the field '
              'inside it, so the part neither disturbs its neighbours nor listens to them. Open cores such as '
              'rods are the worst: a ferrite rod is exactly what a radio uses as its antenna. Where a part must '
              'be screened as well, copper or aluminium round it stops electric fields and, through the eddy '
              'currents a high-frequency field drives in it, high-frequency magnetic fields; at low frequencies '
              'only a high-permeability metal such as mumetal can steer the field away.'),
            p('Two circuits that share flux have a <em>mutual inductance</em> M: a changing current in one '
              'induces a voltage in the other. The coupling factor k says what share of the flux is common, from '
              '0 for parts far apart to almost 1 for two windings on one closed core. Inductors in series and in '
              'parallel combine like resistors when they are uncoupled, and with M when they are not:'),
            eq(r'M = k\sqrt{L_1 L_2} \qquad L_{ser} = L_1 + L_2 + 2M \qquad L_{par} = \frac{L_1 L_2 - M^2}'
               r'{L_1 + L_2 - 2M}', None, 'M is negative when the two fields oppose'),
            p('The time constant L/R, the flyback diode across a switched coil and the ideal transformer are '
              'worked through in ' + link('03-ac', 'inductors', 'AC circuits') + '. This chapter is about the '
              'parts themselves.'),
            code_set('coil', 'Wheeler\'s formula for five coils; what doubling the turns does; the energy in '
                     'three parts; the voltage from breaking a coil\'s current; and how fast a voltage ramps a '
                     'current.'),
            table(['Job', 'What matters most', 'Usual choice'],
                  ['storing energy in a switching supply', 'saturation current, resistance, core loss',
                   'shielded ferrite or moulded metal-powder power inductor'],
                  ['filtering a supply', 'current, resistance, damping', 'power inductor, or a ferrite bead with a '
                   'lossy capacitor'],
                  ['tuning, matching and oscillators at RF', 'Q, tolerance, self-resonance far above use',
                   'air coil, wirewound or thin-film chip'],
                  ['absorbing high-frequency noise', 'resistance at the noise frequency', 'ferrite bead'],
                  ['noise flowing out on cables', 'common-mode impedance, little effect on the signal',
                   'common-mode choke, clamp-on ferrite'],
                  ['isolating, changing voltage', 'insulation, turns ratio, power', 'transformer'],
                  ['measuring current', 'ratio, bandwidth', 'current transformer']),
        ]),
        ('cores', 'Cores, saturation and gaps', [
            p('A core of magnetic material multiplies the flux a winding makes by its relative permeability '
              'μ<sub>r</sub>, from about ten for iron powder to tens of thousands for some alloys. A core works '
              'like a circuit for flux. The winding\'s ampere-turns NI drive the flux, as a voltage drives a '
              'current; the core opposes it with its <em>reluctance</em>, which grows with the length of the '
              'path ℓ<sub>e</sub> and falls with its area A<sub>e</sub> and its permeability. The inductance is '
              'N² divided by the reluctance, and makers give it for each core as the <em>inductance factor</em> '
              'A<sub>L</sub>, in nanohenries for one turn.'),
            eq(r'R_m = \frac{\ell_e}{\mu_0 \mu_r A_e} \qquad L = \frac{N^2}{R_m} = A_L N^2 \qquad '
               r'B = \frac{L\,I}{N A_e}', 'Magnetic circuit', 'B: the flux density the current I makes in the core'),
            p('The flux density B cannot rise for ever. Every magnetic material <em>saturates</em>: once its '
              'magnetic domains are all lined up, its permeability falls towards that of air. A ferrite saturates '
              'at about 0.3 to 0.5 T, less when hot; iron powder and silicon steel go to 1 to 2 T. In a saturated '
              'core the inductance collapses, so the current, held back until then, rises steeply. In a '
              'switching supply that means a current spike, a hot switch and often a dead one. For an inductor '
              'carrying current, saturation is set by the peak current, the DC plus half the ripple.'),
            fig(bh(), 'B against H for a ferrite core. With no gap (heavy) the core magnetises steeply and '
                'saturates at a few hundred amperes per metre. With a 0.2 mm gap (thin) the loop leans over: the '
                'same flux needs about nine times the field strength, so nine times the ampere-turns. The table '
                'is the core program\'s design of 100 µH on this core.'),
            p('Taking a core round its loop costs energy, because the domains resist turning: the area inside '
              'the B–H loop is the <em>hysteresis loss</em> per cycle and per unit volume. The B left when the '
              'field returns to zero is the remanence, and the field needed to bring B back to zero the '
              'coercivity. Cores are made of soft magnetic materials, whose loops are narrow.'),
            p('A small <em>air gap</em> in the path changes a core completely. Air has a permeability of 1, so a '
              'gap of a fraction of a millimetre can have more reluctance than the whole core. Most of the '
              'ampere-turns then go to driving the flux across the gap, the effective permeability falls, and '
              'the inductance becomes set mainly by the gap, which is stable, rather than by the material, whose '
              'μ<sub>r</sub> varies by ±25 % from part to part and with temperature. A gapped core needs more '
              'turns for the same inductance, but it carries far more current before it saturates, and it stores '
              'far more energy: the energy density in a field is B²/2μ, so at the same B the air holds μ<sub>r</sub> '
              'times as much as the core, and most of the energy sits in the gap. Near the gap the field bulges '
              'out (<em>fringing</em>), heating any winding close to it.'),
            eq(r'\mu_e = \frac{\mu_r}{1 + \mu_r\,\ell_g / \ell_e} \qquad I_{sat} = \frac{B_{sat}\,N A_e}{L} '
               r'\qquad W = \tfrac{1}{2}\,L\,I_{sat}^2', 'Gapped core', 'ℓ_g: the gap; μ_e: the permeability '
               'of the core and gap together'),
            p('Powder cores spread the gap through the whole core: iron, or alloys such as MPP, sendust and '
              'high flux, ground into particles, insulated from each other and pressed. The countless tiny gaps '
              'give a permeability of 10 to 200 and a saturation that comes on gradually rather than all at '
              'once.'),
            p('A core that conducts is itself a shorted turn: the changing flux drives <em>eddy currents</em> '
              'round inside it, which waste power and push the flux out. Silicon steel for mains transformers '
              'is therefore made of thin insulated laminations; powder cores are insulated grain by grain; '
              'ferrites are ceramics with a very high resistivity, which is why they work to megahertz and '
              'beyond. Hysteresis and eddy losses together are the <em>core loss</em>, which makers give as '
              'curves of power per volume against frequency and flux swing, often fitted by the Steinmetz '
              'equation. The B there is the peak of the AC swing, half the peak-to-peak, not the DC flux.'),
            eq(r'P_v = k\,f^{\alpha}\,\hat{B}^{\beta}', 'Core loss',
               'k, α (about 1 to 2) and β (about 2 to 3) fitted to the maker\'s curves for one material'),
            code_set('core', 'A ferrite core with four gaps: the effective permeability, A_L, the turns for 100 '
                     'µH, the saturation current and the energy stored; then core loss at four operating '
                     'points.'),
            table(['Material', 'μ<sub>r</sub>, roughly', 'Saturates at', 'Frequencies', 'Used for'],
                  ['air', '1', 'never', 'any', 'RF coils; anything that must not saturate'],
                  ['silicon steel laminations', 'thousands', '1.5 to 2 T', '50 Hz to a few kHz',
                   'mains transformers and chokes'],
                  ['amorphous and nanocrystalline ribbon', '10 000 to 100 000', '1.2 to 1.6 T', 'to about '
                   '100 kHz', 'common-mode chokes, current sensors, large transformers'],
                  ['iron powder', '10 to 100', 'about 1 to 1.5 T, gradually', 'to tens of MHz',
                   'chokes, RF toroids, low-cost power inductors'],
                  ['MPP, sendust, high flux powder', '14 to 200', '0.7 to 1.5 T, gradually', 'to about 1 MHz',
                   'power inductors carrying DC'],
                  ['manganese–zinc ferrite', '1000 to 15 000', '0.35 to 0.5 T', 'to 1 or 2 MHz',
                   'switching transformers, chokes'],
                  ['nickel–zinc ferrite', '10 to 1500', '0.25 to 0.4 T', '1 MHz to GHz',
                   'beads, RF transformers, suppression'],
                  wide=True),
            fig(cores(), 'Core shapes cut through the middle (grey: core; light: winding). A drum leaves the '
                'field to close through the air; a toroid, a pot core and a pair of E cores give it a path of '
                'core all the way round. The gap of an E pair is ground into its centre leg, under the winding, '
                'where its fringing field does least harm; a planar core uses the copper layers of a board as '
                'its turns.'),
            p('Rods and drums are cheap and easy to wind but leak field. A toroid has almost no leakage and '
              'carries the most for its size, but must be wound through its hole. Pot cores and RM cores '
              'enclose their winding, screening it, and were often adjusted with a threaded slug. E and EI cores '
              'take a winding on a separate bobbin and are the usual choice for transformers; planar E cores '
              'stand only a few millimetres high. Shielded drums put a ferrite sleeve round the drum, and '
              'moulded inductors press the winding into metal powder, which closes the path, keeps them quiet '
              'and makes them saturate softly.'),
        ]),
        ('real', 'The real inductor', [
            p('A real inductor is more than its inductance. Its wire has resistance in series, and its turns, '
              'lying side by side and layer on layer, have capacitance between them, which together act as one '
              'capacitance across the whole winding. With these, the part is a parallel resonant circuit. Below '
              'its <em>self-resonant frequency</em> it behaves as an inductor; at it, the impedance peaks, '
              'limited only by the losses; above it, the capacitance wins and the part behaves as a capacitor. '
              'The quality factor Q, the reactance divided by the resistance at the working frequency, says how '
              'little it loses: a high Q matters in tuned circuits and oscillators, while a filter for noise may '
              'want losses.'),
            eq(r'Z = \frac{R + j\omega L}{1 - \omega^2 L C + j\omega R C} \qquad f_0 = \frac{1}{2\pi\sqrt{L C}} '
               r'\qquad Q = \frac{\omega L}{R}', 'Inductor self-resonance'),
            fig(model(), 'Left, the model. Right, |Z| of the three parts of the realcoil program: each rises with '
                'frequency as an inductor should, peaks at its self-resonance, and then falls as a capacitor. '
                'The peaks are cut off at the top: with only the wire\'s resistance to limit them they reach '
                'megohms, and in a real part core and skin losses keep them lower.'),
            p('The resistance that sets Q is not the DC resistance on the datasheet. At high frequency the '
              'current in a wire crowds into a thin layer at its surface, the <em>skin depth</em> δ, because the '
              'changing field inside the wire induces an opposing voltage there. In copper δ is 66 µm at 1 MHz '
              'and falls as the square root of frequency, so a thick wire is mostly idle copper. The derivation, '
              'and its effect on the loss of lines, is in ' + link('13-transmission-lines', 'losses',
                                                                    'Transmission lines') + '.'),
            eq(r'\delta = \sqrt{\frac{\rho}{\pi f \mu_0 \mu_r}}'),
            fig(skin(), 'Shaded light: the outer skin depth that carries most of the current in a 1 mm copper '
                'wire. At 10 kHz all of it carries current; by 10 MHz only a ring 21 µm deep, and the resistance '
                'is twelve times the DC value.'),
            p('Turns side by side make it worse: the field of each pushes the current in its neighbours to one '
              'side (<em>proximity effect</em>), and in a winding of several layers the inner layers can carry '
              'far more loss than their DC resistance suggests. The cures are wire divided into many fine '
              'insulated strands twisted so that each takes every position in turn (<em>litz wire</em>), copper '
              'foil one skin depth thick, flat wide traces on a board, and fewer layers.'),
            p('Ferromagnetic metals have a much thinner skin: nickel, with μ<sub>r</sub> about 100 and a '
              'higher resistivity, has a skin depth near 13 µm at 1 MHz, so the high-frequency resistance of '
              'leads of Kovar or Alloy 42 is many times that of copper ones. The nickel under the gold on a board '
              'finish hardly matters, though: the current flows on the side of the copper facing its return, '
              'not through the plating on top.'),
            p('Metal near an inductor changes it too. A changing field passing into a nearby plane or case '
              'drives eddy currents in it, whose own field acts like a mirror image of the coil\'s current '
              'flowing the other way: the inductance falls a little and the eddy currents take some loss. A '
              'shielded part keeps its field to itself and hardly cares; an open drum over a plane loses a few '
              'per cent of its inductance and warms the copper.'),
            code_set('realcoil', 'The self-resonance, Q and impedance of three parts across four decades, '
                     'inductive or capacitive; the skin depth in copper from 50 Hz to 100 MHz, and what it does '
                     'to the resistance of a 1 mm wire.'),
        ]),
        ('kinds', 'Kinds of inductor', [
            table(['Kind', 'Values', 'Current', 'Notes'],
                  ['multilayer chip, 0201 to 0805', '1 nH to 10 µH', 'mA to about 1 A', 'cheap and tiny; low Q; '
                   'signal filters, RF'],
                  ['thin-film chip', '0.1 to 100 nH', 'hundreds of mA', 'tolerance to ±0.1 nH; matching at GHz'],
                  ['wirewound ceramic chip', '1 nH to 10 µH', 'to about 1 A', 'highest Q of the chips; tuned '
                   'circuits, matching'],
                  ['air coil, spring wound', '2 to 500 nH', 'amps', 'high Q; tuned by stretching the turns'],
                  ['unshielded drum', '1 µH to 10 mH', 'to several A', 'cheap; leaks field; can be noisy'],
                  ['shielded or semi-shielded drum', '0.1 µH to 1 mH', 'to about 10 A', 'the everyday DC–DC part; '
                   'semi-shielded: a magnetic resin coating'],
                  ['moulded metal powder', '0.1 to 100 µH', 'to 50 A and more', 'soft saturation, quiet, sturdy; '
                   'more core loss at large ripple'],
                  ['flat-wire high-current', '0.1 to 10 µH', '10 to 100 A', 'processor supplies'],
                  ['toroid', 'µH to H', 'to tens of A', 'little leakage; filters, chokes, power factor '
                   'correction'],
                  ['coupled inductors', 'two windings', 'as power parts', 'SEPIC and Ćuk converters, multiphase '
                   'supplies'],
                  ['variable', 'set by a slug', 'small', 'a threaded ferrite slug moves in the former; IF '
                   'transformers, older radios'],
                  ['iron-cored choke', 'mH to H', 'amps', 'mains filters, smoothing in older supplies'],
                  wide=True),
            fig(packages(), 'Six magnetic parts as they come. A chip inductor looks like a chip capacitor or '
                'resistor; only the marking or the reel tells them apart. A shielded power inductor carries a '
                'code for its value, here 4R7 for 4.7 µH.'),
        ]),
        ('power', 'Inductors in switching supplies', [
            p('In a buck converter the inductor sits between the switch and the output. While the switch joins '
              'it to the input its current rises, and while the switch joins it to ground the current falls, so '
              'it carries the load current with a triangle of ripple on top. The converter and its equations '
              'are in ' + link('09-interfaces', 'power', 'Interfaces') + '; here is how to pick the part. The '
              'ripple, peak to peak, is'),
            eq(r'\Delta I_L = \frac{(V_{in} - V_{out})\,D}{f_s\,L} \qquad D = \frac{V_{out}}{V_{in}}'),
            p('Choose L for a ripple of 20 to 40 % of the full load current. More inductance means less ripple, '
              'less ripple current in the capacitors and lower core loss, but a bigger part with more resistance '
              'and a slower response to a step in load. Less inductance means the reverse, and a higher peak. '
              'With the inductance chosen, two currents decide the part: the peak, which must stay below '
              'saturation, and the rms, which heats the winding.'),
            eq(r'L \ge \frac{(V_{in} - V_{out})\,D}{f_s\,r\,I_{out}} \qquad I_{pk} = I_{out} + \frac{\Delta I_L}{2} '
               r'\qquad I_{rms} = \sqrt{I_{out}^2 + \frac{\Delta I_L^2}{12}}', 'Choosing a buck inductor',
               'r: the ripple as a fraction of the load current'),
            fig(ripple(), 'Left, the inductor current of the buck program\'s 3.3 V case: 12 V in, 6.8 µH, '
                '500 kHz. Right, inductance against DC current for two kinds of part of the same rating. A '
                'ferrite drum keeps its inductance and then loses it quickly; a moulded powder part loses it '
                'gradually and gives warning.'),
            p('Datasheets give two current ratings, and they are not the same thing. The <em>saturation '
              'current</em> I<sub>sat</sub> is where the inductance has fallen by a stated amount, 10, 20 or '
              '30 % according to the maker, so compare with care. The <em>rated</em> or <em>heating current</em> '
              'I<sub>rms</sub> is the DC that warms the part by 20 or 40 °C. The peak current in the worst case, '
              'at the highest load, the lowest inductance in tolerance and at the converter\'s current limit, '
              'must stay below I<sub>sat</sub> at the hottest the part will run, since a ferrite saturates '
              'earlier when hot. The rms current must stay below I<sub>rms</sub>, keeping in mind that the '
              'rating covers only the DC copper loss; ripple adds core loss and AC copper loss on top.'),
            p('Some practical points. Shielded parts keep the switching field off nearby traces and cables. '
              'Many inductors mark the start of the winding, the inner end; joining that end to the switch node '
              'leaves the outer turns at the quiet output voltage, where they screen the rest. Windings and '
              'cores can sing at audio frequencies, through magnetostriction or loose turns, when a converter '
              'skips pulses at light load. A boost converter\'s inductor carries the input current, larger than '
              'the output current, and the same rules apply.'),
            p('The program ends by building the inductor current from whole numbers, one clock at a time: '
              '+145 units a clock with the switch on and −55 with it off, for 55 and 145 clocks. The Verilog '
              'version of that part is hardware, a PWM counter driving an accumulator.'),
            code_set('buck', 'Inductor values from the E6 series for three outputs, with ripple, peak, rms and '
                     'winding loss; then the stepped model of one converter, cycle by cycle.'),
        ]),
        ('ferrites', 'Ferrite beads', [
            p('A ferrite is a ceramic: iron oxide fired with oxides of other metals, nickel and zinc or '
              'manganese and zinc in most beads. It is magnetic but a poor conductor, so eddy currents stay '
              'small and its losses come from the material itself, rising with frequency. A bead is a tube of '
              'ferrite on a wire, or a small block with a conductor through it: an inductor of one turn whose '
              'core becomes lossy at high frequency. Below a few megahertz it is a small inductance, perhaps a '
              'microhenry. Higher up its resistance takes over, and a resistance does not reflect noise back to '
              'where it came from but turns it into heat. Different ferrites put that resistive region anywhere '
              'from about 1 MHz to 2 GHz.'),
            eq(r'Z_b(f) = R(f) + jX(f) \qquad |Z_b| = \sqrt{R^2 + X^2}', 'Bead impedance'),
            fig(bead_curves(), 'The bead of the bead program: L, R and C in parallel with the conductor\'s '
                'resistance in series. Below about 80 MHz the reactance is larger and the bead mostly '
                'reflects; above it the resistance is, and the bead absorbs. Its impedance peaks at 800 Ω near '
                '260 MHz, where the reactance passes through zero, and above that the capacitance takes over. Dotted: the impedance with 0.5 A of DC through it.'),
            p('Beads are sold by their impedance at 100 MHz, as in "600 Ω at 100 MHz", with curves of R, X and '
              '|Z| against frequency. The number alone says nothing about how much a bead will help: a bead '
              'adds its impedance to a circuit, so what counts is how it compares with the impedances on either '
              'side. Between a low source impedance and a low load impedance, such as a supply and the '
              'decoupling capacitors of a chip, a few hundred ohms is a great deal. In a 50 Ω system it gives '
              'something under 20 dB, and between high impedances very little.'),
            eq(r'IL = 20\log_{10}\left|\frac{Z_s + Z_b + Z_l}{Z_s + Z_l}\right|', 'Insertion loss',
               'Z_s and Z_l: the source and load impedances on either side of the bead'),
            p('Current through a bead magnetises its ferrite towards saturation, and its impedance falls, often '
              'to half or less at its rated current; the curve at the working current is the one to read. More '
              'impedance comes from a longer bead, or from passing the wire through more than once, since the '
              'impedance grows as the square of the turns, but each turn adds capacitance, so two or three turns '
              'are the most worth taking.'),
            p('Beads go on supply pins to keep a chip\'s high-frequency current off the board\'s supply, in '
              'series with the base or gate of a transistor to stop it oscillating at very high frequencies, '
              'on the leads of a motor with feed-through capacitors, and clamped round cables against noise '
              'flowing out along them. On a signal line a bead also slows the signal\'s edges, so it is used only '
              'where the signal itself lies below the bead\'s resistive region.'),
            p('A bead followed by a capacitor is a low-pass filter with a resonance. At the resonant frequency, '
              'with little resistance in the loop, it does not filter but amplifies: noise near that frequency, '
              'or a load step that excites it, comes out larger than it went in. The cure is damping: a '
              'capacitor with some ESR, such as an electrolytic or polymer part, alongside the ceramic, a small '
              'resistor in series, or a bead whose resistance is high at the resonance.'),
            eq(r'f_0 = \frac{1}{2\pi\sqrt{L C}} \qquad Q = \frac{1}{R}\sqrt{\frac{L}{C}}', 'Filter peaking',
               'R: all the resistance in the loop; Q above 0.5 means a peak'),
            fig(bead_filter(), 'A bead before 10 µF of ceramic, with a light load. The bead\'s 1.5 µH and the '
                'capacitor resonate at 41 kHz, where the bead is all inductance, and there the filter gains '
                '7.7 dB. Adding 0.61 Ω brings Q down to 0.5 and the peak disappears; higher up the bead\'s own '
                'resistance helps the filter along.'),
            code_set('bead', 'R, X and |Z| of a bead from 1 MHz to 1 GHz, with and without DC, and its insertion '
                     'loss in a 50 Ω system and on a supply; then the resonance with a capacitor, and the '
                     'resistance that damps it.'),
        ]),
        ('chokes', 'Common-mode chokes', [
            p('A pair of wires carries two kinds of current. The <em>differential</em> current goes out on one '
              'wire and back on the other: that is the signal, or the supply current. The <em>common-mode</em> '
              'current flows the same way on both, out along the pair and back by some other path, through the '
              'ground or through stray capacitance to the surroundings. It is usually noise, and on a cable it is '
              'the main cause of radiated emissions, because the pair\'s two fields no longer cancel.'),
            p('A common-mode choke winds both wires onto one core in the same sense. The differential current '
              'drives equal and opposite fluxes, which cancel, so the choke barely notices it, and the load '
              'current, however large, does not saturate the core. Common-mode current drives the same flux '
              'in both windings, which add, and meets the full inductance. Using the rules for coupled '
              'inductors: common-mode current, shared by the windings in parallel, meets (L + M)/2, and the '
              'signal, through both in series, meets only 2(L − M), the leakage inductance.'),
            eq(r'Z_{cm} = j\omega\,\frac{L + M}{2} \qquad Z_{dm} = j\omega\,2\,(L - M) \qquad M = k\,L',
               'Common-mode choke', 'L: each winding; k: the coupling between them'),
            fig(cm_choke(), 'Left, the wanted current: out on one wire, back on the other; the fluxes in the core '
                'oppose and cancel. Middle, common-mode current, the same way on both; the fluxes add. Right, '
                'the two impedances of the cmchoke program\'s 2 mH choke. The common-mode impedance peaks at '
                'the self-resonance and falls above it as the winding capacitance takes over.'),
            p('A choke can also break a ground loop at low frequency. With two circuits joined by a pair of '
              'wires and both grounded, a voltage between the grounds drives current round the loop through the '
              'return wire. Wound through a choke, the return wire\'s inductance makes the return current prefer '
              'its own wire, because the coupling makes that path the one of least inductance, and the noise '
              'voltage across the load becomes a low-pass function of frequency. The signal is unaffected as '
              'long as its frequency is above about five times R<sub>c</sub>/L, and the noise is small when '
              'the choke\'s reactance at the noise frequency is much larger than the resistance R<sub>c</sub> of '
              'the return wire:'),
            eq(r'\frac{V_N}{V_G} = \frac{R_c / L}{j\omega + R_c / L} \qquad \omega L \gg R_c'),
            p('Chokes for mains filters wind the two halves on opposite sides of a toroid, which leaves a lot of '
              'leakage. That leakage is useful there: with the X capacitors it filters differential noise as '
              'well, as in the mains filter of ' + link('15-capacitors', 'mains', 'Capacitors') + '. Chokes for '
              'USB, Ethernet, HDMI and CAN are wound with the two wires together, bifilar, for tight coupling '
              'and small leakage, and are specified by their common-mode rejection and by how little they '
              'disturb the differential signal at its data rate. A clamp-on ferrite round a cable is a choke of '
              'one turn; looping the cable through it twice gives four times the impedance. Any imbalance, DC '
              'flowing in only one wire, does magnetise the core and can saturate a small choke.'),
            code_set('cmchoke', 'The common-mode and differential impedance of a 2 mH choke from 150 kHz to '
                     '30 MHz, the attenuation it gives in a conducted-emission test, and why the load current '
                     'cannot saturate it.'),
        ]),
        ('transformers', 'Transformers', [
            p('Two or more windings on one core make a transformer. The ideal one, with all the flux shared, '
              'scales voltage by the turns ratio, current by its inverse, and impedance by its square '
              '(' + link('03-ac', 'inductors', 'AC circuits') + '). It passes only changing voltages, it can '
              'isolate one circuit from another completely, since the windings need share nothing but flux, '
              'and it does both with little loss.'),
            eq(r'\frac{V_s}{V_p} = \frac{N_s}{N_p} = \frac{I_p}{I_s} \qquad Z_{in} = '
               r'\left(\frac{N_p}{N_s}\right)^2 Z_L'),
            p('The flux in the core is set by the voltage across the winding, not by the load: by Faraday\'s '
              'law each turn sees a voltage equal to the rate of change of flux through it. The load current\'s '
              'ampere-turns in the secondary are matched by extra ampere-turns in the primary, and the two '
              'cancel; only the small <em>magnetising current</em>, which flows even with no load, magnetises '
              'the core. So the limit on a transformer\'s core is volts per turn at a given frequency. At 50 Hz '
              'a steel core needs a few turns per volt over a large area; at 100 kHz a small ferrite core '
              'carries volts per turn. Run a 60 Hz design at 50 Hz, or above its rated voltage, and it '
              'saturates.'),
            eq(r'V_{rms} = 4.44\,f\,N A_e \hat{B} \qquad V = 4\,f\,N A_e \hat{B}', 'Transformer volts per turn',
               'the first for a sine of RMS V; the second for a square wave of amplitude V'),
            fig(transformer_model(), 'A real transformer drawn round an ideal one. Leakage inductance is flux '
                'that links one winding but not the other; it sits in series and makes the voltage sag under '
                'load and spike when current is switched off. The magnetising inductance draws a current with '
                'no load at all, and R_c stands for the core loss.'),
            p('The winding resistance makes the output voltage fall with load: a small mains transformer may '
              'give 10 to 20 % more than its rating with no load, and it is rated at full load. The leakage '
              'inductance of a switching transformer stores energy that the secondary never receives; when the '
              'switch opens, that energy appears as a voltage spike which a snubber or clamp must absorb.'),
            p('The capacitance between the windings is the transformer\'s weakness as an isolator. A voltage '
              'between the grounds of the two circuits drives a current through it and through the load, so '
              'part of that voltage appears across the load:'),
            eq(r'V_{noise} = \frac{Z_L}{Z_L + Z_C}\,V_G'),
            fig(shield(), 'Left, two circuits with grounds A and B and a noise voltage V_G between them. V_G '
                'pushes current across the winding capacitance and through Z_L. Right, an electrostatic shield '
                'between the windings, joined to B: the current from the primary reaches the shield and goes '
                'back to B without passing through the load.'),
            p('The fix is an <em>electrostatic</em> or <em>Faraday shield</em>, a layer of copper foil between '
              'the windings, overlapped but insulated where its ends meet so that it does not form a shorted '
              'turn. It does not touch the magnetic coupling. It must go to the far end of the noise source, '
              'point B: joined to A instead, it sits at V<sub>G</sub> and couples the noise to the secondary '
              'through its own capacitance. Placing the transformer near the load keeps that connection short. '
              'Two unshielded transformers in series, with the link between them grounded, do a similar job, '
              'less well.'),
            table(['Kind', 'Core', 'Frequency', 'Notes'],
                  ['mains, EI', 'silicon steel laminations', '50 or 60 Hz', 'cheap; leaks field; often two '
                   'primaries for 115 or 230 V'],
                  ['mains, toroidal', 'wound steel strip', '50 or 60 Hz', 'smaller, quieter, less field; large '
                   'switch-on surge'],
                  ['forward, push-pull, bridge', 'ferrite, ungapped', '20 kHz to 1 MHz', 'passes energy straight '
                   'through; the core needs resetting each cycle'],
                  ['flyback', 'ferrite, gapped', '20 kHz to 1 MHz', 'really coupled inductors: stores energy in '
                   'the gap, then releases it'],
                  ['gate drive and pulse', 'ferrite toroid', 'kHz to MHz', 'isolated switching of MOSFETs and '
                   'IGBTs'],
                  ['audio and line', 'high-permeability alloy', '20 Hz to 20 kHz', 'balanced lines and isolation; '
                   'screened in mumetal'],
                  ['Ethernet magnetics', 'tiny ferrite toroids', '1 to 100 MHz', 'isolation to 1500 V, with a '
                   'choke and centre taps'],
                  ['RF and transmission-line, baluns', 'ferrite or air', 'MHz to GHz', 'windings behave as '
                   'transmission lines'],
                  ['current transformer', 'toroid; the conductor is the primary', '50 Hz to MHz', 'secondary into '
                   'a burden resistor'],
                  wide=True),
            p('A transformer built for low frequencies has the inductance for them but too much leakage and '
              'capacitance for high ones; one built for high frequencies has too few turns for low ones. They are '
              'not interchangeable. Never power an instrument from the mains without an isolating transformer '
              'in its supply: a transformerless circuit sits at mains potential, and a grounded oscilloscope '
              'probe clipped to it is a short circuit.'),
            p('A <em>current transformer</em> threads the conductor to be measured through a toroid: one turn of '
              'primary. Its secondary of N turns delivers the primary current divided by N into a small burden '
              'resistor. The secondary must never be left open while current flows: with no burden the core '
              'saturates and the secondary voltage rises to dangerous levels.'),
            eq(r'I_s = \frac{I_p}{N} \qquad V_{out} = \frac{I_p\,R_b}{N}', 'Current transformer'),
            p('A flyback transformer does not pass energy straight through. With the switch on, the primary '
              'current ramps up and the energy builds in the gap; with it off, the secondary delivers it to the '
              'output. Each cycle hands over ½ L I², so the power it can pass is set by the primary inductance, '
              'the peak current and the switching frequency.'),
            eq(r'W = \tfrac{1}{2}\,L_p\,I_{pk}^2 \qquad P = \tfrac{1}{2}\,L_p\,I_{pk}^2\,f', 'Flyback energy'),
            code_set('transformer', 'A turns ratio and a reflected load; a mains transformer\'s turns from the '
                     'volts-per-turn limit, with regulation; volts per turn on ferrite; a current transformer '
                     'into two burdens; and the power a flyback can pass.'),
        ]),
        ('ratings', 'Datasheets and markings', [
            table(['Parameter', 'What it means'],
                  ['L', 'inductance at a stated test frequency and level, usually 100 kHz or 1 MHz and no DC'],
                  ['tolerance', '±20 or ±30 % for power parts; ±2 to ±5 % or ±0.1 nH for RF parts'],
                  ['DCR', 'DC resistance at 20 °C, typical and maximum; copper rises 0.4 % per °C'],
                  ['I<sub>sat</sub>', 'the DC at which L has fallen by 10, 20 or 30 %, as the maker states'],
                  ['I<sub>rms</sub>, I<sub>r</sub>', 'the DC that heats the part by 20 or 40 °C'],
                  ['SRF', 'self-resonant frequency; use the part well below it'],
                  ['Q', 'at a stated frequency, for RF parts'],
                  ['Z at 100 MHz', 'for beads, with the curve of R, X and |Z|; and the rated current'],
                  ['common-mode Z, leakage', 'for common-mode chokes'],
                  ['turns ratio, L<sub>m</sub>, leakage, hipot', 'for transformers; hipot is the insulation '
                   'test voltage']),
            p('Small inductors are marked like resistors, in microhenries: three figures give two digits and a '
              'power of ten, so 100 is 10 µH and 101 is 100 µH, and R marks the decimal point, so 4R7 is '
              '4.7 µH and R47 is 0.47 µH. Values below 1 µH are often given in nanohenries with N, as in 47N or '
              '2N2. Axial chokes that look like resistors carry colour bands read the same way, in microhenries. '
              'A letter for tolerance follows, J for ±5 %, K for ±10 %, M for ±20 %, as for capacitors in '
              + link('15-capacitors', 'marking', 'Capacitors') + '. Most chip inductors and beads carry no '
              'marking at all.'),
        ]),
        ('choosing', 'Choosing a part', [
            ol('<em>The job</em>: energy storage, filtering, tuning, noise absorption, common-mode suppression '
               'or isolation, which sets the kind.',
               '<em>Inductance</em>: from the ripple, the filter corner or the tuned frequency, with its '
               'tolerance and its fall with DC current.',
               '<em>Currents</em>: the peak below I<sub>sat</sub> at the highest temperature and the current '
               'limit; the rms below the heating rating.',
               '<em>Losses</em>: DCR and AC resistance, core loss from the ripple, and the temperature rise.',
               '<em>Frequency</em>: self-resonance well above use; for beads, the resistive region over the '
               'noise; Q for tuned circuits.',
               '<em>Field</em>: shielded parts near sensitive circuits; closed cores where coupling would hurt.',
               '<em>Safety</em>: insulation, creepage and hipot rating for anything across an isolation '
               'barrier.',
               '<em>Mechanics</em>: height, footprint, weight on the board, and AEC-Q200 for vehicles.'),
            table(['Fault', 'Usual causes'],
                  ['switch current spikes; converter trips its limit', 'inductor saturating: peak too high, part '
                   'too small or too hot'],
                  ['inductor too hot', 'DCR too high for the rms current; large ripple adding core and AC loss'],
                  ['whine at light load', 'magnetostriction or loose turns as the converter skips pulses'],
                  ['a filter makes noise worse at one frequency', 'an undamped LC resonance, bead and '
                   'capacitor'],
                  ['emissions from a cable', 'common-mode current: no choke, or a choke saturated by imbalance'],
                  ['transformer hums and runs hot', 'saturation: low frequency, high voltage, or DC in a '
                   'winding'],
                  ['current transformer damaged', 'its secondary was left open with current flowing'],
                  ['bead does nothing', 'wrong frequency range, high impedances around it, or DC bias']),
            p('These figures are typical, not limits. The datasheet of the series in hand is the final word.'),
        ]),
    ]
    out.append(sources(out, (
        ('basics', (f'{AOE} §1.5.1 (pp. 28–30)', f'{BOGATIN} ch. 6, §6.1 to §6.5 (pp. 151–160) and §6.14 '
                    '(pp. 189–191)', f'{OTT} §5.2 and figure 5-10 (pp. 202–204)')),
        ('cores', (f'{AOE} §1.5.1 (pp. 28–30)', f'{BOGATIN} §6.17 and §6.18 (pp. 202–205)')),
        ('real', (f'{OTT} §5.2 and figure 5-9 (pp. 202–203)', f'{BOGATIN} §6.16 to §6.18 (pp. 192–205)')),
        ('power', (f'{AOE} §9.6.4 and §9.6.5 (pp. 641–647)',)),
        ('ferrites', (f'{OTT} §5.7 (pp. 225–232)',)),
        ('chokes', (f'{OTT} §3.5 and §3.6 (pp. 147–154)',)),
        ('transformers', (f'{AOE} §1.5.2 (pp. 30–31) and §9.5.2 (p. 632)', f'{OTT} §5.3 and figures 5-11 to '
                          '5-13 (pp. 204–206)')),
    ), (f'{AOE}: §1.5, "Inductors and transformers", §9.5.2, "Transformer", and §9.6, "Switching regulators '
        'and dc–dc converters".',
        f'{OTT}: ch. 3, "Grounding", for the common-mode choke, and ch. 5, "Passive components".',
        f'{BOGATIN}: ch. 6, "The physical basis of inductance".'),
        'The sections on kinds of inductor, datasheets and markings, and choosing follow manufacturers\' '
        'common datasheet practice and IEC 60062 for value codes.'))
    return out
