// A chip resistor at high frequency: R in series with its inductance L, with capacitance C across
// both, so Z = (R + j w L) / (1 - w^2 L C + j w R C). Low values turn inductive, high values
// capacitive, and a value near sqrt(L / C) stays flat the longest. Then a leaded 22 Mohm part with
// 0.5 pF across it.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module impedance;
    localparam real L = 0.5e-9, C = 0.05e-12;  // about right for an 0603 part: 0.5 nH, and 0.05 pF across it
    localparam real PI = 3.14159265358979323846;
    real rs [0:5];
    real fs [0:4];
    real mag, phase, r, f_l, f_c, c;
    integer i, j;

    // Magnitude and phase in degrees of the impedance at frequency f, into mag and phase.
    task z(input real r, input real f);
        real w, a, b, c, d;
        begin
            w = 2 * PI * f;
            a = r; b = w * L;
            c = 1 - w * w * L * C; d = w * r * C;
            mag = $sqrt(a * a + b * b) / $sqrt(c * c + d * d);
            phase = ($atan2(b, a) - $atan2(d, c)) * 180 / PI;
        end
    endtask

    // No minus sign on a value that prints as 0.0.
    function real tidy(input real x);
        tidy = (x < 0 ? -x : x) < 0.05 ? 0.0 : x;
    endfunction

    initial begin
        rs[0] = 1.0; rs[1] = 10.0; rs[2] = 100.0; rs[3] = 1e3; rs[4] = 10e3; rs[5] = 1e6;
        fs[0] = 1e6; fs[1] = 1e7; fs[2] = 1e8; fs[3] = 1e9; fs[4] = 3e9;
        $display("sqrt(L / C) = %.1f ohm", $sqrt(L / C));
        $display("|Z| / R and phase in degrees at 1 MHz, 10 MHz, 100 MHz, 1 GHz and 3 GHz:");
        for (i = 0; i < 6; i = i + 1) begin
            $write("%8.0f ohm", rs[i]);
            for (j = 0; j < 5; j = j + 1) begin
                z(rs[i], fs[j]);
                $write("  %6.3f %6.1f", mag / rs[i], tidy(phase));
            end
            $write("\n");
        end
        for (i = 0; i < 6; i = i + 1) begin
            r = rs[i];
            f_l = r / (2 * PI * L);
            f_c = 1 / (2 * PI * r * C);
            if ((f_l > f_c ? f_l - f_c : f_c - f_l) < 1e-9 * f_l)
                $display("%8.0f ohm: both corners at %.1f MHz, and their first effects cancel", r, f_l / 1e6);
            else if (f_l < f_c)
                $display("%8.0f ohm: turns inductive from R / (2 pi L) = %.1f MHz", r, f_l / 1e6);
            else
                $display("%8.0f ohm: turns capacitive from 1 / (2 pi R C) = %.1f MHz", r, f_c / 1e6);
        end
        r = 22e6; c = 0.5e-12;
        $display("22 Mohm with 0.5 pF across it: the capacitor's reactance falls to a tenth of R at %.1f kHz",
                 10 / (2 * PI * r * c) / 1e3);
        $finish(0);
    end
endmodule
