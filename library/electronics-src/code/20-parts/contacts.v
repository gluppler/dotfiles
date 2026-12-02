// Switch and relay contacts. A contact's resistance, tens of milliohms, warms it as I^2 R, and grows as the
// contact wears. Opening a contact on an inductive load draws an arc, because the coil drives its current on
// across the gap. A capacitor across the contact takes the current instead; to hold the voltage below V it must
// store the coil's energy, C >= L I^2 / V^2. A resistor in series with it limits the current when the contact
// next closes on the charged capacitor, R >= Vsupply / Iclose, but makes a step of I R when the contact opens, so
// R <= V / I. Lamps and motors draw several times their running current when switched on, so a contact's rating
// must cover the surge.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module contacts;
    real i, vmax, v, mh, c, surge;
    integer k, n;

    initial begin
        $display("  current A   30 mohm, mW   100 mohm when worn, mW");
        for (k = 0; k < 4; k = k + 1) begin
            i = k == 0 ? 0.1 : k == 1 ? 1.0 : k == 2 ? 5.0 : 10.0;
            $display("%11.1f%14.1f%24.1f", i, i * i * 0.03 * 1000, i * i * 0.1 * 1000);
        end
        vmax = 300.0;
        $display("an RC across the contact, keeping it below %.0f V and the closing current below 1 A", vmax);
        $display("  load                  V     A   L mH   C at least uF   R from   R to, ohm");
        for (k = 0; k < 3; k = k + 1) begin
            case (k)
                0: begin $write("  solenoid valve    "); v = 24.0; i = 0.5; mh = 50.0; end
                1: begin $write("  contactor coil    "); v = 24.0; i = 0.2; mh = 300.0; end
                default: begin $write("  motor brake       "); v = 48.0; i = 1.0; mh = 100.0; end
            endcase
            c = mh / 1000 * i * i / (vmax * vmax);
            $display("%4.0f%6.1f%7.0f%16.3f%9.0f%11.0f", v, i, mh, c * 1e6, v / 1.0, vmax / i);
        end
        $display("  load, 2 A running   surge   surge A   on a 10 A resistive contact");
        for (k = 0; k < 3; k = k + 1) begin
            case (k)
                0: begin $write("  heater              "); n = 1; end
                1: begin $write("  motor               "); n = 6; end
                default: begin $write("  tungsten lamp       "); n = 10; end
            endcase
            surge = 2.0 * n;
            $write("%4dx%10.0f   ", n, surge);
            if (surge <= 10)
                $display("within rating");
            else
                $display("beyond rating");
        end
        $finish(0);
    end
endmodule
