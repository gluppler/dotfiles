// Real, reactive and apparent power in a load with a phase angle, and correcting its power factor.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module power;
    localparam real PI = 3.14159265358979323846;
    real v, f, z_re, z_im, z, phi, i, p, q, s, cap;

    initial begin
        v = 230.0; f = 50.0;
        z_re = 40.0; z_im = 30.0;  // a motor-like load, resistive and inductive
        z = $hypot(z_re, z_im);
        phi = $atan2(z_im, z_re);
        i = v / z;
        p = v * i * $cos(phi);
        q = v * i * $sin(phi);
        s = v * i;
        $display("%.0f V RMS across %.0f + %.0fj ohm: %.2f A, current lags by %.2f deg", v, z_re, z_im, i,
                 phi * 180 / PI);
        $display("  P %.1f W, Q %.1f var, S %.1f VA, power factor %.3f", p, q, s, p / s);
        cap = q / (2 * PI * f * v * v);  // a capacitor whose reactive power cancels Q
        $display("  %.1f uF across it supplies the %.1f var; the line current falls to %.2f A", cap * 1e6, q, p / v);
        $display("  a resistor: power factor %.3f", $cos(0.0 * PI / 180));
        $display("  an ideal inductor: power factor %.3f", $cos(90.0 * PI / 180));
        $display("  equal R and X: power factor %.3f", $cos(45.0 * PI / 180));
        $finish(0);
    end
endmodule
