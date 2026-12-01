// RC low-pass and high-pass filters swept through the corner frequency, and decibels.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module filter;
    localparam real PI = 3.14159265358979323846;
    real r, c, fc, f, x, low, high, angle, ratio;
    integer k;

    initial begin
        r = 1.6e3; c = 100e-9;
        fc = 1 / (2 * PI * r * c);
        $display("1.6k and 100 nF: f_c = %.1f Hz", fc);
        for (k = 0; k < 5; k = k + 1) begin
            f = k == 0 ? 10.0 : k == 1 ? 100.0 : k == 2 ? fc : k == 3 ? 10e3 : 100e3;
            x = 2 * PI * f * r * c;  // omega R C, which is f / f_c
            low = 1 / $sqrt(1 + x * x);
            high = x / $sqrt(1 + x * x);
            angle = $atan(x) * 180 / PI;
            $display("  %8.1f Hz: low-pass %8.3f dB at %6.1f deg, high-pass %8.3f dB at %5.1f deg", f,
                     20 * $log10(low), -angle, 20 * $log10(high), 90 - angle);
        end
        for (k = 0; k < 5; k = k + 1) begin
            ratio = k == 0 ? 2.0 : k == 1 ? 10.0 : k == 2 ? 0.5 : k == 3 ? 0.1 : 1 / $sqrt(2);
            $display("ratio %.3f: %7.2f dB as voltages, %7.2f dB as powers", ratio, 20 * $log10(ratio),
                     10 * $log10(ratio));
        end
        $finish(0);
    end
endmodule
