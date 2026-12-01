// An RC circuit charging and discharging, step by time constant, and the time to reach a threshold.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module rc;
    real r, c, v, tau, t, fall, up, vth;
    integer n;

    initial begin
        r = 10e3; c = 100e-6; v = 5.0;
        tau = r * c;
        $display("10k and 100 uF from %.0f V: tau = %.2f s, first current %.2f mA", v, tau, v / r * 1e3);
        for (n = 1; n <= 5; n = n + 1) begin
            t = n * tau;
            fall = $exp(-t / tau);
            up = v * (1 - fall);
            $display("  t = %0d tau: charged to %.3f V (%.1f%%), %.3f V left discharging (%.1f%%), current %.4f mA",
                     n, up, up / v * 100, v * fall, fall * 100, v / r * fall * 1e3);
        end
        // Solve v (1 - e^(-t/tau)) = vth for t.
        for (n = 0; n < 3; n = n + 1) begin
            vth = n == 0 ? 1.0 : n == 1 ? 2.5 : 4.0;
            $display("  reaches %.1f V after %.3f s", vth, -tau * $ln(1 - vth / v));
        end
        $finish(0);
    end
endmodule
