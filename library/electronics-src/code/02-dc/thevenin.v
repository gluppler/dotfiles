// Thevenin and Norton equivalents, maximum power transfer, and a real source's sag.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module thevenin;
    real loads [0:4];
    real vs, r1, r2, v_th, r_th, i_n, rl, i, v_oc, v, amps;
    integer k;

    function automatic real parallel(input real a, input real b);
        parallel = a * b / (a + b);
    endfunction

    initial begin
        vs = 12.0; r1 = 6e3; r2 = 3e3;  // a divider, seen from across the lower resistor
        v_th = vs * r2 / (r1 + r2);      // the open-circuit voltage
        r_th = parallel(r1, r2);         // with the source zeroed, the battery becomes a wire
        i_n = v_th / r_th;               // the short-circuit current: the Norton source
        $display("12 V on 6k over 3k: V_th %.3f V, R_th %.0f ohm, I_N %.3f mA, V_oc / I_sc %.0f ohm", v_th, r_th,
                 i_n * 1e3, v_th / i_n);
        loads[0] = 500.0; loads[1] = 1e3; loads[2] = 2e3; loads[3] = 4e3; loads[4] = 8e3;
        for (k = 0; k < 5; k = k + 1) begin
            rl = loads[k];
            i = v_th / (r_th + rl);
            $display("  load %.0f ohm: %.3f V, %.3f mA, %.3f mW, %.0f%% efficient", rl, i * rl, i * 1e3,
                     i * i * rl * 1e3, rl / (r_th + rl) * 100);
        end
        $display("  the most power, at R_L = R_th: %.3f mW", v_th * v_th / (4 * r_th) * 1e3);
        $display("AA cell: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V", 1.55, 0.15, 1.0 * 1e3,
                 1.55 - 1.0 * 0.15);
        $display("coin cell: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V", 3.0, 15.0, 0.03 * 1e3,
                 3.0 - 0.03 * 15.0);
        v_oc = 1.55; v = 1.40; amps = 1.0;
        $display("measured %.2f V open and %.2f V at %.1f A: R_int = %.3f ohm", v_oc, v, amps, (v_oc - v) / amps);
        $finish(0);
    end
endmodule
