// DRAM speeds in cycles and in time. A DDR bus moves two transfers per clock, so the clock is half the transfer
// rate and CAS latency CL cycles take CL x 2000 / rate nanoseconds; peak bandwidth is rate x bus width / 8.
// Each generation doubled the rate while the latency in nanoseconds stayed near 14 ns. A read finds its row
// already open (a hit: CL plus the burst), the bank idle (tRCD + CL + burst) or another row open (tRP + tRCD +
// CL + burst). Random lines from one bank come no faster than one per row cycle, tRC.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module timing;
    integer i, rate, cl, n, pins, trcd, trp, burst;
    real gbps, each, tck, trc;

    initial begin
        $display("part          clock MHz  CL  latency ns  bus bits  peak GB/s");
        for (i = 0; i < 7; i = i + 1) begin
            case (i)
                0: begin $write("DDR-400     "); rate = 400; cl = 3; end
                1: begin $write("DDR2-800    "); rate = 800; cl = 5; end
                2: begin $write("DDR3-1600   "); rate = 1600; cl = 11; end
                3: begin $write("DDR4-2400   "); rate = 2400; cl = 17; end
                4: begin $write("DDR4-3200   "); rate = 3200; cl = 22; end
                5: begin $write("DDR5-4800   "); rate = 4800; cl = 40; end
                default: begin $write("DDR5-6400   "); rate = 6400; cl = 52; end
            endcase
            $display("%10d%5d%11.2f%10d%11.1f", rate / 2, cl, cl * 2000.0 / rate, 64, rate * 64 / 8000.0);
        end
        $display("other DRAMs   Gb/s per pin  pins  GB/s per device  in a system");
        for (i = 0; i < 5; i = i + 1) begin
            case (i)
                0: begin $write("LPDDR4X       "); gbps = 4.266; pins = 16; n = 4; end
                1: begin $write("LPDDR5        "); gbps = 6.4; pins = 16; n = 4; end
                2: begin $write("GDDR6         "); gbps = 16.0; pins = 32; n = 8; end
                3: begin $write("HBM2E         "); gbps = 3.2; pins = 1024; n = 4; end
                default: begin $write("HBM3          "); gbps = 6.4; pins = 1024; n = 5; end
            endcase
            each = gbps * pins / 8;
            $write("%12.3f%6d%17.1f  %.1f GB/s, ", gbps, pins, each, each * n);
            case (i)
                0, 1: $display("phone, 4 channels");
                2: $display("graphics card, 8 chips");
                3: $display("accelerator, 4 stacks");
                default: $display("accelerator, 5 stacks");
            endcase
        end
        tck = 2000.0 / 3200;
        cl = 22; trcd = 22; trp = 22; burst = 4;
        $display("DDR4-3200 22-22-22, clock period %.3f ns, burst of 8 = %0d clocks", tck, burst);
        $display("  row open (hit):        %3d clocks, %6.2f ns", cl + burst, (cl + burst) * tck);
        $display("  bank idle (empty):     %3d clocks, %6.2f ns", trcd + cl + burst, (trcd + cl + burst) * tck);
        $display("  other row open (miss): %3d clocks, %6.2f ns", trp + trcd + cl + burst, (trp + trcd + cl + burst) * tck);
        trc = 32.0 + trp * tck;
        $display("  one bank, random 64-byte lines: one per tRC = tRAS + tRP = %.2f ns, %.2f GB/s of the peak 25.6", trc,
                 64 / trc);
        $finish(0);
    end
endmodule
