// Where a return current flows, in a model of two paths through the ground plane: straight
// back across the plane, with less resistance but a large loop, or right under the track, a
// longer way round but the smallest loop. The current divides by the impedance of each,
// Z = R + j 2 pi f L, so resistance rules at low frequency and inductance at high.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module returns;
    localparam real PI = 3.14159265358979323846;
    real ra, la, rb, lb, f, w, za, total, crossover;
    integer k;

    initial begin
        ra = 0.8e-3; la = 20e-9;  // straight across: ohms and henries
        rb = 2.0e-3; lb = 1e-9;   // under the track
        $display("     frequency  share under the track");
        for (k = 0; k < 8; k = k + 1) begin
            f = k == 0 ? 0.0 : k == 1 ? 1e3 : k == 2 ? 1e4 : k == 3 ? 3e4 : k == 4 ? 1e5 : k == 5 ? 1e6 :
                k == 6 ? 1e7 : 1e8;
            w = 2 * PI * f;
            // I_b / I = Z_a / (Z_a + Z_b), as magnitudes
            za = $sqrt(ra * ra + (w * la) * (w * la));
            total = $sqrt((ra + rb) * (ra + rb) + (w * (la + lb)) * (w * (la + lb)));
            $display("%14.0f Hz  %5.1f%%", f, za / total * 100);
        end
        crossover = $sqrt((rb * rb - ra * ra) / (la * la - lb * lb)) / (2 * PI);
        $display("the two paths carry equal shares at %.2f kHz, where |Z_a| = |Z_b|", crossover / 1e3);
        $display("well above it the shares go as the inductances: %.1f%% under the track", la / (la + lb) * 100);
        $finish(0);
    end
endmodule
