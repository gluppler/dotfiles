
from books import AOE, BRYANT, KANG, MANO, PATTERSON, sources
from page import code_set, eq, fig, link, ol, p, table, ul

NAME = '19-memory'
TITLE = 'Memory: SRAM, DRAM, flash and the rest'
LEDE = ('Memory as parts: the hierarchy from registers to disks and the caches that make it work, static and dynamic '
        'RAM from the cell up, the DDR generations, modules and how a board carries them, error correction, ROM and '
        'EEPROM, flash and the controllers that hide its habits in SD cards, eMMC, UFS and SSDs, the newer '
        'non-volatile memories, and how to choose among them.')

# Fixed greys, so the drawings read the same in both themes.


from memory_figs import hierarchy_fig, cache_fig, sram_fig, dram_cell_fig, dram_array_fig, dram_timing_fig, ddr_fig, modules_fig, flyby_fig, hamming_fig, floating_gate_fig, nand_nor_fig, vt_fig, flash_org_fig, wa_fig, storage_fig


def sections():
    out = [
        ('kinds', 'Kinds of memory', [
            p('Every digital system keeps data in memories that trade speed, density, cost, endurance and whether '
              'they forget when the power goes. <em>Volatile</em> memories, static and dynamic RAM, lose their '
              'contents without power; <em>non-volatile</em> ones, ROM, EEPROM, flash and the newer magnetic and '
              'ferroelectric memories, keep them for years. <em>Random access</em> means any word can be reached in '
              'the same time, whatever was read before; block devices such as NAND flash and disks are read and '
              'written a page or a sector at a time.'),
            p('A memory chip is an array of cells with a decoder for each address. With $a$ address lines it holds '
              '$2^a$ words, each as wide as its data bus:'),
            eq(r'C = 2^{a} \times w', 'Memory capacity',
               'a: address lines; w: bits per word. A 32K × 8 SRAM has 15 address lines and 8 data lines'),
            p('Decoding 15 lines to 32768 word lines in one step would need a 32768-output decoder and a very long, '
              'thin array. Instead the cells are arranged nearly square and the address is split: the upper bits '
              'choose a row through a row decoder, the lower bits choose a column through a column multiplexer. '
              'This <em>two-dimensional</em> or coincident decoding is used in every memory, and DRAM goes further '
              'by sending the row and column halves of the address over the same pins one after the other.'),
            table(['Memory', 'Cell', 'Keeps data', 'Read', 'Write', 'Wears out after', 'Typical use'],
                  ['SRAM', 'six transistors', 'while powered', 'ns', 'ns', 'never', 'caches, registers, MCU RAM'],
                  ['DRAM', 'transistor and capacitor', 'tens of ms, so refreshed', 'tens of ns', 'tens of ns',
                   'never', 'main memory'],
                  ['mask ROM, OTP', 'transistor or fuse', 'for good', 'ns', 'once, at the factory or by the user',
                   'one write', 'boot code, keys, trimming'],
                  ['EEPROM', 'floating-gate cell and select transistor', 'decades', 'µs (serial)',
                   'ms per byte or page', 'about 10⁶ writes', 'settings, calibration'],
                  ['NOR flash', 'floating-gate cell', 'decades', 'tens of ns', 'µs per word, erase by sector',
                   '10⁴ to 10⁵ erases', 'program code, firmware'],
                  ['NAND flash', 'cells in series strings', 'years', 'tens of µs per page', 'hundreds of µs per page',
                   '10³ to 10⁵ erases', 'files, SSDs, cards'],
                  ['FRAM', 'ferroelectric capacitor', 'decades', 'tens of ns', 'tens of ns', '10¹² to 10¹⁴',
                   'logging, metering'],
                  ['MRAM', 'magnetic tunnel junction', 'decades', 'tens of ns', 'tens of ns', 'about unlimited',
                   'industrial, embedded code'], wide=True),
        ]),
        ('hierarchy', 'The memory hierarchy and caches', [
            p('No single memory is fast, large and cheap at once. Fast memory is built close to the processor in '
              'small amounts, and cheap memory is slow and far away. Programs make the arrangement work because '
              'their accesses have <em>locality</em>: an address used now is likely to be used again soon (temporal '
              'locality), and so are its neighbours (spatial locality), as when a loop walks an array. So each level '
              'keeps copies of what was used recently from the level below, and most accesses are served from '
              'the fast levels.'),
            fig(hierarchy_fig(), 'The hierarchy in a desktop or server computer. From one level to the next the '
                'access time grows by roughly ten times and the size by more.'),
            p('A <em>cache</em> holds copies of memory in fixed-size <em>lines</em> (or blocks), 32 to 128 bytes, '
              '64 in most processors. Each address is split into three fields. The <em>offset</em> picks a byte in '
              'the line; the <em>index</em> picks the set where the line may live; the <em>tag</em>, the rest, is '
              'stored with the line to say which part of memory it came from, together with a <em>valid</em> bit:'),
            eq(r'b_{offset} = \log_2 B \qquad b_{index} = \log_2 \frac{C}{B\,W} \qquad b_{tag} = b_{address} - '
               r'b_{index} - b_{offset}', 'Cache address fields', 'C: capacity; B: line size; W: ways'),
            ul('<em>Direct-mapped</em> (one way): each line has exactly one place. Simple and fast, but two lines '
               'that share an index throw each other out.',
               '<em>Set-associative</em> (W ways): a line may sit in any of W places in its set, all compared at '
               'once. Two to sixteen ways are common.',
               '<em>Fully associative</em>: any line anywhere. Used for small structures such as the translation '
               'buffer of the memory management unit.'),
            fig(cache_fig(), 'A lookup in a two-way cache of 1 KiB with 16-byte lines: 32 sets, so a 5-bit index and '
                'a 4-bit offset. The index picks a set, both ways\' tags are compared with the address\'s tag at '
                'once, and a match with the valid bit set is a hit.'),
            p('On a miss the cache fetches the whole line from the next level and, if the set is full, evicts one: '
              'usually the least recently used (LRU), or an approximation of it. Misses come in three kinds: '
              '<em>compulsory</em> (the first touch of a line), <em>capacity</em> (the working set is larger than the '
              'cache) and <em>conflict</em> (too many lines share a set, though the cache has room). Larger lines '
              'catch more spatial locality but take longer to fetch and leave fewer lines in the cache. More ways '
              'cut conflict misses at the cost of comparators and a little time.'),
            p('Writes are handled by one of two policies. <em>Write-through</em> sends every write on to the next '
              'level as well, usually through a small write buffer so the processor need not wait. '
              '<em>Write-back</em> only marks the line <em>dirty</em> and writes it out when it is evicted, which '
              'saves traffic when a line is written many times. Where devices also read and write memory, by DMA, '
              'the caches must be kept coherent: larger processors snoop the bus in hardware; on microcontrollers '
              'such as a Cortex-M7, software cleans the cache before a DMA transfer out of memory and invalidates it '
              'after one into memory.'),
            p('The average time per access combines the levels:'),
            eq(r't_{avg} = t_{hit} + m\,t_{miss} \qquad t_{miss,L1} = t_{L2} + m_{L2}\,t_{DRAM}',
               'Average memory access time', 'm: the miss rate of a level; each level\'s miss time is the average '
                                             'access time of the level below'),
            p('With an L1 of 1 ns missing 5 % of the time and DRAM at 80 ns the average is 5 ns, five times the L1; '
              'an L2 of 4 ns that catches 80 % of those misses brings it to 2 ns. Because DRAM is so much slower '
              'than the core, the order in which a program walks its data matters as much as the number of '
              'operations: walking a matrix along its rows uses every byte of each line fetched; walking down its '
              'columns uses one number per line and, when the stride is a power of two, crowds a few sets.'),
            p('Main memory is built to feed the caches. A wider bus between cache and memory moves a whole line in '
              'fewer transfers; <em>interleaving</em> spreads consecutive lines across banks so their access times '
              'overlap; and DRAM\'s burst transfers deliver a line in one request. All three ideas reappear in the '
              'DDR interface below.'),
            code_set('cache', 'Four caches of 1 KiB against four ways of walking memory, and the average access time '
                     'with and without an L2.'),
        ]),
        ('sram', 'Static RAM', [
            p('A static RAM cell is a latch: two inverters, each driving the other\'s input, hold a bit for as long as '
              'power lasts with no refresh. Two access transistors, switched by the <em>word line</em>, connect the '
              'latch\'s two nodes to a pair of <em>bit lines</em> that carry the bit and its complement. Six '
              'transistors in all; older parts replaced the two P-channel loads with high-value resistors to save '
              'area, at the cost of standby current.'),
            fig(sram_fig(), 'The 6T cell. BL and BLB are the bit line and its complement, shared by every cell in the '
                'column; the word line is shared by every cell in the row.'),
            p('Reading must not upset the cell. Both bit lines are first precharged high; when the word line rises, '
              'the node holding 0 pulls its bit line down through the access transistor and the pull-down '
              'transistor in series. If the access transistor were stronger than the pull-down, the node would rise '
              'far enough to flip the latch, so the pull-down transistors are made about twice as strong (the '
              '<em>cell ratio</em>). Writing must succeed: the write drivers pull one bit line hard to 0, and the '
              'access transistor must overpower the P-channel pull-up on that side, so the pull-ups are the weakest '
              'of the six. Between them, these ratios set the transistor sizes and the cell\'s area, roughly 100 to '
              '150 F² (F being the process\'s feature size), against 6 to 8 F² for a DRAM cell.'),
            p('A bit line has hundreds of cells on it and a large capacitance, and a cell\'s small transistors '
              'discharge it slowly. Rather than wait for a full swing, a <em>sense amplifier</em> detects the first '
              'tenth of a volt of difference between the two bit lines and amplifies it: a differential amplifier, or '
              'a cross-coupled latch that is released once the difference has formed and then snaps to full levels. '
              'The column multiplexer, the row decoder (a NOR or NAND of the address bits for each word line, '
              'usually predecoded in groups), the precharge circuits and the write drivers complete the array.'),
            p('As parts, SRAMs come in several forms:'),
            ul('<em>Asynchronous SRAM</em>: address in, data out after the access time, 10 to 70 ns; control by chip '
               'enable (/CE), output enable (/OE) and write enable (/WE). The 62256 (32K × 8) and its larger '
               'relatives up to a few megabytes; still used beside FPGAs and older processors, and with a battery '
               'as non-volatile storage, since a CMOS SRAM idles at microamperes.',
               '<em>Synchronous SRAM</em>: registered inputs and outputs on a clock, burst counters, pipelined; and '
               '<em>QDR</em> SRAM with separate read and write ports at double data rate, for network equipment.',
               '<em>Pseudo-static RAM</em> (PSRAM): DRAM cells behind an SRAM-like or serial interface that refreshes '
               'itself, giving megabytes cheaply; the 8 MB QSPI or OPI PSRAM beside many Wi-Fi microcontrollers is '
               'this.',
               '<em>Embedded SRAM</em>: the RAM of every microcontroller, the caches and register files of every '
               'processor, the block RAM of FPGAs. Most SRAM in the world is on the same die as the logic it serves.'),
            p('An SRAM is the simplest memory to use: put the address on the pins, assert /CE and /OE, and read the '
              'data once the access time has passed. Its cost per bit is many times DRAM\'s, which limits it to '
              'small and fast memories.'),
        ]),
        ('dram', 'Dynamic RAM', [
            p('A DRAM cell is one transistor and one capacitor: the bit is the presence or absence of charge on a '
              'capacitor of 10 to 30 fF, built as a deep trench in the silicon or a tall cylinder above it. The '
              'transistor connects the capacitor to a bit line when the word line rises. With a single small '
              'transistor and a capacitor stacked over it, a cell is a fraction of an SRAM cell\'s size, which is '
              'why main memory is DRAM.'),
            fig(dram_cell_fig(), 'Left: the cell and its bit line. Right: a read, as in the refresh program. The bit '
                'line rests at half the supply; when the word line rises it moves 120 mV towards the stored level; '
                'then the sense amplifier drives it fully, writing the cell back (dashed).'),
            p('Reading is delicate because the bit line\'s capacitance $C_b$ is several times the cell\'s $C_s$. The '
              'bit line is precharged to $V_{DD}/2$; when the cell is connected, the two capacitances share their '
              'charge, and the bit line moves only by:'),
            eq(r'\Delta V = \left(V_{cell} - \frac{V_{DD}}{2}\right) \frac{C_s}{C_s + C_b}', 'Charge sharing',
               'a 25 fF cell on a 100 fF bit line at 1.2 V gives ±120 mV'),
            p('A sense amplifier, a cross-coupled latch between this bit line and a neighbouring one left at '
              '$V_{DD}/2$ as the reference, sees the difference and drives both lines to full levels. Reading has '
              'drained the cell, but since the word line is still on, the restored bit line charges it back: every '
              'read rewrites the row. The three phases, precharge, charge sharing and sensing with write-back, are '
              'the rhythm of every DRAM access.'),
            p('The charge leaks away, through the transistor\'s junction and subthreshold current, faster when hot. '
              'The cell keeps its data only until its voltage falls to where the sense amplifier can no longer '
              'tell it from the reference:'),
            eq(r't_{ret} = \frac{C_s\,\Delta V_{allowed}}{I_{leak}}', 'Cell retention time',
               'most cells hold for seconds; the specification is set by the weakest cells in the chip'),
            p('So every row must be read and rewritten periodically: <em>refresh</em>. A DDR4 chip guarantees its '
              'data for 64 ms at up to 85 °C and must receive 8192 refresh commands in that window, one every '
              '7.8 µs. Each refreshes a few rows of every bank and keeps the chip busy for the refresh cycle time '
              '$t_{RFC}$, a few hundred nanoseconds, during which it serves nothing else. Leakage roughly doubles '
              'for each 10 °C, so above 85 °C the rate doubles. As chips grow, each refresh has more rows to do and '
              '$t_{RFC}$ lengthens:'),
            eq(r't_{REFI} = \frac{t_{window}}{8192} \qquad \mathrm{busy} = \frac{t_{RFC}}{t_{REFI}}',
               'DRAM refresh overhead'),
            p('In <em>self-refresh</em>, a low-power state, the chip times its own refreshes while the controller '
              'and clock are off; that is how a sleeping phone or laptop keeps its memory. Refresh is the reason '
              'DRAM draws power even when idle.'),
            fig(dram_array_fig(), 'A bank is a large array: a row address opens one row into the sense amplifiers, '
                'the row buffer; column addresses then read and write within it. A DDR4 chip has sixteen banks in '
                'four groups, each able to hold a different row open.'),
            p('A chip has several independent <em>banks</em>, each an array with its own row buffer. Access is in '
              'two steps, which is why DRAM addresses are multiplexed. <em>Activate</em> (ACT, once called RAS, the '
              'row address strobe) sends a bank and row address and copies that row, 1 to 2 KiB, into the bank\'s '
              'sense amplifiers. <em>Read</em> or <em>write</em> (RD, WR; once CAS, the column address strobe) then '
              'transfers a burst of data from a column of the open row. <em>Precharge</em> (PRE) writes the row back '
              'and readies the bank for another. The timing parameters name the waits between them:'),
            ul('$t_{RCD}$: from activate to the first read or write;',
               'CL, the CAS latency: from a read command to the first data, in clock cycles;',
               '$t_{RP}$: from precharge to the next activate in the same bank;',
               '$t_{RAS}$: the least time a row must stay open, and $t_{RC} = t_{RAS} + t_{RP}$, the least time '
               'between activates of one bank;',
               '$t_{RRD}$ and $t_{FAW}$: how closely activates to different banks may follow each other, limited '
               'by the current each draws;',
               'the burst: 8 transfers (DDR3, DDR4) or 16 (DDR5, LPDDR4 and 5), half as many clock cycles.'),
            eq(r't_{hit} = (CL + BL/2)\,t_{CK} \qquad t_{empty} = t_{RCD} + t_{hit} \qquad t_{miss} = t_{RP} + '
               r't_{RCD} + t_{hit}', 'DRAM access time',
               'hit: the row is open; empty: the bank is idle; miss: another row is open'),
            fig(dram_timing_fig(), 'The three cases for one read in the timing program: the row already open, the '
                'bank idle, and another row open that must first be closed.'),
            p('The controller keeps rows open when the next access is likely to hit them (an <em>open-page</em> '
              'policy) or closes them at once when accesses are scattered, and reorders requests to collect hits '
              'and spread work across banks. Random lines from one bank arrive no faster than one per $t_{RC}$, '
              'about 46 ns, a few percent of the bus\'s capacity, so bandwidth comes from many banks working at '
              'once.'),
            p('Hammering one row with activations thousands of times within a refresh window disturbs the cells of '
              'its neighbours and can flip their bits: <em>row hammer</em>. It became a security problem when '
              'programs used it to change memory they could not write. Chips and controllers count activations and '
              'refresh the neighbours of busy rows (target row refresh, and in DDR5 refresh management), and ECC '
              'catches most of the rest.'),
            code_set('refresh', 'The signal a cell gives its bit line, how long cells hold their charge, and the '
                     'share of time refresh takes in five chips.'),
        ]),
        ('ddr', 'SDRAM generations, modules and other DRAMs', [
            p('The DRAMs of the 1990s became <em>synchronous</em> (SDRAM): commands registered on a clock edge, '
              'internal banks and bursts, and programmable latency set in mode registers. <em>DDR</em> SDRAM then '
              'moved data on both edges of the clock, and each generation since has fetched more bits from the '
              'array at once (the <em>prefetch</em>) and serialised them faster on the pins, because the array '
              'itself has not become much faster: the rate divided by the prefetch, the array\'s own clock, has stayed '
              'between 100 and 400 MHz from DDR-200 to DDR5-6400.'),
            fig(ddr_fig(), 'Left: the transfer rates of each generation, with its supply voltage and prefetch. '
                'Right: the latency to the first word, from the timing program, has hardly changed in twenty years.'),
            table(['Generation', 'Transfers, MT/s', 'Supply', 'Prefetch', 'What changed'],
                  ['SDR SDRAM', '66 to 133', '3.3 V', '1n', 'clocked interface, banks, bursts'],
                  ['DDR', '200 to 400', '2.5 V', '2n', 'both clock edges; a data strobe, DQS, per byte'],
                  ['DDR2', '400 to 1066', '1.8 V', '4n', 'on-die termination; posted CAS'],
                  ['DDR3', '800 to 2133', '1.5 V; 1.35 V for DDR3L', '8n', 'fly-by routing and write leveling; '
                   'ZQ calibration'],
                  ['DDR4', '1600 to 3200', '1.2 V, with 2.5 V V<sub>PP</sub>', '8n', 'bank groups; data bus inversion; '
                   'pseudo-open-drain I/O'],
                  ['DDR5', '4800 to 8800', '1.1 V, from a regulator on the module', '16n', 'two 32-bit subchannels per '
                   'module; on-die ECC; same-bank refresh; burst of 16'], wide=True),
            p('The transfer rate counts transfers per second on each pin; the clock is half of it. CAS latency is '
              'given in clock cycles, so a larger CL at a faster clock can mean the same time:'),
            eq(r't_{CL} = CL \times \frac{2000}{R}\ \mathrm{ns}', 'CAS latency in time',
               'R in MT/s: DDR4-3200 CL22 and DDR3-1600 CL11 are both 13.75 ns'),
            eq(r'B_{peak} = R \times \frac{w}{8}', 'Peak memory bandwidth',
               'R: transfers per second; w: data bus width in bits. A 64-bit DDR4-3200 channel gives 25.6 GB/s'),
            p('A chip is described by its density and its width: an 8 Gb ×8 DDR4 chip has eight data pins, and '
              'inside, four bank groups of four banks, each of 65536 rows of 1024 columns of 8 bits:'),
            eq(r'C_{chip} = G \times K \times 2^{r} \times 2^{c} \times w', 'DRAM chip capacity',
               'G bank groups of K banks; r row and c column address bits; w data pins'),
            p('A <em>rank</em> is a set of chips side by side filling the 64-bit bus: eight ×8 chips, sixteen ×4 or '
              'four ×16. A module may carry one or two ranks (or four), selected by chip-select lines, and an ECC '
              'module adds 8 bits, one more ×8 chip per rank, for a 72-bit bus. On a DDR5 module the 64 bits are two '
              'independent 32-bit subchannels, each with its own ECC bits on ECC modules (40 bits each).'),
            fig(modules_fig(), 'Left: a DIMM and a SO-DIMM; laptops and phones increasingly solder LPDDR to the board '
                'instead. Middle: a DDR4 chip from below. Right: high-bandwidth memory, a stack of DRAM dies on a '
                'silicon interposer beside the processor that uses it.'),
            ul('<em>UDIMM</em> and <em>SO-DIMM</em>: unbuffered modules for desktops and laptops. DDR4 DIMMs have 288 '
               'pins and SO-DIMMs 260; DDR5 keeps 288 and 262 with different keys, so generations cannot be mixed.',
               '<em>RDIMM</em>: a registering clock driver buffers address and command, so a server channel can drive '
               'more ranks; <em>LRDIMM</em> buffers the data too.',
               '<em>CAMM2</em>: a flat compression-mounted module for thin laptops, with LPDDR or DDR.',
               'Every module carries a small EEPROM, the <em>SPD</em> (serial presence detect), read over I2C, that '
               'describes its chips, ranks and timings; the firmware reads it at boot to set up the controller. '
               'Overclocking profiles are extra tables in the same EEPROM.',
               'DDR5 modules carry their own power-management chip, making the 1.1 V rails from 5 V (client) or '
               '12 V (server).'),
            p('Other DRAMs trade the same cells for different interfaces:'),
            ul('<em>LPDDR</em> (4, 4X, 5, 5X): for phones and laptops, soldered beside or stacked on the processor, '
               'with narrow 16-bit channels, low-swing I/O (0.6 V or less on LPDDR4X and later), deep power-down and '
               'partial-array self-refresh. Rates up to 8533 MT/s and beyond.',
               '<em>GDDR</em> (5, 6, 6X, 7): for graphics, 32 bits per chip at 14 to 32 Gb/s per pin, each chip '
               'point to point with the processor; GDDR6X and GDDR7 use multilevel signalling.',
               '<em>HBM</em>: four to sixteen DRAM dies stacked on a logic die and joined by through-silicon vias, '
               'with a 1024-bit interface at modest speed per pin, placed beside the processor on a silicon '
               'interposer; hundreds of GB/s to over a TB/s per stack, for accelerators.',
               '<em>Embedded DRAM</em>: DRAM cells on a logic die, now rare.'),
            code_set('geometry', 'Five DRAM chips\' organisation and capacity, five DDR4 modules, and how a memory '
                     'controller splits a physical address. The Verilog <code>addrmap</code> is the hardware: wires '
                     'that slice the address.'),
            code_set('timing', 'Seven DDR generations\' latency and bandwidth, four other kinds of DRAM, and the '
                     'three cases of a DDR4 read.'),
        ]),
        ('board', 'DRAM on a board', [
            p('DDR interfaces are among the fastest buses on an ordinary board, and their layout follows rules that '
              'come from the chips\' datasheets and the processor maker\'s design guide. The signals divide into '
              'groups:'),
            ul('<em>Data</em> (DQ), with a data mask or inversion line, and a differential <em>strobe</em> (DQS) per '
               'byte lane: bidirectional, point to point between the controller and each chip, and captured by the '
               'strobe, not the clock.',
               '<em>Address, command and control</em> (and the differential clock): one-way from the controller to '
               'every chip, shared by all of them.',
               'Supplies: V<sub>DD</sub> and V<sub>DDQ</sub>, V<sub>PP</sub> for the word lines on DDR4, a '
               'reference voltage V<sub>REF</sub>, and V<sub>TT</sub> = V<sub>DDQ</sub>/2 for the address '
               'terminations.'),
            fig(flyby_fig(), 'The fly-by topology. Data lanes run to each chip separately; the address, command and '
                'clock bus passes each chip in turn with short stubs and ends in resistors to V<sub>TT</sub>.'),
            p('Since DDR3, the shared address, command and clock lines are routed as a <em>fly-by</em> chain past '
              'each chip, ending in a termination to V<sub>TT</sub>, instead of a tree with equal branches. The '
              'chain is a clean transmission line with small stubs (' +
              link('13-transmission-lines', 'terminations', 'Transmission lines') + '), but each chip receives the '
              'clock a little later than the one before. The controller compensates with <em>write leveling</em>: '
              'at start-up it moves each byte lane\'s strobe until it lines up with the clock as that chip sees it. '
              'Data lines are terminated inside the chips by <em>on-die termination</em>, switched on only for the '
              'chip being written; output drivers and terminations are calibrated against a precise 240 Ω resistor '
              'on each chip\'s ZQ pin.'),
            p('At start-up the controller also <em>trains</em> the interface: it finds when read data arrives, '
              'centres each strobe in its data eye, and on DDR4 and later sets each chip\'s internal input '
              'reference. Training is why a new DDR board can fail to boot with no visible fault, and why '
              'processor makers supply tools that report the eye margins of each lane.'),
            p('Within a byte lane, the bits must arrive together, because one strobe captures them all. A bit '
              'lasts one unit interval, $1/R$; a fraction of it is left for differences in trace length, and the '
              'trace delay $t_{pd}$ turns it into millimetres:'),
            eq(r'\Delta L_{max} = \frac{k\,UI}{t_{pd}} \qquad UI = \frac{1}{R} \qquad t_{pd} = '
               r'\frac{\sqrt{\varepsilon_{eff}}}{c}', 'Length matching',
               'k: the share of the UI allowed; about 6.7 ps/mm in FR-4 stripline and 5.8 ps/mm in microstrip'),
            p('Typical rules, to be replaced by the design guide\'s own: match each byte lane and its strobe within '
              'a few millimetres at DDR4 speeds; keep the lane on one layer with one reference plane; route the '
              'strobe and clock pairs as differential pairs with matched halves; match the address bus to the '
              'clock; keep 40 Ω or 50 Ω impedance; leave three trace widths between lanes; and place the decoupling '
              'and the V<sub>TT</sub> regulator close. Count the delay of vias and of the package, which the '
              'processor maker lists per pin. See ' + link('10-pcb', 'impedance', 'PCB design') + '.'),
            code_set('skew', 'The unit interval, a 10 % budget and the length mismatch it allows, for six DDR speeds '
                     'on stripline and microstrip.'),
        ]),
        ('ecc', 'Errors and error correction', [
            p('Memories make errors. <em>Soft errors</em> are bits flipped without damage: an alpha particle from '
              'trace radioactivity in the package, a neutron from cosmic rays, a weak cell, row hammer, noise. '
              '<em>Hard errors</em> are cells, wires or whole chips that have failed. A large server sees many soft '
              'errors a year, and the rate rises with altitude. The defence is to store extra bits from which '
              'errors can be found and corrected.'),
            p('A single parity bit detects any one flipped bit but cannot say which. A Hamming code adds several '
              'check bits, each the parity of a different subset of positions, chosen so that the pattern of '
              'failing checks, the <em>syndrome</em>, is the binary number of the flipped position. With $r$ check '
              'bits for $k$ data bits, the syndrome must name every one of the $k + r$ positions or none:'),
            eq(r'2^{r} \ge k + r + 1 \qquad n = k + r + 1', 'Hamming check bits',
               'n: the codeword with one more parity bit, for SEC-DED; 64 data bits need 8 bits, the 72-bit ECC bus'),
            fig(hamming_fig(), 'Positions 1 to 12 hold the eight data bits and the check bits at the powers of two. '
                'Each check bit covers the positions whose number has its bit set; p0 covers all. The ecc program\'s '
                'byte a5 is stored as the bottom row.'),
            p('Adding one more parity bit over the whole word makes the code <em>SEC-DED</em>: single error '
              'correcting, double error detecting. One flipped bit makes the overall parity wrong and the syndrome '
              'names it; two flipped bits leave the parity right but the syndrome non-zero, which is reported as '
              'uncorrectable rather than "corrected" wrongly. Codes over longer words cost relatively less: 5 check '
              'bits for 8 data bits, 8 for 64, 9 for 128.'),
            p('Practical memory systems build on this:'),
            ul('<em>ECC modules</em>: 72-bit DDR4 with SEC-DED over each 64-bit word, corrected by the controller.',
               '<em>Chipkill</em> and similar symbol codes on servers: the check bits are arranged so that the '
               'failure of an entire chip is corrected.',
               '<em>On-die ECC</em> in DDR5 and LPDDR: each chip corrects single-bit errors inside itself, invisibly, '
               'to cope with weaker cells. It does not replace module ECC, because it cannot see errors on the bus '
               'or report what it corrected.',
               '<em>Scrubbing</em>: the controller reads all memory in the background and writes back corrected '
               'words, so that single errors are fixed before a second one joins them.',
               'Flash uses much stronger codes, BCH and LDPC, correcting tens of bits per kilobyte (see below).'),
            code_set('ecc', 'A SEC-DED code for a byte: the codeword, the effect of single and double errors, a check '
                     'of every one of them, and the cost for longer words. The Verilog <code>secded_enc</code> and '
                     '<code>secded_dec</code> are the hardware: XOR trees.'),
        ]),
        ('rom', 'ROM, OTP, EPROM and EEPROM', [
            p('A <em>read-only memory</em> stores a fixed table: give it an address and it returns the word stored '
              'there. Since any truth table is such a table, a ROM can also implement any combinational function of '
              'its address inputs, as a lookup table does in an FPGA.'),
            p('In a <em>mask ROM</em> the data is set by one of the chip\'s masks during manufacture, by the presence '
              'or absence of a transistor (or its contact) at each crossing of a word line and a bit line. In a '
              '<em>NOR ROM</em> the transistors of a column are in parallel from the bit line to ground: raising a '
              'word line pulls down every bit line with a transistor in that row, reading 0 there. In a <em>NAND '
              'ROM</em> the transistors of a column are in series; all word lines are held high except the selected '
              'one, which is lowered, so the column conducts unless the selected position has a transistor. NAND is '
              'denser but slower. Mask ROM is the cheapest memory in volume and is used for boot code and fixed '
              'tables inside chips.'),
            ul('<em>OTP</em> (one-time programmable): fuses or antifuses blown once, by the maker or the user, for '
               'serial numbers, calibration trims, keys and secure-boot settings.',
               '<em>EPROM</em>: floating-gate cells (below) programmed electrically and erased by ultraviolet light '
               'through a quartz window. Plastic versions without the window were sold as OTP. Now obsolete.',
               '<em>EEPROM</em> (electrically erasable): each byte can be erased and rewritten in the circuit. A '
               'thin tunnel oxide lets electrons tunnel onto or off the floating gate under a high field '
               '(Fowler-Nordheim tunnelling); a select transistor beside each cell lets bytes be changed '
               'individually, which makes the cell large.'),
            p('Serial EEPROMs are the common part: the 24-series on I2C (a 24C02 holds 2 Kbit), the 25-series on '
              'SPI and the 93-series on Microwire, from 128 bits to a few megabits in SOT-23, SOIC-8 and tiny '
              'packages. A write sends the address and up to a page of bytes (8 to 256), then the chip spends about '
              '5 ms erasing and programming them, generating its own high voltage with a charge pump, during which '
              'it ignores further commands; on I2C the controller polls until the chip acknowledges again. Writes '
              'to bytes outside the current page wrap round within it. Endurance is about a million writes per '
              'byte, and retention a century or more at room temperature. Many microcontrollers emulate EEPROM in a '
              'reserved part of their flash, which is erased a page at a time and lasts fewer cycles.'),
            p('Wear sets the design. A value rewritten in the same place every 10 seconds wears out a million-cycle '
              'byte in four months. Spreading writes over a ring of slots divides the wear by the number of slots:'),
            eq(r'N_{slots} = \left\lceil \frac{N_{writes}}{E} \right\rceil', 'Wear spreading',
               'E: the endurance of one slot; store a sequence number in each record rather than a pointer, which '
               'would itself wear out'),
            p('A write must also finish once started. If the supply can fail during the 5 ms, the board must hold it '
              'up long enough, or the record must carry a checksum so a torn write is recognised and discarded:'),
            eq(r'C = \frac{I\,t}{\Delta V}', 'Write hold-up capacitance',
               'I: the current while writing; t: the write time; ΔV: how far the supply may fall'),
        ]),
        ('flash', 'Flash memory', [
            p('Flash is EEPROM without the per-cell select transistor: cells are erased together in large blocks, '
              'which makes each cell little larger than one transistor. The cell is a MOSFET with an extra gate, '
              'the <em>floating gate</em>, surrounded by insulator between the channel and the control gate. '
              'Electrons placed on it stay for years and raise the threshold voltage, so at a read voltage between '
              'the two thresholds an erased cell conducts and a programmed one does not. Most modern NAND stores '
              'the charge in a layer of silicon nitride instead of a conducting gate, a <em>charge trap</em>, which '
              'works the same way and tolerates defects in the oxide better.'),
            fig(floating_gate_fig(), 'Left: the cell. Right: its drain current against gate voltage when erased and '
                'when programmed; reading at a voltage between the two thresholds tells them apart.'),
            p('Programming pushes electrons onto the gate, by Fowler-Nordheim tunnelling with about 20 V on the '
              'control gate (NAND) or by hot electrons from a strong drain current (NOR). Erasing pulls them off '
              'by tunnelling, a whole block at once. Each cycle damages the tunnel oxide a little, trapping charge '
              'in it, until cells no longer program or hold reliably: the <em>endurance</em> limit. Charge also '
              'slowly leaks, faster when hot and when the cell is worn, which limits <em>retention</em>. Reading '
              'a cell many times, or programming its neighbours, disturbs it slightly.'),
            fig(nand_nor_fig(), 'Left: NOR, each cell between the bit line and ground. Right: a NAND string of 64 '
                'cells between two select transistors.'),
            ul('<em>NOR flash</em>: random access reads in tens of nanoseconds, so code can execute in place; '
               'program by word in microseconds, erase by sector (4 to 64 KiB) in tens to hundreds of '
               'milliseconds; 10⁴ to 10⁵ cycles. Today mostly <em>serial NOR</em>: 25-series SPI flash with 1, 2, '
               '4 or 8 data lines (quad and octal SPI), 1 Mbit to 2 Gbit, read at 50 to 200 MB/s, holding the '
               'firmware of PCs, routers, FPGAs and microcontrollers; many processors map it into their address '
               'space and run code from it through a cache.',
               '<em>NAND flash</em>: reads, programs and erases in pages and blocks, but is far denser and cheaper per '
               'bit. Raw NAND speaks the ONFI or Toggle interface: commands, addresses and data over an 8-bit bus. '
               'Most NAND reaches products behind a controller.'),
            fig(flash_org_fig(), 'A NAND die: planes of blocks of pages. A page, with spare bytes for ECC, is the unit '
                'of reading and programming; a block of hundreds of pages is the unit of erasing.'),
            p('Modern NAND is built in three dimensions: strings of cells run vertically through stacks of more than '
              'a hundred, and now several hundred, word-line layers, with the control logic built underneath. '
              'Several bits are stored per cell by placing the threshold at one of many levels:'),
            eq(r'N = 2^{n} \qquad \Delta V_T = \frac{V_{window}}{2^{n} - 1}', 'Flash threshold states',
               'n: bits per cell; the levels crowd together as n grows'),
            fig(vt_fig(), 'Thresholds across many cells. SLC needs one read reference, MLC three, TLC seven; with each '
                'bit the distributions must be placed more tightly, which needs slower programming and stronger '
                'ECC, and they spread faster as cells wear.'),
            p('Every page carries spare bytes for an error-correcting code, BCH for simpler NAND and LDPC for TLC '
              'and QLC, and new chips arrive with some bad blocks, marked at the factory, while more fail in use. '
              'NAND is therefore never used without ECC and bad-block management, and almost never without wear '
              'levelling. A drive\'s endurance follows from its capacity, its cells\' erase cycles and how many '
              'flash writes each host write causes:'),
            eq(r'TBW = \frac{C \times N_{PE}}{WAF}', 'Flash endurance',
               'C: capacity; $N_{PE}$: program and erase cycles; WAF: write amplification'),
            code_set('flash', 'Threshold states for one to four bits per cell, the endurance of a 1 TB drive of each '
                     'kind, the life of an SD card under small writes, and the spare space hidden by counting in '
                     'GiB.'),
        ]),
        ('managed', 'Managed flash: SD cards, eMMC, UFS and SSDs', [
            p('Most flash is sold with a controller in front of it that makes it look like a disk of sectors that '
              'can be rewritten freely. The controller\'s firmware, the <em>flash translation layer</em> (FTL), '
              'keeps a map from logical sectors to physical pages and does several jobs:'),
            ul('<em>Out-of-place writes</em>: a rewritten sector goes to a fresh page and the old copy is marked '
               'stale, since flash cannot overwrite in place.',
               '<em>Garbage collection</em>: when free blocks run short, it chooses blocks with few valid pages, '
               'copies those forward, and erases the blocks.',
               '<em>Wear levelling</em>: it spreads erases across all blocks, moving rarely changed data now and '
               'then so its blocks share the wear.',
               '<em>ECC and bad blocks</em>: it corrects every page read, refreshes pages whose error count grows, '
               'and retires failing blocks into spares.',
               '<em>Caching</em>: TLC and QLC drives write first into part of the flash run as SLC, which is fast, '
               'and fold it into the denser form later; a burst that fills the SLC cache slows to the native speed.'),
            p('The copies made by garbage collection are extra writes. Their ratio to the host\'s writes is the '
              '<em>write amplification</em>, and it falls steeply with the spare space the controller keeps beyond '
              'the advertised capacity, the <em>over-provisioning</em> OP:'),
            eq(r'WAF = \frac{W_{flash}}{W_{host}} \qquad WAF \approx \frac{1 + OP}{2\,OP}', 'Write amplification',
               'the estimate is for uniformly random writes; sequential writes amplify little, small random ones '
               'most'),
            fig(wa_fig(), 'The ftl program\'s drive of 64 blocks under random overwrites. The simulation runs above '
                'the estimate at small spare space because the drive keeps two blocks free for itself.'),
            p('The host can help. <em>TRIM</em> (or discard, or UNMAP) tells the drive which sectors the file system '
              'no longer uses, so it need not copy them; leaving part of a drive unpartitioned adds spare space. '
              'Enterprise drives guard against power loss with capacitors that let them write out their mapping '
              'tables and buffered data; consumer cards and many cheap drives do not, and a power cut during a '
              'write can corrupt more than the sector being written. Systems that log to an SD card, or write '
              'small files often, wear it out far sooner than its capacity suggests.'),
            p('The forms:'),
            ul('<em>SD</em> and <em>microSD</em> cards: SD, SDHC (to 32 GB) and SDXC (to 2 TB) by capacity; speed '
               'classes for sequential video writing and <em>A1</em> and <em>A2</em> classes for the small random '
               'access that running software needs. The bus has a clock, a command line and 1 or 4 data lines; '
               'UHS-I reaches 104 MB/s.',
               '<em>eMMC</em>: an MMC card\'s controller and flash in a BGA (153 or 169 balls) soldered to the board, '
               'with an 8-bit bus up to 400 MB/s (HS400), separate boot partitions read straight after reset, and a '
               'replay-protected area for secure storage. Common in embedded boards and cheap tablets.',
               '<em>UFS</em>: the phone successor of eMMC, a serial interface (MIPI M-PHY lanes) with command '
               'queueing and full-duplex transfers.',
               '<em>SSDs</em>: SATA drives at up to 600 MB/s, and NVMe drives on PCI Express, in the M.2 form '
               '(22 mm wide, 30 to 110 mm long, keyed for PCIe or SATA) or the larger U.2 and EDSFF forms. NVMe '
               'allows many deep command queues. Drives without their own DRAM for the map borrow a little of the '
               'host\'s (the host memory buffer).'),
            fig(storage_fig(), 'Non-volatile memory parts: serial flash and EEPROM in SOIC-8 and WSON-8, raw NAND in '
                'TSOP-48, eMMC in BGA, a microSD card and an M.2 SSD.'),
            p('A link\'s payload rate is its line rate less the coding overhead. Parallel buses carry no coding; '
              'serial links use 8b/10b (20 % overhead) or 128b/130b (1.5 %) to keep enough transitions for the '
              'receiver\'s clock recovery:'),
            eq(r'R_{payload} = n_{lanes}\,R_{line}\,\frac{k}{n}', 'Link payload rate',
               'k/n: the coding\'s data bits per line bits'),
            p('Whether a drive reaches that rate depends on how many requests are outstanding. By Little\'s law, '
              'the operations completed per second equal the operations in flight divided by the time each takes:'),
            eq(r'\mathrm{IOPS} = \frac{Q}{t_{lat}}', "Little's law",
               'Q: requests in flight (the queue depth); $t_{lat}$: the latency of each'),
            p('An NVMe drive with 80 µs reads serves 12500 reads a second to a program that waits for each before '
              'asking for the next, 51 MB/s of 4 KiB blocks; only with 64 requests queued does it reach its '
              'rated 800000. Datasheet figures for random IOPS are measured at queue depths of 32 or more.'),
            code_set('ftl', 'A small flash translation layer: out-of-place writes, greedy garbage collection, and the '
                     'write amplification it produces at five amounts of spare space.'),
            code_set('links', 'Payload rates of eight storage links, and a drive\'s throughput as more reads are '
                     'queued.'),
        ]),
        ('newer', 'FRAM, MRAM and other newer memories', [
            p('Several technologies aim at a memory that is fast like SRAM, keeps data like flash and does not wear '
              'out. Each has found a niche:'),
            ul('<em>FRAM</em> (ferroelectric RAM): a capacitor with a ferroelectric dielectric, lead zirconate '
               'titanate, whose polarisation stays in one of two directions without power. Reading applies a field '
               'and senses whether the polarisation switched, which destroys the data, so the chip writes it back, '
               'as DRAM does. Writes take as long as reads, tens of nanoseconds, at low energy, and endure 10¹² to '
               '10¹⁴ cycles. Sizes are small, up to a few megabits, in SPI and I2C parts pin-compatible with serial '
               'EEPROMs, and in some microcontrollers as their main memory. Used for meters, loggers and anything '
               'that saves state often or at power failure.',
               '<em>MRAM</em> (magnetoresistive RAM): a magnetic tunnel junction, two magnetic layers separated by a '
               'thin insulator, whose resistance is lower when the layers are magnetised in parallel. Toggle MRAM '
               'switches the free layer with fields from currents in nearby lines and endures without limit; '
               'spin-transfer-torque MRAM switches it with current through the junction itself, is smaller, and is '
               'now offered as embedded non-volatile memory on 22 and 28 nm processes, replacing embedded flash.',
               '<em>ReRAM</em> (resistive RAM): a filament formed and broken in an oxide; used in some '
               'microcontrollers and as embedded memory.',
               '<em>Phase-change memory</em>: a chalcogenide glass switched between amorphous (high resistance) and '
               'crystalline (low) by heating pulses. Sold for some years as a storage-class memory between DRAM and '
               'flash, and discontinued.',
               '<em>nvSRAM</em>: SRAM with a flash or SONOS copy of every cell; on power loss, energy stored in a '
               'small capacitor copies the SRAM into the non-volatile cells, and on power-up it is copied back.'),
            p('For a system that saves small records often, the choice is among EEPROM, flash emulating EEPROM and '
              'FRAM. The logger program compares them for a record every 10 seconds for 10 years: the EEPROM needs '
              'its writes spread over a ring, the flash needs 25 pages, and FRAM writes 16 bytes in under 8 µs '
              'with no wait and no wear to speak of, needing a hold-up capacitor of tens of nanofarads instead of '
              'tens of microfarads.'),
            code_set('logger', 'A logger\'s record every 10 seconds for 10 years on EEPROM, microcontroller flash and '
                     'FRAM: wear, write time, hold-up capacitance and energy per record.'),
        ]),
        ('choosing', 'Choosing memory', [
            ol('<em>Volatile or not</em>: what must survive power loss, and whether writes can be lost at the moment '
               'power fails.',
               '<em>Size and speed</em>: the working set against SRAM\'s cost, the bandwidth against the DRAM '
               'interface\'s width and rate, and the random access rate, not only the sequential one.',
               '<em>Write pattern</em>: how often, how large and where. Small frequent writes favour FRAM or MRAM, '
               'or a ring buffer in EEPROM; files favour managed flash with spare space; code favours NOR.',
               '<em>Endurance and retention</em> at the operating temperature, with margin, and the write '
               'amplification of the storage stack in front of the flash.',
               '<em>Integrity</em>: ECC for DRAM in anything that must not silently corrupt data; checksums on '
               'records; power-loss protection.',
               '<em>Interface and board</em>: pin count, the layers and rules a DDR interface needs, supply '
               'sequencing, and whether the processor supports the part.',
               '<em>Supply</em>: DRAM and flash prices swing widely and parts are discontinued quickly; prefer '
               'standard packages and densities with several makers.'),
            table(['Fault', 'Usual causes'],
                  ['board will not boot with new DRAM', 'training fails: length or impedance errors, wrong '
                   'V<sub>REF</sub> or V<sub>TT</sub>, a missing ZQ resistor, wrong timings for the part'],
                  ['random crashes under load or heat', 'marginal DRAM timing, refresh not doubled above 85 °C, '
                   'overclocked modules, supply noise; test with a memory tester'],
                  ['single-bit errors logged by ECC', 'normal at a low rate; a rising rate on one module means a '
                   'failing chip'],
                  ['SD card corrupt after power cut', 'no power-loss protection; write fewer, larger files; mount '
                   'read-only where possible'],
                  ['SD card or eMMC worn out', 'logs or swap written constantly: small writes amplified many times'],
                  ['I2C EEPROM reads back old data', 'the write was not allowed 5 ms, or crossed a page boundary and '
                   'wrapped; write protection pin set'],
                  ['flash program verify fails', 'the sector was not erased first; erase cycles exhausted'],
                  ['SPI flash slow', 'single-line mode where quad was possible; quad-enable bit not set'],
                  ['SSD slows during long writes', 'SLC cache full; drive nearly full, little spare space; no TRIM'],
                  ['execute-in-place code slow', 'flash wait states; cache disabled or thrashing']),
        ]),
    ]
    out.append(sources(out, (
        ('kinds', (f'{KANG} §10.1 (pp. 402–404)', f'{MANO} §7.1 to §7.3 (pp. 394–407)',
                   f'{AOE} §14.4.1 (pp. 1014–1015)')),
        ('hierarchy', (f'{PATTERSON} §5.1 to §5.3 (pp. 452–492)', f'{BRYANT} §6.2 to §6.4 (pp. 640–669)')),
        ('sram', (f'{KANG} §10.3 (pp. 417–434)', f'{AOE} §14.4.2 and §14.4.3 (pp. 1015–1018)',
                  f'{BRYANT} §6.1.1, "Static RAM" (p. 617)')),
        ('dram', (f'{KANG} §10.4 (pp. 435–447)', f'{AOE} §14.4.4 (pp. 1018–1021)',
                  f'{BRYANT} §6.1.1, "Dynamic RAM" and "Conventional DRAMs" (pp. 618–620)',
                  f'{MANO} §7.3 (pp. 402–407)')),
        ('ddr', (f'{BRYANT} §6.1.1, "Memory modules" and "Enhanced DRAMs" (pp. 620–622)',
                 f'{PATTERSON} §5.2, "Designing the memory system to support caches" (pp. 471–474)',
                 f'{AOE} §14.4.4 (pp. 1018–1021)')),
        ('ecc', (f'{MANO} §7.4 (pp. 407–410)',)),
        ('rom', (f'{KANG} §10.2 (pp. 405–416)', f'{MANO} §7.5 (pp. 410–416)', f'{AOE} §14.4.5 (pp. 1021–1026)',
                 f'{BRYANT} §6.1.1, "Nonvolatile memory" (pp. 622–623)')),
        ('flash', (f'{AOE} §14.4.5 (pp. 1021–1026)', f'{PATTERSON} §6.4 (pp. 580–582)',
                   f'{BRYANT} §6.1.3 (pp. 636–638)')),
        ('managed', (f'{PATTERSON} §6.4 (pp. 580–582)', f'{BRYANT} §6.1.3 (pp. 636–638)')),
        ('newer', (f'{AOE} §14.4.5 and §14.4.6 (pp. 1021–1027)',)),
    ), (f'{KANG}: chapter 10, "Semiconductor memories".',
        f'{MANO}: chapter 7, "Memory and programmable logic", §7.1 to §7.5.',
        f'{AOE}: §14.4, "Memory types".',
        f'{PATTERSON}: chapter 5, "Large and fast: exploiting memory hierarchy", and §6.4, "Flash storage".',
        f'{BRYANT}: chapter 6, "The memory hierarchy", §6.1 to §6.4.'),
        'The sections on DDR generations, modules, board layout, on-die ECC, managed flash, storage interfaces and '
        'the newer memories follow manufacturers\' common datasheet practice and the JEDEC standards for DDR4 '
        '(JESD79-4), DDR5 (JESD79-5), LPDDR, SPD, eMMC (JESD84) and UFS, with the SD Association\'s and NVM '
        'Express specifications.'))
    return out
