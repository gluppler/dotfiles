// Flash keeps a bit as charge trapped above a transistor's channel, which shifts the threshold voltage at
// which the transistor turns on. Storing n bits in a cell needs 2^n threshold states in the same window, so the
// spacing between states shrinks as window / (2^n - 1); each extra bit needs more read references, slower and
// more careful programming, and tolerates fewer erase cycles. A drive's endurance, in terabytes written, is
// capacity x erase cycles / write amplification. Drives hide spare blocks: a "1 TB" drive built from 1024 GiB of
// flash keeps the difference for its own use.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module flash;
    real window, waf, tbw, written, raw, daily;
    integer i, states, cycles, cap, sd, card;

    initial begin
        window = 6.0;
        $display("threshold window %.1f V", window);
        $display("cell  bits  states  read references  spacing mV  erase cycles");
        for (i = 0; i < 4; i = i + 1) begin
            states = 1 << (i + 1);
            case (i)
                0: begin $write("SLC "); cycles = 100000; end
                1: begin $write("MLC "); cycles = 10000; end
                2: begin $write("TLC "); cycles = 3000; end
                default: begin $write("QLC "); cycles = 1000; end
            endcase
            $display("%6d%8d%17d%12.0f%14d", i + 1, states, states - 1, window / (states - 1) * 1000, cycles);
        end
        cap = 1000; waf = 2.0; daily = 50;
        $display("a %0d GB drive, write amplification %.1f, %.0f GB written a day", cap, waf, daily);
        $display("cell  TB written  years  drive writes per day over 5 years");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: begin $write("SLC "); cycles = 100000; end
                1: begin $write("MLC "); cycles = 10000; end
                2: begin $write("TLC "); cycles = 3000; end
                default: begin $write("QLC "); cycles = 1000; end
            endcase
            tbw = 1.0 * cap * cycles / waf / 1000;
            $display("%12.0f%7.1f%12.2f", tbw, tbw * 1000 / daily / 365, tbw / (cap / 1000.0 * 365 * 5));
        end
        sd = 32; card = 1000; waf = 10.0;
        written = sd * card / waf;
        $display("a %0d GB TLC card, %0d cycles, small random writes amplified %.0f times: %.0f GB in all", sd, card, waf,
                 written);
        for (i = 0; i < 2; i = i + 1) begin
            daily = i == 0 ? 1.0 : 10.0;
            $display("  %.0f GB a day: %.0f days, %.1f years", daily, written / daily, written / daily / 365);
        end
        raw = 1024 * 1073741824.0 / 1e9;
        $display("1024 GiB of flash = %.1f GB; sold as 1000 GB, it keeps %.2f %% spare", raw, (raw - 1000) / 1000 * 100);
        $finish(0);
    end
endmodule
