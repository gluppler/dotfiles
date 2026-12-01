// How a capacitor's build sets its value. An MLCC with n electrodes is n - 1 thin capacitors in
// parallel, C = eps0 er A (n - 1) / d. Three parts worked out from their layer thickness and
// dielectric constant, with the field each layer sees at rated voltage. Then aluminium oxide, grown
// about 1.4 nm thick for every volt it is formed at, on foil etched to many times its flat area.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module mlcc;
    localparam real EPS0 = 8.854e-12;  // F/m
    real targets [0:2];
    real ds [0:2];
    real areas [0:2];
    real metals [0:2];
    real volts [0:2];
    integer ers [0:2];
    real layer, stack, er, nm, d, flat;
    integer i, gaps, formed, gain;

    initial begin
        targets[0] = 100e-12; ers[0] = 30;   ds[0] = 10.0; areas[0] = 0.18; metals[0] = 1.0; volts[0] = 50;
        targets[1] = 100e-9;  ers[1] = 2500; ds[1] = 3.0;  areas[1] = 0.18; metals[1] = 1.0; volts[1] = 16;
        targets[2] = 10e-6;   ers[2] = 3500; ds[2] = 1.0;  areas[2] = 0.72; metals[2] = 0.7; volts[2] = 6.3;
        $display("part                  er    d um  layers  stack mm  field at rating");
        for (i = 0; i < 3; i = i + 1) begin
            layer = EPS0 * ers[i] * areas[i] * 1e-6 / (ds[i] * 1e-6);  // one dielectric layer
            gaps = $rtoi($ceil(targets[i] / layer));
            stack = gaps * (ds[i] + metals[i]) / 1000;
            if (i == 0) $write("100 pF C0G 0402     ");
            else if (i == 1) $write("100 nF X7R 0402     ");
            else $write("10 uF X5R 0603      ");
            $display(" %5d  %5.1f  %6d  %8.3f  %5.2f V/um", ers[i], ds[i], gaps, stack, volts[i] / ds[i]);
        end
        er = 9.8; nm = 1.4;  // aluminium oxide: dielectric constant, and thickness per formation volt
        $display("aluminium electrolytic foil, oxide formed at V_f:");
        for (i = 0; i < 4; i = i + 1) begin
            formed = i == 0 ? 10 : i == 1 ? 35 : i == 2 ? 100 : 450;
            gain = i == 0 ? 100 : i == 1 ? 80 : i == 2 ? 40 : 20;
            d = formed * nm * 1e-9;
            flat = EPS0 * er * 1e-4 / d;  // F per cm^2 of flat foil
            $display("  V_f %3d V: oxide %5.1f nm, %7.2f nF/cm2 flat, %6.3f uF/cm2 etched to %0dx the area", formed,
                     d * 1e9, flat * 1e9, flat * gain * 1e6, gain);
        end
        $finish(0);
    end
endmodule
