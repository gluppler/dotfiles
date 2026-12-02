// How fast storage can move data. A link's payload rate is lanes x line rate x coding efficiency: 8b/10b coding
// spends 10 line bits on every 8 data bits, 128b/130b only 130 on 128, and parallel buses such as SD and eMMC
// spend nothing. Little's law ties throughput to waiting: operations per second = operations in flight /
// latency, so a fast drive only reaches its rating when many requests are queued at once, and a single thread
// reading one 4 KiB block at a time sees a fraction of it.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module links;
    integer i, depth;
    real lanes, rate, num, den, block, latency, most, iops, card;

    initial begin
        $display("link                        lanes  Gb/s per lane  coding    MB/s");
        for (i = 0; i < 8; i = i + 1) begin
            case (i)
                0: begin $write("SD UHS-I, SDR104            "); lanes = 4; rate = 0.208; num = 1; den = 1; end
                1: begin $write("eMMC HS400                  "); lanes = 8; rate = 0.4; num = 1; den = 1; end
                2: begin $write("SATA III                    "); lanes = 1; rate = 6.0; num = 8; den = 10; end
                3: begin $write("USB 3.2 Gen 2               "); lanes = 1; rate = 10.0; num = 128; den = 132; end
                4: begin $write("UFS 3.1, HS-G4              "); lanes = 2; rate = 11.6; num = 8; den = 10; end
                5: begin $write("PCIe 3.0 x4                 "); lanes = 4; rate = 8.0; num = 128; den = 130; end
                6: begin $write("PCIe 4.0 x4                 "); lanes = 4; rate = 16.0; num = 128; den = 130; end
                default: begin $write("PCIe 5.0 x4                 "); lanes = 4; rate = 32.0; num = 128; den = 130; end
            endcase
            $write("%5.0f%15.3f  ", lanes, rate);
            case (i)
                0, 1: $write("none     ");
                2, 4: $write("8b/10b   ");
                3: $write("128b/132b");
                default: $write("128b/130b");
            endcase
            $display("%7.0f", lanes * rate * num / den * 1000 / 8);
        end
        block = 4096; latency = 80e-6; most = 800000;
        $display("NVMe drive, 4 KiB random reads, %.0f us each, at most %.0f per second", latency * 1e6, most);
        $display("  in flight  reads per second    MB/s  latency us");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: depth = 1;
                1: depth = 4;
                2: depth = 16;
                3: depth = 32;
                4: depth = 64;
                default: depth = 128;
            endcase
            iops = depth / latency;
            if (iops > most) iops = most;
            $display("%11d%18.0f%8.1f%12.1f", depth, iops, iops * block / 1e6, depth / iops * 1e6);
        end
        card = 2e-3;
        $display("SD card, %.0f ms per 4 KiB read, one at a time: %.0f reads per second, %.2f MB/s", card * 1000, 1 / card,
                 block / card / 1e6);
        $finish(0);
    end
endmodule
