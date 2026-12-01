// An inductor's voltage and energy, the RL current rise, and an ideal transformer.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module inductor;
    real l, di, dt, v, r, tau, t, i, n, i_s;
    integer k;

    // One transformer: primary volts vp, secondary volts vs, a load of `load` ohms.
    task show(input real vp, input real vs, input real load);
        begin
            n = vp / vs;  // turns ratio N_p / N_s
            i_s = vs / load;
            $display("%.0f V to %.0f V: %.2f turns to 1; %.2f A out takes %.1f mA in; the %.0f ohm load looks like %.0f ohm",
                     vp, vs, n, i_s, i_s / n * 1e3, load, n * n * load);
        end
    endtask

    initial begin
        l = 10e-3; di = 0.1; dt = 1e-6;
        $display("10 mH whose %.0f mA stops in %.0f us: v = L di/dt = %.0f V", di * 1e3, dt * 1e6, l * di / dt);
        v = 12.0; r = 10.0; l = 100e-3;
        tau = l / r;
        $display("12 V across 10 ohm and 100 mH: tau = %.0f ms, current heads for %.2f A", tau * 1e3, v / r);
        for (k = 1; k <= 5; k = k + 1) begin
            t = k * tau;
            i = v / r * (1 - $exp(-t / tau));
            $display("  t = %0d tau: %.4f A, storing %.2f mJ", k, i, 0.5 * l * i * i * 1e3);
        end
        show(230.0, 12.0, 4.0);
        show(120.0, 5.0, 1.0);
        n = 10.0;
        $display("an 8 ohm speaker through a %.0f:1 transformer looks like %.0f ohm", n, n * n * 8);
        $finish(0);
    end
endmodule
