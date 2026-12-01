// Resistance against temperature, R(T) = R0 (1 + alpha (T - 25 C)), and what it does to a 1:1
// divider. Separate parts may drift in opposite directions; the parts of a network drift together, so
// only their difference, the tracking, moves the ratio. Then the voltage coefficient, and a
// worst-case budget of tolerance, temperature and life drift for three kinds of part.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module drift;
    real upper, lower, ratio, swing;
    real tops [0:2];
    real bottoms [0:2];
    real tols [0:2];
    real ppms [0:2];
    real lives [0:2];
    integer i, j, k, t;

    // Resistance at t C of a part that is r0 at 25 C, with a tempco in ppm per C.
    function real r_at(input real r0, input real ppm, input real t);
        r_at = r0 * (1 + ppm * 1e-6 * (t - 25));
    endfunction

    initial begin
        $write("10 kohm at 100 ppm/C:");
        for (i = 0; i < 4; i = i + 1) begin
            t = i == 0 ? -40 : i == 1 ? 25 : i == 2 ? 85 : 125;
            $write(" %0d C %.1f ohm", t, r_at(10e3, 100, t));
            if (i < 3) $write(","); else $write("\n");
        end
        tops[0] = 100; bottoms[0] = -100;
        tops[1] = 25;  bottoms[1] = 23;
        tops[2] = 2;   bottoms[2] = 1.6;
        for (k = 0; k < 3; k = k + 1) begin
            if (k == 0) $display("separate parts, +100 and -100 ppm/C:");
            else if (k == 1) $display("thin-film network, 25 ppm/C tracking to 2:");
            else $display("foil network, 2 ppm/C tracking to 0.4:");
            for (j = 0; j < 2; j = j + 1) begin
                t = j == 0 ? -40 : 85;
                upper = r_at(10e3, tops[k], t);
                lower = r_at(10e3, bottoms[k], t);
                ratio = lower / (upper + lower);
                $display("  at %3d C the 1:1 divider gives %.6f, %.1f ppm off", t, ratio, (ratio - 0.5) / 0.5 * 1e6);
            end
        end
        $display("5 ppm/V with 50 V across it: %.3f%% lower", 5e-6 * 50 * 100);
        $display("5 ppm/V with 200 V across it: %.3f%% lower", 5e-6 * 200 * 100);
        $display("worst case from -40 to 85 C, the 65 C furthest from 25 C:");
        tols[0] = 1.0;  ppms[0] = 100; lives[0] = 1.0;
        tols[1] = 0.1;  ppms[1] = 25;  lives[1] = 0.25;
        tols[2] = 0.01; ppms[2] = 2;   lives[2] = 0.02;
        for (k = 0; k < 3; k = k + 1) begin
            swing = ppms[k] * 1e-6 * 65 * 100;
            if (k == 0) $write("  thick film");
            else if (k == 1) $write("  thin film ");
            else $write("  metal foil");
            $display(": %.2f%% tolerance + %.4f%% temperature + %.2f%% life = %.4f%%", tols[k], swing, lives[k],
                     tols[k] + swing + lives[k]);
        end
        $finish(0);
    end
endmodule
