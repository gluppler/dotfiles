from books import AOE, KANG, MANO, sources
from draw import Figure, arrow, line, rect, text, wire
from page import eq, fig, p, table


def box(f, x, y, w, h, label):
    rect(f, x, y, w, h)
    text(f, x + w / 2, y + h / 2 + 4, label, 'middle', 't s')

NAME = '23-verilog-and-fpgas'
TITLE = 'Verilog, FPGAs, timing and Logisim components'
LEDE = ('Synthesizable RTL in Verilog, FPGA LUT/FF/BRAM/DSP architecture, open Yosys and nextpnr flow, '
        'static timing analysis (setup, hold, metastability, 2-FF CDC), and an offline Logisim component '
        'reference.')

SOURCES = (
    ('verilog', (f'{MANO} §3.9, §4.12, §5.6, §8.1–8.13', f'{AOE} pp. 775–778')),
    ('fpga', (f'{MANO} §9.19', f'{AOE} pp. 764–789')),
    ('timing', (f'{KANG} ch. 8–10', f'{MANO} §5.4–5.5')),
    ('logisim', (f'{MANO} ch. 4–6',)),
)


def cdc_diagram():
    f = Figure(560, 150, 'Two-flip-flop synchronizer isolates asynchronous inputs from downstream logic')
    box(f, 30, 50, 95, 42, 'Async In')
    wire(f, (125, 71), (170, 71))
    box(f, 170, 50, 100, 42, 'FF1 (meta)')
    wire(f, (270, 71), (320, 71))
    box(f, 320, 50, 100, 42, 'FF2 (clean)')
    wire(f, (420, 71), (465, 71))
    box(f, 465, 50, 70, 42, 'Logic')
    line(f, 220, 118, 370, 118)
    arrow(f, 220, 118, 220, 92)
    arrow(f, 370, 118, 370, 92)
    text(f, 295, 134, 'Shared destination clk', 'middle', 't s')
    return f


def sections():
    out = [
        ('verilog', 'Synthesizable Verilog RTL rules', [
            p('Write combinational logic with blocking assignments (<code>=</code>) inside <code>always @(*)</code> and edge-triggered '
              'registers with non-blocking assignments (<code>&lt;=</code>) inside <code>always @(posedge clk)</code>. Assign every output '
              'in all branches of combinational blocks so synthesis never infers an unintended latch.'),
            '<pre><code>module counter4 (input wire clk, input wire rst, output reg [3:0] q);\n'
            '  always @(posedge clk) begin\n'
            '    if (rst) q &lt;= 4\'d0;\n'
            '    else q &lt;= q + 4\'d1;\n'
            '  end\n'
            'endmodule</code></pre>',
        ]),
        ('fpga', 'FPGA fabric and open-source toolchain', [
            p('An FPGA logic tile pairs a $k$-input lookup table (LUT4 or LUT6) with a D flip-flop and carry chain, '
              'surrounded by block RAM (BRAM), hardware multipliers (DSP), and PLL clock tiles. The open toolchain '
              'runs <code>yosys</code> for RTL synthesis, <code>nextpnr</code> for place-and-route and timing analysis, and <code>icepack</code> / '
              '<code>ecppack</code> + <code>openFPGALoader</code> for bitstream programming (Lattice iCE40 and ECP5).'),
            table(['Resource', 'Typical role', 'Synthesis tip'],
                  ['LUT4 / LUT6', 'Any $k$-input Boolean function', 'Keep combinational depth shallow for high $F_{max}$'],
                  ['Block RAM (BRAM)', 'FIFOs, frame buffers, ROMs', 'Use synchronous read (<code>@(posedge clk)</code>) to infer BRAM'],
                  ['DSP48 / MULT', 'MAC filters, multipliers', 'Pipeline inputs and outputs to match DSP registers']),
        ]),
        ('timing', 'Static timing analysis and clock-domain crossing', [
            fig(cdc_diagram(), 'A 2-FF synchronizer gives FF1 one full clock period to resolve metastability before FF2 samples it.'),
            eq('t_{slack,su} = T_{clk} - t_{cq} - t_{comb} - t_{su}',
               'Setup slack',
               'Must stay &gt;= 0 for the capture flip-flop to sample stable data.'),
            p('<strong>Worked example:</strong> $T_{clk}=10\\,\\mathrm{ns}$, $t_{cq}=1.2\\,\\mathrm{ns}$, $t_{comb}=6.5\\,\\mathrm{ns}$, $t_{su}=0.8\\,\\mathrm{ns}$ gives $1.5\\,\\mathrm{ns}$ slack. '
              '<strong>Try:</strong> Compute $F_{max} = 1 / (t_{cq} + t_{comb} + t_{su}) = 1 / 8.5\\,\\mathrm{ns} = 117.6\\,\\mathrm{MHz}$.'),
            eq('t_{slack,hold} = t_{cq,min} + t_{comb,min} - t_{hold} - t_{skew}',
               'Hold slack',
               'Must stay &gt;= 0 regardless of clock frequency.'),
            p('<strong>Worked example:</strong> Lowering $F_{clk}$ never fixes a hold violation; add combinational delay or reduce skew. '
              '<strong>Try:</strong> Explain why multi-bit buses across clock domains need Gray coding or an async FIFO.'),
            table(['CDC pattern', 'Data type', 'Why it is safe'],
                  ['2-FF synchronizer', 'Single-bit level / slow pulse', 'Resolves metastability within 1 destination clock'],
                  ['Pulse toggle + edge detect', 'Single-cycle strobe (fast->slow/slow->fast)', 'Toggles a bit so fast pulses are never missed'],
                  ['Async FIFO + Gray pointers', 'Multi-bit streaming data', 'Only 1 bit changes per Gray increment; zero multi-bit skew']),
        ]),
        ('logisim', 'Logisim component reference', [
            p('Offline schematic-capture reference for digital logic building blocks organized by library category.'),
            table(['Category', 'Components', 'Key behaviour'],
                  ['Wiring', 'Pin, Probe, Tunnel, Splitter, Clock, Constant', 'Splitters fan out multi-bit buses; Tunnels join nets by name'],
                  ['Gates', 'NOT, Buffer, AND, OR, NAND, NOR, XOR, XNOR', 'Selectable data bits and negated input bubbles'],
                  ['Plexers', 'Multiplexer, Demultiplexer, Decoder, Priority Encoder', 'Select width $s$ addresses $2^s$ inputs'],
                  ['Arithmetic', 'Adder, Subtractor, Multiplier, Comparator, Shifter', 'Outputs carry-out, overflow, or <code>&lt;</code> / <code>=</code> / <code>&gt;</code> flags'],
                  ['Memory', 'D/T/JK/SR Flip-Flop, Register, Counter, RAM, ROM', 'Edge-triggered clock with synchronous or async reset']),
        ]),
    ]
    books = [MANO, KANG, AOE]
    out.append(sources(out, SOURCES, books))
    return out
