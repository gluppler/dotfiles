// Bipolar transistors as switches. To saturate, a transistor needs a base current well above IC / hFE:
// a forced gain IC / IB of 10 to 20 for an ordinary transistor, about 250 for a Darlington. A Darlington's
// gain is about the product of its two transistors' gains, b1 b2 + b1 + b2, but it cannot saturate below
// one VBE plus the first transistor's saturation voltage, so it runs hotter.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module bjtswitch;
    real vgpio, vbe, coil, ib, rb, amps, gain, vsat, b1, b2;
    integer i;

    function real e24(input integer k);
        e24 = k == 0 ? 1.0 : k == 1 ? 1.1 : k == 2 ? 1.2 : k == 3 ? 1.3 : k == 4 ? 1.5 : k == 5 ? 1.6 : k == 6 ? 1.8 :
              k == 7 ? 2.0 : k == 8 ? 2.2 : k == 9 ? 2.4 : k == 10 ? 2.7 : k == 11 ? 3.0 : k == 12 ? 3.3 : k == 13 ? 3.6 :
              k == 14 ? 3.9 : k == 15 ? 4.3 : k == 16 ? 4.7 : k == 17 ? 5.1 : k == 18 ? 5.6 : k == 19 ? 6.2 :
              k == 20 ? 6.8 : k == 21 ? 7.5 : k == 22 ? 8.2 : 9.1;
    endfunction

    // The largest E24 value not above x.
    function real below(input real x);
        real d, best;
        integer k;
        begin
            d = 1.0; best = 0.0;
            while (d * 10 <= x) d = d * 10;
            for (k = 0; k < 24; k = k + 1)
                if (e24(k) * d <= x) best = e24(k) * d;
            below = best;
        end
    endfunction

    initial begin
        vgpio = 3.3; vbe = 0.75;
        coil = 12.0 / 400.0;
        ib = coil / 10;
        rb = below((vgpio - vbe) / ib);
        $display("relay coil, 12 V and 400 ohm: %.0f mA; a forced gain of 10 wants %.1f mA of base current", coil * 1000,
                 ib * 1000);
        $display("  base resistor from 3.3 V: at most %.0f ohm, use %.0f: %.2f mA", (vgpio - vbe) / ib, rb,
                 (vgpio - vbe) / rb * 1000);
        amps = 2.0;
        $display("a 2 A solenoid:");
        for (i = 0; i < 2; i = i + 1) begin
            gain = i == 0 ? 10.0 : 250.0;
            vsat = i == 0 ? 0.5 : 1.1;
            if (i == 0) $write("  single transistor");
            else $write("  Darlington       ");
            $display(": base current %5.1f mA, saturation %.1f V, %.1f W", amps / gain * 1000, vsat, vsat * amps);
        end
        $display("  25 mOhm MOSFET   : no gate current once switched, %.2f W", amps * amps * 0.025);
        b1 = 50.0; b2 = 30.0;
        $display("a Darlington of gains %.0f and %.0f: %.0f in all", b1, b2, b1 * b2 + b1 + b2);
        $finish(0);
    end
endmodule
