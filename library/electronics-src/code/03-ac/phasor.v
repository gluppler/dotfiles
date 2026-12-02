// Euler's formula summed from its series, and the impedance of R, L and C in series.
// Simulation only: real numbers do not synthesise. Complex numbers are pairs of reals.
`timescale 1ns / 1ps
module phasor;
    localparam real PI = 3.14159265358979323846;
    real theta, re, im, r, l, c, f, w, x_l, x_c, x;
    integer k;

    // e^(j theta) as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k.
    task automatic euler(input real theta, input integer terms, output real sum_re, output real sum_im);
        real re, im, next_re;
        integer k;
        begin
            re = 1.0; im = 0.0;
            sum_re = 1.0; sum_im = 0.0;
            for (k = 1; k < terms; k = k + 1) begin
                next_re = -im * theta / k;
                im = re * theta / k;
                re = next_re;
                sum_re = sum_re + re;
                sum_im = sum_im + im;
            end
        end
    endtask

    initial begin
        for (k = 0; k < 3; k = k + 1) begin
            theta = k == 0 ? PI / 3 : k == 1 ? 1.0 : 2.5;
            euler(theta, 20, re, im);
            $display("theta %.4f: series %.6f + %.6fj, cos + j sin %.6f + %.6fj", theta, re, im, $cos(theta),
                     $sin(theta));
        end
        r = 100.0; l = 10e-6; c = 100e-9;
        $display("100 ohm, 10 uH and 100 nF in series:");
        for (k = 0; k < 4; k = k + 1) begin
            f = k == 0 ? 1e3 : k == 1 ? 50e3 : k == 2 ? 500e3 : 10e6;
            w = 2 * PI * f;
            x_l = w * l;
            x_c = 1 / (w * c);
            x = x_l - x_c;  // Z = R + j (omega L - 1 / (omega C))
            $display("  %8.0f kHz: X_L %9.2f, X_C %9.2f, |Z| %9.2f ohm at %6.1f deg", f / 1e3, x_l, x_c,
                     $hypot(r, x), $atan2(x, r) * 180 / PI);
        end
        $finish(0);
    end
endmodule
