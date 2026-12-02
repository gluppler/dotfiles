// Heat in power semiconductors. Heat flows from the junction through the case and a heatsink to the
// air, and each step has a thermal resistance in degrees per watt; in series they add, as resistors do:
// TJ = TA + P (thJC + thCS + thSA). A datasheet's maximum power assumes the case held at 25 C; at a case
// temperature TC the part may dissipate only (TJmax - TC) / thJC. Small packages shed their heat through
// the board's copper and are rated junction to ambient, for a stated area of copper.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module thermal;
    real vin, vout, amps, ta, tj, p, total, jc, cs, tjmax, tc, power, air, limit, ja, t;
    integer i;

    initial begin
        vin = 12.0; vout = 5.0; amps = 1.5;  // a linear regulator
        ta = 40.0; tj = 110.0;  // the hottest air, and the junction temperature aimed for
        p = (vin - vout) * amps;
        total = (tj - ta) / p;
        $display("linear regulator, 12 V to 5 V at 1.5 A: %.1f W to get rid of", p);
        $display("for the junction to stay at %.0f C in %.0f C air: %.2f C/W in all", tj, ta, total);
        jc = 1.5;  // junction to case, C/W
        for (i = 0; i < 3; i = i + 1) begin
            cs = i == 0 ? 0.2 : i == 1 ? 0.5 : 1.5;
            if (i == 0) $write("  bare tab, thin grease  ");
            else if (i == 1) $write("  mica washer and grease ");
            else $write("  insulating silicone pad");
            $display(": heatsink at most %.2f C/W", total - jc - cs);
        end
        tjmax = 175.0; jc = 1.0;
        $display("a part rated 150 W with its case at 25 C, junction limit 175 C:");
        for (i = 0; i < 5; i = i + 1) begin
            tc = i == 0 ? 25.0 : i == 1 ? 75.0 : i == 2 ? 100.0 : i == 3 ? 125.0 : 150.0;
            $display("  case at %3.0f C: %5.1f W", tc, (tjmax - tc) / jc);
        end
        power = 0.8; air = 50.0; limit = 150.0;
        $display("0.8 W in 50 C air, typical junction-to-ambient figures on a small board:");
        for (i = 0; i < 5; i = i + 1) begin
            ja = i == 0 ? 300.0 : i == 1 ? 70.0 : i == 2 ? 55.0 : i == 3 ? 40.0 : 62.0;
            t = air + power * ja;
            if (i == 0) $write("  SOT-23            ");
            else if (i == 1) $write("  SOT-223           ");
            else if (i == 2) $write("  DPAK              ");
            else if (i == 3) $write("  D2PAK             ");
            else $write("  TO-220 in free air");
            $write(" %4.0f C/W: junction %4.0f C, ", ja, t);
            if (t <= limit) $display("fine");
            else $display("too hot");
        end
        $finish(0);
    end
endmodule
