// Reflection coefficient, VSWR, return loss and mismatch loss of a load.
// Simulation only: real numbers do not synthesise. Complex numbers are pairs of reals.
`timescale 1ns / 1ps
module reflect;
    localparam real PI = 3.14159265358979323846;
    real zr [0:3];
    real zi [0:3];
    real gr, gi, vswr, rl, ml, angle;
    integer i;

    // What a load zr + j zi does to a wave arriving on a line of impedance z0.
    task automatic reflection(input real zr, input real zi, input real z0,
                              output real gr, output real gi, output real vswr, output real rl, output real ml);
        real d, mag;
        begin
            d = (zr + z0) * (zr + z0) + zi * zi;                       // |ZL + Z0| squared
            gr = ((zr - z0) * (zr + z0) + zi * zi) / d;                // (ZL - Z0) / (ZL + Z0)
            gi = (zi * (zr + z0) - (zr - z0) * zi) / d;
            mag = $sqrt(gr * gr + gi * gi);
            vswr = (1 + mag) / (1 - mag);
            rl = -20 * $log10(mag);
            ml = -10 * $log10(1 - mag * mag);
        end
    endtask

    initial begin
        zr[0] = 75; zi[0] = 0;
        zr[1] = 100; zi[1] = 0;
        zr[2] = 30; zi[2] = -40;
        zr[3] = 50; zi[3] = 50;
        for (i = 0; i < 4; i = i + 1) begin
            reflection(zr[i], zi[i], 50.0, gr, gi, vswr, rl, ml);
            angle = $atan2(gi + 0.0, gr) * 180 / PI;
            $display("ZL %.0f%s%.0fj ohm: |gamma| %.3f at %.1f deg, VSWR %.2f, return loss %.1f dB, mismatch loss %.2f dB",
                     zr[i], zi[i] < 0 ? "-" : "+", zi[i] < 0 ? -zi[i] : zi[i], $sqrt(gr * gr + gi * gi),
                     angle, vswr, rl, ml);
        end
        $finish(0);
    end
endmodule
