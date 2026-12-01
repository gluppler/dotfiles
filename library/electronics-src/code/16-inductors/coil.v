// An air-core coil. Wheeler's formula gives the inductance of a single-layer coil of radius r and
// length l, both in centimetres, wound with N turns: L = 0.394 r^2 N^2 / (9 r + 10 l) microhenries,
// good to about 1 % when l > 0.8 r. Inductance grows as N^2. The energy held is L I^2 / 2, and a
// current can change only as fast as V / L allows, so breaking a current makes a voltage L dI/dt.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module coil;
    real r, length, ell, amps, fall, volts;
    integer i, turns;

    function real wheeler(input real r, input real length, input integer turns);
        wheeler = 0.394 * r * r * turns * turns / (9 * r + 10 * length);
    endfunction

    initial begin
        $display("single-layer air coils:");
        for (i = 0; i < 5; i = i + 1) begin
            r = i < 3 ? 0.5 : i == 3 ? 1.0 : 2.5;
            length = i < 2 ? 1.0 : i < 4 ? 2.0 : 5.0;
            turns = i == 0 ? 10 : i == 4 ? 40 : 20;
            $display("  r %.1f cm, length %.1f cm, %2d turns: %7.3f uH", r, length, turns, wheeler(r, length, turns));
        end
        $display("doubling the turns on the same former: x%.2f", wheeler(0.5, 1.0, 20) / wheeler(0.5, 1.0, 10));
        for (i = 0; i < 3; i = i + 1) begin
            ell = i == 0 ? 0.5 : i == 1 ? 10e-6 : 10e-3;
            amps = i == 0 ? 0.1 : i == 1 ? 3.0 : 1.0;
            if (i == 0) $write("relay coil, 0.5 H");
            else if (i == 1) $write("buck inductor, 10 uH");
            else $write("choke, 10 mH");
            $display(" at %.1f A holds %8.3f mJ", amps, ell * amps * amps / 2 * 1000);
        end
        ell = 0.5; amps = 0.1; fall = 1e-6;
        $display("breaking 100 mA in a 0.5 H coil within 1 us would need %.0f V; a diode across it lets the current fall over %.1f ms through 60 ohms of winding",
                 ell * amps / fall, ell / 60.0 * 1000);
        volts = 12.0; ell = 10e-6;
        $display("12 V across 10 uH ramps the current at %.1f A/us: 3 A in %.2f us", volts / ell / 1e6, 3.0 * ell / volts * 1e6);
        $finish(0);
    end
endmodule
