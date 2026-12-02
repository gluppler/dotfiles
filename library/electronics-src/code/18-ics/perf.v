// How long a program takes: t = N CPI / f, the instruction count times the average clock cycles per
// instruction over the clock frequency. The average CPI is each class's CPI weighted by its share of the
// instructions. Amdahl's law: speeding up a fraction p of the work s times speeds up the whole only
// 1 / ((1 - p) + p / s), never more than 1 / (1 - p) however many cores share the work.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module perf;
    real shares [0:3];
    real cpis [0:3];
    real ps [0:3];
    real cpi, n, p;
    integer i, j, cores;

    initial begin
        shares[0] = 0.50; shares[1] = 0.30; shares[2] = 0.15; shares[3] = 0.05;
        cpis[0] = 1.0; cpis[1] = 1.5; cpis[2] = 2.0; cpis[3] = 4.0;
        cpi = 0.0;
        for (i = 0; i < 4; i = i + 1) cpi = cpi + shares[i] * cpis[i];
        $display("average CPI of the mix: %.2f", cpi);
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: $write("  ALU");
                1: $write("  load and store");
                2: $write("  branch");
                default: $write("  multiply and divide");
            endcase
            $display(": %.0f %% of instructions, %.1f %% of the cycles", shares[i] * 100, shares[i] * cpis[i] / cpi * 100);
        end
        n = 2.0e9;
        $display("2 billion instructions on core A at 1.5 GHz: %.3f s", n * cpi / 1.5e9);
        $display("2 billion instructions on core B at 2.0 GHz, CPI 1.9: %.3f s", n * 1.9 / 2.0e9);
        $display("2 billion instructions on core C at 1.2 GHz, CPI 1.1: %.3f s", n * 1.1 / 1.2e9);
        $display("Amdahl's law, speed-up on n cores when a fraction p runs in parallel:");
        $display("     p       2       4       8      16      64    1024   limit");
        ps[0] = 0.50; ps[1] = 0.90; ps[2] = 0.95; ps[3] = 0.99;
        for (i = 0; i < 4; i = i + 1) begin
            p = ps[i];
            $write("  %.2f", p);
            for (j = 0; j < 6; j = j + 1) begin
                cores = j == 0 ? 2 : j == 1 ? 4 : j == 2 ? 8 : j == 3 ? 16 : j == 4 ? 64 : 1024;
                $write(" %7.2f", 1 / ((1 - p) + p / cores));
            end
            $display(" %7.1f", 1 / (1 - p));
        end
        $display("a loop taking 60 %% of the time made 10 times faster: %.2f times faster overall", 1 / (0.4 + 0.6 / 10));
        $finish(0);
    end
endmodule
