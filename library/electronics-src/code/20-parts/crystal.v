// A quartz crystal is a mechanical resonator. Electrically it is a series branch, motional inductance Lm,
// capacitance Cm and resistance ESR, beside the holder's capacitance C0. A Pierce oscillator loads it with two
// capacitors in series and the board's stray capacitance, CL = C1 C2 / (C1 + C2) + Cstray, and the crystal runs
// where it resonates with that load, a little above its series resonance: f = fs (1 + Cm / (2 (C0 + CL))). The
// maker calibrates the frequency at one load, and any other load pulls it. The amplifier must overcome the ESR:
// its transconductance must exceed gm_crit = 4 ESR (2 pi f)^2 (C0 + CL)^2, by five times as the usual rule. The
// power lost in the ESR, the drive level, must stay within the crystal's rating; here the crystal sees 1 V peak.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module crystal;
    real PI, stray, f, cl, c0, cm, esr, exact, best, got, err, w, load, gm, irms, ppm, margin, amp;
    real e12 [0:12];
    integer i, k;

    function real gap(input real a, input real b);
        gap = a - b < 0 ? b - a : a - b;
    endfunction

    initial begin
        PI = 3.14159265358979323846;
        e12[0] = 4.7; e12[1] = 5.6; e12[2] = 6.8; e12[3] = 8.2; e12[4] = 10.0; e12[5] = 12.0; e12[6] = 15.0;
        e12[7] = 18.0; e12[8] = 22.0; e12[9] = 27.0; e12[10] = 33.0; e12[11] = 39.0; e12[12] = 47.0;
        stray = 4.5;
        $display("Pierce oscillator, stray %.1f pF: C1 = C2 = 2 (CL - Cstray), then the nearest E12 value", stray);
        $display("  crystal            CL pF  C1=C2 pF  E12 pF  CL got  error ppm  gm_crit uA/V  drive uW");
        for (i = 0; i < 5; i = i + 1) begin
            case (i)
                0: begin $write("  32.768 kHz fork  "); f = 32768.0; cl = 12.5; c0 = 1.3; cm = 0.0025; esr = 70000.0; end
                1: begin $write("  8 MHz HC-49/S    "); f = 8e6; cl = 20.0; c0 = 5.0; cm = 0.015; esr = 80.0; end
                2: begin $write("  16 MHz 3.2x2.5   "); f = 16e6; cl = 18.0; c0 = 3.0; cm = 0.005; esr = 40.0; end
                3: begin $write("  25 MHz 2.5x2.0   "); f = 25e6; cl = 9.0; c0 = 2.0; cm = 0.004; esr = 50.0; end
                default: begin $write("  40 MHz 2.0x1.6   "); f = 40e6; cl = 8.0; c0 = 1.5; cm = 0.004; esr = 60.0; end
            endcase
            exact = 2 * (cl - stray);
            best = e12[0];
            for (k = 0; k < 13; k = k + 1)
                if (gap(e12[k], exact) < gap(best, exact))
                    best = e12[k];
            got = best / 2 + stray;
            err = cm / 2 * (1 / (c0 + got) - 1 / (c0 + cl)) * 1e6;
            w = 2 * PI * f;
            load = (c0 + cl) * 1e-12;
            gm = 4 * esr * w * w * load * load * 1e6;
            irms = w * load / $sqrt(2.0);
            $display("%6.1f%10.1f%8.1f%8.2f%11.2f%14.2f%10.2f", cl, exact, best, got, err, gm, irms * irms * esr * 1e6);
        end
        $display("the 16 MHz crystal, calibrated at 18 pF, under other loads");
        $display("  load pF   offset ppm   offset Hz");
        for (i = 0; i < 5; i = i + 1) begin
            load = 10.0 + 4 * i;
            ppm = 0.005 / 2 * (1 / (3.0 + load) - 1 / (3.0 + 18.0)) * 1e6;
            $display("%9.1f%13.2f%12.1f", load, ppm, ppm * 16);
        end
        $display("pulling at 18 pF: %.2f ppm per pF", 0.005 / (2 * 21.0 * 21.0) * 1e6);
        w = 2 * PI * 16e6;
        gm = 4 * 40.0 * w * w * 21e-12 * 21e-12;
        for (i = 0; i < 3; i = i + 1) begin
            amp = i == 0 ? 1.5e-3 : i == 1 ? 5e-3 : 12e-3;
            margin = amp / gm;
            $write("an amplifier of %.1f mA/V gives the 16 MHz crystal a margin of %.2f: ", amp * 1000, margin);
            if (margin >= 5)
                $display("enough");
            else
                $display("too little");
        end
        $finish(0);
    end
endmodule
