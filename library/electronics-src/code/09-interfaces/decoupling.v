// Real capacitors: impedance against frequency with ESR and ESL, the self-resonant frequency,
// and the load capacitors a crystal needs.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module decoupling;
    localparam real PI = 3.14159265358979323846;
    real c, esl, esr, f0, f, w, x, z, cl, stray, want;
    integer p, k, decade, e, best;

    function integer e12(input integer i);  // tenths of a pF, and ten times those
        e12 = i == 0 ? 10 : i == 1 ? 12 : i == 2 ? 15 : i == 3 ? 18 : i == 4 ? 22 : i == 5 ? 27 :
              i == 6 ? 33 : i == 7 ? 39 : i == 8 ? 47 : i == 9 ? 56 : i == 10 ? 68 : 82;
    endfunction

    function automatic real mag(input real v);
        mag = v < 0 ? -v : v;
    endfunction

    initial begin
        for (p = 0; p < 2; p = p + 1) begin
            c = p == 0 ? 100e-9 : 10e-6;
            esl = p == 0 ? 1e-9 : 2e-9;
            esr = p == 0 ? 0.02 : 0.005;
            f0 = 1 / (2 * PI * $sqrt(esl * c));
            if (p == 0) $write("100 nF"); else $write("10 uF");
            $display(": ESL %.0f nH, ESR %.0f mohm, self-resonant at %.3f MHz", esl * 1e9, esr * 1000, f0 / 1e6);
            for (k = 0; k < 5; k = k + 1) begin
                f = k == 0 ? 1e5 : k == 1 ? 1e6 : k == 2 ? f0 : k == 3 ? 1e8 : 1e9;
                w = 2 * PI * f;
                x = w * esl - 1 / (w * c);  // the reactance: negative is a capacitor, positive an inductor
                z = $sqrt(esr * esr + x * x);
                $write("  %9.3f MHz: |Z| = %9.4f ohm, ", f / 1e6, z);
                if (mag(x) < 1e-9) $display("only the ESR left");
                else if (x < 0) $display("still a capacitor");
                else $display("now an inductor");
            end
        end
        for (k = 0; k < 4; k = k + 1) begin
            cl = k == 0 ? 12.5 : k == 1 ? 8.0 : k == 2 ? 6.0 : 18.0;
            stray = k == 2 ? 3.0 : 4.0;
            want = 2 * (cl - stray);
            best = 0;
            for (decade = 1; decade <= 10; decade = decade * 10)
                for (e = 0; e < 12; e = e + 1)
                    if (best == 0 || mag(e12(e) * decade - want * 10) < mag(best - want * 10)) best = e12(e) * decade;
            $display("crystal C_L %4.1f pF, %.0f pF stray: C1 = C2 = 2 (C_L - C_stray) = %4.1f pF, fit %4.1f pF, giving %5.2f pF",
                     cl, stray, want, best / 10.0, best / 10.0 / 2 + stray);
        end
        $finish(0);
    end
endmodule
