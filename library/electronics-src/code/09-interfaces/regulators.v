// Regulators: a linear regulator's heat and efficiency; a synchronous buck converter run step by
// step through its switching cycles, against D V_in and the ripple formulas; and boost duty cycles.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module regulators;
    real vin, vout, load, fs, inductor, capacitor, resistor, d, dt, il, vc;
    real low, high, v_low, v_high, total, vsw, target;
    integer steps, switched, period, k;

    initial begin
        vin = 12.0; vout = 3.3; load = 1.0;
        $display("linear, %.0f V to %.1f V at %.0f A: %.1f W of heat, %.1f%% efficient", vin, vout, load,
                 (vin - vout) * load, vout / vin * 100);
        fs = 500e3; inductor = 10e-6; capacitor = 100e-6; resistor = 3.3;  // 500 kHz, 10 uH, 100 uF, a 1 A load
        d = vout / vin;
        steps = 40;                          // time steps in each switching period
        switched = $rtoi(d * steps + 0.5);   // steps with the switch on: 11, so D = 0.275 exactly
        dt = 1 / fs / steps;
        il = 0.0; vc = 0.0;
        $display("buck at D = %.3f, from rest:", 1.0 * switched / steps);
        for (period = 1; period <= 4000; period = period + 1) begin
            low = 1e9; high = -1e9; v_low = 1e9; v_high = -1e9; total = 0.0;
            for (k = 0; k < steps; k = k + 1) begin
                vsw = k < switched ? vin : 0.0;            // the switch node: V_in, or ground through the lower switch
                il = il + (vsw - vc) / inductor * dt;      // L di/dt = v_sw - v_out
                vc = vc + (il - vc / resistor) / capacitor * dt;  // C dv/dt = i_L - v_out / R
                if (il < low) low = il;
                if (il > high) high = il;
                if (vc < v_low) v_low = vc;
                if (vc > v_high) v_high = vc;
                total = total + vc;
            end
            if (period == 50 || period == 250 || period == 500 || period == 1000 || period == 2000 || period == 4000)
                $display("  after %3.1f ms: V_out %.4f V, inductor current %.4f to %.4f A", period * 2 / 1000.0,
                         total / steps, low, high);
        end
        $display("settled: V_out %.4f V against D V_in = %.4f V", total / steps, 1.0 * switched / steps * vin);
        $display("inductor ripple %.4f A against (V_in - V_out) D / (f_s L) = %.4f A", high - low,
                 (vin - vout) * d / (fs * inductor));
        $display("output ripple %.3f mV against dI / (8 f_s C) = %.3f mV", (v_high - v_low) * 1000,
                 (high - low) / (8 * fs * capacitor) * 1000);
        for (k = 0; k < 3; k = k + 1) begin
            target = k == 0 ? 5.0 : k == 1 ? 9.0 : 12.0;
            $display("boost from a 3.7 V cell to %4.1f V: D = 1 - V_in / V_out = %.3f", target, 1 - 3.7 / target);
        end
        $finish(0);
    end
endmodule
