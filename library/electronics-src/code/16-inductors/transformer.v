// Transformers. An ideal transformer with N1 and N2 turns gives V2 = V1 N2 / N1 and I2 = I1 N1 / N2,
// so a load Z_L looks like (N1 / N2)^2 Z_L from the primary. The flux the core can carry limits the
// volts per turn: for a sine, V_rms = 4.44 f N A_e B_peak, and for a square wave the 4.44 becomes 4.
// A current transformer gives a secondary current I_p / N into a burden resistor. A flyback
// transformer stores L I_pk^2 / 2 in its gap each cycle and so passes P = L I_pk^2 f / 2.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module transformer;
    real f, ae, bpk, per_volt, regulation, fq, b, burden, ell, ipk;
    integer i, primary, secondary, ratio;

    initial begin
        $display("230 V to 12 V: turns ratio %.2f to 1", 230 / 12.0);
        $display("an 8 ohm speaker through a 10:1 transformer looks like %.0f ohm", 8 * 10.0 * 10.0);
        f = 50.0; ae = 10e-4; bpk = 1.2;  // Hz, m^2 (10 cm2 of steel), T
        per_volt = 1 / (4.44 * f * ae * bpk);
        primary = $rtoi($ceil(230 * per_volt));
        $display("mains, 50 Hz, 10 cm2 of steel at 1.2 T: %.3f turns a volt, %0d turns for 230 V", per_volt, primary);
        for (i = 0; i < 2; i = i + 1) begin
            regulation = i == 0 ? 0.05 : 0.10;
            secondary = $rtoi($ceil(12 * (1 + regulation) * per_volt));
            $display("  12 V at full load with %.0f %% regulation: %0d turns, %.2f V unloaded", regulation * 100, secondary,
                     secondary / per_volt);
        end
        for (i = 0; i < 2; i = i + 1) begin
            fq = i == 0 ? 100e3 : 500e3;
            b = i == 0 ? 0.10 : 0.05;
            $display("ferrite, %.0f kHz, 50 mm2 at %.0f mT: %.2f V a turn for a square wave", fq / 1e3, b * 1000,
                     4.0 * fq * 50e-6 * b);
        end
        ratio = 1000;
        for (i = 0; i < 2; i = i + 1) begin
            burden = i == 0 ? 10.0 : 50.0;
            $display("current transformer 1:%0d, 20 A through it, into %.0f ohm: %.0f mA, %.2f V", ratio, burden,
                     20.0 / ratio * 1000, 20.0 / ratio * burden);
        end
        ell = 200e-6; f = 100e3;
        for (i = 0; i < 2; i = i + 1) begin
            ipk = i == 0 ? 1.0 : 1.5;
            $display("flyback, 200 uH at 100 kHz, peak %.1f A: %.1f uJ a cycle, %.1f W", ipk, ell * ipk * ipk / 2 * 1e6,
                     ell * ipk * ipk * f / 2);
        end
        $display("for 30 W the peak must reach %.3f A", $sqrt(2 * 30 / (ell * f)));
        $finish(0);
    end
endmodule
