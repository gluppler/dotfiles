// A DRAM cell is a capacitor Cs behind one transistor. Reading joins it to a bit line of capacitance Cb that was
// precharged to VDD/2, and the charge shares: the bit line moves by (V_cell - VDD/2) Cs / (Cs + Cb), about a tenth
// of a volt, which a sense amplifier detects and then drives to the full level, writing the cell back. Leakage
// drains a stored 1, so every row must be refreshed before its signal falls below what the sense amplifier can
// trust. A DDR4 chip refreshes all its rows with 8192 commands every 64 ms, one each tREFI, and each takes tRFC,
// during which the chip can do nothing else; above 85 C leakage is faster and the rate doubles.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module refresh;
    real vdd, cs, need, vmin, q, base, trefi;
    integer i, ratio, leak, window, trfc;

    initial begin
        vdd = 1.2; cs = 25.0;
        $display("cell %.0f fF, VDD %.1f V, bit line precharged to %.1f V", cs, vdd, vdd / 2);
        $display("  bit line / cell   signal for a 1, mV");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: ratio = 2;
                1: ratio = 4;
                2: ratio = 6;
                default: ratio = 10;
            endcase
            $display("%9d%18.1f", ratio, (vdd - vdd / 2) / (1 + ratio) * 1000);
        end
        need = 0.040; ratio = 4;
        vmin = vdd / 2 + need * (1 + ratio);
        q = cs * (vdd - vmin);
        $display("a sense amplifier needing %.0f mV with a %0d:1 bit line accepts a cell down to %.2f V: %.1f fC may leak",
                 need * 1000, ratio, vmin, q);
        $display("  leakage fA   retention ms");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: leak = 1;
                1: leak = 10;
                2: leak = 50;
                default: leak = 150;
            endcase
            $display("%10d%15.1f", leak, q / leak * 1000);
        end
        base = q / 150 * 1000;
        $display("the 150 fA cell, leakage doubling each 10 C: %.1f ms at 75 C, %.1f ms at 85 C, %.1f ms at 95 C",
                 base * 2.0, base, base / 2.0);
        $display("refresh: 8192 commands per window; a 65536-row bank refreshes 8 rows each time");
        $display("  chip          window ms  tREFI ns  tRFC ns  busy %%  busy above 85 C, %%");
        for (i = 0; i < 5; i = i + 1) begin
            case (i)
                0: begin $write("  DDR4 4 Gb   "); window = 64; trfc = 260; end
                1: begin $write("  DDR4 8 Gb   "); window = 64; trfc = 350; end
                2: begin $write("  DDR4 16 Gb  "); window = 64; trfc = 550; end
                3: begin $write("  DDR5 16 Gb  "); window = 32; trfc = 295; end
                default: begin $write("  DDR5 32 Gb  "); window = 32; trfc = 410; end
            endcase
            trefi = window * 1e6 / 8192;
            $display("%10d%10.3f%9d%8.2f%12.2f", window, trefi, trfc, trfc / trefi * 100, trfc / (trefi / 2) * 100);
        end
        $finish(0);
    end
endmodule
