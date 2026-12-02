// Setting a PLL. The reference is divided by M, the VCO runs at N times that, and the output is the VCO
// divided by P: f_out = f_in N / (M P). The comparison frequency f_in / M and the VCO each have a working
// range, so the search tries every M, N and P that keeps both in range and keeps the closest output. Ties go
// to the smallest M: the highest comparison frequency gives the least jitter. All in whole kilohertz.
// Simulation only: the search runs once, in the testbench, as a tool would before programming the PLL.
`timescale 1ns / 1ps
module pll;
    longint fin, target, berr, bm, bn, bp, m, n, p, err;
    integer t, found;
    real out, ppm;

    initial begin
        fin = 25000;
        $display("25 MHz crystal; f_in / M from 1 to 2 MHz, VCO from 100 to 432 MHz, P = 2, 4, 6 or 8");
        for (t = 0; t < 6; t = t + 1) begin
            target = t == 0 ? 168000 : t == 1 ? 180000 : t == 2 ? 100000 : t == 3 ? 72000 : t == 4 ? 133000 : 147456;
            found = 0; berr = 0; bm = 0; bn = 0; bp = 0;
            for (m = 2; m < 64; m = m + 1)
                if (fin >= 1000 * m && fin <= 2000 * m)
                    for (n = 50; n < 433; n = n + 1)
                        if (fin * n >= 100000 * m && fin * n <= 432000 * m)
                            for (p = 2; p <= 8; p = p + 2) begin
                                err = fin * n - target * m * p;
                                if (err < 0) err = -err;
                                if (!found || err * bm * bp < berr * m * p) begin
                                    found = 1; berr = err; bm = m; bn = n; bp = p;
                                end
                            end
            out = fin * 1000.0 * bn / (bm * bp);
            ppm = (out - target * 1000.0) / (target * 1000.0) * 1e6;
            $display("  %8.3f MHz: M %2d, N %3d, P %0d: VCO %8.3f MHz, out %10.6f MHz, %8.1f ppm", target / 1000.0, bm, bn,
                     bp, fin / 1000.0 * bn / bm, out / 1e6, ppm);
        end
        $finish(0);
    end
endmodule
