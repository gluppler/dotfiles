// Electrostatic discharge. A charged person is modelled as a capacitor discharging through a resistor: the
// human body model used to rate chips is 100 pF and 1.5 kohm; the IEC 61000-4-2 test that products must pass is
// 150 pF and 330 ohm, with a faster edge whose first peak the standard sets at 3.75 A per kV. A TVS diode across
// the line conducts above its breakdown voltage and holds the line near Vc = Vbr + I Rdyn, and a resistor between
// it and the chip limits the current into the pin's own small clamp diodes. The TVS's capacitance loads the signal:
// on a 50 ohm line it sees 25 ohm, source and load in parallel, and the edge rolls off at 1 / (2 pi 25 C).
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module esd;
    real PI, v, vbr, rdyn, i, vc, c;
    integer k, j, kv, r;

    initial begin
        PI = 3.14159265358979323846;
        $display("  kV   HBM peak A   HBM mJ   IEC V/R A   IEC first peak A   IEC mJ");
        for (k = 0; k < 4; k = k + 1) begin
            kv = k == 0 ? 2 : k == 1 ? 4 : k == 2 ? 8 : 15;
            v = kv * 1000.0;
            $display("%4d%13.3f%9.3f%12.2f%19.2f%9.3f", kv, v / 1500, 0.5 * 100e-12 * v * v * 1000, v / 330, 3.75 * kv,
                     0.5 * 150e-12 * v * v * 1000);
        end
        vbr = 6.0;
        rdyn = 0.4;
        $display("a TVS breaking down at %.1f V with %.1f ohm, before a 3.3 V chip whose pin clamps at 3.9 V", vbr, rdyn);
        $display("  kV   current A   clamp V   pin mA through 22, 47, 100 and 220 ohm");
        for (k = 0; k < 4; k = k + 1) begin
            kv = k == 0 ? 2 : k == 1 ? 4 : k == 2 ? 8 : 15;
            i = 3.75 * kv;
            vc = vbr + i * rdyn;
            $write("%4d%12.2f%10.2f", kv, i, vc);
            for (j = 0; j < 4; j = j + 1) begin
                r = j == 0 ? 22 : j == 1 ? 47 : j == 2 ? 100 : 220;
                $write("%8.0f", (vc - 3.9) / r * 1000);
            end
            $display("");
        end
        $display("  series ohm   corner with a 5 pF pin, MHz");
        for (j = 0; j < 4; j = j + 1) begin
            r = j == 0 ? 22 : j == 1 ? 47 : j == 2 ? 100 : 220;
            $display("%12d%12.0f", r, 1 / (2 * PI * r * 5e-12) / 1e6);
        end
        $display("  TVS pF   corner on a 50 ohm line, MHz");
        for (j = 0; j < 5; j = j + 1) begin
            c = j == 0 ? 0.2 : j == 1 ? 0.5 : j == 2 ? 1.0 : j == 3 ? 5.0 : 30.0;
            $display("%8.1f%10.0f", c, 1 / (2 * PI * 25 * c * 1e-12) / 1e6);
        end
        $finish(0);
    end
endmodule
