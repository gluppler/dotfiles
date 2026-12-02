// A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
// figure: the estimate, its variance and gain, the gain it settles to, and a larger Q.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module kalman;
    reg [63:0] seed;
    real truth [0:119], readings [0:119];
    real est [0:1][0:119], var_p [0:1][0:119], gain [0:1][0:119];  // run 0: Q = 0.01; run 1: Q = 0.1
    real nz, raw, q, pm, error;
    integer n, j, which;

    task uniform(output real u);
        begin
            seed = (seed * 64'd1103515245 + 64'd12345) % 64'd2147483648;
            u = seed / 2147483648.0;
        end
    endtask

    // Roughly normal, with a standard deviation of 1: three uniform numbers added.
    task noise(output real value);
        real total, u;
        begin
            uniform(total);
            uniform(u); total = total + u;
            uniform(u); total = total + u;
            value = (total - 1.5) * 2;
        end
    endtask

    // The estimate, its variance and the gain after each reading, into run r.
    task run(input integer r, input real qn, input real rn);
        real x, p, k;
        integer i;
        begin
            x = 0.0; p = 1000.0;
            for (i = 0; i < 120; i = i + 1) begin
                p = p + qn;                     // predict: the value may have drifted
                k = p / (p + rn);               // gain: how far to trust the new reading
                x = x + k * (readings[i] - x);  // update: move towards it
                p = p * (1 - k);                // and become more certain
                est[r][i] = x; var_p[r][i] = p; gain[r][i] = k;
            end
        end
    endtask

    initial begin
        seed = 64'd5;
        for (n = 0; n < 120; n = n + 1) begin
            truth[n] = 20 + 0.02 * n;
            noise(nz);
            readings[n] = truth[n] + nz;
        end
        run(0, 0.01, 1.0);
        run(1, 0.1, 1.0);
        // With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
        $display("                     Q = 0.01                   Q = 0.1");
        $display("  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K");
        for (j = 0; j < 9; j = j + 1) begin
            n = j == 0 ? 0 : j == 1 ? 1 : j == 2 ? 2 : j == 3 ? 4 : j == 4 ? 9 : j == 5 ? 19 : j == 6 ? 39 :
                j == 7 ? 79 : 119;
            $display("%3d %6.2f %7.2f   %8.3f %7.3f %7.4f   %8.3f %7.3f %7.4f", n, truth[n], readings[n], est[0][n],
                     $sqrt(var_p[0][n]), gain[0][n], est[1][n], $sqrt(var_p[1][n]), gain[1][n]);
        end
        raw = 0.0;
        for (n = 60; n < 120; n = n + 1) raw = raw + (readings[n] - truth[n]) * (readings[n] - truth[n]);
        $display("readings: %.3f RMS off over the last 60", $sqrt(raw / 60));
        for (which = 0; which < 2; which = which + 1) begin
            q = which == 0 ? 0.01 : 0.1;
            pm = (q + $sqrt(q * q + 4 * q * 1.0)) / 2;  // P^- once settled, from P^- = P^- R / (P^- + R) + Q
            error = 0.0;
            for (n = 60; n < 120; n = n + 1) error = error + (est[which][n] - truth[n]) * (est[which][n] - truth[n]);
            $display("Q = %.2f: K settles to %.4f, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives %.4f; %.3f RMS off over the last 60",
                     q, gain[which][119], pm / (pm + 1.0), $sqrt(error / 60));
        end
        $finish(0);
    end
endmodule
