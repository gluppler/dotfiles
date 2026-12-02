// A real capacitor: its capacitance C in series with an inductance ESL, from its terminations and
// mounting, and a resistance ESR, from its plates and the losses of its dielectric:
// Z = ESR + j (w ESL - 1 / (w C)). Below the self-resonant frequency f0 = 1 / (2 pi sqrt(ESL C)) it acts
// as a capacitor, at f0 only the ESR is left, and above it acts as an inductor. The dissipation factor
// tan d = w C ESR is the share of energy lost each cycle.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module impedance;
    localparam real PI = 3.14159265358979323846;
    real cs [0:5];
    real esls [0:5];
    real esrs [0:5];
    real f0, fq, w, x;
    integer i, k;

    task name(input integer i);
        case (i)
            0: $write("10 nF with 1 nH     ");
            1: $write("100 nF X7R 0402     ");
            2: $write("1 uF X7R 0603       ");
            3: $write("10 uF X5R 0805      ");
            4: $write("100 uF aluminium can");
            default: $write("100 uF polymer      ");
        endcase
    endtask

    initial begin
        cs[0] = 10e-9;  esls[0] = 1.0e-9; esrs[0] = 0.050;
        cs[1] = 100e-9; esls[1] = 0.4e-9; esrs[1] = 0.030;
        cs[2] = 1e-6;   esls[2] = 0.6e-9; esrs[2] = 0.010;
        cs[3] = 10e-6;  esls[3] = 0.8e-9; esrs[3] = 0.005;
        cs[4] = 100e-6; esls[4] = 4.0e-9; esrs[4] = 0.150;
        cs[5] = 100e-6; esls[5] = 2.0e-9; esrs[5] = 0.015;
        $display("part                   f0 MHz      10 kHz     100 kHz       1 MHz      10 MHz     100 MHz");
        for (i = 0; i < 6; i = i + 1) begin
            f0 = 1 / (2 * PI * $sqrt(esls[i] * cs[i]));
            name(i);
            $write(" %8.3f", f0 / 1e6);
            fq = 1e4;
            for (k = 0; k < 5; k = k + 1) begin
                w = 2 * PI * fq;
                x = w * esls[i] - 1 / (w * cs[i]);
                $write(" %10.4f", $hypot(esrs[i], x));
                if (x < 0) $write("C"); else $write("L");
                fq = fq * 10;
            end
            $display("");
        end
        $display("ohms; C: still capacitive, L: past resonance");
        $display("dissipation factor at 120 Hz and at 1 kHz, tan d = w C ESR:");
        for (i = 4; i < 6; i = i + 1) begin
            if (i == 4) $write("  100 uF aluminium can"); else $write("  100 uF polymer");
            $display(": %.2f%% and %.2f%%", 2 * PI * 120 * cs[i] * esrs[i] * 100, 2 * PI * 1e3 * cs[i] * esrs[i] * 100);
        end
        $finish(0);
    end
endmodule
