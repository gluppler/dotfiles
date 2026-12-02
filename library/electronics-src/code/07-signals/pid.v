// PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
// P, PI and PID gains, and the Ziegler-Nichols rule. Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module pid;
    localparam integer STEPS = 2000;
    localparam real PI = 3.14159265358979323846, DT = 0.01;
    real ys [0:STEPS];  // the step response, at t = 0, DT, 2 DT and so on
    real x0, x1, x2, integral, last, error, rate, trial, u, steady, peak, rise, settle, ku, tu;
    integer n, started, found;

    task simulate(input real kp, input real ki, input real kd);
        begin
            integral = 0.0; last = 0.0; started = 0;
            x0 = 0.0; x1 = 0.0; x2 = 0.0;
            ys[0] = 0.0;
            for (n = 0; n < STEPS; n = n + 1) begin
                error = 1.0 - x2;
                // Differentiate the measurement, not the error: no kick when the setpoint jumps.
                rate = started ? (x2 - last) / DT : 0.0;
                started = 1; last = x2;
                trial = integral + ki * error * DT;
                u = kp * error + trial - kd * rate;
                if (-10.0 < u && u < 10.0) integral = trial;  // anti-windup: stop integrating while pinned
                u = u < -10.0 ? -10.0 : u > 10.0 ? 10.0 : u;
                x0 = x0 + (u - x0) * DT;
                x1 = x1 + (x0 - x1) * DT;
                x2 = x2 + (x1 - x2) * DT;
                ys[n + 1] = x2;
            end
        end
    endtask

    // name is three characters, padded with spaces.
    task summary(input [8*3:1] name, input real kp, input real ki, input real kd);
        begin
            simulate(kp, ki, kd);
            steady = ys[STEPS]; peak = ys[0]; rise = 0.0; settle = 0.0;
            for (n = 0; n <= STEPS; n = n + 1)
                if (ys[n] > peak) peak = ys[n];
            found = 0;
            for (n = 0; n <= STEPS; n = n + 1)
                if (!found && ys[n] >= 0.9 * steady) begin
                    rise = n * DT; found = 1;
                end
            found = 0;
            for (n = STEPS; n >= 0; n = n - 1)
                if (!found && (ys[n] > steady ? ys[n] - steady : steady - ys[n]) > 0.02 * steady) begin
                    settle = n * DT; found = 1;
                end
            $display("%s K_p %.2f, K_i %.2f, K_d %.2f: final %.3f, peak %.3f, 90%% at %5.2f s, within 2%% after %5.2f s",
                     name, kp, ki, kd, steady, peak, rise, settle);
        end
    endtask

    initial begin
        summary("P  ", 2.0, 0.0, 0.0);
        $display("    e_ss = 1 / (1 + K_p P(0)) = %.3f, and 1 - final = %.3f", 1 / (1 + 2.0), 1 - steady);
        summary("PI ", 1.2, 0.5, 0.0);
        summary("PID", 3.0, 0.7, 2.5);
        ku = 8.0; tu = 2 * PI / $sqrt(3.0);
        $display("Ziegler-Nichols from K_u %.0f, T_u %.3f s: K_p %.2f, K_i %.3f, K_d %.3f", ku, tu, 0.6 * ku,
                 0.6 * ku / (tu / 2), 0.6 * ku * (tu / 8));
        summary("Z-N", 4.8, 2.65, 2.18);
        $finish(0);
    end
endmodule
