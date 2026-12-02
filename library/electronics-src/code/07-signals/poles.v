// Poles of first- and second-order systems, their step responses, and the same poles sampled.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module poles;
    localparam real PI = 3.14159265358979323846;
    integer j;
    real tau, gain, t, w0, period, zeta, re, im, overshoot, root, a, b, radius;

    initial begin
        tau = 0.5; gain = 2.0;
        $display("first order, K = %.0f, tau = %.1f s: one pole, at s = %.1f", gain, tau, -1 / tau);
        for (j = 0; j < 3; j = j + 1) begin
            t = j == 0 ? 0.5 : j == 1 ? 1.0 : 2.5;
            $display("  step response at %.1f s: %.4f", t, gain * (1 - $exp(-t / tau)));
        end
        w0 = 10.0; period = 0.01;  // rad/s, and a 10 ms sampling period for z = e^(sT)
        for (j = 0; j < 5; j = j + 1) begin
            zeta = j == 0 ? 0.2 : j == 1 ? 0.7 : j == 2 ? 1.0 : j == 3 ? 2.0 : -0.1;
            $write("zeta %4.1f: ", zeta);
            if (zeta < 1) begin
                re = -zeta * w0; im = w0 * $sqrt(1 - zeta * zeta);
                overshoot = $exp(-PI * zeta / $sqrt(1 - zeta * zeta)) * 100;
                $write("s = %.3f +- %.3fj, overshoot %.1f%%", re, im, overshoot);
                radius = $exp(re * period);
            end else begin
                root = w0 * $sqrt(zeta * zeta - 1);
                a = -zeta * w0 + root; b = -zeta * w0 - root;
                $write("s = %.3f and %.3f, no overshoot", a, b);
                radius = $exp(a * period);  // the slower pole is the larger z
            end
            if (radius < 1) $display("; |z| = %.4f, stable", radius);
            else $display("; |z| = %.4f, unstable", radius);
        end
        $finish(0);
    end
endmodule
