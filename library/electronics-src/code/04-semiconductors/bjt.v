// A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module bjt;
    localparam real VT = 0.02585;  // thermal voltage near 27 C
    real beta, i_b, i_c, v_in, r_b, r_c, gm;
    integer k;

    initial begin
        beta = 150.0; i_b = 20e-6;
        i_c = beta * i_b;
        $display("beta %.0f and I_B %.0f uA: I_C %.2f mA, I_E %.2f mA, I_C / I_E %.4f", beta, i_b * 1e6, i_c * 1e3,
                 (i_c + i_b) * 1e3, i_c / (i_c + i_b));

        // The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
        v_in = 3.3; r_b = 1e3; r_c = 150.0;
        i_b = (v_in - 0.7) / r_b;
        i_c = (5.0 - 2.0 - 0.1) / r_c;  // LED 2 V, saturated transistor 0.1 V
        $display("switch: I_B %.2f mA, I_C %.2f mA, forced gain %.1f; at beta 100 it needs only %.3f mA",
                 i_b * 1e3, i_c * 1e3, i_c / i_b, i_c / 100 * 1e3);
        $display("  for a forced gain of 10, R_B at most %.0f ohm", (v_in - 0.7) / (i_c / 10));

        for (k = 0; k < 3; k = k + 1) begin
            i_c = k == 0 ? 0.1e-3 : k == 1 ? 1e-3 : 5e-3;
            gm = i_c / VT;
            r_c = 2.5 / i_c;  // drops half of a 5 V supply at the operating point
            $display("I_C %.1f mA: g_m %7.2f mS, R_C %6.0f ohm, A_v %.1f", i_c * 1e3, gm * 1e3, r_c, -gm * r_c);
        end
        $display("  the gain is the voltage across R_C over V_T, whatever the current");
        $finish(0);
    end
endmodule
