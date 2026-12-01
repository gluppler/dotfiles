// Capacitors that store energy. A reservoir after a full-wave rectifier sags between peaks by about
// dV = I / (2 f C). Falling from V1 to V2 a capacitor gives up C (V1^2 - V2^2) / 2, which carries a
// constant power P for t = C (V1^2 - V2^2) / (2 P), or a constant current I for t = C (V1 - V2) / I.
// A supercapacitor cell stands only about 2.7 V, so cells are stacked, and its ESR drops I ESR at once.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module holdup;
    real f, load, c, power, v1, v2, gap, need, frac, amps, t, rating, each, esr, rail, drop;
    integer i, cells;

    initial begin
        f = 50.0; load = 1.0;  // mains frequency, Hz; load current, A
        $display("reservoir after a full-wave rectifier, 1 A at 50 Hz:");
        for (i = 0; i < 3; i = i + 1) begin
            c = i == 0 ? 2200e-6 : i == 1 ? 4700e-6 : 10000e-6;
            $display("  %6.0f uF: ripple %.3f V peak to peak", c * 1e6, load / (2 * f * c));
        end
        power = 100.0; v1 = 400.0; v2 = 300.0; gap = 0.02;  // W, V, V, s
        need = 2 * power * gap / (v1 * v1 - v2 * v2);
        $display("to carry %.0f W through a %.0f ms gap, falling from %.0f to %.0f V: C >= %.1f uF", power, gap * 1000, v1, v2,
                 need * 1e6);
        for (i = 0; i < 2; i = i + 1) begin
            frac = i == 0 ? 0.5 : 0.7;
            $display("discharged to %.0f%% of its voltage, a capacitor has given up %.0f%% of its energy", frac * 100,
                     (1 - frac * frac) * 100);
        end
        c = 0.47; v1 = 3.3; v2 = 1.8; amps = 1e-6;  // F, V, V, A: a clock chip kept running
        t = c * (v1 - v2) / amps;
        $display("0.47 F from 3.3 to 1.8 V at 1 uA keeps a clock running %.1f hours (%.2f days)", t / 3600, t / 86400);
        rating = 2.7; each = 10.0; esr = 0.02; rail = 5.0;  // V per cell, F, Ohm, V
        cells = $rtoi($ceil(rail / rating));
        $display("a %.1f V stack needs %0d cells of %.1f V: %.1f F with %.0f mOhm", rail, cells, rating, each / cells,
                 esr * cells * 1000);
        for (i = 0; i < 2; i = i + 1) begin
            amps = i == 0 ? 1.0 : 10.0;
            drop = amps * esr * cells;
            t = each / cells * (rail - drop - 3.0) / amps;
            $display("  %4.1f A: %.2f V lost at once, then %.2f s before the rail reaches 3.0 V", amps, drop, t);
        end
        $finish(0);
    end
endmodule
