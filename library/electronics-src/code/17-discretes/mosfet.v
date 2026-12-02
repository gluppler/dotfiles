// A MOSFET's on-resistance rises with temperature, here by 0.6 % per C, so its loss heats it, which
// raises the loss: TJ = TA + thJA I^2 R25 (1 + a (TJ - 25)). Solved for TJ, this settles if
// thJA I^2 R25 a < 1 and runs away otherwise. An inductive load switched off with nothing to clamp it
// drives the MOSFET into avalanche, which it survives only up to its rated energy:
// E = L I^2 / 2 x VBR / (VBR - VDD), more than the energy the inductor held.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module mosfet;
    real ta, amps, a, r25, ja, k, den, tj, r, ell, i, vbr, vdd, stored;
    integer n;

    initial begin
        ta = 50.0; amps = 10.0; a = 0.006;
        $display("10 A held on in 50 C air:");
        for (n = 0; n < 4; n = n + 1) begin
            r25 = n == 0 ? 0.004 : n == 1 ? 0.010 : n == 2 ? 0.020 : 0.025;
            ja = n == 3 ? 70.0 : 40.0;
            if (n == 0) $write("  4 mOhm, 40 C/W ");
            else if (n == 1) $write("  10 mOhm, 40 C/W");
            else if (n == 2) $write("  20 mOhm, 40 C/W");
            else $write("  25 mOhm, 70 C/W");
            k = ja * amps * amps * r25;
            den = 1 - k * a;
            if (den <= 0) $display(": runs away; every degree adds more than a degree");
            else begin
                tj = (ta + k * (1 - 25 * a)) / den;
                r = r25 * (1 + a * (tj - 25));
                $write(": junction %6.1f C, R %5.2f mOhm, %5.2f W", tj, r * 1000, amps * amps * r);
                if (tj > 150) $display(", over the 150 C limit");
                else $display("");
            end
        end
        ell = 1e-3; i = 5.0; vbr = 60.0; vdd = 24.0;
        stored = ell * i * i / 2;
        $display("1 mH carrying 5 A, switched off from 24 V with no clamp, VBR 60 V: the inductor held %.1f mJ, the MOSFET takes %.1f mJ",
                 stored * 1000, stored * vbr / (vbr - vdd) * 1000);
        $finish(0);
    end
endmodule
