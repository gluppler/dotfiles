// A Zener diode as a shunt regulator, and a TVS diode as a clamp. The series resistor must pass the
// largest load current plus a little for the Zener at the lowest input: R <= (Vin,min - VZ) / (IL + IZ).
// With no load at the highest input all of it goes through the Zener. Its dynamic resistance rz sets how
// well it regulates. A TVS diode clamps at about VBR + Rd I, where Rd comes from the datasheet's
// breakdown and clamping voltages; a surge from a source resistance Rs drives I = (V - VBR) / (Rs + Rd).
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module zener;
    real vmin, vmax, vz, iload, izmin, rz, rmax, r, vwm, vbr, vc, ipp, rd, surge, rs, i;
    integer k;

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
        vmin = 9.0; vmax = 15.0; vz = 5.6; iload = 0.020; izmin = 0.005; rz = 10.0;
        rmax = (vmin - vz) / (iload + izmin);
        r = below(rmax);
        $display("5.6 V from 9 to 15 V, up to 20 mA: R at most %.1f ohm, use %.0f ohm", rmax, r);
        $display("no load at 15 V: Zener %.3f W, resistor %.3f W", vz * (vmax - vz) / r, (vmax - vz) * (vmax - vz) / r);
        $display("line regulation, 9 to 15 V with no load: %.0f mV", (vmax - vmin) * rz / (r + rz) * 1000);
        $display("load regulation, 0 to 20 mA: %.0f mV", iload * rz * r / (r + rz) * 1000);
        vwm = 28.0; vbr = 31.1; vc = 45.4; ipp = 13.2;  // a 600 W TVS for a 24 V line, rated for 10/1000 us pulses
        rd = (vc - vbr) / ipp;
        $display("TVS for a 24 V line: stand-off %.0f V, breakdown %.1f V, %.1f V at %.1f A: Rd %.3f ohm", vwm, vbr, vc, ipp, rd);
        for (k = 0; k < 3; k = k + 1) begin
            surge = k == 1 ? 1000.0 : 500.0;
            rs = k == 2 ? 2.0 : 42.0;
            i = (surge - vbr) / (rs + rd);
            $display("  %4.0f V through %2.0f ohm: %6.1f A, clamped at %6.1f V, %7.0f W peak", surge, rs, i, vbr + rd * i,
                     (vbr + rd * i) * i);
        end
        $finish(0);
    end
endmodule
