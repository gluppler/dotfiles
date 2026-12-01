// An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module filters;
    localparam real PI = 3.14159265358979323846;
    real rin, rf, cf, fc, ratio, mag, r1, r2, c1, c2, root, q, re, im;
    integer k, j;

    // Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero.
    function automatic real tidy(input real x);
        tidy = (x < 1e-9 && x > -1e-9) ? 0.0 : x;
    endfunction

    initial begin
        rin = 10e3; rf = 100e3; cf = 1.6e-9;
        fc = 1 / (2 * PI * rf * cf);
        $display("inverting low-pass, 100k over 10k with 1.6 nF: gain %.0f, f_c %.1f Hz", rf / rin, fc);
        for (k = 0; k < 3; k = k + 1) begin
            ratio = k == 0 ? 0.1 : k == 1 ? 1.0 : 10.0;
            mag = rf / rin / $sqrt(1 + ratio * ratio);
            $display("  %7.1f Hz: gain %6.3f, %6.2f dB", ratio * fc, mag, 20 * $log10(mag));
        end
        r1 = 10e3; r2 = 10e3;
        for (k = 0; k < 3; k = k + 1) begin
            c1 = k == 0 ? 10e-9 : k == 1 ? 20e-9 : 40e-9;
            c2 = 10e-9;
            root = $sqrt(r1 * r2 * c1 * c2);
            fc = 1 / (2 * PI * root);
            q = root / (c2 * (r1 + r2));
            $display("Sallen-Key, 10k and 10k, C1 %.0f nF, C2 %.0f nF: f_c %.1f Hz, Q %.3f", c1 * 1e9, c2 * 1e9, fc, q);
            for (j = 0; j < 4; j = j + 1) begin
                ratio = j == 0 ? 0.5 : j == 1 ? 1.0 : j == 2 ? 2.0 : 10.0;
                re = 1 - ratio * ratio;  // H = 1 / (1 - x^2 + j x / Q), x = f / f_c
                im = ratio / q;
                $display("    at %4.1f f_c: %7.2f dB", ratio, tidy(-10 * $log10(re * re + im * im)));
            end
        end
        $finish(0);
    end
endmodule
