// Losses in diodes. Conducting, a diode behaves like a fixed drop V0 plus a small resistance r, so it
// loses V0 Iavg + r Irms^2. A PN diode switched off while carrying current first conducts backwards
// until its stored charge Qrr is swept out, roughly trr Irrm / 2, and in a converter that costs about
// Qrr V f. A Schottky diode stores no charge but leaks far more, and its leakage roughly doubles for
// every 10 C, which can run away when the diode is hot and the reverse voltage high.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module diodes;
    real iavg, duty, irms, v0, r, v, f, trr, irrm, qrr, ir25, vr, ir;
    integer i, t;

    initial begin
        iavg = 2.0; duty = 0.5;
        irms = iavg / $sqrt(duty);  // 4 A pulses for half of each cycle
        $display("2 A average as 4 A pulses at half duty: rms %.3f A", irms);
        for (i = 0; i < 4; i = i + 1) begin
            v0 = i == 0 ? 0.75 : i == 1 ? 0.85 : i == 2 ? 0.35 : 0.90;
            r = i == 0 ? 0.050 : i == 1 ? 0.060 : i == 2 ? 0.040 : 0.150;
            if (i == 0) $write("  silicon rectifier  ");
            else if (i == 1) $write("  ultrafast silicon  ");
            else if (i == 2) $write("  Schottky, 45 V     ");
            else $write("  SiC Schottky, 650 V");
            $display(" V0 %.2f V, r %3.0f mOhm: %.2f W", v0, r * 1000, v0 * iavg + r * irms * irms);
        end
        v = 48.0; f = 100e3;
        $display("recovery in a 48 V, 100 kHz converter:");
        for (i = 0; i < 3; i = i + 1) begin
            trr = i == 0 ? 35e-9 : i == 1 ? 200e-9 : 2e-6;
            irrm = i == 0 ? 1.6 : i == 1 ? 3.0 : 4.0;
            qrr = trr * irrm / 2;
            if (i == 0) $write("  ultrafast, 35 ns");
            else if (i == 1) $write("  fast, 200 ns    ");
            else $write("  standard, 2 us  ");
            $display(" Qrr %6.1f nC: %6.3f W", qrr * 1e9, qrr * v * f);
        end
        ir25 = 50e-6; vr = 40.0;
        $display("a 45 V Schottky at 40 V reverse, leaking 50 uA at 25 C:");
        for (t = 25; t <= 125; t = t + 25) begin
            ir = ir25 * $pow(2.0, (t - 25) / 10.0);
            $display("  %3d C: %7.3f mA, %6.3f W", t, ir * 1e3, ir * vr);
        end
        $finish(0);
    end
endmodule
