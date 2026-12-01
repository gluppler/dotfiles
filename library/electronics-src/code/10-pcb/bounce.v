// Supply bounce, dV = L di/dt: the dip at a chip's supply pin when its current steps, for
// decoupling capacitors placed further and further away, against the droop of the capacitor's
// own charge.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module bounce;
    real per_mm, step, rise, dip, allowed, most, c, charge;
    integer k, mm;

    initial begin
        per_mm = 1e-9;              // henries per millimetre of thin track, roughly, out and back
        step = 0.1; rise = 10e-9;   // a 100 mA step in 10 ns
        $display("a %.0f mA step in %.0f ns: di/dt = %.0f mA/ns", step * 1000, rise * 1e9, step / rise / 1e6);
        for (k = 0; k < 5; k = k + 1) begin
            mm = k == 0 ? 2 : k == 1 ? 5 : k == 2 ? 10 : k == 3 ? 20 : 50;
            dip = mm * per_mm * step / rise;
            $display("  %2d mm of path, %2.0f nH: the pin dips %5.0f mV, %4.1f%% of 3.3 V", mm, mm * per_mm * 1e9,
                     dip * 1000, dip / 3.3 * 100);
        end
        $display("with 1 ns edges the 2 mm path dips %.0f mV: faster edges need shorter paths",
                 2 * per_mm * step / 1e-9 * 1000);
        allowed = 0.05 * 3.3;  // 5% of the supply
        most = allowed / (step / rise);
        $display("to stay within 5%%, %.0f mV, the path may be %.1f nH: no more than %0d whole mm", allowed * 1000,
                 most * 1e9, $rtoi(most / per_mm));
        for (k = 0; k < 3; k = k + 1) begin
            c = k == 0 ? 10e-9 : k == 1 ? 100e-9 : 1e-6;
            charge = step * 50e-9;  // the step lasting 50 ns
            $display("%6.0f nF gives up %.0f nC in 50 ns and droops %6.1f mV", c * 1e9, charge * 1e9, charge / c * 1000);
        end
        $finish(0);
    end
endmodule
