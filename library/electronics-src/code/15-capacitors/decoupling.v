// Decoupling an IC. Supplying a step of current dI for a time dt while the rail falls by no more
// than dV takes C >= dI dt / dV. The network must also stay below a target impedance Zt = k dV / dI;
// n equal capacitors in parallel give n C and L / n, so n >= 2 L / (Zt tr) of them hold it under the
// target up to 1 / (pi tr). Two different values in parallel resonate against each other between
// their own resonances, at f = 1 / (2 pi sqrt((L1 + L2) C1 C2 / (C1 + C2))), where the impedance peaks.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module decoupling;
    localparam real PI = 3.14159265358979323846;
    real rail, share, step, rise, settle, droop, zt, ell, far, fq;
    real c1, l1, r1, c2, l2, r2;
    integer count, i;

    // |Z| of two branches, each C, L and R in series, in parallel: |Za Zb| / |Za + Zb|.
    function real pair(input real fq, input real ca, input real la, input real ra, input real cb, input real lb,
                       input real rb);
        real w, xa, xb;
        begin
            w = 2 * PI * fq;
            xa = w * la - 1 / (w * ca);
            xb = w * lb - 1 / (w * cb);
            pair = $hypot(ra * rb - xa * xb, ra * xb + xa * rb) / $hypot(ra + rb, xa + xb);
        end
    endfunction

    initial begin
        rail = 1.0; share = 0.03; step = 4.0; rise = 1e-9; settle = 2e-6;  // V, allowed droop, A, s, regulator response
        droop = rail * share;
        $display("a %.0f A step on a %.1f V rail, held within %.0f%% (%.0f mV):", step, rail, share * 100, droop * 1000);
        $display("  for one %.0f ns edge: C >= %.3f uF", rise * 1e9, step * rise / droop * 1e6);
        $display("  until the regulator answers in %.0f us: C >= %.1f uF of bulk", settle * 1e6, step * settle / droop * 1e6);
        zt = 2 * droop / step;  // k = 2: about half the current of an edge lies below 1 / (pi tr)
        ell = 1.25e-9;  // each capacitor as mounted: its own ESL with its pads and vias
        count = $rtoi($ceil(2 * ell / (zt * rise)));
        $display("  target %.1f mOhm up to %.0f MHz: at least %0d capacitors of %.2f nH", zt * 1000, 1 / (PI * rise) / 1e6,
                 count, ell * 1e9);
        $display("plane pair of 3807 pF holds a 2 W, 1.8 V load within 5%% for %.2f ns", 3807e-12 * 0.05 * 1.8 * 1.8 / 2 * 1e9);
        c1 = 1e-6; l1 = 1e-9; r1 = 0.010;
        c2 = 10e-9; l2 = 1e-9; r2 = 0.010;
        $display("1 uF with 1 nH alone resonates at %.2f MHz", 1 / (2 * PI * $sqrt(l1 * c1)) / 1e6);
        $display("10 nF with 1 nH alone resonates at %.2f MHz", 1 / (2 * PI * $sqrt(l2 * c2)) / 1e6);
        far = 1 / (2 * PI * $sqrt((l1 + l2) * c1 * c2 / (c1 + c2)));
        $display("together they resonate against each other at %.2f MHz, where |Z| = %.3f Ohm", far / 1e6,
                 pair(far, c1, l1, r1, c2, l2, r2));
        $display("    MHz   1 uF + 10 nF   1 uF + 1 uF");
        for (i = 0; i < 10; i = i + 1) begin
            case (i)
                0: fq = 1e6;
                1: fq = 3e6;
                2: fq = 10e6;
                3: fq = 20e6;
                4: fq = 30e6;
                5: fq = far;
                6: fq = 40e6;
                7: fq = 50e6;
                8: fq = 100e6;
                default: fq = 300e6;
            endcase
            $display("%7.2f   %10.4f   %10.4f", fq / 1e6, pair(fq, c1, l1, r1, c2, l2, r2), pair(fq, c1, l1, r1, c1, l1, r1));
        end
        $finish(0);
    end
endmodule
