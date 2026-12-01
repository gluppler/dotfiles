// A current-sense resistor: R = V_full / I_full, and the power it takes, I^2 R. The solder and copper
// at each end add resistance that only a four-terminal (Kelvin) connection leaves out; the element's
// tempco and the thermocouple voltage where it meets the copper set the rest of the error.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module shunt;
    real full, drop, r, p, pad, two, emf, v, amps, ppm;
    integer i, j, rise;

    initial begin
        full = 10.0; drop = 0.05;  // A at full scale, and the drop wanted then, V
        r = drop / full;
        p = full * full * r;
        $display("%.0f mV at %.0f A: R = %.1f mohm, taking %.2f W at full scale, %.0f%% of a 2 W part", drop * 1e3, full,
                 r * 1e3, p, p / 2 * 100);
        pad = 0.25e-3;  // ohm of solder and copper at each end, inside the current path
        two = r + 2 * pad;
        $display("measured at the current pads: %.2f mohm, %.1f%% high; at separate sense pads: %.2f mohm", two * 1e3,
                 (two - r) / r * 100, r * 1e3);
        for (i = 0; i < 2; i = i + 1)
            for (j = 0; j < 2; j = j + 1) begin
                rise = i == 0 ? 10 : 40;
                ppm = j == 0 ? 50 : 3930;
                if (j == 0) $display("%0d C warmer, manganin element, 50 ppm/C: reads %.2f%% high", rise, ppm * 1e-6 * rise * 100);
                else $display("%0d C warmer, copper track, 3930 ppm/C: reads %.2f%% high", rise, ppm * 1e-6 * rise * 100);
            end
        emf = 1e-6 * 3;  // manganin against copper: about 1 uV per C, with the ends 3 C apart
        for (i = 0; i < 4; i = i + 1) begin
            amps = i == 0 ? 10.0 : i == 1 ? 1.0 : i == 2 ? 0.1 : 0.01;
            v = amps * r;
            $display("%6.2f A: %8.1f uV across it, and 3 uV of thermocouple voltage is %.3f%% of that", amps, v * 1e6,
                     emf / v * 100);
        end
        $finish(0);
    end
endmodule
