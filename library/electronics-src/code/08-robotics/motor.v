// A brushed DC motor from its constants: no-load speed, stall torque and current, the most
// power; then speed, current, power and efficiency across the load with friction, the
// best-efficiency point, and a gearbox. Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module motor;
    localparam real PI = 3.14159265358979323846;
    real v, r, kt, i0, w0, t_stall, i_stall, fraction, tau, i, w, best, best_i, efficiency, eta;
    integer k, n, ratio;

    initial begin
        v = 12.0; r = 2.0; kt = 0.02;  // volts, ohms, and k_e = k_t, in V s/rad or N m/A
        i0 = 0.3;                      // the no-load current, 5% of stall: friction inside the motor
        w0 = v / kt; t_stall = kt * v / r; i_stall = v / r;
        $display("no-load speed V/k_e = %.0f rad/s, %.0f rpm", w0, w0 * 60 / (2 * PI));
        $display("stall: current V/R = %.1f A, torque k_t V/R = %.3f N m", i_stall, t_stall);
        $display("most power, at half the stall torque: tau_stall omega_0 / 4 = %.2f W", t_stall * w0 / 4);
        $display("with friction, 0.3 A of the current turns nothing:");
        $display("  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency");
        for (k = 0; k < 8; k = k + 1) begin
            fraction = k == 0 ? 0.0 : k == 1 ? 0.05 : k == 2 ? 0.1 : k == 3 ? 0.2 : k == 4 ? 0.3 : k == 5 ? 0.5 :
                       k == 6 ? 0.7 : 0.9;
            tau = fraction * (t_stall - kt * i0);  // output torque, as a fraction of what is left at stall
            i = tau / kt + i0;
            w = (v - i * r) / kt;
            $display("  %12.4f  %11.0f  %11.3f  %9.3f  %9.1f%%", tau, w * 60 / (2 * PI), i, tau * w,
                     tau * w / (v * i) * 100);
        end
        best = 0.0; best_i = 0.0;
        for (n = 0; n <= 5700; n = n + 1) begin  // every milliamp from I_0 to stall
            i = i0 + n * 0.001;
            efficiency = (kt * i - kt * i0) * ((v - i * r) / kt) / (v * i);
            if (efficiency > best) begin
                best = efficiency; best_i = i;
            end
        end
        $display("peak efficiency %.1f%% at %.3f A; sqrt(I_0 I_stall) = %.3f A", best * 100, best_i,
                 $sqrt(i0 * i_stall));
        ratio = 30; eta = 0.8;  // gear ratio and gearbox efficiency
        $display("through %0d:1 gears at %.0f%%, half stall torque becomes %.3f N m at %.1f rpm", ratio, eta * 100,
                 eta * ratio * t_stall / 2, w0 / 2 / ratio * 60 / (2 * PI));
        $finish(0);
    end
endmodule
