// The resonant frequency, damping ratio and quality factor of a series RLC circuit.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module resonance;
    localparam real PI = 3.14159265358979323846;
    real l, c, w0, f0, r, zeta, q;
    integer k;

    initial begin
        l = 10e-6; c = 100e-9;
        w0 = 1 / $sqrt(l * c);
        f0 = w0 / (2 * PI);
        $display("10 uH and 100 nF: omega_0 %.0f rad/s, f_0 %.3f kHz, sqrt(L/C) %.2f ohm", w0, f0 / 1e3, $sqrt(l / c));
        for (k = 0; k < 4; k = k + 1) begin
            r = k == 0 ? 1.0 : k == 1 ? 5.0 : k == 2 ? 20.0 : 50.0;
            zeta = r / 2 * $sqrt(c / l);
            q = 1 / (2 * zeta);
            if (zeta - 1 < 1e-9 && zeta - 1 > -1e-9)
                $display("  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, critically damped", r, zeta, q,
                         f0 / q / 1e3);
            else if (zeta < 1)
                $display("  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, rings at %.3f kHz", r, zeta, q,
                         f0 / q / 1e3, f0 * $sqrt(1 - zeta * zeta) / 1e3);
            else
                $display("  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, overdamped", r, zeta, q,
                         f0 / q / 1e3);
        end
        $finish(0);
    end
endmodule
