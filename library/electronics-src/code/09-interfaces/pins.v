// An LED's series resistor from a pin, rounded up to a standard value; and pull-up resistors:
// the smallest a pin can pull low, the rise time on a bus, and the current drawn while low.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module pins;
    real supply, vf, r, current, vdd, vol, iol, c;
    integer k, ma, fit, ohms;

    function integer e12(input integer i);
        e12 = i == 0 ? 10 : i == 1 ? 12 : i == 2 ? 15 : i == 3 ? 18 : i == 4 ? 22 : i == 5 ? 27 :
              i == 6 ? 33 : i == 7 ? 39 : i == 8 ? 47 : i == 9 ? 56 : i == 10 ? 68 : 82;
    endfunction

    // The smallest E12 value, from 10 ohms up, that is at least `need`.
    function integer e12_up(input real need);
        integer decade, i, found;
        begin
            found = 0;
            for (decade = 1; found == 0; decade = decade * 10)
                for (i = 0; i < 12 && found == 0; i = i + 1)
                    if (e12(i) * decade >= need) found = e12(i) * decade;
            e12_up = found;
        end
    endfunction

    initial begin
        for (k = 0; k < 5; k = k + 1) begin
            supply = k == 2 || k == 3 ? 5.0 : 3.3;
            vf = k == 1 ? 2.1 : k >= 3 ? 3.0 : 2.0;
            ma = k == 2 ? 10 : k == 4 ? 1 : 5;
            r = (supply - vf) / (ma / 1000.0);
            fit = e12_up(r);
            current = (supply - vf) / fit;
            $write("%.1f V, ", supply);
            if (k == 0 || k == 2) $write("red   ");
            else if (k == 1) $write("yellow");
            else if (k == 3) $write("white ");
            else $write("blue  ");
            $display(" LED at %.1f V, %2d mA: R = %5.0f ohms, fit %3d: %.2f mA, %.1f mW in the resistor", vf, ma, r, fit,
                     current * 1000, current * current * fit * 1000);
        end
        vdd = 3.3; vol = 0.4; iol = 0.003; c = 50e-12;  // a pin that sinks 3 mA at 0.4 V, and 50 pF of wiring
        $display("pull-up on %.1f V: at least (V_DD - V_OL) / I_OL = %.0f ohms", vdd, (vdd - vol) / iol);
        for (k = 0; k < 5; k = k + 1) begin
            ohms = k == 0 ? 1000 : k == 1 ? 2200 : k == 2 ? 4700 : k == 3 ? 10000 : 47000;
            $display("  %5d ohms: rise time 2.2 R C = %6.0f ns, %.3f mA while held low", ohms, 2.2 * ohms * c * 1e9,
                     vdd / ohms * 1000);
        end
        $finish(0);
    end
endmodule
