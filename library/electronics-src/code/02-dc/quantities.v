// Charge, current, voltage, power and energy, and how long a battery lasts.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module quantities;
    localparam real ELECTRON = 1.602176634e-19;  // charge on one electron, in coulombs
    integer mah [0:1];
    real cell_v [0:1];
    integer loads [0:5];  // three loads for each cell, in milliamperes
    real amps, coulombs, volts, watts;
    integer i, k;

    // E = Q V, with the charge in ampere-hours.
    function automatic real energy_wh(input real capacity_mah, input real volts);
        energy_wh = capacity_mah / 1000 * volts;
    endfunction

    // t = Q / I_avg.
    function automatic real runtime_h(input real capacity_mah, input real current_ma);
        runtime_h = capacity_mah / current_ma;
    endfunction

    initial begin
        mah[0] = 2000; cell_v[0] = 3.7; loads[0] = 200; loads[1] = 50; loads[2] = 10;
        mah[1] = 220; cell_v[1] = 3.0; loads[3] = 10; loads[4] = 2; loads[5] = 1;
        amps = 0.001;
        $display("1 mA is %.3f x 10^15 electrons a second", amps / ELECTRON / 1e15);
        coulombs = 2.0; volts = 5.0;
        $display("%.0f C lifted through %.0f V gains %.0f J", coulombs, volts, coulombs * volts);
        watts = volts * 0.2;
        $display("5 V at 200 mA is %.2f W; for an hour that is %.0f J, or %.2f Wh", watts, watts * 3600, watts);
        for (i = 0; i < 2; i = i + 1) begin
            $display("%0d mAh at %.1f V holds %.2f Wh", mah[i], cell_v[i], energy_wh(mah[i], cell_v[i]));
            for (k = 0; k < 3; k = k + 1)
                $display("  at %0d mA it lasts about %.1f h", loads[3 * i + k], runtime_h(mah[i], loads[3 * i + k]));
        end
        $finish(0);
    end
endmodule
