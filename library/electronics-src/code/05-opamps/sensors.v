// A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module sensors;
    real rf, rail, i_p, v, rg, sensitivity, excitation, capacity, gain, kg, v_in;
    integer k;

    initial begin
        rf = 1e6; rail = 3.3;
        for (k = 0; k < 4; k = k + 1) begin
            i_p = k == 0 ? 10e-9 : k == 1 ? 100e-9 : k == 2 ? 1e-6 : 5e-6;
            v = i_p * rf;
            if (v <= rail) $display("photodiode %5.0f nA through 1M: %.3f V", i_p * 1e9, v);
            else $display("photodiode %5.0f nA through 1M: %.3f V asked, clipped at %.1f V", i_p * 1e9, v, rail);
        end
        for (k = 0; k < 3; k = k + 1) begin
            rg = k == 0 ? 49.4 : k == 1 ? 499.0 : 5490.0;
            $display("AD620 with R_G %6.1f ohm: gain %6.1f", rg, 1 + 49.4e3 / rg);
        end
        // A 2 mV/V load cell, 5 V across it, 10 kg full scale.
        sensitivity = 2e-3; excitation = 5.0; capacity = 10.0;
        gain = 1 + 49.4e3 / 499.0;
        for (k = 0; k < 3; k = k + 1) begin
            kg = k == 0 ? 0.0 : k == 1 ? 2.5 : 10.0;
            v_in = sensitivity * excitation * kg / capacity;
            $display("load cell at %4.1f kg: %.3f mV in, %.4f V out at gain %.1f", kg, v_in * 1e3, v_in * gain, gain);
        end
        $finish(0);
    end
endmodule
