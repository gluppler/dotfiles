
from books import AOE, KANG, PATTERSON, sources
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '18-ics'
TITLE = 'Integrated circuits, microcontrollers and SoCs'
LEDE = ('Integrated circuits as parts: how chips are made, tested and priced, the kinds on offer, standard logic '
        'families and how to mix them, where a chip\'s power goes, microcontrollers, application processors and '
        'systems on chip, programmable logic, clocks and resets, what sits behind every pin, packages, '
        'reliability, and how to read the documents that come with a chip.')


from ics_figs import wafer_fig, yield_fig, mcu_fig, soc_fig, power_fig, amdahl_fig, levels_fig
from ics_tail import sections_tail


def sections():
    out = [
        ('what', 'What an integrated circuit is', [
            p('An integrated circuit is a complete circuit made at once on one piece of silicon, the <em>die</em> '
              'or <em>chip</em>. The transistors are built into the surface of the crystal; above them, layers of '
              'metal wiring, separated by insulating glass, connect them. Simple chips have two to four layers of '
              'wiring, processors more than a dozen. Every transistor and wire is made by the same sequence of '
              'steps, so a million transistors cost little more to make than one, and wires a few tens of '
              'nanometres long are fast and use little energy. That is the whole economic case for integration.'),
            p('The count of transistors has grown from a few dozen in the first logic chips of the early 1960s to '
              'tens of billions now. The old names for the steps along the way are still met: SSI (small-scale '
              'integration, a few gates), MSI (counters and decoders, hundreds of transistors), LSI (thousands, '
              'the first microprocessors) and VLSI (from hundreds of thousands up). In 1965 Gordon Moore noticed '
              'that the number of components on the most economical chip was doubling every year, and in 1975 '
              'revised the pace to every two years, roughly what happened for the next forty:'),
            eq(r'N(t) = N_0 \cdot 2^{(t - t_0)/T} \qquad T \approx 2\ \mathrm{years}', "Moore's law",
               'an observation about economics and engineering effort, not physics; the pace has slowed since '
               'about 2010'),
            p('Shrinking the transistors once improved everything together. Scaling every dimension and the supply '
              'voltage by the same factor made each transistor smaller, faster and lower in power, with the power '
              'per square millimetre unchanged: <em>Dennard scaling</em>. In the mid-2000s the voltage stopped '
              'falling, at around 1 V, because transistors with lower thresholds leak too much when off. Since then '
              'each shrink brings more transistors but not proportionally less power each, so clock rates have '
              'stayed at 3 to 5 GHz and the extra transistors have gone into more cores, larger caches and '
              'specialised blocks instead. <a href="#power">Power</a> is now the limit on what a chip can do.'),
            p('Processes are named by a <em>node</em>: 180 nm, 28 nm, 7 nm, 3 nm. The name once matched the '
              'length of the transistor\'s gate; below about 28 nm it is a label for a generation, and the '
              'smallest metal pitches of a "3 nm" process are over 20 nm. The transistor itself changed shape '
              'along the way: flat (<em>planar</em>) transistors gave way at about 22 to 16 nm to the '
              '<em>FinFET</em>, whose channel is a thin vertical fin wrapped by the gate on three sides, and at '
              'about 3 to 2 nm to <em>gate-all-around</em> transistors, stacks of thin sheets surrounded by the '
              'gate. Wrapping the gate round the channel gives it better control, so the transistor turns off more '
              'completely. Not every chip wants the newest node: analog, power and high-voltage chips and most '
              'microcontrollers are made on 40 to 180 nm processes, which are cheaper, mature and better at '
              'withstanding volts.'),
            p('For a board designer an integrated circuit replaces hundreds or thousands of discrete parts with one, '
              'and changes the job: supplying it with clean power, a clock, a reset, signals at the right levels '
              'and a way to get its heat out. The rest of this chapter is about that job.'),
        ]),
        ('making', 'Making, testing and pricing chips', [
            p('Silicon is purified to better than one impurity atom in a billion, melted, and drawn from the melt '
              'as a single crystal, an ingot 300 mm across and a metre or two long. It is sliced into wafers '
              'under a millimetre thick and polished flat. Then the wafer goes through the fab:'),
            ol('<em>Front end of line</em>: the transistors. Hundreds of steps repeat a cycle: lay down or grow a '
               'film, coat it with light-sensitive resist, expose a pattern from a mask, develop, and etch the film '
               'or implant atoms where the resist is open. Patterns are printed with deep-ultraviolet light of '
               '193 nm, several exposures per layer for fine features, and at the leading edge with extreme '
               'ultraviolet of 13.5 nm.',
               '<em>Back end of line</em>: the wiring. Layers of copper in trenches cut into insulating glass, '
               'joined by vias, from narrow local wires at the bottom to thick power and clock wires at the top, '
               'finished with bond pads or bumps.',
               '<em>Wafer test</em>: a probe card touches every die\'s pads, and a tester runs each through '
               'functional and parametric tests, recording which dies are good in a wafer map.',
               '<em>Dicing and assembly</em>: the wafer is sawn apart, the good dies are attached to package '
               'substrates or lead frames, connected, and sealed (see <a href="#packages">packages</a>).',
               '<em>Final test</em>: each packaged part is tested again, often hot and cold, sometimes burned in '
               'at high temperature and voltage to weed out weak parts, and sorted by speed or leakage into '
               'grades. That sorting is <em>binning</em>: the same die may sell as several products.'),
            p('From bare wafer to packaged chip takes two to four months. A leading-edge fab costs over 20 billion '
              'dollars and a set of masks for one design millions of dollars at advanced nodes, which is why custom '
              'chips only pay off in large volumes and why most products use standard chips.'),
            p('A round wafer holds rectangular dies, and the partial dies round the edge are wasted. For dies of '
              'area $A$ on a wafer of diameter $d$:'),
            eq(r'N \approx \frac{\pi (d/2)^2}{A} - \frac{\pi d}{\sqrt{2A}}', 'Dies per wafer',
               'the second term counts the dies lost round the edge'),
            p('Defects, a speck of dust or a flaw in one of the hundreds of steps, spoil the dies they land on. '
              'With $D_0$ defects per unit area scattered at random, the chance a die escapes them all falls '
              'exponentially with its area. Real defects cluster, which leaves more dies untouched, and a model '
              'with clustering is used instead:'),
            eq(r'Y = \left(1 + \frac{D_0 A}{\alpha}\right)^{-\alpha} \qquad \alpha \approx 2 \qquad '
               r'Y_{Poisson} = e^{-D_0 A}', 'Die yield',
               r'mature processes reach $D_0$ of 0.05 to 0.2 defects per cm²; new ones start far higher'),
            p('The wafer costs the same whatever is on it, so each good die costs:'),
            eq(r'C_{die} = \frac{C_{wafer}}{N\,Y}', 'Cost per die',
               'add test and package costs, and divide by the yield of those steps too'),
            fig(wafer_fig(), 'The same 60 defects on wafers of 100 mm² and 400 mm² dies. Each defect kills '
                'whichever die it lands on; the larger dies lose a bigger share.'),
            fig(yield_fig(), 'Left: yield falls with area, faster at higher defect densities. Right: so the cost of '
                'a good die rises faster than its area: four times the area costs nearly six times as much.'),
            p('That steep cost of large dies drives several practices. Memories carry spare rows and columns, '
              'switched in by fuses at test to repair defects. Processors are sold with a faulty core or a slice of '
              'cache disabled. And large designs are split into <em>chiplets</em>: several smaller dies, each '
              'tested before assembly, joined in one package through a silicon interposer or a fine-pitch '
              'substrate. Chiplets also let each part use the best process for it, logic on the newest node and '
              'I/O on an older, cheaper one.'),
            p('Defects are not the only loss. Every step varies a little from wafer to wafer and across a wafer, '
              'so transistors come out slightly faster or slower, leakier or tighter. Designers check that a chip '
              'works at the <em>corners</em>: slow transistors at the lowest voltage and highest temperature, fast '
              'ones at the highest voltage, and so on. A chip that fails only at a corner is a <em>parametric</em> '
              'yield loss, and the sorting into speed grades is the other side of the same spread.'),
            code_set('wafer', 'Dies per wafer, yield by both models and the cost of a good die for five die sizes; '
                     'one large die against four chiplets; and Moore\'s law, doubling every two years.'),
        ]),
        ('kinds', 'The kinds of integrated circuit', [
            table(['Kind', 'What it does', 'Examples'],
                  ['standard logic', 'gates, flip-flops, buffers, shift registers, level translators',
                   '74HC00, 74LVC1G08, 74HC595, 74LVC8T245'],
                  ['analog', 'amplify, compare, filter, reference', 'op-amps, comparators, voltage references, '
                   'instrumentation amplifiers; see ' + link('05-opamps', 'real', 'Op-amps')],
                  ['data converters', 'between analog and digital', 'ADCs and DACs from 8 to 32 bits; see ' +
                   link('07-signals', 'adc', 'Signals')],
                  ['power management', 'make and control supply rails', 'linear and switching regulators, PMICs, '
                   'battery chargers, supervisors, load switches, gate drivers'],
                  ['interface', 'drive and receive signals between boards and systems', 'RS-485, CAN and USB '
                   'transceivers, Ethernet PHYs, ESD arrays, digital isolators'],
                  ['clocks and timing', 'make and distribute clocks', 'oscillators, PLL clock generators, clock '
                   'buffers, real-time clocks'],
                  ['memory', 'store data', 'SRAM, DRAM, flash, EEPROM; chapter 19'],
                  ['programmable logic', 'digital circuits defined after manufacture', 'CPLDs, FPGAs; see '
                   '<a href="#fpga">below</a>'],
                  ['microcontrollers', 'a small computer on one chip', 'AVR, PIC, Arm Cortex-M, RISC-V parts'],
                  ['processors and SoCs', 'run an operating system with external memory', 'application processors '
                   'in phones, single-board computers, routers, PCs'],
                  ['ASICs and ASSPs', 'custom chips; standard products for one job', 'a USB-to-serial bridge, a '
                   'Wi-Fi chip, a motor controller, a display driver'],
                  ['RF and wireless', 'transmit and receive radio', 'transceivers, low-noise and power amplifiers, '
                   'Bluetooth and Wi-Fi radios, GNSS receivers'],
                  ['sensors', 'turn the world into signals', 'MEMS accelerometers and gyroscopes, pressure, '
                   'temperature and image sensors'], wide=True),
            p('An <em>ASIC</em> (application-specific integrated circuit) is designed for one customer\'s product. '
              'An <em>ASSP</em> (application-specific standard product) is designed for one job but sold to '
              'everyone, which is most of the chips on a typical board. The line between a microcontroller and a '
              'processor is the operating system: a microcontroller runs one program from its own flash, with no '
              'or a small real-time operating system; a processor has a memory management unit and external DRAM '
              'and runs Linux, Android, Windows or similar.'),
            p('For digital work the choice is between standard logic, programmable logic, a microcontroller and a '
              'custom chip. Standard logic is right for glue: a level shift, an inverter, a buffer. Programmable '
              'logic suits fast parallel work, odd interfaces and many pins at once. A microcontroller suits '
              'anything sequential, slow by hardware standards, or likely to change. A custom chip only pays when '
              'millions will be made.'),
        ]),
        ('logic', 'Standard logic families', [
            p('The 74-series numbering began with bipolar TTL (transistor-transistor logic) in the 1960s and '
              'outlived it: the same function numbers are still made in modern CMOS families. A short history '
              'explains the levels met today:'),
            ul('<em>TTL</em> (7400, then 74LS, 74ALS, 74F): bipolar, 5 V. An input reads LOW below 0.8 V and HIGH '
               'above 2.0 V; the output\'s HIGH is only about 3.5 V, guaranteed 2.7 V. Inputs draw current when LOW, '
               'so an output can drive only so many of them (its <em>fan-out</em>, about 10).',
               '<em>ECL</em> (emitter-coupled logic): bipolar and very fast, with a swing under 1 V and high '
               'power; its descendants survive as the differential clock and data standards PECL and LVPECL.',
               '<em>4000-series CMOS</em>: 3 to 15 V and nearly no static current, but slow, a few MHz.',
               '<em>74HC</em> (high-speed CMOS): TTL speed and pinouts with CMOS power, 2 to 6 V. Its input '
               'thresholds are fractions of the supply, 30 % and 70 %, so at 5 V it needs 3.5 V for a HIGH, more '
               'than TTL or a 3.3 V part guarantees. <em>74HCT</em> is the same with TTL thresholds, for mixing.',
               '<em>74AC/ACT</em>: faster and stronger than HC, with sharper edges and more ground bounce.',
               '<em>Low-voltage CMOS</em>: <em>74LVC</em> (1.65 to 3.6 V, outputs of 24 mA, inputs that tolerate '
               '5.5 V at any supply), <em>74AHC</em>, <em>74ALVC</em>, <em>74AUC</em> (down to 0.8 V), and '
               '<em>74AUP</em> for the least power. Most new designs use these.',
               '<em>Differential</em> signalling, <em>LVDS</em> and its relatives, for speeds above a few hundred '
               'megabits per second: a 350 mV swing across a 100 Ω pair.'),
            p('A part number spells out what it is. In SN74LVC1G08DBVR: SN is the maker\'s prefix; 74 the '
              'commercial temperature range (54 meant military); LVC the family; 1G a single gate (2G two, 3G '
              'three); 08 the function; DBV the package code, here SOT-23-5; and R tape and reel. The function '
              'numbers are shared across families and makers:'),
            table(['Number', 'Function', 'Number', 'Function'],
                  ['00', 'quad 2-input NAND', '125', 'quad buffer with three-state outputs'],
                  ['02', 'quad 2-input NOR', '138', '3-to-8 decoder'],
                  ['04', 'hex inverter', '164, 595', 'serial-in, parallel-out shift registers'],
                  ['08', 'quad 2-input AND', '165', 'parallel-in, serial-out shift register'],
                  ['14', 'hex Schmitt-trigger inverter', '244, 245', 'octal buffer, octal bus transceiver'],
                  ['32', 'quad 2-input OR', '573, 574', 'octal latch, octal register'],
                  ['74', 'dual D flip-flop', '4053, 4066', 'analog multiplexers and switches'],
                  ['86', 'quad 2-input XOR', '1G, 2G, 3G', 'one, two or three gates in a tiny package']),
            p('Single-gate parts in SOT-23 and SC-70 packages, sometimes called <em>little logic</em>, put one gate '
              'exactly where it is needed instead of routing to a shared quad package.'),
            p('Two families can be joined directly when every guaranteed output level falls inside the input '
              'range the receiver promises to read correctly, and when the driver cannot push the receiver\'s pin '
              'beyond what it tolerates:'),
            eq(r'V_{OH,min} \ge V_{IH,min} \qquad V_{OL,max} \le V_{IL,max} \qquad V_{out,max} \le V_{in,abs\,max}',
               'Logic family compatibility', 'the margins left over are the noise margins; see ' +
               link('06-digital', 'levels', 'Digital logic')),
            fig(levels_fig(), 'For each family, light bars are the output levels it guarantees and dark bars the input '
                'levels it promises to read; between the dark bars, dashed, an input may read either way. A 3.3 V '
                'output never reaches 74HC\'s HIGH band at 5 V, but reaches 74HCT\'s easily.'),
            p('The usual fixes: drive 5 V CMOS from 3.3 V through an HCT part, which has TTL thresholds; feed '
              '5 V signals into 3.3 V logic through a part with 5 V tolerant inputs, such as LVC, powered at '
              '3.3 V; and join 1.8 V to 3.3 V through a level translator with two supplies. Translators come with '
              'a direction pin (the 74LVC8T245 kind), with automatic direction for push-pull signals, or built for '
              'open-drain buses such as I2C; a single MOSFET also works for I2C. See ' +
              link('09-interfaces', 'levels', 'Interfaces') + '.'),
            p('Three habits avoid most trouble with CMOS logic. Tie every unused input high or low: a floating '
              'input drifts to mid-supply, where both its transistors conduct, drawing current and sometimes '
              'oscillating. Never connect two push-pull outputs together, and never let two three-state drivers '
              'drive a bus at once (<em>contention</em>). And feed slow or noisy edges only into Schmitt-trigger '
              'inputs: an ordinary input lingering near its threshold can switch many times and draw current while '
              'it does.'),
            code_set('levels', 'Which of seven families can drive which, checked level by level, and the margins '
                     'left in four pairs.'),
        ]),
        ('power', 'Where a chip\'s power goes', [
            p('A CMOS gate draws almost no current while it sits still. Its power goes in three ways:'),
            ul('<em>Switching</em>. Each time a node rises, the supply charges its capacitance $C$, the gates it '
               'drives, its wiring and its own drains, through the pull-up transistors, which dissipate half the '
               'energy $CV^2$ drawn. When it falls, the pull-down transistors dissipate the stored half. The energy '
               'depends only on the capacitance and voltage, not on how strong the transistors are. Since only some '
               'nodes switch each cycle, an <em>activity factor</em> $\\alpha$ takes the average.',
               '<em>Short circuit</em>. While an input passes through mid-supply both transistors are briefly on '
               'and current flows straight through. It grows with slow input edges and is usually a tenth or so of '
               'the switching power in a well-designed chip.',
               '<em>Leakage</em>. Off transistors are not quite off: current creeps under the gate below threshold, '
               'tunnels through the thin gate oxide, and leaks across reverse-biased junctions. Subthreshold '
               'leakage rises about tenfold for every 60 to 100 mV the threshold is lowered, and it rises steeply '
               'with temperature, so a hot chip leaks more, which heats it more. In a fast chip on a modern process '
               'it can be a third or more of the total.'),
            eq(r'P = \alpha\,C\,V^2 f + V\,I_{leak} + P_{sc}', 'Chip power',
               r'$\alpha C$: the capacitance switched each clock cycle, on average'),
            p('Lowering the voltage cuts switching power with its square, but slows the transistors, because '
              'they deliver less current with less gate drive above their threshold $V_T$. A good fit for modern '
              'short-channel transistors is the alpha-power law:'),
            eq(r'f_{max} \propto \frac{(V - V_T)^{a}}{V} \qquad a \approx 1.2\ \mathrm{to}\ 1.5', 'Alpha-power law',
               'a = 2 for the long-channel square law; velocity saturation lowers it'),
            p('Divide power by frequency and the energy each clock cycle costs appears:'),
            eq(r'E = \frac{P}{f} = \alpha C V^2 + \frac{V\,I_{leak}}{f}', 'Energy per operation',
               'switching energy falls with the voltage squared; leakage energy grows as the cycles get slower'),
            fig(power_fig(), 'The power program\'s core. Left: switching power falls steeply with voltage, leakage '
                'more gently. Right: energy per cycle falls with voltage too, until near threshold the slow cycles '
                'let leakage take over, leaving a voltage of least energy, here 0.40 V.'),
            p('Chips use this in several ways:'),
            ul('<em>Dynamic voltage and frequency scaling</em> (DVFS): the operating system picks among pairs of '
               'voltage and clock rate, <em>operating points</em>, to match the load. Going faster, it raises the '
               'voltage first and then the clock; going slower, the clock first and then the voltage.',
               '<em>Clock gating</em>: stopping the clock to idle blocks, which removes their switching power.',
               '<em>Power gating</em>: switching a block\'s supply off with large transistors, which removes its '
               'leakage too but loses its state unless special retention flip-flops keep it.',
               '<em>Voltage domains</em>: separate rails for blocks that need different speeds, with level '
               'shifters and isolation cells where signals cross between them.',
               '<em>Body bias</em>, on processes that allow it, shifting the threshold: lower for speed, higher for '
               'less leakage when idle.'),
            p('Whether to finish a job fast and then sleep (<em>race to idle</em>) or run slowly at a lower voltage '
              'depends on what sleeping saves. Run slowly, the switching energy per cycle falls with $V^2$. Run '
              'fast, the job finishes sooner, but the energy only drops if the chip can then cut its leakage and '
              'the rest of the system\'s power by sleeping deeply. On a single core with a deep sleep, slowing down '
              'usually wins; on a system with displays, memory and radios that stay powered, racing often does.'),
            p('Power density is the hard limit. A modern processor cannot run all of its transistors flat out at '
              'once without overheating, so parts of it must be idle or slowed at any moment, a constraint '
              'sometimes called <em>dark silicon</em>. It is one reason chips carry specialised blocks for video, '
              'graphics and neural networks, which do their one job for far less energy than a general core.'),
            code_set('power', 'A core\'s switching and leakage power from 0.37 to 1.1 V, its voltage of least energy, '
                     'and three ways to run the same job: slowed down, raced then power-gated, or raced then left '
                     'leaking.'),
        ]),
        ('mcu', 'Microcontrollers', [
            p('A microcontroller is a computer on one chip: a processor core, flash memory for the program, SRAM '
              'for data, peripherals that deal with the outside world, clock sources and a supply regulator. It '
              'runs from one supply, 1.8 to 3.6 V for most and 5 V for some, needs a handful of capacitors to '
              'start, and costs from a few tens of cents to a few tens of dollars. The program runs directly on '
              'the hardware or under a small real-time operating system.'),
            fig(mcu_fig(), 'The parts of a typical 32-bit microcontroller. The core, the DMA controller and the '
                'debug port are masters on the bus matrix; memories and peripherals answer them, the peripherals '
                'through a bridge to a slower bus.'),
            p('The cores:'),
            ul('<em>8-bit</em>: AVR, PIC and the 8051 family. Simple, often 5 V capable, with predictable timing; '
               'still made in huge numbers for small jobs.',
               '<em>Arm Cortex-M</em>, 32-bit: the M0 and M0+ for the smallest and cheapest, the M3, the M4 with '
               'signal-processing instructions and a floating-point unit, the M7 with caches at several hundred '
               'MHz, and the M23, M33, M55 and M85 with TrustZone security, the last two with vector '
               'instructions for signal processing and machine learning.',
               '<em>RISC-V</em>, an open instruction set used by many makers, from tiny cores to multicore parts.',
               '<em>Others</em>: Tensilica Xtensa in the ESP32 family, and makers\' own cores such as Renesas RX.'),
            p('Everything is reached through one flat address space. A typical 32-bit layout puts flash near '
              'address 0 or 0x0800_0000, SRAM at 0x2000_0000 and the peripherals\' control registers from '
              '0x4000_0000: a peripheral is configured by writing to its registers like memory. Flash is slower '
              'than the core at high clock rates, so it is read through wait states, prefetch buffers or a cache.'),
            p('The usual peripherals: GPIO pins, each of which can be handed to one of several peripherals through '
              'a <em>pin multiplexer</em>; timers for PWM, input capture and quadrature encoders; ADCs, typically '
              '12-bit at 1 to 5 million samples a second, DACs and comparators; UART, SPI, I2C and I2S; USB, CAN and '
              'Ethernet on larger parts; a DMA controller that moves data between peripherals and memory without '
              'the core; watchdog timers that reset the chip if the program stops refreshing them; a real-time '
              'clock with a backup supply; and on many parts cryptographic accelerators, a random number generator '
              'and a CRC unit. How each bus works is in ' + link('09-interfaces', 'uart', 'Interfaces') + '.'),
            p('An interrupt controller lets peripherals stop the core and run a handler: on a Cortex-M the '
              'hardware saves registers itself and enters the handler in about a dozen cycles, with priorities and '
              'nesting. Low-power modes trade wake-up time for current: <em>sleep</em> stops the core clock; '
              '<em>stop</em> stops most clocks but keeps SRAM, drawing microamperes; <em>standby</em> or '
              '<em>shutdown</em> turns off nearly everything, drawing under a microampere, and wakes only on a pin, '
              'the real-time clock or a reset, usually losing SRAM.'),
            p('Programs are loaded and debugged through <em>SWD</em> (Serial Wire Debug, two signals, SWDIO and '
              'SWCLK, plus ground and usually reset) on Arm parts, or <em>JTAG</em> (four or five signals). Most '
              'parts also have a bootloader in ROM, chosen by a pin or option bits at reset, that loads a program '
              'over UART, USB or another bus. Read-out protection and secure boot keep a product\'s firmware from '
              'being copied or replaced.'),
            p('What the board must provide, whatever the part:'),
            ul('a 100 nF capacitor at every supply pin, plus bulk capacitance; the analog supply filtered from the '
               'digital one; see ' + link('09-interfaces', 'decoupling', 'Interfaces') + ';',
               'any capacitor the internal core regulator asks for, on its own pin;',
               'the boot-mode pins pulled to the right levels, never left floating;',
               'the reset pin with its pull-up and, often, a small capacitor;',
               'a crystal with the right load capacitors if the internal oscillator is not accurate enough, as for '
               'USB or CAN;',
               'the debug connector, which makes the first bring-up possible; see ' +
               link('10-pcb', 'bringup', 'PCB design') + '.'),
            p('Ordering codes pack the choices into the name. In STM32F103C8T6, STM32 is the family, F a '
              'mainstream line, 103 the series and line, C the pin count (48), 8 the flash size (64 KB), T the '
              'package (LQFP) and 6 the temperature range (−40 to 85 °C). Other makers do the same, and decoding '
              'the code is how to be sure two similar parts have the pins, memory and package wanted.'),
        ]),
        ('soc', 'Processors and systems on chip', [
            p('An application processor runs a full operating system. Its cores have a memory management unit, '
              'which gives each program its own virtual address space, and caches: per core, 32 to 64 KB each for '
              'instructions and data (L1) and a few hundred KB to a few MB (L2), and a shared L3 of several MB. '
              'Memory is external DRAM, reached through an on-chip memory controller. Because it has all of this '
              'and much more on one die, the chip is a <em>system on chip</em>, an SoC.'),
            fig(soc_fig(), 'The blocks of a typical phone or single-board-computer SoC. Everything shares the '
                'interconnect and the external DRAM; a separate power-management chip makes its supplies.'),
            ul('<em>Heterogeneous cores</em>: large fast cores for bursts and small efficient cores for background '
               'work, in one cluster, with the operating system moving tasks between them.',
               '<em>Accelerators</em>: a GPU for graphics and parallel computing, an NPU for neural networks, DSPs '
               'for audio and sensors, an image signal processor for cameras, and video encoders and decoders, each '
               'far more efficient at its job than the CPU.',
               '<em>Interconnect</em>: a network on chip carrying traffic among dozens of blocks, keeping the caches '
               'coherent, and an IOMMU restricting which memory each device may touch.',
               '<em>Interfaces</em>: LPDDR memory, PCI Express, USB, Ethernet, MIPI CSI-2 for cameras and DSI for '
               'displays, HDMI, SD and eMMC or UFS storage, plus the slow buses.',
               '<em>Security</em>: a boot ROM, one-time fuses holding keys, a secure enclave or a trusted execution '
               'environment such as Arm TrustZone, and cryptographic engines.',
               '<em>Always-on domain</em>: a small part that stays powered to handle wake-up, timers and power '
               'sequencing while the rest sleeps.'),
            p('An SoC starts in stages, because nothing but its own ROM exists at first. The <em>boot ROM</em>, '
              'fixed in the silicon, reads straps or fuses to find the boot device (SPI flash, eMMC, UFS, SD, USB), '
              'loads a small first-stage loader into on-chip SRAM and runs it. That loader trains and starts the '
              'DRAM, then loads the main bootloader (U-Boot or a UEFI firmware), which loads the operating system '
              'kernel. With <em>secure boot</em>, each stage checks the next stage\'s signature against a key whose '
              'hash is burned into fuses before running it.'),
            p('An SoC is fed by a <em>PMIC</em>, a power-management chip with a dozen or more regulators, which '
              'brings the rails up in the order the SoC requires and changes the core voltages on command for '
              'DVFS. The board around an SoC is high-speed design throughout: DRAM at several gigabits per second '
              'per pin, BGA packages with hundreds of balls, boards of eight or more layers with controlled '
              'impedance (' + link('13-transmission-lines', 'terminations', 'Transmission lines') + '). Most products '
              'therefore buy the SoC, its memory and PMIC already mounted on a small <em>system-on-module</em> '
              'and design only the carrier board.'),
            p('How fast a processor runs a program depends on three things: how many instructions the program '
              'executes, how many clock cycles each instruction takes on average (<em>CPI</em>, cycles per '
              'instruction, or its inverse IPC), and the clock rate:'),
            eq(r't = \frac{N_{instr} \cdot \mathrm{CPI}}{f} \qquad \mathrm{CPI} = \sum_i F_i\,\mathrm{CPI}_i',
               'Processor performance equation', r'$F_i$: the fraction of instructions in class $i$'),
            p('The clock rate alone says little: a core with a lower clock but fewer cycles per instruction can '
              'be faster. Modern cores issue several instructions each cycle, so their CPI is below 1 when the '
              'caches hit and far above it when they wait for DRAM. Adding cores helps only the part of the work '
              'that can be split among them:'),
            eq(r'S = \frac{1}{(1 - p) + p/n} \qquad S_{max} = \frac{1}{1 - p}', "Amdahl's law",
               'p: the fraction of the time that can run in parallel; n: the cores, or the speed-up of that part'),
            fig(amdahl_fig(), 'Speed-up against cores for four parallel fractions. With 95 % parallel, 16 cores give '
                'about 9 times and no number of cores gives more than 20.'),
            code_set('perf', 'The CPI of an instruction mix and where its cycles go; three cores compared on the '
                     'same program; and Amdahl\'s law for four parallel fractions.'),
        ]),
    ]
    out.extend(sections_tail())
    out.append(sources(out, (
        ('what', (f'{PATTERSON} §1.3, "Technologies for building processors and memory" (pp. 25–27), and §1.5 '
                  '(pp. 39–41)', f'{KANG} §1.1 (pp. 1–5)')),
        ('making', (f'{PATTERSON} §1.7 (pp. 44–48)',)),
        ('kinds', (f'{AOE} §11.4.1 (pp. 782–783)',)),
        ('logic', (f'{AOE} §12.1.1 to §12.1.3 (pp. 790–801)',)),
        ('power', (f'{PATTERSON} §1.5 (pp. 39–41)', f'{KANG} §11.2 and §11.3 (pp. 452–470)')),
        ('mcu', (f'{AOE} §15.3 and §15.3.1 (pp. 1059–1062)',)),
        ('soc', (f'{PATTERSON} §1.3 (pp. 25–27), §1.4 (pp. 26–38), §1.6 (pp. 41–44) and §1.8 (pp. 51–52)',)),
        ('fpga', (f'{AOE} §11.1 to §11.2.6 (pp. 764–770)',)),
        ('clocks', (f'{AOE} §13.13.1 and §13.13.2 (pp. 955–960)', f'{KANG} §13.5 (pp. 549–555)')),
        ('io', (f'{KANG} §13.2 (pp. 535–538), §13.4 (pp. 543–549) and §13.6 (pp. 555–558)',
                f'{AOE} §12.1.5 (pp. 804–806)')),
        ('packages', (f'{KANG} §14.7 (pp. 589–592)',)),
    ), (f'{PATTERSON}: chapter 1, "Computer abstractions and technology".',
        f'{KANG}: §1.1, "Historical perspective"; chapter 11, "Low-power CMOS logic circuits"; chapter 13, "Chip '
        'input and output (I/O) circuits"; §14.7, "Packaging technology".',
        f'{AOE}: chapter 11, "Programmable logic devices"; §12.1, "CMOS and TTL logic interfacing"; §13.13, '
        '"Phase-locked loops"; §15.3, "Overview of popular microcontroller families".'),
        'The sections on process nodes, chiplets, logic part numbers, microcontroller and SoC architecture, '
        'boot sequences, FPGA configuration, I/O cells, moisture sensitivity, thermal parameters, temperature '
        'grades, failure mechanisms and qualification follow manufacturers\' common datasheet practice and the '
        'JEDEC standards J-STD-020, J-STD-033, JESD47, JESD51 and JESD78, AEC-Q100 and IEC 61000-4-2.'))
    return out
