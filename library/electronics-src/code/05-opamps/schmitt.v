// Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module schmitt;
    real r1, r2, vsat, vt, v, plain, level, trigger;
    reg [63:0] seed;
    integer k, phase, plain_switches, switches;
    integer when [0:15];

    initial begin
        r1 = 10e3; r2 = 100e3; vsat = 12.0;
        vt = r1 / r2 * vsat;
        $display("R1 10k, R2 100k, output +-%.0f V: thresholds +-%.2f V, hysteresis %.2f V", vsat, vt, 2 * vt);
        seed = 1;
        plain = -vsat; plain_switches = 0;
        trigger = -vsat; switches = 0;
        for (k = 0; k < 800; k = k + 1) begin
            // Two periods of a triangle from -2 V to +2 V ...
            phase = k % 400;
            v = phase < 200 ? -2.0 + phase * 0.02 : 6.0 - phase * 0.02;
            // ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
            seed = (seed * 64'd1103515245 + 64'd12345) % 64'd2147483648;
            v = v + (seed / 2147483648.0 - 0.5) * 1.0;
            level = v > 0 ? vsat : -vsat;
            if (level != plain) begin
                plain = level;
                plain_switches = plain_switches + 1;
            end
            if ((trigger < 0 && v > vt) || (trigger > 0 && v < -vt)) begin
                trigger = -trigger;
                if (switches < 16) when[switches] = k;
                switches = switches + 1;
            end
        end
        $display("plain comparator: %0d switches", plain_switches);
        $write("Schmitt trigger: %0d switches, at samples ", switches);
        for (k = 0; k < switches && k < 16; k = k + 1)
            if (k == 0) $write("%0d", when[k]);
            else $write(", %0d", when[k]);
        $display("");
        $finish(0);
    end
endmodule
